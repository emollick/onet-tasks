# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Node4\_environmental\_case.docx

[Open the file](output/Node4_environmental_case.docx) · Word document, 207 KB

For the concept review on 30 April 2026, and for the Gulf of Maine Shellfish Monitoring Cooperative. Microsystems Engineering, 27 April 2026. Workbook: Node4_environmental_case.xlsx. Quality check under EP-07: not yet done.

#### 1. What we recommend

**Put forward a Node 4 that is serviced once a year, in May, when the co-op’s boat is already out for the lease inspection.** That ends the fall trip, which outweighs everything else we looked at. Over five years one station would cause about **257 kg of CO2e**, against 1,725 to 1,867 kg for the three concepts as pitched. (CO2e adds up all warming gases as if they were CO2.)

No single pitch gets there. This mix does, and every part of it has been tested:

| **Choice**    | **Recommendation**                                                                                            | **Main reason**                                                                                                                                                                              |
|---------------|---------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Chip          | **Chip B** (capacitive)                                                                                       | The only one of the three without lead that depends on a legal exemption ending in 2027, before we ship                                                                                      |
| Keeping clean | **Chlorine electrodes (EC), 15 minutes in every hour, switched on only when the water is above 5 °C (41 °F)** | Holds salinity in spec for a full year. Nothing fouled in the winter trial at 2.4 to 5.4 °C with the electrodes off, and the winter rest is what lets the rechargeable battery last the year |
| Battery       | **Rechargeable lithium-ion**, recharged on deck each May                                                      | Carries the year with the co-op’s 20% reserve, cold and five years old. About two packs per station in five years instead of ten                                                             |
| Chip foundry  | **Kvarnholm**, Sweden, one lot of six wafers                                                                  | We need about four wafers. Merrimack’s smallest lot is 25, and the surplus would be scrap                                                                                                    |
| Parts list    | **Five changes**: O-rings, O-ring grease, wiring, chip coating, anode                                         | The first four remove PFAS. The fifth cuts zinc in the water by 98%. All five have passed our tests (section 5)                                                                              |

**The condition.** Nobody has yet run any option for a full year in one go. The dock data say this design stays in spec at the warmest station in the warmest year, but by a small margin: 0.047 psu against a limit of 0.050. (Psu is the unit of salinity; seawater here is about 30.) We ask the review board to approve the concept now, and to make design freeze depend on the one-year test in section 6.

#### 2. How the options compare over five years at one station

(picture: Stacked bar chart of kg CO2e per station over five years for seven designs. Designs with a fall trip total 1,725 to 1,867, of which the boat is 1,464. Once-a-year designs total about 257.)

Figure 1. The fall boat trip outweighs everything else. Only once-a-year designs avoid it.

| **Design**                         | **Services a year** | **Nodes** | **Batteries** | **Fall boat** | **Total, kg CO2e** | **Can we use it?**                                     |
|------------------------------------|---------------------|-----------|---------------|---------------|--------------------|--------------------------------------------------------|
| Node 3 carried on (TBT plugs)      | 2                   | 144       | 113           | 1,464         | 1,746              | No: TBT, and lead in the chip                          |
| 1 Clear Light (UV, Chip A)         | 2                   | 160       | 219           | 1,464         | 1,867              | No: lead in the chip                                   |
| 2 Salt (EC always on, Chip B)      | 2                   | 148       | 219           | 1,464         | 1,855              | Yes, but needs the fall trip as pitched                |
| 3 Shaker (ultrasonic, Chip C)      | 2                   | 141       | 95            | 1,464         | 1,725              | No: lead in the chip                                   |
| Clear Light, moved to Chip B       | 2                   | 158       | 219           | 1,464         | 1,862              | Yes, but needs the fall trip                           |
| Shaker, once a year                | 1                   | 141       | 95            | 0             | 258                | No: lead in the chip                                   |
| TBT plugs with Chip B, once a year | 1                   | 141       | 95            | 0             | 256                | No: TBT                                                |
| Ours, chip from Merrimack          | 1                   | 147       | 95            | 0             | 262                | Yes, same open points                                  |
| Ours, throwaway lithium battery    | 1                   | 141       | 110           | 0             | 271                | Only if the rechargeable fell short (our battery rule) |
| **Recommended**                    | 1                   | 141       | 95            | 0             | 257                | **Yes, once the open points close**                    |

Totals also include anodes and seals. “Nodes” counts 1.36 per station, because the co-op lost 3 nodes in 42 node-years and each has to be replaced. We left out what happens anyway: the May trip, moorings and other boat work. Freight and end-of-life treatment are not counted.

**How sure is this?** Our material figures are good to about 30%. The gap between one and two services a year is far bigger than that. The five once-a-year designs are within 30% of each other, so climate does not choose between them. The rules on lead, TBT and batteries do.

**Why lead and TBT rule designs out.** Chip A’s glass seal and Chip C’s vibrating film both contain lead. The amounts are tiny, but the EU limit applies to the material itself, not to the whole product, so both need exemptions that end in 2027. We first ship in 2028. TBT is barred from submerged gear in the EU, and we sell one build in every market.

**Why the first-pass table came out differently.** It compared one node leaving the dock and left out the boat, because every pitch needed two services a year. It also judged foundries by gas per good chip. On that measure Merrimack wins, even after allowing for the 12% of hours its scrubber is down. But we would cause a whole lot to be made: 27 wafers started at Merrimack against 7 at Kvarnholm, for the same 640 nodes. Counting gas, power and materials, that is 10.7 kg per node from Merrimack and 6.6 kg from Kvarnholm, which has no scrubber yet. The chip is a small part of the total, so this choice matters far less than the fall trip. **It flips to Merrimack if we ever need a second Kvarnholm lot**, which happens above about 980 nodes.

#### 3. Why once a year works

(picture: Line chart of salinity error from one May service to the next at station DX-3 in 2024 temperatures. The chlorine electrode line rises through summer, flattens in winter and ends at 0.047, under the 0.050 limit. The copper guard passes the limit in late summer.)

Figure 2. Salinity error from one May to the next at DX-3, the warmest station, in 2024, the warmest year. Calibration, sensor drift and fouling added together.

Growth follows warmth. In Alice West’s dock trial the error rose in step with how warm the water had been and for how long, and in winter it stopped. The pitches took the summer rate and ran it straight through the winter, which is how they arrived at eight months and two services.

The battery is the second half. With the electrodes on all year, the node needs 444 watt-hours including reserve, and the rechargeable holds 401 when cold and old. Switched off in cold water, it needs 386. If the switch ever stuck on, the battery would eat into its reserve but still reach May.

The others do not get there. UV needs about 1,130 watt-hours a year with reserve even on our most frugal chip, and the biggest battery that fits holds about 710. The copper guard and the 5-minute chlorine setting foul too fast for DX-3 even with a fall trip.

#### 4. The co-op’s five questions

##### Q1. Is there a version that does not need the fall trip?

**Yes on paper, at every station in every year of your records, DX-3 included. It still has to be proved in the water.** At DX-3 in 2024 the error on the last day before service comes to 0.047 psu, or 0.048 if two May rounds fall as far apart as they ever have (374 days). Your limit is 0.050.

It would save about **2,000 gallons of diesel and 20.5 metric tons of CO2 over five years** for all 14 stations. That uses the average of your last three fall trips, 401 gallons a year, including the 2024 charter and the 2025 day that turned back, and the US EPA figure of 10.21 kg of CO2 per gallon burned.

The margin is thin. Fouling 11% faster than at our dock, or a year about 1 °C warmer than 2024, would use it up. The battery would start on its reserve a little before that. If the test fails, the fall trip stays and so does its fuel.

##### Q2. What goes in the water?

**Mainly chlorine in season, and aluminium and a little zinc from the anode that protects the housing.** The last two columns are a first look at strength right at the guard: a day’s release mixed into the water passing through a space 13 cm (5 in) square at DX-3’s average current, the slowest of the 14.

| **From each node**                                                   | **Per day** | **Strength at the guard**               | **Published guideline**\*    | **Does it matter?**                                                                                                                                                                                                     |
|----------------------------------------------------------------------|-------------|-----------------------------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Recommended: chlorine**, about 290 days a year; none in cold water | 124 mg      | 1.7 µg/L on average, 6.8 during a pulse | 7.5 long-term, 13 short-term | We think not, a few feet away. At the dock the smell was gone in about a minute, and barnacles 15 cm away were unharmed. In slack water it could pass the guideline close to the guard. Not yet measured beside oysters |
| **Recommended: aluminium**, new anode                                | 409 mg      | 5.6 µg/L                                | None in the US               | Not expected to. Calculated, not weighed                                                                                                                                                                                |
| **Recommended: zinc**, new anode                                     | 28 mg       | 0.4 µg/L                                | 81                           | No                                                                                                                                                                                                                      |
| Node 3 today: zinc                                                   | 1,250 mg    | 17 µg/L                                 | 81                           | Below the guideline, but it carries 0.3 to 0.9 mg a day of cadmium if the alloy is to its standard, and oysters store cadmium                                                                                           |
| Node 3 today: TBT from the plugs                                     | 0.095 mg    | 0.0013 µg/L                             | 0.0074 US, 0.0002 EU         | Yes. It harms shellfish at very low levels, and it is the one release that comes out above a guideline (EU)                                                                                                             |

\* US EPA saltwater values unless marked; µg/L is parts per billion. The day’s chlorine is about what is in 8 gallons of tap water at the US legal maximum. The electrodes also give off about 5 mg of hydrogen and 15 mg of oxygen a day, which are harmless, and the anode a trace of indium (under 0.1 mg). **Not measured yet:** bromine compounds that chlorine forms in seawater, wear from the electrode coating, and traces from the copper-alloy connectors, rubber and grease.

A copper guard would have added about 5 mg of copper a day. “Light only” is not quite “nothing” either, since every version carries an anode.

##### Q3. PFAS

**We found it in six places in the design as drawn. Four come out now. Two stay.** We used your definition, which is wider than some suppliers’. Two told us “no PFOA or PFOS”, which answers a different question.

| **Where**                                               | **What it is**                                   | **What happens**                                                                              |
|---------------------------------------------------------|--------------------------------------------------|-----------------------------------------------------------------------------------------------|
| O-rings; O-ring grease; wiring insulation; chip coating | FKM rubber; PFPE/PTFE grease; FEP; Parylene AF-4 | **Out.** Tested replacements for all four                                                     |
| Relief valve seat                                       | FKM rubber, a small part                         | **Stays for now.** No tested alternative. We will ask the maker for an EPDM seat              |
| Lithium-ion battery                                     | PVDF, the binder inside the sealed cells         | **Stays.** No tested alternative. The throwaway lithium battery has PTFE, so it is no way out |
| Electronic components, labels                           | Not known                                        | Suppliers’ statements do not cover them. We will ask                                          |

The foundries also use a PFAS gas (C4F8) when etching the chip. None is added to the finished chip. Maine’s phase-out has a 2032 cut-off for most products, inside your five years, with some exemptions. We have not confirmed whether a node would be exempt, so please treat the last two items as open.

##### Q4. Lost nodes

**About 10 kg (23 lb) per node, and at the present rate about five nodes over the five years.** On the bottom: 3.7 kg of aluminium housing, a 2.9 kg lithium-ion battery, 1.4 kg of hard plastic, 0.7 kg of circuit boards, wiring and modem coupler, 0.6 kg of stainless steel, up to 0.4 kg of anode, and about 0.4 kg of potting, connectors and small parts.

Chlorine stops when the battery runs down, within about two years. The anode dissolves in two to three years, and after that the housing slowly corrodes. The plastics stay. Once the battery cells breach they release nickel, manganese, cobalt and lithium, and their PVDF does not break down. The throwaway lithium battery would be worse: it holds lithium metal and a liquid that turns to acid in water. The surest fix is losing fewer. One drifting node came back in 2025 because a dragger called it in, so we suggest a phone number on the label and a trial of a second safety line.

##### Q5. Chip gases

**It is real, and small: about 8 kg of CO2e per station over five years, or 3% of the total.** The grower is right about the gas, SF6. It is 23,500 times worse than CO2 over 100 years (IPCC AR5), but only about 0.2 gram per node escapes. For all 14 stations, the chip gases equal about 11 gallons of diesel. One fall trip burns about 401. These figures charge you for every wafer in the lot, including the ones we will not use.

