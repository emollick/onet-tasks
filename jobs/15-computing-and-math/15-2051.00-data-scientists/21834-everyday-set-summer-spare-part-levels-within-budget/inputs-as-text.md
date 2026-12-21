# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MPS-07\_Rotable\_Spares\_Levels\_RevC.pdf

[Open the file](inputs/MPS-07_Rotable_Spares_Levels_RevC.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
PALO VERDE AIRLINES  |  Technical Operations
MPS-07 Rev C
Uncontrolled when printed
Page 1
Material Planning Standard MPS-07
Rotable Spares: Levels and Measures
Revision
Effective
Owner
Approved
C
12 August 2024
Natalie White, Manager, Rotable
Planning
Guadalupe Harris, VP Technical
Operations
1. Scope
This standard covers repairable components (rotables) for the E170 and E175 fleets. All spares are held as one
pool at PHX main stores and issued to every station from there. Expendables and engines are outside its scope.
2. Terms
Term
Meaning
Level
Spares owned for a part, wherever they are: on the shelf plus in repair, less open shortages.
Interchangeable dash numbers are one part and share one level.
Turn time
Calendar days from the date a unit is removed from the aircraft to the date it, or its exchange, is
received at PHX stores. It includes the wait to ship.
Units in repair
Units removed and not yet received back, at any one time. Its long-run mean is daily demand
multiplied by mean turn time.
Shortage
A demand waiting for a spare because units in repair exceed the level. Expected shortage is the mean
number waiting at any one time.
Fill rate
Probability that a demand finds a spare on the shelf, i.e. that units in repair are at or below level minus
1.
QPA
Quantity per aircraft.
3. Essentiality
Essentiality follows the MEL. The priority weight is applied to shortages whenever parts are added together.
Code
MEL position
Priority weight
NO-GO
No dispatch relief, or relief unusable in normal operation
1.00
GO-IF
Dispatch allowed with conditions or a short repair interval
0.30
GO
Cabin or convenience item, no effect on dispatch
0.05
4. Demand
4.1 A removal counts as demand on the pool if its reason code is UNS, SCH or CON. ROB and MOD removals
do not count (Appendix A).
4.2 The removal rate is counted removals divided by unit hours. Unit hours are flight hours of the aircraft type or
types the part is effective on, multiplied by QPA. The rate window is the latest 24 full months.
4.3 Parts marked HOT SEASON = Y fail more often in Phoenix summer heat. For a summer level review, their
rate uses only the June, July and August removals and hours inside the 24-month window. All other parts use
every month.
4.4 Summer demand is the rate multiplied by planned June to August unit hours, spread evenly over the 92
days.

--- page 2 of 2 ---
PALO VERDE AIRLINES  |  Technical Operations
MPS-07 Rev C
Uncontrolled when printed
Page 2
5. Turn time
Mean turn time is the plain average over all repair orders closed in the 24-month window, for all months and all
shop findings, with interchangeable dash numbers combined. Open orders are left out.
6. Setting levels
6.1 For each part, units in repair are taken as Poisson with the mean from sections 4 and 5.
6.2 The level is the smallest whole number that gives the part a fill rate of 95% or better. Each part is set on its
own. The rule is the same for every essentiality code and every price.
6.3 Where spares owned already exceed the level, no purchase is made. Surplus is not sold between annual
reviews.
7. Purchases
Purchases for a season count toward the level only if the supplier lead time, counted in calendar days from PO
release, puts the unit in PHX stores on or before the first day of the season. Summer starts June 1.
Appendix A. Removal reason codes
Code
Use
Counts as demand
UNS
Unscheduled removal for a reported defect
Yes
SCH
Scheduled removal, hard time or capacity check
Yes
CON
Convenience swap during troubleshooting. Unit still goes to the shop for test
Yes
ROB
Robbed to clear a shortage on another aircraft. The first removal has already been
counted, and no repair order is raised
No
MOD
Service bulletin campaign. The vendor supplies a loaner, so the pool is not drawn on
No
Appendix B. Extract fields
File
Notes
Removals
One line per unit removed. PART_NO is as marked on the unit, so old dash numbers appear. SN_ON
is blank where the position was still open at extract. RO_NO links to the repair order.
Repair orders
STATUS is CLOSED, IN SHOP or AWAIT SHIP. Shop findings: REPAIRED, OVERHAULED, NFF (no
fault found), BER-EXCH (beyond economic repair, replaced by a vendor exchange unit under the
repair contract, so the pool does not shrink).
Spares status
Month-end position at PHX. SPARES_OWNED = ON_SHELF + IN_REPAIR - OPEN_SHORTAGE.
Old and current dash numbers are on separate lines.
```

## fleet\_flight\_hours.xlsx

[Open the file](inputs/fleet_flight_hours.xlsx) · Excel workbook, 14 KB

**Sheet: Actual FH by tail**

| Revenue and non-revenue flight hours by tail, Mar 2024 to Feb 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TAIL | TYPE | Mar-24 | Apr-24 | May-24 | Jun-24 | Jul-24 | Aug-24 | Sep-24 | Oct-24 | Nov-24 | Dec-24 | Jan-25 | Feb-25 | Mar-25 | Apr-25 |
| N401PV | E175 | 268.3 | 262.2 | 259.2 | 257.6 | 271.7 | 258.6 | 248.5 | 274.2 | 238.5 | 249.2 | 251.7 | 234.1 | 269.9 | 244.8 |
| N402PV | E175 | 270.6 | 255.3 | 226.7 | 262.9 | 277.9 | 275.2 | 226.8 | 248.7 | 231.9 | 246.5 | 259.4 | 219.4 | 267.8 | 270.5 |
| N403PV | E175 | 258.9 | 286.4 | 274.2 | 253 | 279.8 | 282.2 | 245.1 | 265 | 244.2 | 267.5 | 264.5 | 221.1 | 271.3 | 251.4 |
| N404PV | E175 | 261.5 | 256.6 | 281.4 | 281.2 | 273.6 | 267.9 | 244.3 | 276.8 | 239.3 | 253.7 | 249.9 | 228.1 | 265.4 | 242.2 |
| N405PV | E175 | 249.3 | 262.9 | 238.7 | 240.6 | 274 | 259.9 | 249.9 | 287 | 233.9 | 249.1 | 247.9 | 235.8 | 265.7 | 255.1 |
| N406PV | E175 | 269.6 | 249.6 | 261.4 | 241.1 | 261.3 | 278.9 | 218.7 | 267.3 | 221.6 | 268.7 | 233.7 | 239.5 | 270.3 | 236.2 |
| N407PV | E175 | 259.1 | 239.9 | 281.4 | 268.6 | 293.4 | 273.7 | 238.2 | 250.8 | 237.5 | 258.1 | 240 | 225.8 | 248 | 246.6 |
| N408PV | E175 | 268 | 259 | 252.3 | 277.7 | 270.4 | 271.3 | 232.6 | 238.3 | 263.1 | 250.8 | 249 | 229.2 | 261.8 | 250.8 |
| N409PV | E175 | 282.6 | 256 | 271 | 282.5 | 291.4 | 287.3 | 241.5 | 276.7 | 228.3 | 270.2 | 251.8 | 240.7 | 296 | 279.1 |
| N410PV | E175 | 264.7 | 258.5 | 250.7 | 248.3 | 276.1 | 258.9 | 225.3 | 262.5 | 244.3 | 263.8 | 231.8 | 221.3 | 253.6 | 245.4 |
| N411PV | E175 | 261.5 | 268.5 | 262 | 272.1 | 274.2 | 290.8 | 247.4 | 224.5 | 235.8 | 230.1 | 201.3 | 222.9 | 288 | 258.7 |
| N412PV | E175 | 252.9 | 265.3 | 253.3 | 287.2 | 259.2 | 271.4 | 247.6 | 236.8 | 268.3 | 278.7 | 238.9 | 239.4 | 273.9 | 220.9 |
| N413PV | E175 | 260.1 | 252.5 | 236.9 | 294.3 | 293.4 | 287.3 | 256.8 | 257 | 248 | 254.4 | 242.4 | 230.3 | 290.6 | 265.9 |
| N414PV | E175 | 262.5 | 254.8 | 260 | 272.5 | 254.2 | 269.9 | 236 | 267.8 | 234.7 | 266.2 | 265.7 | 225.7 | 259.4 | 260.7 |
| N415PV | E175 | 287.2 | 245.2 | 278.8 | 293.6 | 282.6 | 281.8 | 274.3 | 252.7 | 237.1 | 238.8 | 245.7 | 248.3 | 282.5 | 244.6 |
| N416PV | E175 | 275.8 | 284.5 | 271.7 | 271.7 | 252.8 | 279.3 | 221.2 | 235.6 | 256.6 | 268 | 243.1 | 208 | 262.8 | 248.4 |
| N417PV | E175 | 284.7 | 273.1 | 278.9 | 263.8 | 286.5 | 271.5 | 242.4 | 250.7 | 227.6 | 237.5 | 0 | 0 | 271.5 | 272.2 |
| N418PV | E175 | 275.2 | 231.1 | 282.7 | 279.8 | 299.2 | 267.7 | 243.7 | 239.6 | 279.3 | 255.5 | 266.5 | 221.4 | 270.7 | 234.3 |
| N419PV | E175 | 256.1 | 253.7 | 248.3 | 251.7 | 277.9 | 286.8 | 226.8 | 255.5 | 236.3 | 244.1 | 256.6 | 223.1 | 290.4 | 246.9 |
| N420PV | E175 | 282.5 | 245.1 | 262.6 | 245.2 | 288.6 | 257.2 | 223.1 | 254.6 | 260 | 236.4 | 230.4 | 220.2 | 251.7 | 263.4 |
| N421PV | E175 | 271.9 | 257.6 | 265.5 | 271.6 | 307.9 | 257.9 | 226.5 | 241.2 | 227.1 | 268.6 | 256.2 | 217.5 | 247.8 | 253 |
| N422PV | E175 | 280.4 | 252.3 | 250.6 | 242.7 | 272.6 | 273 | 246.5 | 254.1 | 230 | 257.1 | 244.6 | 245.9 | 295.9 | 256.1 |
| N423PV | E175 | 257.6 | 244.5 | 259.7 | 262.7 | 282.2 | 273.4 | 229.1 | 256.4 | 227 | 249.3 | 241.1 | 203.4 | 269.7 | 260.1 |
| N424PV | E175 | 266.2 | 251.8 | 271.2 | 246.1 | 285.7 | 277.1 | 251.5 | 260.8 | 236.3 | 254.3 | 253.7 | 235.1 | 271.4 | 236.5 |
| N425PV | E175 | 249.2 | 249 | 281.6 | 265.4 | 282.8 | 299.8 | 269.4 | 254 | 241.8 | 240.1 | 235.7 | 235 | 274.2 | 259.6 |
| N426PV | E175 | 244.1 | 266.2 | 262.4 | 275.5 | 252.6 | 268 | 239.5 | 243.3 | 214.7 | 253.2 | 257.2 | 234.4 | 259.5 | 257.8 |
| N427PV | E175 | 260.4 | 257.4 | 276.3 | 300.1 | 276.2 | 272.8 | 250.4 | 274.3 | 244.7 | 278.9 | 232.1 | 227.3 | 265.4 | 269.2 |
| N428PV | E175 | 283.5 | 254.6 | 279 | 257.3 | 265.6 | 276.6 | 238.1 | 264.9 | 248.6 | 244.9 | 246.1 | 225.2 | 281.8 | 249 |
| N429PV | E175 | 275 | 246.2 | 239.3 | 249.5 | 288.8 | 262.1 | 245.8 | 258.4 | 253.4 | 253.2 | 251.8 | 218.4 | 263 | 243.5 |
| N430PV | E175 | 282.4 | 256.4 | 273.5 | 301.6 | 275.1 | 268 | 264.2 | 262.4 | 254.1 | 250.8 | 271 | 251.2 | 276.7 | 267.7 |
| N431PV | E175 | 259.4 | 253.2 | 229.7 | 289 | 282.5 | 290.2 | 274.7 | 255.7 | 220.8 | 245.3 | 228.8 | 223.3 | 269.5 | 229.6 |
| N432PV | E175 | 295.6 | 286.1 | 282.3 | 281.4 | 268.3 | 295.2 | 246.9 | 254.5 | 241.2 | 259.3 | 239.2 | 228.6 | 252.3 | 252.7 |
| N433PV | E175 | 291.3 | 248.4 | 264.4 | 263.2 | 301.5 | 244.1 | 238.6 | 248 | 254 | 266.6 | 263.9 | 209.7 | 279.4 | 253.8 |
| N434PV | E175 | 265.4 | 236.2 | 252.2 | 257.2 | 260 | 280 | 238.9 | 227.6 | 254.5 | 256.4 | 249.9 | 231 | 277.6 | 258.5 |
| N435PV | E175 | 269.9 | 240.8 | 238.4 | 266.7 | 277.3 | 262.7 | 248.9 | 246.4 | 252.5 | 247.7 | 244.6 | 242 | 306.3 | 243.7 |
| N436PV | E175 | 247 | 252.1 | 265.3 | 268.1 | 251.5 | 266.5 | 258.6 | 263.2 | 244 | 245.4 | 253.6 | 222.3 | 251.1 | 246.6 |
| N437PV | E175 | 267.1 | 262.6 | 280.7 | 263.6 | 252 | 269.3 | 247.9 | 257 | 262.8 | 262.5 | 256.1 | 215.7 | 281.1 | 287.7 |
| N438PV | E175 | 0 | 0 | 0 | 0 | 0 | 0 | 234.5 | 252 | 254.1 | 242.8 | 247.6 | 216.2 | 285.1 | 290.8 |
| N439PV | E175 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 251.5 |
| N440PV | E175 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| N701PV | E170 | 245.3 | 234 | 194.8 | 212.7 | 239.6 | 236.7 | 213.8 | 211 | 208.4 | 221.7 | 0 | 0 | 0 | 0 |
| N702PV | E170 | 235.1 | 212.3 | 230.9 | 224.9 | 229.9 | 234 | 217.4 | 207.9 | 200.6 | 212.1 | 204.2 | 181 | 235.1 | 209.3 |
| N703PV | E170 | 217.9 | 219.1 | 219 | 225.3 | 227.5 | 204.3 | 202.9 | 186 | 207.5 | 205.5 | 195.3 | 188.2 | 225.9 | 197.1 |
| N704PV | E170 | 221.8 | 220.7 | 239.4 | 227.1 | 232.7 | 214.7 | 212 | 209 | 212.6 | 213.5 | 222.8 | 169.7 | 218.9 | 224.4 |
| N705PV | E170 | 234.9 | 204.3 | 210 | 235.6 | 242.1 | 222.2 | 192.8 | 193.8 | 195.5 | 187.7 | 211.7 | 183.9 | 228.5 | 236 |
| N706PV | E170 | 209 | 210.8 | 215.6 | 226.8 | 234.6 | 224.2 | 218.3 | 186.9 | 203.3 | 205.6 | 204.8 | 192.8 | 211.4 | 206.5 |
| N707PV | E170 | 220 | 207.6 | 215.7 | 217.9 | 240.6 | 221.9 | 200.5 | 197.9 | 202.7 | 203.5 | 201.3 | 201.4 | 227 | 219.9 |
| N708PV | E170 | 214.3 | 215.9 | 209.7 | 238.8 | 221.2 | 198.5 | 197.2 | 188.5 | 202.9 | 226.5 | 210.5 | 176.4 | 213.2 | 234.9 |
| N709PV | E170 | 223.2 | 202.9 | 217.5 | 225.9 | 260.9 | 216.2 | 204.1 | 0 | 208.2 | 226.3 | 197.8 | 181.9 | 202.5 | 203.1 |
| N710PV | E170 | 242.4 | 188.2 | 214.2 | 227.4 | 226.4 | 216.8 | 204.7 | 211.8 | 202.4 | 191.9 | 201.7 | 181.5 | 215.9 | 216.7 |
| N711PV | E170 | 205.8 | 216.5 | 211.9 | 220.1 | 209 | 215.7 | 205.2 | 222.2 | 214.4 | 213.1 | 201.2 | 181.8 | 227.5 | 211.1 |
| N712PV | E170 | 230.6 | 228.8 | 214 | 216.3 | 226.8 | 230.4 | 212.7 | 225.6 | 216.9 | 228 | 218.5 | 197.4 | 203.8 | 212.5 |
| N713PV | E170 | 226.7 | 185.1 | 210.2 | 219.1 | 218.6 | 229.3 | 218.9 | 206.2 | 190.6 | 237.9 | 198.3 | 177.5 | 225.5 | 219 |
| N714PV | E170 | 213.9 | 230.3 | 217.7 | 223.1 | 240.3 | 238 | 219.8 | 215.7 | 196.6 | 207.7 | 209 | 196.5 | 239.7 | 218.9 |
| TOTAL |   | 13058.4 | 12452.1 | 12724.9 | 13048.1 | 13471 | 13217.2 | 12160.5 | 12358.8 | 12090.5 | 12644.7 | 11820.6 | 10826.5 | 13194 | 12714.9 |
| 0.0 = not in service that month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N438PV entered service Sep 2024; N439PV Apr 2025; N440PV Oct 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N701PV returned to lessor Dec 2024; N703PV Aug 2025. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more rows and more columns in the original file)

**Sheet: Summer 2026 plan**

| Planned flying, summer 2026 schedule (Network Planning release 3, 02-Mar-2026) |   |   |   |   |   |
|---|---|---|---|---|---|
| MONTH | E175 TAILS | E175 FH | E170 TAILS | E170 FH | DAYS |
| Jun-26 | 44 | 11960 | 10 | 2250 | 30 |
| Jul-26 | 45 | 12640 | 9 | 2080 | 31 |
| Aug-26 | 46 | 12690 | 8 | 1810 | 31 |
| TOTAL |   | 37290 |   | 6140 | 92 |

## removals\_2024-03\_to\_2026-02.csv

[Open the file](inputs/removals_2024-03_to_2026-02.csv) · CSV table, 153 KB

| removal\_id | date\_removed | tail | station | ata | part\_no | sn\_off | sn\_on | reason | discrepancy | ro\_no |
|---|---|---|---|---|---|---|---|---|---|---|
| RM200114 | 2024-03-01 | N412PV | ELP | 52-71 | PSM-5270-1 | PS7027 | PS3156 | UNS | DOOR MSG INTERMITTENT | RO041208 |
| RM200117 | 2024-03-01 | N423PV | SLC | 32-43 | WST0915-1 | WS7418 | WS8481 | UNS | ERRATIC SIGNAL | RO041210 |
| RM200120 | 2024-03-01 | N709PV | PHX | 25-32 | CFM2541-1 | CF2856 | CF2798 | UNS | LEAKS WATER | RO041213 |
| RM200123 | 2024-03-02 | N407PV | PHX | 25-32 | CFM2541-1 | CF8076 | CF7998 | UNS | WILL NOT BREW | RO041216 |
| RM200126 | 2024-03-02 | N413PV | PHX | 21-51 | 782140-3 | 783594 | 788209 | UNS | ACM SEIZED | RO041217 |
| RM200129 | 2024-03-02 | N433PV | DFW | 24-12 | GCU1172-6 | GC4029 | GC5068 | UNS | GCU FAULT MSG | RO041220 |
| RM200132 | 2024-03-02 | N433PV | PHX | 34-41 | WXR-880-4 | WX6541 | WX3364 | UNS | NO TARGETS | RO041223 |
| RM200135 | 2024-03-02 | N706PV | PHX | 28-41 | FQP-170-01 | FQ6705 | FQ5028 | UNS | FUEL QTY DASHED | RO041224 |
| RM200138 | 2024-03-02 | N706PV | SLC | 32-43 | WST0915-1 | WS9727 | WS2135 | UNS | ERRATIC SIGNAL | RO041226 |
| RM200141 | 2024-03-03 | N406PV | SAN | 33-42 | LLB3340-2 | LL3678 | LL5696 | ROB | ROB TO N413PV |   |
| RM200144 | 2024-03-03 | N437PV | ABQ | 24-36 | BTY-27-44A | BT3691 | BT1143 | CON | SWAPPED FOR T/S | RO041229 |
| RM200147 | 2024-03-04 | N402PV | PHX | 29-11 | EDP5044-8 | ED2473 | ED8428 | UNS | LEAKING BEYOND LIMITS | RO041232 |
| RM200150 | 2024-03-04 | N428PV | PHX | 21-31 | CPC-7130-11 | CP1955 | CP6626 | UNS | CABIN ALT FLUCTUATES | RO041233 |
| RM200153 | 2024-03-04 | N429PV | PHX | 25-32 | CFM2541-1 | CF1213 | CF3055 | UNS | WILL NOT BREW | RO041236 |
| RM200156 | 2024-03-04 | N713PV | PHX | 27-61 | SPC6422-9 | SP4935 | SP5078 | UNS | SPOILER FAULT MSG | RO041238 |
| RM200159 | 2024-03-05 | N418PV | SLC | 34-43 | TCS-9400-2 | TC6544 | TC2804 | UNS | TCAS FAIL MSG | RO041240 |
| RM200162 | 2024-03-05 | N434PV | PHX | 28-21 | FBP1940-2 | FB4426 | FB5502 | UNS | LOW PRESS MSG | RO041241 |
| RM200165 | 2024-03-05 | N706PV | PHX | 27-61 | SPC6422-9 | SP9378 | SP1988 | UNS | LEAKING BEYOND LIMITS | RO041243 |
| RM200168 | 2024-03-06 | N404PV | PHX | 36-12 | FAV7730-1 | FA7704 | FA9696 | CON | SWAPPED FOR T/S | RO041246 |
| RM200171 | 2024-03-06 | N433PV | SAN | 24-36 | BTY-27-44A | BT2204 | BT1033 | UNS | BATT TEMP HIGH | RO041248 |
| RM200174 | 2024-03-07 | N404PV | PHX | 27-52 | SFE-2116-3 | SF9229 | SF7323 | UNS | FLAP FAIL MSG | RO041249 |
| RM200177 | 2024-03-07 | N409PV | TUS | 36-11 | BSV7716-2 | BS5036 | BS9720 | UNS | STUCK CLOSED | RO041250 |
| RM200180 | 2024-03-07 | N429PV | TUS | 25-32 | CFM2541-1 | CF2908 | CF5495 | UNS | LEAKS WATER | RO041251 |
| RM200183 | 2024-03-08 | N429PV | SAN | 25-32 | CFM2541-1 | CF7186 | CF5626 | UNS | LEAKS WATER | RO041254 |
| RM200186 | 2024-03-09 | N416PV | PHX | 33-42 | LLB3340-2 | LL7420 | LL5981 | UNS | INOP | RO041255 |
| RM200189 | 2024-03-09 | N432PV | PHX | 23-12 | VHF-900-012 | VH8762 | VH7165 | UNS | STATIC ON RX | RO041258 |
| RM200192 | 2024-03-09 | N703PV | TUS | 80-11 | ATS8010-4 | AT1180 | AT7836 | UNS | SLOW START | RO041261 |
| RM200195 | 2024-03-10 | N409PV | PHX | 49-61 | AFC-4960-5 | AF6787 | AF1417 | UNS | FAULT CODE | RO041264 |
| RM200198 | 2024-03-10 | N703PV | PHX | 36-11 | BSV7716-2 | BS3745 | BS9553 | UNS | STUCK CLOSED | RO041267 |
| RM200201 | 2024-03-11 | N415PV | PHX | 32-43 | WST0915-1 | WS5097 | WS3657 | UNS | ANTISKID FAIL | RO041269 |
| RM200204 | 2024-03-12 | N405PV | TUS | 29-11 | EDP5044-8 | ED8598 | ED2411 | CON | SWAPPED FOR T/S | RO041270 |
| RM200207 | 2024-03-12 | N420PV | DFW | 21-53 | FCV4410-02 | FC8965 | FC1710 | UNS | LOW AIRFLOW | RO041271 |
| RM200210 | 2024-03-12 | N422PV | PHX | 25-32 | CFM2541-1 | CF7144 | CF1298 | UNS | LEAKS WATER | RO041272 |
| RM200213 | 2024-03-12 | N423PV | SLC | 21-25 | RF2208-1 | RF7153 | RF8945 | UNS | INOP | RO041274 |
| RM200216 | 2024-03-12 | N704PV | LAS | 28-21 | FBP1940-2 | FB3968 | FB7503 | UNS | INOP | RO041276 |
| RM200219 | 2024-03-13 | N409PV | TUS | 24-11 | IDG-40-118 | ID9230 | ID3541 | UNS | IDG OVHT MSG | RO041277 |
| RM200222 | 2024-03-15 | N401PV | TUS | 22-11 | SVO-3345-2 | SV9347 | SV6622 | UNS | AP FAIL MSG | RO041278 |
| RM200225 | 2024-03-15 | N428PV | PHX | 23-51 | ACP2650-3 | AC8424 | AC8085 | UNS | SELECTOR STUCK | RO041280 |
| RM200228 | 2024-03-16 | N429PV | LAS | 32-42 | BCU4470-6 | BC5747 | BC2091 | UNS | BRAKE FAIL MSG | RO041283 |
| RM200231 | 2024-03-16 | N433PV | PHX | 29-12 | EMP5060-4 | EM4287 | EM4181 | UNS | LEAKING BEYOND LIMITS | RO041286 |
| RM200234 | 2024-03-16 | N704PV | PHX | 29-11 | EDP5044-8 | ED7529 | ED8870 | SCH | HARD TIME DUE | RO041287 |
| RM200237 | 2024-03-16 | N707PV | PHX | 24-36 | BTY-27-44A | BT8487 | BT5732 | UNS | FAILED CAPACITY CK | RO041288 |
| RM200240 | 2024-03-16 | N713PV | PHX | 34-15 | ADP2015-12 | AD5980 | AD3444 | UNS | IAS MISCOMPARE | RO041290 |
| RM200243 | 2024-03-17 | N431PV | ABQ | 34-15 | ADP2015-12 | AD9521 | AD9850 | UNS | PROBE HEAT FAIL | RO041292 |
| RM200246 | 2024-03-18 | N430PV | DFW | 73-21 | FDC-7300-22 | FD5587 | FD5630 | UNS | FADEC FAULT MSG | RO041294 |
| RM200249 | 2024-03-18 | N435PV | PHX | 34-41 | WXR-880-4 | WX4114 | WX6027 | UNS | WXR FAIL FLAG | RO041297 |
| RM200252 | 2024-03-18 | N702PV | SAN | 21-53 | FCV4410-02 | FC6743 | FC5669 | CON | SWAPPED FOR T/S | RO041300 |
| RM200255 | 2024-03-20 | N402PV | PHX | 32-43 | WST0915-1 | WS6616 | WS8819 | UNS | ANTISKID FAIL | RO041303 |
| RM200258 | 2024-03-20 | N407PV | SAN | 24-36 | BTY-27-44A | BT4631 | BT6208 | UNS | BATT TEMP HIGH | RO041304 |
| RM200261 | 2024-03-20 | N426PV | ELP | 30-41 | WHC-3021-2 | WH5363 | WH5893 | UNS | WSHLD HEAT FAIL | RO041307 |
| RM200264 | 2024-03-20 | N705PV | ABQ | 80-11 | ATS8010-4 | AT8745 | AT3328 | UNS | NO ROTATION | RO041309 |
| RM200267 | 2024-03-20 | N706PV | PHX | 28-21 | FBP1940-2 | FB6999 | FB1505 | CON | SWAPPED FOR T/S | RO041312 |
| RM200270 | 2024-03-20 | N710PV | SLC | 32-42 | BCU4470-6 | BC1011 | BC1982 | UNS | BRAKE FAIL MSG | RO041313 |
| RM200273 | 2024-03-21 | N408PV | PHX | 34-43 | TCS-9400-2 | TC7308 | TC8679 | UNS | FAILED SELF TEST | RO041315 |
| RM200276 | 2024-03-21 | N432PV | PHX | 21-51 | 782140-5 | 785025 | 781111 | UNS | CAS MSG PACK FAIL | RO041316 |
| RM200279 | 2024-03-22 | N423PV | PHX | 36-11 | BSV7716-2 | BS9697 | BS1635 | UNS | BLEED FAIL MSG | RO041317 |
| RM200282 | 2024-03-22 | N433PV | SLC | 25-32 | CFM2541-1 | CF5368 | CF6069 | UNS | LEAKS WATER | RO041320 |
| RM200285 | 2024-03-23 | N401PV | ELP | 25-31 | OVN2530-2 | OV8415 | OV1770 | UNS | DOOR LATCH | RO041321 |
| RM200288 | 2024-03-23 | N406PV | PHX | 24-11 | IDG-40-118 | ID9389 | ID5906 | UNS | IDG OVHT MSG | RO041323 |

… (1,717 more rows in the original file)

## repair\_orders\_2024-03\_to\_2026-02.csv

[Open the file](inputs/repair_orders_2024-03_to_2026-02.csv) · CSV table, 150 KB

| ro\_no | part\_no | serial\_no | vendor | date\_shipped | date\_received | status | shop\_finding | invoice\_usd |
|---|---|---|---|---|---|---|---|---|
| RO041208 | PSM-5270-1 | PS7027 | Halvorsen Avionics | 2024-03-02 | 2024-03-27 | CLOSED | REPAIRED | 3599.11 |
| RO041210 | WST0915-1 | WS7418 | Mogollon Landing Systems | 2024-03-04 | 2024-03-21 | CLOSED | REPAIRED | 549.29 |
| RO041213 | CFM2541-1 | CF2856 | Pima Component Services | 2024-03-05 | 2024-03-28 | CLOSED | BER-EXCH | 2627.61 |
| RO041216 | CFM2541-1 | CF8076 | Pima Component Services | 2024-03-04 | 2024-03-24 | CLOSED | REPAIRED | 645.16 |
| RO041217 | 782140-3 | 783594 | Crestline Air Systems | 2024-03-04 | 2024-03-29 | CLOSED | REPAIRED | 15292.26 |
| RO041220 | GCU1172-6 | GC4029 | Tri-Valley Power Repair | 2024-03-03 | 2024-04-08 | CLOSED | NFF | 800.85 |
| RO041223 | WXR-880-4 | WX6541 | Halvorsen Avionics | 2024-03-04 | 2024-03-28 | CLOSED | REPAIRED | 9749.52 |
| RO041224 | FQP-170-01 | FQ6705 | Halvorsen Avionics | 2024-03-04 | 2024-04-15 | CLOSED | REPAIRED | 5034.61 |
| RO041226 | WST0915-1 | WS9727 | Mogollon Landing Systems | 2024-03-07 | 2024-04-03 | CLOSED | OVERHAULED | 863.55 |
| RO041229 | BTY-27-44A | BT3691 | Desert Cell Battery | 2024-03-06 | 2024-03-30 | CLOSED | NFF | 174.03 |
| RO041232 | EDP5044-8 | ED2473 | Pima Component Services | 2024-03-06 | 2024-05-02 | CLOSED | REPAIRED | 6208.13 |
| RO041233 | CPC-7130-11 | CP1955 | Halvorsen Avionics | 2024-03-05 | 2024-04-13 | CLOSED | REPAIRED | 5321.71 |
| RO041236 | CFM2541-1 | CF1213 | Pima Component Services | 2024-03-05 | 2024-03-26 | CLOSED | REPAIRED | 838.05 |
| RO041238 | SPC6422-9 | SP4935 | Norwick Actuation | 2024-03-08 | 2024-04-04 | CLOSED | BER-EXCH | 19827.65 |
| RO041240 | TCS-9400-2 | TC6544 | Halvorsen Avionics | 2024-03-08 | 2024-04-09 | CLOSED | NFF | 1190.98 |
| RO041241 | FBP1940-2 | FB4426 | Pima Component Services | 2024-03-07 | 2024-04-02 | CLOSED | REPAIRED | 2135.42 |
| RO041243 | SPC6422-9 | SP9378 | Norwick Actuation | 2024-03-07 | 2024-04-16 | CLOSED | REPAIRED | 5327.94 |
| RO041246 | FAV7730-1 | FA7704 | Crestline Air Systems | 2024-03-09 | 2024-03-29 | CLOSED | NFF | 392.77 |
| RO041248 | BTY-27-44A | BT2204 | Desert Cell Battery | 2024-03-07 | 2024-03-22 | CLOSED | OVERHAULED | 1917.75 |
| RO041249 | SFE-2116-3 | SF9229 | Norwick Actuation | 2024-03-08 | 2024-04-03 | CLOSED | REPAIRED | 6723.93 |
| RO041250 | BSV7716-2 | BS5036 | Crestline Air Systems | 2024-03-08 | 2024-04-09 | CLOSED | BER-EXCH | 8720.94 |
| RO041251 | CFM2541-1 | CF2908 | Pima Component Services | 2024-03-11 | 2024-03-21 | CLOSED | REPAIRED | 724.67 |
| RO041254 | CFM2541-1 | CF7186 | Pima Component Services | 2024-03-10 | 2024-03-25 | CLOSED | REPAIRED | 791.58 |
| RO041255 | LLB3340-2 | LL7420 | Pima Component Services | 2024-03-11 | 2024-04-03 | CLOSED | NFF | 110.93 |
| RO041258 | VHF-900-012 | VH8762 | Halvorsen Avionics | 2024-03-13 | 2024-03-29 | CLOSED | REPAIRED | 2851.67 |
| RO041261 | ATS8010-4 | AT1180 | Tempe Turbine Accessories | 2024-03-12 | 2024-03-30 | CLOSED | REPAIRED | 5186.96 |
| RO041264 | AFC-4960-5 | AF6787 | Halvorsen Avionics | 2024-03-11 | 2024-04-24 | CLOSED | REPAIRED | 9334.29 |
| RO041267 | BSV7716-2 | BS3745 | Crestline Air Systems | 2024-03-11 | 2024-04-09 | CLOSED | REPAIRED | 2450.4 |
| RO041269 | WST0915-1 | WS5097 | Mogollon Landing Systems | 2024-03-14 | 2024-03-26 | CLOSED | REPAIRED | 500.88 |
| RO041270 | EDP5044-8 | ED8598 | Pima Component Services | 2024-03-14 | 2024-05-16 | CLOSED | NFF | 1308.98 |
| RO041271 | FCV4410-02 | FC8965 | Crestline Air Systems | 2024-03-17 | 2024-03-29 | CLOSED | REPAIRED | 4272.15 |
| RO041272 | CFM2541-1 | CF7144 | Pima Component Services | 2024-03-17 | 2024-03-29 | CLOSED | REPAIRED | 710.61 |
| RO041274 | RF2208-1 | RF7153 | Pima Component Services | 2024-03-16 | 2024-04-18 | CLOSED | REPAIRED | 1409.35 |
| RO041276 | FBP1940-2 | FB3968 | Pima Component Services | 2024-03-13 | 2024-04-19 | CLOSED | REPAIRED | 1849.05 |
| RO041277 | IDG-40-118 | ID9230 | Tri-Valley Power Repair | 2024-03-14 | 2024-05-25 | CLOSED | REPAIRED | 16782.83 |
| RO041278 | SVO-3345-2 | SV9347 | Halvorsen Avionics | 2024-03-17 | 2024-04-18 | CLOSED | REPAIRED | 2554.66 |
| RO041280 | ACP2650-3 | AC8424 | Halvorsen Avionics | 2024-03-17 | 2024-04-12 | CLOSED | REPAIRED | 1369.93 |
| RO041283 | BCU4470-6 | BC5747 | Mogollon Landing Systems | 2024-03-19 | 2024-05-13 | CLOSED | REPAIRED | 6401.8 |
| RO041286 | EMP5060-4 | EM4287 | Pima Component Services | 2024-03-17 | 2024-04-24 | CLOSED | REPAIRED | 6116.05 |
| RO041287 | EDP5044-8 | ED7529 | Pima Component Services | 2024-03-18 | 2024-04-12 | CLOSED | OVERHAULED | 13466.7 |
| RO041288 | BTY-27-44A | BT8487 | Desert Cell Battery | 2024-03-19 | 2024-04-06 | CLOSED | REPAIRED | 1104.56 |
| RO041290 | ADP2015-12 | AD5980 | Halvorsen Avionics | 2024-03-20 | 2024-05-05 | CLOSED | REPAIRED | 6333.85 |
| RO041292 | ADP2015-12 | AD9521 | Halvorsen Avionics | 2024-03-18 | 2024-04-28 | CLOSED | REPAIRED | 5790.86 |
| RO041294 | FDC-7300-22 | FD5587 | Tempe Turbine Accessories | 2024-03-22 | 2024-05-27 | CLOSED | OVERHAULED | 37652.5 |
| RO041297 | WXR-880-4 | WX4114 | Halvorsen Avionics | 2024-03-22 | 2024-04-22 | CLOSED | REPAIRED | 8387.44 |
| RO041300 | FCV4410-02 | FC6743 | Crestline Air Systems | 2024-03-20 | 2024-04-16 | CLOSED | REPAIRED | 3298.01 |
| RO041303 | WST0915-1 | WS6616 | Mogollon Landing Systems | 2024-03-21 | 2024-04-10 | CLOSED | REPAIRED | 514.44 |
| RO041304 | BTY-27-44A | BT4631 | Desert Cell Battery | 2024-03-21 | 2024-04-10 | CLOSED | REPAIRED | 926.09 |
| RO041307 | WHC-3021-2 | WH5363 | Halvorsen Avionics | 2024-03-22 | 2024-04-25 | CLOSED | REPAIRED | 1956.54 |
| RO041309 | ATS8010-4 | AT8745 | Tempe Turbine Accessories | 2024-03-22 | 2024-04-22 | CLOSED | REPAIRED | 5091.06 |
| RO041312 | FBP1940-2 | FB6999 | Pima Component Services | 2024-03-23 | 2024-05-28 | CLOSED | REPAIRED | 2475.24 |
| RO041313 | BCU4470-6 | BC1011 | Mogollon Landing Systems | 2024-03-23 | 2024-04-20 | CLOSED | REPAIRED | 7192.95 |
| RO041315 | TCS-9400-2 | TC7308 | Halvorsen Avionics | 2024-03-23 | 2024-05-02 | CLOSED | NFF | 1107.05 |
| RO041316 | 782140-5 | 785025 | Crestline Air Systems | 2024-03-22 | 2024-04-26 | CLOSED | REPAIRED | 14379.25 |
| RO041317 | BSV7716-2 | BS9697 | Crestline Air Systems | 2024-03-23 | 2024-04-20 | CLOSED | REPAIRED | 3131.14 |
| RO041320 | CFM2541-1 | CF5368 | Pima Component Services | 2024-03-27 | 2024-04-28 | CLOSED | NFF | 145.78 |
| RO041321 | OVN2530-2 | OV8415 | Pima Component Services | 2024-03-25 | 2024-04-21 | CLOSED | REPAIRED | 1042.92 |
| RO041323 | IDG-40-118 | ID9389 | Tri-Valley Power Repair | 2024-03-24 | 2024-06-05 | CLOSED | REPAIRED | 15055.46 |
| RO041325 | FAV7730-1 | FA1114 | Crestline Air Systems | 2024-03-28 | 2024-05-15 | CLOSED | REPAIRED | 2502.87 |

… (1,607 more rows in the original file)

## rotable\_parts\_master.xlsx

[Open the file](inputs/rotable_parts_master.xlsx) · Excel workbook, 9 KB

**Sheet: Parts**

| Rotable Parts Master: E-Jet pool, PHX main stores (extract 06-Mar-2026) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| PART NO | DESCRIPTION | ATA | QPA | EFFECTIVITY | ESSENTIALITY | HOT SEASON | REPAIR VENDOR |
| 782140-5 | AIR CYCLE MACHINE | 21-51 | 2 | ALL | GO-IF | Y | Crestline Air Systems |
| FCV4410-02 | VALVE, PACK FLOW CONTROL | 21-53 | 2 | ALL | GO-IF | Y | Crestline Air Systems |
| RF2208-1 | FAN, CABIN RECIRCULATION | 21-25 | 2 | ALL | GO-IF | Y | Pima Component Services |
| CPC-7130-11 | CONTROLLER, CABIN PRESSURE | 21-31 | 1 | ALL | GO-IF | N | Halvorsen Avionics |
| OFV6021-4 | VALVE, CABIN OUTFLOW | 21-32 | 1 | ALL | NO-GO | N | Crestline Air Systems |
| SVO-3345-2 | SERVO, AUTOPILOT | 22-11 | 3 | ALL | GO-IF | N | Halvorsen Avionics |
| VHF-900-017 | TRANSCEIVER, VHF COMM | 23-12 | 3 | ALL | GO-IF | N | Halvorsen Avionics |
| ACP2650-3 | PANEL, AUDIO CONTROL | 23-51 | 3 | ALL | NO-GO | N | Halvorsen Avionics |
| IDG-40-118 | GENERATOR, INTEGRATED DRIVE | 24-11 | 2 | ALL | GO-IF | Y | Tri-Valley Power Repair |
| GCU1172-6 | UNIT, GENERATOR CONTROL | 24-12 | 3 | ALL | GO-IF | N | Tri-Valley Power Repair |
| BTY-27-44A | BATTERY, MAIN NICAD 44AH | 24-36 | 2 | ALL | NO-GO | Y | Desert Cell Battery |
| TRU3390-1 | RECTIFIER UNIT, TRANSFORMER | 24-32 | 3 | ALL | GO-IF | N | Tri-Valley Power Repair |
| FDC-5518-2 | CONTROL UNIT, FIRE DETECTION | 26-11 | 1 | ALL | NO-GO | N | Halvorsen Avionics |
| PDU8804-7 | POWER DRIVE UNIT, FLAP | 27-51 | 1 | ALL | NO-GO | N | Norwick Actuation |
| SFE-2116-3 | ELECTRONIC UNIT, SLAT/FLAP CONTROL | 27-52 | 2 | ALL | NO-GO | N | Norwick Actuation |
| EPC6407-5 | ACTUATOR, ELEVATOR PCU | 27-31 | 4 | ALL | NO-GO | N | Norwick Actuation |
| RPC6410-2 | ACTUATOR, RUDDER PCU | 27-21 | 2 | ALL | NO-GO | N | Norwick Actuation |
| SPC6422-9 | ACTUATOR, SPOILER PCU | 27-61 | 10 | ALL | GO-IF | N | Norwick Actuation |
| FQP-175-03 | PROCESSOR, FUEL QUANTITY | 28-41 | 1 | E175 | NO-GO | N | Halvorsen Avionics |
| FQP-170-01 | PROCESSOR, FUEL QUANTITY | 28-41 | 1 | E170 | NO-GO | N | Halvorsen Avionics |
| FBP1940-2 | PUMP, FUEL BOOST AC | 28-21 | 2 | ALL | GO-IF | N | Pima Component Services |
| EMP5060-4 | PUMP, HYDRAULIC ELECTRIC MOTOR | 29-12 | 3 | ALL | GO-IF | Y | Pima Component Services |
| EDP5044-8 | PUMP, HYDRAULIC ENGINE DRIVEN | 29-11 | 2 | ALL | NO-GO | N | Pima Component Services |
| WHC-3021-2 | CONTROLLER, WINDSHIELD HEAT | 30-41 | 2 | ALL | GO-IF | N | Halvorsen Avionics |
| DU-1310-203 | DISPLAY UNIT, COCKPIT LCD | 31-61 | 5 | ALL | NO-GO | Y | Halvorsen Avionics |
| BCU4470-6 | CONTROL UNIT, BRAKE | 32-42 | 2 | ALL | NO-GO | N | Mogollon Landing Systems |
| WST0915-1 | TRANSDUCER, WHEEL SPEED | 32-43 | 4 | ALL | GO-IF | N | Mogollon Landing Systems |
| NSM4408-3 | MANIFOLD, NOSE WHEEL STEERING | 32-51 | 1 | ALL | NO-GO | N | Mogollon Landing Systems |
| IRU-4200-07 | UNIT, INERTIAL REFERENCE | 34-26 | 2 | ALL | NO-GO | N | Halvorsen Avionics |
| ADP2015-12 | PROBE, AIR DATA SMART | 34-15 | 4 | ALL | NO-GO | N | Halvorsen Avionics |
| WXR-880-4 | RECEIVER-TRANSMITTER, WEATHER RADAR | 34-41 | 1 | ALL | GO-IF | N | Halvorsen Avionics |
| TCS-9400-2 | PROCESSOR, TCAS | 34-43 | 1 | ALL | GO-IF | N | Halvorsen Avionics |
| RAX-550-3 | TRANSCEIVER, RADIO ALTIMETER | 34-33 | 2 | ALL | GO-IF | N | Halvorsen Avionics |
| BSV7716-2 | VALVE, ENGINE BLEED SHUTOFF | 36-11 | 2 | ALL | GO-IF | Y | Crestline Air Systems |
| FAV7730-1 | VALVE, FAN AIR | 36-12 | 2 | ALL | GO-IF | Y | Crestline Air Systems |
| ASG4905-3 | STARTER-GENERATOR, APU | 49-41 | 1 | ALL | GO-IF | Y | Tri-Valley Power Repair |
| AFC-4960-5 | CONTROLLER, APU FADEC | 49-61 | 1 | ALL | GO-IF | N | Halvorsen Avionics |
| PSM-5270-1 | MODULE, DOOR PROXIMITY SENSOR | 52-71 | 2 | ALL | NO-GO | N | Halvorsen Avionics |
| FDC-7300-22 | FADEC, ENGINE | 73-21 | 2 | ALL | NO-GO | N | Tempe Turbine Accessories |
| FMU7318-4 | UNIT, FUEL METERING | 73-22 | 2 | ALL | NO-GO | N | Tempe Turbine Accessories |
| ATS8010-6 | STARTER, ENGINE AIR TURBINE | 80-11 | 2 | ALL | NO-GO | N | Tempe Turbine Accessories |
| OVN2530-2 | OVEN, GALLEY | 25-31 | 2 | E175 | GO | N | Pima Component Services |
| CFM2541-1 | COFFEE MAKER, GALLEY | 25-32 | 2 | ALL | GO | N | Pima Component Services |
| LLB3340-2 | BALLAST, LANDING LIGHT | 33-42 | 2 | ALL | GO | N | Pima Component Services |

**Sheet: Interchange**

| Two-way interchangeable dash numbers |   |   |   |   |
|---|---|---|---|---|
| OLD PART NO | CURRENT PART NO | INTERCHANGE | AUTHORITY | REMARKS |
| 782140-3 | 782140-5 | 2-WAY | EA-2231 | Old dash no longer bought; modified to current dash at next shop visit |
| VHF-900-012 | VHF-900-017 | 2-WAY | EA-2268 | Old dash no longer bought; modified to current dash at next shop visit |
| EPC6407-3 | EPC6407-5 | 2-WAY | EA-2305 | Old dash no longer bought; modified to current dash at next shop visit |
| DU-1310-201 | DU-1310-203 | 2-WAY | EA-2342 | Old dash no longer bought; modified to current dash at next shop visit |
| ATS8010-4 | ATS8010-6 | 2-WAY | EA-2379 | Old dash no longer bought; modified to current dash at next shop visit |

## spares\_status\_2026-02-28.csv

[Open the file](inputs/spares_status_2026-02-28.csv) · CSV table, 2 KB

| part\_no | description | bin\_phx | on\_shelf | in\_repair | open\_shortage | spares\_owned |
|---|---|---|---|---|---|---|
| 782140-5 | AIR CYCLE MACHINE | E15-1 | 1 | 1 | 0 | 2 |
| 782140-3 | AIR CYCLE MACHINE | E15-1 | 0 | 0 | 0 | 0 |
| FCV4410-02 | VALVE, PACK FLOW CONTROL | E09-3 | 0 | 1 | 0 | 1 |
| RF2208-1 | FAN, CABIN RECIRCULATION | D06-5 | 1 | 1 | 0 | 2 |
| CPC-7130-11 | CONTROLLER, CABIN PRESSURE | A06-2 | 0 | 3 | 1 | 2 |
| OFV6021-4 | VALVE, CABIN OUTFLOW | D08-1 | 0 | 2 | 1 | 1 |
| SVO-3345-2 | SERVO, AUTOPILOT | A01-1 | 0 | 2 | 0 | 2 |
| VHF-900-017 | TRANSCEIVER, VHF COMM | A18-1 | 1 | 1 | 0 | 2 |
| VHF-900-012 | TRANSCEIVER, VHF COMM | A18-1 | 0 | 0 | 0 | 0 |
| ACP2650-3 | PANEL, AUDIO CONTROL | D14-2 | 1 | 2 | 0 | 3 |
| IDG-40-118 | GENERATOR, INTEGRATED DRIVE | B08-2 | 2 | 0 | 0 | 2 |
| GCU1172-6 | UNIT, GENERATOR CONTROL | F04-5 | 0 | 3 | 1 | 2 |
| BTY-27-44A | BATTERY, MAIN NICAD 44AH | E16-1 | 3 | 2 | 0 | 5 |
| TRU3390-1 | RECTIFIER UNIT, TRANSFORMER | C12-3 | 1 | 1 | 0 | 2 |
| FDC-5518-2 | CONTROL UNIT, FIRE DETECTION | D13-4 | 1 | 1 | 0 | 2 |
| PDU8804-7 | POWER DRIVE UNIT, FLAP | A18-3 | 1 | 1 | 0 | 2 |
| SFE-2116-3 | ELECTRONIC UNIT, SLAT/FLAP CONTROL | F05-2 | 0 | 2 | 0 | 2 |
| EPC6407-5 | ACTUATOR, ELEVATOR PCU | F04-1 | 1 | 2 | 0 | 3 |
| EPC6407-3 | ACTUATOR, ELEVATOR PCU | F04-1 | 0 | 0 | 0 | 0 |
| RPC6410-2 | ACTUATOR, RUDDER PCU | C13-1 | 1 | 2 | 0 | 3 |
| SPC6422-9 | ACTUATOR, SPOILER PCU | F07-2 | 0 | 5 | 0 | 5 |
| FQP-175-03 | PROCESSOR, FUEL QUANTITY | D17-5 | 0 | 2 | 0 | 2 |
| FQP-170-01 | PROCESSOR, FUEL QUANTITY | F06-1 | 0 | 1 | 0 | 1 |
| FBP1940-2 | PUMP, FUEL BOOST AC | E13-4 | 2 | 1 | 0 | 3 |
| EMP5060-4 | PUMP, HYDRAULIC ELECTRIC MOTOR | A01-3 | 3 | 1 | 0 | 4 |
| EDP5044-8 | PUMP, HYDRAULIC ENGINE DRIVEN | C08-5 | 1 | 3 | 0 | 4 |
| WHC-3021-2 | CONTROLLER, WINDSHIELD HEAT | B10-2 | 0 | 1 | 0 | 1 |
| DU-1310-203 | DISPLAY UNIT, COCKPIT LCD | B15-1 | 2 | 1 | 0 | 3 |
| DU-1310-201 | DISPLAY UNIT, COCKPIT LCD | B15-1 | 1 | 0 | 0 | 1 |
| BCU4470-6 | CONTROL UNIT, BRAKE | B03-1 | 0 | 2 | 0 | 2 |
| WST0915-1 | TRANSDUCER, WHEEL SPEED | B13-3 | 2 | 2 | 0 | 4 |
| NSM4408-3 | MANIFOLD, NOSE WHEEL STEERING | C04-4 | 0 | 3 | 1 | 2 |
| IRU-4200-07 | UNIT, INERTIAL REFERENCE | E05-1 | 2 | 1 | 0 | 3 |
| ADP2015-12 | PROBE, AIR DATA SMART | B03-4 | 1 | 3 | 0 | 4 |
| WXR-880-4 | RECEIVER-TRANSMITTER, WEATHER RADAR | D10-2 | 1 | 0 | 0 | 1 |
| TCS-9400-2 | PROCESSOR, TCAS | D18-2 | 2 | 0 | 0 | 2 |
| RAX-550-3 | TRANSCEIVER, RADIO ALTIMETER | E01-2 | 1 | 0 | 0 | 1 |
| BSV7716-2 | VALVE, ENGINE BLEED SHUTOFF | F16-1 | 0 | 3 | 0 | 3 |
| FAV7730-1 | VALVE, FAN AIR | F16-3 | 1 | 0 | 0 | 1 |
| ASG4905-3 | STARTER-GENERATOR, APU | C18-5 | 1 | 2 | 0 | 3 |
| AFC-4960-5 | CONTROLLER, APU FADEC | E08-2 | 1 | 1 | 0 | 2 |
| PSM-5270-1 | MODULE, DOOR PROXIMITY SENSOR | F05-3 | 2 | 0 | 0 | 2 |
| FDC-7300-22 | FADEC, ENGINE | E05-2 | 3 | 0 | 0 | 3 |
| FMU7318-4 | UNIT, FUEL METERING | E04-4 | 0 | 3 | 0 | 3 |
| ATS8010-6 | STARTER, ENGINE AIR TURBINE | F13-4 | 0 | 4 | 1 | 3 |
| ATS8010-4 | STARTER, ENGINE AIR TURBINE | F13-4 | 0 | 1 | 0 | 1 |
| OVN2530-2 | OVEN, GALLEY | C18-2 | 2 | 3 | 0 | 5 |
| CFM2541-1 | COFFEE MAKER, GALLEY | C12-4 | 5 | 2 | 0 | 7 |
| LLB3340-2 | BALLAST, LANDING LIGHT | A03-4 | 2 | 0 | 0 | 2 |

## summer\_2026\_quotes.xlsx

[Open the file](inputs/summer_2026_quotes.xlsx) · Excel workbook, 9 KB

**Sheet: Quotes**

| Summer 2026 rotable purchase quotes, one best quote per part (delivered PHX) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| PART NO | DESCRIPTION | SUPPLIER | QUOTE REF | COND | UNIT PRICE USD | LEAD TIME (CAL DAYS ARO) | QTY AVAILABLE | QUOTE DATE | VALID TO |
| 782140-5 | AIR CYCLE MACHINE | Arrowhead Aero Parts | AA-26-1180 | OH | 78400 | 35 | 4 | 2026-02-20 | 2026-04-30 |
| FCV4410-02 | VALVE, PACK FLOW CONTROL | Canyon Aviation Supply | CA-26-1194 | OH | 21350 | 21 | 6 | 2026-02-25 | 2026-04-30 |
| RF2208-1 | FAN, CABIN RECIRCULATION | Keystone Jet Spares | KJ-26-1208 | OH | 9480 | 14 | 6 | 2026-03-02 | 2026-04-30 |
| CPC-7130-11 | CONTROLLER, CABIN PRESSURE | Keystone Jet Spares | KJ-26-1222 | SV | 34200 | 28 | 3 | 2026-02-22 | 2026-04-30 |
| OFV6021-4 | VALVE, CABIN OUTFLOW | Sunbelt Rotables LLC | SR-26-1236 | OH | 27600 | 30 | 4 | 2026-02-27 | 2026-04-30 |
| SVO-3345-2 | SERVO, AUTOPILOT | Arrowhead Aero Parts | AA-26-1250 | OH | 18250 | 30 | 4 | 2026-03-04 | 2026-04-30 |
| VHF-900-017 | TRANSCEIVER, VHF COMM | Arrowhead Aero Parts | AA-26-1264 | SV | 19100 | 10 | 6 | 2026-02-24 | 2026-04-30 |
| ACP2650-3 | PANEL, AUDIO CONTROL | Canyon Aviation Supply | CA-26-1278 | SV | 8150 | 10 | 8 | 2026-03-01 | 2026-04-30 |
| IDG-40-118 | GENERATOR, INTEGRATED DRIVE | Keystone Jet Spares | KJ-26-1195 | OH | 92500 | 45 | 3 | 2026-02-21 | 2026-04-30 |
| GCU1172-6 | UNIT, GENERATOR CONTROL | Keystone Jet Spares | KJ-26-1209 | OH | 26300 | 25 | 4 | 2026-02-26 | 2026-04-30 |
| BTY-27-44A | BATTERY, MAIN NICAD 44AH | Sunbelt Rotables LLC | SR-26-1223 | NE | 6240 | 20 | 12 | 2026-03-03 | 2026-04-30 |
| TRU3390-1 | RECTIFIER UNIT, TRANSFORMER | Arrowhead Aero Parts | AA-26-1237 | OH | 17400 | 30 | 4 | 2026-02-23 | 2026-04-30 |
| FDC-5518-2 | CONTROL UNIT, FIRE DETECTION | Arrowhead Aero Parts | AA-26-1251 | SV | 16200 | 21 | 3 | 2026-02-28 | 2026-04-30 |
| PDU8804-7 | POWER DRIVE UNIT, FLAP | Canyon Aviation Supply | CA-26-1265 | OH | 88700 | 50 | 2 | 2026-02-20 | 2026-04-30 |
| SFE-2116-3 | ELECTRONIC UNIT, SLAT/FLAP CONTROL | Keystone Jet Spares | KJ-26-1279 | OH | 41900 | 35 | 3 | 2026-02-25 | 2026-04-30 |
| EPC6407-5 | ACTUATOR, ELEVATOR PCU | Keystone Jet Spares | KJ-26-1196 | OH | 63800 | 55 | 3 | 2026-03-02 | 2026-04-30 |
| RPC6410-2 | ACTUATOR, RUDDER PCU | Sunbelt Rotables LLC | SR-26-1210 | OH | 66100 | 84 | 2 | 2026-02-22 | 2026-04-30 |
| SPC6422-9 | ACTUATOR, SPOILER PCU | Arrowhead Aero Parts | AA-26-1224 | OH | 29700 | 40 | 5 | 2026-02-27 | 2026-04-30 |
| FQP-175-03 | PROCESSOR, FUEL QUANTITY | Arrowhead Aero Parts | AA-26-1238 | SV | 37400 | 28 | 3 | 2026-03-04 | 2026-04-30 |
| FQP-170-01 | PROCESSOR, FUEL QUANTITY | Canyon Aviation Supply | CA-26-1252 | SV | 24900 | 28 | 3 | 2026-02-24 | 2026-04-30 |
| FBP1940-2 | PUMP, FUEL BOOST AC | Keystone Jet Spares | KJ-26-1266 | OH | 12650 | 21 | 5 | 2026-03-01 | 2026-04-30 |
| EMP5060-4 | PUMP, HYDRAULIC ELECTRIC MOTOR | Keystone Jet Spares | KJ-26-1280 | OH | 31800 | 30 | 4 | 2026-02-21 | 2026-04-30 |
| EDP5044-8 | PUMP, HYDRAULIC ENGINE DRIVEN | Sunbelt Rotables LLC | SR-26-1294 | OH | 38500 | 30 | 5 | 2026-02-26 | 2026-04-30 |
| WHC-3021-2 | CONTROLLER, WINDSHIELD HEAT | Arrowhead Aero Parts | AA-26-1211 | SV | 14300 | 21 | 5 | 2026-03-03 | 2026-04-30 |
| DU-1310-203 | DISPLAY UNIT, COCKPIT LCD | Arrowhead Aero Parts | AA-26-1225 | OH | 33600 | 20 | 6 | 2026-02-23 | 2026-04-30 |
| BCU4470-6 | CONTROL UNIT, BRAKE | Canyon Aviation Supply | CA-26-1239 | OH | 36400 | 28 | 3 | 2026-02-28 | 2026-04-30 |
| WST0915-1 | TRANSDUCER, WHEEL SPEED | Keystone Jet Spares | KJ-26-1253 | NE | 2860 | 15 | 20 | 2026-02-20 | 2026-04-30 |
| NSM4408-3 | MANIFOLD, NOSE WHEEL STEERING | Keystone Jet Spares | KJ-26-1267 | OH | 24750 | 35 | 3 | 2026-02-25 | 2026-04-30 |
| IRU-4200-07 | UNIT, INERTIAL REFERENCE | Sunbelt Rotables LLC | SR-26-1281 | SV | 96800 | 30 | 3 | 2026-03-02 | 2026-04-30 |
| ADP2015-12 | PROBE, AIR DATA SMART | Arrowhead Aero Parts | AA-26-1295 | OH | 31200 | 28 | 5 | 2026-02-22 | 2026-04-30 |
| WXR-880-4 | RECEIVER-TRANSMITTER, WEATHER RADAR | Arrowhead Aero Parts | AA-26-1212 | SV | 58300 | 25 | 3 | 2026-02-27 | 2026-04-30 |
| TCS-9400-2 | PROCESSOR, TCAS | Canyon Aviation Supply | CA-26-1226 | SV | 44600 | 25 | 2 | 2026-03-04 | 2026-04-30 |
| RAX-550-3 | TRANSCEIVER, RADIO ALTIMETER | Keystone Jet Spares | KJ-26-1240 | SV | 15700 | 14 | 4 | 2026-02-24 | 2026-04-30 |
| BSV7716-2 | VALVE, ENGINE BLEED SHUTOFF | Keystone Jet Spares | KJ-26-1254 | OH | 16450 | 21 | 6 | 2026-03-01 | 2026-04-30 |
| FAV7730-1 | VALVE, FAN AIR | Sunbelt Rotables LLC | SR-26-1268 | OH | 13900 | 21 | 5 | 2026-02-21 | 2026-04-30 |
| ASG4905-3 | STARTER-GENERATOR, APU | Arrowhead Aero Parts | AA-26-1282 | OH | 36700 | 30 | 4 | 2026-02-26 | 2026-04-30 |
| AFC-4960-5 | CONTROLLER, APU FADEC | Arrowhead Aero Parts | AA-26-1296 | SV | 47200 | 75 | 2 | 2026-03-03 | 2026-04-30 |
| PSM-5270-1 | MODULE, DOOR PROXIMITY SENSOR | Canyon Aviation Supply | CA-26-1310 | SV | 22400 | 21 | 4 | 2026-02-23 | 2026-04-30 |
| FDC-7300-22 | FADEC, ENGINE | Keystone Jet Spares | KJ-26-1227 | OH | 118500 | 40 | 2 | 2026-02-28 | 2026-04-30 |
| FMU7318-4 | UNIT, FUEL METERING | Keystone Jet Spares | KJ-26-1241 | OH | 74200 | 42 | 4 | 2026-02-20 | 2026-04-30 |
| ATS8010-6 | STARTER, ENGINE AIR TURBINE | Sunbelt Rotables LLC | SR-26-1255 | OH | 27300 | 25 | 5 | 2026-02-25 | 2026-04-30 |
| OVN2530-2 | OVEN, GALLEY | Arrowhead Aero Parts | AA-26-1269 | OH | 5650 | 14 | 8 | 2026-03-02 | 2026-04-30 |
| CFM2541-1 | COFFEE MAKER, GALLEY | Arrowhead Aero Parts | AA-26-1283 | OH | 4180 | 14 | 10 | 2026-02-22 | 2026-04-30 |
| LLB3340-2 | BALLAST, LANDING LIGHT | Canyon Aviation Supply | CA-26-1297 | NE | 3120 | 14 | 15 | 2026-02-27 | 2026-04-30 |
| COND: NE new, OH overhauled, SV serviceable.  ARO = after receipt of order. |   |   |   |   |   |   |   |   |   |
| Prices include freight and receiving inspection. No volume breaks. |   |   |   |   |   |   |   |   |   |
