# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EB-100\_Energy\_Balance\_Basis\_rev4.docx

[Open the file](inputs/EB-100_Energy_Balance_Basis_rev4.docx) · Word document, 38 KB

#### EB-100 Mill energy balance: basis and conventions

Fall Creek Paperboard Company, Indianapolis Mill  
Rev 4, 6 December 2024. Prepared: B. Kelley. Approved: N. Singh, Energy & Utilities.

##### 1. Boundary

The balance covers the board mill and the attached carton plant at the Indianapolis site, for a calendar year, by month. Energy in is natural gas at the city gate meter, No. 2 fuel oil burned from tank T-12, and electricity bought on both utility accounts. Energy is counted at the site fence. Nothing is added for generation losses at the utility. Electricity from TG-1 is made from boiler fuel, so it is an internal flow and not energy in. Propane for lift trucks and diesel for yard tractors are left out (under 0.1% of site energy).

##### 2. Energy areas

| **Area**                 | **What it takes in**                                   | **Basis for MMBtu/ton** |
|--------------------------|--------------------------------------------------------|-------------------------|
| Stock preparation        | Pulpers, cleaning, dispersers, refiners, both lines    | BM1 + BM2 net tons      |
| Board Machine 1 (BM1)    | Wet end to reel, MG cylinder and hood. Not the coater. | BM1 net tons            |
| Board Machine 2 (BM2)    | Wet end to reel                                        | BM2 net tons            |
| Coating                  | Coater, coater dryers, coating kitchen                 | BM1 net tons            |
| Finishing & carton plant | Rewinders, sheeters, presses, die cutters, gluers      | Carton plant net tons   |
| Water & effluent         | Process water intake, effluent treatment               | BM1 + BM2 net tons      |
| Buildings & warehouse    | Space heat, HVAC, lighting                             | BM1 + BM2 net tons      |
| Powerhouse auxiliaries   | Electricity for fans, feedwater pumps, water treatment | BM1 + BM2 net tons      |

Each meter’s area is in the meter list. The site figure is total energy in over BM1 + BM2 net tons.

##### 3. Factors

All energy is in MMBtu, gross (HHV). Electricity is 3,412 Btu/kWh. No. 2 oil is 138,500 Btu/gal. For gas, use the heat content on that month’s utility bill for every gas sub-meter.

##### 4. Steam

| **Stream**                               | **Condition**                                        | **Btu/lb** |
|------------------------------------------|------------------------------------------------------|------------|
| Boiler steam (HP header)                 | 600 psig, 700 °F                                     | 1,351      |
| LP header steam                          | 60 psig, TG-1 exhaust and PRV-1 after desuperheating | 1,217      |
| Boiler feedwater and desuperheater spray | 240 °F, leaving deaerator                            | 210        |
| Condensate returned                      | 200 °F                                               | 168        |
| Make-up water                            | 60 °F                                                | 28         |

Heat in LP steam and condensate is counted above make-up water (28 Btu/lb). An area’s steam use is net: heat in the LP steam it takes, less heat in the condensate it sends back. Deaerator steam goes back to the boilers in the feedwater. It is internal to the powerhouse and is not charged to any area.

##### 5. Compressed air

The compressors (EM-11) are charged to areas by the leak and demand survey of October 2023. Compressor electricity gets its own column so it is not mixed with each area’s own meters.

| **Stock prep** | **BM1** | **BM2** | **Coating** | **Finishing & carton** | **Water & effluent** | **Buildings** |
|----------------|---------|---------|-------------|------------------------|----------------------|---------------|
| 10%            | 28%     | 20%     | 6%          | 26%                    | 7%                   | 3%            |

##### 6. Losses and unaccounted

- Powerhouse losses are by difference: boiler fuel, less TG-1 generation, less net heat sent to the areas, less unaccounted steam. They hold stack and shell losses, blowdown (not metered) and turbine-generator losses.

- Unaccounted steam is TG-1 exhaust plus PRV-1 steam plus spray water, less all metered users of the 60 psig header including the deaerator. It is valued the same way as steam to an area, with no condensate.

- Unaccounted electricity is both utility accounts plus TG-1, less the sub-meters. Unaccounted gas is the city gate meter less the sub-meters.

- Normal ranges: steam 2 to 4% of header flow, electricity 1.5 to 3.5% of site electricity, gas under 1.5% of purchases. Show all three. Do not spread them over the areas.

##### 7. Bad meter months

Where the export is flagged BAD, use the average of the month before and the month after, per basis ton for that area (section 2), times the tons for the missing month. Mark the filled value in the workbook.

##### 8. Key figures

