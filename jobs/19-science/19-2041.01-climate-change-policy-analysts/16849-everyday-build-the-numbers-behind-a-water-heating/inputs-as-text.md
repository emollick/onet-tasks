# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## exhibit\_house\_style.pdf

[Open the file](inputs/exhibit_house_style.pdf) · PDF, 4 KB

```
Exhibits in policy briefs: house style
Bayline Community Capital, Communications. Anna Carter. Revised October 2025.
Every exhibit
• Number tables and figures separately, in order: Table 1, Figure 1.
• The title goes above, in the document text, and states the finding in one sentence. “Costs by system” is a
label, not a title.
• A Note line below gives units, what is left out, and any assumption that moves the result. A Source line
follows it.
• The text mentions each exhibit by number before it appears.
• An exhibit has to make sense if someone photocopies that page alone.
Tables
• Real Word tables, never pictures. Header row in navy with white text. Numbers right-aligned. Totals in
bold.
• Units in the column head, not in the cells.
Charts
• Arial, 8 pt or larger at printed size. 6.5 inches wide, 200 dpi or better.
• Plain zero line, light gridlines, no 3-D, no chart border. Label bars directly where there are fewer than ten.
• Add alt text that gives the main point.
• Must survive black-and-white printing.
Colors
Navy: central, totals
Teal: in-unit
Amber: a cost or a rise
Grey: context
Hex: 1F3A4D, 2A8C82, D98E2B, 8A949C.
Rounding
What
Show to the nearest
Cost, incentive or gap per apartment
$10
Yearly bill, per apartment
$1
Yearly total across a group of properties
$1,000
Program totals
$0.1 million
Cost per tonne
$10
Tonnes
100
Shares
1 percent
Gas use, group totals
100 therms
Round only what is shown. Carry full precision in the workbook. If rounded parts do not add to the rounded
total, say so in the Note.
```

## method\_and\_assumptions\_memo.docx

[Open the file](inputs/method_and_assumptions_memo.docx) · Word document, 39 KB

**From:** Peter Friedman, Director of Policy  
**To:** Policy team; D. Gardner, Construction Lending; N. Jenkins, Asset Management  
**Date:** 4 February 2026  
**Status:** Settled at the 3 February review. Use these as written.

#### 1. Which properties count

Bay Area Air District Regulation 9, Rule 6, as adopted in March 2023. Ignore amendments under discussion. The rule sets a zero-NOx standard for new gas water heaters and boilers by the input rating of each unit of equipment:

| **Input rating, each**    | **Rule date**              | **Treatment**              |
|---------------------------|----------------------------|----------------------------|
| Under 75,000 Btu/h        | 1 January 2027             | Covered                    |
| 75,000 to 2,000,000 Btu/h | 1 January 2031             | Covered                    |
| Over 2,000,000 Btu/h      | Not in Rule 6 (see Rule 7) | Leave out, state in a note |

“Covered properties” means gas hot water, inside the Bay Area Air District, at or under 2,000,000 Btu/h. Properties that are already electric, and those in other air districts, are out. “Apartments” means all units at a property, including studios and SRO rooms.

#### 2. Costs

- All costs in January 2026 dollars, per apartment served. Bring job costs forward with the Construction Lending index.

- Use the median job for each system and type of work. Take medians over jobs marked Y only.

- Equipment and labor, and electrical, are separate. For electrical, take the median of heat pump jobs with the same system and the same scope (panel or service), and apply it to properties with that scope. No upgrade means zero.

- Added cost is the heat pump job plus electrical, less what the owner would have spent on a like-for-like gas replacement had the rule not existed.

- Incentives per apartment: \$1,400 in-unit, \$1,800 central, plus \$600 in either case where panel or service work is needed. These are the amounts reserved on our last four closings. No federal credit is counted.

- Funding gap is added cost less incentives.

#### 3. Timing

A property replaces its equipment in the year it reaches the end of service life (year installed plus 13 for in-unit tanks, plus 22 for central boilers) or the year the rule date falls, whichever is later. That stacks overdue equipment into the first rule year. We know it does. Say so in the figure note. Do not discount the gap by year.

#### 4. Energy and bills

|                             | **In-unit** | **Central** |
|-----------------------------|-------------|-------------|
| Gas system efficiency today | 0.60        | 0.75        |
| Heat pump seasonal COP      | 2.8         | 2.6         |

