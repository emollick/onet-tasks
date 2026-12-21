# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 27-E-114\_Battery\_Program\_Workbook.xlsx

[Open the file](output/27-E-114_Battery_Program_Workbook.xlsx) · Excel workbook, 421 KB

**Sheet: Summary**

| Pump station battery replacement, project 27-E-114 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| All figures on this sheet are live from the sheets behind it. Change a yellow cell on Inputs and they move. |   |   |   |   |   |   |   |   |   |
| Can all six be done by 30 September 2027 inside \$705,000? |   |   |   |   |   |   |   |   |   |
| No. All six in FY2027 would cost \$800,709, \$95,709 over the ceiling. The crew and dates would allow it; the money does not. |   |   |   |   |   |   |   |   |   |
| Recommended: five stations by 2 August 2027 in FY2027, Hains Point by 8 November 2027 in FY2028. |   |   |   |   |   |   |   |   |   |
| Checks failing: | 0 | See Checks. Read it first after any what-if. |   |   |   |   |   |   |   |
| Station, in order of completion | Old cell | New cell | New charger, A | Delivered | On temporary battery from | Plan: back on its own battery | Latest date to promise | Cost, USD | Charged to |
| Buzzard Point | CX-17 | CX-21 | 100 | 2027-04-05 | 2027-04-05 | 2027-04-29 | 2027-05-14 | 184210 | FY2027 |
| Watts Branch | CX-9 | CX-11 | 50 | 2027-03-29 | 2027-03-29 | 2027-05-10 | 2027-05-14 | 117183 | FY2027 |
| Foundry Branch | CX-9 | CX-13 | 75 | 2027-03-29 | 2027-05-11 | 2027-06-01 | 2027-06-30 | 132291 | FY2027 |
| Kenilworth | CX-15 | CX-19 | 0 | 2027-05-17 | 2027-05-20 | 2027-06-24 | 2027-07-21 | 157945 | FY2027 |
| Oxon Run | CX-7 | CX-9 | 0 | 2027-05-17 | 2027-07-12 | 2027-08-02 | 2027-08-31 | 97780.2 | FY2027 |
| Hains Point | CX-13 | CX-9 | 50 | 2027-10-04 | 2027-10-12 | 2027-11-08 | 2027-11-30 | 113039 | FY2028 |
| Program |   |   |   |   |   |   |   | 802448 |   |
| Money, USD | FY2027 | FY2028 | Total |   | Order and rental, USD |   |   |   |   |
| Material, freight, expedite | 327327 | 51085.6 | 378412 |   | Tidewater purchase order |   | 382642 |   |   |
| Outside services | 33890 | 2130 | 36020 |   | RB-800 rental, weeks |   | 12 |   |   |
| Labor | 222722 | 42268.8 | 264990 |   | RB-800 rental |   | 24800 |   |   |
| Contingency | 69529.9 | 11661.9 | 81191.8 |   | These are before contingency and G&amp;A. |   |   |   |   |
| G&amp;A | 35940.8 | 5893.05 | 41833.8 |   |   |   |   |   |   |
| Total charged | 689409 | 113039 | 802448 |   |   |   |   |   |   |
| Funding | 705000 | 125000 | 830000 |   |   |   |   |   |   |
| Left over | 15590.9 | 11960.7 | 27551.6 |   |   |   |   |   |   |
| To ask "what if" |   |   |   |   |   |   |   |   |   |
| Late purchase order: change PO\_date on Inputs.  Late truck: "vendor delay, weeks", by station. |   |   |   |   |   |   |   |   |   |
| Crew pulled away: change electricians free in the yellow row on Gantt. |   |   |   |   |   |   |   |   |   |
| All six in FY2027: set Hains Point "do not deliver before" to 26 Jul 2027 and its prep to 22 Feb 2027. Checks will show the ceiling failing. |   |   |   |   |   |   |   |   |   |
| Foundry Branch without the heater: set Heater to 0. The rack stops fitting.  With the SCADA UPS: set UPS\_on to 1. |   |   |   |   |   |   |   |   |   |
| No expedite at Buzzard Point: set its expedite flag to 0. It misses the 14 May deadline. |   |   |   |   |   |   |   |   |   |
| Less conservative load conversion: change V\_conv. Cell, rack, charger, cost and dates all follow. |   |   |   |   |   |   |   |   |   |
| The crew ORDER is set by the links in the "Not before" column on Schedule. It does not re-optimize itself. If Checks shows a crew clash, move the later job with "hold transfer until". |   |   |   |   |   |   |   |   |   |
| Sheets: Assumptions, Inputs, Loads, Cell\_Data, Sizing, Tests, S\_BZP to S\_HNP, Estimate, Schedule, Gantt, Budget, Labor\_Hours, Calendar, Options, Checks. |   |   |   |   |   |   |   |   |   |

**Sheet: Assumptions**