Boiler efficiency is heat added to the steam leaving the boilers (feedwater to HP steam) over boiler fuel, HHV, with no credit for blowdown. Condensate return is total metered condensate over boiler steam, by weight.

## Energy\_Balance\_2024\_Issued.xlsx

[Open the file](inputs/Energy_Balance_2024_Issued.xlsx) · Excel workbook, 8 KB

**Sheet: 2024 balance**

| Indianapolis Mill energy balance - calendar 2024 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Issued 24 Jan 2025, B. Kelley. Values only. MMBtu, HHV, per EB-100 rev 4. |   |   |   |   |   |   |   |   |   |
| Energy area | Electricity | Compressed air | Steam, net | Direct gas | Total | % of energy in | Basis tons | Tons | MMBtu/ton |
| Stock preparation | 174393 | 3933 | 102911 | 0 | 281237 | 0.0833 | BM1 + BM2 net | 325522 | 0.864 |
| Board Machine 1 | 146628 | 11012 | 1099097 | 111996 | 1368733 | 0.4056 | BM1 net | 218315 | 6.27 |
| Board Machine 2 | 71694 | 7866 | 609598 | 0 | 689159 | 0.2042 | BM2 net | 107207 | 6.428 |
| Coating | 18533 | 2360 | 14479 | 77257 | 112628 | 0.0334 | BM1 net | 218315 | 0.516 |
| Finishing &amp; carton plant | 41024 | 10226 | 0 | 43025 | 94275 | 0.0279 | Carton plant net | 42026 | 2.243 |
| Water &amp; effluent | 45780 | 2753 | 0 | 0 | 48533 | 0.0144 | BM1 + BM2 net | 325522 | 0.149 |
| Buildings &amp; warehouse | 20713 | 1180 | 81420 | 0 | 103313 | 0.0306 | BM1 + BM2 net | 325522 | 0.317 |
| Powerhouse auxiliaries | 34911 | 0 | 0 | 0 | 34911 | 0.0103 | BM1 + BM2 net | 325522 | 0.107 |
| Total to areas | 553677 | 39329 | 1907505 | 232278 | 2732789 | 0.8098 | BM1 + BM2 net | 325522 | 8.395 |
| Powerhouse losses |   |   |   |   | 535267 | 0.1586 |   |   |   |
| Unaccounted steam (60 psig header) |   |   |   |   | 66751 | 0.0198 |   |   |   |
| Unaccounted electricity |   |   |   |   | 14608 | 0.0043 |   |   |   |
| Unaccounted gas |   |   |   |   | 25082 | 0.0074 |   |   |   |
| Total energy |   |   |   |   | 3374496 | 1 | BM1 + BM2 net | 325522 | 10.366 |
| Energy in | MMBtu | % of energy in |   |   |   |   |   |   |   |
| Natural gas | 3002403 | 0.8897 |   |   |   |   |   |   |   |
| No. 2 fuel oil | 1988 | 0.0006 |   |   |   |   |   |   |   |
| Purchased electricity | 370105 | 0.1097 |   |   |   |   |   |   |   |
| Total | 3374496 | 1 |   |   |   |   |   |   |   |
| Key figures | Value | Unit |   |   |   |   |   |   |   |
| Boiler efficiency, HHV | 0.8151 | of boiler fuel |   |   |   |   |   |   |   |
| Boiler steam | 1,962,503.60 | klb |   |   |   |   |   |   |   |
| TG-1 generation | 69609.9 | MWh |   |   |   |   |   |   |   |
| Purchased electricity | 108472 | MWh |   |   |   |   |   |   |   |
| TG-1 share of site electricity | 0.3909 |   |   |   |   |   |   |   |   |
| Condensate return | 0.6623 | of boiler steam |   |   |   |   |   |   |   |
| 60 psig header unaccounted | 0.0285 | of steam to header |   |   |   |   |   |   |   |
| BM1 dryer steam | 4.675 | klb/net ton |   |   |   |   |   |   |   |
| BM2 dryer steam | 5.2578 | klb/net ton |   |   |   |   |   |   |   |
| MG hood gas | 0.513 | MMBtu/BM1 net ton |   |   |   |   |   |   |   |
| Site electricity | 547.064 | kWh/net ton |   |   |   |   |   |   |   |

**Sheet: 2024 notes**

- 2024 notes
- Both machines had a normal year. BM1 annual outage 11-18 May, BM2 annual outage 10-14 Jun.
- TG-1 down 4 days in October for a governor repair, steam through PRV-1.
- One gas curtailment, 16 Jan, part of one day on oil.
- Winter was mild: 4,381 heating degree days.
- No bad meter months.

## Meter\_Export\_2025.csv

