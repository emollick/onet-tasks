# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FY2027\_Energy\_Calculations.xlsx

[Open the file](output/FY2027_Energy_Calculations.xlsx) · Excel workbook, 536 KB

**Sheet: Summary**

| Fall Creek Linen: FY2027 energy recommendations |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every figure on this page is linked to the working sheets. Yellow cells on the Inputs sheet are my assumptions; change one there and everything follows. Blue figures are inputs; black are formulas. |   |   |   |   |   |   |   |
| What we recommend, in order |   |   |   |   |   |   |   |
| Order | Item | Capital (\$) | Annual savings, net (\$) | Payback | Start | FY2027 budget (\$) | Where it is worked out |
| 1a | O-1 Plant steam off when production is down | 0 | 18180.9 | none needed | 2026-05-04 | 18180.9 | Operating changes |
| 1b | O-2 One boiler hot, not two | 0 | 16877.6 | none needed | 2026-05-11 | 16877.6 | Operating changes; One-boiler check. B-2 goes off May 11 at the earliest. |
| 1c | O-3 Plant air off when production is down | 0 | 25830.5 | none needed | 2026-05-04 | 25830.5 | Operating changes. \$1,900 of fittings from the FY2026 repair account. Starts when the sprinkler contractor and insurer accept; if they refuse, see B24 there. |
| 1d | O-4 Plant air at 100 psig, not 110 | 0 | 3275.21 | none needed | 2026-05-04 | 3275.21 | Operating changes |
| 2 | S-05 Repair air leaks, then stop one compressor | 8900 | 28347.7 | 0.314 | 2026-08-01 | 25985.4 | Compressed air |
| 3 | S-04 Replace 18 steam traps | 13600 | 25988.4 | 0.5233 | 2026-08-01 | 23822.7 | Steam balance; Traps |
| 4 | S-07 LED high bays | 52600 | 16443 | 3.1989 | 2026-08-13 | 14265.4 | LED and dryers |
| 5 | S-01 Wastewater heat recovery | 198000 | 55868.9 | 3.544 | 2026-12-28 | 30744 | Wastewater heat |
|   | TOTAL | 273100 | 190812 |   |   | 158982 | D15 = full year, all in place.  G15 = enter in the FY2027 budget. |
|   | Capital left uncommitted | 26900 |   |   |   |   |   |
|   | Split of the FY2027 figure: gas / electricity / service contract |   | 92965.4 | 68314.5 | -2298.39 | 158982 |   |
| Decision on every item in the register |   |   |   |   |   |   |   |
| No. | Item | Cost (\$) | Savings claimed (\$) | Savings we expect (\$) | Payback | Decision | Reason |
| S-01 | Wastewater heat recovery | 198000 | 165200 | 55868.9 | 3.544 | Do | Best use of the hot water load. Install December 25-27, the only 3-day closure. |
| S-02 | Stack economizer | 176000 | 57900 | 23387.7 | 7.5253 | Decline | Heats the same water as S-01. Fails the 4-year rule with S-01 or without it. |
| S-03 | Vent condenser | 142000 | 73700 | 29634 | 4.7918 | Decline | Recovers steam that new traps stop losing. Fails the rule once they are in. |
| S-04 | Steam traps | 13600 | 139496 | 25988.4 | 0.5233 | Do | Vendor loss is more than all the steam we make with the plant shut. Still an excellent buy. |
| S-05 | Air leaks | 8900 | 34200 | 28347.7 | 0.314 | Do | Lets one of two compressors stop. |
| S-06 | Variable speed compressor | 88400 | 50700 | 3820.05 | 23.1411 | Decline | After O-3 and S-05 one existing machine does the job. |
| S-07 | LED high bays | 52600 | 16100 | 16443 | 3.1989 | Do | Passes. Rebate approval must be in hand before the order. |
| S-08 | Dryer moisture controls | 31500 | 9000 | 8725.52 | 3.6101 | Wait | Passes, but does not fit this year. Bought this year only if S-01 is dropped; otherwise first call on FY2028. |
| S-09 | Boiler pressure to 100 psig | 0 | 14000 | -424396 | - | Decline | Tried in October at 105: ironers slowed and crews ran two hours over. |
| S-10 | Low temperature wash | 0 | 32000 | 0 | - | Wait | No healthcare hygiene data yet. Would also undercut S-01. |
| S-11 | Tank to 140 F | 0 | 15800 | 0 | - | Decline | Tunnels would put the heat back with steam. |
|   | Register total, as claimed | 711000 | 608096 |   |   |   |   |
| Savings for S-02, S-03 and S-06 are what each would add after the recommended items. S-08 is not in either total. |   |   |   |   |   |   |   |
| All checks on the Checks sheet: |   |   | All OK |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |
|---|---|---|---|---|---|
| "Given" = supplied document. "Measured" = plant record or trend. "Assumed" = my judgment (yellow). Name = the label used in the formulas. |   |   |   |   |   |
| Item | Value | Unit | Kind | Name in formulas | Source or reason |
| Rates |   |   |   |   |   |
| Gas supply | 5.96 | \$/Dth | Given | gas\_supply | L. Price, 4/3/2026 |
| Gas distribution, first 1,000 Dth a month | 1.84 | \$/Dth | Given | gas\_dist\_first | L. Price, 4/3/2026 |
| Gas distribution, all over 1,000 Dth a month | 1.08 | \$/Dth | Given | gas\_dist\_over | L. Price, 4/3/2026 |
| Gas customer charge | 425 | \$/month | Given | gas\_cust | L. Price, 4/3/2026 |
| Heat content of gas | 1035 | Btu/cu ft | Given | gas\_btu | L. Price, 4/3/2026 |
| Electric energy, with riders | 0.0743 | \$/kWh | Given | e\_rate | L. Price, 4/3/2026 |
| Electric demand | 15.9 | \$/kW-month | Given | d\_rate | L. Price, 4/3/2026 |
| Demand ratchet | 0.75 | of prior peak | Given | d\_ratchet | L. Price, 4/3/2026 |
| Electric customer charge | 310 | \$/month | Given | e\_cust | L. Price, 4/3/2026 |
| Capital rules |   |   |   |   |   |
| FY2027 energy allotment (gross outlay) | 300000 | \$ | Given | cap\_limit | L. Price, 4/3/2026 |
| Longest simple payback allowed | 4 | years | Given | pb\_limit | L. Price, 4/3/2026 |
| Prices (firm, installed, good through July 31) |   |   |   |   |   |
| S-01 wastewater heat exchanger WX-110 | 198000 | \$ | Given | c\_wx | HTS-2618 |
| S-02 stack economizer CE-350 | 176000 | \$ | Given | c\_ce | HTS-2631 Item A |
| S-03 vent condenser VC-12 | 142000 | \$ | Given | c\_vc | HTS-2631 Item B |
| S-04 steam traps | 13600 | \$ | Given | c\_trap | TC-26-0188, job price |
| S-05 air leak repair | 8900 | \$ | Given | c\_leak | MCA-4471 Quote A |
| S-06 variable speed compressor | 88400 | \$ | Given | c\_vsd | MCA-4471 Quote B |
| S-07 LED high bays | 52600 | \$ | Given | c\_led | Q-70913; fixed lump sum |
| S-08 dryer moisture controls | 31500 | \$ | Given | c\_dry | Q-2207; fixed price for all ten |
| Small compressor tie-in (fittings) | 1900 | \$ | Given | c\_small | J. Ortiz, 4/7/2026: held in this year's repair account. Not capital, not in the allotment. |
| WX-110 service plan | 4500 | \$/yr | Given | o\_wx | HTS-2618; needed to keep the guarantee |
| CE-350 operating cost | 3200 | \$/yr | Given | o\_ce | HTS-2631 |
| LED rebate | 50 | \$/fixture | Given | led\_rebate | L. Price. Goes to the general fund; not counted in savings or payback. |
| Plant and steam |   |   |   |   |   |
| Hours on shift per production day | 16 | h | Given | h\_shift | Data Book: 04:00 to 20:00, Monday to Saturday |
| Boiler efficiency, fuel to steam | 0.79 |   | Measured | eff | C. Wheeler, combustion test 1/21/2026: "call it 79 fuel to steam" |
| Enthalpy of steam at 125 psig | 1193 | Btu/lb | Given | h\_steam | Steam tables, saturated vapor |
| Enthalpy of condensate at 125 psig | 325 | Btu/lb | Given | h\_cond125 | Steam tables, saturated liquid at 353 F |
| Enthalpy of condensate at 15 psig | 218 | Btu/lb | Given | h\_cond15 | Steam tables, saturated liquid at 250 F |
| Enthalpy of boiler feedwater at 227 F | 195 | Btu/lb | Given | h\_fw | Data Book DA-1; steam tables |
| Enthalpy of water at 212 F, and latent heat there | 180 | Btu/lb | Given | h\_212 | Steam tables |
| Latent heat at atmospheric pressure | 970 | Btu/lb | Given | h\_lat | Steam tables |
| Vent, plant running, all five ironers on | 1120 | lb/h | Measured | vent\_on | C. Wheeler, pitot, 3/11/2026 |
| Vent, plant down, header hot (Sunday) | 525 | lb/h | Measured | vent\_off | C. Wheeler, pitot, 3/15/2026. Nothing is using steam, so nearly all of this is steam blowing through traps. |
| Ironers | 5 |   | Given | n\_iron | Data Book |
| Steam per ironer, running | 600 | lb/h | Given | iron\_run | Data Book IR-1 to IR-5 |
| Steam per ironer, warming from cold | 1050 | lb/h | Given | iron\_warm | Data Book IR-1 to IR-5 |
| Ironer warm-up time from cold | 0.75 | h | Given | iron\_h | Data Book: about 45 min |
| Mains and fittings, warm-up after a closed day | 500 | lb | Assumed | mains\_warm | About 300 ft of 8 in pipe and branches heated from room temperature to 353 F |
| Plant steam branch open per production day | 17.6 | h | Assumed | h\_open | 02:45 to 20:20 under the new instruction |
| Hot water tank volume | 6000 | gal | Given | tank\_gal | Data Book HWT-1 |
| Tank setpoint | 150 | F | Given | tank\_F | Data Book HWT-1 |
| Water, heat per gallon per F | 8.34 | Btu/gal-F | Given | w\_c | Physical constant |
| Days a year B-2 is kept hot anyway | 20 | days | Assumed | b2\_days | About 2 for the August inspection of B-1, 11 for monthly tests and 7 for the proving week in December. Each further day costs about \$51 in gas, so about \$770 more if it has to stay hot to December 28. |
| Cold starts of B-2 a year | 12 |   | Assumed | b2\_starts | One a month, to prove it will fire |
| Gas to bring B-2 from cold to pressure | 7 | Dth | Assumed | b2\_start\_dth | About 13,000 lb of water and 25,000 lb of steel heated to 350 F on low fire |
| Compressed air and electrical |   |   |   |   |   |
| Compressor rated flow, each | 345 | scfm | Given | ac\_cap | Data Book AC-1, AC-2 |
| Compressor hours per production day, new | 17 | h | Assumed | h\_air | 03:25 to 20:25 under the new instruction |
| Header pressure today | 110 | psig | Measured | p\_now | Trend; Data Book |
| Header pressure proposed | 100 | psig | Assumed | p\_new | Sling rail needs 85 at the lift; 5 psi pipe drop and 4 psi dryer drop make 94. 100 leaves 6 psi to spare. Floor leads read the lift at 03:30 and again at 05:00 with the plant at full draw; if it is under 85, operators raise the pressure. |
| Compressor power saved per psi | 0.005 | per psi | Assumed | p\_slope | Common rule for screw compressors: 1 percent per 2 psi |
| Sprinkler valve FP-2 make-up air | 1 | scfm | Given | fp\_air | Data Book FP-2. Not a leak. |
| Share of the measured leak flow that repair removes | 0.8 |   | Assumed | leak\_fix | 41 tags repaired, some small leaks missed or returning |