Avoiding the gas would not help much. Chip A uses almost none, yet comes out at 7.2 kg per node against our 6.6, because its foundry’s smallest lot is so much bigger than we need. We will still press Kvarnholm to fit the burner it has budgeted, which would take our chip to about 2 kg if it works as well as Merrimack’s.

#### 5. Parts we would change

| **Part**      | **From**      | **To**                   | **Why**                                                              | **Test report** |
|---------------|---------------|--------------------------|----------------------------------------------------------------------|-----------------|
| O-rings       | FKM           | EPDM, same sizes         | PFAS out                                                             | QTR-311         |
| O-ring grease | PFPE/PTFE     | Silicone                 | PFAS out. Crews must never use petroleum grease on EPDM              | QTR-311         |
| Wiring        | FEP insulated | XLPE insulated           | PFAS out                                                             | QTR-298         |
| Chip coating  | Parylene AF-4 | Parylene C               | PFAS out. Tested on Chip B with the electrodes at this setting       | QTR-322         |
| Anode         | Zinc, 1.10 kg | Aluminium alloy, 0.40 kg | Zinc down 98%, cadmium out. No climate gain. Still changed every May | QTR-305         |

We would keep the aluminium housing. It is one of the two largest items in the node’s own footprint, with the circuit boards, but the plastic one leaked in test.

#### 6. What we are not sure of, and what we want done before design freeze

Names and dates are proposals. The first item decides whether the recommendation stands.

| **Open question**                                                                                                                                                                                                      | **What we want done**                                                                                                                                                                                                                                                   | **Who, by when**                                                 |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| **A full year in one go.** The trial reached 16 weeks, a little over half the warmth of a DX-3 year, at one Boston pier. DX-3 in August is also warmer than the trial got, and DR-1 is less salty                      | Run the exact setting for a year at DX-3 and at the dock, on Chip B units we already have, with the new coating, battery and anode. Put them in on this May’s round if they can be ready; a later start moves freeze back. If DX-3 goes over 0.050, the fall trip stays | Alice West. In May 2026, out May 2027. **Freeze waits for this** |
| **Chlorine near oysters**                                                                                                                                                                                              | Measure chlorine and by-products at 10 cm, 1 m and the nearest oysters, at slack water in August. Test oysters for by-products                                                                                                                                          | Alice West with the co-op, September 2026                        |
| **Is it legal everywhere?** Chlorine made in place may be regulated as a biocide in the EU and Norway, and as a pest-control device in the US. The pitch says there is nothing to register. We have not confirmed that | Written opinion for the US, Ireland and Norway. A “no” would end this option, because we sell one build everywhere. Cover Maine’s PFAS law too                                                                                                                          | Albert Pruitt, July 2026                                         |
| **One reading in four.** Salinity cannot be read until 5 minutes after the electrodes stop, so one quarter-hour reading each hour would be about 5 minutes late. Temperature and depth are unaffected                  | Ask the co-op if that is acceptable. Alongside the year test, try three 5-minute bursts, which would avoid it but are untested                                                                                                                                          | Sean Peters and Patricia Rojas, June 2026                        |
| **Wear.** Electrodes have run 16 weeks and the new anode 90 days                                                                                                                                                       | Inspect and weigh both at the end of the year test. Get a melt certificate for the anode                                                                                                                                                                                | Sean Peters, May 2027                                            |
| **Remaining PFAS**                                                                                                                                                                                                     | EPDM valve seat, tested. Grams of PVDF per battery. Statements for components and labels                                                                                                                                                                                | Albert Pruitt, December 2026                                     |
| **Foundry**                                                                                                                                                                                                            | Firm date for Kvarnholm’s burner. Recheck the 640 forecast before ordering, and order one lot only                                                                                                                                                                      | Patrick Kelley, before the order                                 |
| **First article.** Your spec asks for one full service interval at DX-3, which is now a year                                                                                                                           | Agree whether the year test can count. If not, first articles must be in the water by May 2027                                                                                                                                                                          | Carol Burns and Patricia Rojas, June 2026                        |

## Node4\_environmental\_case.xlsx

[Open the file](output/Node4_environmental_case.xlsx) · Excel workbook, 402 KB

**Sheet: Read\_me**

| Node 4 environmental case: workbook |   |
|---|---|
| Supports "Node 4: the environmental case", 27 April 2026. File with the concept review papers (EP-07 section 5). |   |
| How to read it |   |
| Colours | Blue text is an input, typed in from the source named beside it. Black is a formula. Green fill marks the recommended design or a changed part. |
| Change something | Change a blue cell on Inputs or a D\_ sheet. Everything follows, including Summary. |
| Order | Inputs and D\_ sheets, then green tabs (working), then orange tabs (results). |
| Sheets |   |
| Summary | The main figures quoted in the Word document |
| Inputs | Single values, with sources |
| D\_Module | Loads, packs, chips, self-cleaning options, from module data r6 |
| D\_Parts | Common parts, as drawn and with tested swaps; EP-07 factors |
| D\_Dock | Dock trial readings |
| D\_Temp | Station temperatures, gap filling, degree-days; picks the design case |
| D\_Boat | Boat log, node trips picked out |
| D\_Anode | Anode weights |
| Dock\_fit | Fouling rate for each option |
| Daily | Daily temperature curve, 42 station-years |
| Service | Salinity and battery check for all 12 pairs that fit together; warm-year margin |
| Year\_curve | Error building through the year |
| Chip\_gas | Process gas from the travellers |
| Chip\_lots | Whole-lot footprint and when the fab choice flips |
| Compare | Ten designs, five years, one station |
| Releases | To water, per day, by substance |
| Lost\_node | What stays on the bottom |
| Substances | Supplier statements reviewed |
| Sensitivity | What would change the answer |
| Checks | Reproduces the figures already in circulation |
| Main assumptions |   |
| Boundary | What our choice causes (EP-07 4.2). The May trip, moorings and other boat work are left out. |
| Losses | 3 in 42 node-years, so 1.36 nodes are built per station. |
| Chips | Whole lots are charged to the 640 nodes forecast. One lot covers the forecast at either fab. |
| Design case | Highest degree-days in the co-op record, found live on D\_Temp. 2024 is treated as 365 days. |
| Not counted | Freight, assembly labour, parylene film, end-of-life treatment. No factor in Annex A, or small and the same for all. |
| Outside the folder | Diesel factor, AR5 warming values, anode capacities and alloy ranges, water guidelines. Marked on the sheets. |

**Sheet: Summary**

| Summary of results |   |   |   |
|---|---|---|---|
| All cells are live. These are the main figures quoted in the Word document. |   |   |   |
|   | Result | Unit | Worked out on |
| Once a year |   |   |   |
| Salinity error on the last day before service | 0.047 | psu | Service |
| Same, at the longest May-to-May gap on record | 0.048 | psu | Service |
| Rise in fouling rate that would use up the margin | 0.1135 |   | Service |
| Days a year EC runs, worst case | 290 | days | D\_Temp, Daily |
| Energy needed with reserve, EC switched | 385.61 | Wh | Service |
| Energy needed with reserve, EC always on | 443.606 | Wh | Service |
| Li-ion usable, cold and five years old | 401.28 | Wh | D\_Module |
| Fall trip |   |   |   |
| Diesel a year, three-year average | 401.425 | US gal | D\_Boat |
| Diesel over five years | 2007.13 | US gal | D\_Boat |
| CO2 over five years, all 14 stations | 20492.8 | kg | D\_Boat |
| Same, per station | 1463.77 | kg | D\_Boat |
| Five years at one station |   |   |   |
| Recommended design | 256.517 | kg CO2e | Compare |
| Node 3 carried on | 1746.21 | kg CO2e | Compare |
| Clear Light, as pitched | 1867.34 | kg CO2e | Compare |
| Salt, as pitched | 1855.46 | kg CO2e | Compare |
| Shaker, as pitched | 1725.24 | kg CO2e | Compare |
| Chip |   |   |   |
| Chip B from Kvarnholm, per node | 6.6239 | kg CO2e | Chip\_lots |
| Chip B from Merrimack, per node | 10.7295 | kg CO2e | Chip\_lots |
| Chip A from Merrimack, per node | 7.1807 | kg CO2e | Chip\_lots |
| Process gas in the recommended chips, per station | 7.877 | kg CO2e | Chip\_lots |
| SF6 leaving the fab, per node | 0.2235 | g | Chip\_gas |
| Process gas in the recommended chips, share of the station total | 0.0307 |   | Chip\_lots |
| Same, all 14 stations, as gallons of diesel | 10.801 | US gal | Chip\_lots |
| Water |   |   |   |
| Chlorine, days with EC on | 123.814 | mg/day | Releases |
| Aluminium | 409.255 | mg/day | Releases |
| Zinc, new anode | 28.4509 | mg/day | Releases |
| Zinc, present anode | 1250.59 | mg/day | Releases |
| Lost nodes |   |   |   |
| Left on the seabed per lost node | 10.2076 | kg | Lost\_node |
| Expected losses, 14 stations, five years | 5 | nodes | Lost\_node |

**Sheet: Inputs**

| Inputs: single values |   |   |   |   |
|---|---|---|---|---|
| Blue = typed in. Change a blue cell and everything downstream follows. Tables of raw data are on the D\_ sheets. |   |   |   |   |
| Item | Value | Unit | Where it comes from | Note |
| The job |   |   |   |   |
| Programme length | 5 | years | Co-op spec S-014 cl. 1; EP-07 4.1 |   |
| Stations | 14 | stations | S-014 cl. 1 |   |
| Nodes not recovered, 2023-25 | 3 | nodes | Coop data pack, Lost gear; matches blanks in Anode weights | ES-2 Jan 2024, PL-1 Feb 2025, DX-1 Dec 2025. CB-3 was recovered and is not counted. Float, buoy and anchor are not nodes. |
| Years of loss record | 3 | years | Coop data pack |   |
| Build forecast 2028-32 | 640 | nodes | Module data r6, Build forecast | Includes replacements for losses, all markets |
| Chip assembly and test yield | 0.9 |   | Module data r6, Chips | Same for all chips |
| Co-op spec limits |   |   |   |   |
| Salinity limit, every day to next service | 0.05 | psu | S-014 cl. 2 |   |
| Calibration allowance | 0.008 | psu | S-014 cl. 2 | Straight sum with drift and fouling |
| Pack reserve | 1.2 | x energy used | S-014 cl. 4.2 |   |
| Service interval, once a year | 365 | days | May round to May round |   |
| Longest May-to-May interval on record | 374 | days | Coop data pack, Anode weights (CB-5, 2025) | Used as a stress case. The May round moves by a few days each year. |
| Shortest interval the co-op accepts | 153 | days | S-014 cl. 3.4 | Five months, 13 May to 13 October |
| Longest fall-to-May interval on record | 203 | days | Coop boat log | 24 Oct 2023 to 14 May 2024. Sizes the pack for a two-service year. |
| May service, day of year | 133 | day | Boat log, second week of May | 13 May |
| Usual fall service, day of year | 303 | day | Boat log | 30 October |
| Self-cleaning settings |   |   |   |   |
| Degree-day base | 6 | C | TN-0388 section 3 | Alice West: 6 C the best fit, 5 and 7 nearly as good. Re-run on Dock\_fit. |
| EC switch-on temperature (recommended) | 5 | C | Our choice | EC runs when the 24-hour mean water temperature is above this. 5 C keeps EC-off inside what the winter trial covered (2.4 to 5.4 C). |
| Physical constants and published factors |   |   |   |   |
| Diesel, CO2 from the tailpipe | 10.21 | kg CO2/US gal | US EPA GHG Emission Factors Hub | Not in the folder. Combustion only; refining and delivery would add roughly a fifth and widen the gap. |
| Litres per US gallon | 3.7854 | L/gal | Definition |   |
| GWP-100 SF6 | 23500 | kg CO2e/kg | IPCC AR5, as Merrimack uses | AR6 alternatives in Sensitivity |
| GWP-100 C4F8 | 9540 | kg CO2e/kg | IPCC AR5 |   |
| GWP-100 CF4 | 6630 | kg CO2e/kg | IPCC AR5 |   |
| GWP-100 CHF3 | 12400 | kg CO2e/kg | IPCC AR5 |   |
| GWP-100 NF3 | 16100 | kg CO2e/kg | IPCC AR5 |   |
| Molar volume at 0 C, 101.3 kPa | 22414 | cm3/mol | Definition of sccm on the travellers |   |
| Faraday constant | 96485 | C/mol | Constant |   |
| Grid electricity |   |   |   |   |
| New England | 0.27 | kg CO2e/kWh | EP-07 Annex A |   |
| Sweden | 0.03 | kg CO2e/kWh | EP-07 Annex A |   |
| Charger efficiency | 0.85 |   | Assumed | Result does not depend on it |
| Foundry abatement |   |   |   |   |
| Merrimack destruction efficiency when running | 0.95 |   | MVM quote 26-0318, FTIR Aug 2024 |   |
| Merrimack scrubber availability | 0.88 | of tool hours | MVM quote 26-0318, 2025 log | Exhaust goes to the roof the other 12%; lots are not held |
| Kvarnholm abatement today | 0 |   | KM-2291 | Burner budgeted, no date |
| Releases to water |   |   |   |   |
| EC cell current | 24 | mA | Module data r6, Loads | Constant current |
| Share of charge making chlorine | 0.65 |   | Module data r6, Antifouling | DPD, bench, 30 psu, Nov 2025 |
| Zinc anode capacity | 700 | Ah/kg | DNV-RP-B401 design value | Not in the folder. Only the ratio of the two is used. |
| Al-Zn-In anode capacity | 2000 | Ah/kg | DNV-RP-B401 design value | Not in the folder |
| Zinc in Al-Zn-In alloy, upper end | 0.065 | by mass | MIL-DTL-24779 range 4.0 to 6.5% | From the standard, not from a melt certificate |
| Indium in Al-Zn-In alloy, upper end | 0.0002 | by mass | MIL-DTL-24779 range 0.014 to 0.020% | As above |
| Cadmium in MIL-A-18001K zinc, low | 0.0003 | by mass | MIL-A-18001K range 0.025 to 0.07% | The supplier quotes the standard but does not list cadmium |
| Cadmium in MIL-A-18001K zinc, high | 0.0007 | by mass | As above |   |
| Copper guard, wetted area | 380 | cm2 | Module data r6, Antifouling |   |
| Copper guard, release rate | 14 | ug/cm2/day | Module data r6, Antifouling | After week 3 |
| TBT from plugs | 95 | ug/day | Module data r6, Antifouling | By plug weight |
| Mixing stream, width and height | 0.13 | m | Assumed: housing diameter, square | For a first look at strength in the water right at the guard |
| Mean current at DX-3 | 0.05 | m/s | Coop data pack, Stations | Slowest of the 14 stations |
| Nodes lost per station per year | 0.0714 |   | Calculated: 3 in 42 node-years |   |
| Nodes built per station over the programme | 1.3571 |   | Calculated. A lost node is replaced whole (EP-07 4.3). |   |