[Open the file](inputs/Meter_Export_2025.csv) · CSV table, 29 KB

| Tag | Description | PeriodStart | PeriodEnd | Total | Units | Quality |
|---|---|---|---|---|---|---|
| GM-01 | Boiler 1 natural gas | 2025-01-01 | 2025-01-31 | 141155 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-02-01 | 2025-02-28 | 120752 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-03-01 | 2025-03-31 | 125471 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-04-01 | 2025-04-30 | 114336 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-05-01 | 2025-05-31 | 99744 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-06-01 | 2025-06-30 | 109785 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-07-01 | 2025-07-31 | 111159 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-08-01 | 2025-08-31 | 114421 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-09-01 | 2025-09-30 | 120660 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-10-01 | 2025-10-31 | 119282 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-11-01 | 2025-11-30 | 126878 | Mcf | GOOD |
| GM-01 | Boiler 1 natural gas | 2025-12-01 | 2025-12-31 | 123828 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-01-01 | 2025-01-31 | 111240 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-02-01 | 2025-02-28 | 106355 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-03-01 | 2025-03-31 | 109951 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-04-01 | 2025-04-30 | 99708 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-05-01 | 2025-05-31 | 87498 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-06-01 | 2025-06-30 | 93452 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-07-01 | 2025-07-31 | 99819 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-08-01 | 2025-08-31 | 108417 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-09-01 | 2025-09-30 | 104778 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-10-01 | 2025-10-31 | 108234 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-11-01 | 2025-11-30 | 115539 | Mcf | GOOD |
| GM-02 | Boiler 2 natural gas | 2025-12-01 | 2025-12-31 | 113664 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-01-01 | 2025-01-31 | 6456 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-02-01 | 2025-02-28 | 5984 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-03-01 | 2025-03-31 | 6478 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-04-01 | 2025-04-30 | 6191 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-05-01 | 2025-05-31 | 4926 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-06-01 | 2025-06-30 | 6160 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-07-01 | 2025-07-31 | 6097 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-08-01 | 2025-08-31 | 6462 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-09-01 | 2025-09-30 | 6244 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-10-01 | 2025-10-31 | 6793 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-11-01 | 2025-11-30 | 6269 | Mcf | GOOD |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | 2025-12-01 | 2025-12-31 | 6092 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-01-01 | 2025-01-31 | 10864 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-02-01 | 2025-02-28 | 8088 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-03-01 | 2025-03-31 | 5282 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-04-01 | 2025-04-30 | 3518 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-05-01 | 2025-05-31 | 1500 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-06-01 | 2025-06-30 | 356 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-07-01 | 2025-07-31 | 236 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-08-01 | 2025-08-31 | 298 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-09-01 | 2025-09-30 | 765 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-10-01 | 2025-10-31 | 2743 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-11-01 | 2025-11-30 | 6174 | Mcf | GOOD |
| GM-04 | Carton plant make-up air units 1-6 | 2025-12-01 | 2025-12-31 | 9871 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-01-01 | 2025-01-31 | 9363 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-02-01 | 2025-02-28 | 8766 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-03-01 | 2025-03-31 | 9196 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-04-01 | 2025-04-30 | 9355 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-05-01 | 2025-05-31 | 7071 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-06-01 | 2025-06-30 | 8142 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-07-01 | 2025-07-31 | 8140 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-08-01 | 2025-08-31 | 8369 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-09-01 | 2025-09-30 | 8108 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-10-01 | 2025-10-31 | 8663 | Mcf | GOOD |
| GM-05 | BM1 MG cylinder hood burners | 2025-11-01 | 2025-11-30 | 8276 | Mcf | GOOD |

… (337 more rows in the original file)

## Meter\_List\_rev7.xlsx

[Open the file](inputs/Meter_List_rev7.xlsx) · Excel workbook, 8 KB

**Sheet: Meters**

