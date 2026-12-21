# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MFG-WI-0714\_period\_report.docx

[Open the file](inputs/MFG-WI-0714_period_report.docx) · Word document, 39 KB

**Period production, time and component waste report**

Applies to all assembly cells, Plant 2. Owner: Manufacturing Engineering. Effective 02/09/2026.

#### 1. What it is for

Each cell closes its own period. The value stream manager uses the report to run the cell, payroll uses the time tab to check pay, and stores uses the component tab to set the next period's overage.

#### 2. The period

A period is four production weeks. A production day runs from 0600 to 0600. P11 is Monday 10/26/2026 at 0600 through the end of the production day of Sunday 11/22/2026.

A shift, and everything done on it, belongs to the day the shift starts. The time clocks, labor booking, MES and the testers all run on plant local time from the same server.

#### 3. Production

- A unit is started when op 10 is complete, complete when op 60 is complete, and scrapped when the SCRAP move posts. Opening WIP plus started, less complete, less scrapped, is closing WIP.

- MES records a MOVE when an op is complete. Hipot and functional test post a MOVE only on a pass. Rework posts as RWK. Each serial completes each op once, however many times it was scanned.

- First pass yield at a test is the share of units tested for the first time in the period that passed on the first try. No-fault-found counts as a failure. A unit that had its first test in an earlier period is not in this period's figure.

- Rolled throughput yield is hipot first pass yield times functional first pass yield.

- Earned hours are the standard hours for each op completed in the period. Rework earns nothing. A unit scrapped in the period earns nothing, so take back any ops it completed in the period.

- Labor efficiency is earned hours divided by direct plus rework hours.

#### 4. Time

- Hours worked are the actual minutes on the clock, less the meal when the person is clocked out for it. We do not round punches.

- The workweek is Monday through Sunday. Everyone in Cell 7 is hourly, non-exempt, on 5 x 8. No alternative workweek has been voted in. There is no union agreement.

- Split hours worked into REG, OT at 1.5 and DT at 2.0, and count the meal premiums owed, as California requires. Signed meal waivers are on the roster. Sick and PTO are paid and shown in their own columns.

- Labor bookings are by log-on and log-off. A work order booking is direct, RWK is rework, and IND codes are indirect. Time on the clock that is not booked to anything is unbooked. Direct, rework, indirect and unbooked add up to hours worked for each person on each shift.

- Op 60 soak runs by itself. People stay logged on to it while they do other work. When someone is on op 60 and something else, the time belongs to the something else. It counts to op 60 only when nothing else is booked.

#### 5. Components

- Used is what left the floor for product or for waste in the period. Standard is BOM quantity for every op completed in the period, at the part actually fitted, whether or not the unit was scrapped later. Excess is used less standard.

- Excess is either on a scrap tag or it is unexplained.

- Waste is anything we bought that ended the period in none of these places: a good unit or WIP, our shelf, stores, the supplier's hands, or another cell. It is the excess plus the parts on units scrapped in the period.

- A scrapped unit carries the parts that were on it when it was scrapped, less anything recovered, at standard cost. It is charged in the period it is scrapped, whenever it was built.

- Parts recovered from a scrapped unit go back in the bin. They are written on the unit's tag. There is no ledger entry.

- Parts sent back to the supplier (RTV) go through the MRB cage and are posted to the ledger as MRB.

- Loss % is total waste pieces divided by standard pieces.

- Overage % is what stores adds to the BOM quantity on next period's issues. It should cover what the cell can be expected to lose next period.

#### 6. Filling in the form

Use form MFG-F-0714-1. Put adjustments and open items on the Notes tab with where they came from. Keep the backup with the form for three years.

#### 7. Revision history

| Rev | Date       | Change                                       |
|-----|------------|----------------------------------------------|
| D   | 06/17/2024 | Scrapped unit value moved to parts on unit   |
| E   | 03/03/2025 | Soak time rule added                         |
| F   | 02/09/2026 | Rolled throughput yield replaces final yield |

## P11\_report\_form\_cell7.xlsx

[Open the file](inputs/P11_report_form_cell7.xlsx) · Excel workbook, 13 KB

**Sheet: Summary**

| Period production, time and component waste report |   |   |   |
|---|---|---|---|
| Form MFG-F-0714-1 Rev F    Quimby Power Systems, Plant 2, San Jose    Cell 7 |   |   |   |
| Period | P11, 10/26/2026 to 11/22/2026 |   |   |
| Cell / dept | Cell 7 / 2740 |   |   |
| Prepared by |   |   |   |
| Date |   |   |   |
| Measure | RM-3000 | BM-4830 | Cell |
| Units complete |   |   |   |
| Units scrapped |   |   |   |
| Rolled throughput yield |   |   |   |
| Earned hours |   |   |   |
| Direct + rework hours |   |   |   |
| Labor efficiency |   |   |   |
| Hours worked (clock) | n/a | n/a |   |
| OT + DT hours | n/a | n/a |   |
| Meal premiums owed | n/a | n/a |   |
| Component waste, \$ | n/a | n/a |   |
| Main causes of component waste | Pieces / units | \$ | Action and owner |

**Sheet: Production**

| Production |   |   |   |
|---|---|---|---|
| Definitions: MFG-WI-0714 section 3 |   |   |   |
| Line | RM-3000<br>710-3000-02 | BM-4830<br>710-4830-01 | Cell |
| Opening WIP, units |   |   |   |
| Started |   |   |   |
| Complete |   |   |   |
| Scrapped |   |   |   |
| Closing WIP, units |   |   |   |
| Hipot: units first tested |   |   |   |
| Hipot: passed first try |   |   |   |
| Hipot first pass yield |   |   |   |
| Functional: units first tested |   |   |   |
| Functional: passed first try |   |   |   |
| Functional first pass yield |   |   |   |
| Rolled throughput yield |   |   |   |
| Earned hours |   |   |   |
| Direct hours |   |   |   |
| Rework hours |   |   |   |
| Labor efficiency |   |   |   |

**Sheet: Time**

| Time, by person, hours to 2 decimals |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Definitions: MFG-WI-0714 section 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| Badge | Name | Hours worked | REG | OT 1.5x | DT 2.0x | Meal premiums (count) | Sick | PTO | Direct | Rework | Indirect | Unbooked |
| 4118 | Charlotte Carr |   |   |   |   |   |   |   |   |   |   |   |
| 3984 | Glenda Castillo |   |   |   |   |   |   |   |   |   |   |   |
| 4155 | Priya Fontenot |   |   |   |   |   |   |   |   |   |   |   |
| 4419 | Rosa Jacobs |   |   |   |   |   |   |   |   |   |   |   |
| 4302 | Samantha Parker |   |   |   |   |   |   |   |   |   |   |   |
| 4071 | Natalie Tidwell |   |   |   |   |   |   |   |   |   |   |   |
| 4236 | Scott Weaver |   |   |   |   |   |   |   |   |   |   |   |
|   | Cell total |   |   |   |   |   |   |   |   |   |   |   |
| Date | Name | Meal premium: reason |   |   |   |   |   |   |   |   |   |   |

**Sheet: Components**

| Component use and waste, pieces |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Definitions: MFG-WI-0714 section 5 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Description | Std cost | Opening floor | Issued | Returned | To MRB / supplier | Other in or out | Closing floor, period end | Used | Standard | Excess | Tagged scrap | Un-explained | In scrapped units | Total waste, pcs |
| 610-3001 | Control board assy, RM-3000 | 86.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 512-0147 | MOSFET, SiC, 650 V, TO-247 | 11.85 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 512-0163 | Diode, SiC Schottky, TO-247 | 4.1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 538-0021 | Insulator pad, thermal, TO-247 | 0.42 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 523-0410 | Capacitor, alum, 470 uF 450 V | 5.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 523-0418 | Capacitor, alum, 470 uF 500 V (alt) | 6.35 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 541-0075 | Choke, PFC, 220 uH | 14.25 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 530-0118 | Connector, DC output, blind-mate | 12.7 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 551-0032 | Fan, 80 mm, 12 V, tach | 9.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 560-2170 | Cell, Li-ion, 21700, 5.0 Ah | 3.95 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 547-0052 | Busbar strip, Ni-plated Cu | 1.85 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 610-4831 | BMS board assy, BM-4830 | 64.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 532-0207 | Harness, cell sense, 14-way | 8.75 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 545-0090 | Fuse, pack, 100 A bolt-down | 18.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 570-4832 | Enclosure, BM-4830, w/ lid | 41 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Total |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Scrapped units**

| Units scrapped in the period |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per serial |   |   |   |   |   |   |   |
| Tag no. | Serial | Date | Last op complete | Parts on unit, \$ | Less recovered, \$ | Net \$ | Cause found |

**Sheet: Notes**

| Notes |   |   |
|---|---|---|
| Adjustments made, open items, anything the value stream manager should know |   |   |
| No. | Note | Source |

## bom\_std\_cell7.xlsx

[Open the file](inputs/bom_std_cell7.xlsx) · Excel workbook, 7 KB

**Sheet: BOM by op**

| Assy P/N | Assy | Op | Comp P/N | Description | Qty per | Std cost | Alternate |
|---|---|---|---|---|---|---|---|
| 710-3000-02 | RM-3000 | 10 | 610-3001 | Control board assy, RM-3000 | 1 | 86.4 |   |
| 710-3000-02 | RM-3000 | 20 | 512-0147 | MOSFET, SiC, 650 V, TO-247 | 8 | 11.85 |   |
| 710-3000-02 | RM-3000 | 20 | 512-0163 | Diode, SiC Schottky, TO-247 | 4 | 4.1 |   |
| 710-3000-02 | RM-3000 | 20 | 538-0021 | Insulator pad, thermal, TO-247 | 12 | 0.42 |   |
| 710-3000-02 | RM-3000 | 30 | 523-0410 | Capacitor, alum, 470 uF 450 V | 6 | 5.6 | 523-0418 at \$6.35, by deviation only |
| 710-3000-02 | RM-3000 | 30 | 541-0075 | Choke, PFC, 220 uH | 2 | 14.25 |   |
| 710-3000-02 | RM-3000 | 30 | 530-0118 | Connector, DC output, blind-mate | 1 | 12.7 |   |
| 710-3000-02 | RM-3000 | 50 | 551-0032 | Fan, 80 mm, 12 V, tach | 2 | 9.3 |   |
| 710-4830-01 | BM-4830 | 10 | 560-2170 | Cell, Li-ion, 21700, 5.0 Ah | 52 | 3.95 |   |
| 710-4830-01 | BM-4830 | 20 | 547-0052 | Busbar strip, Ni-plated Cu | 14 | 1.85 |   |
| 710-4830-01 | BM-4830 | 30 | 610-4831 | BMS board assy, BM-4830 | 1 | 64.2 |   |
| 710-4830-01 | BM-4830 | 30 | 532-0207 | Harness, cell sense, 14-way | 1 | 8.75 |   |
| 710-4830-01 | BM-4830 | 30 | 545-0090 | Fuse, pack, 100 A bolt-down | 1 | 18.9 |   |
| 710-4830-01 | BM-4830 | 30 | 530-0118 | Connector, DC output, blind-mate | 1 | 12.7 |   |
| 710-4830-01 | BM-4830 | 50 | 551-0032 | Fan, 80 mm, 12 V, tach | 1 | 9.3 |   |
| 710-4830-01 | BM-4830 | 50 | 570-4832 | Enclosure, BM-4830, w/ lid | 1 | 41 |   |
| Screws, wire ties, thermal grease and label stock are expensed, not tracked here. Std cost FY26, set 01/05/2026. |   |   |   |   |   |   |   |