… (35 more rows in the original file)

**Sheet: FY27 budget**

| Savings to enter in the FY2027 operating budget |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| July 2026 to June 2027. Each saving starts only when the work is finished. May and June 2026 savings fall in FY2026 and are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Full year (\$) | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 | FY2027 (\$) | Share of full year |
| Month ends |   | 2026-07-31 | 2026-08-31 | 2026-09-30 | 2026-10-31 | 2026-11-30 | 2026-12-31 | 2027-01-31 | 2027-02-28 | 2027-03-31 | 2027-04-30 | 2027-05-31 | 2027-06-30 |   |   |
| GAS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O-1 Plant steam off | 18180.9 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 1515.07 | 18180.9 | 1 |
| O-2 One boiler hot | 16877.6 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 1406.46 | 16877.6 | 1 |
| S-04 Steam traps | 25988.4 | 0 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 2165.7 | 23822.7 | 0.9167 |
| S-01 Wastewater heat | 62314.1 | 0 | 0 | 0 | 0 | 0 | 945.035 | 6423.08 | 5853.53 | 6043.76 | 5523.85 | 4970.63 | 4324.41 | 34084.3 | 0.547 |
| ELECTRICITY |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| O-3 Plant air off | 25830.5 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 2152.54 | 25830.5 | 1 |
| O-4 Air at 100 psig | 3275.21 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 272.935 | 3275.21 | 1 |
| S-05 Leak repair, energy | 18999.3 | 0 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 1583.27 | 17416 | 0.9167 |
| S-05 Leak repair, demand | 9348.44 | 0 | 779.037 | 779.037 | 779.037 | 779.037 | 779.037 | 779.037 | 779.037 | 779.037 | 779.037 | 779.037 | 779.037 | 8569.41 | 0.9167 |
| S-07 LED, energy | 11020.5 | 0 | 562.874 | 918.373 | 918.373 | 918.373 | 918.373 | 918.373 | 918.373 | 918.373 | 918.373 | 918.373 | 918.373 | 9746.6 | 0.8844 |
| S-07 LED, demand | 5422.54 | 0 | 0 | 451.878 | 451.878 | 451.878 | 451.878 | 451.878 | 451.878 | 451.878 | 451.878 | 451.878 | 451.878 | 4518.78 | 0.8333 |
| S-01 pump, energy | -1277.37 | 0 | 0 | 0 | 0 | 0 | -13.7351 | -106.447 | -106.447 | -106.447 | -106.447 | -106.447 | -106.447 | -652.418 | 0.5108 |
| S-01 pump, demand | -667.8 | 0 | 0 | 0 | 0 | 0 | -55.65 | -55.65 | -55.65 | -55.65 | -55.65 | -55.65 | -55.65 | -389.55 | 0.5833 |
| SERVICE CONTRACTS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S-01 service plan | -4500 | 0 | 0 | 0 | 0 | 0 | -48.3871 | -375 | -375 | -375 | -375 | -375 | -375 | -2298.39 | 0.5108 |
| Gas account | 123361 | 2921.53 | 5087.24 | 5087.24 | 5087.24 | 5087.24 | 6032.27 | 11510.3 | 10940.8 | 11131 | 10611.1 | 10057.9 | 9411.65 | 92965.4 |   |
| Electricity account | 71951.3 | 2425.48 | 5350.66 | 6158.04 | 6158.04 | 6158.04 | 6088.65 | 5995.94 | 5995.94 | 5995.94 | 5995.94 | 5995.94 | 5995.94 | 68314.5 |   |
| Service contracts account | -4500 | 0 | 0 | 0 | 0 | 0 | -48.3871 | -375 | -375 | -375 | -375 | -375 | -375 | -2298.39 |   |
| NET SAVINGS | 190812 | 5347.01 | 10437.9 | 11245.3 | 11245.3 | 11245.3 | 12072.5 | 17131.3 | 16561.7 | 16751.9 | 16232 | 15678.8 | 15032.6 | 158982 | 0.8332 |
| Budget lines before and after |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Gas at 2025 volumes and FY2027 rates |   |   |   |   |   |   |   |   |   |   |   |   |   | 508879 |   |
| less savings |   |   |   |   |   |   |   |   |   |   |   |   |   | -92965.4 |   |
| Gas budget |   |   |   |   |   |   |   |   |   |   |   |   |   | 415913 |   |
| Electricity at 2025 volumes and FY2027 rates |   |   |   |   |   |   |   |   |   |   |   |   |   | 439844 |   |
| less savings |   |   |   |   |   |   |   |   |   |   |   |   |   | -68314.5 |   |
| Electricity budget |   |   |   |   |   |   |   |   |   |   |   |   |   | 371529 |   |
| Service contracts, added |   |   |   |   |   |   |   |   |   |   |   |   |   | 2298.39 |   |
| Demand ratchet check (kW) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Billed demand without savings (same month of 2025) |   | 758 | 755 | 731 | 702 | 689 | 683 | 684 | 688 | 690 | 698 | 716 | 741 |   |   |
| Expected demand with savings |   | 752.31 | 700.314 | 647.894 | 618.894 | 605.894 | 603.394 | 604.394 | 608.394 | 610.394 | 618.394 | 636.394 | 661.394 |   |   |
| Floor: 75 percent of the highest earlier month |   | 568.5 | 566.25 | 564.233 | 564.233 | 564.233 | 564.233 | 564.233 | 564.233 | 564.233 | 564.233 | 564.233 | 564.233 |   |   |
| Full demand saving is billed? |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | OK |   |
| LED and leak-repair demand savings start in the first full month after completion. December carries four production days of WX-110 (December 28-31) out of the 26 in the 2025 month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The LED rebate is not in this budget. It is a separate receipt to the general fund. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Capital choice**