| Fall Creek Paperboard Company - Indianapolis Mill |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Energy meter list, rev 7, 8 Jan 2026. Owner: A. Montgomery, E&amp;I Reliability. Drawing SK-2107. |   |   |   |   |   |   |   |   |
| Tag | Service | Meter type | Export units | Energy area | Fed from | Status | Last cal. check | Notes |
| GM-01 | Boiler 1 natural gas | Turbine, P/T corrected | Mcf | Powerhouse | Utility gas main | Active | 2025-10-15 |   |
| GM-02 | Boiler 2 natural gas | Turbine, P/T corrected | Mcf | Powerhouse | Utility gas main | Active | 2025-03-25 | Gas only. Fuel oil to Boiler 2 is by tank dip. |
| GM-03 | Coater dryers (2 gas IR banks, 3 air flotation dryers) | Coriolis | Mcf | Coating | Utility gas main | Active | 2025-04-21 |   |
| GM-04 | Carton plant make-up air units 1-6 | Rotary, P/T corrected | Mcf | Finishing &amp; carton plant | Utility gas main | Active | 2025-05-07 |   |
| GM-05 | BM1 MG cylinder hood burners | Coriolis | Mcf | Board Machine 1 | Utility gas main | Active | 2025-04-21 | Hood seals and burner tiles replaced May 2025 outage |
| FT-101 | Boiler 1 steam out, 600 psig | Flow nozzle, P/T comp. | klb | Powerhouse | - | Active | 2025-10-10 |   |
| FT-102 | Boiler 2 steam out, 600 psig | Flow nozzle, P/T comp. | klb | Powerhouse | - | Active | 2025-10-31 |   |
| FT-110 | TG-1 throttle steam | Flow nozzle, P/T comp. | klb | Powerhouse | HP header | Active | 2025-08-12 | Backpressure set, all exhaust to 60 psig header |
| FT-111 | PRV-1 letdown steam, 600 to 60 psig | Orifice, P/T comp. | klb | Powerhouse | HP header | Active | 2025-03-13 | Upstream of PRV |
| FT-112 | PRV-1 desuperheater spray water | Magnetic | klb | Powerhouse | Feedwater | Active | 2025-03-28 | Joins letdown steam ahead of 60 psig header |
| FT-201 | BM1 dryer section steam | Vortex | klb | Board Machine 1 | LP header | Active | 2025-06-03 |   |
| FT-202 | BM2 dryer section steam | Vortex | klb | Board Machine 2 | LP header | Active | 2025-07-01 |   |
| FT-203 | Stock prep steam (dispersers, pulper heating) | Vortex | klb | Stock preparation | LP header | Active | 2025-07-01 | Direct injection, no condensate. Transmitter failed 3 Jun 2025, replaced 1 Jul. |
| FT-204 | Coating kitchen steam (starch jet cooker) | Vortex | klb | Coating | LP header | Active | 2025-07-14 | Direct injection, no condensate |
| FT-205 | Building heat steam | Vortex | klb | Buildings &amp; warehouse | LP header | Active | 2025-05-15 | Includes board warehouse and mill offices |
| FT-206 | Deaerator steam | Orifice | klb | Powerhouse | LP header | Active | 2025-04-15 |   |
| FT-301 | BM1 condensate return | Magnetic | klb | Board Machine 1 | - | Active | 2025-09-11 |   |
| FT-302 | BM2 condensate return | Magnetic | klb | Board Machine 2 | - | Active | 2025-09-23 | Downstream of receiver. Reads only what is pumped back. |
| FT-303 | Building heat condensate return | Magnetic | klb | Buildings &amp; warehouse | - | Active | 2025-03-11 |   |
| EM-01 | Stock prep line 1 (BM1 furnish) | Power meter | kWh | Stock preparation | Bus A | Active | 2025-04-02 |   |
| EM-02 | Stock prep line 2 (BM2 furnish) | Power meter | kWh | Stock preparation | Bus B | Active | 2025-07-04 |   |
| EM-03 | BM1 substation main | Power meter | MWh | Board Machine 1 | Bus A | Active | 2025-06-19 | Feeds BM1 wet end, drives, dryer fans and BM1 vacuum MCC |
| EM-04 | BM1 vacuum pumps MCC | Power meter | MWh | Board Machine 1 | EM-03 | Active | 2025-11-05 | Sub-meter of EM-03 |
| EM-05 | BM2 drives and wet end | Power meter | MWh | Board Machine 2 | Bus B | Active | 2025-07-24 |   |
| EM-06 | BM2 vacuum pumps MCC | Power meter | MWh | Board Machine 2 | Bus B | Active | 2025-06-27 | Own feeder from Bus B, not through EM-05 |
| EM-07 | Coater and coating kitchen | Power meter | kWh | Coating | Bus A | Active | 2025-06-30 |   |
| EM-08 | Rewinders and sheeters | Power meter | kWh | Finishing &amp; carton plant | Bus A | Active | 2025-09-04 |   |
| EM-09 | Carton plant main | Power meter | kWh | Finishing &amp; carton plant | Bus B | Active | 2025-08-13 | Presses, die cutters, gluers, lighting |
| EM-10 | Powerhouse auxiliaries | Power meter | kWh | Powerhouse auxiliaries | Bus A | Active | 2025-04-18 | Fans, feedwater pumps, water treatment |
| EM-11 | Air compressors C-1 to C-5 | Power meter | kWh | Split, see EB-100 section 5 | Bus A | Active | 2025-09-24 |   |
| EM-12 | Process water and effluent treatment | Power meter | kWh | Water &amp; effluent | Bus B | Active | 2025-09-29 | Gateway down for most of Sep 2025 |
| EM-13 | Building HVAC, lighting, warehouse | Power meter | kWh | Buildings &amp; warehouse | Bus B | Active | 2025-11-24 |   |
| EM-20 | TG-1 generator output | Revenue-grade meter | MWh | Powerhouse | - | Active | 2025-10-08 | Generator terminals, feeds Bus A. No export to utility. |
| FT-113 | PRV-2 letdown steam | Orifice | klb | Powerhouse | HP header | Retired 2019 |   | PRV-2 blanked off |
| EM-14 | No. 3 pulper (old wastepaper shed) | Power meter | kWh | Stock preparation | Bus B | Retired 2021 |   | Pulper removed |