**Sheet: D\_Module**

| Module data: loads, packs, chips, self-cleaning options |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Copied from Node4\_module\_data\_r6.xlsx. Blue = as received. Black = calculated. |   |   |   |   |   |   |   |   |
| Electrical loads |   |   |   |   |   |   |   |   |
| Load | Tag | mW while on | On-time (s) | Times per day | Wh per day |   |   |   |
| Controller, logger, standby | Common | 2.6 | 86400 | 1 | 0.0624 |   |   |   |
| Leak detect + RTC | Common | 1.4 | 86400 | 1 | 0.0336 |   |   |   |
| Inductive modem, transmit | Common | 950 | 12 | 48 | 0.152 |   |   |   |
| Chip A - bridge, RTD, cond. cell read | Chip A | 1250 | 10.5 | 96 | 0.35 |   |   |   |
| Chip B - cap. front end, RTD, cond. cell read | Chip B | 430 | 10.5 | 96 | 0.1204 |   |   |   |
| Chip C - bridge, RTD, cond. cell read | Chip C | 640 | 11 | 96 | 0.1877 |   |   |   |
| UV-C ring, 6 LEDs, driver incl. | UV | 1835 | 180 | 24 | 2.202 |   |   |   |
| EC electrodes, 5 min/h | EC5 | 107.4 | 300 | 24 | 0.2148 |   |   |   |
| EC electrodes, 15 min/h | EC15 | 107.4 | 900 | 24 | 0.6444 |   |   |   |
| US plate drive, 36 s/h | US | 1875 | 36 | 24 | 0.45 |   |   |   |
| Common loads together |   |   |   |   | 0.248 |   |   |   |
| Battery packs |   |   |   |   |   |   |   |   |
| Pack | Tag | Rated Wh, 20 C | Left at 4 C | Left after 5 yr | Self-discharge, board | Usable Wh | kg CO2e each | Note |
| Alkaline 18D | ALK | 270 | 0.7 | 1 | 0.97 | 183.33 | 11.3 | Current Node 3 pack. Rated Wh is at our pulse load, not the can label. Mass 2.50 kg. |
| Li-SOCl2 12D | LTC | 820 | 0.88 | 1 | 0.985 | 710.776 | 21.9 | Ships UN 3090, class 9. Swapped every service, whatever is left in it. Mass 1.15 kg. |
| Li-ion 600 | LIION | 600 | 0.88 | 0.8 | 0.95 | 401.28 | 58.8 | Recharged on deck (2.5 h). Plan 1.25 packs per station to keep the boat moving. Good for the 5 years at one to three charges a year. Mass 2.90 kg. |
| Li-ion packs per station (spares to keep the boat moving) |   | 1.25 |   |   |   |   |   |   |
| Li-ion pack mass (kg) |   | 2.9 |   |   |   |   |   |   |
| Li-SOCl2 pack mass (kg) |   | 1.15 |   |   |   |   |   |   |
| Alkaline pack mass (kg) |   | 2.5 |   |   |   |   |   |   |
| Chips |   |   |   |   |   |   |   |   |
| Chip | Tag | Drift, psu/30 d | Lead per die (mg) | Where the lead is |   |   |   | Works with |
| Chip A, piezoresistive, KOH | A | 0.0018 | 1.1363 | Glass frit G-017, 68% PbO, 1.8 mg per die |   |   |   | UV, copper guard, plugs |
| Chip B, capacitive SOI | B | 0.001 | 0 | None |   |   |   | EC, UV, copper guard, plugs |
| Chip C, SOI with PZT film | C | 0.001 | 0.26 | PZT film, 2 um, 28 mm2 |   |   |   | US, UV, copper guard, plugs |
| Chip B drift with Parylene C, 16 weeks with EC |   | 0.0009 |   |   |   |   |   | QTR-322, six units. Not used in the design sum: the higher 9-month tank figure is. |
| Self-cleaning options |   |   |   |   |   |   |   |   |
| Option | Tag | kg | kg CO2e each |   |   |   |   | Releases, as given |
| UV | UV | 0.31 | 14.2 |   |   |   |   | Nothing dosed |
| EC | EC | 0.028 | 1.9 |   |   |   |   | 65% of the charge goes to free chlorine at 30 psu (DPD, bench, S.P. Nov 2025). Rest is oxygen. Cell reads start 5 min after EC stops. |
| US | US | 0.052 | 1.1 |   |   |   |   | Nothing dosed |
| Copper guard | CU | 0.43 | 2 |   |   |   |   | 380 cm2 wetted, 14 ug Cu/cm2/day after week 3 |
| Plugs | TBT | 0.026 | 0.4 |   |   |   |   | About 95 ug TBT per node per day, by plug weight |

**Sheet: D\_Parts**

| Common parts: as drawn, and with the tested swaps |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Masses from the parts list, rev C draft. kg CO2e/kg from EP-07 Annex A. The anode is counted separately because it is renewed every May. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Part | Material, as drawn | Qty | Each (kg) | Mass (kg) | kg CO2e | Material, with swaps | Each (kg) | Mass (kg) | kg CO2e | On the seabed? |
| 1 | Housing tube, 130 OD x 410, 6061-T6 | Aluminium 6061, machined, hard anodised | 1 | 2.35 | 2.35 | 27.025 | Aluminium 6061, machined, hard anodised | 2.35 | 2.35 | 27.025 | 1 |
| 2 | End cap, sensor end | Aluminium 6061, machined, hard anodised | 1 | 0.72 | 0.72 | 8.28 | Aluminium 6061, machined, hard anodised | 0.72 | 0.72 | 8.28 | 1 |
| 3 | End cap, battery end | Aluminium 6061, machined, hard anodised | 1 | 0.61 | 0.61 | 7.015 | Aluminium 6061, machined, hard anodised | 0.61 | 0.61 | 7.015 | 1 |
| 4 | Sensor guard, 4 post | Acetal (POM), machined | 1 | 0.22 | 0.22 | 0.968 | Acetal (POM), machined | 0.22 | 0.22 | 0.968 | 1 |
| 5 | Conductivity cell carrier | PEEK, machined | 1 | 0.064 | 0.064 | 1.216 | PEEK, machined | 0.064 | 0.064 | 1.216 | 1 |
| 6 | O-ring 2-240, FKM 75A black | Elastomer, fluorinated (FKM) | 4 | 0.0031 | 0.0124 | 0.3224 | Elastomer, general (EPDM, NBR, HNBR) | 0.0031 | 0.0124 | 0.0508 | 1 |
| 7 | O-ring 2-014, FKM 75A black | Elastomer, fluorinated (FKM) | 6 | 0.0002 | 0.0012 | 0.0312 | Elastomer, general (EPDM, NBR, HNBR) | 0.0002 | 0.0012 | 0.0049 | 1 |
| 8 | Anode, zinc, MIL-A-18001K, bolt-on, 2 stud | Zinc anode, cast | 1 | 1.1 | 1.1 | 3.74 | Aluminium anode (Al-Zn-In), cast | 0.4 | 0.4 | 3.92 | 1 |
| 9 | Lifting bail | Stainless 316 | 1 | 0.32 | 0.32 | 1.984 | Stainless 316 | 0.32 | 0.32 | 1.984 | 1 |
| 10 | Fastener kit, M5/M6, 316 | Stainless 316 | 1 | 0.14 | 0.14 | 0.868 | Stainless 316 | 0.14 | 0.14 | 0.868 | 1 |
| 11 | Mooring clamp halves | Acetal (POM), machined | 2 | 0.43 | 0.86 | 3.784 | Acetal (POM), machined | 0.43 | 0.86 | 3.784 | 1 |
| 12 | Clamp bolts M8 x 60 | Stainless 316 | 4 | 0.034 | 0.136 | 0.8432 | Stainless 316 | 0.034 | 0.136 | 0.8432 | 1 |
| 13 | Pressure relief valve, 316 / FKM seat | Stainless 316 | 1 | 0.041 | 0.041 | 0.2542 | Stainless 316 | 0.041 | 0.041 | 0.2542 | 1 |
| 14 | Main board assy (logger, power, EC/UV/US drive site) | PCB assembly, populated, conformal coated | 1 | 0.145 | 0.145 | 23.925 | PCB assembly, populated, conformal coated | 0.145 | 0.145 | 23.925 | 1 |
| 15 | Sensor daughterboard assy | PCB assembly, populated, conformal coated | 1 | 0.022 | 0.022 | 3.63 | PCB assembly, populated, conformal coated | 0.022 | 0.022 | 3.63 | 1 |
| 16 | Inductive modem board assy | PCB assembly, populated, conformal coated | 1 | 0.048 | 0.048 | 7.92 | PCB assembly, populated, conformal coated | 0.048 | 0.048 | 7.92 | 1 |
| 17 | Modem coupler, split ferrite | Ferrite + copper winding | 1 | 0.48 | 0.48 | 2.784 | Ferrite + copper winding | 0.48 | 0.48 | 2.784 | 1 |
| 18 | Harness set, 26 AWG FEP insulated | Wire, fluoropolymer insulated | 1 | 0.036 | 0.036 | 0.504 | Wire, polyolefin insulated | 0.036 | 0.036 | 0.234 | 1 |
| 19 | Bulkhead connector, 4 pin | Connector, copper alloy + rubber | 1 | 0.092 | 0.092 | 0.828 | Connector, copper alloy + rubber | 0.092 | 0.092 | 0.828 | 1 |
| 20 | Dummy plug + lock sleeve | Connector, copper alloy + rubber | 1 | 0.041 | 0.041 | 0.369 | Connector, copper alloy + rubber | 0.041 | 0.041 | 0.369 | 1 |
| 21 | Potting, sensor end | Epoxy / urethane potting | 1 | 0.18 | 0.18 | 1.08 | Epoxy / urethane potting | 0.18 | 0.18 | 1.08 | 1 |
| 22 | Pack carrier | ABS / ASA moulded | 1 | 0.29 | 0.29 | 1.131 | ABS / ASA moulded | 0.29 | 0.29 | 1.131 | 1 |
| 23 | O-ring lubricant, PFPE/PTFE grease | PFPE grease | 1 | 0.005 | 0.005 | 0.225 | Silicone grease / gel | 0.005 | 0.005 | 0.033 | 1 |
| 24 | Desiccant bag 30 g | Silica gel | 2 | 0.03 | 0.06 | 0.126 | Silica gel | 0.03 | 0.06 | 0.126 | 1 |
| 25 | Label set, serial + warnings | PET / PP film and label | 1 | 0.006 | 0.006 | 0.018 | PET / PP film and label | 0.006 | 0.006 | 0.018 | 1 |
| 26 | Shipping carton + inserts | Corrugated carton | 1 | 1.15 | 1.15 | 1.035 | Corrugated carton | 1.15 | 1.15 | 1.035 | 0 |
|   | All common parts |   |   |   | 9.1296 | 99.906 |   |   | 8.4296 | 99.3262 |   |
|   | Anode only |   |   |   |   | 3.74 |   |   |   | 3.92 |   |
|   | Common parts less anode |   |   |   |   | 96.166 |   |   |   | 95.4062 |   |
|   | Seals, grease and desiccant renewed at each service |   |   |   |   | 0.7046 |   |   |   | 0.2148 |   |
|   | Green = changed part. Every swap has a test report (QTR-298, 305, 311). Harness mass assumed unchanged. |   |   |   |   |   |   |   |   |   |   |
| House factor library, EP-07 Annex A (rows used here) |   |   |   |   |   |   |   |   |   |   |   |
|   | Material | kg CO2e/kg |   |   |   |   |   |   |   |   |   |
|   | Aluminium 6061, machined, hard anodised | 11.5 |   |   |   |   |   |   |   |   |   |
|   | Acetal (POM), machined | 4.4 |   |   |   |   |   |   |   |   |   |
|   | PEEK, machined | 19 |   |   |   |   |   |   |   |   |   |
|   | Stainless 316 | 6.2 |   |   |   |   |   |   |   |   |   |
|   | Zinc anode, cast | 3.4 |   |   |   |   |   |   |   |   |   |
|   | Aluminium anode (Al-Zn-In), cast | 9.8 |   |   |   |   |   |   |   |   |   |
|   | Elastomer, general (EPDM, NBR, HNBR) | 4.1 |   |   |   |   |   |   |   |   |   |
|   | Elastomer, fluorinated (FKM) | 26 |   |   |   |   |   |   |   |   |   |
|   | Wire, fluoropolymer insulated | 14 |   |   |   |   |   |   |   |   |   |
|   | Wire, polyolefin insulated | 6.5 |   |   |   |   |   |   |   |   |   |
|   | Epoxy / urethane potting | 6 |   |   |   |   |   |   |   |   |   |
|   | PCB assembly, populated, conformal coated | 165 |   |   |   |   |   |   |   |   |   |
|   | Ferrite + copper winding | 5.8 |   |   |   |   |   |   |   |   |   |
|   | Connector, copper alloy + rubber | 9 |   |   |   |   |   |   |   |   |   |
|   | ABS / ASA moulded | 3.9 |   |   |   |   |   |   |   |   |   |
|   | Silicone grease / gel | 6.6 |   |   |   |   |   |   |   |   |   |
|   | PFPE grease | 45 |   |   |   |   |   |   |   |   |   |
|   | Silica gel | 2.1 |   |   |   |   |   |   |   |   |   |
|   | PET / PP film and label | 3 |   |   |   |   |   |   |   |   |   |
|   | Corrugated carton | 0.9 |   |   |   |   |   |   |   |   |   |