| Which items fit the rules and the \$300,000 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 = in the package. Savings are for the items in that package together; operating changes are the same in every package and left out. |   |   |   |   |   |   |   |   |   |   |   |   |
| Package | WX-110 | Traps | Leaks | LED | Dryers | VSD comp. | Stack econ. | Gross outlay | Annual savings | Within allotment | Every item 4 yr or less | Remark |
| Price | 198000 | 13600 | 8900 | 52600 | 31500 | 88400 | 176000 |   |   |   |   |   |
| A  Recommended | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 273100 | 126648 | Yes | Yes | Largest saving that fits |
| B  A plus dryer controls | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 304600 | 135374 | No, over by \$4,600 | Yes | Over the allotment; neither LED nor dryers can be bought in part |
| C  Dryer controls in place of LED | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 252000 | 118931 | Yes | Yes | Fits, saves less |
| D  Compressor in place of leaks and LED | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 300000 | 103889 | Yes | No | Uses the whole allotment and saves less; compressor sits right at the 4-year limit |
| E  Stack economizer in place of WX-110 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 251100 | 114060 | Yes | No | Saves less; economizer fails the rule |
| F  No heat recovery: all the smaller items | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 106600 | 79504.7 | Yes | Yes | Fits easily, gives up most of the gas saving. The fallback if S-01 is dropped. |
| Left uncommitted in the allotment |   |   |   |   |   |   |   | 26900 |   |   |   |   |
| Short of fitting the dryer controls as well |   |   |   |   |   |   |   | 4600 |   |   |   |   |
| Pit work that the S-01 price leaves out |   |   |   |   |   |   |   |   |   |   |   |   |
| Most it may cost: cleaning, liner repair, temporary pumping |   |   |   |   |   |   |   | 25400 | Rounded down, so that S-01 still passes the 4-year rule |   |   |   |
| S-01 payback if all of it is spent (yr) |   |   |   |   |   |   |   | 3.9986 |   |   |   |   |
| Total outlay if all of it is spent |   |   |   |   |   |   |   | 298500 | Within the \$300,000 |   |   |   |
| If S-01 misses its conditions by July 31: drop it and buy the dryer controls (package F) |   |   |   |   |   |   |   |   |   |   |   |   |
| Gross outlay |   |   |   |   |   |   |   | 106600 |   |   |   |   |
| Savings in a full year, everything in place |   |   |   |   |   |   |   | 143669 |   |   |   |   |
| FY2027 budget, before anything from the dryer controls |   |   |   |   |   |   |   | 128238 |   |   |   |   |
| add for each month the dryer controls run |   |   |   |   |   |   |   | 727.126 | No delivery time has been quoted, so nothing is counted yet |   |   |   |
| January highest reading on B-1 without WX-110, above its best (lb/h) |   |   |   |   |   |   |   | 592.356 | Then repeat the B-2 trial in January; the same cut to HWG-1 applies |   |   |   |

**Sheet: Operating changes**

| Changes in how we run the plant (no capital) |   |   |   |
|---|---|---|---|
| These start May 4 and come first. Everything bought later is valued on what is left after them. |   |   |   |
| Item | Value | Unit | Basis |
| O-1  Shut the plant steam branch (MSV-2) whenever production is down |   |   |   |
| Hours a year MSV-2 is closed | 3356.8 | h | 20:20 to 02:45 and all day Sundays and holidays |
| Gas saved: traps stop leaking while the branch is shut | 2293.41 | Dth | Every surveyed trap is downstream of MSV-2 |
| Gas saved: ironers and piping go cold on closed days | 289.096 | Dth | 24 h per closed day, less one full warm-up from cold. On ordinary nights I count nothing, because morning warm-up uses most of what is saved. |
| Gas saved | 2582.51 | Dth |   |
| O-1 annual savings | 18180.9 | \$ | Dock heating branch (PRV-4) tees off ahead of MSV-2 and stays on |
| O-2  Keep one boiler hot, not two |   |   |   |
| Gas B-2 burns idling, hot all year | 2625.23 | Dth |   |
| Gas saved | 2397.38 | Dth | Less 20 days hot and 12 test firings |
| O-2 annual savings | 16877.6 | \$ | Depends on the early, staged start: see One-boiler check |
| Cost of a 5-hour loss of B-1 with B-2 cold | 3570 | \$ | Five ironer lines of overtime. On 12/8/25 B-1 was reset in 20 minutes. Members hold 1.5 days of linen and we hold 0.4. |
| O-3  Plant air off when production is down |   |   |   |
| Hours a year the compressors are off | 3541 | h | 20:25 to 03:25 and all day Sundays and holidays |
| Electricity saved | 347652 | kWh | Both 75 HP machines, less the 5 HP unit that feeds the sprinkler valve and pit diverter |
| O-3 annual savings | 25830.5 | \$ | Energy only. The monthly peak is set on shift, so there is no demand saving. |
| If the small compressor is late: one machine off at night | 12156.2 | \$/yr rate | 118 scfm is well within one machine (345). This is the fallback in the instruction; not added to the total. |
| lost if the small compressor is refused | 13674.3 | \$/yr | Take this out of both totals if the sprinkler contractor or insurer says no |
| O-4  Plant air pressure from 110 to 100 psig |   |   |   |
| Power factor at the new pressure | 0.95 |   |   |
| Demand saved | 5.6897 | kW |   |
| Electricity saved | 29470.1 | kWh |   |
| energy | 2189.63 | \$ |   |
| demand | 1085.59 | \$ |   |
| O-4 annual savings | 3275.21 | \$ |   |
| O-5  Early, staged start |   |   |   |
| O-5 annual savings | 0 | \$ | None claimed. It removes the 04:00 peak, which is what lets one boiler carry the plant. |

**Sheet: Steam balance**

| Where the off-shift steam goes, and how much the traps really lose |   |   |   |
|---|---|---|---|
| The vendor's trap figure cannot be right: it is more than all the steam the boilers make when the plant is shut. |   |   |   |
| Item | Value | Unit | Basis |
| Vendor estimate against our own readings |   |   |   |
| Trap loss estimated by Tri-County | 1759 | lb/h | Survey TC-26-0188: full open orifice at line pressure |
| All steam made with the plant shut | 1155.04 | lb/h | Trend. The vendor figure exceeds it, so the vendor figure is too high. |
| Vent measured with the plant shut | 525 | lb/h | C. Wheeler, 3/15/2026. All trap leakage ends up at this vent. |
| Splitting the off-shift steam |   |   |   |
| Share of 125 psig condensate that flashes at the vent | 0.1495 |   |   |
| Share of 15 psig condensate that flashes | 0.0392 |   |   |
| Live steam blowing through traps | 462.407 | lb/h | Vent reading less ordinary flash from condensate. Solves vent = traps + flash; the bracket removes trap steam from the condensing load. |
| Heat to replace one lb of steam lost at the vent | 1167.24 | Btu/lb | The lost steam is replaced by cold city water |
| Same trap loss, as boiler output | 540.82 | lb/h | Includes the deaerator steam needed to heat the cold makeup |
| Hot idle ironers and piping | 349.295 | lb/h | What is left of the off-shift steam |
| Check on the shift reading |   |   |   |
| Hot water generator steam on shift, at the trend conditions | 3850.66 | lb/h |   |
| Ordinary flash on shift | 661.897 | lb/h | Ironers, hot water generator, piping, dock |
| Vent on shift, calculated | 1124.3 | lb/h | Measured: 1,120 on 3/11/2026. The agreement supports the split above. |
| Difference from the measured vent | 0.0038 |   |   |