## Production\_and\_Log\_2025.xlsx

[Open the file](inputs/Production_and_Log_2025.xlsx) · Excel workbook, 9 KB

**Sheet: Production**

| Indianapolis Mill - 2025 production, short tons |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: production accounting month-end close. Net tons = off the winder, good board. J. Jacobs, 9 Jan 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | BM1 run days | BM1 reel tons | BM1 16-18 pt CRB | BM1 20-22 pt CRB | BM1 24-28 pt CRB | BM1 net tons | BM2 run days | BM2 reel tons | BM2 tube &amp; core | BM2 chipboard | BM2 partition | BM2 net tons | Carton plant net tons |
| Jan | 29.8 | 20616 | 6994 | 7121 | 5136 | 19251 | 29.5 | 9683 | 4880 | 2534 | 1799 | 9213 | 3590 |
| Feb | 27.2 | 18752 | 6568 | 6625 | 4255 | 17448 | 27 | 8789 | 4202 | 2441 | 1741 | 8384 | 3293 |
| Mar | 29.4 | 20294 | 6684 | 7170 | 5064 | 18918 | 29.6 | 9648 | 5079 | 2617 | 1462 | 9158 | 3594 |
| Apr | 28.9 | 19981 | 6702 | 6811 | 5164 | 18677 | 28.4 | 9122 | 4636 | 2670 | 1396 | 8702 | 3550 |
| May | 22.4 | 15326 | 5560 | 5779 | 3034 | 14373 | 29.8 | 9777 | 5048 | 2804 | 1417 | 9269 | 3576 |
| Jun | 29.1 | 19840 | 6635 | 6972 | 4880 | 18487 | 24.2 | 8007 | 3933 | 2233 | 1460 | 7626 | 3649 |
| Jul | 29.1 | 19833 | 6778 | 6783 | 5012 | 18573 | 29 | 9415 | 4690 | 2544 | 1673 | 8907 | 3659 |
| Aug | 29.7 | 20418 | 6472 | 7338 | 5219 | 19029 | 29.9 | 9966 | 4950 | 2800 | 1691 | 9441 | 3446 |
| Sep | 29 | 19946 | 7174 | 6919 | 4498 | 18591 | 28.1 | 9428 | 4546 | 2512 | 1877 | 8935 | 3584 |
| Oct | 29.5 | 20836 | 7064 | 7935 | 4504 | 19503 | 24.6 | 7984 | 3873 | 2187 | 1570 | 7630 | 3544 |
| Nov | 28.8 | 19992 | 7240 | 6817 | 4508 | 18565 | 28.7 | 9224 | 4674 | 2681 | 1427 | 8782 | 3530 |
| Dec | 26.9 | 19080 | 6028 | 7055 | 4625 | 17708 | 26.6 | 8668 | 4560 | 2390 | 1248 | 8198 | 3142 |
| 2025 | 339.8 | 234914 | 79899 | 83325 | 55899 | 219123 | 335.4 | 109711 | 55071 | 30413 | 18761 | 104245 | 42157 |

**Sheet: Operating log**