| Assumptions, judgment calls and open items |   |   |   |   |
|---|---|---|---|---|
| What was assumed where the folder was silent or sources disagreed, what it is worth, and who should confirm it. |   |   |   |   |
| No. | Subject | What was assumed or decided | What it is worth | To confirm |
| 1 | Hains Point goes last | Logan's test log says the shop wants Hains Point first. Corrected for its 60 F room it is the healthiest of the six, so it is the one moved to FY2028. | Puts about \$113,000 in FY2028. Any other order breaks the ceiling or leaves a weaker battery in longer. | Donna |
| 2 | Two batteries are already at end of life | The log marks every 2026 test PASS. Corrected to 77 F, Buzzard Point is 77.9% and Kenilworth 78.6%. E-26, 8.2 then sets replacement limits of 14 and 21 July 2027. | Sets the order of work and rules out delaying either one. | Ama |
| 3 | Watts to amps at 105 V | EL-LS-125 says watt loads are constant power. E-26 does not name the voltage. The end-of-discharge voltage gives the highest current, so it was used. | At 115 V: Buzzard Point CX-19, Kenilworth CX-17, about \$14,000 less. Free to change until release for manufacture, planned for 14 Dec 2026. | Ama |
| 4 | IEEE factors | IEEE 485 Table 1 temperature factors and the IEEE 450 80% limit are entered from general knowledge. The standards were not in the folder. IEEE 450 has its own table for test correction; IEEE 485 factors were used in its place. | Check against her copies. Buzzard Point would need a factor above 0.965, and Kenilworth above 0.952, to clear 80%. | Ama |
| 5 | Reclose timing | Rev 2 note 4 says breakers close 15 s apart "all within the final minute". Fourteen breakers need about 3.5 minutes. The worksheets follow the note (1 minute). | Tested at 4 minutes: no cell size changes. Oxon Run is closest, 3.92 plates against 4. | Ama |
| 6 | Several batteries are short today | At the coldest recorded temperature and tested capacity, by calculation: Foundry Branch carries 68% of its full duty, Kenilworth 90%, Buzzard Point 90%, Oxon Run 94%. This is true now, not a result of this program. | E-26, 7.1. Consider cover for this winter, for example a portable generator plan. The Foundry heater, installed in January, lifts that station to about 79%. | Ama, Ray |
| 7 | Oxon Run while its generator is down | From 12 April to 2 July 2027 the 4-hour duty no longer applies, and the old CX-7 string carries roughly 70% of an 8-hour duty at spring temperatures. | Outside this project. Ray may want a portable set on site. | Ray |
| 8 | Purchase order on 23 November | Mei says "allow until". It is taken as the issue date. | One week late still works. Two weeks late and Buzzard Point or Watts Branch misses 14 May. | Crystal |
| 9 | Removing a battery before the new one is here | Step 2 (trailer) may start on the delivery day. Step 3 (removal) starts no earlier than the next work day. No old string is removed until its replacement is in the stores yard. | Protects the 14 May stations from being stuck on a trailer. | Logan |
| 10 | Initial charge at 2.33 V per cell | Gives 139.8 V, under 140 V. The station is on the trailer, so the string is off the station bus. Charge time is doubled where cells are 55 to 69 F (Hains Point in October). | Buzzard Point and Watts Branch April rooms are typically 71 and 72 F, close to the 70 F line. If they run cold both still make 14 May. | Logan |
| 11 | Clock for charge, float, recharge | Run from 16:00 to 16:00 in whole days. The next crew step is the following work day. | Conservative by up to a day per step. | Logan |
| 12 | Crew before January and after mid December 2027 | The shop calendar starts 4 Jan 2027. No crew is assumed outside it. | No effect on the plan. | Logan |
| 13 | Heater at Foundry Branch | Ordered the day after approval, delivered 4 Dec, installed 4 and 5 Jan 2027. The 65 F design basis needs the low-temperature alarm working in SCADA. Cheyenne's 2027 network freeze runs to Labor Day. | If the alarm point is caught by the freeze, land it before year end or get a waiver. Without heat and alarm the new battery does not fit the room. | Cheyenne, Logan |
| 14 | Foundry Branch road | "Closed until Sunday May 2" is read as open from Monday 3 May. The heater goes in by pickup. New cells wait in central stores from 29 March. | 7 weeks in storage. CX-TD-11 allows 6 months, indoors, level, 32 to 90 F. | Ray, Stores |
| 15 | Charger swaps | The work plan has no line for changing a charger. Hours are taken as inside steps 4 and 5. | If 16 electrician hours each: about \$5,700 in FY2027 and \$2,000 in FY2028. Margin covers it. | Logan |
| 16 | Moving cells from stores to stations | No cost is given. Taken as shop trucks within the work plan hours. | Not priced. | Logan |
| 17 | RB-800 rental | One rental, 5 April to 25 June, 12 weeks, \$24,800, moved once at no charge. Monthly split is by day; the \$2,600 delivery and pickup is half in April, half in June. Shared between the two stations by days used. | \$200 under the \$25,000 work order limit. If Kenilworth slips past the June outage it runs 15 weeks, \$30,350. Ask Crystal for a purchase order with that limit. | Crystal |
| 18 | RB-800 cable | 60 ft of 4/0 per pole drops roughly 0.4 V at the end of the duty and 1.2 V in the first minute at Buzzard Point. E-26 allows 0.5 V before it counts in sizing. | The RB-800 has 10 plates against 6.6 needed, which covers it. | Ama |
| 19 | Hains Point delivery | Not before 1 Oct 2027; 4 October is planned. A truck in September would charge about \$65,000 to FY2027 and break the ceiling. | Write the date into the PO. Last ship date that keeps the 8% discount is 23 Nov 2027. | Crystal |
| 20 | Technologist hours | 40 hours per station spread evenly from step 2 to step 10, so Hains Point hours are all FY2028. Submittal review in December is not split out. | Under \$1,000 could move between months. | Mei |
| 21 | Retests before the work | Not in this budget: TB-1 at the shop, and the yearly tests IEEE 450 calls for once a battery is below 90%. A Hains Point test in early 2027 would confirm it can wait. | About 16 electrician hours each. Crew is free January to mid March. | Logan |
| 22 | SCADA UPS at Foundry Branch | Not used. Tell Cheyenne she can release the contractor hold. | See Options. | Donna |
| 23 | Rooms, feeders, ventilation | Taken from the survey and E-26, 5.3: feeders good to 125 A chargers, ventilation good to 1,000 Ah. Largest here is 100 A and 800 Ah. | None. | Ama |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells with blue type are inputs. Everything else in the workbook is calculated. Source of each input is in the last column. |   |   |   |   |   |   |   |
| Procurement and dates |   |   |   |   |   |   |   |
| Capital Committee meeting | 2026-10-22 | Committee |   |   |   |   | Vega 10 Sep |
| Tidewater purchase order issued | 2026-11-23 | PO\_date |   |   |   |   | Vega / Stallworth: "allow until" |
| Submittals issued, weeks after PO | 2 | Submittal\_wk |   |   |   |   | Quote Terms |
| Authority review, weeks | 1 | Review\_wk |   |   |   |   | Quote Terms |
| Lead, CX-13 and smaller, weeks from release for manufacture | 15 | Lead\_small |   |   |   |   | Quote Terms, delivered |
| Lead, CX-15 and larger, weeks | 22 | Lead\_large |   |   |   |   | Quote Terms, delivered |
| Lead, CX-15 and larger, expedited, weeks | 16 | Lead\_exp |   |   |   |   | Quote Terms, delivered |
| Expedite charge, share of list price of cells | 0.09 | Exp\_pct |   |   |   |   | Quote Terms, per string |
| Cells per string | 60 | Ncell |   |   |   |   | E-26, 2.1 |
| Sizing rules |   |   |   |   |   |   |   |
| Lowest bus voltage, V | 105 | Vmin |   |   |   |   | E-26, 2.2 |
| Highest bus voltage, V | 140 | Vmax |   |   |   |   | E-26, 2.2 |
| Voltage used to turn constant-power watts into amps, V | 105 | V\_conv |   |   |   |   | Judgment: end-of-discharge voltage, worst case. See Assumptions item 3 |
| Design margin | 1.1 | Design\_margin |   |   |   |   | E-26, 4.2 |
| Aging factor (battery still carries the duty at 80% capacity) | 1.25 | Aging |   |   |   |   | E-26, 4.1 and IEEE 485 |
| Duty period, normal, hours | 8 | Duty\_long |   |   |   |   | E-26, 3.1 |
| Duty period, generator-backed, hours | 4 | Duty\_short |   |   |   |   | E-26, 3.2 |
| Design temperature where heat and low-temp alarm are installed, F | 65 | T\_heated |   |   |   |   | E-26, 4.3 |
| Charger recharge time, hours | 24 | Recharge\_h |   |   |   |   | E-26, 5.1 |
| Charger recharge inefficiency allowance | 1.1 | Recharge\_k |   |   |   |   | Customary for lead-acid (IEEE 946) |
| Charger age limit on the day the new battery enters service, years | 20 | Chg\_age |   |   |   |   | E-26, 5.2 |
| End-of-life capacity | 0.8 | EOL |   |   |   |   | IEEE 450 |
| Foundry Branch switches |   |   |   |   |   |   |   |
| Install vault heater with SCADA low-temp alarm (SJ-26-17)? 1 = yes, 0 = no | 1 | Heater |   |   |   |   | Work plan, Small jobs |
| Heater material, USD | 3870 | Heater\_mat |   |   |   |   | Work plan, Small jobs |
| Heater electrician hours | 24 | Heater\_hr |   |   |   |   | Work plan, Small jobs |
| Heater lead, weeks from work order | 6 | Heater\_wk |   |   |   |   | Work plan. Work order the day after the Committee |
| Vault temperature held during initial charge with heater, F | 75 | Vault\_chg\_F |   |   |   |   | Heater range is 40-85 F |
| Move RTU and CV-1 to a separate UPS? 1 = yes, 0 = no | 0 | UPS\_on |   |   |   |   | Johnson 27 Aug |
| UPS price, installed, USD | 16900 | UPS\_cost |   |   |   |   | Johnson 27 Aug |
| Earliest UPS cutover complete | 2027-09-17 | UPS\_date |   |   |   |   | Johnson: week of 13 Sep 2027 |
| Installation |   |   |   |   |   |   |   |
| Initial charge voltage, V per cell | 2.33 | Vchg |   |   |   |   | CX-TD-11. 60 x 2.33 = 139.8 V, under the 140 V limit |
| Initial charge hours at 70 to 90 F, at that voltage | 120 | Chg\_h |   |   |   |   | CX-TD-11. Use 155 at 2.30 V, 190 at 2.27 V, 220 at 2.24 V |
| Float before test, days | 3 | Float\_d |   |   |   |   | Work plan step 7; E-26, 8.1 |
| Recharge after test, days | 2 | Rechg\_d |   |   |   |   | Work plan step 9 |
| Hours per work day | 8 | Hours\_day |   |   |   |   | Work plan |
| Technologist hours per station | 40 | Tech\_h |   |   |   |   | Work plan. Spread evenly from step 2 to step 10 |
| Temporary batteries |   |   |   |   |   |   |   |
| Unit | Positive plates | Capacity | Charger, A | Electrolyte, F | Weekly rate | Delivery + pickup | Source |
| TB-1 | 6 | 0.94 | 100 | 65 | 0 | 0 | Own trailer, 60 x CX-13, test CT-26-03 at 77 F |
| RB-480 | 6 | 1 | 75 | 65 | 1450 | 2600 | Quote R-2291, 60 x CX-13 |
| RB-800 | 10 | 1.01 | 125 | 65 | 1850 | 2600 | Quote R-2291, 60 x CX-21 |
| TB-1 move, per station, USD | 780 | TB\_move |   |   |   |   | Work plan, TB-1 trailer |
| Rental minimum, weeks | 4 | Rent\_min |   |   |   |   | Quote R-2291, condition 2 |
| Rates and add-ons |   |   |   |   |   |   |   |
|   | FY2027 | FY2028 |   |   |   |   |   |
| Electrician, per hour | 98.4 | 101.85 |   |   |   |   | Vega 10 Sep, fully loaded |
| Foreman, per hour | 112.15 | 116.1 |   |   |   |   | Vega 10 Sep, fully loaded |
| Engineering technologist, per hour | 93.6 | 96.9 |   |   |   |   | Vega 10 Sep, fully loaded |
| Contingency on material, freight, rentals, outside services | 0.1 | Cont\_m |   |   |   |   | Vega 10 Sep |
| Contingency on labor | 0.15 | Cont\_l |   |   |   |   | Vega 10 Sep |
| G&amp;A on direct cost plus contingency | 0.055 | GA\_rate |   |   |   |   | Vega 10 Sep |
| FY2027 allotment (ceiling) | 705000 | Ceil27 |   |   |   |   | Vega 10 Sep |
| FY2028 program line | 125000 | Ceil28 |   |   |   |   | Vega 10 Sep, not yet committed |
| Station data |   |   |   |   |   |   |   |
| Item | BZP | KEN | WAT | FDB | OXR | HNP | Source |

… (66 more rows in the original file)

**Sheet: Loads**