**Sheet: Traps**

| S-04  Steam traps |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Survey TC-26-0188 as received (rows 6 to 69). Savings use our own vent reading, not the orifice estimate. |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Location | Type | Size | Line psig | Orifice (in) | Temp in (F) | Temp out (F) | Condition | Vendor loss (lb/h) | Cost (\$) | Remarks |
| ST-001 | IR-1 | F&amp;T | 3/4 in | 125 | 0.1875 | 351 | 211 | OK |   |   |   |
| ST-002 | IR-1 | F&amp;T | 3/4 in | 125 | 0.1875 | 350 | 214 | OK |   |   |   |
| ST-003 | IR-1 | F&amp;T | 3/4 in | 125 | 0.1875 | 347 | 228 | Failed open | 198 | 760 | Blowing through, continuous |
| ST-004 | IR-1 | F&amp;T | 3/4 in | 125 | 0.1875 | 341 | 214 | OK |   |   |   |
| ST-005 | IR-1 | F&amp;T | 3/4 in | 125 | 0.1875 | 345 | 211 | OK |   |   |   |
| ST-006 | IR-1 | F&amp;T | 3/4 in | 125 | 0.1875 | 349 | 216 | Leaking | 69 | 760 | Passes steam between cycles |
| ST-007 | IR-2 | F&amp;T | 3/4 in | 125 | 0.1875 | 338 | 205 | OK |   |   |   |
| ST-008 | IR-2 | F&amp;T | 3/4 in | 125 | 0.1875 | 345 | 215 | OK |   |   |   |
| ST-009 | IR-2 | F&amp;T | 3/4 in | 125 | 0.1875 | 338 | 232 | Failed open | 198 | 760 | Blowing through, continuous |
| ST-010 | IR-2 | F&amp;T | 3/4 in | 125 | 0.125 | 350 | 224 | Failed open | 88 | 760 | Blowing through, continuous |
| ST-011 | IR-2 | F&amp;T | 3/4 in | 125 | 0.1875 | 342 | 213 | OK |   |   |   |
| ST-012 | IR-2 | F&amp;T | 3/4 in | 125 | 0.1875 | 347 | 216 | OK |   |   |   |
| ST-013 | IR-3 | F&amp;T | 3/4 in | 125 | 0.1875 | 150 | 89 | Cold / plugged | 0 | 760 | No flow, waterlogged upstream |
| ST-014 | IR-3 | F&amp;T | 3/4 in | 125 | 0.1875 | 340 | 209 | OK |   |   |   |
| ST-015 | IR-3 | F&amp;T | 3/4 in | 125 | 0.1875 | 346 | 206 | OK |   |   |   |
| ST-016 | IR-3 | F&amp;T | 3/4 in | 125 | 0.1875 | 338 | 232 | Failed open | 198 | 760 | Blowing through, continuous |
| ST-017 | IR-3 | F&amp;T | 3/4 in | 125 | 0.1875 | 351 | 211 | OK |   |   |   |
| ST-018 | IR-3 | F&amp;T | 3/4 in | 125 | 0.1875 | 347 | 205 | OK |   |   |   |
| ST-019 | IR-4 | F&amp;T | 3/4 in | 125 | 0.1875 | 338 | 216 | Leaking | 69 | 760 | Seat worn |
| ST-020 | IR-4 | F&amp;T | 3/4 in | 125 | 0.1875 | 349 | 205 | OK |   |   |   |
| ST-021 | IR-4 | F&amp;T | 3/4 in | 125 | 0.1875 | 341 | 235 | Failed open | 198 | 760 | Blowing through, continuous |
| ST-022 | IR-4 | F&amp;T | 3/4 in | 125 | 0.1875 | 339 | 211 | OK |   |   |   |
| ST-023 | IR-4 | F&amp;T | 3/4 in | 125 | 0.1875 | 345 | 206 | OK |   |   |   |
| ST-024 | IR-4 | F&amp;T | 3/4 in | 125 | 0.1875 | 135 | 92 | Cold / plugged | 0 | 760 | No flow, waterlogged upstream |
| ST-025 | IR-5 | F&amp;T | 3/4 in | 125 | 0.1875 | 341 | 206 | OK |   |   |   |
| ST-026 | IR-5 | F&amp;T | 3/4 in | 125 | 0.1875 | 340 | 207 | OK |   |   |   |
| ST-027 | IR-5 | F&amp;T | 3/4 in | 125 | 0.125 | 340 | 222 | Failed open | 88 | 760 | Blowing through, continuous |
| ST-028 | IR-5 | F&amp;T | 3/4 in | 125 | 0.1875 | 351 | 208 | OK |   |   |   |
| ST-029 | IR-5 | F&amp;T | 3/4 in | 125 | 0.1875 | 348 | 213 | OK |   |   |   |
| ST-030 | IR-5 | F&amp;T | 3/4 in | 125 | 0.1875 | 350 | 211 | OK |   |   |   |
| ST-031 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 347 | 216 | OK |   |   |   |
| ST-032 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 349 | 214 | OK |   |   |   |
| ST-033 | Main drip | Inverted bucket | 3/4 in | 125 | 0.1875 | 344 | 237 | Failed open | 198 | 570 | Blowing through, continuous |
| ST-034 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 342 | 214 | OK |   |   |   |
| ST-035 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 351 | 206 | OK |   |   |   |
| ST-036 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 345 | 220 | Leaking | 31 | 570 | Passes steam between cycles |
| ST-037 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 346 | 209 | OK |   |   |   |
| ST-038 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 342 | 227 | Failed open | 88 | 570 | Blowing through, continuous |
| ST-039 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 338 | 214 | OK |   |   |   |
| ST-040 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 345 | 206 | OK |   |   |   |
| ST-041 | Main drip | Inverted bucket | 3/4 in | 125 | 0.1875 | 338 | 225 | Failed open | 198 | 570 | Blowing through, continuous |
| ST-042 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 338 | 206 | OK |   |   |   |
| ST-043 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 348 | 206 | OK |   |   |   |
| ST-044 | Main drip | Inverted bucket | 3/4 in | 125 | 0.125 | 346 | 208 | OK |   |   |   |
| ST-045 | TW-1 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 348 | 206 | OK |   |   |   |
| ST-046 | TW-1 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 350 | 211 | OK |   |   |   |
| ST-047 | TW-1 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 340 | 233 | Failed open | 88 | 570 | Blowing through, continuous |
| ST-048 | TW-1 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 342 | 212 | OK |   |   |   |
| ST-049 | TW-1 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 345 | 213 | OK |   |   |   |
| ST-050 | TW-2 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 349 | 211 | OK |   |   |   |
| ST-051 | TW-2 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 341 | 215 | OK |   |   |   |
| ST-052 | TW-2 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 344 | 217 | Leaking | 31 | 570 | Passes steam between cycles |
| ST-053 | TW-2 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 351 | 213 | OK |   |   |   |
| ST-054 | TW-2 injection | Inverted bucket | 1/2 in | 125 | 0.125 | 343 | 210 | OK |   |   |   |
| ST-055 | HWG-1 | F&amp;T | 2 in | 15 | 0.5 | 143 | 95 | Cold / plugged | 0 | 760 | No flow, waterlogged upstream |
| ST-056 | HWG-1 | F&amp;T | 2 in | 15 | 0.5 | 249 | 213 | OK |   |   |   |
| ST-057 | HWG-1 | F&amp;T | 2 in | 15 | 0.125 | 249 | 233 | Failed open | 19 | 760 | Blowing through, continuous |

… (20 more rows in the original file)

**Sheet: Compressed air**