| Operating log extract - events affecting steam, power, gas or production |   |   |   |   |
|---|---|---|---|---|
| From | To | Unit | Entry | By |
| 2025-01-09 | 2025-01-09 | BM1 | Wet end breaks, 5 h lost. Shower nozzle changed. | DT |
| 2025-01-20 | 2025-01-22 | Boiler 2 | Gas curtailment called by Wabash Valley Gas, cold weather. Boiler 2 on No. 2 oil, Boiler 1 stayed on gas at reduced nomination. | BS |
| 2025-02-11 | 2025-02-11 | BM2 | Dryer felt change, 9 h. | DT |
| 2025-03-04 | 2025-03-04 | BM1 | Scheduled wash-up and clothing day, 22 h. | DT |
| 2025-03-19 | 2025-03-19 | C-3 | Air compressor C-3 intercooler cleaned. C-5 covered. | BS |
| 2025-04-05 | 2025-04-13 | TG-1 | Annual turbine inspection, 9 days. All steam through PRV-1. Feed A import up. | BS |
| 2025-04-22 | 2025-04-22 | Boiler 2 | Oil burner test fire. | BS |
| 2025-05-17 | 2025-05-24 | BM1 | Annual outage, 8 days. MG hood seals and burner tiles replaced, hood rebalanced. Vacuum pump 2 rebuilt. Coater down with machine. | DT |
| 2025-06-03 | 2025-07-01 | FT-203 | Stock prep steam transmitter failed, no reading. New unit fitted 1 Jul. | AM |
| 2025-06-16 | 2025-06-20 | BM2 | Annual outage, 5 days. Forming section work. | DT |
| 2025-07-04 | 2025-07-05 | Mill | Holiday shut, both machines. | DT |
| 2025-07-23 | 2025-07-23 | Boiler 2 | Oil burner test fire. | BS |
| 2025-08-11 | 2025-11-19 | BM2 | Condensate receiver pump P-417 failed. BM2 condensate to sewer. Replacement pump had long lead time. Back to return line 19 Nov. | BS |
| 2025-09-02 | 2025-09-29 | EM-12 | Meter gateway down. No totals for the month. | AM |
| 2025-09-08 | open | BM2 | Third press opened after roll bearing failure. Running with two nips, sheet about 2 points wetter into the dryers. Spare roll due back from the grinder in February. | DT |
| 2025-09-16 | 2025-09-16 | BM1 | Scheduled wash-up and clothing day, 20 h. | DT |
| 2025-10-13 | 2025-10-17 | BM2 | No orders, machine down 5 days. | DT |
| 2025-10-21 | 2025-10-21 | Boiler 2 | Oil burner test fire. | BS |
| 2025-11-12 | 2025-11-12 | Boiler 1 | Forced draft fan bearing changed on line. Load moved to Boiler 2 for 14 h. | BS |
| 2025-12-24 | 2025-12-26 | Mill | Holiday shut, both machines. Boilers on low fire for building heat. | BS |

**Sheet: Degree days**

| Heating degree days, base 65 F, powerhouse roof weather station |   |   |
|---|---|---|
| Month | 2024 | 2025 |
| Jan | 1092 | 1196 |
| Feb | 694 | 902 |
| Mar | 512 | 561 |
| Apr | 268 | 352 |
| May | 62 | 141 |
| Jun | 6 | 11 |
| Jul | 0 | 0 |
| Aug | 5 | 4 |
| Sep | 38 | 58 |
| Oct | 236 | 281 |
| Nov | 547 | 655 |
| Dec | 921 | 1084 |
| Year | 4381 | 5245 |

## SK-2107\_Steam\_and\_Power\_Flow.pdf

[Open the file](inputs/SK-2107_Steam_and_Power_Flow.pdf) · PDF, 45 KB

```
A. GAS AND STEAM
Natural gas, city gate meter 20-5518 (utility)
No. 2 oil, T-12 (tank dips)
Labs, shops, small heaters (not metered)
HP HEADER 600 psig
to Bus A, 13.8 kV
spray, from feedwater
LP HEADER 60 psig
CONDENSATE RETURN, 200 °F
make-up water, 60 °F
feedwater, 240 °F
B. ELECTRICITY, 13.8 kV
BUS A
Feed A
acct 4410-0871 (utility meter)
Stock
prep 1
BM1
substation
BM1 vacuum
Coater,
kitchen
Rewinders,
sheeters
Powerhouse
aux.
Air
compressors
BUS B
Feed B
acct 4410-0872 (utility meter)
Stock
prep 2
BM2 drives,
wet end
BM2
vacuum
Carton
plant
Water,
effluent
Buildings
from TG-1
Fall Creek Paperboard Company, Indianapolis Mill
Steam, gas and power flow with meter locations
SK-2107   Rev 5   14 Aug 2024   Drawn AM   Checked BK   Not to scale
Circles are energy meters, tags per the meter list.
BOILER 1
600 psig, 700 °F
BOILER 2
600 psig, 700 °F
BM1 MG HOOD
COATER DRYERS
CARTON PLANT MAKE-UP AIR
TG-1
Backpressure
turbine
PRV-1 and
desuperheater
BM1 DRYERS
BM2 DRYERS
BUILDING HEAT
STOCK PREP
(direct injection)
COATING KITCHEN
(direct injection)
DEAERATOR
GM
01
FT
101
GM
02
FT
102
GM
05
GM
03
GM
04
FT
110
EM
20
FT
111
FT
112
FT
201
FT
301
FT
202
FT
302
FT
205
FT
303
FT
203
FT
204
FT
206
EM
01
EM
03
EM
04
EM
07
EM
08
EM
10
EM
11
EM
02
EM
05
EM
06
EM
09
EM
12
EM
13
```