**Sheet: D\_Dock**

| Dock trial: raw readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from dock\_trial\_2025-26.csv, summer set laid out by cell. Fouling error in psu, electronics drift already removed. Blank = cell withdrawn. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | Mean water C | BARE a | BARE b | BARE c | CU a | CU b | CU c | TBT a | TBT b | TBT c | UV a | UV b | UV c | EC5 a | EC5 b |
| 2025-06-02 |   | -0.0004 | 0.001 | 0.0024 | 0.0004 | -0.0003 | 0.0007 | -0.0004 | 0.0007 | -0.0002 | -0.0002 | 0 | -0.0004 | -0.0004 | 0.0003 |
| 2025-06-09 | 12.9 | 0.0143 | 0.0143 | 0.0135 | 0.0006 | 0.0002 | 0.0003 | 0.0004 | 0.0005 | 0.0006 | 0.0002 | 0.0001 | 0 | 0.002 | 0.0007 |
| 2025-06-16 | 14.2 | 0.0254 | 0.024 | 0.0253 | 0.0024 | 0.0018 | 0.0023 | 0.0006 | 0.0014 | 0.001 | 0.0006 | 0.0012 | 0.0002 | 0.0017 | 0.0024 |
| 2025-06-23 | 15.2 | 0.0445 | 0.042 | 0.0416 | 0.0041 | 0.0042 | 0.0028 | 0.0009 | 0.0009 | 0.0017 | 0.0007 | 0.0001 | 0.001 | 0.0048 | 0.003 |
| 2025-06-30 | 16.3 | 0.0645 | 0.0621 | 0.0595 | 0.0049 | 0.0058 | 0.0051 | 0.002 | 0.0015 | 0.0013 | 0.0012 | 0.0017 | 0.0018 | 0.0059 | 0.0053 |
| 2025-07-07 | 17.2 | 0.0817 | 0.0803 | 0.0773 | 0.0071 | 0.0071 | 0.0065 | 0.0023 | 0.0021 | 0.0018 | 0.0016 | 0.0016 | 0.0023 | 0.0082 | 0.0069 |
| 2025-07-14 | 18 | 0.1023 | 0.0991 | 0.0962 | 0.0081 | 0.0095 | 0.0084 | 0.003 | 0.0027 | 0.0029 | 0.0028 | 0.0025 | 0.0021 | 0.009 | 0.0099 |
| 2025-07-21 | 19 | 0.1239 | 0.1218 | 0.1157 | 0.0112 | 0.0119 | 0.01 | 0.0034 | 0.0044 | 0.0037 | 0.0029 | 0.0022 | 0.0022 | 0.0124 | 0.0119 |
| 2025-07-28 | 19.4 | 0.148 | 0.144 | 0.1398 | 0.0132 | 0.0123 | 0.0116 | 0.0044 | 0.0037 | 0.0042 | 0.0027 | 0.0035 | 0.0032 | 0.0134 | 0.0136 |
| 2025-08-04 | 19.6 | 0.1756 | 0.1712 | 0.1609 | 0.0147 | 0.0143 | 0.0136 | 0.0046 | 0.0051 | 0.0047 | 0.004 | 0.0047 | 0.0041 | 0.0167 | 0.0157 |
| 2025-08-11 | 20.1 | 0.197 | 0.1951 | 0.1869 | 0.017 | 0.0158 | 0.0153 | 0.005 | 0.0059 | 0.005 | 0.0044 | 0.0049 | 0.0042 | 0.0188 | 0.018 |
| 2025-08-18 | 20.1 | 0.2231 | 0.2199 | 0.2095 | 0.02 |   | 0.0175 | 0.0062 | 0.0062 | 0.0064 | 0.0041 | 0.0052 | 0.0054 | 0.0204 | 0.0204 |
| 2025-08-25 | 20.1 | 0.2461 | 0.2462 | 0.2338 | 0.021 |   | 0.019 | 0.0062 | 0.0074 | 0.0065 | 0.0051 | 0.0061 |   | 0.0225 | 0.023 |
| 2025-09-01 | 20 | 0.2733 | 0.268 | 0.2561 | 0.0242 |   | 0.0224 | 0.0084 | 0.0084 | 0.0075 | 0.0058 | 0.0071 |   | 0.025 | 0.0252 |
| 2025-09-08 | 19.5 | 0.2942 | 0.291 | 0.2777 | 0.0254 |   | 0.0232 | 0.0081 | 0.0082 | 0.009 | 0.0066 | 0.0062 |   | 0.0279 | 0.0274 |
| 2025-09-15 | 19 | 0.3183 | 0.3149 | 0.2985 | 0.0275 |   | 0.0254 | 0.0086 | 0.0088 | 0.0084 | 0.0073 | 0.0077 |   | 0.0294 | 0.0293 |
| 2025-09-22 | 18.6 | 0.3422 | 0.3348 | 0.3192 | 0.0292 |   | 0.0279 | 0.0098 | 0.0096 | 0.0091 | 0.0069 | 0.0078 |   | 0.032 | 0.0315 |
| Winter set, 15 Dec 2025 to 16 Mar 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | Mean water C | BARE a | BARE b | EC-OFF a | EC-OFF b | US-OFF a | US-OFF b |   |   |   |   |   |   |   |   |
| 2025-12-15 |   | 0.0005 | -0.0003 | 0.0001 | 0.0007 | 0.0004 | -0.0001 |   |   |   |   |   |   |   |   |
| 2025-12-22 | 5.4 | -0.0002 | -0.0006 | -0.0003 | 0 | 0.0001 | 0.0006 |   |   |   |   |   |   |   |   |
| 2025-12-29 | 4.8 | 0.0003 | 0.0005 | 0.0002 | -0.0002 | 0.0007 | 0.0002 |   |   |   |   |   |   |   |   |
| 2026-01-05 | 4.1 | 0.0003 | 0.0003 | -0.0001 | 0.0004 | 0.0002 | 0.0002 |   |   |   |   |   |   |   |   |
| 2026-01-12 | 3.6 | 0.0001 | 0.0005 | 0.0003 | 0 | 0.0006 | 0.0005 |   |   |   |   |   |   |   |   |
| 2026-01-19 | 3.1 | 0.0001 | 0.0003 | 0.0001 | -0.0003 | -0.0004 | 0.0004 |   |   |   |   |   |   |   |   |
| 2026-01-26 | 2.8 | 0.0008 | 0.0003 | -0.0001 | 0 | 0.0003 | 0.0002 |   |   |   |   |   |   |   |   |
| 2026-02-02 | 2.6 | 0.0005 | 0.0001 | 0.0004 | 0.0001 | 0.0001 | 0.0001 |   |   |   |   |   |   |   |   |
| 2026-02-09 | 2.4 | -0.0002 | 0 | 0.0002 | 0.0006 | 0.0004 | -0.0001 |   |   |   |   |   |   |   |   |
| 2026-02-16 | 2.7 | 0.0003 | -0.0002 | 0.0006 | -0.0001 | -0.0001 | 0.0002 |   |   |   |   |   |   |   |   |
| 2026-02-23 | 3 | 0.0004 | 0.0005 | 0.0003 | -0.0003 | 0 | 0.0009 |   |   |   |   |   |   |   |   |
| 2026-03-02 | 3.4 | -0.0002 | 0.0002 | 0.0001 | -0.0001 | 0.0005 | 0.0004 |   |   |   |   |   |   |   |   |
| 2026-03-09 | 3.9 | 0.0001 | 0.0001 | -0.0002 | 0.0004 | 0.0005 | 0.0004 |   |   |   |   |   |   |   |   |
| 2026-03-16 | 4.4 | -0.0001 | 0.0004 | 0.0003 | 0.0001 | 0.0001 | 0.0004 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: D\_Temp**