| S-05 leak repair and S-06 variable speed compressor |   |   |   |   |   |
|---|---|---|---|---|---|
| Valued after O-3 and O-4. |   |   |   |   |   |
| Item | Value | Unit | Basis |   |   |
|   |   |   |   | Vendor curve, S-06 |   |
| S-05  Leak repair, then one compressor off |   |   |   | scfm | kW |
| Leak flow claimed by Monument | 163 | scfm | Estimated from decibel readings | 135 | 30 |
| Leak flow that can exist | 117.007 | scfm | The whole plant takes this much with nobody working | 200 | 41 |
| Flow removed by repair | 93.6056 | scfm |   | 275 | 55 |
| Average flow on shift after repair | 279.145 | scfm |   | 325 | 65 |
| Highest flow on shift after repair | 311.394 | scfm | One compressor makes 345. Today the flow is above 345 nearly all shift, so one cannot be stopped until the leaks are fixed. | 375 | 75.5 |
| Least repair that still allows one machine | 0.5128 | of leaks | Margin against the 80 percent assumed | 425 | 87 |
| Compressors on shift after repair: one if it can carry the peak, otherwise both | 59.1077 | kW | From the trend: half the no-flow power if one machine is enough (B11 no more than 345), all of it if not, plus the same slope | 460 | 96 |
| Two compressors on shift, at 100 psig | 108.104 | kW |   |   |   |
| Demand saved | 48.996 | kW |   |   |   |
| The same in the half hours before and after the shift | 45.2243 | kW |   |   |   |
| Electricity saved | 255710 | kWh |   |   |   |
| energy | 18999.3 | \$ |   |   |   |
| demand | 9348.44 | \$ | The saving is there at the monthly peak only while the second machine stays off |   |   |
| S-05 annual savings | 28347.7 | \$ | Most of it comes from stopping a machine. If the repair share on Inputs is set below B12, both must run and most of the saving goes. |   |   |
| Payback | 0.314 |   |   |   |   |
| S-06  Variable speed compressor |   |   |   |   |   |
| Vendor curve: flow, scfm | see F:G |   | Monument MCA-4471, package kW at 110 psig |   |   |
| New unit at today's average flow | 75.0276 | kW |   |   |   |
| New unit at the flow after leak repair | 55.829 | kW |   |   |   |
| Savings if bought today with nothing else changed | 42180.9 | \$ | At the rates we would really save. 27 kW is the vendor's figure at 118 scfm. |   |   |
| Savings after O-3 and O-4 but with no leak repair | 22031.4 | \$ |   |   |   |
| payback | 4.0125 | yr | Right at the limit, with night shutdown and the pressure cut together. With the night shutdown alone it would be 3.8 years. |   |   |
| S-06 savings after O-3, O-4 and S-05 | 3820.05 | \$ | One existing machine already does the job at nearly the same power |   |   |
| Payback | 23.1411 |   |   |   |   |

**Sheet: Wastewater heat**

| S-01  Wastewater heat exchanger WX-110 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Month by month from our own hot water, city water and pit records. |   |   |   |   |   |   |   |   |
| Month | Hot water (kgal) | City water (F) | Effluent (F) | Water leaving exchanger (F) | Heat recovered (MMBtu) | Gas saved (Dth) | Gas saved (\$) | Note |
| 2025-01-01 | 1767.2 | 41 | 111.5 | 91.76 | 720.772 | 912.37 | 6423.08 | Heat = hot water x 0.72 x (effluent - city water) x share served |
| 2025-02-01 | 1622 | 42 | 112 | 92.4 | 656.859 | 831.467 | 5853.53 | Share served comes from the Trend summary sheet |
| 2025-03-01 | 1749.7 | 46 | 113 | 94.24 | 678.206 | 858.489 | 6043.76 | Distribution losses are left out, so this is slightly low |
| 2025-04-01 | 1742.2 | 54 | 115.5 | 98.28 | 619.864 | 784.638 | 5523.85 |   |
| 2025-05-01 | 1737.2 | 62 | 117.5 | 101.96 | 557.784 | 706.056 | 4970.63 |   |
| 2025-06-01 | 1677.6 | 70 | 120 | 106 | 485.268 | 614.263 | 4324.41 |   |
| 2025-07-01 | 1727.2 | 75 | 121.5 | 108.48 | 464.642 | 588.155 | 4140.61 |   |
| 2025-08-01 | 1734.7 | 76 | 121.5 | 108.76 | 456.624 | 578.005 | 4069.16 |   |
| 2025-09-01 | 1680 | 71 | 120 | 106.28 | 476.243 | 602.839 | 4243.99 |   |
| 2025-10-01 | 1822.2 | 61 | 117 | 101.32 | 590.347 | 747.275 | 5260.81 |   |
| 2025-11-01 | 1624.3 | 51 | 114.5 | 96.72 | 596.71 | 755.329 | 5317.52 |   |
| 2025-12-01 | 1752.2 | 44 | 112 | 92.96 | 689.312 | 872.547 | 6142.73 |   |
| Year | 20636.5 |   |   | 99.9342 | 6992.63 | 8851.43 | 62314.1 |   |
| Net savings |   |   |   |   |   |   |   |   |
| Pump and shaker, energy |   |   |   |   | 1277.37 | \$ |   |   |
| Pump and shaker, demand |   |   |   |   | 667.8 | \$ |   |   |
| Service plan |   |   |   |   | 4500 | \$ |   |   |
| S-01 annual savings, net |   |   |   |   | 55868.9 | \$ |   |   |
| Payback |   |   |   |   | 3.544 |   | Vendor: 1.2 years |   |
| Net savings needed to meet the 4-year rule |   |   |   |   | 49500 | \$ |   |   |
| Room in the gas saving before it fails |   |   |   |   | 0.1022 |   | The thinnest margin of any item we recommend |   |
| Effectiveness at which it fails |   |   |   |   | 0.6464 |   | Acceptance test should be at 0.72 |   |
| Extra cost it could absorb and still pass |   |   |   |   | 25475.7 | \$ | Pit cleaning, liner repair and temporary pumping are not in the price. Limit set at this figure rounded down to \$100. |   |
| Why the vendor figure is three times ours |   |   |   |   |   |   |   |   |
| Vendor saving |   |   |   |   | 165072 | \$ | 110 gpm and 50 F water every hour of 6,240 hours at the average gas price |   |
| hours we run |   |   |   |   | 4912 | h | against 6,240 |   |
| average makeup flow |   |   |   |   | 70.0207 | gpm | against 110 |   |
| gas price on savings |   |   |   |   | 7.04 | \$/Dth | against 7.24 |   |
| If the low temperature wash program (S-10) were adopted later. Indicative only |   |   |   |   |   |   |   |   |
| Hot water still needed |   |   |   |   | 0.6748 |   | Share of today's tank water for a 120 F wash |   |
| Effluent temperature |   |   |   |   | 82.2323 | F | Wash 42 F cooler, diluted by rinse water as today |   |
| Gas saving left |   |   |   |   | 17565.7 | \$ |   |   |
| Net saving left |   |   |   |   | 11120.6 | \$ | WX-110 and S-10 draw on the same heat. They should not both be counted. |   |

**Sheet: Stack and vent**

| S-02 stack economizer and S-03 vent condenser |   |   |   |   |   |
|---|---|---|---|---|---|
| Both heat the same tank water as the wastewater unit. Each is valued on what is left for it to do. |   |   |   |   |   |
| Item | Value | Unit | Basis |   |   |
|   |   |   |   | Vendor curve, S-02 |   |
| S-02  Stack economizer CE-350 |   |   |   | water in F | recovery |
| Boiler gas left after O-1, O-2, S-04 and S-01 | 43207.1 | Dth | All of it counted, including off-shift gas that could not be recovered | 45 | 0.107 |
| Recovery with water arriving from WX-110 | 0.0691 | of gas | Vendor table at the temperature leaving the exchanger | 60 | 0.099 |
| S-02 savings after the items we recommend | 23387.7 | \$ |   | 80 | 0.085 |
| Payback | 7.5253 |   | Fails the rule | 100 | 0.069 |
| Recovery on cold city water | 0.1002 | of gas |   | 120 | 0.054 |
| S-02 savings if bought in place of WX-110 | 43281 | \$ | With O-1, O-2 and S-04 done | 140 | 0.044 |
| payback | 4.0665 |   | Fails even then |   |   |
| S-02 savings if done alone today | 44568.1 | \$ | On-shift gas only; nothing to heat off shift |   |   |
| S-03  Vent condenser VC-12 |   |   |   |   |   |
| Vent steam left after trap repair | 657.593 | lb/h | Once the traps are fixed only ordinary flash remains |   |   |
| and after WX-110 cuts the hot water steam | 588.693 | lb/h |   |   |   |
| S-03 savings after the items we recommend | 29634 | \$ | On-shift hours only: the tank takes no fill water at other times |   |   |
| Payback | 4.7918 |   | Fails the rule |   |   |
| payback with traps fixed but no WX-110 | 4.2897 |   | Fails even then |   |   |
| S-03 savings if done alone today | 56379.3 | \$ | Most of this is trap leakage that \$13,600 of traps removes |   |   |