- Efficiencies and COPs are for the whole system and already include tank and recirculation losses.

- Heat pump kWh = annual therms x 29.3 x gas efficiency / COP.

- Weight the time-of-use rates by the use shares in the rates file to get one rate per system.

- Bill figures are 2027 hot water bills per apartment, using the group average therms (group therms divided by group apartments). Show residents on CARE and on full rates separately.

- In master-metered buildings with in-unit tanks the owner buys the gas now, and the resident’s meter would carry the heat pump. Show both sides.

#### 5. Emissions and cost per tonne

- Fifteen years, 2027 to 2041, with every covered apartment switched on 1 January 2027. This is for comparison only and is separate from the timing in section 3.

- Gas: 5.31 kg CO2e per therm burned. Grid: the yearly series in the rates file.

- Refrigerant: in-unit heaters hold 0.75 kg of R-134a. Assume 2% of charge leaks each year for 15 years and half the charge is lost at end of life. Central systems use CO2. Count their leakage as zero.

- Cost per tonne = (added cost before incentives + present value of the change in energy bills) / undiscounted tonnes avoided.

- Bills here are at full rates for everyone. The CARE discount and the incentives are transfers, so both stay out. Use the account that pays now for gas and the meter for new equipment for electricity.

- Real discount rate 3%. Planning rates apply to 2027 (year 1, discounted one year). After that gas rises 3.5% a year and electricity 1.0% a year, both real. Capital is year 0.

#### 6. Sensitivity cases

One change at a time from the base case, for in-unit, central and all covered apartments:

| **Case**                     | **Change**                                                                              |
|------------------------------|-----------------------------------------------------------------------------------------|
| A. Higher electric rates     | Electric rates 20% higher in every year                                                 |
| B. Cheaper heat pumps        | Heat pump equipment and labor 20% lower. Electrical unchanged                           |
| C. Methane leakage, 100-year | Add upstream leakage of 2.4% of gas used, at 1.8 kg methane per therm. Methane GWP 29.8 |
| D. Methane leakage, 20-year  | As C with 20-year values. Methane GWP 82.5, R-134a GWP 4,140                            |

The base case has no methane leakage and uses the 100-year GWP of 1,530 for R-134a. GWPs are IPCC AR6. Leave the grid series as it is in every case.

## paying\_for\_the\_switch\_draft3.docx

[Open the file](inputs/paying_for_the_switch_draft3.docx) · Word document, 39 KB

**POLICY BRIEF \| DRAFT 3, 9 FEBRUARY 2026 \| S. CRUZ**

Paying for the Switch

Zero-NOx water heating in Bay Area affordable housing

#### The short version

From 2027, a gas water heater that wears out in a Bay Area apartment will have to be replaced with one that emits no nitrogen oxides. In practice that means a heat pump. The rule is good for lungs and for the climate. It also lands on buildings that have very little spare cash. We looked at every multifamily property we lend on and found that:

- \[1: number\] properties with \[2: number\] apartments are covered by the rule.

- After today’s incentives, owners are short about \$\[3: number\] per apartment, or \$\[4: number\] million in all. \$\[5: number\] million of that falls between 2027 and 2031.

- Over 15 years the switch would avoid about \[6: number\] tonnes of CO2e.

#### Who is covered, and when

Bayline has 53 multifamily loans outstanding, on properties with 3,274 apartments. Of the covered properties, \[7: number\] have a small gas tank in each apartment and face the 2027 date. The other \[8: number\] run on central boilers and face the 2031 date. Central systems serve \[9: percent\] of the covered apartments.

\[TABLE 1 HERE: covered properties by system, who pays for the gas, rule date, apartments and annual gas use\]

#### What it costs

An in-unit heat pump costs \$\[10: number\] more per apartment than a new gas tank, counting electrical work. For central systems the added cost is \$\[11: number\]. Incentives cover \[12: percent\] of the added cost for in-unit systems and \[13: percent\] for central ones.

\[TABLE 2 HERE: average cost per apartment by system, from gas replacement through to funding gap, with total gap in \$ million\]

The need comes in two waves. In 2027 alone, \[14: number\] apartments have tanks at or past the end of their service life, with a gap of \$\[15: number\] million. The second wave comes in 2031, when the central boiler date arrives, with a gap of \$\[16: number\] million across both systems in that year.