## Utility\_Bills\_2025.xlsx

[Open the file](inputs/Utility_Bills_2025.xlsx) · Excel workbook, 10 KB

**Sheet: Electricity**

| Marion County Light &amp; Power - Rate HLF, 69 kV service |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Calendar-month billing. Account 4410-0871 = Feed A (Bus A), account 4410-0872 = Feed B (Bus B). |   |   |   |   |   |   |   |   |   |   |
| Invoice | Account | From | To | Energy kWh | Billed demand kW | Power factor | Energy charge \$ | Demand charge \$ | Riders \$ | Invoice total \$ |
| E-772104 | 4410-0871 | 2025-01-01 | 2025-01-31 | 3018434 | 4807 | 0.94 | 134924 | 85804.9 | 11470 | 232199 |
| E-772105 | 4410-0872 | 2025-01-01 | 2025-01-31 | 5719180 | 8841 | 0.964 | 255647 | 157812 | 21732.9 | 435192 |
| E-775056 | 4410-0871 | 2025-02-01 | 2025-02-28 | 2742159 | 4875 | 0.95 | 122575 | 87018.8 | 10420.2 | 220013 |
| E-775057 | 4410-0872 | 2025-02-01 | 2025-02-28 | 5180777 | 9164 | 0.931 | 231581 | 163577 | 19687 | 414845 |
| E-777985 | 4410-0871 | 2025-03-01 | 2025-03-31 | 3241856 | 5155 | 0.963 | 144911 | 92016.8 | 12319 | 249247 |
| E-777987 | 4410-0872 | 2025-03-01 | 2025-03-31 | 5693706 | 8880 | 0.952 | 254509 | 158508 | 21636.1 | 434653 |
| E-780937 | 4410-0871 | 2025-04-01 | 2025-04-30 | 5399110 | 13140 | 0.938 | 241340 | 234549 | 20516.6 | 496406 |
| E-780938 | 4410-0872 | 2025-04-01 | 2025-04-30 | 5445656 | 8947 | 0.954 | 243421 | 159704 | 20693.5 | 423818 |
| E-783852 | 4410-0871 | 2025-05-01 | 2025-05-31 | 2724399 | 4350 | 0.961 | 121781 | 77647.5 | 10352.7 | 209781 |
| E-783854 | 4410-0872 | 2025-05-01 | 2025-05-31 | 5632220 | 8744 | 0.96 | 251760 | 156080 | 21402.4 | 429243 |
| E-786852 | 4410-0871 | 2025-06-01 | 2025-06-30 | 3806579 | 6119 | 0.954 | 170154 | 109224 | 14465 | 293843 |
| E-786854 | 4410-0872 | 2025-06-01 | 2025-06-30 | 5165136 | 8562 | 0.94 | 230882 | 152832 | 19627.5 | 403341 |
| E-789917 | 4410-0871 | 2025-07-01 | 2025-07-31 | 3852838 | 6114 | 0.937 | 172222 | 109135 | 14640.8 | 295998 |
| E-789919 | 4410-0872 | 2025-07-01 | 2025-07-31 | 5801171 | 9037 | 0.956 | 259312 | 161310 | 22044.5 | 442667 |
| E-793096 | 4410-0871 | 2025-08-01 | 2025-08-31 | 3697488 | 5944 | 0.937 | 165278 | 106100 | 14050.5 | 285429 |
| E-793097 | 4410-0872 | 2025-08-01 | 2025-08-31 | 5907133 | 9198 | 0.964 | 264049 | 164184 | 22447.1 | 450680 |
| E-796383 | 4410-0871 | 2025-09-01 | 2025-09-30 | 3482033 | 5796 | 0.958 | 155647 | 103459 | 13231.7 | 272337 |
| E-796385 | 4410-0872 | 2025-09-01 | 2025-09-30 | 5596178 | 9245 | 0.932 | 250149 | 165023 | 21265.5 | 436438 |
| E-799371 | 4410-0871 | 2025-10-01 | 2025-10-31 | 3728204 | 5811 | 0.937 | 166651 | 103726 | 14167.2 | 284544 |
| E-799373 | 4410-0872 | 2025-10-01 | 2025-10-31 | 5138647 | 7987 | 0.94 | 229698 | 142568 | 19526.9 | 391792 |
| E-802381 | 4410-0871 | 2025-11-01 | 2025-11-30 | 3057786 | 5089 | 0.955 | 136683 | 90838.6 | 11619.6 | 239141 |
| E-802382 | 4410-0872 | 2025-11-01 | 2025-11-30 | 5440865 | 8771 | 0.949 | 243207 | 156562 | 20675.3 | 420444 |
| E-805536 | 4410-0871 | 2025-12-01 | 2025-12-31 | 2826918 | 4499 | 0.943 | 126363 | 80307.1 | 10742.3 | 217413 |
| E-805537 | 4410-0872 | 2025-12-01 | 2025-12-31 | 5281082 | 8401 | 0.953 | 236064 | 149958 | 20068.1 | 406090 |