**Sheet: LED and dryers**

| S-07 LED high bays and S-08 dryer moisture controls |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Basis |
| S-07  LED high bays |   |   |   |
| Demand saved | 28.42 | kW |   |
| Electricity saved | 148324 | kWh |   |
| energy | 11020.5 | \$ |   |
| demand | 5422.54 | \$ | Lights are on at the peak in every month |
| S-07 annual savings | 16443 | \$ |   |
| Payback on gross cost | 3.1989 |   |   |
| Rebate to the general fund | 7000 | \$ | Not in savings, payback or the allotment |
| S-08  Dryer moisture controls |   |   |   |
| Gas saved | 1239.42 | Dth | Ten dryers assumed to do as well as the two on trial |
| S-08 annual savings | 8725.52 | \$ |   |
| Payback | 3.6101 |   | Passes, but does not fit in the allotment: see Capital choice |

**Sheet: Zero-cost suggestions**

| S-09 lower boiler pressure, S-10 low temperature wash, S-11 cooler tank |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Basis |
| S-09  Run the boilers at 100 psig |   |   |   |
| Claimed saving | 14000 | \$ | Trade article |
| Ironer speed lost at 105 psig | 0.0833 |   | C. Wheeler, 10/6-10/9/2025: slowed from 96 to 88 ft/min to dry the sheets. Gas saving too small to see. |
| Overtime per production day | 1428 | \$/day | Two hours, five lines, four operators |
| Overtime per year | 438396 | \$ | At 105 psig; 100 would be no better |
| Overtime per year from the speed loss alone | 318833 | \$ | Lower bound: 1.5 hours a day |
| S-09 net effect | -424396 | \$ | Even if the article were right |
| S-10  Low temperature wash |   |   |   |
| Supplier figure, net of chemical | 32000 | \$ | Not verified. No healthcare data received; M. Boyd has asked for it. |
| WX-110 net saving now | 55868.9 | \$ |   |
| WX-110 net saving if S-10 were adopted | 11120.6 | \$ | Indicative. The two savings compete. |
| S-10 savings counted | 0 | \$ | Nothing is counted until the hygiene question is settled |
| S-11  Tank from 150 F to 140 F |   |   |   |
| Gas taken off the hot water generator | 2178.59 | Dth |   |
| at the average price | 15778.2 | \$ | This is the \$15,800 in the register |
| Gas added at the tunnels | 2178.59 | Dth | Wash zones are held at 162 F by steam injection, so the tunnels put back every degree the tank gives up |
| S-11 net saving | 0 | \$ | Slightly worse than nil in practice: injected steam does not come back as condensate |

… (5 more sheets in the original file: One-boiler check, Checks, Data 2025, Trend summary, Trend data)

## FY2027\_Energy\_Memorandum.docx

[Open the file](output/FY2027_Energy_Memorandum.docx) · Word document, 44 KB

**MEMORANDUM**

**To:** Ebony Jimenez, Vice President, Operations and Engineering

**From:** Jacob Huang, Plant Energy Engineer

**Date:** April 24, 2026

**Subject:** Recommended energy savings program for FY2027

#### What I recommend

We should change how we run the boilers and air compressors from May 4, at no capital cost, and make four purchases totaling **\$273,100** from the \$300,000 FY2027 energy allotment. Together these will cut our \$949,000 annual energy bill by about 20 percent. Production hours and deliveries do not change.

- **Savings in a full year, with everything in place: \$190,800.**

- **Amount for Ms. Price to enter in the FY2027 operating budget: \$159,000.** It is lower because the purchases start saving part-way through the year.

**Decisions needed.** From the Committee on May 21:

- **Approve purchases 2, 3 and 4** (\$75,100): leak repair, steam traps and lighting.

- **Approve purchase 5, heat recovery** (\$198,000), on two conditions. The vendor must commit in writing to install it December 25 to 27, and the pit work its price leaves out must cost no more than \$25,400. Please approve up to that sum as well, from the \$26,900 left in the allotment; the total could then reach \$298,500.

- **Approve a fallback.** If either condition is not met by July 31, when the price lapses, we drop heat recovery and buy the dryer controls (\$31,500) instead. Capital falls to \$106,600, the full-year saving to \$143,700, and the FY2027 budget figure to \$128,200 plus about \$700 for each month the dryer controls run.

**From you now:** approval of the May 4 operating changes; \$1,900 for pipe fittings from this year's repair account; up to \$2,280 from the same account to replace three plugged steam traps early, if Mr. Ortiz confirms the money is there (he has confirmed only the \$1,900); and permission to file the lighting rebate application, which must be approved before we order.

#### The program, in order

|     | **Action**                                                   | **Starts**              | **Capital**   | **Full-year savings** | **Payback** | **FY2027 budget** |
|-----|--------------------------------------------------------------|-------------------------|---------------|-----------------------|-------------|-------------------|
| 1a  | Shut steam off to the plant when production is down          | May 4                   | None          | \$18,200              | At once     | \$18,200          |
| 1b  | Keep one boiler hot instead of two                           | May 11                  | None          | \$16,900              | At once     | \$16,900          |
| 1c  | Shut plant air off when production is down                   | May 4, or when accepted | None          | \$25,800              | At once     | \$25,800          |
| 1d  | Lower plant air pressure from 110 to 100 psig                | May 4                   | None          | \$3,300               | At once     | \$3,300           |
| 2   | Repair 41 air leaks, then stop one of two compressors (S-05) | Aug 1                   | \$8,900       | \$28,300              | 4 months    | \$26,000          |
| 3   | Replace 18 faulty steam traps (S-04)                         | Aug 1                   | \$13,600      | \$26,000              | 6 months    | \$23,800          |
| 4   | LED lighting on the production floor (S-07)                  | Aug 13                  | \$52,600      | \$16,400              | 3.2 years   | \$14,300          |
| 5   | Recover heat from wash wastewater (S-01)                     | Dec 28                  | \$198,000     | \$55,900              | 3.5 years   | \$30,700          |
|     | **Total**                                                    |                         | **\$273,100** | **\$190,800**         |             | **\$159,000**     |

Savings are net of new running costs. Payback is on gross cost, before rebates. Figures are rounded to \$100 and may not add exactly. Item 1c needs the acceptance described under Risks.

**1. Operating changes.** When the plant is shut, about 44 percent of the hours in the year, we still keep both boilers hot, send steam to idle machines, and run both air compressors at 87 percent of their working power to feed leaks. Four changes stop this and save \$64,200 a year. Operators will heat the plant in stages from 02:45 so that it is ready at 04:00 as now. They come first because they cost nothing, and because they shrink what some of the proposed equipment would have left to save.

**2 and 3. Air leaks and steam traps.** These are the cheapest purchases. Fixing the leaks lets one compressor carry the plant, with the second as backup; that is where most of the saving comes from. Traps drain water from steam lines; 15 of the 18 are passing steam straight to the roof vent and three are plugged. The plugged ones slow the morning warm-up of two ironers and the water heater, so I would like to change those three in May from this year's repair account, for about \$2,280. The July order should then fall to 15 traps and about \$11,300. I have left the full \$13,600 in the request until the vendor confirms that. Until the three are changed, operators will open those machines with extra care.

**4. LED lighting.** A direct replacement that uses less than half the power. A rebate of \$7,000 will go to the general fund and is not counted here.

**5. Wastewater heat recovery.** This is the largest saving and the largest cost. Our washers send water at about 116 F to the sewer while we heat incoming city water from as low as 41 F. The unit uses one to warm the other. Installation needs three consecutive days without production, and December 25 to 27 is the only such closure in FY2027. An order released by July 31 arrives in time, but the vendor has not yet agreed to work on those days.

**Why this set.** I compared six combinations against Ms. Price's rules. This one saves the most within \$300,000. Adding the dryer controls would cost \$304,600. Replacing the lighting and leak repair with the new compressor would use exactly \$300,000 but save \$22,800 a year less, with the compressor right at the 4-year limit.

#### Decision on every item in the register