\[FIGURE 1 HERE: funding gap by year, 2027 to 2041, in-unit and central\]

#### What happens to bills

The answer depends on who pays. Where residents buy their own gas, a household on CARE would see its yearly hot water bill \[17: rise or fall\] by \$\[18: number\], and a household on full rates would see it \[19: rise or fall\] by \$\[20: number\]. In centrally heated buildings the owner’s bill would \[21: rise or fall\] by \$\[22: number\] per apartment.

One group needs particular care. In \[23: number\] master-metered properties with \[24: number\] apartments, the owner pays for gas today but the new heater would run on the resident’s meter. The owner would save \$\[25: number\] per apartment a year. A resident on CARE would take on a new cost of \$\[26: number\] a year, and a resident on full rates \$\[27: number\].

\[FIGURE 2 HERE: change in yearly hot water bill per apartment, by who pays and CARE status\]

#### What the climate gets

Before incentives, the switch costs about \$\[28: number\] per tonne of CO2e avoided: \$\[29: number\] for in-unit systems and \$\[30: number\] for central ones. Counting the methane that leaks from gas pipes before it reaches the building brings the average to \$\[31: number\] on a 100-year basis and \$\[32: number\] on a 20-year basis. These figures leave out the health value of cleaner air, which is the main reason for the rule.

\[TABLE 3 HERE: tonnes avoided and cost per tonne, base case and cases A to D, by system\]

#### What we ask for

1.  **Fund the gap on the rule’s calendar.** Public funders should set aside \$\[33: same as 5\] million for 2027 to 2031 for properties like ours, with \$\[34: same as 15\] million of it ready in 2027.

2.  **Set incentives by system.** The remaining gap is \$\[35: number\] per apartment for in-unit systems and \$\[36: number\] for central ones. One flat amount will not fit both.

3.  **Protect residents in master-metered buildings.** A bill credit equal to the new cost, for every one of these residents at the rate they pay, would come to about \$\[37: number\] a year. The owners of the same buildings would save about \$\[38: number\] a year on gas.

#### About the numbers

Figures come from Bayline’s own loan portfolio and job records. They describe the properties we finance and should not be read as an estimate for the region. Costs are in January 2026 dollars.

## portfolio\_hot\_water\_inventory.xlsx

[Open the file](inputs/portfolio_hot_water_inventory.xlsx) · Excel workbook, 13 KB

**Sheet: Properties**