**Sheet: Std hours**

| Op | Operation | RM-3000 hr/unit | BM-4830 hr/unit |
|---|---|---|---|
| 10 | Load / board set | 0.2 | 0.25 |
| 20 | Heat sink assy (RM), interconnect weld (BM) | 0.35 | 0.3 |
| 30 | Through-hole and bus (RM), BMS and terminals (BM) | 0.4 | 0.25 |
| 40 | Hipot | 0.05 | 0.05 |
| 50 | Close-up, fan, label | 0.2 | 0.15 |
| 60 | Functional test and soak | 0.1 | 0.1 |

## floor\_stock\_P11.xlsx

[Open the file](inputs/floor_stock_P11.xlsx) · Excel workbook, 16 KB

**Sheet: Counts**

| Cell 7 point-of-use stock, physical counts (D. Allen) |   |   |   |   |
|---|---|---|---|---|
| P/N | Description | Opening count | Closing count | Count note |
| 610-3001 | Control board assy, RM-3000 | 22 | 39 |   |
| 512-0147 | MOSFET, SiC, 650 V, TO-247 | 310 | 393 |   |
| 512-0163 | Diode, SiC Schottky, TO-247 | 164 | 183 |   |
| 538-0021 | Insulator pad, thermal, TO-247 | 640 | 651 | partial pack hand counted |
| 523-0410 | Capacitor, alum, 470 uF 450 V | 183 | 149 |   |
| 523-0418 | Capacitor, alum, 470 uF 500 V (alt) | 0 | 0 |   |
| 541-0075 | Choke, PFC, 220 uH | 61 | 55 |   |
| 530-0118 | Connector, DC output, blind-mate | 58 | 82 |   |
| 551-0032 | Fan, 80 mm, 12 V, tach | 77 | 72 |   |
| 560-2170 | Cell, Li-ion, 21700, 5.0 Ah | 1130 | 1053 | full trays + 1 partial |
| 547-0052 | Busbar strip, Ni-plated Cu | 402 | 285 |   |
| 610-4831 | BMS board assy, BM-4830 | 17 | 15 |   |
| 532-0207 | Harness, cell sense, 14-way | 38 | 39 |   |
| 545-0090 | Fuse, pack, 100 A bolt-down | 23 | 21 |   |
| 570-4832 | Enclosure, BM-4830, w/ lid | 19 | 16 |   |
| Opening count taken Mon 10/26/26 0515, before first shift |   |   |   |   |
| Closing count taken Sat 11/21/26 0645, 3rd shift out, benches still |   |   |   |   |
| Loose parts in bins and kits not yet moved at their op are in the count. Parts on units are not. |   |   |   |   |

**Sheet: Ledger**

| Doc no. | Posted | Type | P/N | Qty | To / from | Posted by | Ref |
|---|---|---|---|---|---|---|---|
| 602122 | 10/26/26 05:44 | ISS | 541-0075 | 72 | Stores &gt; Cell 7 | STORES3 |   |
| 602126 | 10/26/26 05:44 | ISS | 545-0090 | 40 | Stores &gt; Cell 7 | STORES3 |   |
| 602129 | 10/26/26 05:45 | ISS | 532-0207 | 25 | Stores &gt; Cell 7 | DALLEN |   |
| 602132 | 10/26/26 05:47 | ISS | 570-4832 | 12 | Stores &gt; Cell 7 | DALLEN |   |
| 602136 | 10/26/26 05:48 | ISS | 523-0410 | 350 | Stores &gt; Cell 7 | DALLEN |   |
| 602141 | 10/26/26 05:48 | ISS | 512-0163 | 200 | Stores &gt; Cell 7 | STORES3 |   |
| 602147 | 10/26/26 05:53 | ISS | 547-0052 | 400 | Stores &gt; Cell 7 | STORES3 |   |
| 602151 | 10/26/26 05:55 | ISS | 610-4831 | 30 | Stores &gt; Cell 7 | DALLEN |   |
| 602154 | 10/26/26 05:55 | ISS | 560-2170 | 1600 | Stores &gt; Cell 7 | STORES3 |   |
| 602160 | 10/26/26 05:55 | ISS | 530-0118 | 80 | Stores &gt; Cell 7 | STORES3 |   |
| 602163 | 10/26/26 05:57 | ISS | 538-0021 | 500 | Stores &gt; Cell 7 | DALLEN |   |
| 602164 | 10/26/26 06:00 | ISS | 610-3001 | 50 | Stores &gt; Cell 7 | DALLEN |   |
| 602170 | 10/26/26 06:01 | ISS | 512-0147 | 300 | Stores &gt; Cell 7 | DALLEN |   |
| 602174 | 10/26/26 06:05 | ISS | 551-0032 | 100 | Stores &gt; Cell 7 | DALLEN |   |
| 602180 | 10/27/26 18:12 | MRB | 610-4831 | 1 | Cell 7 &gt; MRB cage | DALLEN | Tag 44117 |
| 602182 | 10/28/26 05:45 | ISS | 610-3001 | 40 | Stores &gt; Cell 7 | DALLEN |   |
| 602188 | 10/28/26 05:49 | ISS | 545-0090 | 20 | Stores &gt; Cell 7 | DALLEN |   |
| 602192 | 10/28/26 05:51 | ISS | 551-0032 | 100 | Stores &gt; Cell 7 | DALLEN |   |
| 602193 | 10/28/26 05:53 | ISS | 530-0118 | 40 | Stores &gt; Cell 7 | DALLEN |   |
| 602194 | 10/28/26 05:54 | ISS | 610-4831 | 30 | Stores &gt; Cell 7 | DALLEN |   |
| 602198 | 10/28/26 05:54 | ISS | 512-0163 | 100 | Stores &gt; Cell 7 | DALLEN |   |
| 602201 | 10/28/26 05:54 | ISS | 532-0207 | 25 | Stores &gt; Cell 7 | DALLEN |   |
| 602204 | 10/28/26 05:55 | ISS | 547-0052 | 600 | Stores &gt; Cell 7 | STORES3 |   |
| 602206 | 10/28/26 05:55 | ISS | 541-0075 | 72 | Stores &gt; Cell 7 | DALLEN |   |
| 602208 | 10/28/26 05:55 | ISS | 538-0021 | 500 | Stores &gt; Cell 7 | DALLEN |   |
| 602214 | 10/28/26 05:56 | ISS | 570-4832 | 48 | Stores &gt; Cell 7 | STORES3 |   |
| 602215 | 10/28/26 05:59 | ISS | 523-0410 | 200 | Stores &gt; Cell 7 | DALLEN |   |
| 602218 | 10/28/26 06:05 | ISS | 560-2170 | 2000 | Stores &gt; Cell 7 | DALLEN |   |
| 602224 | 10/28/26 06:05 | ISS | 512-0147 | 400 | Stores &gt; Cell 7 | DALLEN |   |
| 602226 | 10/30/26 05:41 | ISS | 551-0032 | 100 | Stores &gt; Cell 7 | DALLEN |   |
| 602232 | 10/30/26 05:42 | ISS | 530-0118 | 80 | Stores &gt; Cell 7 | STORES3 |   |
| 602233 | 10/30/26 05:43 | ISS | 523-0410 | 300 | Stores &gt; Cell 7 | DALLEN |   |
| 602235 | 10/30/26 05:45 | ISS | 538-0021 | 500 | Stores &gt; Cell 7 | STORES3 |   |
| 602240 | 10/30/26 05:47 | ISS | 547-0052 | 200 | Stores &gt; Cell 7 | STORES3 |   |
| 602242 | 10/30/26 05:48 | ISS | 610-4831 | 30 | Stores &gt; Cell 7 | DALLEN |   |
| 602244 | 10/30/26 05:48 | ISS | 532-0207 | 25 | Stores &gt; Cell 7 | DALLEN |   |
| 602250 | 10/30/26 05:50 | ISS | 560-2170 | 1200 | Stores &gt; Cell 7 | STORES3 |   |
| 602252 | 10/30/26 05:50 | ISS | 541-0075 | 72 | Stores &gt; Cell 7 | STORES3 |   |
| 602255 | 10/30/26 05:50 | ISS | 545-0090 | 40 | Stores &gt; Cell 7 | DALLEN |   |
| 602258 | 10/30/26 05:55 | ISS | 512-0163 | 100 | Stores &gt; Cell 7 | DALLEN |   |
| 602262 | 10/30/26 05:55 | ISS | 570-4832 | 12 | Stores &gt; Cell 7 | STORES3 |   |
| 602265 | 10/30/26 06:01 | ISS | 610-3001 | 20 | Stores &gt; Cell 7 | DALLEN |   |
| 602269 | 10/30/26 06:02 | ISS | 512-0147 | 100 | Stores &gt; Cell 7 | DALLEN |   |
| 602270 | 11/02/26 05:41 | ISS | 610-3001 | 50 | Stores &gt; Cell 7 | DALLEN |   |
| 602274 | 11/02/26 05:42 | ISS | 541-0075 | 96 | Stores &gt; Cell 7 | DALLEN |   |
| 602276 | 11/02/26 05:43 | ISS | 512-0163 | 200 | Stores &gt; Cell 7 | DALLEN |   |
| 602278 | 11/02/26 05:45 | ISS | 532-0207 | 50 | Stores &gt; Cell 7 | DALLEN |   |
| 602283 | 11/02/26 05:46 | ISS | 545-0090 | 20 | Stores &gt; Cell 7 | STORES3 |   |
| 602287 | 11/02/26 05:47 | ISS | 547-0052 | 400 | Stores &gt; Cell 7 | DALLEN |   |
| 602293 | 11/02/26 05:50 | ISS | 560-2170 | 1600 | Stores &gt; Cell 7 | DALLEN |   |
| 602298 | 11/02/26 05:51 | ISS | 523-0410 | 250 | Stores &gt; Cell 7 | DALLEN |   |
| 602304 | 11/02/26 05:57 | ISS | 610-4831 | 30 | Stores &gt; Cell 7 | STORES3 |   |
| 602305 | 11/02/26 05:57 | ISS | 551-0032 | 100 | Stores &gt; Cell 7 | STORES3 |   |
| 602307 | 11/02/26 05:57 | ISS | 538-0021 | 500 | Stores &gt; Cell 7 | STORES3 |   |
| 602312 | 11/02/26 06:02 | ISS | 570-4832 | 36 | Stores &gt; Cell 7 | DALLEN |   |
| 602314 | 11/02/26 06:03 | ISS | 530-0118 | 80 | Stores &gt; Cell 7 | DALLEN |   |
| 602318 | 11/02/26 06:05 | ISS | 512-0147 | 400 | Stores &gt; Cell 7 | DALLEN |   |
| 602319 | 11/02/26 15:38 | MRB | 610-4831 | 1 | Cell 7 &gt; MRB cage | DALLEN | Tag 44136 |
| 602321 | 11/02/26 19:27 | MRB | 610-4831 | 1 | Cell 7 &gt; MRB cage | DALLEN | Tag 44138 |

… (122 more rows in the original file)

**Sheet: Opening WIP**