| DC loads in force, all stations |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EL-LS-125 Rev 2 with the changes in memo EE-26-077 applied. Watt loads are constant power and are converted at the voltage set on Inputs (V\_conv). |   |   |   |   |   |   |   |   |   |   |   |   |
| Type: C continuous for the full duty. E emergency lighting. X timed load from time zero. T trip coil, all together at time zero. Q close coil or spring motor, one at a time in the final minute. A any time, once. |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Item | Load | Qty, Rev 2 | Rating, Rev 2 | Unit | Qty now | Rating now | Amps, each | Amps, total | Type | Runs for, min | Change or note |
| BZP | DC-01 | Multifunction protective relays (15 kV and 5 kV lineups) | 18 | 18 | W | 22 | 18 | 0.1714 | 3.7714 | C | 480 | EE-26-077: four feeder relays added 2024 |
| BZP | DC-02 | Relay gateway and Ethernet switches | 2 | 95 | W | 2 | 95 | 0.9048 | 1.8095 | C | 480 | No change |
| BZP | DC-03 | Breaker status lamps, LED | 36 | 0.04 | A | 36 | 0.04 | 0.04 | 1.44 | C | 480 | No change |
| BZP | DC-04 | SCADA RTU-1 with radio | 1 | 310 | W | 1 | 310 | 2.9524 | 2.9524 | C | 480 | No change |
| BZP | DC-05 | Inverter INV-1, DC input (HMI, controls) | 1 | 3250 | W | 1 | 4350 | 41.4286 | 41.4286 | C | 480 | EE-26-077: historian server and second HMI, measured |
| BZP | DC-06 | Auxiliary and lockout relays, sealed in | 14 | 0.22 | A | 14 | 0.22 | 0.22 | 3.08 | C | 480 | No change |
| BZP | DC-07 | Annunciator panel ANN-1 | 1 | 160 | W | 1 | 160 | 1.5238 | 1.5238 | C | 480 | No change |
| BZP | DC-08 | DC emergency lighting | 1 | 12.5 | A | 1 | 12.5 | 12.5 | 12.5 | E | 90 | No change |
| BZP | DC-09 | Breaker trip coils, all breakers on bus lockout | 14 | 9.5 | A | 14 | 9.5 | 9.5 | 133 | T | 1 | Under 0.1 s, taken as 1 min (IEEE 485) |
| BZP | DC-10 | Breaker close coils | 14 | 6 | A | 14 | 6 | 6 | 84 | Q | 1 | No change |
| BZP | DC-11 | Breaker spring-charge motors | 14 | 16 | A | 14 | 16 | 16 | 224 | Q | 1 | No change |
| BZP | DC-12 | Surge relief valve SRV-1 motor actuator | 1 | 28 | A | 1 | 28 | 28 | 28 | A | 1 | No change. 45 s or less, taken as 1 min |
| KEN | DC-01 | Multifunction protective relays | 10 | 18 | W | 22 | 18 | 0.1714 | 3.7714 | C | 480 | EE-26-077: relay replacement 2025 |
| KEN | DC-02 | Electromechanical relay auxiliaries and targets | 24 | 0.12 | A | 0 | 0.12 | 0.12 | 0 | C | 480 | EE-26-077: removed |
| KEN | DC-03 | Breaker status lamps, incandescent | 32 | 0.11 | A | 32 | 0.04 | 0.04 | 1.28 | C | 480 | EE-26-077: changed to LED |
| KEN | DC-04 | SCADA RTU-1 with radio | 1 | 310 | W | 1 | 310 | 2.9524 | 2.9524 | C | 480 | No change |
| KEN | DC-05 | Inverter INV-1, DC input (PLCs, bar screen controls) | 1 | 3350 | W | 1 | 4350 | 41.4286 | 41.4286 | C | 480 | EE-26-077: screen controls and network rack, measured |
| KEN | DC-06 | Lockout relays, sealed in | 6 | 0.22 | A | 6 | 0.22 | 0.22 | 1.32 | C | 480 | No change |
| KEN | DC-07 | Annunciator panel ANN-1 | 1 | 145 | W | 1 | 145 | 1.381 | 1.381 | C | 480 | No change |
| KEN | DC-08 | DC emergency lighting | 1 | 11 | A | 1 | 11 | 11 | 11 | E | 120 | No change |
| KEN | DC-09 | Breaker trip coils, all breakers on bus lockout | 12 | 9.5 | A | 12 | 9.5 | 9.5 | 114 | T | 1 | Under 0.1 s, taken as 1 min (IEEE 485) |
| KEN | DC-10 | Breaker close coils | 12 | 6 | A | 12 | 6 | 6 | 72 | Q | 1 | No change |
| KEN | DC-11 | Breaker spring-charge motors | 12 | 14 | A | 12 | 14 | 14 | 168 | Q | 1 | No change |
| KEN | DC-12 | Seal water backup pump P-SW2 | 1 | 18 | A | 1 | 18 | 18 | 18 | X | 30 | No change |
| WAT | DC-01 | Multifunction protective relays | 9 | 18 | W | 9 | 18 | 0.1714 | 1.5429 | C | 480 | No change |
| WAT | DC-02 | Relay gateway | 1 | 95 | W | 1 | 95 | 0.9048 | 0.9048 | C | 480 | No change |
| WAT | DC-03 | Breaker status lamps, LED | 18 | 0.04 | A | 18 | 0.04 | 0.04 | 0.72 | C | 480 | No change |
| WAT | DC-04 | SCADA RTU-1 with radio | 1 | 280 | W | 1 | 280 | 2.6667 | 2.6667 | C | 480 | No change |
| WAT | DC-05 | Inverter INV-1, DC input (PLC, gas detection) | 1 | 2150 | W | 1 | 2150 | 20.4762 | 20.4762 | C | 480 | No change |
| WAT | DC-06 | Lockout relays, sealed in | 4 | 0.22 | A | 4 | 0.22 | 0.22 | 0.88 | C | 480 | No change |
| WAT | DC-07 | DC emergency lighting | 1 | 7.5 | A | 1 | 7.5 | 7.5 | 7.5 | E | 90 | No change |
| WAT | DC-08 | Breaker trip coils, all breakers on bus lockout | 8 | 9.5 | A | 8 | 9.5 | 9.5 | 76 | T | 1 | Under 0.1 s, taken as 1 min (IEEE 485) |
| WAT | DC-09 | Breaker close coils | 8 | 6 | A | 8 | 6 | 6 | 48 | Q | 1 | No change |
| WAT | DC-10 | Breaker spring-charge motors | 8 | 14 | A | 8 | 14 | 14 | 112 | Q | 1 | No change |
| FDB | DC-01 | Multifunction protective relays | 8 | 18 | W | 8 | 18 | 0.1714 | 1.3714 | C | 480 | No change |
| FDB | DC-02 | Electromechanical relay auxiliaries | 12 | 0.12 | A | 12 | 0.12 | 0.12 | 1.44 | C | 480 | No change |
| FDB | DC-03 | Breaker status lamps, LED | 16 | 0.04 | A | 16 | 0.04 | 0.04 | 0.64 | C | 480 | No change |
| FDB | DC-04 | SCADA RTU-1 with radio | 1 | 280 | W | 1 | 280 | 2.6667 | 2.6667 | C | 480 | No change. Moves to UPS if switched |
| FDB | DC-05 | Inverter INV-1, DC input (PLC, telemetry hub) | 1 | 2500 | W | 1 | 2500 | 23.8095 | 23.8095 | C | 480 | No change |
| FDB | DC-06 | Lockout relays, sealed in | 4 | 0.22 | A | 4 | 0.22 | 0.22 | 0.88 | C | 480 | No change |
| FDB | DC-07 | DC emergency lighting | 1 | 8 | A | 1 | 8 | 8 | 8 | E | 90 | No change |
| FDB | DC-08 | Breaker trip coils, all breakers on bus lockout | 8 | 9.5 | A | 8 | 9.5 | 9.5 | 76 | T | 1 | Under 0.1 s, taken as 1 min (IEEE 485) |
| FDB | DC-09 | Breaker close coils | 8 | 6 | A | 8 | 6 | 6 | 48 | Q | 1 | No change |
| FDB | DC-10 | Breaker spring-charge motors | 8 | 14 | A | 8 | 14 | 14 | 112 | Q | 1 | No change |
| FDB | DC-11 | Sluice gate SG-2 DC actuator | 1 | 12 | A | 1 | 12 | 12 | 12 | A | 1 | No change. 45 s or less, taken as 1 min |
| FDB | DC-12 | 48 V radio and fiber converter CV-1, DC input |   | 430 | W | 1 | 430 | 4.0952 | 4.0952 | C | 480 | EE-26-077: installed 2023, not on Rev 2. Moves to UPS if switched |
| OXR | DC-01 | Multifunction protective relays | 7 | 18 | W | 7 | 18 | 0.1714 | 1.2 | C | 240 | No change |
| OXR | DC-02 | Electromechanical relay auxiliaries | 18 | 0.12 | A | 18 | 0.12 | 0.12 | 2.16 | C | 240 | No change |
| OXR | DC-03 | Breaker status lamps, incandescent | 20 | 0.11 | A | 20 | 0.11 | 0.11 | 2.2 | C | 240 | No change |
| OXR | DC-04 | SCADA RTU-1 with radio | 1 | 280 | W | 1 | 280 | 2.6667 | 2.6667 | C | 240 | No change |
| OXR | DC-05 | Inverter INV-1, DC input (PLC, odor control) | 1 | 1750 | W | 1 | 1750 | 16.6667 | 16.6667 | C | 240 | No change |
| OXR | DC-06 | Lockout relays, sealed in | 3 | 0.22 | A | 3 | 0.22 | 0.22 | 0.66 | C | 240 | No change |
| OXR | DC-07 | DC emergency lighting | 1 | 7 | A | 1 | 7 | 7 | 7 | E | 90 | No change |
| OXR | DC-08 | Breaker trip coils, all breakers on bus lockout | 7 | 12 | A | 7 | 12 | 12 | 84 | T | 1 | Under 0.1 s, taken as 1 min (IEEE 485) |
| OXR | DC-09 | Breaker solenoid close coils (1974 solenoid-operated breakers) | 7 | 92 | A | 7 | 92 | 92 | 644 | Q | 1 | No change. Solenoid breakers stay until FY2031 |
| HNP | DC-01 | Multifunction protective relays | 12 | 18 | W | 10 | 18 | 0.1714 | 1.7143 | C | 480 | EE-26-077: pumps 5 and 6 demolished 2024 |

… (10 more rows in the original file)

**Sheet: Cell\_Data**