| Portfolio hot water inventory: multifamily loans outstanding at 31 Dec 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bayline Community Capital, Asset Management. Compiled by N. Jenkins from 2025 site walks and utility benchmarking. Last updated 30 Jan 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loan no. | Property | City | County | Air district | Units | Year built | Hot water system | Heaters (no.) | Input rating, each (Btu/h) | Year installed | Months of data | Hot water gas metered (therms) | Gas account | Meter for new equipment | CARE share of households |
| BCC-0126 | Alder Court | Oakland | Alameda | Bay Area | 36 | 1974 | In-unit tank, gas | 36 | 34000 | 2014 | 12 | 4847 | Resident | Resident | 0.68 |
| BCC-0130 | Arroyo Vista Homes | Hayward | Alameda | Bay Area | 48 | 1983 | In-unit tank, gas | 48 | 40000 | 2012 | 12 | 5033 | Resident | Resident | 0.8 |
| BCC-0132 | Bancroft Senior Homes | San Leandro | Alameda | Bay Area | 64 | 1979 | Central boiler, gas | 2 | 285000 | 2009 | 12 | 6412 | Owner | Owner | 0.78 |
| BCC-0137 | Bayshore Terrace | San Francisco | San Francisco | Bay Area | 92 | 1968 | Central boiler, gas | 2 | 399000 | 2006 | 12 | 10831 | Owner | Owner | 0.69 |
| BCC-0147 | Belle Haven Commons | East Palo Alto | San Mateo | Bay Area | 40 | 1987 | In-unit tank, gas | 40 | 34000 | 2017 | 12 | 5583 | Resident | Resident | 0.85 |
| BCC-0149 | Bernal Gateway | San Francisco | San Francisco | Bay Area | 55 | 1999 | Central boiler, gas | 2 | 285000 | 2013 | 12 | 7177 | Owner | Owner | 0.88 |
| BCC-0156 | Carquinez Point | Vallejo | Solano | Bay Area | 60 | 1981 | In-unit tank, gas | 60 | 30000 | 2011 | 9 | 6058 | Owner | Resident | 0.78 |
| BCC-0160 | Casa Estrella | San Jose | Santa Clara | Bay Area | 84 | 2002 | Central boiler, gas | 2 | 500000 | 2014 | 12 | 10919 | Owner | Owner | 0.74 |
| BCC-0170 | Cedar Glen | Concord | Contra Costa | Bay Area | 44 | 1986 | In-unit tank, gas | 44 | 34000 | 2015 | 12 | 5559 | Resident | Resident | 0.65 |
| BCC-0180 | Civic Center Residence | San Francisco | San Francisco | Bay Area | 212 | 1927 | Central boiler, gas | 2 | 2500000 | 2008 | 12 | 20352 | Owner | Owner | 0.74 |
| BCC-0189 | Coliseum Gardens East | Oakland | Alameda | Bay Area | 78 | 2004 | Central boiler, gas | 2 | 399000 | 2016 | 12 | 8879 | Owner | Owner | 0.75 |
| BCC-0196 | Coyote Creek Family Apts | San Jose | Santa Clara | Bay Area | 96 | 1995 | Central boiler, gas | 2 | 399000 | 2011 | 12 | 13905 | Owner | Owner | 0.68 |
| BCC-0203 | Delta Breeze | Stockton | San Joaquin | San Joaquin Valley | 72 | 1988 | In-unit tank, gas | 72 | 36000 | 2013 | 12 | 7507 | Resident | Resident | 0.65 |
| BCC-0206 | Dolores Plaza | San Francisco | San Francisco | Bay Area | 38 | 1963 | Central boiler, gas | 2 | 199000 | 2007 | 12 | 4419 | Owner | Owner | 0.72 |
| BCC-0214 | Duboce House | San Francisco | San Francisco | Bay Area | 29 | 1971 | In-unit tank, gas | 29 | 34000 | 2013 | 9 | 2381 | Owner | Resident | 0.8 |
| BCC-0216 | El Camino Commons | Redwood City | San Mateo | Bay Area | 70 | 2006 | Central boiler, gas | 2 | 399000 | 2017 | 12 | 9825 | Owner | Owner | 0.67 |
| BCC-0224 | Encinal Village | Alameda | Alameda | Bay Area | 32 | 1978 | In-unit tank, gas | 32 | 36000 | 2010 | 12 | 3800 | Resident | Resident | 0.75 |
| BCC-0233 | Fairfield Oaks | Fairfield | Solano | Bay Area | 52 | 1990 | In-unit tank, gas | 52 | 34000 | 2016 | 12 | 7318 | Resident | Resident | 0.6 |
| BCC-0243 | Foothill Manor | Oakland | Alameda | Bay Area | 46 | 1966 | Central boiler, gas | 2 | 199000 | 2005 | 12 | 6226 | Owner | Owner | 0.64 |
| BCC-0247 | Fruitvale Crossing | Oakland | Alameda | Bay Area | 74 | 2008 | Central boiler, gas | 2 | 285000 | 2018 | 12 | 8659 | Owner | Owner | 0.69 |
| BCC-0257 | Geneva Terrace | San Francisco | San Francisco | Bay Area | 42 | 1984 | In-unit tank, gas | 42 | 36000 | 2018 | 10 | 4203 | Resident | Resident | 0.69 |
| BCC-0261 | Grand Lake Apts | Oakland | Alameda | Bay Area | 26 | 1962 | In-unit tank, gas | 26 | 36000 | 2012 | 12 | 3077 | Owner | Resident | 0.83 |
| BCC-0272 | Guadalupe Court | San Jose | Santa Clara | Bay Area | 58 | 1993 | In-unit tank, gas | 58 | 36000 | 2019 | 12 | 8188 | Resident | Resident | 0.65 |
| BCC-0276 | Harbor Light Senior | Richmond | Contra Costa | Bay Area | 88 | 1982 | Central boiler, gas | 2 | 399000 | 2010 | 12 | 8931 | Owner | Owner | 0.68 |
| BCC-0281 | Hayes Street Homes | San Francisco | San Francisco | Bay Area | 24 | 1976 | In-unit tank, gas | 24 | 38000 | 2014 | 12 | 3198 | Resident | Resident | 0.71 |
| BCC-0285 | Iron Horse Place | Pittsburg | Contra Costa | Bay Area | 66 | 1997 | In-unit tank, gas | 66 | 30000 | 2017 | 12 | 8404 | Resident | Resident | 0.77 |
| BCC-0290 | Islais Creek Apts | San Francisco | San Francisco | Bay Area | 110 | 2000 | Central boiler, gas | 2 | 750000 | 2012 | 12 | 15575 | Owner | Owner | 0.89 |
| BCC-0293 | Larkspur Landing Homes | Larkspur | Marin | Bay Area | 28 | 1985 | In-unit tank, gas | 28 | 36000 | 2020 | 12 | 3667 | Resident | Resident | 0.64 |
| BCC-0297 | Laurel Grove | Santa Rosa | Sonoma | Bay Area | 50 | 1989 | In-unit tank, gas | 50 | 34000 | 2018 | 12 | 6547 | Resident | Resident | 0.75 |
| BCC-0302 | Marina Vista | Martinez | Contra Costa | Bay Area | 34 | 1980 | In-unit tank, gas | 34 | 38000 | 2009 | 12 | 4512 | Owner | Resident | 0.68 |
| BCC-0308 | Mission Creek Residence | San Francisco | San Francisco | Bay Area | 118 | 2007 | Central heat pump | 4 |   | 2024 |   |   | No gas | Owner | 0.81 |
| BCC-0316 | Monte Vista Gardens | Sacramento | Sacramento | Sacramento Metro | 90 | 1991 | Central boiler, gas | 2 | 500000 | 2012 | 12 | 10465 | Owner | Owner | 0.77 |
| BCC-0327 | Napa Creek Homes | Napa | Napa | Bay Area | 30 | 1992 | In-unit tank, gas | 30 | 36000 | 2016 | 12 | 3874 | Resident | Resident | 0.84 |
| BCC-0335 | Natividad Commons | Salinas | Monterey | Monterey Bay | 64 | 1994 | In-unit tank, gas | 64 | 36000 | 2015 | 12 | 7219 | Resident | Resident | 0.69 |
| BCC-0337 | Nystrom Village Annex | Richmond | Contra Costa | Bay Area | 40 | 1969 | In-unit tank, gas | 40 | 34000 | 2013 | 12 | 5554 | Owner | Resident | 0.64 |
| BCC-0346 | Ocean Avenue Apts | San Francisco | San Francisco | Bay Area | 62 | 2010 | Central boiler, gas | 2 | 399000 | 2010 | 12 | 8576 | Owner | Owner | 0.79 |
| BCC-0356 | Pacific Heron | Daly City | San Mateo | Bay Area | 56 | 1988 | Central boiler, gas | 2 | 285000 | 2008 | 12 | 6947 | Owner | Owner | 0.83 |
| BCC-0367 | Pajaro Street Homes | Salinas | Monterey | Monterey Bay | 42 | 1986 | In-unit tank, gas | 42 | 30000 | 2012 | 12 | 4791 | Resident | Resident | 0.63 |
| BCC-0378 | Pickleweed Court | San Rafael | Marin | Bay Area | 32 | 1977 | In-unit tank, gas | 32 | 36000 | 2011 | 12 | 3394 | Resident | Resident | 0.83 |
| BCC-0380 | Poplar Grove | Vacaville | Solano | Yolo-Solano | 54 | 1996 | In-unit tank, gas | 54 | 30000 | 2017 | 12 | 5881 | Resident | Resident | 0.79 |
| BCC-0388 | Regent Street Homes | Berkeley | Alameda | Bay Area | 22 | 1970 | In-unit tank, gas | 22 | 34000 | 2015 | 12 | 2463 | Owner | Resident | 0.62 |
| BCC-0394 | Rengstorff Place | Mountain View | Santa Clara | Bay Area | 82 | 2001 | Central boiler, gas | 2 | 500000 | 2015 | 12 | 10921 | Owner | Owner | 0.66 |
| BCC-0396 | River Oaks Family | Sacramento | Sacramento | Sacramento Metro | 80 | 1985 | In-unit tank, gas | 80 | 40000 | 2014 | 12 | 10186 | Resident | Resident | 0.85 |
| BCC-0402 | San Pablo Corners | Berkeley | Alameda | Bay Area | 44 | 2009 | Central boiler, gas | 2 | 199000 | 2009 | 12 | 6054 | Owner | Owner | 0.88 |
| BCC-0409 | Seven Trees Village | San Jose | Santa Clara | Bay Area | 62 | 1982 | In-unit tank, gas | 62 | 34000 | 2013 | 12 | 6659 | Resident | Resident | 0.63 |
| BCC-0418 | Shoreline Senior | Alameda | Alameda | Bay Area | 76 | 1984 | Central boiler, gas | 2 | 500000 | 2007 | 12 | 8106 | Owner | Owner | 0.67 |
| BCC-0423 | South Van Ness Studios | San Francisco | San Francisco | Bay Area | 60 | 2021 | In-unit tank, electric | 60 |   | 2021 |   |   | No gas | Resident | 0.77 |
| BCC-0434 | Sunnydale Annex | San Francisco | San Francisco | Bay Area | 48 | 1965 | Central boiler, gas | 2 | 199000 | 2006 | 12 | 6901 | Owner | Owner | 0.71 |
| BCC-0436 | Tamien Station Homes | San Jose | Santa Clara | Bay Area | 104 | 2005 | Central boiler, gas | 2 | 750000 | 2019 | 12 | 14951 | Owner | Owner | 0.64 |
| BCC-0444 | Third Street Lofts | San Francisco | San Francisco | Bay Area | 68 | 2003 | Central boiler, gas | 2 | 399000 | 2013 | 11 | 7363 | Owner | Owner | 0.78 |
| BCC-0454 | Valley Oak | Stockton | San Joaquin | San Joaquin Valley | 100 | 1999 | Central boiler, gas | 2 | 750000 | 2011 | 12 | 12003 | Owner | Owner | 0.71 |
| BCC-0462 | West Grand Homes | Oakland | Alameda | Bay Area | 38 | 1980 | In-unit tank, gas | 38 | 38000 | 2012 | 12 | 5060 | Resident | Resident | 0.73 |
| BCC-0466 | Westside Courts Annex | San Francisco | San Francisco | Bay Area | 54 | 1959 | Central boiler, gas | 2 | 285000 | 2004 | 12 | 6370 | Owner | Owner | 0.62 |