| Water temperature at the 14 stations, 2023-25 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Left: as received (blank = node down). Right: gaps filled with the mean of that station and month in the other years. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Days | 31 | 28 | 31 | 30 | 31 | 30 | 31 | 31 | 30 | 31 | 30 | 31 | -15.5 | 15.5 |
| Station | Year | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Dec\* | Jan |
| DR-1 | 2023 | 2.4 | 1.5 | 3.2 | 5.8 | 9.8 | 14.5 | 17 | 18 | 16.2 | 12.1 | 8.4 | 4.7 | 4.7 | 2.4 |
| DR-1 | 2024 | 2.4 | 2.4 | 3.4 | 6.1 | 10.3 | 14.7 | 18.1 | 18.4 | 16.7 | 12.8 | 8.8 |   | 4.85 | 2.4 |
| DR-1 | 2025 | 2.7 | 2.2 | 3.3 | 6 | 10.5 | 14.4 | 17.6 | 18.2 | 15.8 | 11.9 | 8.7 | 5 | 5 | 2.7 |
| DR-2 | 2023 | 2.3 | 1.1 | 3.1 | 5.5 | 9.7 | 13.9 | 17 | 17.4 | 15.7 | 11.9 | 8.3 | 4.5 | 4.5 | 2.3 |
| DR-2 | 2024 | 2.8 | 2 | 3.4 | 5.8 | 10.1 | 14.3 | 17.6 | 18.2 | 16.1 | 12.2 | 9.1 | 5 | 5 | 2.8 |
| DR-2 | 2025 | 2.3 | 1.8 | 3.1 | 6 | 9.9 | 14.2 | 17.4 | 18 | 15.9 | 12 | 8.5 | 4.8 | 4.8 | 2.3 |
| CB-1 | 2023 | 2.3 | 1.8 | 3.3 | 6.3 | 10.4 | 14.8 | 17.9 | 18.4 | 16.2 | 12.2 | 8.5 | 4.8 | 4.8 | 2.3 |
| CB-1 | 2024 | 3.1 | 2.5 | 3.4 | 6.6 | 10.8 | 15.3 | 18.2 | 18.7 | 16.9 | 13 | 9.2 | 5.4 | 5.4 | 3.1 |
| CB-1 | 2025 | 2.6 | 2 | 3.5 | 6.5 | 10.5 | 14.8 | 18.2 | 18.7 | 16.4 | 12.4 | 9 | 5 | 5 | 2.6 |
| CB-2 | 2023 | 2.3 |   |   | 5.9 | 10.2 | 13.8 | 17.3 | 18 | 16.2 | 12 | 8.4 | 5.2 | 5.2 | 2.3 |
| CB-2 | 2024 | 3.1 | 2.2 | 3.6 | 6.2 | 10.3 | 14.8 | 17.9 | 18.3 | 16.2 | 12.2 | 9 | 5.2 | 5.2 | 3.1 |
| CB-2 | 2025 | 2.4 | 2.1 | 3.1 | 5.9 | 9.9 | 14.1 | 17.6 | 18.3 | 16.5 | 12.3 | 8.6 | 4.8 | 4.8 | 2.4 |
| CB-3 | 2023 | 2.4 | 1.7 | 3 | 5.6 | 9.8 | 14.1 | 16.9 | 17.8 | 15.9 | 12.3 | 8.4 | 4.5 | 4.5 | 2.4 |
| CB-3 | 2024 | 3 | 2.3 | 3.5 | 6.4 | 10.5 | 14.5 | 17.8 | 18.8 | 16.7 | 12.5 | 8.8 | 5.2 | 5.2 | 3 |
| CB-3 | 2025 | 2.5 | 1.8 | 3.2 | 5.9 | 10 | 14.3 | 17.2 | 17.9 | 16.4 | 11.8 | 8.9 | 5.1 | 5.1 | 2.5 |
| CB-4 | 2023 | 2.6 | 1.8 | 2.8 | 6.3 | 10.1 | 14.3 | 17.9 | 18.4 | 16.3 | 12.2 | 8.5 | 4.8 | 4.8 | 2.6 |
| CB-4 | 2024 | 3.2 | 2.1 | 3.5 | 6.5 | 10.5 | 14.9 | 18.2 | 18.7 | 16.7 | 12.7 | 9.2 | 5.1 | 5.1 | 3.2 |
| CB-4 | 2025 | 2.6 | 2.1 | 3.3 | 6.5 | 10.1 | 14.5 | 18.1 | 18.3 | 16.2 | 12.3 | 8.7 | 5 | 5 | 2.6 |
| CB-5 | 2023 | 2.4 | 1.8 | 3.5 | 6.1 | 10.7 | 14.9 | 18 | 18.7 | 16.9 | 12.8 | 8.9 | 5.5 | 5.5 | 2.4 |
| CB-5 | 2024 | 3.3 | 2.1 | 3.7 | 6.8 | 11.4 | 15.6 | 18.8 | 19.3 | 17.1 | 13.2 | 9.3 | 5.5 | 5.5 | 3.3 |
| CB-5 | 2025 | 2.8 | 2.1 | 3.2 | 6.8 | 11.1 | 15.2 | 18.6 | 18.8 | 16.9 | 12.8 | 8.7 | 5.2 | 5.2 | 2.8 |
| ES-1 | 2023 | 3.2 | 2.4 | 3.3 | 7.2 | 11.4 | 15.8 | 18.9 | 19.5 | 17.7 | 13.2 | 9.1 | 5.3 | 5.3 | 3.2 |
| ES-1 | 2024 | 3.4 | 2.9 | 4.2 | 8 | 12 | 16.1 | 19.9 | 20.2 | 17.9 | 14.2 | 9.7 | 5.9 | 5.9 | 3.4 |
| ES-1 | 2025 |   | 2.6 | 3.9 | 7.5 | 11.8 | 15.8 | 19.1 | 19.7 | 17.7 | 13.7 | 9.3 | 5.5 | 5.5 | 3.3 |
| ES-2 | 2023 | 2.4 | 1.7 | 2.9 | 6.3 | 10.6 | 14.8 | 18.1 | 18.9 | 16.9 | 12.9 | 8.9 | 5.1 | 5.1 | 2.4 |
| ES-2 | 2024 | 3.3 |   |   |   | 11.1 | 15.6 | 18.7 | 19.1 | 17.1 | 13.6 | 9.2 | 5.3 | 5.3 | 3.3 |
| ES-2 | 2025 | 2.7 | 2.2 | 3.2 | 6.5 | 10.9 | 14.9 | 18.3 | 19 | 16.8 | 13.2 | 8.7 | 5.5 | 5.5 | 2.7 |
| ES-3 | 2023 | 2.9 | 1.8 | 3 | 6.1 | 10.4 | 15 | 17.8 | 18.8 | 16.7 | 12.6 | 8.8 | 4.9 | 4.9 | 2.9 |
| ES-3 | 2024 | 2.8 | 2.6 | 3.8 | 6.5 | 11.1 | 15.4 | 18.8 | 18.9 | 17.2 | 12.8 | 9.3 | 5.6 | 5.6 | 2.8 |
| ES-3 | 2025 | 2.6 | 1.9 | 3.3 | 6.9 | 11 | 15.1 | 18 | 18.7 | 16.9 | 12.6 | 8.9 | 5.4 | 5.4 | 2.6 |
| DX-1 | 2023 | 3 | 2.6 | 3.6 | 7.7 | 12 | 16.2 | 19.2 | 20 | 17.6 | 13.8 | 9.3 | 5.6 | 5.6 | 3 |
| DX-1 | 2024 | 3.7 | 2.8 | 4.2 | 8.2 | 12.6 | 16.9 | 20.3 | 20.5 | 18.6 | 14.5 | 9.9 | 5.7 | 5.7 | 3.7 |
| DX-1 | 2025 | 3.4 | 2.5 | 4 | 8 | 12.2 | 16.6 | 19.4 | 20.2 | 17.9 | 14.2 | 9.4 |   | 5.65 | 3.4 |
| DX-2 | 2023 | 3.2 | 2.8 | 3.6 | 7.8 | 12.2 | 16.5 | 19.3 | 20 | 17.9 | 14.2 | 9.1 | 5.4 | 5.4 | 3.2 |
| DX-2 | 2024 | 3.6 | 2.4 | 4.5 | 8.7 | 12.7 | 16.9 | 20.6 | 20.8 | 19 | 14.7 | 10.1 | 6.1 | 6.1 | 3.6 |
| DX-2 | 2025 | 3.5 | 2.8 | 4.2 | 8.2 | 12.3 | 16.9 | 20 | 20.5 | 18.5 | 14.3 | 9.5 | 5.7 | 5.7 | 3.5 |
| DX-3 | 2023 | 3.3 | 2.8 | 3.9 | 8.8 | 12.9 | 16.9 | 20.4 | 20.8 | 18.7 | 14.9 | 9.5 | 5.7 | 5.7 | 3.3 |
| DX-3 | 2024 | 4 | 3 | 4.7 | 8.9 | 12.9 | 17.6 | 20.8 | 21.3 | 19.1 | 15.5 | 10.2 | 6.3 | 6.3 | 4 |
| DX-3 | 2025 | 3.4 | 2.9 | 4 | 8.4 | 12.8 | 17.3 | 20.2 | 20.9 | 19 | 15.1 | 9.5 | 6.1 | 6.1 | 3.4 |
| PL-1 | 2023 | 2.6 | 2.3 | 3.6 | 7.4 | 11.8 | 15.5 | 19.3 | 19.3 | 17.6 | 13.8 | 8.6 | 5.5 | 5.5 | 2.6 |
| PL-1 | 2024 | 3.6 | 2.9 | 4.3 | 7.7 | 11.9 | 16.1 | 19.8 | 20 | 18.1 | 14.3 | 9.5 | 5.8 | 5.8 | 3.6 |
| PL-1 | 2025 | 2.9 | 2.2 |   |   | 11.6 | 16 | 18.7 | 19.8 | 17.7 | 13.5 | 9.2 | 5.3 | 5.3 | 2.9 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | \* Dec and Jan repeated so the daily curve joins up at New Year. Row 3: day of year at mid-month. |   |
| Worst year on record |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row of the design case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Most days above EC switch-on, any station and year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: D\_Boat**