| Cell ratings, dimensions, prices and factors |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CX-TD-11 (03/2025), Tidewater quote TSP-26-0418 Rev B. Temperature factors are IEEE 485 Table 1 (see Assumptions item 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discharge current in amperes to 1.75 V per cell at 77 F, by minutes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cell | Positive plates | 1 | 5 | 15 | 30 | 60 | 90 | 120 | 180 | 240 | 300 | 360 | 480 | 600 | Plates x 8 h rate check |
| CX-5 | 2 | 224 | 196 | 154 | 115 | 80 | 64 | 53.6 | 41 | 33.6 | 28.5 | 24.8 | 20 | 16.7 | same plate |
| CX-7 | 3 | 336 | 294 | 230 | 173 | 120 | 96 | 80.4 | 61.5 | 50.4 | 42.7 | 37.2 | 30 | 25 | same plate |
| CX-9 | 4 | 448 | 392 | 307 | 230 | 160 | 128 | 107 | 82 | 67.2 | 57 | 49.6 | 40 | 33.4 | same plate |
| CX-11 | 5 | 560 | 490 | 384 | 288 | 200 | 160 | 134 | 102 | 84 | 71.2 | 62 | 50 | 41.8 | same plate |
| CX-13 | 6 | 672 | 588 | 461 | 346 | 240 | 192 | 161 | 123 | 101 | 85.4 | 74.4 | 60 | 50.1 | same plate |
| CX-15 | 7 | 784 | 686 | 538 | 403 | 280 | 224 | 188 | 144 | 118 | 99.7 | 86.8 | 70 | 58.4 | same plate |
| CX-17 | 8 | 896 | 784 | 614 | 461 | 320 | 256 | 214 | 164 | 134 | 114 | 99.2 | 80 | 66.8 | same plate |
| CX-19 | 9 | 1008 | 882 | 691 | 518 | 360 | 288 | 241 | 184 | 151 | 128 | 112 | 90 | 75.1 | same plate |
| CX-21 | 10 | 1120 | 980 | 768 | 576 | 400 | 320 | 268 | 205 | 168 | 142 | 124 | 100 | 83.5 | same plate |
| CX-23 | 11 | 1232 | 1078 | 845 | 634 | 440 | 352 | 295 | 226 | 185 | 157 | 136 | 110 | 91.8 | same plate |
| CX-25 | 12 | 1344 | 1176 | 922 | 691 | 480 | 384 | 322 | 246 | 202 | 171 | 149 | 120 | 100 | same plate |
| Per plate | 1 | 112 | 98 | 76.8 | 57.6 | 40 | 32 | 26.8 | 20.5 | 16.8 | 14.2 | 12.4 | 10 | 8.35 |   |
| Per plate = CX-21 row divided by its 10 positive plates. The plate is the same in every CX cell (CX-TD-11), so one line serves all sizes. Times between columns are interpolated on a straight line, as the data sheet directs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cells: selection table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cell | Positive plates | 8 h Ah | List, USD each | Weight, lb | Rack | Days class: 1 = CX-15 and larger |   |   |   |   |   |   |   |   |   |
| CX-5 | 2 | 160 | 352 | 81 | RK-A | 0 |   |   |   |   |   |   |   |   |   |
| CX-7 | 3 | 240 | 411 | 102 | RK-A | 0 |   |   |   |   |   |   |   |   |   |
| CX-9 | 4 | 320 | 478 | 124 | RK-A | 0 |   |   |   |   |   |   |   |   |   |
| CX-11 | 5 | 400 | 549 | 146 | RK-B | 0 |   |   |   |   |   |   |   |   |   |
| CX-13 | 6 | 480 | 622 | 167 | RK-B | 0 |   |   |   |   |   |   |   |   |   |
| CX-15 | 7 | 560 | 723 | 188 | RK-C | 1 |   |   |   |   |   |   |   |   |   |
| CX-17 | 8 | 640 | 804 | 210 | RK-C | 1 |   |   |   |   |   |   |   |   |   |
| CX-19 | 9 | 720 | 888 | 232 | RK-D | 1 |   |   |   |   |   |   |   |   |   |
| CX-21 | 10 | 800 | 974 | 253 | RK-D | 1 |   |   |   |   |   |   |   |   |   |
| CX-23 | 11 | 880 | 1061 | 274 | RK-D | 1 |   |   |   |   |   |   |   |   |   |
| CX-25 | 12 | 960 | 1149 | 296 | RK-D | 1 |   |   |   |   |   |   |   |   |   |
| Racks, containment and connection kits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rack | Length, in | Rack, USD | Containment, USD |   |   | Other items | USD |   | Charger, A | USD |   | Strings on PO, from | Cell discount |   |   |
| RK-A | 138 | 5480 | 2240 |   |   | DK-200, to CX-13 | 2980 |   | 25 | 8900 |   | 1 | 0 |   |   |
| RK-B | 168 | 6260 | 2610 |   |   | DK-400, CX-15 up | 4460 |   | 50 | 11650 |   | 3 | 0.04 |   |   |
| RK-C | 207 | 7890 | 3180 |   |   | Freight per string | 2350 |   | 75 | 14300 |   | 6 | 0.08 |   |   |
| RK-D | 246 | 9340 | 3720 |   |   | Recycle per string | 1350 |   | 100 | 17250 |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | 125 | 20900 |   |   |   |   |   |
| IEEE 485 Table 1 temperature factors (multiply battery size by this; also used to correct test results to 77 F) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Temp, F | Factor |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 40 | 1.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 45 | 1.25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 50 | 1.19 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 55 | 1.15 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 60 | 1.11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 65 | 1.08 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 66 | 1.072 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 67 | 1.064 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 68 | 1.056 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 69 | 1.048 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 70 | 1.04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 71 | 1.034 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 72 | 1.029 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 73 | 1.023 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 74 | 1.017 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 75 | 1.011 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 76 | 1.006 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 77 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 78 | 0.994 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 79 | 0.987 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 80 | 0.98 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (8 more rows in the original file)

**Sheet: Sizing**

| Sizing results and checks |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One line per station. The IEEE 485 cell sizing worksheets behind each line are on sheets S\_BZP to S\_HNP. |   |   |   |   |   |   |   |
|   | Buzzard Point | Kenilworth | Watts Branch | Foundry Branch | Oxon Run | Hains Point | Rule |
| Battery |   |   |   |   |   |   |   |
| Duty period, hours | 8 | 8 | 8 | 8 | 4 | 8 | E-26, 3.1 and 3.2 |
| Design temperature, F | 60 | 65 | 65 | 65 | 60 | 60 | E-26, 4.3 |
| Continuous load, A | 56.0057 | 52.1333 | 27.1905 | 34.9029 | 25.5533 | 20.4752 | Loads sheet |
| First-minute load, A | 201.506 | 195.133 | 110.691 | 118.903 | 116.553 | 111.975 | All trip coils at once |
| Uncorrected size, plates | 6.2107 | 5.6759 | 2.9736 | 3.8596 | 2.4814 | 2.2811 | Largest section + any-time load |
| Required, plates | 9.479 | 8.4287 | 4.4158 | 5.7316 | 3.7873 | 3.4816 | x temperature x 1.10 x 1.25 |
| Existing cell | CX-17 | CX-15 | CX-9 | CX-9 | CX-7 | CX-13 | Survey |
| New cell | CX-21 | CX-19 | CX-11 | CX-13 | CX-9 | CX-9 | Next larger standard cell |
| Ampere-hours, 8 h | 800 | 720 | 400 | 480 | 320 | 320 |   |
| Rack and charger |   |   |   |   |   |   |   |
| Rack | RK-D | RK-D | RK-B | RK-B | RK-A | RK-A | E-26, 6.1 |
| Rack / usable wall, in | 246 / 304 | 246 / 270 | 168 / 190 | 168 / 182 | 138 / 159 | 138 / 213 | E-26, 6.2 |
| Rack fits? | Fits | Fits | Fits | Fits | Fits | Fits |   |
| Charger duty, A | 92.6724 | 85.1333 | 45.5238 | 56.9029 | 40.22 | 35.1419 | E-26, 5.1 |
| Existing charger, A | 75 | 100 | 25 | 50 | 50 | 25 |   |
| Keep or replace | Replace | Keep | Replace | Replace | Keep | Replace | E-26, 5.2 |
| New charger, A | 100 | 0 | 50 | 75 | 0 | 50 | Feeders good to 125 A (E-26, 5.3) |
| Temporary battery |   |   |   |   |   |   |   |
| Unit | RB-800 | RB-800 | TB-1 | TB-1 | TB-1 | TB-1 |   |
| Plates needed / has | 6.6 / 10 | 6.1 / 10 | 3.4 / 6 | 4.4 / 6 | 2.9 / 6 | 2.6 / 6 | At 65 F and tested capacity |
| Carries full duty? | Yes | Yes | Yes | Yes | Yes | Yes | E-26, 7.1 |
| Would TB-1 carry it? | No | No | Yes | Yes | Yes | Yes | Own trailer |
| Would RB-480 carry it? | No | No | Yes | Yes | Yes | Yes | Smaller rental |
| Battery in place today |   |   |   |   |   |   |   |
| Last test, corrected | 0.7794 | 0.7859 | 0.8553 | 0.8242 | 0.8616 | 0.888 | Tests sheet. 80% is end of life |
| Share of today's full duty it can carry on the coldest recorded day | 0.9045 | 0.8974 | 1.0652 | 0.6833 | 0.9384 | 2.1042 | Under 100% is short now, before any new battery |
| How much the voltage used for constant-power loads matters (live) |   |   |   |   |   |   |   |
| Watts converted to amps at | Buzzard Point | Kenilworth | Watts Branch | Foundry Branch | Oxon Run | Hains Point |   |
| 105 | 9.479 | 8.4287 | 4.4158 | 5.7316 | 3.7873 | 3.4816 | Used here: end of discharge, highest current |
| 105 | CX-21 | CX-19 | CX-11 | CX-13 | CX-9 | CX-9 |   |
| 115 | 8.7957 | 7.7891 | 4.0854 | 5.3191 | 3.6251 | 3.2281 | About mid-discharge |
| 115 | CX-19 | CX-17 | CX-11 | CX-13 | CX-9 | CX-9 |   |
| 125 | 8.2217 | 7.2518 | 3.8078 | 4.9726 | 3.4888 | 3.0152 | Nameplate. Not conservative: the bus spends most of the duty below this |
| 125 | CX-19 | CX-17 | CX-9 | CX-11 | CX-9 | CX-9 |   |
| Continuous load runs the whole duty, so its plates scale directly with 1/V. All sizes are 60 cells. Cell type can be changed free until release for manufacture. |   |   |   |   |   |   |   |

**Sheet: Tests**

| Capacity tests corrected to 77 F |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The shop log reports percent of rated minutes with no temperature correction. IEEE 450 requires one. A warm room flatters a battery and a cool room marks it down. |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Station | Cell | Test date | Start temp, F | Minutes | Rated minutes | As logged | Factor | Corrected to 77 F | 80% reached? | Replace by (E-26, 8.2) | Remarks |
| CT-23-04 | BZP | CX-17 | 2023-05-09 | 71 | 443 | 480 | 0.9229 | 1.034 | 0.9543 | Above |   |   |
| CT-23-05 | KEN | CX-15 | 2023-05-11 | 70 | 437 | 480 | 0.9104 | 1.04 | 0.9468 | Above |   |   |
| CT-23-07 | WAT | CX-9 | 2023-06-06 | 75 | 448 | 480 | 0.9333 | 1.011 | 0.9436 | Above |   | Cells watered 2 wk prior |
| CT-23-08 | FDB | CX-9 | 2023-06-13 | 66 | 406 | 480 | 0.8458 | 1.072 | 0.9067 | Above |   | Vault cool |
| CT-23-11 | OXR | CX-7 | 2023-09-19 | 79 | 455 | 480 | 0.9479 | 0.987 | 0.9356 | Above |   |   |
| CT-23-12 | HNP | CX-13 | 2023-11-07 | 68 | 424 | 480 | 0.8833 | 1.056 | 0.9328 | Above |   |   |
| CT-26-02 | HNP | CX-13 | 2026-02-10 | 60 | 384 | 480 | 0.8 | 1.11 | 0.888 | Above |   | Lowest of the year so far. Shop wants this one first. |
| CT-26-03 | TB-1 | CX-13 | 2026-03-03 | 77 | 451 | 480 | 0.9396 | 1 | 0.9396 | Above |   | Trailer set. Tested at shop. |
| CT-26-05 | FDB | CX-9 | 2026-05-19 | 74 | 389 | 480 | 0.8104 | 1.017 | 0.8242 | Above |   | Cell 22 low, 1.71 V at end |
| CT-26-06 | WAT | CX-9 | 2026-06-02 | 78 | 413 | 480 | 0.8604 | 0.994 | 0.8553 | Above |   |   |
| CT-26-08 | OXR | CX-7 | 2026-06-16 | 80 | 422 | 480 | 0.8792 | 0.98 | 0.8616 | Above |   | Two jumpers retorqued before test |
| CT-26-09 | BZP | CX-17 | 2026-07-14 | 90 | 398 | 480 | 0.8292 | 0.94 | 0.7794 | End of life | 2027-07-14 | Exhaust fan out for repair, room hot |
| CT-26-10 | KEN | CX-15 | 2026-07-21 | 92 | 403 | 480 | 0.8396 | 0.936 | 0.7859 | End of life | 2027-07-21 | Room hot, test moved to 06:00 start |
| Trend |   |   |   |   |   |   |   |   |   |   |   |   |
| Station |   | 2023 corrected | 2026 corrected | Points lost per year |   | Latest test |   |   |   |   |   |   |
| BZP |   | 0.9543 | 0.7794 | 5.497 |   | 2026-07-14 |   |   |   |   |   |   |
| KEN |   | 0.9468 | 0.7859 | 5.0385 |   | 2026-07-21 |   |   |   |   |   |   |
| WAT |   | 0.9436 | 0.8553 | 2.955 |   | 2026-06-02 |   |   |   |   |   |   |
| FDB |   | 0.9067 | 0.8242 | 2.8149 |   | 2026-05-19 |   |   |   |   |   |   |
| OXR |   | 0.9356 | 0.8616 | 2.7005 |   | 2026-06-16 |   |   |   |   |   |   |
| HNP |   | 0.9328 | 0.888 | 1.981 |   | 2026-02-10 |   |   |   |   |   |   |
| The log calls all seven 2026 tests PASS. Corrected for temperature, Buzzard Point and Kenilworth are below 80% and must be replaced within one year of their tests. |   |   |   |   |   |   |   |   |   |   |   |   |
| Hains Point logged the lowest figure (80.0%) only because the room was at 60 F. Corrected, it is the healthiest of the six, so it is the right one to go last. |   |   |   |   |   |   |   |   |   |   |   |   |
| IEEE 450 has its own table of time correction factors; it was not in the folder. The IEEE 485 factors used here give the same verdicts. Buzzard Point would clear 80% only with a factor above 0.965, and Kenilworth only above 0.952. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: S\_BZP**

| Buzzard Point (BZP): battery and charger sizing worksheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IEEE 485 method, Standard E-26 Rev 3. String BAT-BZP-1, 60 cells, to 1.75 V per cell. |   |   |   |   |   |   |   |
| 1. Basis |   |   |   |   |   |   |   |
| Duty period, hours | 8 | No permanent generator (E-26, 3.1) |   |   |   |   |   |
| Minimum volts per cell | 1.75 | 105 V / 60 cells |   |   |   |   |   |
| Design electrolyte temperature, F | 60 | Lowest recorded, or 65 F with permanent heat and alarm (E-26, 4.3) |   |   |   |   |   |
| Temperature factor | 1.11 | IEEE 485 Table 1 |   |   |   |   |   |
| Design margin | 1.1 | Load growth (E-26, 4.2) |   |   |   |   |   |
| Aging factor | 1.25 | Full duty at 80% capacity (E-26, 4.1) |   |   |   |   |   |
| 2. Load by type, amps (from Loads) |   |   |   |   |   |   |   |
| Continuous | 56.0057 | Full duty. This is also the charger load |   |   |   |   |   |
| Emergency lighting | 12.5 |   |   |   |   |   |   |
| runs for, min | 90 |   |   |   |   |   |   |
| Timed load from time zero | 0 | None at this station |   |   |   |   |   |
| runs for, min | 0 |   |   |   |   |   |   |
| Trip coils, all together | 133 | Bus lockout at time zero |   |   |   |   |   |
| Reclose sequence, largest single load | 16 | One breaker at a time; spring motor runs after its own breaker closes, so these never overlap |   |   |   |   |   |
| Any-time load | 28 | Surge relief valve SRV-1 |   |   |   |   |   |
| 3. Duty cycle |   |   |   |   |   |   |   |
| Period | Start, min | End, min | Length, min | Amps | Change, amps |   | What is on |
| 1 | 0 | 1 | 1 | 201.506 | 201.506 |   | Continuous + lighting + all trip coils |
| 2 | 1 | 90 | 89 | 68.5057 | -133 |   | Continuous + lighting |
| 3 | 90 | 479 | 389 | 56.0057 | -12.5 |   | Continuous |
| 4 | 479 | 480 | 1 | 72.0057 | 16 |   | Continuous + one breaker closing |
| 4. Cell sizing, positive plates needed |   |   |   |   |   |   |   |
| Section / period | Amps | Change, amps | Length, min | Time to end of section, min | Amps per positive plate | Positive plates |   |
| Section 1, period 1 | 201.506 | 201.506 | 1 | 1 | 112 | 1.7992 |   |
| Section 1 total |   |   |   |   |   | 1.7992 |   |
| Section 2, period 1 | 201.506 | 201.506 | 1 | 90 | 32 | 6.2971 |   |
| Section 2, period 2 | 68.5057 | -133 | 89 | 89 | 32.2667 | -4.1219 |   |
| Section 2 total |   |   |   |   |   | 2.1752 |   |
| Section 3, period 1 | 201.506 | 201.506 | 1 | 479 | 10.02 | 20.1104 |   |
| Section 3, period 2 | 68.5057 | -133 | 89 | 478 | 10.04 | -13.247 |   |
| Section 3, period 3 | 56.0057 | -12.5 | 389 | 389 | 11.82 | -1.0575 |   |
| Section 3 total |   |   |   |   |   | 5.8058 |   |
| Section 4, period 1 | 201.506 | 201.506 | 1 | 480 | 10 | 20.1506 |   |
| Section 4, period 2 | 68.5057 | -133 | 89 | 479 | 10.02 | -13.2735 |   |
| Section 4, period 3 | 56.0057 | -12.5 | 389 | 390 | 11.8 | -1.0593 |   |
| Section 4, period 4 | 72.0057 | 16 | 1 | 1 | 112 | 0.1429 |   |
| Section 4 total |   |   |   |   |   | 5.9607 |   |
| Largest section | 5.9607 | Governing section |   |   |   |   |   |
| Any-time load, at the 1 min rate | 0.25 | Added to the governing section, worst time (IEEE 485 random load) |   |   |   |   |   |
| Uncorrected size, positive plates | 6.2107 |   |   |   |   |   |   |
| Required = uncorrected x temperature x margin x aging | 9.479 |   |   |   |   |   |   |
| Positive plates selected | 10 | Next larger standard cell (E-26, 4.4) |   |   |   |   |   |
| Cell selected | CX-21 |   |   |   |   |   |   |
| 8 h ampere-hours | 800 |   |   |   |   |   |   |
| Plates left over after all allowances | 0.521 |   |   |   |   |   |   |
| 5. Rack and charger |   |   |   |   |   |   |   |
| Rack | RK-D | Two tier, single row (E-26, 6.1) |   |   |   |   |   |
| Rack length, in | 246 |   |   |   |   |   |   |
| Usable wall, in | 304 | Room survey |   |   |   |   |   |
| Rack fits? | Fits |   |   |   |   |   |   |
| Charger load: continuous + 1.10 x Ah / 24 h | 92.6724 | E-26, 5.1. No emergency lighting |   |   |   |   |   |
| Existing charger, A | 75 |   |   |   |   |   |   |
| Existing charger age when new battery enters service, years | 15.3238 | Counted from 1 January of the year installed |   |   |   |   |   |
| Keep existing charger? | Replace | E-26, 5.2 |   |   |   |   |   |
| New charger, A (0 = keep existing) | 100 | Next standard rating |   |   |   |   |   |
| 6. Temporary battery, and the battery in place today |   |   |   |   |   |   |   |
| Temporary battery | RB-800 |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: S\_KEN**

| Kenilworth (KEN): battery and charger sizing worksheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IEEE 485 method, Standard E-26 Rev 3. String BAT-KEN-1, 60 cells, to 1.75 V per cell. |   |   |   |   |   |   |   |
| 1. Basis |   |   |   |   |   |   |   |
| Duty period, hours | 8 | No permanent generator (E-26, 3.1) |   |   |   |   |   |
| Minimum volts per cell | 1.75 | 105 V / 60 cells |   |   |   |   |   |
| Design electrolyte temperature, F | 65 | Lowest recorded, or 65 F with permanent heat and alarm (E-26, 4.3) |   |   |   |   |   |
| Temperature factor | 1.08 | IEEE 485 Table 1 |   |   |   |   |   |
| Design margin | 1.1 | Load growth (E-26, 4.2) |   |   |   |   |   |
| Aging factor | 1.25 | Full duty at 80% capacity (E-26, 4.1) |   |   |   |   |   |
| 2. Load by type, amps (from Loads) |   |   |   |   |   |   |   |
| Continuous | 52.1333 | Full duty. This is also the charger load |   |   |   |   |   |
| Emergency lighting | 11 |   |   |   |   |   |   |
| runs for, min | 120 |   |   |   |   |   |   |
| Timed load from time zero | 18 | Seal water backup pump P-SW2 |   |   |   |   |   |
| runs for, min | 30 |   |   |   |   |   |   |
| Trip coils, all together | 114 | Bus lockout at time zero |   |   |   |   |   |
| Reclose sequence, largest single load | 14 | One breaker at a time; spring motor runs after its own breaker closes, so these never overlap |   |   |   |   |   |
| Any-time load | 0 | None at this station |   |   |   |   |   |
| 3. Duty cycle |   |   |   |   |   |   |   |
| Period | Start, min | End, min | Length, min | Amps | Change, amps |   | What is on |
| 1 | 0 | 1 | 1 | 195.133 | 195.133 |   | Continuous + lighting + timed + all trip coils |
| 2 | 1 | 30 | 29 | 81.1333 | -114 |   | Continuous + lighting + timed |
| 3 | 30 | 120 | 90 | 63.1333 | -18 |   | Continuous + lighting |
| 4 | 120 | 479 | 359 | 52.1333 | -11 |   | Continuous |
| 5 | 479 | 480 | 1 | 66.1333 | 14 |   | Continuous + one breaker closing |
| 4. Cell sizing, positive plates needed |   |   |   |   |   |   |   |
| Section / period | Amps | Change, amps | Length, min | Time to end of section, min | Amps per positive plate | Positive plates |   |
| Section 1, period 1 | 195.133 | 195.133 | 1 | 1 | 112 | 1.7423 |   |
| Section 1 total |   |   |   |   |   | 1.7423 |   |
| Section 2, period 1 | 195.133 | 195.133 | 1 | 30 | 57.6 | 3.3877 |   |
| Section 2, period 2 | 81.1333 | -114 | 29 | 29 | 58.88 | -1.9361 |   |
| Section 2 total |   |   |   |   |   | 1.4516 |   |
| Section 3, period 1 | 195.133 | 195.133 | 1 | 120 | 26.8 | 7.2811 |   |
| Section 3, period 2 | 81.1333 | -114 | 29 | 119 | 26.9733 | -4.2264 |   |
| Section 3, period 3 | 63.1333 | -18 | 90 | 90 | 32 | -0.5625 |   |
| Section 3 total |   |   |   |   |   | 2.4922 |   |
| Section 4, period 1 | 195.133 | 195.133 | 1 | 479 | 10.02 | 19.4744 |   |
| Section 4, period 2 | 81.1333 | -114 | 29 | 478 | 10.04 | -11.3546 |   |
| Section 4, period 3 | 63.1333 | -18 | 90 | 449 | 10.62 | -1.6949 |   |
| Section 4, period 4 | 52.1333 | -11 | 359 | 359 | 12.43 | -0.885 |   |
| Section 4 total |   |   |   |   |   | 5.5399 |   |
| Section 5, period 1 | 195.133 | 195.133 | 1 | 480 | 10 | 19.5133 |   |
| Section 5, period 2 | 81.1333 | -114 | 29 | 479 | 10.02 | -11.3772 |   |
| Section 5, period 3 | 63.1333 | -18 | 90 | 450 | 10.6 | -1.6981 |   |
| Section 5, period 4 | 52.1333 | -11 | 359 | 360 | 12.4 | -0.8871 |   |
| Section 5, period 5 | 66.1333 | 14 | 1 | 1 | 112 | 0.125 |   |
| Section 5 total |   |   |   |   |   | 5.6759 |   |
| Largest section | 5.6759 | Governing section |   |   |   |   |   |
| Any-time load, at the 1 min rate | 0 | Added to the governing section, worst time (IEEE 485 random load) |   |   |   |   |   |
| Uncorrected size, positive plates | 5.6759 |   |   |   |   |   |   |
| Required = uncorrected x temperature x margin x aging | 8.4287 |   |   |   |   |   |   |
| Positive plates selected | 9 | Next larger standard cell (E-26, 4.4) |   |   |   |   |   |
| Cell selected | CX-19 |   |   |   |   |   |   |
| 8 h ampere-hours | 720 |   |   |   |   |   |   |
| Plates left over after all allowances | 0.5713 |   |   |   |   |   |   |
| 5. Rack and charger |   |   |   |   |   |   |   |
| Rack | RK-D | Two tier, single row (E-26, 6.1) |   |   |   |   |   |
| Rack length, in | 246 |   |   |   |   |   |   |
| Usable wall, in | 270 | Room survey |   |   |   |   |   |
| Rack fits? | Fits |   |   |   |   |   |   |

… (16 more rows in the original file)

**Sheet: S\_WAT**

| Watts Branch (WAT): battery and charger sizing worksheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IEEE 485 method, Standard E-26 Rev 3. String BAT-WAT-1, 60 cells, to 1.75 V per cell. |   |   |   |   |   |   |   |
| 1. Basis |   |   |   |   |   |   |   |
| Duty period, hours | 8 | Generator is there but the charger is on normal-power panel PP-2, so 8 h (E-26, 3.2) |   |   |   |   |   |
| Minimum volts per cell | 1.75 | 105 V / 60 cells |   |   |   |   |   |
| Design electrolyte temperature, F | 65 | Lowest recorded, or 65 F with permanent heat and alarm (E-26, 4.3) |   |   |   |   |   |
| Temperature factor | 1.08 | IEEE 485 Table 1 |   |   |   |   |   |
| Design margin | 1.1 | Load growth (E-26, 4.2) |   |   |   |   |   |
| Aging factor | 1.25 | Full duty at 80% capacity (E-26, 4.1) |   |   |   |   |   |
| 2. Load by type, amps (from Loads) |   |   |   |   |   |   |   |
| Continuous | 27.1905 | Full duty. This is also the charger load |   |   |   |   |   |
| Emergency lighting | 7.5 |   |   |   |   |   |   |
| runs for, min | 90 |   |   |   |   |   |   |
| Timed load from time zero | 0 | None at this station |   |   |   |   |   |
| runs for, min | 0 |   |   |   |   |   |   |
| Trip coils, all together | 76 | Bus lockout at time zero |   |   |   |   |   |
| Reclose sequence, largest single load | 14 | One breaker at a time; spring motor runs after its own breaker closes, so these never overlap |   |   |   |   |   |
| Any-time load | 0 | None at this station |   |   |   |   |   |
| 3. Duty cycle |   |   |   |   |   |   |   |
| Period | Start, min | End, min | Length, min | Amps | Change, amps |   | What is on |
| 1 | 0 | 1 | 1 | 110.691 | 110.691 |   | Continuous + lighting + all trip coils |
| 2 | 1 | 90 | 89 | 34.6905 | -76 |   | Continuous + lighting |
| 3 | 90 | 479 | 389 | 27.1905 | -7.5 |   | Continuous |
| 4 | 479 | 480 | 1 | 41.1905 | 14 |   | Continuous + one breaker closing |
| 4. Cell sizing, positive plates needed |   |   |   |   |   |   |   |
| Section / period | Amps | Change, amps | Length, min | Time to end of section, min | Amps per positive plate | Positive plates |   |
| Section 1, period 1 | 110.691 | 110.691 | 1 | 1 | 112 | 0.9883 |   |
| Section 1 total |   |   |   |   |   | 0.9883 |   |
| Section 2, period 1 | 110.691 | 110.691 | 1 | 90 | 32 | 3.4591 |   |
| Section 2, period 2 | 34.6905 | -76 | 89 | 89 | 32.2667 | -2.3554 |   |
| Section 2 total |   |   |   |   |   | 1.1037 |   |
| Section 3, period 1 | 110.691 | 110.691 | 1 | 479 | 10.02 | 11.047 |   |
| Section 3, period 2 | 34.6905 | -76 | 89 | 478 | 10.04 | -7.5697 |   |
| Section 3, period 3 | 27.1905 | -7.5 | 389 | 389 | 11.82 | -0.6345 |   |
| Section 3 total |   |   |   |   |   | 2.8427 |   |
| Section 4, period 1 | 110.691 | 110.691 | 1 | 480 | 10 | 11.069 |   |
| Section 4, period 2 | 34.6905 | -76 | 89 | 479 | 10.02 | -7.5848 |   |
| Section 4, period 3 | 27.1905 | -7.5 | 389 | 390 | 11.8 | -0.6356 |   |
| Section 4, period 4 | 41.1905 | 14 | 1 | 1 | 112 | 0.125 |   |
| Section 4 total |   |   |   |   |   | 2.9736 |   |
| Largest section | 2.9736 | Governing section |   |   |   |   |   |
| Any-time load, at the 1 min rate | 0 | Added to the governing section, worst time (IEEE 485 random load) |   |   |   |   |   |
| Uncorrected size, positive plates | 2.9736 |   |   |   |   |   |   |
| Required = uncorrected x temperature x margin x aging | 4.4158 |   |   |   |   |   |   |
| Positive plates selected | 5 | Next larger standard cell (E-26, 4.4) |   |   |   |   |   |
| Cell selected | CX-11 |   |   |   |   |   |   |
| 8 h ampere-hours | 400 |   |   |   |   |   |   |
| Plates left over after all allowances | 0.5842 |   |   |   |   |   |   |
| 5. Rack and charger |   |   |   |   |   |   |   |
| Rack | RK-B | Two tier, single row (E-26, 6.1) |   |   |   |   |   |
| Rack length, in | 168 |   |   |   |   |   |   |
| Usable wall, in | 190 | Room survey |   |   |   |   |   |
| Rack fits? | Fits |   |   |   |   |   |   |
| Charger load: continuous + 1.10 x Ah / 24 h | 45.5238 | E-26, 5.1. No emergency lighting |   |   |   |   |   |
| Existing charger, A | 25 |   |   |   |   |   |   |
| Existing charger age when new battery enters service, years | 28.3532 | Counted from 1 January of the year installed |   |   |   |   |   |
| Keep existing charger? | Replace | E-26, 5.2 |   |   |   |   |   |
| New charger, A (0 = keep existing) | 50 | Next standard rating |   |   |   |   |   |
| 6. Temporary battery, and the battery in place today |   |   |   |   |   |   |   |
| Temporary battery | TB-1 |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: S\_FDB**

| Foundry Branch (FDB): battery and charger sizing worksheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IEEE 485 method, Standard E-26 Rev 3. String BAT-FDB-1, 60 cells, to 1.75 V per cell. |   |   |   |   |   |   |   |
| 1. Basis |   |   |   |   |   |   |   |
| Duty period, hours | 8 | No permanent generator (E-26, 3.1) |   |   |   |   |   |
| Minimum volts per cell | 1.75 | 105 V / 60 cells |   |   |   |   |   |
| Design electrolyte temperature, F | 65 | Lowest recorded, or 65 F with permanent heat and alarm (E-26, 4.3) |   |   |   |   |   |
| Temperature factor | 1.08 | IEEE 485 Table 1 |   |   |   |   |   |
| Design margin | 1.1 | Load growth (E-26, 4.2) |   |   |   |   |   |
| Aging factor | 1.25 | Full duty at 80% capacity (E-26, 4.1) |   |   |   |   |   |
| 2. Load by type, amps (from Loads) |   |   |   |   |   |   |   |
| Continuous | 34.9029 | Full duty. This is also the charger load |   |   |   |   |   |
| Emergency lighting | 8 |   |   |   |   |   |   |
| runs for, min | 90 |   |   |   |   |   |   |
| Timed load from time zero | 0 | None at this station |   |   |   |   |   |
| runs for, min | 0 |   |   |   |   |   |   |
| Trip coils, all together | 76 | Bus lockout at time zero |   |   |   |   |   |
| Reclose sequence, largest single load | 14 | One breaker at a time; spring motor runs after its own breaker closes, so these never overlap |   |   |   |   |   |
| Any-time load | 12 | Sluice gate SG-2 actuator |   |   |   |   |   |
| 3. Duty cycle |   |   |   |   |   |   |   |
| Period | Start, min | End, min | Length, min | Amps | Change, amps |   | What is on |
| 1 | 0 | 1 | 1 | 118.903 | 118.903 |   | Continuous + lighting + all trip coils |
| 2 | 1 | 90 | 89 | 42.9029 | -76 |   | Continuous + lighting |
| 3 | 90 | 479 | 389 | 34.9029 | -8 |   | Continuous |
| 4 | 479 | 480 | 1 | 48.9029 | 14 |   | Continuous + one breaker closing |
| 4. Cell sizing, positive plates needed |   |   |   |   |   |   |   |
| Section / period | Amps | Change, amps | Length, min | Time to end of section, min | Amps per positive plate | Positive plates |   |
| Section 1, period 1 | 118.903 | 118.903 | 1 | 1 | 112 | 1.0616 |   |
| Section 1 total |   |   |   |   |   | 1.0616 |   |
| Section 2, period 1 | 118.903 | 118.903 | 1 | 90 | 32 | 3.7157 |   |
| Section 2, period 2 | 42.9029 | -76 | 89 | 89 | 32.2667 | -2.3554 |   |
| Section 2 total |   |   |   |   |   | 1.3603 |   |
| Section 3, period 1 | 118.903 | 118.903 | 1 | 479 | 10.02 | 11.8666 |   |
| Section 3, period 2 | 42.9029 | -76 | 89 | 478 | 10.04 | -7.5697 |   |
| Section 3, period 3 | 34.9029 | -8 | 389 | 389 | 11.82 | -0.6768 |   |
| Section 3 total |   |   |   |   |   | 3.62 |   |
| Section 4, period 1 | 118.903 | 118.903 | 1 | 480 | 10 | 11.8903 |   |
| Section 4, period 2 | 42.9029 | -76 | 89 | 479 | 10.02 | -7.5848 |   |
| Section 4, period 3 | 34.9029 | -8 | 389 | 390 | 11.8 | -0.678 |   |
| Section 4, period 4 | 48.9029 | 14 | 1 | 1 | 112 | 0.125 |   |
| Section 4 total |   |   |   |   |   | 3.7525 |   |
| Largest section | 3.7525 | Governing section |   |   |   |   |   |
| Any-time load, at the 1 min rate | 0.1071 | Added to the governing section, worst time (IEEE 485 random load) |   |   |   |   |   |
| Uncorrected size, positive plates | 3.8596 |   |   |   |   |   |   |
| Required = uncorrected x temperature x margin x aging | 5.7316 |   |   |   |   |   |   |
| Positive plates selected | 6 | Next larger standard cell (E-26, 4.4) |   |   |   |   |   |
| Cell selected | CX-13 |   |   |   |   |   |   |
| 8 h ampere-hours | 480 |   |   |   |   |   |   |
| Plates left over after all allowances | 0.2684 |   |   |   |   |   |   |
| 5. Rack and charger |   |   |   |   |   |   |   |
| Rack | RK-B | Two tier, single row (E-26, 6.1) |   |   |   |   |   |
| Rack length, in | 168 |   |   |   |   |   |   |
| Usable wall, in | 182 | Room survey |   |   |   |   |   |
| Rack fits? | Fits |   |   |   |   |   |   |
| Charger load: continuous + 1.10 x Ah / 24 h | 56.9029 | E-26, 5.1. No emergency lighting |   |   |   |   |   |
| Existing charger, A | 50 |   |   |   |   |   |   |
| Existing charger age when new battery enters service, years | 4.4134 | Counted from 1 January of the year installed |   |   |   |   |   |
| Keep existing charger? | Replace | E-26, 5.2 |   |   |   |   |   |
| New charger, A (0 = keep existing) | 75 | Next standard rating |   |   |   |   |   |
| 6. Temporary battery, and the battery in place today |   |   |   |   |   |   |   |
| Temporary battery | TB-1 |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: S\_OXR**

| Oxon Run (OXR): battery and charger sizing worksheet |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| IEEE 485 method, Standard E-26 Rev 3. String BAT-OXR-1, 60 cells, to 1.75 V per cell. |   |   |   |   |   |   |   |
| 1. Basis |   |   |   |   |   |   |   |
| Duty period, hours | 4 | Generator with automatic transfer, and charger on EP-1: 4 h allowed (E-26, 3.2) |   |   |   |   |   |
| Minimum volts per cell | 1.75 | 105 V / 60 cells |   |   |   |   |   |
| Design electrolyte temperature, F | 60 | Lowest recorded, or 65 F with permanent heat and alarm (E-26, 4.3) |   |   |   |   |   |
| Temperature factor | 1.11 | IEEE 485 Table 1 |   |   |   |   |   |
| Design margin | 1.1 | Load growth (E-26, 4.2) |   |   |   |   |   |
| Aging factor | 1.25 | Full duty at 80% capacity (E-26, 4.1) |   |   |   |   |   |
| 2. Load by type, amps (from Loads) |   |   |   |   |   |   |   |
| Continuous | 25.5533 | Full duty. This is also the charger load |   |   |   |   |   |
| Emergency lighting | 7 |   |   |   |   |   |   |
| runs for, min | 90 |   |   |   |   |   |   |
| Timed load from time zero | 0 | None at this station |   |   |   |   |   |
| runs for, min | 0 |   |   |   |   |   |   |
| Trip coils, all together | 84 | Bus lockout at time zero |   |   |   |   |   |
| Reclose sequence, largest single load | 92 | One breaker at a time; spring motor runs after its own breaker closes, so these never overlap |   |   |   |   |   |
| Any-time load | 0 | None at this station |   |   |   |   |   |
| 3. Duty cycle |   |   |   |   |   |   |   |
| Period | Start, min | End, min | Length, min | Amps | Change, amps |   | What is on |
| 1 | 0 | 1 | 1 | 116.553 | 116.553 |   | Continuous + lighting + all trip coils |
| 2 | 1 | 90 | 89 | 32.5533 | -84 |   | Continuous + lighting |
| 3 | 90 | 239 | 149 | 25.5533 | -7 |   | Continuous |
| 4 | 239 | 240 | 1 | 117.553 | 92 |   | Continuous + one breaker closing |
| 4. Cell sizing, positive plates needed |   |   |   |   |   |   |   |
| Section / period | Amps | Change, amps | Length, min | Time to end of section, min | Amps per positive plate | Positive plates |   |
| Section 1, period 1 | 116.553 | 116.553 | 1 | 1 | 112 | 1.0407 |   |
| Section 1 total |   |   |   |   |   | 1.0407 |   |
| Section 2, period 1 | 116.553 | 116.553 | 1 | 90 | 32 | 3.6423 |   |
| Section 2, period 2 | 32.5533 | -84 | 89 | 89 | 32.2667 | -2.6033 |   |
| Section 2 total |   |   |   |   |   | 1.039 |   |
| Section 3, period 1 | 116.553 | 116.553 | 1 | 239 | 16.8617 | 6.9123 |   |
| Section 3, period 2 | 32.5533 | -84 | 89 | 238 | 16.9233 | -4.9636 |   |
| Section 3, period 3 | 25.5533 | -7 | 149 | 149 | 23.755 | -0.2947 |   |
| Section 3 total |   |   |   |   |   | 1.6541 |   |
| Section 4, period 1 | 116.553 | 116.553 | 1 | 240 | 16.8 | 6.9377 |   |
| Section 4, period 2 | 32.5533 | -84 | 89 | 239 | 16.8617 | -4.9817 |   |
| Section 4, period 3 | 25.5533 | -7 | 149 | 150 | 23.65 | -0.296 |   |
| Section 4, period 4 | 117.553 | 92 | 1 | 1 | 112 | 0.8214 |   |
| Section 4 total |   |   |   |   |   | 2.4814 |   |
| Largest section | 2.4814 | Governing section |   |   |   |   |   |
| Any-time load, at the 1 min rate | 0 | Added to the governing section, worst time (IEEE 485 random load) |   |   |   |   |   |
| Uncorrected size, positive plates | 2.4814 |   |   |   |   |   |   |
| Required = uncorrected x temperature x margin x aging | 3.7873 |   |   |   |   |   |   |
| Positive plates selected | 4 | Next larger standard cell (E-26, 4.4) |   |   |   |   |   |
| Cell selected | CX-9 |   |   |   |   |   |   |
| 8 h ampere-hours | 320 |   |   |   |   |   |   |
| Plates left over after all allowances | 0.2127 |   |   |   |   |   |   |
| 5. Rack and charger |   |   |   |   |   |   |   |
| Rack | RK-A | Two tier, single row (E-26, 6.1) |   |   |   |   |   |
| Rack length, in | 138 |   |   |   |   |   |   |
| Usable wall, in | 159 | Room survey |   |   |   |   |   |
| Rack fits? | Fits |   |   |   |   |   |   |
| Charger load: continuous + 1.10 x Ah / 24 h | 40.22 | E-26, 5.1. No emergency lighting |   |   |   |   |   |
| Existing charger, A | 50 |   |   |   |   |   |   |
| Existing charger age when new battery enters service, years | 7.5838 | Counted from 1 January of the year installed |   |   |   |   |   |
| Keep existing charger? | Keep | E-26, 5.2 |   |   |   |   |   |
| New charger, A (0 = keep existing) | 0 | Next standard rating |   |   |   |   |   |
| 6. Temporary battery, and the battery in place today |   |   |   |   |   |   |   |
| Temporary battery | TB-1 |   |   |   |   |   |   |

… (9 more rows in the original file)

… (9 more sheets in the original file: S\_HNP, Estimate, Schedule, Gantt, Budget, Labor\_Hours, Calendar, Options, Checks)

## 27-E-114\_Memo\_to\_Director.docx

[Open the file](output/27-E-114_Memo_to_Director.docx) · Word document, 96 KB

**MEMORANDUM**

**To:** Rosemary Berry, Director

**From:** Donna Lane, Electrical Engineering Support

**Date:** September 18, 2026

**Subject:** Pump station batteries (27-E-114): what to promise the Committee on October 22

**We cannot stand behind the June statement as made.** Finishing all six stations by September 30, 2027 would cost \$800,700, which is \$95,700 over the \$705,000 FY2027 allotment. The crew and the station calendars would allow it. The money does not, and it would still be \$10,300 over with every dollar of contingency taken out.

**I recommend we promise this instead:** five stations in FY2027 for \$689,400, all back on their own batteries by August 31, 2027, and Hains Point in early FY2028 for \$113,000, done by November 30, 2027. The total is \$802,400. It stays inside the FY2027 ceiling and inside the \$125,000 not yet committed on the FY2028 line.

| **Station**        | **We plan**      | **We promise**    | **FY2027**    | **FY2028**    |
|--------------------|------------------|-------------------|---------------|---------------|
| **Buzzard Point**  | April 29, 2027   | May 14, 2027      | \$184,200     |               |
| **Watts Branch**   | May 10, 2027     | May 14, 2027      | \$117,200     |               |
| **Foundry Branch** | June 1, 2027     | June 30, 2027     | \$132,300     |               |
| **Kenilworth**     | June 24, 2027    | July 21, 2027     | \$157,900     |               |
| **Oxon Run**       | August 2, 2027   | August 31, 2027   | \$97,800      |               |
| **Hains Point**    | November 8, 2027 | November 30, 2027 |               | \$113,000     |
| **Total**          |                  |                   | **\$689,400** | **\$113,000** |
| **Funding**        |                  |                   | \$705,000     | \$125,000     |

Costs include contingency and G&A. Dates are when each station is back on its own battery.

(picture: Timeline, February to December 2027. Bars show each station on a temporary battery, diamonds show the promised date.)

Bars: station running on a temporary battery. Diamonds: promised date.

##### Why the June figure does not hold

The \$705,000 was priced on batteries the same size as the ones in place. Loads have grown since those went in. Five of the six stations now need a larger battery to meet our standard. Hains Point needs a smaller one, because two of its pumps are gone.

##### Why Hains Point waits

It has the healthiest battery of the six. The shop log shows it lowest, at 80% of rated capacity, but it was tested in a cold room. Corrected for temperature it is at 89%, and it has about twice the capacity its load now needs. Corrected the same way, Buzzard Point (78%) and Kenilworth (79%) are below the 80% end-of-life mark. Our standard requires both to be replaced by mid July 2027.

##### What could go wrong

- **Buzzard Point is the tight one.** Pumping Operations needs it and Watts Branch finished by May 14, before storm season. That takes a \$5,300 rush charge and a purchase order by November 23. We can absorb one lost week on the order. With two, one of those stations waits until November 2027.

- **FY2027 has \$15,600 to spare** after \$69,500 of contingency. Hains Point material must not arrive before October 1, 2027, or it lands in FY2027 and breaks the ceiling.

- **Four stations are short today.** By calculation, on the coldest day the old batteries could not carry a full-length outage: about two-thirds of it at Foundry Branch, and 90 to 94% at Buzzard Point, Kenilworth and Oxon Run. The program fixes this. We should agree on backup cover with Pumping Operations for this winter.

##### What we looked at and turned down

- **Ask the Board to raise the FY2027 ceiling.** Its vote is in April 2027. It would gain about ten weeks, on the battery that least needs it.

- **Replace with the same sizes.** Five of the six would not meet our standard on the day they went in.

- **Hold back a different station.** Holding Oxon Run leaves only \$2,100 under the ceiling, and a weaker battery in service.

- **Skip the rush charge.** Buzzard Point’s battery would arrive three days after its deadline.

- **Move SCADA equipment at Foundry Branch to its own \$16,900 power supply.** It cannot happen before mid September 2027. A vault heater (\$3,870 plus three crew-days) lets the right battery fit the room now.

##### What we need the Committee to approve

1.  The revised promise: five stations by August 31, 2027 and all six by November 30, 2027.

2.  Moving Hains Point to FY2028, with \$113,100 committed from that year’s program line. We are not asking for more FY2027 money.

3.  One purchase order to Tidewater for all six batteries, \$382,700 before contingency and G&A, issued by November 23. Ordering all six together earns an 8% discount on the cells.

4.  A trailer battery rental, \$24,800 as planned and up to \$30,400 if Kenilworth slips, and the Foundry Branch heater. The heater starts right after approval.

**If you are asked about June:** five of the six will be done by the date you gave, inside the money you gave. The sixth has the healthiest battery and follows by November 30, 2027, from FY2028 funds.