… (more columns in the original file)

**Sheet: Field notes**

| Field | What it means |
|---|---|
| Air district | The local air district the property sits in. Solano and Sonoma counties are split between districts; the column shows the right one for the address. |
| Hot water system | In-unit tank: one heater per apartment. Central boiler: shared plant with storage and recirculation. |
| Input rating, each | Nameplate input of one heater or boiler, not the plant total. |
| Year installed | Central plant: boiler nameplate year. In-unit tanks: the year of the last bulk change-out. One-off replacements since then are not tracked. |
| Months of data / gas metered | Therms are as metered over the months shown. Where the meter record is short of 12 months, scale to a full year before using it. |
| Hot water gas metered | Hot water only. Cooking, laundry and space heat have been taken out by the benchmarking contractor. |
| Gas account | Who pays the gas bill for hot water today. |
| Meter for new equipment | Whose electric meter a heat pump would be wired to. In-unit equipment goes on the apartment meter in every building we walked. |
| CARE share of households | Share of occupied apartments whose electric account is on the CARE discount, December 2025. |
| Electrical scope | Electrical work a heat pump needs. No upgrade: existing circuits will do. Panel: new circuits and panel work. Service: the building service has to be upsized (includes any panel work). |

## rates\_and\_grid\_emissions.xlsx