| Serial | Assy P/N | Work order | Last op complete | Status at 10/26/26 0515 |
|---|---|---|---|---|
| RM26-01041 | 710-3000-02 | 88197 | 50 | in queue |
| RM26-01042 | 710-3000-02 | 88197 | 50 | in queue |
| RM26-01043 | 710-3000-02 | 88197 | 50 | in queue |
| RM26-01044 | 710-3000-02 | 88197 | 50 | in queue |
| RM26-01045 | 710-3000-02 | 88197 | 50 | in queue |
| RM26-01046 | 710-3000-02 | 88197 | 40 | in queue |
| RM26-01047 | 710-3000-02 | 88197 | 40 | in queue |
| RM26-01048 | 710-3000-02 | 88197 | 40 | in queue |
| RM26-01049 | 710-3000-02 | 88197 | 40 | in queue |
| RM26-01050 | 710-3000-02 | 88197 | 30 | failed hipot 10/23, reworked, waiting retest |
| RM26-01051 | 710-3000-02 | 88197 | 30 | failed hipot 10/23, reworked, waiting retest |
| RM26-01052 | 710-3000-02 | 88197 | 30 | failed hipot 10/23, reworked, waiting retest |
| RM26-01053 | 710-3000-02 | 88197 | 30 | failed hipot twice, at MRB bench for disposition |
| RM26-01054 | 710-3000-02 | 88197 | 30 | failed hipot twice, at MRB bench for disposition |
| RM26-01055 | 710-3000-02 | 88197 | 30 | in queue |
| RM26-01056 | 710-3000-02 | 88197 | 30 | in queue |
| RM26-01057 | 710-3000-02 | 88197 | 30 | in queue |
| RM26-01058 | 710-3000-02 | 88197 | 30 | in queue |
| RM26-01059 | 710-3000-02 | 88197 | 20 | in queue |
| RM26-01060 | 710-3000-02 | 88197 | 20 | in queue |
| RM26-01061 | 710-3000-02 | 88197 | 20 | in queue |
| RM26-01062 | 710-3000-02 | 88197 | 20 | in queue |
| RM26-01063 | 710-3000-02 | 88197 | 10 | in queue |
| RM26-01064 | 710-3000-02 | 88197 | 10 | in queue |
| RM26-01065 | 710-3000-02 | 88197 | 10 | in queue |
| BM26-02207 | 710-4830-01 | 88203 | 50 | in queue |
| BM26-02208 | 710-4830-01 | 88203 | 50 | in queue |
| BM26-02209 | 710-4830-01 | 88203 | 50 | in queue |
| BM26-02210 | 710-4830-01 | 88203 | 50 | in queue |
| BM26-02211 | 710-4830-01 | 88203 | 40 | in queue |
| BM26-02212 | 710-4830-01 | 88203 | 40 | in queue |
| BM26-02213 | 710-4830-01 | 88203 | 40 | in queue |
| BM26-02214 | 710-4830-01 | 88203 | 30 | weld blow-through cell 31, at MRB bench |
| BM26-02215 | 710-4830-01 | 88203 | 30 | in queue |
| BM26-02216 | 710-4830-01 | 88203 | 30 | in queue |
| BM26-02217 | 710-4830-01 | 88203 | 30 | in queue |
| BM26-02218 | 710-4830-01 | 88203 | 20 | in queue |
| BM26-02219 | 710-4830-01 | 88203 | 20 | in queue |
| BM26-02220 | 710-4830-01 | 88203 | 20 | in queue |
| BM26-02221 | 710-4830-01 | 88203 | 20 | in queue |
| BM26-02222 | 710-4830-01 | 88203 | 10 | in queue |
| BM26-02223 | 710-4830-01 | 88203 | 10 | in queue |
| BM26-02224 | 710-4830-01 | 88203 | 10 | in queue |

## labor\_bookings\_P11.csv

[Open the file](inputs/labor_bookings_P11.csv) · CSV table, 133 KB

| BOOKING\_ID | SHIFT\_DATE | BADGE | NAME | CODE | WORK\_ORDER | OP | LOG\_ON | LOG\_OFF |
|---|---|---|---|---|---|---|---|---|
| 90212 | 2026-10-26 | 4236 | Scott Weaver | IND-MTG |   |   | 2026-10-26 05:57 | 2026-10-26 06:17 |
| 90213 | 2026-10-26 | 4118 | Charlotte Carr | IND-MTG |   |   | 2026-10-26 05:59 | 2026-10-26 06:19 |
| 90214 | 2026-10-26 | 4071 | Natalie Tidwell | IND-MTG |   |   | 2026-10-26 05:59 | 2026-10-26 06:19 |
| 90216 | 2026-10-26 | 4236 | Scott Weaver | WO | 88197 | 40 | 2026-10-26 06:18 | 2026-10-26 06:38 |
| 90217 | 2026-10-26 | 4071 | Natalie Tidwell | IND-LEAD |   |   | 2026-10-26 06:19 | 2026-10-26 07:53 |
| 90219 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88214 | 10 | 2026-10-26 06:20 | 2026-10-26 07:38 |
| 90221 | 2026-10-26 | 4236 | Scott Weaver | WO | 88214 | 10 | 2026-10-26 06:40 | 2026-10-26 08:02 |
| 90223 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88197 | 20 | 2026-10-26 07:38 | 2026-10-26 08:46 |
| 90224 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88197 | 50 | 2026-10-26 07:53 | 2026-10-26 08:54 |
| 90226 | 2026-10-26 | 4236 | Scott Weaver | WO | 88214 | 20 | 2026-10-26 08:02 | 2026-10-26 09:35 |
| 90228 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88197 | 60 | 2026-10-26 08:48 | 2026-10-26 10:47 |
| 90230 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88197 | 50 | 2026-10-26 08:55 | 2026-10-26 09:54 |
| 90231 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88197 | 30 | 2026-10-26 09:16 | 2026-10-26 10:29 |
| 90233 | 2026-10-26 | 4236 | Scott Weaver | WO | 88197 | 30 | 2026-10-26 09:35 | 2026-10-26 09:58 |
| 90234 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88197 | 60 | 2026-10-26 09:54 | 2026-10-26 12:23 |
| 90236 | 2026-10-26 | 4236 | Scott Weaver | WO | 88197 | 30 | 2026-10-26 10:28 | 2026-10-26 11:17 |
| 90238 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88197 | 40 | 2026-10-26 10:52 | 2026-10-26 11:07 |
| 90240 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88197 | 30 | 2026-10-26 11:01 | 2026-10-26 11:03 |
| 90241 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88214 | 30 | 2026-10-26 11:04 | 2026-10-26 12:16 |
| 90243 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88203 | 30 | 2026-10-26 11:07 | 2026-10-26 11:51 |
| 90245 | 2026-10-26 | 4236 | Scott Weaver | WO | 88214 | 10 | 2026-10-26 11:17 | 2026-10-26 12:36 |
| 90246 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88197 | 40 | 2026-10-26 11:51 | 2026-10-26 12:02 |
| 90248 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88203 | 40 | 2026-10-26 12:02 | 2026-10-26 12:22 |
| 90250 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88214 | 20 | 2026-10-26 12:17 | 2026-10-26 13:50 |
| 90251 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88197 | 50 | 2026-10-26 12:22 | 2026-10-26 13:23 |
| 90252 | 2026-10-26 | 4236 | Scott Weaver | RWK | 88197 | 50 | 2026-10-26 12:38 | 2026-10-26 13:01 |
| 90253 | 2026-10-26 | 4236 | Scott Weaver | WO | 88214 | 20 | 2026-10-26 13:02 | 2026-10-26 14:12 |
| 90255 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88203 | 50 | 2026-10-26 13:23 | 2026-10-26 14:08 |
| 90256 | 2026-10-26 | 4118 | Charlotte Carr | WO | 88197 | 30 | 2026-10-26 13:50 | 2026-10-26 14:14 |
| 90257 | 2026-10-26 | 4302 | Samantha Parker | IND-MTG |   |   | 2026-10-26 13:58 | 2026-10-26 14:18 |
| 90259 | 2026-10-26 | 3984 | Glenda Castillo | IND-MTG |   |   | 2026-10-26 14:02 | 2026-10-26 14:22 |
| 90260 | 2026-10-26 | 4071 | Natalie Tidwell | WO | 88203 | 50 | 2026-10-26 14:10 | 2026-10-26 14:29 |
| 90261 | 2026-10-26 | 4236 | Scott Weaver | WO | 88214 | 40 | 2026-10-26 14:14 | 2026-10-26 14:25 |
| 90263 | 2026-10-26 | 4118 | Charlotte Carr | IND-5S |   |   | 2026-10-26 14:15 | 2026-10-26 14:27 |
| 90265 | 2026-10-26 | 4302 | Samantha Parker | WO | 88197 | 60 | 2026-10-26 14:19 | 2026-10-26 16:12 |
| 90266 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88203 | 60 | 2026-10-26 14:23 | 2026-10-26 16:22 |
| 90267 | 2026-10-26 | 4118 | Charlotte Carr | IND-5S |   |   | 2026-10-26 14:27 | 2026-10-26 14:34 |
| 90268 | 2026-10-26 | 4071 | Natalie Tidwell | IND-5S |   |   | 2026-10-26 14:29 | 2026-10-26 14:33 |
| 90270 | 2026-10-26 | 4302 | Samantha Parker | WO | 88214 | 30 | 2026-10-26 14:42 | 2026-10-26 16:00 |
| 90272 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88219 | 10 | 2026-10-26 14:50 | 2026-10-26 16:20 |
| 90273 | 2026-10-26 | 4302 | Samantha Parker | WO | 88197 | 40 | 2026-10-26 16:02 | 2026-10-26 16:07 |
| 90274 | 2026-10-26 | 4302 | Samantha Parker | WO | 88214 | 30 | 2026-10-26 16:08 | 2026-10-26 17:23 |
| 90275 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88203 | 20 | 2026-10-26 16:22 | 2026-10-26 17:17 |
| 90276 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88219 | 10 | 2026-10-26 17:17 | 2026-10-26 18:42 |
| 90278 | 2026-10-26 | 4302 | Samantha Parker | WO | 88214 | 40 | 2026-10-26 17:23 | 2026-10-26 17:45 |
| 90279 | 2026-10-26 | 4302 | Samantha Parker | WO | 88197 | 50 | 2026-10-26 18:16 | 2026-10-26 18:58 |
| 90280 | 2026-10-26 | 4302 | Samantha Parker | WO | 88214 | 10 | 2026-10-26 18:58 | 2026-10-26 20:17 |
| 90281 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88219 | 10 | 2026-10-26 19:12 | 2026-10-26 19:22 |
| 90283 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88219 | 20 | 2026-10-26 19:24 | 2026-10-26 20:36 |
| 90284 | 2026-10-26 | 4302 | Samantha Parker | WO | 88214 | 20 | 2026-10-26 20:18 | 2026-10-26 21:56 |
| 90285 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88219 | 20 | 2026-10-26 20:36 | 2026-10-26 21:55 |
| 90287 | 2026-10-26 | 3984 | Glenda Castillo | WO | 88203 | 30 | 2026-10-26 21:55 | 2026-10-26 22:27 |
| 90288 | 2026-10-26 | 4302 | Samantha Parker | WO | 88214 | 20 | 2026-10-26 21:56 | 2026-10-26 22:18 |
| 90290 | 2026-10-26 | 4155 | Priya Fontenot | IND-MTG |   |   | 2026-10-26 21:57 | 2026-10-26 22:17 |
| 90292 | 2026-10-26 | 4419 | Rosa Jacobs | IND-MTG |   |   | 2026-10-26 22:00 | 2026-10-26 22:20 |
| 90293 | 2026-10-26 | 4155 | Priya Fontenot | WO | 88203 | 30 | 2026-10-26 22:18 | 2026-10-26 22:52 |
| 90295 | 2026-10-26 | 4302 | Samantha Parker | IND-5S |   |   | 2026-10-26 22:19 | 2026-10-26 22:27 |
| 90297 | 2026-10-26 | 4419 | Rosa Jacobs | IND-TRN |   |   | 2026-10-26 22:20 | 2026-10-26 23:20 |
| 90298 | 2026-10-26 | 3984 | Glenda Castillo | IND-5S |   |   | 2026-10-26 22:29 | 2026-10-26 22:34 |