| **No.** | **Suggestion**              | **Decision** | **Cost**  | **Claimed** | **Expected** | **Reason**                                                                                                                                                           |
|---------|-----------------------------|--------------|-----------|-------------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S-01    | Wastewater heat recovery    | **Do**       | \$198,000 | \$165,200   | \$55,900     | Largest saving available. The vendor assumed more water, colder water and longer hours than we have.                                                                 |
| S-02    | Boiler stack heat recovery  | **Decline**  | \$176,000 | \$57,900    | \$23,400     | Warms the same water as S-01. Payback is 7.5 years beside S-01 and 4.1 in place of it; the limit is 4.0.                                                             |
| S-03    | Steam vent condenser        | **Decline**  | \$142,000 | \$73,700    | \$29,600     | Captures steam that the new traps will stop losing. Once they are in, it fails the 4-year rule.                                                                      |
| S-04    | Steam traps                 | **Do**       | \$13,600  | \$139,500   | \$26,000     | The claim exceeds all the steam we make with the plant shut. At our figure it still pays back in months.                                                             |
| S-05    | Air leaks                   | **Do**       | \$8,900   | \$34,200    | \$28,300     | Must come before any decision on compressors.                                                                                                                        |
| S-06    | Variable speed compressor   | **Decline**  | \$88,400  | \$50,700    | \$3,800      | After the night shutdown and leak repair, one existing machine does the job at nearly the same power. Payback 23 years.                                              |
| S-07    | LED lighting                | **Do**       | \$52,600  | \$16,100    | \$16,400     | Meets the rule. Rebate approval must be in hand before we order.                                                                                                     |
| S-08    | Dryer moisture controls     | **Wait**     | \$31,500  | \$9,000     | \$8,700      | Meets the rule, but adding it would exceed the allotment by \$4,600. LED saves more. Bought this year only if S-01 is dropped; otherwise first call on FY2028 funds. |
| S-09    | Boiler pressure to 100 psig | **Decline**  | None      | \$14,000    | Loss         | We tried 105 psig in October. Sheets came off damp and crews ran two hours over each night, about \$438,400 a year in overtime.                                      |
| S-10    | Low temperature wash        | **Wait**     | None      | \$32,000    | Not counted  | A hospital hygiene question first. No data from the supplier yet. Nothing is counted.                                                                                |
| S-11    | Hot water tank to 140 F     | **Decline**  | None      | \$15,800    | None         | The washers would use steam to put the same heat back. No net saving.                                                                                                |

"Expected" is the annual saving after the recommended items are in place. The four May 4 operating changes were not in the register; they come from our own records.

#### Why our figures are lower than the register

The register claims \$608,100 a year, nearly two-thirds of our whole energy bill. Three things inflate it. Several items save the same heat or air, so only the first one earns it. Vendors priced savings at our average rates, but \$7.24 gas and \$0.109 electricity include fixed charges that do not fall; a unit of gas saved is worth \$7.04, and electricity saved at night is worth \$0.0743. And some used full-time hours or estimated losses that our meters do not support.

#### The two totals

| **Account**                                      | **Full year** | **FY2027 budget** |
|--------------------------------------------------|---------------|-------------------|
| Natural gas, reduction                           | \$123,400     | \$93,000          |
| Electricity, reduction                           | \$72,000      | \$68,300          |
| Service contract on heat recovery unit, increase | \$4,500       | \$2,300           |
| **Net savings**                                  | **\$190,800** | **\$159,000**     |

The FY2027 figure counts the operating changes for twelve months, leaks and traps for eleven, lighting from mid-August, and heat recovery only from December 28. It rests on production level with 2025 and Ms. Price's rates. It leaves out the lighting rebate and up to \$10,200 of operating savings in May and June, which fall in FY2026.

#### A cost we cannot yet explain

Apart from the compressors, about 110 kW of electric load runs steadily through every night and all day Sunday. It costs about \$31,400 a year, more than the leak repair will save. Our records do not show what it is, so I count no saving from it. Mr. Ortiz and I will walk the plant at night by May 15 and report before the Committee meets.

#### Risks and how I propose to handle them

- **Heat recovery has the thinnest margin.** It meets the 4-year rule at 3.5 years, but would fail if its gas saving came in more than 10 percent short. The order should carry the vendor's performance guarantee, with part of the price held back until a test confirms it. The price leaves out pit cleaning, liner repair and temporary pumping. Above \$25,400 for these together, the project fails the 4-year rule; the closer they come to that, the less room is left for a shortfall in savings. We will try to inspect the pit on a Sunday before the Committee meets, and price the work in June. If the order goes out but the December closure is then missed, take \$30,700 out of the FY2027 budget.

- **Low temperature wash and heat recovery compete.** If hospitals later accept cooler washing, heat recovery would save only about \$11,100 a year. This does not change my recommendation. The order should go out on July 1 unless the supplier's healthcare evidence and the hospitals' infection control approval are both in hand.

- **One hot boiler means a slower recovery if it fails.** In December a tripped boiler was back in 20 minutes, and the second one carried the plant. With the second one cold, even a short trip will stop the two washers until steam returns, because steam holds their wash water at 162 F. If the first boiler could not be restarted, the second would need five hours, costing about \$3,600 in overtime against \$16,900 saved each year. Hospitals hold 1.5 days of linen and we hold 0.4, so deliveries would continue.

- **One boiler covers all but a few of the busiest quarter-hours.** With the morning start staged, 99 percent of quarter-hours fit in every month; in December, the tightest, with about 4 percent to spare. But about three quarter-hours in four December weeks, and one each in May and November, would ask for more than we have seen one boiler make, by up to about 4 percent. Steam pressure would then dip, and the operator turns down the water heater until it recovers, which frees more than enough steam. In the trial of May 5 to 11 both boilers stay hot, and the second goes off only if it was not needed at any time from 04:00 to 20:00; otherwise we hold both for another week, at about \$350, and try again. We will repeat the test December 7 to 12, which the savings already allow for. A week in which the second boiler is needed is quite possible then; if so, it stays hot until heat recovery is running, for about \$770 in gas.

- **The dock sprinkler valve and wastewater pit need air at all hours.** A small compressor we already own will supply them. Our sprinkler contractor and insurer must accept it first, and I do not yet have their agreement. I will ask them to confirm a low-air signal to the on-call phone as part of it. Until then one large compressor stays on at night, and item 1c earns about \$12,200 a year instead of \$25,800. Acceptance by June 30 leaves the FY2027 budget whole; each month after that costs about \$1,100. If they refuse, take \$13,700 out of both totals.

#### Timetable

| **When**     | **What**                                                                                                                                                                                                     | **Who**                                |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| By May 1     | Connect the small compressor; ask the sprinkler contractor and insurer to accept it. File the rebate application. Order the three plugged traps, if funds are confirmed.                                     | J. Ortiz; J. Huang                     |
| May 4        | Operating instruction takes effect.                                                                                                                                                                          | C. Wheeler; D. Reed                    |
| May 11       | Second boiler off, if it was not needed at any time from 04:00 to 20:00 since May 5.                                                                                                                         | C. Wheeler                             |
| By May 15    | Night walk-through to find the unexplained 110 kW.                                                                                                                                                           | J. Huang; J. Ortiz                     |
| By May 17    | Inspect the wastewater pit on a Sunday, if it can be opened safely, and report to the Committee.                                                                                                             | J. Ortiz; J. Huang                     |
| May 21       | Capital Committee decides.                                                                                                                                                                                   | E. Jimenez                             |
| By May 31    | Three plugged traps changed on a Sunday, if approved.                                                                                                                                                        | J. Ortiz                               |
| June         | Price pit cleaning, repair and temporary pumping. Get the vendor's written commitment to install December 25 to 27, and agree the guarantee and test. Review any low temperature wash data.                  | J. Huang; M. Boyd                      |
| July 1       | Release the four orders: lighting once its rebate is approved; heat recovery only with the written dates in hand and pit work at no more than \$25,400. If not met by July 31, order dryer controls instead. | L. Price; J. Huang                     |
| Aug 1 to 13  | Traps and leaks finished, one compressor off; lighting finished. Reissue the operating instruction for one compressor, including when to start the backup.                                                   | J. Ortiz; C. Wheeler; J. Huang         |
| Dec 7 to 12  | Second boiler hot again to repeat the test in winter, over the whole shift.                                                                                                                                  | C. Wheeler                             |
| Dec 25 to 27 | Install heat recovery; running for the morning of December 28. Reissue the operating instruction to cover it.                                                                                                | J. Ortiz; vendor; C. Wheeler; J. Huang |