[Open the file](inputs/rates_and_grid_emissions.xlsx) · Excel workbook, 7 KB

**Sheet: Electric rates**

| Electric planning rates, 2027, in 2026 dollars per kWh |   |   |   |   |   |
|---|---|---|---|---|---|
| Full rates before any CARE discount. Energy charges only: the fixed monthly charge is paid either way and does not change. |   |   |   |   |   |
| Period | Hours | Resident time-of-use (\$/kWh) | Share of in-unit heat pump use | Owner common-area (\$/kWh) | Share of central heat pump use |
| Summer peak (Jun-Sep) | 4-9 pm | 0.462 | 0.084 | 0.478 | 0.061 |
| Summer off-peak | All other | 0.358 | 0.224 | 0.371 | 0.239 |
| Winter peak (Oct-May) | 4-9 pm | 0.371 | 0.196 | 0.392 | 0.138 |
| Winter off-peak | All other | 0.339 | 0.496 | 0.348 | 0.562 |
| Total |   |   | 1 |   | 1 |
| Use shares: in-unit from the 2024 submetering at two Oakland properties; central from the storage schedule on the Mission Creek conversion. |   |   |   |   |   |

**Sheet: Gas rates**

| Gas planning rates, 2027, in 2026 dollars per therm |   |   |
|---|---|---|
| Account | Rate (\$/therm) | Notes |
| Resident account | 2.56 | Average of baseline and above-baseline use, with public purpose surcharge |
| Owner account (master-metered or central) | 2.31 | Same basis |
| CARE discount on the resident's bill |   |   |
| Fuel | Discount |   |
| Electricity | 0.35 |   |
| Gas | 0.2 |   |
| CARE applies to the household's own accounts. An owner account gets no discount. |   |   |