… (1,577 more rows in the original file)

## mes\_moves\_P11.csv

[Open the file](inputs/mes_moves_P11.csv) · CSV table, 368 KB

| TXN\_ID | TXN\_TIME | WORK\_ORDER | SERIAL | ASSY\_PN | OP | MOVE\_TYPE | BADGE | BENCH | DRIVER\_ID | PAD\_LOT |
|---|---|---|---|---|---|---|---|---|---|---|
| 7715303 | 2026-10-26 06:21:02 | 88197 | RM26-01050 | 710-3000-02 | 40 | MOVE | 4236 |   |   |   |
| 7715305 | 2026-10-26 06:23:52 | 88197 | RM26-01051 | 710-3000-02 | 40 | MOVE | 4236 |   |   |   |
| 7715306 | 2026-10-26 06:26:45 | 88197 | RM26-01052 | 710-3000-02 | 40 | MOVE | 4236 |   |   |   |
| 7715308 | 2026-10-26 06:29:52 | 88197 | RM26-01055 | 710-3000-02 | 40 | MOVE | 4236 |   |   |   |
| 7715312 | 2026-10-26 06:32:32 | 88214 | RM26-01066 | 710-3000-02 | 10 | MOVE | 4118 |   |   |   |
| 7715315 | 2026-10-26 06:32:43 | 88197 | RM26-01056 | 710-3000-02 | 40 | MOVE | 4236 |   |   |   |
| 7715317 | 2026-10-26 06:35:44 | 88197 | RM26-01057 | 710-3000-02 | 40 | MOVE | 4236 |   |   |   |
| 7715321 | 2026-10-26 06:45:17 | 88214 | RM26-01067 | 710-3000-02 | 10 | MOVE | 4118 |   |   |   |
| 7715323 | 2026-10-26 06:53:07 | 88214 | RM26-01072 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715324 | 2026-10-26 06:58:25 | 88214 | RM26-01068 | 710-3000-02 | 10 | MOVE | 4118 |   |   |   |
| 7715326 | 2026-10-26 07:06:22 | 88214 | RM26-01073 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715330 | 2026-10-26 07:11:13 | 88214 | RM26-01069 | 710-3000-02 | 10 | MOVE | 4118 |   |   |   |
| 7715332 | 2026-10-26 07:19:52 | 88214 | RM26-01074 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715334 | 2026-10-26 07:23:53 | 88214 | RM26-01070 | 710-3000-02 | 10 | MOVE | 4118 |   |   |   |
| 7715335 | 2026-10-26 07:33:29 | 88214 | RM26-01075 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715336 | 2026-10-26 07:36:54 | 88214 | RM26-01071 | 710-3000-02 | 10 | MOVE | 4118 |   |   |   |
| 7715338 | 2026-10-26 07:46:44 | 88214 | RM26-01076 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715340 | 2026-10-26 07:59:55 | 88214 | RM26-01077 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715342 | 2026-10-26 08:00:19 | 88197 | RM26-01063 | 710-3000-02 | 20 | MOVE | 4118 | RM-B1 | TD-1 | K2608 |
| 7715344 | 2026-10-26 08:04:43 | 88197 | RM26-01046 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715347 | 2026-10-26 08:16:34 | 88197 | RM26-01047 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715350 | 2026-10-26 08:22:49 | 88197 | RM26-01064 | 710-3000-02 | 20 | MOVE | 4118 | RM-B1 | TD-1 | K2608 |
| 7715352 | 2026-10-26 08:24:42 | 88214 | RM26-01066 | 710-3000-02 | 20 | MOVE | 4236 | RM-B1 | TD-1 | K2608 |
| 7715354 | 2026-10-26 08:28:39 | 88197 | RM26-01048 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715356 | 2026-10-26 08:40:38 | 88197 | RM26-01049 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715358 | 2026-10-26 08:45:19 | 88197 | RM26-01065 | 710-3000-02 | 20 | MOVE | 4118 | RM-B1 | TD-1 | K2608 |
| 7715362 | 2026-10-26 08:47:31 | 88214 | RM26-01067 | 710-3000-02 | 20 | MOVE | 4236 | RM-B1 | TD-1 | K2608 |
| 7715365 | 2026-10-26 08:52:38 | 88197 | RM26-01050 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715366 | 2026-10-26 09:06:30 | 88197 | RM26-01051 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715369 | 2026-10-26 09:10:25 | 88214 | RM26-01072 | 710-3000-02 | 20 | MOVE | 4236 | RM-B1 | TD-1 | K2608 |
| 7715373 | 2026-10-26 09:18:18 | 88197 | RM26-01052 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715375 | 2026-10-26 09:29:58 | 88197 | RM26-01055 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715377 | 2026-10-26 09:32:53 | 88214 | RM26-01068 | 710-3000-02 | 20 | MOVE | 4236 | RM-B1 | TD-1 | K2608 |
| 7715380 | 2026-10-26 09:40:17 | 88197 | RM26-01059 | 710-3000-02 | 30 | MOVE | 4118 |   |   |   |
| 7715381 | 2026-10-26 09:41:47 | 88197 | RM26-01056 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715384 | 2026-10-26 09:53:29 | 88197 | RM26-01057 | 710-3000-02 | 50 | MOVE | 4071 |   |   |   |
| 7715387 | 2026-10-26 10:04:35 | 88197 | RM26-01060 | 710-3000-02 | 30 | MOVE | 4118 |   |   |   |
| 7715388 | 2026-10-26 10:28:21 | 88197 | RM26-01062 | 710-3000-02 | 30 | MOVE | 4236 |   |   |   |
| 7715391 | 2026-10-26 10:42:09 | 88197 | RM26-01041 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715392 | 2026-10-26 10:42:32 | 88197 | RM26-01042 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715395 | 2026-10-26 10:43:00 | 88197 | RM26-01043 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715398 | 2026-10-26 10:43:20 | 88197 | RM26-01044 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715401 | 2026-10-26 10:43:32 | 88197 | RM26-01045 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715405 | 2026-10-26 10:43:57 | 88197 | RM26-01046 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715408 | 2026-10-26 10:44:09 | 88197 | RM26-01047 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715410 | 2026-10-26 10:44:30 | 88197 | RM26-01048 | 710-3000-02 | 60 | MOVE | 4118 |   |   |   |
| 7715414 | 2026-10-26 10:52:26 | 88197 | RM26-01063 | 710-3000-02 | 30 | MOVE | 4236 |   |   |   |
| 7715418 | 2026-10-26 10:55:08 | 88197 | RM26-01058 | 710-3000-02 | 40 | MOVE | 4071 |   |   |   |
| 7715420 | 2026-10-26 10:58:11 | 88197 | RM26-01059 | 710-3000-02 | 40 | MOVE | 4071 |   |   |   |
| 7715421 | 2026-10-26 11:01:10 | 88197 | RM26-01060 | 710-3000-02 | 40 | MOVE | 4071 |   |   |   |
| 7715424 | 2026-10-26 11:01:22 | 88197 | RM26-01061 | 710-3000-02 | 30 | MOVE | 4118 |   |   |   |
| 7715425 | 2026-10-26 11:04:18 | 88197 | RM26-01062 | 710-3000-02 | 40 | MOVE | 4071 |   |   |   |
| 7715428 | 2026-10-26 11:15:54 | 88197 | RM26-01064 | 710-3000-02 | 30 | MOVE | 4236 |   |   |   |
| 7715432 | 2026-10-26 11:21:08 | 88203 | BM26-02218 | 710-4830-01 | 30 | MOVE | 4071 | BM-B1 | TD-5 |   |
| 7715433 | 2026-10-26 11:27:23 | 88214 | RM26-01066 | 710-3000-02 | 30 | MOVE | 4118 |   |   |   |
| 7715437 | 2026-10-26 11:29:56 | 88214 | RM26-01078 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715440 | 2026-10-26 11:35:29 | 88203 | BM26-02219 | 710-4830-01 | 30 | MOVE | 4071 | BM-B1 | TD-5 |   |
| 7715444 | 2026-10-26 11:42:50 | 88214 | RM26-01079 | 710-3000-02 | 10 | MOVE | 4236 |   |   |   |
| 7715445 | 2026-10-26 11:49:32 | 88203 | BM26-02220 | 710-4830-01 | 30 | MOVE | 4071 | BM-B2 | TD-4 |   |

… (4,899 more rows in the original file)

## routing\_cards\_RM-3000\_BM-4830.pdf