| Boat log, 2023-25: which fuel belongs to the nodes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Copied from the co-op log. Columns G to I are ours. Only trips logged as "Nodes" exist because of the nodes. |   |   |   |   |   |   |   |   |   |
| Date | Boat | Purpose | Stations | Fuel | Unit | US gal | Year | Node trip? | Remarks |
| 2023-04-08 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 50 | gal | 50 | 2023 | 0 | State red tide run |
| 2023-05-09 | Edith G. | Mooring inspection | DR-1, DR-2, CB-5, CB-4 | 168 | gal | 168 | 2023 | 0 | Lease inspection, chains and anchors, all 14. Swapped node batteries and plugs same stop. |
| 2023-05-10 | Edith G. | Mooring inspection | CB-1, CB-2, CB-3, ES-1, ES-2 | 181 | gal | 181 | 2023 | 0 |   |
| 2023-05-11 | Edith G. | Mooring inspection | ES-3, DX-1, DX-2, DX-3, PL-1 | 160 | gal | 160 | 2023 | 0 |   |
| 2023-05-18 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 46 | gal | 46 | 2023 | 0 | State red tide run |
| 2023-06-04 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 52 | gal | 52 | 2023 | 0 | State red tide run |
| 2023-06-05 | Edith G. | Spat collectors | CB-2, CB-3 | 65 | gal | 65 | 2023 | 0 | set |
| 2023-06-11 | Edith G. | Gear recovery | - | 107 | gal | 107 | 2023 | 0 | Lost longline |
| 2023-07-02 | Edith G. | Crew / students | CB-1 | 19 | gal | 19 | 2023 | 0 | UNE class day |
| 2023-07-06 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 33 | gal | 33 | 2023 | 0 | State red tide run |
| 2023-07-22 | Edith G. | Spat collectors | CB-2, CB-3 | 67 | gal | 67 | 2023 | 0 | set |
| 2023-07-22 | Edith G. | Gear recovery | - | 77 | gal | 77 | 2023 | 0 | Lost longline |
| 2023-08-05 | Edith G. | Spat collectors | DR-1, DR-2 | 69 | gal | 69 | 2023 | 0 | haul |
| 2023-08-07 | Edith G. | Tow | - | 54 | gal | 54 | 2023 | 0 | Barge, not ours |
| 2023-08-10 | Edith G. | Spat collectors | DR-1, DR-2 | 66 | gal | 66 | 2023 | 0 | haul |
| 2023-08-12 | Edith G. | Tow | - | 72 | gal | 72 | 2023 | 0 | Barge, not ours |
| 2023-08-23 | Edith G. | Spat collectors | CB-2, CB-3 | 60 | gal | 60 | 2023 | 0 | set |
| 2023-09-01 | Edith G. | Crew / students | CB-1 | 30 | gal | 30 | 2023 | 0 | UNE class day |
| 2023-09-06 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 44 | gal | 44 | 2023 | 0 | State red tide run |
| 2023-09-13 | Edith G. | Gear recovery | - | 80 | gal | 80 | 2023 | 0 | Lost longline |
| 2023-10-01 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 46 | gal | 46 | 2023 | 0 | State red tide run |
| 2023-10-24 | Edith G. | Nodes | DR-1, DR-2, CB-5, CB-4 | 118 | gal | 118 | 2023 | 1 | Batteries and plugs, all 14. Nothing else on this trip. |
| 2023-10-25 | Edith G. | Nodes | CB-1, CB-2, CB-3, ES-1, ES-2 | 131 | gal | 131 | 2023 | 1 |   |
| 2023-10-26 | Edith G. | Nodes | ES-3, DX-1, DX-2, DX-3, PL-1 | 122 | gal | 122 | 2023 | 1 |   |
| 2023-11-28 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 89 | gal | 89 | 2023 | 0 | State red tide run |
| 2024-04-24 | Edith G. | Gear recovery | - | 82 | gal | 82 | 2024 | 0 | Lost longline |
| 2024-05-14 | Edith G. | Mooring inspection | DR-1, DR-2, CB-5, CB-4 | 172 | gal | 172 | 2024 | 0 | All 14. Node swap same stop. DX-2 chain replaced. |
| 2024-05-15 | Edith G. | Mooring inspection | CB-1, CB-2, CB-3, ES-1, ES-2 | 188 | gal | 188 | 2024 | 0 |   |
| 2024-05-16 | Edith G. | Mooring inspection | ES-3, DX-1, DX-2, DX-3, PL-1 | 165 | gal | 165 | 2024 | 0 |   |
| 2024-05-18 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 91 | gal | 91 | 2024 | 0 | State red tide run |
| 2024-06-02 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 110 | gal | 110 | 2024 | 0 | State red tide run |
| 2024-06-09 | Edith G. | Crew / students | CB-1 | 15 | gal | 15 | 2024 | 0 | UNE class day |
| 2024-06-17 | Edith G. | Raft repair | CB-2 | 42 | gal | 42 | 2024 | 0 |   |
| 2024-07-02 | Edith G. | Gear recovery | - | 53 | gal | 53 | 2024 | 0 | Lost longline |
| 2024-07-06 | Edith G. | Spat collectors | CB-2, CB-3 | 50 | gal | 50 | 2024 | 0 | set |
| 2024-07-10 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 51 | gal | 51 | 2024 | 0 | State red tide run |
| 2024-08-16 | Edith G. | Raft repair | CB-2 | 29 | gal | 29 | 2024 | 0 |   |
| 2024-08-16 | Edith G. | Spat collectors | CB-2, CB-3 | 46 | gal | 46 | 2024 | 0 | set |
| 2024-08-26 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 102 | gal | 102 | 2024 | 0 | State red tide run |
| 2024-09-20 | Edith G. | Raft repair | CB-2 | 40 | gal | 40 | 2024 | 0 |   |
| 2024-09-24 | Edith G. | Crew / students | CB-1 | 27 | gal | 27 | 2024 | 0 | UNE class day |
| 2024-09-25 | Edith G. | Gear recovery | - | 86 | gal | 86 | 2024 | 0 | Lost longline |
| 2024-09-25 | Edith G. | Gear recovery | - | 61 | gal | 61 | 2024 | 0 | Lost longline |
| 2024-10-08 | Edith G. | Tow | - | 87 | gal | 87 | 2024 | 0 | Barge, not ours |
| 2024-10-20 | Edith G. | Water samples | DX-1, DX-2, DX-3 | 106 | gal | 106 | 2024 | 0 | State red tide run |
| 2024-11-05 | Northern Tern (charter) | Nodes | DR-1, DR-2, CB-5, CB-4 | 455 | L | 120.198 | 2024 | 1 | Edith G. hauled for shaft seal, so chartered. Fuel off their slip. Batteries and plugs, all 14. |
| 2024-11-06 | Northern Tern (charter) | Nodes | CB-1, CB-2, CB-3, ES-1, ES-2 | 521 | L | 137.634 | 2024 | 1 |   |
| 2024-11-07 | Northern Tern (charter) | Nodes | ES-3, DX-1, DX-2, DX-3, PL-1 | 490 | L | 129.444 | 2024 | 1 |   |
| 2024-11-10 | Edith G. | Spat collectors | DR-1, DR-2 | 78 | gal | 78 | 2024 | 0 | haul |
| 2024-11-25 | Edith G. | Water samples | CB-1, CB-4, CB-5 | 45 | gal | 45 | 2024 | 0 | State red tide run |
| 2025-05-10 | Edith G. | Spat collectors | CB-2, CB-3 | 48 | gal | 48 | 2025 | 0 | set |
| 2025-05-13 | Edith G. | Mooring inspection | DR-1, DR-2, CB-5, CB-4 | 170 | gal | 170 | 2025 | 0 | All 14 plus new pennants. Node swap same stop. |
| 2025-05-14 | Edith G. | Mooring inspection | CB-1, CB-2, CB-3, ES-1, ES-2 | 179 | gal | 179 | 2025 | 0 |   |
| 2025-05-15 | Edith G. | Mooring inspection | ES-3, DX-1, DX-2, DX-3, PL-1 | 171 | gal | 171 | 2025 | 0 |   |
| 2025-06-01 | Edith G. | Gear recovery | - | 102 | gal | 102 | 2025 | 0 | Lost longline |
| 2025-06-01 | Edith G. | Raft repair | CB-2 | 33 | gal | 33 | 2025 | 0 |   |
| 2025-06-11 | Edith G. | Spat collectors | DR-1, DR-2 | 80 | gal | 80 | 2025 | 0 | haul |

… (30 more rows in the original file)

**Sheet: D\_Anode**

| Zinc anodes weighed at the May service |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied from the co-op data pack. Node 3 has the same housing and hardware as Node 4. |   |   |   |   |   |   |
| Station | Year in | Days in | New (kg) | Out (kg) | Loss (g/day) | Remarks |
| DR-1 | 2023 | 372 | 1.1 | 0.62 | 1.2903 |   |
| DR-2 | 2023 | 366 | 1.1 | 0.63 | 1.2842 |   |
| CB-1 | 2023 | 371 | 1.1 | 0.64 | 1.2399 |   |
| CB-2 | 2023 | 363 | 1.1 | 0.68 | 1.157 |   |
| CB-3 | 2023 | 369 | 1.1 | 0.72 | 1.0298 |   |
| CB-4 | 2023 | 373 | 1.1 | 0.65 | 1.2064 |   |
| CB-5 | 2023 | 362 | 1.1 | 0.73 | 1.0221 |   |
| ES-1 | 2023 | 366 | 1.1 | 0.62 | 1.3115 |   |
| ES-2 | 2023 | 368 | 1.1 |   |   | Node not recovered |
| ES-3 | 2023 | 362 | 1.1 | 0.65 | 1.2431 |   |
| DX-1 | 2023 | 373 | 1.1 | 0.64 | 1.2332 |   |
| DX-2 | 2023 | 368 | 1.1 | 0.56 | 1.4674 |   |
| DX-3 | 2023 | 364 | 1.1 | 0.65 | 1.2363 |   |
| PL-1 | 2023 | 372 | 1.1 | 0.63 | 1.2634 |   |
| DR-1 | 2024 | 373 | 1.1 | 0.64 | 1.2332 |   |
| DR-2 | 2024 | 368 | 1.1 | 0.64 | 1.25 |   |
| CB-1 | 2024 | 370 | 1.1 | 0.58 | 1.4054 |   |
| CB-2 | 2024 | 365 | 1.1 | 0.68 | 1.1507 |   |
| CB-3 | 2024 | 368 | 1.1 | 0.61 | 1.3315 |   |
| CB-4 | 2024 | 369 | 1.1 | 0.65 | 1.2195 |   |
| CB-5 | 2024 | 369 | 1.1 | 0.69 | 1.1111 |   |
| ES-1 | 2024 | 364 | 1.1 | 0.67 | 1.1813 |   |
| ES-2 | 2024 | 367 | 1.1 | 0.63 | 1.2807 |   |
| ES-3 | 2024 | 373 | 1.1 | 0.61 | 1.3137 |   |
| DX-1 | 2024 | 363 | 1.1 | 0.59 | 1.405 |   |
| DX-2 | 2024 | 370 | 1.1 | 0.55 | 1.4865 |   |
| DX-3 | 2024 | 366 | 1.1 | 0.64 | 1.2568 |   |
| PL-1 | 2024 | 366 | 1.1 |   |   | Node not recovered |
| DR-1 | 2025 | 366 | 1.1 | 0.62 | 1.3115 |   |
| DR-2 | 2025 | 367 | 1.1 | 0.67 | 1.1717 |   |
| CB-1 | 2025 | 365 | 1.1 | 0.64 | 1.2603 |   |
| CB-2 | 2025 | 370 | 1.1 | 0.73 | 1 |   |
| CB-3 | 2025 | 370 | 1.1 | 0.7 | 1.0811 |   |
| CB-4 | 2025 | 366 | 1.1 | 0.65 | 1.2295 |   |
| CB-5 | 2025 | 374 | 1.1 | 0.55 | 1.4706 |   |
| ES-1 | 2025 | 373 | 1.1 | 0.65 | 1.2064 |   |
| ES-2 | 2025 | 362 | 1.1 | 0.61 | 1.3536 |   |
| ES-3 | 2025 | 372 | 1.1 | 0.64 | 1.2366 |   |
| DX-1 | 2025 | 371 | 1.1 |   |   | Node not recovered |
| DX-2 | 2025 | 366 | 1.1 | 0.59 | 1.3934 |   |
| DX-3 | 2025 | 364 | 1.1 | 0.61 | 1.3462 |   |
| PL-1 | 2025 | 372 | 1.1 | 0.69 | 1.1022 |   |
| Mean |   |   |   |   | 1.2506 |   |
| Highest |   |   |   |   | 1.4865 |   |
| Same protection from Al-Zn-In (g/day) |   |   |   |   | 0.4377 |   |
| Al-Zn-In used in the longest year, worst station (kg) |   |   |   |   | 0.1946 | Against 0.40 kg fitted |

**Sheet: Dock\_fit**