#### What I have assumed

Leak repair removes 80 percent of the leakage we measure; only 51 percent is needed to stop one compressor. Air at 100 psig leaves about 6 psi to spare at the sling rail, our highest-pressure user; floor leads check it before the start and again at 05:00 under full load, and operators raise the pressure if it falls short. The small compressor is accepted before July 1. All ten dryers would do as well as the two on trial. The four-week February trend is typical; it matches the February 2025 meters within 1 percent. The idle boiler is still fired about 20 days a year for tests, inspection and the December trial. Orders go out on July 1 and vendors keep their quoted delivery times. The heat recovery vendor will work December 25 to 27; it has not yet said so. Every figure can be followed in the attached workbook.

## Operating\_Instruction\_Steam\_Water\_Air.docx

[Open the file](output/Operating_Instruction_Steam_Water_Air.docx) · Word document, 40 KB

**OPERATING INSTRUCTION: STEAM, HOT WATER AND PLANT AIR**

**In force Monday, May 4, 2026.** For boiler operators and floor leads. Replaces sections 1 to 4 of SOP-14 Rev 3, and "Loss of one boiler" in section 5. The rest of SOP-14 stands. This sheet will be reissued in August (one compressor) and December (heat recovery).

| **Running (Mon to Sat, 04:00 to 20:00)**                                                                                                                               | **Plant down (nights, Sundays, holidays)**                                                                                                                                                                                                                                                        |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **B-1** at 125 psig. **B-2** off and cold, once released (see box). **MSV-1 and MSV-2** open. **AC-1 and AC-2** on at **100 psig**, AV-1 open. Tank 150 F, wash 162 F. | **B-1** at 125 psig in AUTO. **MSV-1 stays OPEN: it feeds the dock heaters.** **MSV-2 shut.** **Dock compressor (5 HP) tagged "in service":** it stays on, AC-1 and AC-2 off, AV-1 shut. **Not tagged: AC-1 on, AV-1 OPEN,** AC-2 off. Sprinkler valve FP-2 and the pit diverter always need air. |

**Morning**

| **Time** | **Who**     | **Do this**                                                                                                                                                                                                                       |
|----------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 02:30    | Operator    | Check water levels, blow down gauge glasses, confirm B-1 at 125 psig. Read the dock compressor gauge: if it is in service and **below 60 psig, start AC-1 and open AV-1 now.** Log readings.                                      |
| 02:40    | Operator    | Check that HWG-1 and all five ironer steam valves are shut. Open the **seven drip leg cocks** on the mezzanine walk. Gloves and face shield: they will blow hot water and steam.                                                  |
| 02:45    | Operator    | Crack the **1 in bypass** at MSV-2. Never open MSV-2 onto a cold line. If pipes bang: shut it, drain, start again.                                                                                                                |
| 03:05    | Operator    | All seven cocks blow dry steam and the bypass is quiet: shut the cocks, open MSV-2 **slowly**, shut the bypass.                                                                                                                   |
| 03:10    | Operator    | Open IR-1 to IR-5 steam valves one at a time, slowly. All open by 03:15: they need 45 minutes. Take most care with IR-3 and IR-4: each has a plugged trap and may hold water.                                                     |
| 03:15    | Operator    | Open HWG-1 steam **slowly** to **two-thirds** (plugged trap here too). Tank at 150 F by 04:00, also on Mondays.                                                                                                                   |
| 03:25    | Operator    | Start AC-1 and AC-2 (AC-1 may already be on) at 100 psig. Open AV-1 slowly if it is shut.                                                                                                                                         |
| 03:30    | Floor leads | Lights on. Walk ironers and tunnels. No bag goes up until the sling rail lift reads **85 psig**. If low, see Low air.                                                                                                             |
| 04:00    | Both        | Leads start tunnels and all five ironers. Operator opens injection to both tunnels. HWG-1 stays at two-thirds.                                                                                                                    |
| 05:00    | Both        | Operator: open HWG-1 to **four-fifths in small steps, only while the header holds 120 psig**; fully once the tank is back at 150 F (1 to 2 hours). Log readings. Leads: **read the sling rail lift again** at full load: 85 psig. |

**Running late?** Ironers first, then the tank. Start at 04:00 regardless; injection holds the wash at 162 F. **Header below 115 psig, at any hour:** operator cuts HWG-1 to one-third until it recovers. **Below 105:** floor lead also holds Ironer 5, as now.

**Low air, lift below 85 psig:** no bags up. Operator raises AC-1 and AC-2 by 2 psig at a time, 110 at most, until it reads 85, and calls J. Huang.

**After two or more days closed:** operator comes in at 02:00 and does every step from 02:30 to 03:15 half an hour earlier.

**Evening**

| **Time** | **Who**     | **Do this**                                                                                                                                                                                                                      |
|----------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 20:00    | Both        | Leads stop tunnels, lower the sling rail, leave no bag on air. Operator shuts HWG-1 steam and injection.                                                                                                                         |
| 20:15    | Floor leads | Raise rolls, stop drives, then **shut the steam valve at each ironer** (new). Tell the operator the floor is clear.                                                                                                              |
| 20:20    | Operator    | Shut MSV-2 slowly and check its bypass is shut. **Leave MSV-1 open.**                                                                                                                                                            |
| 20:25    | Operator    | **Only if the dock compressor is tagged "in service" and its gauge reads 80 psig or more:** stop AC-1 and AC-2, shut AV-1. **Not tagged, or below 80: stop AC-2 only. Leave AC-1 on, AV-1 OPEN.** Tagged but low: call J. Ortiz. |
| 20:30    | Both        | Leads: lights off. Operator: B-1 in AUTO at 125. Log readings, **lowest header psig and any B-2 steam since 04:00** (trend).                                                                                                     |

**Nobody on site**

Security checks at 08:00 and 20:00 on Sundays and holidays: B-1 pressure, water level lights, and air. Dock compressor in service: read its gauge; zero on the plant air header is then normal. Not in service: read the plant air header. **Either one below 60 psig: call the on-call phone at once;** on-call starts AC-1 (AC-2 if it will not run) and opens AV-1. **Any B-1 alarm: on-call comes in at once.**

**If B-1 trips**

Once B-2 is off it will **not** pick up by itself. **Operator:** tell the floor leads, shut HWG-1 and injection, reset B-1. **Floor leads: stop both tunnels at once. Restart only when the wash zones are back at 162 F.** Hold loads caught inside for D. Reed to decide. **B-1 not firing in 20 minutes: call the Chief Engineer and bring up B-2.** It needs 5 hours from cold. It is laid up full of water, valves shut, so:

> **1. Open the vent on B-2 first.** Drain to normal working level and blow down the glass to prove it. Never fire with no water showing.
>
> **2.** Open its feed valve. Check that feedwater goes in and the level holds.
>
> **3.** Fire on **low fire only**, vent open. Shut the vent when it blows steady steam.
>
> **4.** At header pressure, open its steam valve **slowly**. If the header has gone cold, shut MSV-2 first, then warm the plant as from 02:40.

Same steps to fire B-2 the day before any planned work on B-1, and once a month as a test. Then lay it up again (see B-2 box).

**Before first use**

| **Air.** J. Ortiz tags the dock compressor "in service" only when the check valve is tested, a low-air signal to the on-call phone is confirmed and the sprinkler contractor and insurer have accepted it. Until then AC-1 on and AV-1 open, day and night. | **B-2.** Keep hot through Monday, May 11. C. Wheeler releases it that evening only if, **at all times from 04:00 to 20:00 since May 5,** it made no steam and the header stayed at 115 psig or more. If not, keep it hot and call J. Huang. Same test Dec 7 to 12: fire it Dec 5. **To lay up:** burner off, steam valve shut, vent open once below 5 psig. When cold, fill with treated water, then shut vent and feed valve. | **May 4 only.** Steam and air will already be on. Set both compressors to 100 psig and begin at 03:15. First shutdown is that evening. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|

**Do not** lower B-1 pressure (ironers slow down), turn down the tank, or run production on one air compressor until the leaks are repaired.

Approved, C. Wheeler, Chief Engineer: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Reviewed, D. Reed, Production: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