[Open the file](inputs/routing_cards_RM-3000_BM-4830.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Quimby Power Systems, Plant 2, San Jose. Controlled copy at the bench.
Page 1
Routing card: RM-3000 rectifier module, 3 kW
Assembly 710-3000-02 Rev 7, 04/22/2026 Cell 7
Op
Operation
Instruction
Tool
Std hr
10
Board set
Control board 610-3001 to chassis rail. Four M3 x 6. Wrist strap
and mat checked at start of shift.
Hand driver
0.20
20
Heat sink
assembly
Wipe sink with IPA. One pad 538-0021 under each TO-247,
shiny side to the device. 8 x 512-0147 (Q1 to Q8), 4 x 512-0163
(D1 to D4). Seat devices against the stop, fit clamp screws M3
finger tight, then torque in the sequence on the sink label.
Torque 0.80 N·m ± 0.08. Scan bench, driver and pad lot to MES.
Torque driver
0.35
30
Through-hole
and bus
6 x 523-0410, 2 x 541-0075, 1 x 530-0118. Watch capacitor
polarity. Solder per IPC-A-610 Class 2. Clean flux at the heat
sink edge.
Iron, 370 C
0.40
40
Hipot
Primary to heat sink and chassis, 2.2 kVdc, 60 s. Trip at 5 mA.
On a fail, tag the unit and set it on the red rack.
HP-1, HP-2
0.05
50
Close-up
2 x 551-0032, cover, rating label, serial label. Check that both
fans turn freely.
Hand driver
0.20
60
Functional and
soak
Load bank to 3.0 kW, 90 min. Check output, fan tach and shelf
comms. Pass moves the unit to the finished goods cage.
FT-1 to FT-3
0.10
Rework after a hipot fail: remove all 12 devices, replace all 12 pads, replace any shorted device, then repeat op 20 and op
40.

--- page 2 of 2 ---
Quimby Power Systems, Plant 2, San Jose. Controlled copy at the bench.
Page 2
Routing card: BM-4830 battery backup module
Assembly 710-4830-01 Rev 4, 08/11/2026 Cell 7
Op
Operation
Instruction
Tool
Std hr
10
Cell load
52 x 560-2170 in 13S4P tray. Check OCV at the load station,
3.55 to 3.65 V. Polarity check with the go/no-go plate.
OCV gauge
0.25
20
Interconnect weld
14 x 547-0052. Weld schedule 22. Change tips at 1,500 welds.
Pull test first piece each shift.
Welder W-3
0.30
30
BMS and
terminals
610-4831 board, 532-0207 harness, 545-0090 fuse, 530-0118
connector. Dress the harness clear of the cell cans. Pack
terminal screws M4.
Torque 1.20 N·m ± 0.12. Scan bench and driver to MES.
Torque driver
0.25
40
Hipot
Pack to enclosure plate, 0.5 kVdc, 60 s. Trip at 2 mA.
HP-1, HP-2
0.05
50
Close-up
570-4832 enclosure with lid, 1 x 551-0032, labels including UN
mark.
Hand driver
0.15
60
Functional and
soak
Charge and discharge step, BMS comms, 90 min. Pass moves
the unit to the finished goods cage.
FT-1 to FT-3
0.10
Rework after a hipot fail: find and clear the leakage path, replace the harness if the insulation is marked, then repeat op
40.
```

## scrap\_tags\_P11.xlsx

[Open the file](inputs/scrap_tags_P11.xlsx) · Excel workbook, 14 KB

**Sheet: Tags**

| Tag no. | Date | Shift | P/N | Qty | Serial (if on a unit) | Cause | Disp | Written by | Remark |
|---|---|---|---|---|---|---|---|---|---|
| 44108 | 2026-10-26 | 1 | 523-0410 | 2 |   | OP | SCRAP | S. Weaver | leads bent at insertion |
| 44109 | 2026-10-26 | 1 | 551-0032 | 1 | RM26-01055 | MAT | SCRAP | S. Weaver | no tach, replaced |
| 44110 | 2026-10-26 | 2 | 547-0052 | 6 |   | PROC | SCRAP | G. Castillo | weld blow-thru, strip burned |
| 44111 | 2026-10-27 | 1 | 710-4830-01 | 1 | BM26-02214 | PROC | SCRAP | N. Tidwell | Weld blow-thru cell 31, pack dead |
| 44112 | 2026-10-27 | 1 | 710-3000-02 | 1 | RM26-01054 | OP | SCRAP | N. Tidwell | Failed hipot 2x in P10. MRB dispo scrap |
| 44113 | 2026-10-27 | 1 | 710-3000-02 | 1 | RM26-01053 | OP | SCRAP | N. Tidwell | Failed hipot 2x in P10. MRB dispo scrap. Ctrl bd pulled, tests OK, back in op 10 bin |
| 44114 | 2026-10-27 | 1 | 710-3000-02 | 1 | RM26-01066 | OP | SCRAP | N. Tidwell | Hipot. solder ball bridged Q4 lead to sink |
| 44115 | 2026-10-27 | 1 | 551-0032 | 1 | RM26-01074 | MAT | SCRAP | S. Weaver | no tach, replaced |
| 44116 | 2026-10-27 | 1 | 512-0147 | 1 |   | OP | SCRAP | C. Carr | dropped, lead broke |
| 44117 | 2026-10-27 | 2 | 610-4831 | 1 | BM26-02224 | MAT | RTV | G. Castillo | no comm at func test, swapped. To MRB cage for supplier |
| 44118 | 2026-10-27 | 3 | 560-2170 | 4 |   | OP | SCRAP | P. Fontenot | wrap torn |
| 44119 | 2026-10-28 | 1 | 710-4830-01 | 1 | BM26-02236 | PROC | SCRAP | N. Tidwell | Hipot, cell can nicked by busbar |
| 44120 | 2026-10-28 | 2 | 532-0207 | 1 | BM26-02245 | OP | SCRAP | G. Castillo | wire nicked, replaced |
| 44121 | 2026-10-28 | 2 | 538-0021 | 9 |   | MAT | SCRAP | S. Parker | stuck together in pack, tore |
| 44122 | 2026-10-29 | 1 | 551-0032 | 1 | RM26-01108 | MAT | SCRAP | C. Carr | no tach, replaced |
| 44123 | 2026-10-29 | 1 | 541-0075 | 1 |   | OP | SCRAP | S. Weaver | dropped, core cracked |
| 44124 | 2026-10-29 | 2 | 560-2170 | 6 |   | MAT | SCRAP | G. Castillo | dented can |
| 44125 | 2026-10-29 | 2 | 551-0032 | 1 | RM26-01115 | MAT | SCRAP | S. Parker | no tach, replaced |
| 44126 | 2026-10-29 | 2 | 610-3001 | 1 | RM26-01130 | UNK | SCRAP | S. Parker | no comm, board swapped |
| 44127 | 2026-10-30 | 1 | 538-0021 | 12 | RM26-01139 | OP | SCRAP | C. Carr | hipot rework, full pad set |
| 44128 | 2026-10-30 | 1 | 512-0147 | 1 | RM26-01139 | OP | SCRAP | C. Carr | solder ball under Q8 lead |
| 44129 | 2026-10-30 | 1 | 530-0118 | 1 |   | OP | SCRAP | S. Weaver | pin pushed back |
| 44130 | 2026-10-30 | 2 | 532-0207 | 1 | BM26-02282 | OP | SCRAP | G. Castillo | wire nicked, replaced |
| 44131 | 2026-10-30 | 2 | 551-0032 | 1 | RM26-01146 | MAT | SCRAP | S. Parker | no tach, replaced |
| 44132 | 2026-10-30 | 3 | 547-0052 | 4 |   | PROC | SCRAP | P. Fontenot | weld blow-thru |
| 44133 | 2026-10-31 | 3 | 560-2170 | 3 |   | OP | SCRAP | P. Fontenot | wrap torn |
| 44134 | 2026-11-02 | 1 | 710-3000-02 | 1 | RM26-01164 | UNK | SCRAP | N. Tidwell | Hipot. flux residue tracked at Q4 |
| 44135 | 2026-11-02 | 1 | 551-0032 | 1 |   | OP | SCRAP | C. Carr | blade broken |
| 44136 | 2026-11-02 | 2 | 610-4831 | 1 | BM26-02293 | MAT | RTV | G. Castillo | no comm at func test, swapped. To MRB cage for supplier |
| 44137 | 2026-11-02 | 2 | 547-0052 | 8 |   | PROC | SCRAP | G. Castillo | weld tip stuck, strips torn |
| 44138 | 2026-11-02 | 2 | 610-4831 | 1 | BM26-02300 | MAT | RTV | G. Castillo | no comm at func test, swapped. To MRB cage for supplier |
| 44139 | 2026-11-03 | 1 | 512-0163 | 2 |   | OP | SCRAP | S. Weaver | leads trimmed wrong side |
| 44140 | 2026-11-03 | 1 | 551-0032 | 1 | RM26-01185 | MAT | SCRAP | C. Carr | no tach, replaced |
| 44141 | 2026-11-03 | 3 | 538-0021 | 7 |   | OP | SCRAP | R. Jacobs | dropped on floor |
| 44142 | 2026-11-04 | 1 | 538-0021 | 12 | RM26-01208 | OP | SCRAP | S. Weaver | hipot rework, full pad set |
| 44143 | 2026-11-04 | 1 | 512-0147 | 1 | RM26-01208 | OP | SCRAP | S. Weaver | solder ball under Q1 lead |
| 44144 | 2026-11-04 | 1 | 551-0032 | 1 | RM26-01203 | MAT | SCRAP | S. Weaver | no tach, replaced |
| 44145 | 2026-11-04 | 1 | 570-4832 | 1 |   | MAT | SCRAP | N. Tidwell | lid warped |
| 44146 | 2026-11-04 | 2 | 610-3001 | 1 | RM26-01219 | UNK | SCRAP | S. Parker | no comm, board swapped |
| 44147 | 2026-11-05 | 1 | 538-0021 | 12 | RM26-01240 | OP | SCRAP | C. Carr | hipot rework, full pad set |
| 44148 | 2026-11-05 | 1 | 512-0147 | 2 | RM26-01240 | OP | SCRAP | C. Carr | pads squeezed out / cut Q3 |
| 44149 | 2026-11-05 | 1 | 523-0410 | 1 |   | OP | SCRAP | C. Carr | reverse polarity, caught at visual |
| 44150 | 2026-11-05 | 2 | 610-4831 | 1 | BM26-02340 | MAT | RTV | G. Castillo | no comm at func test, swapped. To MRB cage for supplier |
| 44151 | 2026-11-05 | 2 | 538-0021 | 12 | RM26-01247 | OP | SCRAP | S. Parker | hipot rework, full pad set |
| 44152 | 2026-11-05 | 2 | 512-0147 | 3 | RM26-01247 | OP | SCRAP | S. Parker | pad pinched, Q7 |
| 44153 | 2026-11-05 | 2 | 560-2170 | 36 |   | OP | SCRAP | G. Castillo | tray dropped at load station |
| 44154 | 2026-11-05 | 3 | 532-0207 | 1 | BM26-02360 | OP | SCRAP | P. Fontenot | wire nicked, replaced |
| 44155 | 2026-11-06 | 1 | 530-0118 | 2 |   | OP | SCRAP | S. Weaver | cross threaded |
| 44156 | 2026-11-06 | 1 | 551-0032 | 1 | RM26-01255 | MAT | SCRAP | S. Weaver | no tach, replaced |
| 44157 | 2026-11-06 | 2 | 538-0021 | 12 | RM26-01269 | OP | SCRAP | S. Parker | hipot rework, full pad set |
| 44158 | 2026-11-06 | 2 | 512-0147 | 4 | RM26-01269 | OP | SCRAP | S. Parker | pad pinched, Q6 |
| 44159 | 2026-11-06 | 3 | 538-0021 | 12 | RM26-01275 | OP | SCRAP | R. Jacobs | hipot rework, full pad set |
| 44160 | 2026-11-06 | 3 | 512-0147 | 4 | RM26-01275 | MAT | SCRAP | R. Jacobs | pad cut thru at tab edge, Q5 |
| 44161 | 2026-11-06 | 3 | 532-0207 | 1 |   | OP | SCRAP | P. Fontenot | latch broke |
| 44162 | 2026-11-09 | 1 | 710-3000-02 | 1 | RM26-01261 | UNK | SCRAP | N. Tidwell | Hipot. pads squeezed out / cut Q4. Ctrl bd pulled, tests OK, back in op 10 bin |
| 44163 | 2026-11-09 | 1 | 710-3000-02 | 1 | RM26-01270 | OP | SCRAP | N. Tidwell | Hipot. pad pinched, Q4, graveyard build |
| 44164 | 2026-11-09 | 1 | 560-2170 | 156 |   | MAT | RTV | N. Tidwell | lot LC-0922 low OCV at incoming check, skid to MRB cage |
| 44165 | 2026-11-09 | 1 | 512-0147 | 2 |   | ESD | SCRAP | S. Weaver | left out of bag, no strap log |
| 44166 | 2026-11-09 | 1 | 710-4830-01 | 1 | BM26-02386 | PROC | SCRAP | N. Tidwell | Hipot, cell can nicked by busbar |

… (93 more rows in the original file)

**Sheet: Codes**

| Cause | Meaning |
|---|---|
| OP | Operator / handling |
| MAT | Material or supplier |
| PROC | Process (weld, solder) |
| ESD | ESD exposure |
| UNK | Not determined |
| Disp | Meaning |
| SCRAP | Scrapped here |
| RTV | Return to vendor, to MRB cage |

## shift\_log\_P11.docx

[Open the file](inputs/shift_log_P11.docx) · Word document, 40 KB

**Cell 7 shift log, P11**

10/26/2026 to 11/22/2026. Shift 1 leads: N. Tidwell. Shift 2: G. Castillo. Shift 3: P. Fontenot. Out = units through op 60 on the shift.

| **Date**  | **Shift** | **RM out** | **BM out** | **Notes**                                                                                                                                                                                                                           |
|-----------|-----------|------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mon 10/26 | 1         | 14         | 0          | P11 start. Five RM in soak rack from Friday, three RM reworked and waiting hipot retest. Startup mtg 20 min. Fan on 01055 no tach, swapped.                                                                                         |
| Mon 10/26 | 2         | 6          | 8          | Welder W-3 sparking, changed tips early. Burned a few strips.                                                                                                                                                                       |
| Mon 10/26 | 3         | 0          | 0          | Rosa Jacobs 2nd week with us, shadowing on RM op 20 and op 30 an hour a night, rest of the time building. Quiet night.                                                                                                              |
| Tue 10/27 | 1         | 23         | 8          | MRB bench cleared: two RM and one BM left from P10 and yesterday's RM, all scrap. One of the RM control boards was good, put it back in the op 10 bin.                                                                              |
| Tue 10/27 | 2         | 0          | 5          | No issues. Label printer out of ribbon, used the one in Cell 5.                                                                                                                                                                     |
| Tue 10/27 | 3         | 0          | 0          | Four cells with torn wrap pulled at load.                                                                                                                                                                                           |
| Wed 10/28 | 1         | 13         | 7          | BM hipot fail scrapped, can nicked. FT-2 rebooted itself once, unit rerun from the start.                                                                                                                                           |
| Wed 10/28 | 2         | 8          | 8          | Pads coming out of the pack stuck together, lost 9 pulling them apart.                                                                                                                                                              |
| Wed 10/28 | 3         | 5          | 0          | Rosa out sick. Priya alone, ran the RM soak rack and stayed on BM otherwise.                                                                                                                                                        |
| Thu 10/29 | 1         | 6          | 15         | Scott went late to lunch, was mid-soak load. 5S audit 92.                                                                                                                                                                           |
| Thu 10/29 | 2         | 13         | 7          | Six dented cans in one tray. Set aside and tagged.                                                                                                                                                                                  |
| Thu 10/29 | 3         | 0          | 0          | Forklift blocked the BM aisle for 20 min. Otherwise good.                                                                                                                                                                           |
| Fri 10/30 | 1         | 8          | 0          | RM hipot fail, solder ball under Q8. Reworked. Short on MTG room so stood up at the board.                                                                                                                                          |
| Fri 10/30 | 2         | 14         | 8          | Harness nicked on one BM, replaced.                                                                                                                                                                                                 |
| Fri 10/30 | 3         | 0          | 7          | RM hipot fail at end of shift, put on red rack for Natalie.                                                                                                                                                                         |
| Sat 10/31 | 3         | 6          | 0          | Overtime night, Rosa and Priya. Three BM failed hipot for leakage, sense harness sitting on the can. Re-dressed them and they passed. Priya late to lunch because of it.                                                            |
| Mon 11/02 | 1         | 7          | 13         | Monday startup. Ran out of 4 mil bags, borrowed a box.                                                                                                                                                                              |
| Mon 11/02 | 2         | 8          | 7          | Weld tip stuck, tore a set of strips. Tips were at 1,460.                                                                                                                                                                           |
| Mon 11/02 | 3         | 6          | 0          | No issues.                                                                                                                                                                                                                          |
| Tue 11/03 | 1         | 7          | 6          | Crib called, TD-2 is due for cal and goes out tomorrow. Two diodes trimmed on the wrong side.                                                                                                                                       |
| Tue 11/03 | 2         | 8          | 0          | BM hipot fail, harness again.                                                                                                                                                                                                       |
| Tue 11/03 | 3         | 0          | 15         | Rosa signed off on op 20 tonight. Dropped a strip of pads on the floor, tagged.                                                                                                                                                     |
| Wed 11/04 | 1         | 20         | 5          | TD-2 went to cal 0800, three to four weeks. Borrowed one off the BM side for RM bench 2 so both benches keep going. BM is fine with the one they have.                                                                              |
| Wed 11/04 | 2         | 5          | 0          | Control board no comm at func, swapped. Good night otherwise.                                                                                                                                                                       |
| Wed 11/04 | 3         | 6          | 0          | One RM failed hipot at 0400. Red rack.                                                                                                                                                                                              |
| Thu 11/05 | 1         | 15         | 14         | Another RM hipot fail this afternoon, also built on 3rd.                                                                                                                                                                            |
| Thu 11/05 | 2         | 6          | 8          | Dropped a full tray at the load station, 36 cells hit the floor. Tagged all of them. Wiped down and restarted.                                                                                                                      |
| Thu 11/05 | 3         | 0          | 0          | RM hipot fail on one that 2nd shift built. Harness replaced on a BM.                                                                                                                                                                |
| Fri 11/06 | 1         | 12         | 8          | Opened pad lot K2611 on bench 1. Two more RM hipot fails, both Rosa's. That makes four of hers this week.                                                                                                                           |
| Fri 11/06 | 2         | 9          | 0          | Glenda left 1950 for a family thing, no lunch taken. One of Scott's failed hipot, so it is not only 3rd.                                                                                                                            |
| Fri 11/06 | 3         | 0          | 14         | Finishing K2608 pads on bench 2 before we open the new lot.                                                                                                                                                                         |
| Mon 11/09 | 1         | 8          | 2          | Charlotte on PTO. 156 cells lot LC-0922 low OCV at incoming check, skid moved to MRB cage, Dylan is sending them back. Scrapped two RM this morning. Pads split at the tab on both.                                                 |
| Mon 11/09 | 2         | 7          | 6          | RM hipot fail, sink had a burr. Dylan says 0410 caps are getting thin.                                                                                                                                                              |
| Mon 11/09 | 3         | 0          | 1          | Opened K2611 on bench 2.                                                                                                                                                                                                            |
| Tue 11/10 | 1         | 15         | 15         | Waited 45 min at the start for stores to find the last of the 0410 caps. Ran out for good before 1400. Scott says whatever is going on with the RMs starts on nights.                                                               |
| Tue 11/10 | 2         | 7          | 0          | Waited 45 min for the 0418 caps to come over. From 1400 today every RM through op 30 gets 0418, deviation DV-2291. Leads are wider, go easy. Samantha stayed to 0130 to clear the red rack. Five RM hipot fails on our shift alone. |
| Tue 11/10 | 3         | 0          | 0          | Two more RM fails. Rosa reworked three from the rack.                                                                                                                                                                               |
| Wed 11/11 | 1         | 7          | 8          | Natalie out at 1145, half day. Morning was all red rack. Graveyard needs somebody sitting with Rosa.                                                                                                                                |
| Wed 11/11 | 2         | 0          | 7          | Opened two for rework. Pads are cut clean through along the edge of the tab. Never saw that on the old lot, maybe K2611 is thin?                                                                                                    |
| Wed 11/11 | 3         | 8          | 0          | Did one off the red rack, then builds. All good.                                                                                                                                                                                    |
| Thu 11/12 | 1         | 19         | 8          | ESD refresher 30 min, all shifts today. Cell 3 was line down for 530-0118 connectors, gave them 40 out of our bin at 1020. Dylan said he would do the transfer.                                                                     |
| Thu 11/12 | 2         | 7          | 7          | ESD refresher. Glenda stayed to 0306 to finish the BM soak backlog.                                                                                                                                                                 |
| Thu 11/12 | 3         | 0          | 7          | ESD refresher. Better night, no RM fails.                                                                                                                                                                                           |
| Fri 11/13 | 1         | 7          | 12         | First skid of P11 RM-3000 went from the FG cage to shipping at 1100. Two RM fails before 0800, one was 2nd shift's and one was Rosa's.                                                                                              |
| Fri 11/13 | 2         | 7          | 6          | 0410 caps back in from stores 2035. 3rd goes back to 0410 at the start of their shift. Send the leftover 0418 back.                                                                                                                 |
| Fri 11/13 | 3         | 8          | 0          | Back on 0410. BM hipot fail, cell nicked by a busbar.                                                                                                                                                                               |
| Sat 11/14 | 1         | 7          | 0          | Saturday OT, Charlotte and Scott. Two RM fails, both Rosa's builds. (SW)                                                                                                                                                            |
| Sun 11/15 | 1         | 14         | 0          | Sunday OT, same two. Three RM fails today and they were all mine, so I looked hard at the pads. New lot feels soft to me. (SW)                                                                                                      |
| Mon 11/16 | 1         | 15         | 7          | Scrapped four RM and a BM at MRB. Dead BMs and the dented cells are going in the e-waste gaylord at dock 2 with the boards, the red can is full. Gaylord is about two thirds full, pickup is the second week of December.           |
| Mon 11/16 | 2         | 0          | 7          | Fan with bearing noise. RM rework on one of Scott's.                                                                                                                                                                                |
| Mon 11/16 | 3         | 8          | 0          | Watched Rosa build a set on bench 2 start to finish. She did it by the card, sequence and all. One of them failed hipot anyway.                                                                                                     |
| Tue 11/17 | 1         | 8          | 12         | Two RM fails. One was Rosa's and one was Charlotte's, and she has been here nine years.                                                                                                                                             |
| Tue 11/17 | 2         | 0          | 6          | One more RM fail, also Charlotte's. Lid scratched on a BM.                                                                                                                                                                          |
| Tue 11/17 | 3         | 0          | 0          | Priya stayed to 0900 to cover BM hipot. Two RM fails at the end, both 2nd shift builds.                                                                                                                                             |
| Wed 11/18 | 1         | 21         | 8          | Scrapped two RM and a BM. BM went in the gaylord with the others. Wrist strap audit: one board handled without a strap, pulled.                                                                                                     |
| Wed 11/18 | 2         | 0          | 8          | Quiet. Soak rack full all night.                                                                                                                                                                                                    |
| Wed 11/18 | 3         | 0          | 8          | No RM fails tonight.                                                                                                                                                                                                                |
| Thu 11/19 | 1         | 21         | 6          | Returned a box of chokes. One RM fail.                                                                                                                                                                                              |
| Thu 11/19 | 2         | 8          | 7          | Second skid of RM-3000 to shipping at 1530.                                                                                                                                                                                         |
| Thu 11/19 | 3         | 7          | 0          | No issues.                                                                                                                                                                                                                          |
| Fri 11/20 | 1         | 14         | 8          | RM hipot fail, flux under Q2. Crib says TD-2 is now 12/02.                                                                                                                                                                          |
| Fri 11/20 | 2         | 0          | 8          | RM fail, red rack. Wrong harness routing on a BM, tie cut a wire.                                                                                                                                                                   |
| Fri 11/20 | 3         | 6          | 0          | Two RM fails. Dylan counts in the morning, bins squared up for him.                                                                                                                                                                 |
| Sat 11/21 | 1         | 7          | 0          | Saturday OT. Dylan counted at 0645 before we started. Reworked one RM. Two RM still on the red rack for Monday MRB. Period done.                                                                                                    |

## test\_results\_P11.csv

[Open the file](inputs/test_results_P11.csv) · CSV table, 139 KB

| REC\_NO | SERIAL | ASSY\_PN | TEST | TESTER | TEST\_TIME | RESULT | READING | UNITS | FAIL\_CODE | BADGE |
|---|---|---|---|---|---|---|---|---|---|---|
| 310529 | BM26-02207 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-26 16:16:12 | PASS |   |   |   | 3984 |
| 310531 | BM26-02208 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-26 16:16:35 | PASS |   |   |   | 3984 |
| 310534 | BM26-02209 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-26 16:16:52 | PASS |   |   |   | 3984 |
| 310537 | BM26-02210 | 710-4830-01 | FUNC/SOAK | FT-1 | 2026-10-26 16:17:01 | PASS |   |   |   | 3984 |
| 310539 | BM26-02211 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-26 16:17:24 | PASS |   |   |   | 3984 |
| 310540 | BM26-02212 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-26 16:17:45 | PASS |   |   |   | 3984 |
| 310542 | BM26-02213 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-26 16:18:06 | PASS |   |   |   | 3984 |
| 310486 | BM26-02215 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 12:04:50 | PASS | 1.33 | mA |   | 4071 |
| 310544 | BM26-02215 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-26 16:18:32 | PASS |   |   |   | 3984 |
| 310487 | BM26-02216 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 12:07:26 | PASS | 1.10 | mA |   | 4071 |
| 310619 | BM26-02216 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 10:46:15 | PASS |   |   |   | 4071 |
| 310489 | BM26-02217 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 12:10:42 | PASS | 1.27 | mA |   | 4071 |
| 310622 | BM26-02217 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-27 10:46:21 | PASS |   |   |   | 4071 |
| 310491 | BM26-02218 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 12:13:36 | PASS | 1.33 | mA |   | 4071 |
| 310624 | BM26-02218 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-27 10:46:45 | PASS |   |   |   | 4071 |
| 310493 | BM26-02219 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 12:16:22 | PASS | 1.43 | mA |   | 4071 |
| 310626 | BM26-02219 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-27 10:47:04 | PASS |   |   |   | 4071 |
| 310508 | BM26-02220 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 12:19:18 | PASS | 1.47 | mA |   | 4071 |
| 310627 | BM26-02220 | 710-4830-01 | FUNC/SOAK | FT-1 | 2026-10-27 10:47:25 | PASS |   |   |   | 4071 |
| 310559 | BM26-02221 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 22:55:43 | PASS | 1.33 | mA |   | 4155 |
| 310629 | BM26-02221 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 10:47:48 | PASS |   |   |   | 4071 |
| 310560 | BM26-02222 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 22:58:47 | PASS | 0.92 | mA |   | 4155 |
| 310631 | BM26-02222 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 10:48:14 | PASS |   |   |   | 4071 |
| 310563 | BM26-02223 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 23:01:33 | PASS | 0.41 | mA |   | 4155 |
| 310632 | BM26-02223 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 10:48:31 | PASS |   |   |   | 4071 |
| 310564 | BM26-02224 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-26 23:04:37 | PASS | 1.25 | mA |   | 4155 |
| 310679 | BM26-02224 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 15:40:14 | FAIL |   |   | BMS COMM | 3984 |
| 310776 | BM26-02224 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-28 09:52:04 | PASS |   |   |   | 4071 |
| 310567 | BM26-02225 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 04:16:42 | PASS | 0.37 | mA |   | 4155 |
| 310682 | BM26-02225 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 19:09:11 | PASS |   |   |   | 3984 |
| 310568 | BM26-02226 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 04:19:42 | PASS | 1.08 | mA |   | 4155 |
| 310683 | BM26-02226 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 19:09:21 | PASS |   |   |   | 3984 |
| 310570 | BM26-02227 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 04:22:43 | PASS | 1.08 | mA |   | 4155 |
| 310686 | BM26-02227 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-27 19:09:49 | PASS |   |   |   | 3984 |
| 310571 | BM26-02228 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 04:25:41 | PASS | 1.26 | mA |   | 4155 |
| 310687 | BM26-02228 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 19:10:14 | PASS |   |   |   | 3984 |
| 310572 | BM26-02229 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 04:28:35 | PASS | 1.04 | mA |   | 4155 |
| 310689 | BM26-02229 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-27 19:10:35 | PASS |   |   |   | 3984 |
| 310573 | BM26-02230 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 04:31:41 | PASS | 1.51 | mA |   | 4155 |
| 310777 | BM26-02230 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-28 10:15:08 | PASS |   |   |   | 4071 |
| 310657 | BM26-02231 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 14:16:39 | PASS | 0.55 | mA |   | 4071 |
| 310778 | BM26-02231 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-28 10:15:28 | PASS |   |   |   | 4071 |
| 310660 | BM26-02232 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 14:19:54 | PASS | 1.13 | mA |   | 4071 |
| 310779 | BM26-02232 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-28 10:15:41 | PASS |   |   |   | 4071 |
| 310661 | BM26-02233 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 14:22:41 | PASS | 1.10 | mA |   | 4071 |
| 310781 | BM26-02233 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-28 10:16:10 | PASS |   |   |   | 4071 |
| 310664 | BM26-02234 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 14:25:36 | PASS | 1.53 | mA |   | 4071 |
| 310783 | BM26-02234 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-28 10:16:23 | PASS |   |   |   | 4071 |
| 310665 | BM26-02235 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 14:28:47 | PASS | 1.02 | mA |   | 4071 |
| 310784 | BM26-02235 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-28 10:16:55 | PASS |   |   |   | 4071 |
| 310666 | BM26-02236 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-27 14:31:47 | FAIL | &gt;50 | mA | LEAK HI | 4071 |
| 310701 | BM26-02237 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-28 03:44:45 | PASS | 1.38 | mA |   | 4155 |
| 310831 | BM26-02237 | 710-4830-01 | FUNC/SOAK | FT-2 | 2026-10-28 16:26:07 | PASS |   |   |   | 3984 |
| 310704 | BM26-02238 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-28 03:48:04 | PASS | 0.36 | mA |   | 4155 |
| 310834 | BM26-02238 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-28 16:26:27 | PASS |   |   |   | 3984 |
| 310706 | BM26-02239 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-28 03:51:08 | PASS | 0.54 | mA |   | 4155 |
| 310836 | BM26-02239 | 710-4830-01 | FUNC/SOAK | FT-1 | 2026-10-28 16:26:50 | PASS |   |   |   | 3984 |
| 310709 | BM26-02240 | 710-4830-01 | HIPOT 0.5kVdc | HP-2 | 2026-10-28 03:54:21 | PASS | 0.33 | mA |   | 4155 |
| 310837 | BM26-02240 | 710-4830-01 | FUNC/SOAK | FT-3 | 2026-10-28 16:27:06 | PASS |   |   |   | 3984 |

… (1,625 more rows in the original file)

## timeclock\_P11.xlsx

[Open the file](inputs/timeclock_P11.xlsx) · Excel workbook, 14 KB

**Sheet: Punches**

| Plant 2 / Dept 2740 / Cell 7   Time clock detail   10/26/2026 - 11/22/2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Badge | Name | Shift | Shift date | Day | In | Meal out | Meal in | Out | Pay code | Pay hrs |
| 4118 | Charlotte Carr | 1 | 2026-10-26 | Mon | 05:59 | 10:29 | 11:01 | 14:35 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-10-27 | Tue | 05:57 | 10:13 | 10:43 | 14:32 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-10-28 | Wed | 06:00 | 10:21 | 10:52 | 14:33 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-10-29 | Thu | 05:58 | 09:54 | 10:26 | 14:30 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-10-30 | Fri | 06:00 | 10:38 | 11:08 | 14:32 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-02 | Mon | 06:00 | 10:00 | 10:30 | 14:30 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-03 | Tue | 05:58 | 10:42 | 11:15 | 14:31 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-04 | Wed | 06:01 | 10:09 | 10:39 | 14:30 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-05 | Thu | 05:57 | 10:25 | 10:56 | 14:27 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-06 | Fri | 06:00 | 10:11 | 10:41 | 14:36 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-09 | Mon |   |   |   |   | PTO | 8 |
| 4118 | Charlotte Carr | 1 | 2026-11-10 | Tue | 05:57 | 10:38 | 11:08 | 14:31 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-11 | Wed | 06:01 | 10:28 | 10:58 | 14:32 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-12 | Thu | 05:59 | 10:19 | 10:49 | 14:33 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-13 | Fri | 06:01 | 10:35 | 11:07 | 14:37 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-14 | Sat | 06:00 | 10:32 | 11:02 | 14:33 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-15 | Sun | 06:00 | 10:42 | 11:13 | 14:31 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-16 | Mon | 05:57 | 10:35 | 11:05 | 14:27 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-17 | Tue | 06:00 | 10:19 | 10:47 | 14:29 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-18 | Wed | 06:01 | 10:01 | 10:31 | 14:34 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-19 | Thu | 05:58 | 10:38 | 11:08 | 14:27 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-20 | Fri | 05:59 | 09:53 | 10:25 | 14:35 |   |   |
| 4118 | Charlotte Carr | 1 | 2026-11-21 | Sat | 05:58 | 09:53 | 10:23 | 14:30 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-10-26 | Mon | 05:59 | 10:10 | 10:42 | 14:34 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-10-27 | Tue | 06:00 | 10:15 | 10:48 | 14:34 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-10-28 | Wed | 06:02 | 10:38 | 11:09 | 14:33 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-10-29 | Thu | 06:00 | 10:35 | 11:05 | 14:30 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-10-30 | Fri | 06:00 | 10:44 | 11:15 | 14:34 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-02 | Mon | 05:58 | 09:52 | 10:25 | 14:32 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-03 | Tue | 06:00 | 10:57 | 11:28 | 14:29 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-04 | Wed | 06:01 | 10:25 | 10:56 | 14:32 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-05 | Thu | 06:00 | 10:19 | 10:50 | 14:31 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-06 | Fri | 06:00 | 09:46 | 10:16 | 14:30 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-09 | Mon | 05:58 | 10:34 | 11:04 | 14:32 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-10 | Tue | 05:59 | 10:19 | 10:51 | 14:33 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-11 | Wed | 05:59 |   |   | 11:44 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-12 | Thu | 05:57 | 10:12 | 10:45 | 14:31 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-13 | Fri | 05:58 | 10:32 | 11:02 | 14:29 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-16 | Mon | 05:58 | 09:50 | 10:21 | 14:33 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-17 | Tue | 06:01 | 09:58 | 10:28 | 14:31 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-18 | Wed | 06:01 | 10:04 | 10:34 | 14:35 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-19 | Thu | 06:01 | 10:06 | 10:37 | 14:35 |   |   |
| 4071 | Natalie Tidwell | 1 | 2026-11-20 | Fri | 06:00 | 09:46 | 10:19 | 14:33 |   |   |
| 4236 | Scott Weaver | 1 | 2026-10-26 | Mon | 05:57 | 09:58 | 10:28 | 14:26 |   |   |
| 4236 | Scott Weaver | 1 | 2026-10-27 | Tue | 06:02 | 09:48 | 10:18 | 14:34 |   |   |
| 4236 | Scott Weaver | 1 | 2026-10-28 | Wed | 05:59 | 10:40 | 11:10 | 14:35 |   |   |
| 4236 | Scott Weaver | 1 | 2026-10-29 | Thu | 05:58 | 11:10 | 11:40 | 14:30 |   |   |
| 4236 | Scott Weaver | 1 | 2026-10-30 | Fri | 06:00 | 09:53 | 10:24 | 14:37 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-02 | Mon | 06:00 | 09:53 | 10:26 | 14:33 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-03 | Tue | 06:01 | 10:29 | 10:59 | 14:31 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-04 | Wed | 06:00 | 10:22 | 10:52 | 14:29 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-05 | Thu | 06:00 | 10:39 | 11:10 | 14:34 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-06 | Fri | 06:00 | 10:28 | 10:59 | 14:31 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-09 | Mon | 05:59 | 09:53 | 10:23 | 14:32 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-10 | Tue | 05:58 | 09:54 | 10:24 | 14:27 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-11 | Wed | 06:02 | 10:37 | 11:07 | 14:32 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-12 | Thu | 05:58 | 10:24 | 10:54 | 14:28 |   |   |
| 4236 | Scott Weaver | 1 | 2026-11-13 | Fri | 06:00 | 10:19 | 10:49 | 14:33 |   |   |

… (90 more rows in the original file)

**Sheet: Roster**

| Badge | Name | Classification | Shift | Sched hours | Hire date | Meal waiver, shift of 6 h or less | 2nd meal waiver, shift of 12 h or less |
|---|---|---|---|---|---|---|---|
| 4071 | Natalie Tidwell | Assembler III, lead | 1 (0600-1430) | 5 x 8 | 03/14/2011 | Y | Y |
| 4118 | Charlotte Carr | Assembler II | 1 (0600-1430) | 5 x 8 | 08/02/2017 | N | N |
| 4236 | Scott Weaver | Assembler III | 1 (0600-1430) | 5 x 8 | 05/19/2014 | Y | Y |
| 3984 | Glenda Castillo | Assembler III, lead | 2 (1400-2230) | 5 x 8 | 10/07/2009 | N | Y |
| 4302 | Samantha Parker | Assembler II | 2 (1400-2230) | 5 x 8 | 01/11/2021 | Y | Y |
| 4155 | Priya Fontenot | Assembler II, lead | 3 (2200-0630) | 5 x 8 | 06/24/2019 | Y | N |
| 4419 | Rosa Jacobs | Assembler I | 3 (2200-0630) | 5 x 8 | 10/19/2026 | N | N |

## torque\_driver\_checks\_P11.pdf

[Open the file](inputs/torque_driver_checks_P11.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Quimby Power Systems, Plant 2, San Jose. Controlled copy at the bench.
Page 1
Torque driver daily check
Form MFG-F-0231 Rev B Cell 7 Week of 10/26/2026
Check each driver on the bench analyzer at the start of first shift. Three pulls. OK if all three are within 6% of the setting.
Settings are locked; only the tool crib changes them.
Date
Driver
Home bench
Setting
Units
Read 1
Read 2
Read 3
OK?
By
10/26
TD-1
RM-B1
0.80
N·m
0.80
0.79
0.78
OK
NT
10/26
TD-2
RM-B2
0.80
N·m
0.82
0.78
0.80
OK
NT
10/26
TD-4
BM-B2
1.20
N·m
1.23
1.17
1.20
OK
NT
10/26
TD-5
BM-B1
10.6
in·lb
10.7
10.3
10.5
OK
NT
10/27
TD-1
RM-B1
0.80
N·m
0.81
0.80
0.81
OK
NT
10/27
TD-2
RM-B2
0.80
N·m
0.78
0.79
0.78
OK
NT
10/27
TD-4
BM-B2
1.20
N·m
1.20
1.23
1.21
OK
NT
10/27
TD-5
BM-B1
10.6
in·lb
10.8
10.5
10.7
OK
NT
10/28
TD-1
RM-B1
0.80
N·m
0.78
0.79
0.81
OK
NT
10/28
TD-2
RM-B2
0.80
N·m
0.81
0.80
0.78
OK
NT
10/28
TD-4
BM-B2
1.20
N·m
1.18
1.18
1.19
OK
NT
10/28
TD-5
BM-B1
10.6
in·lb
10.8
10.4
10.8
OK
NT
10/29
TD-1
RM-B1
0.80
N·m
0.82
0.78
0.79
OK
NT
10/29
TD-2
RM-B2
0.80
N·m
0.80
0.78
0.80
OK
NT
10/29
TD-4
BM-B2
1.20
N·m
1.23
1.17
1.21
OK
NT
10/29
TD-5
BM-B1
10.6
in·lb
10.4
10.6
10.8
OK
NT
10/30
TD-1
RM-B1
0.80
N·m
0.79
0.78
0.78
OK
NT
10/30
TD-2
RM-B2
0.80
N·m
0.80
0.78
0.78
OK
NT
10/30
TD-4
BM-B2
1.20
N·m
1.20
1.23
1.19
OK
NT
10/30
TD-5
BM-B1
10.6
in·lb
10.5
10.7
10.4
OK
NT

--- page 2 of 4 ---
Quimby Power Systems, Plant 2, San Jose. Controlled copy at the bench.
Page 2
Torque driver daily check
Form MFG-F-0231 Rev B Cell 7 Week of 11/02/2026
Check each driver on the bench analyzer at the start of first shift. Three pulls. OK if all three are within 6% of the setting.
Settings are locked; only the tool crib changes them.
Date
Driver
Home bench
Setting
Units
Read 1
Read 2
Read 3
OK?
By
11/02
TD-1
RM-B1
0.80
N·m
0.80
0.79
0.80
OK
NT
11/02
TD-2
RM-B2
0.80
N·m
0.82
0.78
0.80
OK
NT
11/02
TD-4
BM-B2
1.20
N·m
1.21
1.18
1.18
OK
NT
11/02
TD-5
BM-B1
10.6
in·lb
10.9
10.9
10.4
OK
NT
11/03
TD-1
RM-B1
0.80
N·m
0.81
0.82
0.79
OK
NT
11/03
TD-2
RM-B2
0.80
N·m
0.80
0.78
0.79
OK
NT
11/03
TD-4
BM-B2
1.20
N·m
1.21
1.21
1.22
OK
NT
11/03
TD-5
BM-B1
10.6
in·lb
10.4
10.5
10.8
OK
NT
11/04
TD-1
RM-B1
0.80
N·m
0.80
0.80
0.80
OK
NT
11/04
TD-2
RM-B2
0.80
N·m
0.82
0.80
0.78
OK
NT
11/04
TD-4
BM-B2
1.20
N·m
1.22
1.19
1.20
OK
NT
11/04
TD-5
BM-B1
10.6
in·lb
10.4
10.6
10.5
OK
NT
11/05
TD-1
RM-B1
0.80
N·m
0.78
0.81
0.78
OK
NT
11/05
TD-2
RM-B2
out
for
cal
NT
11/05
TD-4
BM-B2
1.20
N·m
1.22
1.17
1.22
OK
NT
11/05
TD-5
BM-B1
10.6
in·lb
10.8
10.6
10.7
OK
NT
11/06
TD-1
RM-B1
0.80
N·m
0.79
0.81
0.80
OK
NT
11/06
TD-2
RM-B2
out
for
cal
NT
11/06
TD-4
BM-B2
1.20
N·m
1.18
1.23
1.19
OK
NT
11/06
TD-5
BM-B1
10.6
in·lb
10.5
10.8
10.5
OK
NT

--- page 3 of 4 ---
Quimby Power Systems, Plant 2, San Jose. Controlled copy at the bench.
Page 3
Torque driver daily check
Form MFG-F-0231 Rev B Cell 7 Week of 11/09/2026
Check each driver on the bench analyzer at the start of first shift. Three pulls. OK if all three are within 6% of the setting.
Settings are locked; only the tool crib changes them.
Date
Driver
Home bench
Setting
Units
Read 1
Read 2
Read 3
OK?
By
11/09
TD-1
RM-B1
0.80
N·m
0.81
0.79
0.82
OK
NT
11/09
TD-2
RM-B2
out
for
cal
NT
11/09
TD-4
BM-B2
1.20
N·m
1.18
1.17
1.23
OK
NT
11/09
TD-5
BM-B1
10.6
in·lb
10.4
10.9
10.9
OK
NT
11/10
TD-1
RM-B1
0.80
N·m
0.80
0.78
0.78
OK
NT
11/10
TD-2
RM-B2
out
for
cal
NT
11/10
TD-4
BM-B2
1.20
N·m
1.18
1.19
1.21
OK
NT
11/10
TD-5
BM-B1
10.6
in·lb
10.9
10.5
10.4
OK
NT
11/11
TD-1
RM-B1
0.80
N·m
0.80
0.78
0.78
OK
NT
11/11
TD-2
RM-B2
out
for
cal
NT
11/11
TD-4
BM-B2
1.20
N·m
1.20
1.21
1.17
OK
NT
11/11
TD-5
BM-B1
10.6
in·lb
10.6
10.7
10.8
OK
NT
11/12
TD-1
RM-B1
0.80
N·m
0.79
0.82
0.79
OK
NT
11/12
TD-2
RM-B2
out
for
cal
NT
11/12
TD-4
BM-B2
1.20
N·m
1.21
1.22
1.23
OK
NT
11/12
TD-5
BM-B1
10.6
in·lb
10.6
10.4
10.3
OK
NT
11/13
TD-1
RM-B1
0.80
N·m
0.80
0.79
0.81
OK
NT
11/13
TD-2
RM-B2
out
for
cal
NT
11/13
TD-4
BM-B2
1.20
N·m
1.17
1.22
1.18
OK
NT
11/13
TD-5
BM-B1
10.6
in·lb
10.3
10.4
10.6
OK
NT
11/14
TD-1
RM-B1
0.80
N·m
0.80
0.79
0.79
OK
SW
11/14
TD-2
RM-B2
out
for
cal
SW
11/14
TD-4
BM-B2
1.20
N·m
1.20
1.23
1.20
OK
SW
11/14
TD-5
BM-B1
10.6
in·lb
10.9
10.3
10.9
OK
SW
11/15
TD-1
RM-B1
0.80
N·m
0.82
0.80
0.80
OK
SW
11/15
TD-2
RM-B2
out
for
cal
SW
11/15
TD-4
BM-B2
1.20
N·m
1.20
1.23
1.17
OK
SW
11/15
TD-5
BM-B1
10.6
in·lb
10.7
10.6
10.5
OK
SW

--- page 4 of 4 ---
Quimby Power Systems, Plant 2, San Jose. Controlled copy at the bench.
Page 4
Torque driver daily check
Form MFG-F-0231 Rev B Cell 7 Week of 11/16/2026
Check each driver on the bench analyzer at the start of first shift. Three pulls. OK if all three are within 6% of the setting.
Settings are locked; only the tool crib changes them.
Date
Driver
Home bench
Setting
Units
Read 1
Read 2
Read 3
OK?
By
11/16
TD-1
RM-B1
0.80
N·m
0.81
0.81
0.78
OK
NT
11/16
TD-2
RM-B2
out
for
cal
NT
11/16
TD-4
BM-B2
1.20
N·m
1.21
1.20
1.20
OK
NT
11/16
TD-5
BM-B1
10.6
in·lb
10.7
10.3
10.7
OK
NT
11/17
TD-1
RM-B1
0.80
N·m
0.79
0.82
0.79
OK
NT
11/17
TD-2
RM-B2
out
for
cal
NT
11/17
TD-4
BM-B2
1.20
N·m
1.22
1.22
1.21
OK
NT
11/17
TD-5
BM-B1
10.6
in·lb
10.8
10.3
10.7
OK
NT
11/18
TD-1
RM-B1
0.80
N·m
0.81
0.81
0.80
OK
NT
11/18
TD-2
RM-B2
out
for
cal
NT
11/18
TD-4
BM-B2
1.20
N·m
1.17
1.18
1.21
OK
NT
11/18
TD-5
BM-B1
10.6
in·lb
10.4
10.3
10.5
OK
NT
11/19
TD-1
RM-B1
0.80
N·m
0.80
0.80
0.78
OK
NT
11/19
TD-2
RM-B2
out
for
cal
NT
11/19
TD-4
BM-B2
1.20
N·m
1.22
1.19
1.22
OK
NT
11/19
TD-5
BM-B1
10.6
in·lb
10.3
10.9
10.7
OK
NT
11/20
TD-1
RM-B1
0.80
N·m
0.82
0.82
0.81
OK
NT
11/20
TD-2
RM-B2
out
for
cal
NT
11/20
TD-4
BM-B2
1.20
N·m
1.17
1.19
1.18
OK
NT
11/20
TD-5
BM-B1
10.6
in·lb
10.8
10.4
10.4
OK
NT
11/21
TD-1
RM-B1
0.80
N·m
0.78
0.78
0.82
OK
SW
11/21
TD-2
RM-B2
out
for
cal
SW
11/21
TD-4
BM-B2
1.20
N·m
1.23
1.19
1.22
OK
SW
11/21
TD-5
BM-B1
10.6
in·lb
10.6
10.6
10.5
OK
SW
```