| How fast each option fouls |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Straight line through zero, fouling error against degree-days, all cells and all weeks. Slope = sum(xy)/sum(x2). |   |   |   |   |   |   |   |
| Base temperature (C) |   | 5 | 6 | 7 |   |   |   |
| Week | Days in | Base -1 | Base | Base +1 |   |   |   |
| 2025-06-02 | 0 | 0 | 0 | 0 |   |   |   |
| 2025-06-09 | 7 | 55.3 | 48.3 | 41.3 |   |   |   |
| 2025-06-16 | 14 | 119.7 | 105.7 | 91.7 |   |   |   |
| 2025-06-23 | 21 | 191.1 | 170.1 | 149.1 |   |   |   |
| 2025-06-30 | 28 | 270.2 | 242.2 | 214.2 |   |   |   |
| 2025-07-07 | 35 | 355.6 | 320.6 | 285.6 |   |   |   |
| 2025-07-14 | 42 | 446.6 | 404.6 | 362.6 |   |   |   |
| 2025-07-21 | 49 | 544.6 | 495.6 | 446.6 |   |   |   |
| 2025-07-28 | 56 | 645.4 | 589.4 | 533.4 |   |   |   |
| 2025-08-04 | 63 | 747.6 | 684.6 | 621.6 |   |   |   |
| 2025-08-11 | 70 | 853.3 | 783.3 | 713.3 |   |   |   |
| 2025-08-18 | 77 | 959 | 882 | 805 |   |   |   |
| 2025-08-25 | 84 | 1064.7 | 980.7 | 896.7 |   |   |   |
| 2025-09-01 | 91 | 1169.7 | 1078.7 | 987.7 |   |   |   |
| 2025-09-08 | 98 | 1271.2 | 1173.2 | 1075.2 |   |   |   |
| 2025-09-15 | 105 | 1369.2 | 1264.2 | 1159.2 |   |   |   |
| 2025-09-22 | 112 | 1464.4 | 1352.4 | 1240.4 |   |   |   |
| Option | Slope, base -1 | Slope, base (used) | Slope, base +1 | Worst single cell | Mean at 16 wk (psu) | Slope from 16-wk point | Alice's table |
| Bare | 0.0002 | 0.0002 | 0.0003 | 0.0003 | 0.3321 | 0.0002 | 0.3321 |
| Copper guard | 0 | 0 | 0 | 0 | 0.0285 | 0 | 0.0285 |
| Plugs (TBT) | 0 | 0 | 0 | 0 | 0.0095 | 0 | 0.0095 |
| UV-C | 0 | 0 | 0 | 0 | 0.0073 | 0 | 0.0073 |
| EC 5 min/h | 0 | 0 | 0 | 0 | 0.0321 | 0 | 0.0321 |
| EC 15 min/h | 0 | 0 | 0 | 0 | 0.0149 | 0 | 0.0149 |
| US plate | 0 | 0 | 0 | 0 | 0.0162 | 0 | 0.0162 |
| Degree-days the trial covered |   | 1352.4 |   |   |   |   |   |
| Degree-days in the design year |   | 2404.8 |   |   |   |   |   |
| Design year / trial |   | 1.7782 | We are running the line well past the last reading. That is the main technical risk. |   |   |   |   |
| Winter set, largest reading (psu) |   | 0.0009 | 2.4 to 5.4 C, EC off: no growth above reference noise (about 0.0005 psu) |   |   |   |   |

**Sheet: Daily**

| Daily water temperature, every station and year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight line between mid-month means. Used for days-on, part-year degree-days and the year curve. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | DESIGN CASE |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Slot | Fraction | Design case C | Degree-days | DR-1 23 | DR-1 24 | DR-1 25 | DR-2 23 | DR-2 24 | DR-2 25 | CB-1 23 | CB-1 24 | CB-1 25 | CB-2 23 | CB-2 24 |
| 2023-01-01 | 1 | 0.5161 | 5.1129 | 0 | 3.5129 | 3.5855 | 3.8129 | 3.3645 | 3.8645 | 3.5097 | 3.5097 | 4.2129 | 3.7613 | 3.7032 | 4.1161 |
| 2023-01-02 | 1 | 0.5484 | 5.0387 | 0 | 3.4387 | 3.5065 | 3.7387 | 3.2935 | 3.7935 | 3.429 | 3.429 | 4.1387 | 3.6839 | 3.6097 | 4.0484 |
| 2023-01-03 | 1 | 0.5806 | 4.9645 | 0 | 3.3645 | 3.4274 | 3.6645 | 3.2226 | 3.7226 | 3.3484 | 3.3484 | 4.0645 | 3.6065 | 3.5161 | 3.9806 |
| 2023-01-04 | 1 | 0.6129 | 4.8903 | 0 | 3.2903 | 3.3484 | 3.5903 | 3.1516 | 3.6516 | 3.2677 | 3.2677 | 3.9903 | 3.529 | 3.4226 | 3.9129 |
| 2023-01-05 | 1 | 0.6452 | 4.8161 | 0 | 3.2161 | 3.2694 | 3.5161 | 3.0806 | 3.5806 | 3.1871 | 3.1871 | 3.9161 | 3.4516 | 3.329 | 3.8452 |
| 2023-01-06 | 1 | 0.6774 | 4.7419 | 0 | 3.1419 | 3.1903 | 3.4419 | 3.0097 | 3.5097 | 3.1065 | 3.1065 | 3.8419 | 3.3742 | 3.2355 | 3.7774 |
| 2023-01-07 | 1 | 0.7097 | 4.6677 | 0 | 3.0677 | 3.1113 | 3.3677 | 2.9387 | 3.4387 | 3.0258 | 3.0258 | 3.7677 | 3.2968 | 3.1419 | 3.7097 |
| 2023-01-08 | 1 | 0.7419 | 4.5935 | 0 | 2.9935 | 3.0323 | 3.2935 | 2.8677 | 3.3677 | 2.9452 | 2.9452 | 3.6935 | 3.2194 | 3.0484 | 3.6419 |
| 2023-01-09 | 1 | 0.7742 | 4.5194 | 0 | 2.9194 | 2.9532 | 3.2194 | 2.7968 | 3.2968 | 2.8645 | 2.8645 | 3.6194 | 3.1419 | 2.9548 | 3.5742 |
| 2023-01-10 | 1 | 0.8065 | 4.4452 | 0 | 2.8452 | 2.8742 | 3.1452 | 2.7258 | 3.2258 | 2.7839 | 2.7839 | 3.5452 | 3.0645 | 2.8613 | 3.5065 |
| 2023-01-11 | 1 | 0.8387 | 4.371 | 0 | 2.771 | 2.7952 | 3.071 | 2.6548 | 3.1548 | 2.7032 | 2.7032 | 3.471 | 2.9871 | 2.7677 | 3.4387 |
| 2023-01-12 | 1 | 0.871 | 4.2968 | 0 | 2.6968 | 2.7161 | 2.9968 | 2.5839 | 3.0839 | 2.6226 | 2.6226 | 3.3968 | 2.9097 | 2.6742 | 3.371 |
| 2023-01-13 | 1 | 0.9032 | 4.2226 | 0 | 2.6226 | 2.6371 | 2.9226 | 2.5129 | 3.0129 | 2.5419 | 2.5419 | 3.3226 | 2.8323 | 2.5806 | 3.3032 |
| 2023-01-14 | 1 | 0.9355 | 4.1484 | 0 | 2.5484 | 2.5581 | 2.8484 | 2.4419 | 2.9419 | 2.4613 | 2.4613 | 3.2484 | 2.7548 | 2.4871 | 3.2355 |
| 2023-01-15 | 1 | 0.9677 | 4.0742 | 0 | 2.4742 | 2.479 | 2.7742 | 2.371 | 2.871 | 2.3806 | 2.3806 | 3.1742 | 2.6774 | 2.3935 | 3.1677 |
| 2023-01-16 | 2 | 0 | 4 | 0 | 2.4 | 2.4 | 2.7 | 2.3 | 2.8 | 2.3 | 2.3 | 3.1 | 2.6 | 2.3 | 3.1 |
| 2023-01-17 | 2 | 0.0339 | 3.9661 | 0 | 2.3695 | 2.4 | 2.6831 | 2.2593 | 2.7729 | 2.2831 | 2.2831 | 3.0797 | 2.5797 | 2.2949 | 3.0695 |
| 2023-01-18 | 2 | 0.0678 | 3.9322 | 0 | 2.339 | 2.4 | 2.6661 | 2.2186 | 2.7458 | 2.2661 | 2.2661 | 3.0593 | 2.5593 | 2.2898 | 3.039 |
| 2023-01-19 | 2 | 0.1017 | 3.8983 | 0 | 2.3085 | 2.4 | 2.6492 | 2.178 | 2.7186 | 2.2492 | 2.2492 | 3.039 | 2.539 | 2.2847 | 3.0085 |
| 2023-01-20 | 2 | 0.1356 | 3.8644 | 0 | 2.278 | 2.4 | 2.6322 | 2.1373 | 2.6915 | 2.2322 | 2.2322 | 3.0186 | 2.5186 | 2.2797 | 2.978 |
| 2023-01-21 | 2 | 0.1695 | 3.8305 | 0 | 2.2475 | 2.4 | 2.6153 | 2.0966 | 2.6644 | 2.2153 | 2.2153 | 2.9983 | 2.4983 | 2.2746 | 2.9475 |
| 2023-01-22 | 2 | 0.2034 | 3.7966 | 0 | 2.2169 | 2.4 | 2.5983 | 2.0559 | 2.6373 | 2.1983 | 2.1983 | 2.978 | 2.478 | 2.2695 | 2.9169 |
| 2023-01-23 | 2 | 0.2373 | 3.7627 | 0 | 2.1864 | 2.4 | 2.5814 | 2.0153 | 2.6102 | 2.1814 | 2.1814 | 2.9576 | 2.4576 | 2.2644 | 2.8864 |
| 2023-01-24 | 2 | 0.2712 | 3.7288 | 0 | 2.1559 | 2.4 | 2.5644 | 1.9746 | 2.5831 | 2.1644 | 2.1644 | 2.9373 | 2.4373 | 2.2593 | 2.8559 |
| 2023-01-25 | 2 | 0.3051 | 3.6949 | 0 | 2.1254 | 2.4 | 2.5475 | 1.9339 | 2.5559 | 2.1475 | 2.1475 | 2.9169 | 2.4169 | 2.2542 | 2.8254 |
| 2023-01-26 | 2 | 0.339 | 3.661 | 0 | 2.0949 | 2.4 | 2.5305 | 1.8932 | 2.5288 | 2.1305 | 2.1305 | 2.8966 | 2.3966 | 2.2492 | 2.7949 |
| 2023-01-27 | 2 | 0.3729 | 3.6271 | 0 | 2.0644 | 2.4 | 2.5136 | 1.8525 | 2.5017 | 2.1136 | 2.1136 | 2.8763 | 2.3763 | 2.2441 | 2.7644 |
| 2023-01-28 | 2 | 0.4068 | 3.5932 | 0 | 2.0339 | 2.4 | 2.4966 | 1.8119 | 2.4746 | 2.0966 | 2.0966 | 2.8559 | 2.3559 | 2.239 | 2.7339 |
| 2023-01-29 | 2 | 0.4407 | 3.5593 | 0 | 2.0034 | 2.4 | 2.4797 | 1.7712 | 2.4475 | 2.0797 | 2.0797 | 2.8356 | 2.3356 | 2.2339 | 2.7034 |
| 2023-01-30 | 2 | 0.4746 | 3.5254 | 0 | 1.9729 | 2.4 | 2.4627 | 1.7305 | 2.4203 | 2.0627 | 2.0627 | 2.8153 | 2.3153 | 2.2288 | 2.6729 |
| 2023-01-31 | 2 | 0.5085 | 3.4915 | 0 | 1.9424 | 2.4 | 2.4458 | 1.6898 | 2.3932 | 2.0458 | 2.0458 | 2.7949 | 2.2949 | 2.2237 | 2.6424 |
| 2023-02-01 | 2 | 0.5424 | 3.4576 | 0 | 1.9119 | 2.4 | 2.4288 | 1.6492 | 2.3661 | 2.0288 | 2.0288 | 2.7746 | 2.2746 | 2.2186 | 2.6119 |
| 2023-02-02 | 2 | 0.5763 | 3.4237 | 0 | 1.8814 | 2.4 | 2.4119 | 1.6085 | 2.339 | 2.0119 | 2.0119 | 2.7542 | 2.2542 | 2.2136 | 2.5814 |
| 2023-02-03 | 2 | 0.6102 | 3.3898 | 0 | 1.8508 | 2.4 | 2.3949 | 1.5678 | 2.3119 | 1.9949 | 1.9949 | 2.7339 | 2.2339 | 2.2085 | 2.5508 |
| 2023-02-04 | 2 | 0.6441 | 3.3559 | 0 | 1.8203 | 2.4 | 2.378 | 1.5271 | 2.2847 | 1.978 | 1.978 | 2.7136 | 2.2136 | 2.2034 | 2.5203 |
| 2023-02-05 | 2 | 0.678 | 3.322 | 0 | 1.7898 | 2.4 | 2.361 | 1.4864 | 2.2576 | 1.961 | 1.961 | 2.6932 | 2.1932 | 2.1983 | 2.4898 |
| 2023-02-06 | 2 | 0.7119 | 3.2881 | 0 | 1.7593 | 2.4 | 2.3441 | 1.4458 | 2.2305 | 1.9441 | 1.9441 | 2.6729 | 2.1729 | 2.1932 | 2.4593 |
| 2023-02-07 | 2 | 0.7458 | 3.2542 | 0 | 1.7288 | 2.4 | 2.3271 | 1.4051 | 2.2034 | 1.9271 | 1.9271 | 2.6525 | 2.1525 | 2.1881 | 2.4288 |
| 2023-02-08 | 2 | 0.7797 | 3.2203 | 0 | 1.6983 | 2.4 | 2.3102 | 1.3644 | 2.1763 | 1.9102 | 1.9102 | 2.6322 | 2.1322 | 2.1831 | 2.3983 |
| 2023-02-09 | 2 | 0.8136 | 3.1864 | 0 | 1.6678 | 2.4 | 2.2932 | 1.3237 | 2.1492 | 1.8932 | 1.8932 | 2.6119 | 2.1119 | 2.178 | 2.3678 |
| 2023-02-10 | 2 | 0.8475 | 3.1525 | 0 | 1.6373 | 2.4 | 2.2763 | 1.2831 | 2.122 | 1.8763 | 1.8763 | 2.5915 | 2.0915 | 2.1729 | 2.3373 |
| 2023-02-11 | 2 | 0.8814 | 3.1186 | 0 | 1.6068 | 2.4 | 2.2593 | 1.2424 | 2.0949 | 1.8593 | 1.8593 | 2.5712 | 2.0712 | 2.1678 | 2.3068 |
| 2023-02-12 | 2 | 0.9153 | 3.0847 | 0 | 1.5763 | 2.4 | 2.2424 | 1.2017 | 2.0678 | 1.8424 | 1.8424 | 2.5508 | 2.0508 | 2.1627 | 2.2763 |
| 2023-02-13 | 2 | 0.9492 | 3.0508 | 0 | 1.5458 | 2.4 | 2.2254 | 1.161 | 2.0407 | 1.8254 | 1.8254 | 2.5305 | 2.0305 | 2.1576 | 2.2458 |
| 2023-02-14 | 2 | 0.9831 | 3.0169 | 0 | 1.5153 | 2.4 | 2.2085 | 1.1203 | 2.0136 | 1.8085 | 1.8085 | 2.5102 | 2.0102 | 2.1525 | 2.2153 |
| 2023-02-15 | 3 | 0.0169 | 3.0288 | 0 | 1.5288 | 2.4169 | 2.2186 | 1.1339 | 2.0237 | 1.822 | 1.8254 | 2.5153 | 2.0254 | 2.1703 | 2.2237 |
| 2023-02-16 | 3 | 0.0508 | 3.0864 | 0 | 1.5864 | 2.4508 | 2.2559 | 1.2017 | 2.0712 | 1.8661 | 1.8763 | 2.5458 | 2.0763 | 2.211 | 2.2712 |
| 2023-02-17 | 3 | 0.0847 | 3.1441 | 0 | 1.6441 | 2.4847 | 2.2932 | 1.2695 | 2.1186 | 1.9102 | 1.9271 | 2.5763 | 2.1271 | 2.2517 | 2.3186 |
| 2023-02-18 | 3 | 0.1186 | 3.2017 | 0 | 1.7017 | 2.5186 | 2.3305 | 1.3373 | 2.1661 | 1.9542 | 1.978 | 2.6068 | 2.178 | 2.2924 | 2.3661 |
| 2023-02-19 | 3 | 0.1525 | 3.2593 | 0 | 1.7593 | 2.5525 | 2.3678 | 1.4051 | 2.2136 | 1.9983 | 2.0288 | 2.6373 | 2.2288 | 2.3331 | 2.4136 |
| 2023-02-20 | 3 | 0.1864 | 3.3169 | 0 | 1.8169 | 2.5864 | 2.4051 | 1.4729 | 2.261 | 2.0424 | 2.0797 | 2.6678 | 2.2797 | 2.3737 | 2.461 |
| 2023-02-21 | 3 | 0.2203 | 3.3746 | 0 | 1.8746 | 2.6203 | 2.4424 | 1.5407 | 2.3085 | 2.0864 | 2.1305 | 2.6983 | 2.3305 | 2.4144 | 2.5085 |
| 2023-02-22 | 3 | 0.2542 | 3.4322 | 0 | 1.9322 | 2.6542 | 2.4797 | 1.6085 | 2.3559 | 2.1305 | 2.1814 | 2.7288 | 2.3814 | 2.4551 | 2.5559 |
| 2023-02-23 | 3 | 0.2881 | 3.4898 | 0 | 1.9898 | 2.6881 | 2.5169 | 1.6763 | 2.4034 | 2.1746 | 2.2322 | 2.7593 | 2.4322 | 2.4958 | 2.6034 |
| 2023-02-24 | 3 | 0.322 | 3.5475 | 0 | 2.0475 | 2.722 | 2.5542 | 1.7441 | 2.4508 | 2.2186 | 2.2831 | 2.7898 | 2.4831 | 2.5364 | 2.6508 |
| 2023-02-25 | 3 | 0.3559 | 3.6051 | 0 | 2.1051 | 2.7559 | 2.5915 | 1.8119 | 2.4983 | 2.2627 | 2.3339 | 2.8203 | 2.5339 | 2.5771 | 2.6983 |