**Sheet: Grid emissions**

| Grid emissions, long-run marginal, kg CO2e per kWh |   |
|---|---|
| Planning series adopted by the policy team, January 2026. Weighted to water heater hours. Same series for in-unit and central. |   |
| Year | kg CO2e per kWh |
| 2027 | 0.208 |
| 2028 | 0.201 |
| 2029 | 0.193 |
| 2030 | 0.184 |
| 2031 | 0.174 |
| 2032 | 0.165 |
| 2033 | 0.156 |
| 2034 | 0.147 |
| 2035 | 0.138 |
| 2036 | 0.129 |
| 2037 | 0.121 |
| 2038 | 0.113 |
| 2039 | 0.105 |
| 2040 | 0.098 |
| 2041 | 0.091 |

## water\_heater\_job\_costs.xlsx

[Open the file](inputs/water_heater_job_costs.xlsx) · Excel workbook, 9 KB

**Sheet: Completed jobs**

| Water heater jobs closed out on Bayline-financed properties, 2021 to 2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Construction Lending, D. Gardner. Final contract amounts in dollars of the year completed. Updated 2 Feb 2026. |   |   |   |   |   |   |   |   |   |   |
| Job no. | Year completed | Borrower | System | Work | Apartments served | Contract, equipment and labor (\$) | Contract, electrical (\$) | Electrical scope | Use in medians | Notes |
| CL21-03 | 2021 | Solano Affordable Homes | Central | Gas replacement | 105 | 217100 | 0 | n/a | Y |   |
| CL21-07 | 2021 | Contra Costa Interfaith Homes | Central | Gas replacement | 55 | 111200 | 0 | n/a | Y |   |
| CL21-11 | 2021 | Santa Clara Valley Housing Partners | In-unit | Heat pump | 43 | 239800 | 76500 | Panel | Y |   |
| CL21-12 | 2021 | Eastshore Housing | Central | Gas replacement | 102 | 191200 | 0 | n/a | Y |   |
| CL21-17 | 2021 | Solano Affordable Homes | Central | Heat pump | 116 | 921500 | 121000 | Panel | Y |   |
| CL22-04 | 2022 | Marin Workforce Housing | In-unit | Gas replacement | 62 | 158200 | 0 | n/a | Y |   |
| CL22-08 | 2022 | Contra Costa Interfaith Homes | Central | Heat pump | 68 | 453100 | 66900 | Panel | Y |   |
| CL22-09 | 2022 | Solano Affordable Homes | Central | Heat pump | 99 | 720400 | 284400 | Service | Y |   |
| CL22-14 | 2022 | Eastshore Housing | Central | Gas replacement | 110 | 210900 | 0 | n/a | Y |   |
| CL23-05 | 2023 | Santa Clara Valley Housing Partners | In-unit | Gas replacement | 56 | 316700 | 0 | n/a | N | Includes full domestic repipe; contractor could not split it out |
| CL23-08 | 2023 | Contra Costa Interfaith Homes | In-unit | Gas replacement | 31 | 88900 | 0 | n/a | Y |   |
| CL23-11 | 2023 | Peninsula Family Housing | Central | Gas replacement | 88 | 177000 | 0 | n/a | Y |   |
| CL23-14 | 2023 | Mission Neighborhood Homes | Central | Heat pump | 47 | 381700 | 49300 | Panel | Y |   |
| CL23-17 | 2023 | Contra Costa Interfaith Homes | In-unit | Gas replacement | 57 | 154700 | 0 | n/a | Y |   |
| CL23-20 | 2023 | Santa Clara Valley Housing Partners | In-unit | Heat pump | 30 | 189700 | 129200 | Service | Y |   |
| CL23-22 | 2023 | Santa Clara Valley Housing Partners | In-unit | Heat pump | 45 | 263400 | 193700 | Service | Y |   |
| CL23-24 | 2023 | Eastshore Housing | In-unit | Heat pump | 52 | 289400 | 0 | No upgrade | Y |   |
| CL23-29 | 2023 | Santa Clara Valley Housing Partners | In-unit | Gas replacement | 47 | 134300 | 0 | n/a | Y |   |
| CL23-31 | 2023 | Solano Affordable Homes | In-unit | Heat pump | 47 | 340600 | 76900 | Panel | Y |   |
| CL24-03 | 2024 | Mission Neighborhood Homes | In-unit | Heat pump | 30 | 211600 | 41000 | Panel | Y |   |
| CL24-07 | 2024 | Peninsula Family Housing | Central | Heat pump | 43 | 348600 | 132000 | Service | Y |   |
| CL24-09 | 2024 | Mission Neighborhood Homes | In-unit | Gas replacement | 25 | 56400 | 0 | n/a | Y |   |
| CL24-12 | 2024 | Tenderloin Community Homes | Central | Heat pump | 90 | 824100 | 90600 | Panel | Y |   |
| CL24-17 | 2024 | Marin Workforce Housing | Central | Heat pump | 106 | 867200 | 0 | No upgrade | Y |   |
| CL24-19 | 2024 | Marin Workforce Housing | Central | Gas replacement | 75 | 171000 | 0 | n/a | Y |   |
| CL24-22 | 2024 | Marin Workforce Housing | In-unit | Heat pump | 44 | 246100 | 169900 | Service | Y |   |
| CL24-24 | 2024 | Solano Affordable Homes | Central | Heat pump | 109 | 397100 | 131700 | Panel | N | Pilot with manufacturer-donated equipment |
| CL24-29 | 2024 | Contra Costa Interfaith Homes | In-unit | Heat pump | 39 | 288200 | 0 | No upgrade | Y |   |
| CL24-31 | 2024 | Eastshore Housing | Central | Heat pump | 92 | 735900 | 0 | No upgrade | Y |   |
| CL24-33 | 2024 | Mission Neighborhood Homes | Central | Heat pump | 45 | 381700 | 109700 | Service | Y |   |
| CL24-38 | 2024 | Santa Clara Valley Housing Partners | In-unit | Gas replacement | 33 | 97400 | 0 | n/a | Y |   |
| CL24-41 | 2024 | Tenderloin Community Homes | Central | Heat pump | 44 | 424500 | 134500 | Service | Y |   |
| CL25-04 | 2025 | Contra Costa Interfaith Homes | In-unit | Heat pump | 30 | 199800 | 50200 | Panel | Y |   |
| CL25-07 | 2025 | Contra Costa Interfaith Homes | Central | Gas replacement | 107 | 295800 | 0 | n/a | Y |   |
| CL25-10 | 2025 | Mission Neighborhood Homes | In-unit | Gas replacement | 60 | 176700 | 0 | n/a | Y |   |
| CL25-12 | 2025 | Solano Affordable Homes | In-unit | Gas replacement | 69 | 196800 | 0 | n/a | Y |   |
| CL25-17 | 2025 | Tenderloin Community Homes | In-unit | Heat pump | 63 | 462900 | 0 | No upgrade | Y |   |
| CL25-18 | 2025 | Solano Affordable Homes | In-unit | Heat pump | 31 | 198000 | 0 | No upgrade | Y |   |
| CL25-23 | 2025 | Marin Workforce Housing | In-unit | Heat pump | 28 | 201200 | 55000 | Panel | Y |   |

**Sheet: Cost index**

| Construction cost index used by Construction Lending (2021 = 100) |   |
|---|---|
| Year | Index |
| 2021 | 100 |
| 2022 | 109.8 |
| 2023 | 115.1 |
| 2024 | 118.6 |
| 2025 | 122 |
| 2026 | 125.1 |
| 2026 is the January 2026 value. |   |