**Sheet: Natural gas**

| Wabash Valley Gas - Transport service, city gate meter 20-5518 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Heat content is gross (HHV), dry, at 14.73 psia and 60 F. Dth = MMBtu. All mill and carton plant gas comes through this meter. |   |   |   |   |   |   |   |   |
| Invoice | From | To | Volume Mcf | Heat content Btu/cf | Energy Dth | Commodity \$ | Transport \$ | Invoice total \$ |
| WVG-2501-5518 | 2025-01-01 | 2025-01-31 | 281000 | 1029.4 | 289261 | 1,162,829.22 | 178599 | 1,341,428.43 |
| WVG-2502-5518 | 2025-02-01 | 2025-02-28 | 252134 | 1036.7 | 261387 | 1,137,033.45 | 161596 | 1,298,629.52 |
| WVG-2503-5518 | 2025-03-01 | 2025-03-31 | 258005 | 1037 | 267551 | 1,145,118.28 | 165356 | 1,310,474.39 |
| WVG-2504-5518 | 2025-04-01 | 2025-04-30 | 235070 | 1037.5 | 243885 | 904813 | 150920 | 1,055,733.20 |
| WVG-2505-5518 | 2025-05-01 | 2025-05-31 | 202161 | 1034 | 209034 | 719077 | 129661 | 848738 |
| WVG-2506-5518 | 2025-06-01 | 2025-06-30 | 219291 | 1040.3 | 228128 | 771073 | 141308 | 912381 |
| WVG-2507-5518 | 2025-07-01 | 2025-07-31 | 226433 | 1036.9 | 234788 | 819410 | 145371 | 964781 |
| WVG-2508-5518 | 2025-08-01 | 2025-08-31 | 239822 | 1041.8 | 249847 | 804507 | 154557 | 959064 |
| WVG-2509-5518 | 2025-09-01 | 2025-09-30 | 242600 | 1043.1 | 253056 | 804718 | 156514 | 961232 |
| WVG-2510-5518 | 2025-10-01 | 2025-10-31 | 247274 | 1039 | 256918 | 863244 | 158870 | 1,022,114.46 |
| WVG-2511-5518 | 2025-11-01 | 2025-11-30 | 265247 | 1030.1 | 273231 | 1,079,262.45 | 168821 | 1,248,083.36 |
| WVG-2512-5518 | 2025-12-01 | 2025-12-31 | 263141 | 1036.8 | 272825 | 1,203,158.25 | 168573 | 1,371,731.50 |

**Sheet: No. 2 fuel oil**

| Tank T-12, 120,000 gal. Month-end dips and delivery tickets. |   |   |   |   |   |
|---|---|---|---|---|---|
| Opening dip 31 Dec 2024: 101,640 gal. Tank feeds Boiler 2 oil burners only. Supplier: Heritage Crossroads Fuels. |   |   |   |   |   |
| Month-end dip | Gallons | Delivery date | Ticket | Gallons | Invoice \$ |
| 2025-01-31 | 69380 | 2025-01-24 | HC-40209 | 7480 | 20270.8 |
| 2025-02-28 | 99040 | 2025-01-27 | HC-40218 | 7510 | 20352.1 |
| 2025-03-31 | 99040 | 2025-02-03 | HC-40183 | 7495 | 20311.5 |
| 2025-04-30 | 98750 | 2025-02-05 | HC-40189 | 7520 | 20379.2 |
| 2025-05-31 | 98750 | 2025-02-11 | HC-40207 | 7465 | 20230.2 |
| 2025-06-30 | 98750 | 2025-02-13 | HC-40213 | 7490 | 20297.9 |
| 2025-07-31 | 98430 |   |   |   |   |
| 2025-08-31 | 98430 |   |   |   |   |
| 2025-09-30 | 98430 |   |   |   |   |
| 2025-10-31 | 98125 |   |   |   |   |
| 2025-11-30 | 98125 |   |   |   |   |
| 2025-12-31 | 98125 |   |   |   |   |