… (309 more rows and more columns in the original file)

**Sheet: Service**

| Which combinations stay in spec, and for how long |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All chip and self-cleaning pairs that fit together, at the warmest station in the warmest year. Error = calibration + drift + fouling, straight sum. Limit 0.050 psu. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Degree-days in each interval |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full year, May to May (monthly means) | 2404.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Full year, daily curve (check) | 2387.18 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 May to usual fall trip | 2064.81 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 May to 13 Oct, the earliest fall trip allowed | 1918.42 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Extra days when May to May is at its longest | 63.6246 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Screen of every pair |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Chip | Option | Once a year: error at 365 d | Once a year: error at longest interval | Two services: error at usual fall trip | Two services: error at earliest fall trip | Wh/day, option always on | Wh/yr, always on | Wh/yr, off below switch-on temp. | Need x 1.2: always on | Need x 1.2: switched | Once a year on Li-ion, always on | Once a year on Li-ion, switched | Once a year on Li-SOCl2, switched | Two services on Li-SOCl2, always on |
| Chip A + UV | A | UV | 0.0435 | 0.0444 | 0.0299 | 0.0281 | 2.8 | 1022 | 856.85 | 1226.4 | 1028.22 | no | no | no | yes |
| Chip A + copper guard | A | CU | 0.0804 | 0.0823 | 0.0616 | 0.0575 | 0.598 | 218.27 | 218.27 | 261.924 | 261.924 | yes | yes | yes | yes |
| Chip A + TBT plugs | A | TBT | 0.0469 | 0.0478 | 0.0328 | 0.0307 | 0.598 | 218.27 | 218.27 | 261.924 | 261.924 | yes | yes | yes | yes |
| Chip B + EC 15 min/h | B | EC15 | 0.047 | 0.048 | 0.0367 | 0.0345 | 1.0128 | 369.672 | 321.342 | 443.606 | 385.61 | no | yes | yes | yes |
| Chip B + EC 5 min/h | B | EC5 | 0.0768 | 0.0786 | 0.0623 | 0.0583 | 0.5832 | 212.868 | 196.758 | 255.442 | 236.11 | yes | yes | yes | yes |
| Chip B + UV | B | UV | 0.0338 | 0.0345 | 0.0254 | 0.024 | 2.5704 | 938.196 | 773.046 | 1125.84 | 927.655 | no | no | no | yes |
| Chip B + copper guard | B | CU | 0.0707 | 0.0723 | 0.057 | 0.0534 | 0.3684 | 134.466 | 134.466 | 161.359 | 161.359 | yes | yes | yes | yes |
| Chip B + TBT plugs | B | TBT | 0.0371 | 0.0379 | 0.0282 | 0.0266 | 0.3684 | 134.466 | 134.466 | 161.359 | 161.359 | yes | yes | yes | yes |
| Chip C + US plate | C | US | 0.0485 | 0.0495 | 0.038 | 0.0357 | 0.8857 | 323.293 | 289.543 | 387.951 | 347.451 | yes | yes | yes | yes |
| Chip C + UV | C | UV | 0.0338 | 0.0345 | 0.0254 | 0.024 | 2.6377 | 962.773 | 797.623 | 1155.33 | 957.147 | no | no | no | yes |
| Chip C + copper guard | C | CU | 0.0707 | 0.0723 | 0.057 | 0.0534 | 0.4357 | 159.043 | 159.043 | 190.851 | 190.851 | yes | yes | yes | yes |
| Chip C + TBT plugs | C | TBT | 0.0371 | 0.0379 | 0.0282 | 0.0266 | 0.4357 | 159.043 | 159.043 | 190.851 | 190.851 | yes | yes | yes | yes |
| Red = outside the limit. Usable pack energy at 4 C, end of life: see D\_Module. The switch-on rule is only tested for EC and US (winter set); the UV, copper and plug figures in the switched columns are for screening. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The recommended design, step by step (Chip B, EC 15 min in each hour, on above the switch-on temperature, Li-ion) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Calibration (psu) |   |   | 0.008 |   |   |   |   |   |   |   |   |   |   |   |   |
| Electronics drift, 365 days (psu) |   |   | 0.0122 |   |   |   |   |   |   |   |   |   |   |   |   |
| Fouling, full design year (psu) |   |   | 0.0268 |   |   |   |   |   |   |   |   |   |   |   |   |
| Error on the last day (psu) |   |   | 0.047 | Limit 0.050 |   |   |   |   |   |   |   |   |   |   |   |
| Error at the longest May-to-May interval (psu) |   |   | 0.048 |   |   |   |   |   |   |   |   |   |   |   |   |
| How much faster it could foul before the limit |   |   | 0.1135 |   |   |   |   |   |   |   |   |   |   |   |   |
| Days a year EC runs, worst case |   |   | 290 |   |   |   |   |   |   |   |   |   |   |   |   |
| Wh used in a year, switched |   |   | 321.342 |   |   |   |   |   |   |   |   |   |   |   |   |
| Wh needed with the 1.2 reserve, switched |   |   | 385.61 |   |   |   |   |   |   |   |   |   |   |   |   |
| Wh needed with the 1.2 reserve, longest interval |   |   | 396.549 |   |   |   |   |   |   |   |   |   |   |   |   |
| Wh needed with the 1.2 reserve, EC always on |   |   | 443.606 | Fails: this is why the switch matters |   |   |   |   |   |   |   |   |   |   |   |
| Wh used in a year if the switch sticks on (no reserve) |   |   | 369.672 | Still inside the pack, so a stuck switch does not stop the data |   |   |   |   |   |   |   |   |   |   |   |
| Li-ion usable at 4 C, after five years (Wh) |   |   | 401.28 |   |   |   |   |   |   |   |   |   |   |   |   |
| Spare on top of the 1.2 reserve |   |   | 0.0406 |   |   |   |   |   |   |   |   |   |   |   |   |
| Wh needed with the 1.2 reserve if the switch were set 1 C higher |   |   | 370.145 | Gives more spare, but EC-off between 5.4 and 6 C has not been tested |   |   |   |   |   |   |   |   |   |   |   |
| How much warmer than the design year can it get? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Warmer by (C) |   |   | Degree-days | Error, 365 d | Days EC on | Wh needed x 1.2 | Salinity OK | Pack OK |   |   |   |   |   |   |   |
| 0 |   |   | 2404.8 | 0.047 | 290 | 385.61 | yes | yes |   |   |   |   |   |   |   |
| 0.25 |   |   | 2473.55 | 0.0477 | 295 | 389.477 | yes | yes |   |   |   |   |   |   |   |
| 0.5 |   |   | 2542.3 | 0.0485 | 303 | 395.663 | yes | yes |   |   |   |   |   |   |   |
| 0.75 |   |   | 2611.05 | 0.0493 | 310 | 401.076 | yes | yes |   |   |   |   |   |   |   |
| 1 |   |   | 2679.8 | 0.05 | 318 | 407.262 | no | no |   |   |   |   |   |   |   |
| 1.25 |   |   | 2748.55 | 0.0508 | 330 | 416.542 | no | no |   |   |   |   |   |   |   |
| 1.5 |   |   | 2823.5 | 0.0516 | 341 | 425.048 | no | no |   |   |   |   |   |   |   |

… (more columns in the original file)

… (9 more sheets in the original file: Year\_curve, Chip\_gas, Chip\_lots, Compare, Releases, Lost\_node, Substances, Sensitivity, Checks)
