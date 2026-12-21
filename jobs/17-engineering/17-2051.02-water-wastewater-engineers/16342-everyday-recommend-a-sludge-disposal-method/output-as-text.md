# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lamarsh\_Creek\_sludge\_cost\_workbook.xlsx

[Open the file](output/Lamarsh_Creek_sludge_cost_workbook.xlsx) · Excel workbook, 50 KB

**Sheet: Summary**

| What each choice costs and whether it works |   |   |   |   |   |
|---|---|---|---|---|---|
| Lamarsh Creek Sanitary District. Every figure here is calculated from the other tabs. |   |   |   |   |   |
| Sludge, gallons a year | 2263000 |   |   |   |   |
| Average solids (%) | 2.0506 |   |   |   |   |
| Dry tons a year | 193.512 |   |   |   |   |
| Cake, wet tons a year | 1102.63 |   |   |   |   |
| Choice | Full-year cost | Cost per dry ton | Compared with renewing (1) | Crew hours pressing | Can we do it? |
| 1. Cake to Cedar Fork, renewed | 162455 | 839.509 | 0 | 660.5 | Yes. Every month's cake was over Cedar Fork's 15% solids floor. |
| 2. Liquid to farm ground | 265804 | 1373.58 | 103349 | 0 | Storage works with the temporary tank. Not enough ground for a full year in 2027. Not enough in 2028. |
| 3. Cake to farm ground | 124147 | 641.546 | -38308.2 | 765.5 | Yes. Beds hold 180 days against 158 needed, and there is ground for 2027 and 2028. |
| 3. With Cedar Fork kept as backup (recommended) | 125297 | 647.489 | -37158.2 | 765.5 | Yes. Beds hold 180 days against 158 needed, and there is ground for 2027 and 2028. |
| 4. Liquid to Mid-Illinois | 170898 | 883.139 | 8442.99 | 0 | Yes. 378 loads a year, and the tank rides out a 14-day shutdown. |
| For reference: today's agreement | 133433 | 689.532 | -29022.3 | 660.5 | Ends September 30, 2026. |
| Cheapest mix tested | 139358 | 720.15 | -23097.3 |   | No mix beats choice 3. See Mixes. |
| Cedar Fork needs written notice by | 2026-07-02 |   |   |   |   |
| Tab | What it holds |   |   |   |   |
| Inputs | Prices, plant figures, permit limits and lab results. Change the yellow cells. |   |   |   |   |
| Log | The 12-month sludge log, dry tons and volatile solids reduction. |   |   |   |   |
| Costs | Each choice, line by line. |   |   |   |   |
| Mixes | Six combinations. |   |   |   |   |
| Storage | Days of storage and how full the beds get. |   |   |   |   |
| Fields | Acres, rates and which field gets what, 2027 and 2028. |   |   |   |   |
| Permit | Pathogen, vector and metals checks. |   |   |   |   |
| What-ifs | Missed windows, break-even prices, three-year totals. |   |   |   |   |
| Tickets | Scale tickets behind the log. |   |   |   |   |

**Sheet: Inputs**

| Inputs: change the yellow cells |   |   |   |   |
|---|---|---|---|---|
| Prices, plant figures and permit limits. The sludge log has its own tab, and field data is on Fields. |   |   |   |   |
| Item | Value | Unit | Where it came from | Name in formulas |
| Pressing |   |   |   |   |
| Operator rate, loaded | 41.5 | \$/hour | Jean's notes, 6/4/26 | OperatorRate |
| Setup and washdown | 1.5 | hours/press day | Jean's notes, 6/4/26 | SetupHours |
| Polymer, delivered | 13.9 | \$/gal | Jean's notes, 6/4/26 | PolymerPrice |
| Power and wash water | 9 | \$/press hour | Jean's notes, 6/4/26 | PowerWater |
| Belts and parts, if we press at all | 7200 | \$/year | Jean's notes, 6/4/26 | BeltsParts |
| Skid steer time, when cake goes to the beds | 1 | hour/press day | Jean's notes, 6/4/26 | SkidHours |
| Cedar Fork |   |   |   |   |
| Tipping today | 49.5 | \$/wet ton | Cedar Fork letter, 5/20/26 | CedarTipNow |
| Roll-off haul today | 360 | \$/load | Cedar Fork letter, 5/20/26 | CedarHaulNow |
| Tipping on renewal | 68 | \$/wet ton | Cedar Fork letter, 5/20/26 | CedarTip |
| Environmental and fuel charge | 0.065 | of tipping | Cedar Fork letter, 5/20/26 | CedarFuel |
| Roll-off haul on renewal | 410 | \$/load | Cedar Fork letter, 5/20/26 | CedarHaul |
| Gate tipping, no agreement | 84 | \$/wet ton | Cedar Fork letter, 5/20/26 | CedarGate |
| Profile and TCLP | 1150 | \$/year | Cedar Fork letter, 5/20/26 (last year's cost) | CedarProfile |
| Increase each October 1 | 0.04 | per year | Cedar Fork letter, 5/20/26. Assumed to apply to tipping and haul | CedarEsc |
| Agreement end date | 2026-09-30 |   | Cedar Fork letter, 5/20/26 | CedarEnd |
| Notice required | 90 | days | Cedar Fork letter, 5/20/26 | CedarNotice |
| Spoon River |   |   |   |   |
| Cake: load, haul, spread, disk in | 52 | \$/wet ton | Spoon River quote Q-26-058 | SpoonCake |
| Liquid: pump, haul, inject | 0.058 | \$/gal | Spoon River quote Q-26-058 | SpoonLiquid |
| Mobilization, cake | 3500 | \$/event | Spoon River quote Q-26-058 | MobCake |
| Mobilization, liquid | 4500 | \$/event | Spoon River quote Q-26-058 | MobLiquid |
| Events a year | 2 | events | Spoon River quote Q-26-058 | Events |
| Site paperwork | 2800 | \$/year | Spoon River quote Q-26-058 | SitePaper |
| Temporary tank rent | 8900 | \$/month | Spoon River quote Q-26-058 | TankRent |
| Temporary tank setup and teardown | 14000 | \$ one time | Spoon River quote Q-26-058 | TankSetup |
| Temporary tank size | 650000 | gal | Spoon River quote Q-26-058 | TempTankGal |
| Liquid haul to Mid-Illinois | 235 | \$/load | Spoon River quote Q-26-058 | MidHaul |
| Tanker size | 6000 | gal/load | Spoon River quote Q-26-058 | TankerGal |
| Liquid, most per acre per pass | 13000 | gal/acre | Spoon River quote Q-26-058 | LiquidPass |
| Liquid, most passes per crop year | 2 | passes | Spoon River quote Q-26-058 | LiquidPasses |
| Spreader range, low | 8 | wet tons/acre | Spoon River quote Q-26-058 | SpreadLow |
| Spreader range, high | 35 | wet tons/acre | Spoon River quote Q-26-058 | SpreadHigh |
| Increase each October 1, at most | 0.03 | per year | Spoon River quote Q-26-058 | SpoonEsc |
| Fall window opens | 2026-10-15 |   | Spoon River quote Q-26-058 | FallOpen |
| Fall window closes | 2026-11-30 |   | Spoon River quote Q-26-058 | FallClose |
| Spring window opens | 2027-04-01 |   | Spoon River quote Q-26-058 | SpringOpen |
| Spring window closes | 2027-05-10 |   | Spoon River quote Q-26-058 | SpringClose |
| Mid-Illinois |   |   |   |   |
| Receiving, up to the solids break | 0.036 | \$/gal | Mid-Illinois rate sheet HW-26 | MidLow |
| Receiving, over the solids break | 0.052 | \$/gal | Mid-Illinois rate sheet HW-26 | MidHigh |
| Solids break | 2.5 | % TS | Mid-Illinois rate sheet HW-26 | MidBreak |
| Discharge permit | 600 | \$/year | Mid-Illinois rate sheet HW-26 | MidPermit |
| Load limit | 3 | loads/day | Mid-Illinois rate sheet HW-26 | MidLoadsDay |
| Longest past suspension | 14 | days | Mid-Illinois rate sheet HW-26 | MidSuspend |
| Lab and storage |   |   |   |   |
| Extra lab work for land application | 1950 | \$/year | Jean's notes, 6/4/26 | LandLab |
| Sludge storage tank | 385000 | gal usable | Jean's notes, 6/4/26 | TankGal |
| Drying beds in use | 3 | beds | Jean's notes, 6/4/26 | Beds |
| Bed width | 24 | ft | Jean's notes, 6/4/26 | BedWidth |
| Bed length | 80 | ft | Jean's notes, 6/4/26 | BedLength |
| Stack depth allowed | 3 | ft | Permit, condition 9 | BedDepth |
| Cake weight | 1700 | lb/cubic yard | Jean's notes, 6/4/26 (a few buckets) | CakeDensity |
| Permit |   |   |   |   |
| Shortest storage allowed | 150 | days | Permit, condition 9 | MinStorageDays |
| Lowest soil pH | 6.5 |   | Permit, condition 7 | MinpH |

… (16 more rows in the original file)

**Sheet: Log**

| Sludge log, June 2025 to May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow columns are copied from the District log. To run a different year, type over them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Digested sludge to press (gal) | Digested TS (%) | WAS to digester, VS (% of TS) | Digested VS (% of TS) | Digester temp (°C) | Press days | Press run hours | Polymer (gal) | Cake TS (%) | Cake loads | Cake hauled (wet tons) | Dry tons to press | Dry tons in cake | Volatile solids reduction | Tons on scale tickets |
| 2025-06-01 | 196500 | 2.08 | 78.4 | 71.6 | 20 | 9 | 45 | 73 | 16.9 | 7 | 95.07 | 17.0436 | 16.0668 | 0.3054 | 95.07 |
| 2025-07-01 | 188200 | 2.14 | 77.9 | 70.4 | 22 | 9 | 43 | 73 | 17.2 | 6 | 91.69 | 16.7946 | 15.7707 | 0.3253 | 91.69 |
| 2025-08-01 | 181600 | 2.19 | 77.6 | 70.1 | 23 | 8 | 39.5 | 74 | 17.4 | 6 | 90.78 | 16.5843 | 15.7957 | 0.3232 | 90.78 |
| 2025-09-01 | 179400 | 2.16 | 77.8 | 70.5 | 21 | 8 | 39.5 | 67 | 17.3 | 6 | 88.03 | 16.1589 | 15.2292 | 0.3181 | 88.03 |
| 2025-10-01 | 184900 | 2.11 | 78.1 | 71 | 18 | 9 | 41.5 | 69 | 16.9 | 6 | 91.08 | 16.2688 | 15.3925 | 0.3135 | 91.08 |
| 2025-11-01 | 180300 | 2.04 | 78.6 | 72.2 | 15 | 8 | 39 | 68 | 16.5 | 6 | 87.38 | 15.3378 | 14.4177 | 0.2929 | 87.38 |
| 2025-12-01 | 188700 | 1.98 | 79 | 73.4 | 12 | 9 | 41.5 | 68 | 16.1 | 6 | 91.09 | 15.5802 | 14.6655 | 0.2665 | 91.09 |
| 2026-01-01 | 190800 | 1.92 | 79.3 | 74.1 | 10 | 9 | 43.5 | 66 | 15.8 | 6 | 91.92 | 15.2762 | 14.5234 | 0.2532 | 91.92 |
| 2026-02-01 | 178500 | 1.94 | 79.4 | 74.3 | 9 | 8 | 39.5 | 61 | 15.7 | 6 | 86.27 | 14.4403 | 13.5444 | 0.2499 | 86.27 |
| 2026-03-01 | 201300 | 1.97 | 79.1 | 73.8 | 11 | 10 | 44 | 73 | 16 | 7 | 98.39 | 16.5366 | 15.7424 | 0.2557 | 98.39 |
| 2026-04-01 | 199200 | 2.02 | 78.7 | 72.6 | 14 | 9 | 45 | 69 | 16.4 | 7 | 96.25 | 16.7794 | 15.785 | 0.2829 | 96.25 |
| 2026-05-01 | 193600 | 2.07 | 78.3 | 71.8 | 17 | 9 | 42 | 71 | 16.8 | 6 | 94.68 | 16.7114 | 15.9062 | 0.2944 | 94.68 |
| Year | 2263000 | 2.0506 |   |   |   | 105 | 503 | 832 | 16.5821 | 75 | 1102.63 | 193.512 | 182.839 | 0.3253 | 1102.63 |
| Dry tons = gallons × 8.34 × %TS ÷ 2,000. Cost per dry ton everywhere in this workbook uses dry tons to the press (column M), so liquid and cake are compared on the same sludge. Over these 12 months the cake held about 94% of those dry tons. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Volatile solids reduction uses the Van Kleeck formula. The year line shows the best month. The C and J year figures are weighted averages. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monthly tons match the scale tickets in every month when column Q is zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Costs**

| Cost of each choice, full year from October 1, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Year one prices on 12 months of sludge. The District's own labor is included. |   |   |   |   |   |   |   |
| Item | Today's agreement | 1. Cake to Cedar Fork, renewed | 2. Liquid to farm ground | 3. Cake to farm ground | 3. With Cedar Fork kept as backup | 4. Liquid to Mid-Illinois | No agreement: all cake at gate price |
| Pressing |   |   |   |   |   |   |   |
| Press operator | 27410.8 | 27410.8 | 0 | 27410.8 | 27410.8 | 0 | 27410.8 |
| Polymer | 11564.8 | 11564.8 | 0 | 11564.8 | 11564.8 | 0 | 11564.8 |
| Power and wash water | 4527 | 4527 | 0 | 4527 | 4527 | 0 | 4527 |
| Belts and parts | 7200 | 7200 | 0 | 7200 | 7200 | 0 | 7200 |
| Skid steer time, cake to beds | 0 | 0 | 0 | 4357.5 | 4357.5 | 0 | 0 |
| Cedar Fork |   |   |   |   |   |   |   |
| Tipping | 54580.2 | 74978.8 | 0 | 0 | 0 | 0 | 92620.9 |
| Environmental and fuel charge | 0 | 4873.62 | 0 | 0 | 0 | 0 | 6020.36 |
| Roll-off haul | 27000 | 30750 | 0 | 0 | 0 | 0 | 30750 |
| Profile and TCLP | 1150 | 1150 | 0 | 0 | 1150 | 0 | 1150 |
| Spoon River |   |   |   |   |   |   |   |
| Haul and apply | 0 | 0 | 131254 | 57336.8 | 57336.8 | 0 | 0 |
| Mobilization | 0 | 0 | 9000 | 7000 | 7000 | 0 | 0 |
| Site paperwork | 0 | 0 | 2800 | 2800 | 2800 | 0 | 0 |
| Temporary tank rent, 12 months | 0 | 0 | 106800 | 0 | 0 | 0 | 0 |
| Temporary tank setup and teardown, one time | 0 | 0 | 14000 | 0 | 0 | 0 | 0 |
| Tanker haul to Mid-Illinois | 0 | 0 | 0 | 0 | 0 | 88830 | 0 |
| Mid-Illinois and lab |   |   |   |   |   |   |   |
| Receiving charge | 0 | 0 | 0 | 0 | 0 | 81468 | 0 |
| Discharge permit | 0 | 0 | 0 | 0 | 0 | 600 | 0 |
| Extra lab work for land application | 0 | 0 | 1950 | 1950 | 1950 | 0 | 0 |
| Total for the full year | 133433 | 162455 | 265804 | 124147 | 125297 | 170898 | 181244 |
| Cost per dry ton | 689.532 | 839.509 | 1373.58 | 641.546 | 647.489 | 883.139 | 936.602 |
| Change from renewing with Cedar Fork (1) | -29022.3 | 0 | 103349 | -38308.2 | -37158.2 | 8442.99 | 18788.8 |
| Change from today's agreement | 0 | 29022.3 | 132371 | -9285.92 | -8135.93 | 37465.3 | 47811.1 |
| Outside bills | 82730.2 | 111752 | 265804 | 69086.8 | 70236.8 | 170898 | 130541 |
| District's own pressing and handling cost | 50702.6 | 50702.6 | 0 | 55060.1 | 55060.1 | 0 | 50702.6 |
| Crew hours pressing and handling | 660.5 | 660.5 | 0 | 765.5 | 765.5 | 0 | 660.5 |
| Total once the one-time tank setup is paid | 133433 | 162455 | 251804 | 124147 | 125297 | 170898 | 181244 |
| Choice 3 in its plain form is the Spoon River cake quote by itself. The shaded column adds the Cedar Fork waste profile, so a roll-off can still be called at the gate price if the beds fill. That is the recommended version. |   |   |   |   |   |   |   |
| These are full-year costs. In the first contract year the cake still in the beds on September 30, 2027 would be billed that fall, so Spoon River's bills for that year come in lower (see Storage). |   |   |   |   |   |   |   |

**Sheet: Mixes**

| Do any mixes beat the single choices? |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Full year from October 1, 2026. Pressing cost moves with the share pressed. Belts and parts drop out only if pressing stops. |   |   |   |   |   |   |
|   | A. Cake to farm, liquid injected in the windows | B. Cake to farm in fall only, rest to Cedar Fork at gate | C. No pressing: liquid to farm and Mid-Illinois | D. Cedar Fork renewed, liquid injected in the windows | E. Same as D, plus a full tank each window | F. Same as A, plus a full tank each window |
| Where the sludge goes |   |   |   |   |   |   |
| Liquid to farm ground (gal) | 539400 | 0 | 1309400 | 539400 | 1309400 | 1309400 |
| Liquid to Mid-Illinois (gal) | 0 | 0 | 953600 | 0 | 0 | 0 |
| Share of sludge pressed | 0.7616 | 1 | 0 | 0.7616 | 0.4214 | 0.4214 |
| Cake to farm ground (wet tons) | 839.811 | 685.982 | 0 | 0 | 0 | 464.635 |
| Cake to Cedar Fork (wet tons) | 0 | 416.647 | 0 | 839.811 | 464.635 | 0 |
| Cost |   |   |   |   |   |   |
| Press operator, polymer, power and water | 33133.4 | 43502.6 | 0 | 33133.4 | 18331.4 | 18331.4 |
| Belts and parts | 7200 | 7200 | 0 | 7200 | 7200 | 7200 |
| Skid steer time | 3318.86 | 2710.94 | 0 | 0 | 0 | 1836.2 |
| Spoon River, cake | 43670.2 | 35671.1 | 0 | 0 | 0 | 24161 |
| Spoon River, liquid | 31285.2 | 0 | 75945.2 | 31285.2 | 75945.2 | 75945.2 |
| Mobilization | 16000 | 3500 | 9000 | 9000 | 9000 | 16000 |
| Site paperwork and lab | 4750 | 4750 | 4750 | 4750 | 4750 | 4750 |
| Cedar Fork tipping, charge and haul | 0 | 48892.7 | 0 | 84239.7 | 46606.5 | 0 |
| Cedar Fork profile | 0 | 1150 | 0 | 1150 | 1150 | 0 |
| Mid-Illinois haul, receiving and permit | 0 | 0 | 72294.6 | 0 | 0 | 0 |
| Total for the full year | 139358 | 147377 | 161990 | 170758 | 162983 | 148224 |
| Cost per dry ton | 720.15 | 761.592 | 837.105 | 882.417 | 842.238 | 765.967 |
| More than choice 3 with the backup | 14060.9 | 22080.5 | 36693 | 45461.5 | 37686.3 | 22927 |
| Corn acres needed for a full year | 54.3252 | 27.4283 | 50.3615 | 20.7462 | 50.3615 | 68.9395 |
| Corn acres open for 2027 | 59.4 | 59.4 | 59.4 | 59.4 | 59.4 | 59.4 |
| Liquid injected in the windows is taken as the sludge made while a window is open. A full tank each window adds two fills of the storage tank. The temporary tank is left out of every mix because its rent alone is more than any saving. |   |   |   |   |   |   |
| Why mixing does not help: at the margin, injecting a dry ton as liquid costs more than pressing it and spreading the cake (below), and each extra material or outlet brings its own mobilization or permit fee. |   |   |   |   |   |   |
| Cake cannot be split between Cedar Fork's renewal price and farm ground, because the agreement takes all dewatered sludge. Mix B therefore uses the gate price. |   |   |   |   |   |   |
| C and E would also need IEPA to accept the storage tank by itself as enough storage for the part that goes to farm ground. F needs more corn ground than is open in 2027. |   |   |   |   |   |   |
| Cost of one more dry ton by each route, fees aside |   |   |   |   |   |   |
| Press and spread cake on farm ground | 543.619 |   |   |   |   |   |
| Inject as liquid on farm ground | 678.273 |   |   |   |   |   |
| Press and haul to Cedar Fork, renewed | 796.359 |   |   |   |   |   |
| Truck as liquid to Mid-Illinois | 879.026 |   |   |   |   |   |

**Sheet: Storage**

| Storage: can the beds hold the cake between spreading seasons? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Cake goes to the beds from October 1, 2026. Not before, because the current Cedar Fork agreement takes all cake through September 30. |   |   |   |   |   |   |   |   |
| Storage needed under permit condition 9 |   |   |   |   |   |   |   |   |
| Gap from spring close to fall opening |   |   |   | 158 | days |   |   |   |
| Gap from fall close to spring opening |   |   |   | 122 | days |   |   |   |
| Days of storage required |   |   |   | 158 | days |   |   |   |
| Cake in Drying Beds 1, 2 and 3 (choice 3) |   |   |   |   |   |   |   |   |
| Bed volume |   |   |   | 640 | cubic yards |   |   |   |
| Bed capacity |   |   |   | 544 | wet tons |   |   |   |
| Cake needed for the required days |   |   |   | 477.303 | wet tons |   |   |   |
| Days the beds can hold |   |   |   | 180.078 | days |   |   |   |
| Meets the permit? |   |   |   | Yes |   |   |   |   |
| Liquid (choices 2 and 4) |   |   |   |   |   |   |   |   |
| Days in the storage tank alone |   |   |   | 62.0968 | days |   |   |   |
| Days with the temporary tank |   |   |   | 166.935 | days |   |   |   |
| Choice 2 needs the temporary tank? |   |   |   | Yes |   |   |   |   |
| Choice 2 meets the permit with it? |   |   |   | Yes |   |   |   |   |
| Cake in the beds over the first 20 months |   |   |   |   |   |   |   |   |
| Period | From | Through | Days | Cake made (wet tons) | In beds before spreading | Spread (wet tons) | Left in beds | Beds full before spreading |
| October 2026 (part) | 2026-10-01 | 2026-10-14 | 14 | 41.1329 | 41.1329 | 0 | 41.1329 | 0.0756 |
| October 2026 (part) | 2026-10-15 | 2026-10-31 | 17 | 49.9471 | 91.08 | 0 | 91.08 | 0.1674 |
| November 2026 | 2026-11-01 | 2026-11-30 | 30 | 87.38 | 178.46 | 178.46 | 0 | 0.3281 |
| December 2026 | 2026-12-01 | 2026-12-31 | 31 | 91.09 | 91.09 | 0 | 91.09 | 0.1674 |
| January 2027 | 2027-01-01 | 2027-01-31 | 31 | 91.92 | 183.01 | 0 | 183.01 | 0.3364 |
| February 2027 | 2027-02-01 | 2027-02-28 | 28 | 86.27 | 269.28 | 0 | 269.28 | 0.495 |
| March 2027 | 2027-03-01 | 2027-03-31 | 31 | 98.39 | 367.67 | 0 | 367.67 | 0.6759 |
| April 2027 | 2027-04-01 | 2027-04-30 | 30 | 96.25 | 463.92 | 463.92 | 0 | 0.8528 |
| May 2027 (part) | 2027-05-01 | 2027-05-10 | 10 | 30.5419 | 30.5419 | 30.5419 | 0 | 0.0561 |
| May 2027 (part) | 2027-05-11 | 2027-05-31 | 21 | 64.1381 | 64.1381 | 0 | 64.1381 | 0.1179 |
| June 2027 | 2027-06-01 | 2027-06-30 | 30 | 95.07 | 159.208 | 0 | 159.208 | 0.2927 |
| July 2027 | 2027-07-01 | 2027-07-31 | 31 | 91.69 | 250.898 | 0 | 250.898 | 0.4612 |
| August 2027 | 2027-08-01 | 2027-08-31 | 31 | 90.78 | 341.678 | 0 | 341.678 | 0.6281 |
| September 2027 | 2027-09-01 | 2027-09-30 | 30 | 88.03 | 429.708 | 0 | 429.708 | 0.7899 |
| October 2027 (part) | 2027-10-01 | 2027-10-14 | 14 | 41.1329 | 470.841 | 0 | 470.841 | 0.8655 |
| October 2027 (part) | 2027-10-15 | 2027-10-31 | 17 | 49.9471 | 520.788 | 520.788 | 0 | 0.9573 |
| November 2027 | 2027-11-01 | 2027-11-30 | 30 | 87.38 | 87.38 | 87.38 | 0 | 0.1606 |
| December 2027 | 2027-12-01 | 2027-12-31 | 31 | 91.09 | 91.09 | 0 | 91.09 | 0.1674 |
| January 2028 | 2028-01-01 | 2028-01-31 | 31 | 91.92 | 183.01 | 0 | 183.01 | 0.3364 |
| February 2028 | 2028-02-01 | 2028-02-29 | 29 | 86.27 | 269.28 | 0 | 269.28 | 0.495 |
| March 2028 | 2028-03-01 | 2028-03-31 | 31 | 98.39 | 367.67 | 0 | 367.67 | 0.6759 |
| April 2028 | 2028-04-01 | 2028-04-30 | 30 | 96.25 | 463.92 | 463.92 | 0 | 0.8528 |
| May 2028 (part) | 2028-05-01 | 2028-05-10 | 10 | 30.5419 | 30.5419 | 30.5419 | 0 | 0.0561 |
| Totals used on other tabs |   |   |   |   |   |   |   |   |
| Cake for the 2027 crop (made Oct 1, 2026 to May 10, 2027) |   |   |   | 672.922 | wet tons |   |   |   |
| of that, spread in fall 2026 |   |   |   | 178.46 | wet tons |   |   |   |
| of that, spread in spring 2027 |   |   |   | 494.462 | wet tons |   |   |   |
| Cake for the 2028 crop (made May 11, 2027 to May 10, 2028) |   |   |   | 1102.63 | wet tons |   |   |   |
| Fullest the beds get, just before fall spreading opens |   |   |   | 470.841 | wet tons |   |   |   |
| In beds on September 30, 2027, billed after the first contract year |   |   |   | 429.708 | wet tons |   |   |   |
| Made by March 31, 2027 if fall 2026 were skipped |   |   |   | 546.13 | wet tons |   |   |   |
| Made from spring 2027 close to spring 2028 opening (fall missed) |   |   |   | 975.838 | wet tons |   |   |   |
| Made from fall 2026 close to fall 2027 opening (spring missed) |   |   |   | 965.303 | wet tons |   |   |   |
| Green rows are when the beds are emptied, at the end of each period shown. Fall 2026 is one visit in November because the new cake has to be sampled first. After that the table assumes two visits in each window. If a window on Inputs moves, change the typed dates here too. |   |   |   |   |   |   |   |   |

**Sheet: Fields**

| Fields: what can be used, how much per acre, and for which crop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Field data from the Spoon River screening sheet, rev. 6/1/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen each dry ton supplies in the first year |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cake, disked in the same day |   |   |   |   | 35.7 | lb per dry ton |   |   |   |   |   |   |   |   |
| Liquid, injected |   |   |   |   | 48.8 | lb per dry ton |   |   |   |   |   |   |   |   |
| Liquid at the most gallons per acre |   |   |   |   | 108.993 | lb nitrogen per acre |   |   |   |   |   |   |   |   |
| Field data (yellow cells can be changed) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Landowner | Gross acres | Stream setback | Well setback | Dwelling setback | Usable acres | Steepest slope (%) | Soil pH | Crop 2027 | Crop 2028 | Corn N program (lb/ac) | Starter N (lb/ac) | Nitrogen room (lb/ac) | Soil and slope OK? |
| H-1 | Linda Howard | 38.5 | 0 | 0.8 | 1.8 | 35.9 | 2 | 6.7 | Corn | Soybeans | 180 | 30 | 150 | Yes |
| H-2 | Linda Howard | 29 | 5.5 | 0 | 0 | 23.5 | 5 | 6.6 | Corn | Soybeans | 200 | 30 | 170 | Yes |
| H-3 | Linda Howard | 22 | 0 | 0 | 0.9 | 21.1 | 2 | 6.8 | Soybeans | Corn | 180 | 30 | 150 | Yes |
| G-1 | Jeremy Guzman | 41 | 0 | 1.1 | 2.3 | 37.6 | 2 | 6.5 | Soybeans | Corn | 180 | 40 | 140 | Yes |
| G-2 | Jeremy Guzman | 24 | 1.7 | 0 | 0.6 | 21.7 | 6 | 5.8 | Corn | Soybeans | 180 | 40 | 140 | No, pH |
| 2027 crop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Can it be used? | Usable acres | Carry-over credit (lb/ac) | Cake (dry tons/ac) | Cake (wet tons/ac) | Fits the spreader? | Cake field can take (wet tons) | Liquid (gal/ac) | Liquid field can take (gal) | Cake planned (wet tons) | Acres needed | Full year's cake (wet tons) | Acres for a full year | Phosphorus (lb P/ac) |
| H-1 | Yes | 35.9 | 0 | 4.2017 | 25.01 | Yes | 897.859 | 26000 | 933400 | 672.922 | 26.9061 | 897.859 | 35.9 | 190.756 |
| H-2 | Yes | 23.5 | 0 | 4.7619 | 28.3447 | Yes | 666.1 | 26000 | 611000 | 0 | 0 | 204.771 | 7.2243 | 216.19 |
| H-3 | No, soybeans | 0 | 0 | 0 | 0 | – | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| G-1 | No, soybeans | 0 | 0 | 0 | 0 | – | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| G-2 | No, pH | 0 | 0 | 0 | 0 | – | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total |   | 59.4 |   |   |   |   | 1563.96 |   | 1544400 | 672.922 | 26.9061 | 1102.63 | 43.1243 |   |
| Enough ground for a full year's cake? |   |   |   |   |   |   | Yes |   |   |   |   |   |   |   |
| Enough ground for a full year's liquid? |   |   |   |   |   |   |   |   | No |   |   |   |   |   |
| 2028 crop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Can it be used? | Usable acres | Carry-over credit (lb/ac) | Cake (dry tons/ac) | Cake (wet tons/ac) | Fits the spreader? | Cake field can take (wet tons) | Liquid (gal/ac) | Liquid field can take (gal) | Cake planned (wet tons) | Acres needed | Full year's cake (wet tons) | Acres for a full year | Phosphorus (lb P/ac) |
| H-1 | No, soybeans | 0 | 0 | 0 | 0 | – | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H-2 | No, soybeans | 0 | 0 | 0 | 0 | – | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H-3 | Yes | 21.1 | 0 | 4.2017 | 25.01 | Yes | 527.711 | 26000 | 548600 | 527.711 | 21.1 | 527.711 | 21.1 | 190.756 |
| G-1 | Yes | 37.6 | 0 | 3.9216 | 23.3427 | Yes | 877.684 | 26000 | 977600 | 574.919 | 24.6295 | 574.919 | 24.6295 | 178.039 |
| G-2 | No, pH | 0 | 0 | 0 | 0 | – | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total |   | 58.7 |   |   |   |   | 1405.4 |   | 1526200 | 1102.63 | 45.7295 | 1102.63 | 45.7295 |   |
| Enough ground for a full year's cake? |   |   |   |   |   |   | Yes |   |   |   |   |   |   |   |
| Enough ground for a full year's liquid? |   |   |   |   |   |   |   |   | No |   |   |   |   |   |
| Notes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen room is the corn program less the starter the farmer will still apply. Rates are set in dry tons. The wet rate moves with cake solids, so reset it from each season's lab results before spreading. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Planned tons fill H-1 first (flat, soybean stubble, no stream, closest) and then H-2. For 2028 they fill H-3 first and then G-1, whose pH is right at the limit. The order is typed into columns K and M. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For the 2027 crop, the cake on hand is only what is made from October 1, 2026 to May 10, 2027. The full-year columns show the same fields with 12 months of cake. Liquid made in that same first season would fit on H-1 and H-2, but a full year of it does not, in 2027 or 2028. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G-2 stays out until it is limed and retests at pH 6.5 or better. The permit page we have sets no phosphorus limit. Column O is there so the soil tests can be watched. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Permit**

| Permit checks on the May 2026 lab results |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Permit 2024-SC-67418 special conditions and lab report 26-05-1187. |   |   |   |   |   |   |   |   |   |
| Pathogens: Class B, geometric mean of seven grabs (MPN per g TS) |   |   |   |   |   |   |   |   |   |
| Material | May 4 | May 5 | May 7 | May 8 | May 11 | May 13 | May 15 | Geometric mean | Under the limit? |
| Liquid | 612000 | 388000 | 1140000 | 295000 | 860000 | 447000 | 1720000 | 656932 | Yes |
| Cake | 405000 | 276000 | 930000 | 188000 | 2400000 | 352000 | 514000 | 505945 | Yes |
| Limit | 2000000 |   |   |   |   |   |   |   |   |
| Vector attraction: one of these has to be met |   |   |   |   |   |   |   |   |   |
| Test | Result | Needed | Met? |   |   |   |   |   |   |
| (a) Volatile solids reduction, best month | 0.3253 | 0.38 | No |   |   |   |   |   |   |
| Volatile solids reduction, worst month | 0.2499 | 0.38 | No |   |   |   |   |   |   |
| (b) Oxygen uptake, mg O2/hr per g TS at 20 °C | 1.8 | 1.5 | No |   |   |   |   |   |   |
| (c) Injection below the surface | Liquid | Inject | Yes |   |   |   |   |   |   |
| (d) Disked in, hours after spreading | 4 | 6 | Yes |   |   |   |   |   |   |
| If (a) and (b) both fail, land application depends on injecting the liquid or disking in the cake. Spoon River quotes both. |   |   |   |   |   |   |   |   |   |
| Metals (mg/kg dry) |   |   |   |   |   |   |   |   |   |
|   | As | Cd | Cu | Pb | Hg | Mo | Ni | Se | Zn |
| Liquid | 6.4 | 1.8 | 628 | 30 | 0.81 | 11 | 23 | 5.4 | 902 |
| Cake | 6.1 | 1.9 | 611 | 32 | 0.84 | 10 | 24 | 5.1 | 886 |
| Monthly average limit | 41 | 39 | 1500 | 300 | 17 | n/a | 420 | 100 | 2800 |
| Ceiling | 75 | 85 | 4300 | 840 | 57 | 75 | 420 | 100 | 7500 |
| Both under every limit? | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| PFAS in the cake (µg/kg dry) |   |   |   |   |   |   |   |   |   |
| PFOS | 7.9 |   |   |   |   |   |   |   |   |
| PFOA | 1.6 |   |   |   |   |   |   |   |   |
| The permit pages we were given set no PFAS limit. |   |   |   |   |   |   |   |   |   |

**Sheet: What-ifs**

| What-ifs: bad weather, price changes and the three-year view |   |   |   |
|---|---|---|---|
| If a spreading window is lost to weather (choice 3 with the backup) |   |   |   |
|   | Fall missed | Spring missed |   |
| Cake made before the next window (wet tons) | 975.838 | 965.303 |   |
| Over what the beds hold, sent to Cedar Fork at gate (wet tons) | 431.838 | 421.303 |   |
| Gate price with fuel charge and haul (\$/wet ton) | 117.348 | 117.348 |   |
| Added cost, less the mobilization not used | 24719.7 | 24031.2 |   |
| Year's cost with that window lost | 150017 | 149328 |   |
| Still under renewing with Cedar Fork by | 12438.5 | 13127 |   |
| Break-even points |   |   |   |
| Cake that could go to the gate before choice 3 costs as much as renewing (wet tons) | 568.621 |   |   |
| Cedar Fork tipping price that would match choice 3 (\$/wet ton) | 36.3572 |   |   |
| Spoon River cake price that would match renewing (\$/wet ton) | 85.6996 |   |   |
| Bed capacity if cake weighs 10% less than Jean measured (wet tons) | 489.6 |   |   |
| Lightest cake that still fits before fall opens (lb per cubic yard) | 1471.38 |   |   |
| Extra cost of a 2028 crop season without field G-1 | 37569.7 |   |   |
| If notice is given and the farm plan falls through |   |   |   |
| All cake at the gate price for a year | 181244 |   |   |
| More than renewing | 18788.8 |   |   |
| Three contract years (outside prices rise each October, District's own costs held flat) |   |   |   |
|   | Renew with Cedar Fork | Choice 3 with backup | Saved |
| Year 1, from October 2026 | 162455 | 125297 | 37158.2 |
| Year 2, from October 2027 | 166879 | 127311 | 39568.2 |
| Year 3, from October 2028 | 171480 | 129385 | 42094.7 |
| Three years | 500814 | 381993 | 118821 |
| First contract year billing under choice 3 |   |   |   |
| Cake in the beds on September 30, 2027 (wet tons) | 429.708 |   |   |
| Spoon River charge that moves to the next contract year | 22344.8 |   |   |
| Cedar Fork notice |   |   |   |
| Written notice has to be in Cedar Fork's hands by | 2026-07-02 |   |   |

**Sheet: Tickets**

| Cedar Fork scale tickets |   |   |   |   |   |
|---|---|---|---|---|---|
| Copied from the District log, used to check the monthly tons. |   |   |   |   |   |
| Date | Ticket no. | Roll-off | Gross (tons) | Tare (tons) | Net (tons) |
| 2025-06-03 | 449022 | RO-114 | 29.59 | 16.44 | 13.15 |
| 2025-06-06 | 449881 | RO-114 | 29.13 | 16.08 | 13.05 |
| 2025-06-11 | 450390 | RO-114 | 30.8 | 16.56 | 14.24 |
| 2025-06-16 | 451190 | RO-127 | 29.83 | 16.12 | 13.71 |
| 2025-06-20 | 451920 | RO-114 | 30.26 | 16.38 | 13.88 |
| 2025-06-25 | 452102 | RO-114 | 30.11 | 16.44 | 13.67 |
| 2025-06-27 | 452604 | RO-114 | 29.87 | 16.5 | 13.37 |
| 2025-07-03 | 452936 | RO-114 | 31.58 | 16.12 | 15.46 |
| 2025-07-09 | 453618 | RO-131 | 30.9 | 16.3 | 14.6 |
| 2025-07-15 | 454493 | RO-127 | 31.23 | 16.5 | 14.73 |
| 2025-07-21 | 454962 | RO-114 | 30.8 | 16 | 14.8 |
| 2025-07-24 | 455438 | RO-131 | 31.93 | 15.92 | 16.01 |
| 2025-07-30 | 455902 | RO-114 | 32.15 | 16.06 | 16.09 |
| 2025-08-05 | 456104 | RO-114 | 31.43 | 16.46 | 14.97 |
| 2025-08-08 | 456901 | RO-114 | 31.98 | 16.5 | 15.48 |
| 2025-08-14 | 457637 | RO-131 | 31.55 | 16.4 | 15.15 |
| 2025-08-19 | 458368 | RO-114 | 32.09 | 16.4 | 15.69 |
| 2025-08-25 | 459051 | RO-114 | 31.61 | 16.28 | 15.33 |
| 2025-08-28 | 459358 | RO-127 | 30.22 | 16.06 | 14.16 |
| 2025-09-04 | 460138 | RO-131 | 30.72 | 16.12 | 14.6 |
| 2025-09-09 | 461004 | RO-131 | 31.95 | 16.52 | 15.43 |
| 2025-09-15 | 461813 | RO-114 | 30.28 | 15.96 | 14.32 |
| 2025-09-18 | 462091 | RO-114 | 30.14 | 15.92 | 14.22 |
| 2025-09-24 | 462631 | RO-114 | 31.34 | 16.36 | 14.98 |
| 2025-09-29 | 462933 | RO-114 | 30.76 | 16.28 | 14.48 |
| 2025-10-03 | 463395 | RO-127 | 32.06 | 16.58 | 15.48 |
| 2025-10-09 | 463817 | RO-114 | 31.56 | 15.92 | 15.64 |
| 2025-10-14 | 464530 | RO-114 | 31.04 | 16 | 15.04 |
| 2025-10-20 | 465011 | RO-114 | 31.91 | 16.4 | 15.51 |
| 2025-10-24 | 465113 | RO-127 | 30.89 | 16.26 | 14.63 |
| 2025-10-30 | 465392 | RO-127 | 31.16 | 16.38 | 14.78 |
| 2025-11-04 | 465955 | RO-114 | 30.55 | 16.38 | 14.17 |
| 2025-11-07 | 466114 | RO-131 | 30.26 | 16.26 | 14 |
| 2025-11-12 | 466412 | RO-131 | 31.17 | 16.24 | 14.93 |
| 2025-11-17 | 466770 | RO-131 | 30.76 | 15.96 | 14.8 |
| 2025-11-20 | 467312 | RO-131 | 31.03 | 16.56 | 14.47 |
| 2025-11-25 | 467427 | RO-114 | 31.33 | 16.32 | 15.01 |
| 2025-12-03 | 468117 | RO-114 | 31.47 | 16.26 | 15.21 |
| 2025-12-08 | 468204 | RO-131 | 32.24 | 16.36 | 15.88 |
| 2025-12-12 | 468291 | RO-127 | 31.4 | 16.06 | 15.34 |
| 2025-12-17 | 468987 | RO-114 | 31.02 | 15.92 | 15.1 |
| 2025-12-23 | 469442 | RO-114 | 30.84 | 16.4 | 14.44 |
| 2025-12-30 | 470041 | RO-114 | 31.24 | 16.12 | 15.12 |
| 2026-01-06 | 470550 | RO-127 | 30.72 | 15.92 | 14.8 |
| 2026-01-09 | 470718 | RO-114 | 30.91 | 16.12 | 14.79 |
| 2026-01-15 | 471335 | RO-127 | 31.75 | 16.48 | 15.27 |
| 2026-01-20 | 472080 | RO-127 | 31.91 | 16.2 | 15.71 |
| 2026-01-26 | 472664 | RO-114 | 32.24 | 16.46 | 15.78 |
| 2026-01-29 | 472797 | RO-127 | 31.73 | 16.16 | 15.57 |
| 2026-02-04 | 472873 | RO-131 | 31.12 | 16.04 | 15.08 |
| 2026-02-09 | 473641 | RO-114 | 29.7 | 15.98 | 13.72 |
| 2026-02-12 | 473853 | RO-127 | 30.22 | 16.58 | 13.64 |
| 2026-02-18 | 474451 | RO-127 | 30.61 | 16.5 | 14.11 |
| 2026-02-23 | 474865 | RO-131 | 31.67 | 16.58 | 15.09 |
| 2026-02-26 | 475714 | RO-131 | 30.91 | 16.28 | 14.63 |
| 2026-03-03 | 476309 | RO-127 | 30 | 15.94 | 14.06 |
| 2026-03-09 | 476657 | RO-127 | 29.74 | 16.1 | 13.64 |

… (18 more rows in the original file)

## Lamarsh\_Creek\_sludge\_letter\_to\_board.docx

[Open the file](output/Lamarsh_Creek_sludge_letter_to_board.docx) · Word document, 42 KB

**Grand Prairie Utility Operations, Inc.**

Peoria, Illinois

June 17, 2026

The Board  
Lamarsh Creek Sanitary District  
Mapleton, Illinois

**Re: Where the District’s sludge should go starting October 1, 2026 (for the June 23 meeting)**

Dear Board members,

We recommend that the District keep pressing its sludge and have Spoon River Nutrient Services spread the cake on Linda Howard’s and Jeremy Guzman’s corn ground. A full year would cost about **\$125,300, or \$647 per dry ton**. That is \$37,200 less than renewing with Cedar Fork and \$8,100 less than the same year costs at today’s prices. Your permit, your storage and those fields can all handle it.

The first deadline is close. Cedar Fork’s agreement renews by itself for three years, at the new prices, and keeps taking all of the District’s cake, unless it has written notice in hand **by Thursday, July 2**. That is nine days after your meeting. We ask the Board to approve three things on June 23:

1.  Written notice to Cedar Fork that the District will not renew, sent June 24.

2.  A three-year agreement with Spoon River for cake only (quote items 1, 3 and 4), to be signed once the District’s attorney has read it and confirmed whether it has to be bid.

3.  \$1,950 a year for the added lab work, and \$1,150 a year to keep the Cedar Fork waste profile current so a roll-off can still be called if the drying beds fill.

#### What each choice costs

| **Full year from October 1, 2026**            | **Today’s agreement** | **1. Cake to Cedar Fork** | **2. Liquid to farm ground** | **3. Cake to farm ground (recommended)** | **4. Liquid to Mid-Illinois** |
|-----------------------------------------------|-----------------------|---------------------------|------------------------------|------------------------------------------|-------------------------------|
| Pressing and handling, with our labor         | \$50,703              | \$50,703                  | –                            | \$55,060                                 | –                             |
| Hauling, tipping, receiving, spreading        | \$81,580              | \$110,602                 | \$131,254                    | \$57,337                                 | \$170,298                     |
| Mobilization, paperwork, lab, permit, profile | \$1,150               | \$1,150                   | \$13,750                     | \$12,900                                 | \$600                         |
| Temporary storage tank                        | –                     | –                         | \$120,800                    | –                                        | –                             |
| **Total**                                     | **\$133,433**         | **\$162,455**             | **\$265,804**                | **\$125,297**                            | **\$170,898**                 |
| **Per dry ton**                               | **\$690**             | **\$840**                 | **\$1,374**                  | **\$647**                                | **\$883**                     |
| Crew hours, pressing and handling             | 661                   | 661                       | 0                            | 766                                      | 0                             |
| Can the District do it?                       | Ends Sept. 30         | Yes                       | No, not enough ground        | Yes                                      | Yes                           |

These figures use the last 12 months: 2,263,000 gallons at 2.05% solids, which is 193.5 dry tons going to the press and 1,103 wet tons of cake leaving it. Choice 3 without the Cedar Fork backup is \$124,147, or \$642 per dry ton. Choice 2 includes \$14,000 that is paid only once.

**Cedar Fork** works, but its prices also rise 4% every October, while Spoon River’s are capped at 3%. Over three years the recommended plan saves about \$119,000. Cedar Fork’s tipping would have to be about \$36 a ton to match it, and the District pays \$49.50 now.

**Liquid on farm ground** runs short on both storage and acres. The sludge tank holds 62 days and the permit calls for 158, so the District would have to rent a second tank. Even then, Spoon River can inject no more than 26,000 gallons per acre a year. The ground open for corn could take about 1.5 million gallons in 2027 or in 2028, against 2.26 million a full year produces.

**Mid-Illinois** would work and would free up the press crew, but at about 378 truckloads a year it costs \$45,600 more than the recommended plan.

**Mixes** do not help. We priced six. The cheapest is to inject liquid while the fields are open and press the rest for farm ground. It costs \$139,400, or \$14,100 more. Before fees, a dry ton costs about \$678 to inject as liquid and \$544 to press and spread. Splitting cake between farm ground and Cedar Fork’s renewal price is not allowed, because that agreement takes all of it.

#### Can the District really do it?

**Permit.** The May cake samples averaged 506,000 on the permit’s fecal coliform test (a geometric mean), and the limit is 2,000,000. One of the seven was over, at 2,400,000, but the permit goes by the mean. Metals are far below the limits. The digesters alone do not meet the permit’s rule for keeping flies and other pests off the sludge (vector attraction). They reduced volatile solids by 25% to 33%, where 38% is needed, and the oxygen uptake test was 1.8 against a limit of 1.5. That means **every load has to be disked in within six hours**. Spoon River quotes four hours. That belongs in the contract, and the times should be logged.

**Storage.** The longest gap between spreading seasons is 158 days, from May 10 to October 15. Drying Beds 1, 2 and 3 can hold 544 wet tons at the permitted 3 feet, or 180 days of cake. They would be about 87% full when fall spreading opens. That works, but it is not roomy. If spring spreading ends before mid-April, the beds could fill before October 15.

**If the weather closes a whole season,** about 430 tons would go to Cedar Fork at its gate price of \$84 a ton plus fuel charge and haul. That year would cost about \$150,000, still \$12,000 less than renewing.

**If the farm plan falls through after notice is given,** a full year at the gate price would cost \$181,200, which is \$18,800 more than renewing. We think that is a fair risk for a plan that saves \$37,200 a year. Signed consents from both landowners before July 2 would shrink it further.

#### Which fields, and how much per acre

| **Field**                 | **Usable acres** | **2027 crop**         | **2028 crop**        | **Wet tons per acre** | **Field can take (wet tons)** |
|---------------------------|------------------|-----------------------|----------------------|-----------------------|-------------------------------|
| H-1 Home 40 (Howard)      | 35.9             | **Corn: use first**   | Soybeans: no         | 25.0                  | 898                           |
| H-2 Creek 30 (Howard)     | 23.5             | **Corn: in reserve**  | Soybeans: no         | 28.3                  | 666                           |
| H-3 East 22 (Howard)      | 21.1             | Soybeans: no          | **Corn: use first**  | 25.0                  | 528                           |
| G-1 Church field (Guzman) | 37.6             | Soybeans: no          | **Corn: use second** | 23.3                  | 878                           |
| G-2 Hill field (Guzman)   | 21.7             | Corn: no, soil pH 5.8 | Soybeans: no         | –                     | –                             |

Usable acres leave out the 200-foot setbacks from streams, wells and buildings. The rates are set by nitrogen: what the farmer wants for corn, less the starter. In dry tons they are 4.2 per acre on H-1 and H-3, 4.8 on H-2 and 3.9 on G-1. The wet rate should be reset from each season’s lab results. Soybeans cannot receive sludge under the permit.

**2027 crop.** Cake made from October 1 through May 10 comes to about 673 wet tons. All of it fits on about 27 acres of H-1: 178 tons in November and 495 in spring. Of the two, H-1 is flatter and closer and has no stream, so H-2 stays in reserve. A full 12 months of cake would take all of H-1 and 7 acres of H-2. Ms. Howard will need to know which acres are not getting cake so she can fertilize them.

**2028 crop.** Yes, there is ground. H-3 and G-1 can take 1,405 wet tons, and a full year makes 1,103. That needs all of H-3 and about 25 acres of G-1. The weak spot is G-1’s soil pH of 6.5, which is exactly the permit minimum. It should be retested this fall and limed if it slips. Without G-1, about 575 tons would go to Cedar Fork’s gate, adding about \$37,600. Nobody has priced lime or said who would pay for it. G-2 stays out until it is limed and passes a retest.

**What the landowners should see first.** Both should have the full lab report before they sign. The cake contains 7.9 parts per billion of PFOS and 1.6 of PFOA, two of the “forever chemicals.” The permit pages we have set no limit, but EPA’s January 2025 draft risk assessment raised concerns about farm use at around 1 part per billion, so rules could tighten. Each application also adds about 180 to 215 pounds of phosphorus per acre, several corn crops’ worth, which is a reason to keep rotating fields.

#### What has to happen, and by when

| **When**          | **What**                                                                                                                                                                                                                                  | **Who**             |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| June 24           | Send Cedar Fork the notice by certified mail and hand-deliver a copy. Get a signed receipt.                                                                                                                                               | Sergio              |
| **Thu., July 2**  | **Last day for Cedar Fork to have the notice in hand.**                                                                                                                                                                                   | Sergio              |
| By July 31        | Get written consents from both landowners, before July 2 if possible. The form should list the federal waiting periods for this class of sludge, such as 30 days before grazing. Get the attorney’s answer on bidding and contract terms. | Sergio, attorney    |
| By Aug. 31        | Sign with Spoon River. The quote expires that day.                                                                                                                                                                                        | Board, Sergio       |
| By Sept. 1        | Send IEPA the site package for H-1 and H-2. It must be in 30 days before spreading, so September 15 is the latest for an October 15 start.                                                                                                | Spoon River         |
| Sept. 30, Oct. 1  | Last cake to Cedar Fork under the agreement, which covers everything through September 30. Cake goes to the beds starting October 1.                                                                                                      | Jean                |
| Oct. 5 to 16      | Take seven samples of the new cake, plus nutrients and metals. The May results took 12 days.                                                                                                                                              | Jean, lab           |
| November          | Spread on H-1 and empty the beds by November 30. No spreading on frozen or saturated ground.                                                                                                                                              | Spoon River         |
| February 2027     | Tell Ms. Howard which acres will get cake. Annual sludge report to IEPA is due February 19.                                                                                                                                               | Sergio, Spoon River |
| March 2027        | Sample again for spring.                                                                                                                                                                                                                  | Jean, lab           |
| April 1 to May 10 | Spread the rest on H-1. Beds empty by May 10.                                                                                                                                                                                             | Spoon River         |
| By Sept. 15, 2027 | Send IEPA the site package for H-3 and G-1, with G-1’s pH at 6.5 or better.                                                                                                                                                               | Spoon River         |

#### Before you sign

Spoon River can cancel with 60 days’ notice. We would ask for 180 days, because losing them in summer would leave the beds full with nowhere to spread. We would also ask them to commit to both seasons each year.

Three points could change these numbers. The bed capacity rests on a few buckets Jean weighed, and more should be weighed before October. The beds work as long as cake weighs about 1,500 pounds per cubic yard or more; she found 1,700. We have pages 2 to 4 of the six-page permit, and someone should check the rest. The permit also expires February 28, 2029, seven months before a three-year Spoon River agreement would end.

For budgeting, about 430 tons of cake will still be in the beds on September 30, 2027, and Spoon River will bill about \$22,300 for it that fall. The first year’s bills will look lower by that amount, but it is not a saving.

The spreadsheet behind this letter comes with it, and prices and quantities can be changed there. We are glad to answer questions at the meeting.

Sincerely,

Thuy Fernandez  
Grand Prairie Utility Operations, Inc.

cc: Sergio Gardner, Superintendent  
Enclosure: Sludge cost workbook (Excel)

## Lamarsh\_Creek\_sludge\_letter\_to\_board.pdf

[Open the file](output/Lamarsh_Creek_sludge_letter_to_board.pdf) · PDF, 99 KB

```
--- page 1 of 4 ---
Grand Prairie Utility Operations, Inc.
Peoria, Illinois
June 17, 2026
The Board
Lamarsh Creek Sanitary District
Mapleton, Illinois
Re: Where the District’s sludge should go starting October 1, 2026 (for the June 23 meeting)
Dear Board members,
We recommend that the District keep pressing its sludge and have Spoon River Nutrient Services spread 
the cake on Linda Howard’s and Jeremy Guzman’s corn ground. A full year would cost about $125,300, 
or $647 per dry ton. That is $37,200 less than renewing with Cedar Fork and $8,100 less than the same 
year costs at today’s prices. Your permit, your storage and those fields can all handle it.
The first deadline is close. Cedar Fork’s agreement renews by itself for three years, at the new prices, 
and keeps taking all of the District’s cake, unless it has written notice in hand by Thursday, July 2. That is 
nine days after your meeting. We ask the Board to approve three things on June 23:
1.
Written notice to Cedar Fork that the District will not renew, sent June 24.
2.
A three-year agreement with Spoon River for cake only (quote items 1, 3 and 4), to be signed once 
the District’s attorney has read it and confirmed whether it has to be bid.
3.
$1,950 a year for the added lab work, and $1,150 a year to keep the Cedar Fork waste profile 
current so a roll-off can still be called if the drying beds fill.
What each choice costs
Full year from October 1, 2026
Today’s 
agreement
1. Cake to 
Cedar Fork
2. Liquid to 
farm ground
3. Cake to farm 
ground 
(recommended)
4. Liquid to 
Mid-Illinois
Pressing and handling, with our 
labor
$50,703
$50,703
–
$55,060
–
Hauling, tipping, receiving, 
spreading
$81,580
$110,602
$131,254
$57,337
$170,298
Mobilization, paperwork, lab, 
permit, profile
$1,150
$1,150
$13,750
$12,900
$600
Temporary storage tank
–
–
$120,800
–
–
Total
$133,433
$162,455
$265,804
$125,297
$170,898
Per dry ton
$690
$840
$1,374
$647
$883
Crew hours, pressing and 
handling
661
661
0
766
0
Can the District do it?
Ends Sept. 30
Yes
No, not enough 
ground
Yes
Yes
These figures use the last 12 months: 2,263,000 gallons at 2.05% solids, which is 193.5 dry tons going to 
the press and 1,103 wet tons of cake leaving it. Choice 3 without the Cedar Fork backup is $124,147, or 
$642 per dry ton. Choice 2 includes $14,000 that is paid only once.
Lamarsh Creek Sanitary District: sludge recommendation    Page 1

--- page 2 of 4 ---
Cedar Fork works, but its prices also rise 4% every October, while Spoon River’s are capped at 3%. Over 
three years the recommended plan saves about $119,000. Cedar Fork’s tipping would have to be about 
$36 a ton to match it, and the District pays $49.50 now.
Liquid on farm ground runs short on both storage and acres. The sludge tank holds 62 days and the 
permit calls for 158, so the District would have to rent a second tank. Even then, Spoon River can inject 
no more than 26,000 gallons per acre a year. The ground open for corn could take about 1.5 million 
gallons in 2027 or in 2028, against 2.26 million a full year produces.
Mid-Illinois would work and would free up the press crew, but at about 378 truckloads a year it costs 
$45,600 more than the recommended plan.
Mixes do not help. We priced six. The cheapest is to inject liquid while the fields are open and press the 
rest for farm ground. It costs $139,400, or $14,100 more. Before fees, a dry ton costs about $678 to 
inject as liquid and $544 to press and spread. Splitting cake between farm ground and Cedar Fork’s 
renewal price is not allowed, because that agreement takes all of it.
Can the District really do it?
Permit. The May cake samples averaged 506,000 on the permit’s fecal coliform test (a geometric mean), 
and the limit is 2,000,000. One of the seven was over, at 2,400,000, but the permit goes by the mean. 
Metals are far below the limits. The digesters alone do not meet the permit’s rule for keeping flies and 
other pests off the sludge (vector attraction). They reduced volatile solids by 25% to 33%, where 38% is 
needed, and the oxygen uptake test was 1.8 against a limit of 1.5. That means every load has to be 
disked in within six hours. Spoon River quotes four hours. That belongs in the contract, and the times 
should be logged.
Storage. The longest gap between spreading seasons is 158 days, from May 10 to October 15. Drying 
Beds 1, 2 and 3 can hold 544 wet tons at the permitted 3 feet, or 180 days of cake. They would be about 
87% full when fall spreading opens. That works, but it is not roomy. If spring spreading ends before mid-
April, the beds could fill before October 15.
If the weather closes a whole season, about 430 tons would go to Cedar Fork at its gate price of $84 a 
ton plus fuel charge and haul. That year would cost about $150,000, still $12,000 less than renewing.
If the farm plan falls through after notice is given, a full year at the gate price would cost $181,200, 
which is $18,800 more than renewing. We think that is a fair risk for a plan that saves $37,200 a year. 
Signed consents from both landowners before July 2 would shrink it further.
Which fields, and how much per acre
Field
Usable 
acres
2027 crop
2028 crop
Wet tons 
per acre
Field can 
take (wet 
tons)
H-1 Home 40 (Howard)
35.9
Corn: use first
Soybeans: no
25.0
898
H-2 Creek 30 (Howard)
23.5
Corn: in reserve
Soybeans: no
28.3
666
H-3 East 22 (Howard)
21.1
Soybeans: no
Corn: use first
25.0
528
G-1 Church field (Guzman)
37.6
Soybeans: no
Corn: use second
23.3
878
G-2 Hill field (Guzman)
21.7
Corn: no, soil pH 5.8
Soybeans: no
–
–
Usable acres leave out the 200-foot setbacks from streams, wells and buildings. The rates are set by 
nitrogen: what the farmer wants for corn, less the starter. In dry tons they are 4.2 per acre on H-1 and 
Lamarsh Creek Sanitary District: sludge recommendation    Page 2

--- page 3 of 4 ---
H-3, 4.8 on H-2 and 3.9 on G-1. The wet rate should be reset from each season’s lab results. Soybeans 
cannot receive sludge under the permit.
2027 crop. Cake made from October 1 through May 10 comes to about 673 wet tons. All of it fits on 
about 27 acres of H-1: 178 tons in November and 495 in spring. Of the two, H-1 is flatter and closer and 
has no stream, so H-2 stays in reserve. A full 12 months of cake would take all of H-1 and 7 acres of H-2. 
Ms. Howard will need to know which acres are not getting cake so she can fertilize them.
2028 crop. Yes, there is ground. H-3 and G-1 can take 1,405 wet tons, and a full year makes 1,103. That 
needs all of H-3 and about 25 acres of G-1. The weak spot is G-1’s soil pH of 6.5, which is exactly the 
permit minimum. It should be retested this fall and limed if it slips. Without G-1, about 575 tons would 
go to Cedar Fork’s gate, adding about $37,600. Nobody has priced lime or said who would pay for it. G-2 
stays out until it is limed and passes a retest.
What the landowners should see first. Both should have the full lab report before they sign. The cake 
contains 7.9 parts per billion of PFOS and 1.6 of PFOA, two of the “forever chemicals.” The permit pages 
we have set no limit, but EPA’s January 2025 draft risk assessment raised concerns about farm use at 
around 1 part per billion, so rules could tighten. Each application also adds about 180 to 215 pounds of 
phosphorus per acre, several corn crops’ worth, which is a reason to keep rotating fields.
What has to happen, and by when
When
What
Who
June 24
Send Cedar Fork the notice by certified mail and hand-deliver a copy. Get a 
signed receipt.
Sergio
Thu., July 2
Last day for Cedar Fork to have the notice in hand.
Sergio
By July 31
Get written consents from both landowners, before July 2 if possible. The 
form should list the federal waiting periods for this class of sludge, such as 30 
days before grazing. Get the attorney’s answer on bidding and contract 
terms.
Sergio, attorney
By Aug. 31
Sign with Spoon River. The quote expires that day.
Board, Sergio
By Sept. 1
Send IEPA the site package for H-1 and H-2. It must be in 30 days before 
spreading, so September 15 is the latest for an October 15 start.
Spoon River
Sept. 30, Oct. 1
Last cake to Cedar Fork under the agreement, which covers everything 
through September 30. Cake goes to the beds starting October 1.
Jean
Oct. 5 to 16
Take seven samples of the new cake, plus nutrients and metals. The May 
results took 12 days.
Jean, lab
November
Spread on H-1 and empty the beds by November 30. No spreading on frozen 
or saturated ground.
Spoon River
February 2027
Tell Ms. Howard which acres will get cake. Annual sludge report to IEPA is 
due February 19.
Sergio, Spoon 
River
March 2027
Sample again for spring.
Jean, lab
April 1 to May 10
Spread the rest on H-1. Beds empty by May 10.
Spoon River
By Sept. 15, 2027
Send IEPA the site package for H-3 and G-1, with G-1’s pH at 6.5 or better.
Spoon River
Before you sign
Spoon River can cancel with 60 days’ notice. We would ask for 180 days, because losing them in summer 
would leave the beds full with nowhere to spread. We would also ask them to commit to both seasons 
each year.
Lamarsh Creek Sanitary District: sludge recommendation    Page 3

--- page 4 of 4 ---
Three points could change these numbers. The bed capacity rests on a few buckets Jean weighed, and 
more should be weighed before October. The beds work as long as cake weighs about 1,500 pounds per 
cubic yard or more; she found 1,700. We have pages 2 to 4 of the six-page permit, and someone should 
check the rest. The permit also expires February 28, 2029, seven months before a three-year Spoon 
River agreement would end.
For budgeting, about 430 tons of cake will still be in the beds on September 30, 2027, and Spoon River 
will bill about $22,300 for it that fall. The first year’s bills will look lower by that amount, but it is not a 
saving.
The spreadsheet behind this letter comes with it, and prices and quantities can be changed there. We 
are glad to answer questions at the meeting.
Sincerely,
Thuy Fernandez
Grand Prairie Utility Operations, Inc.
cc: Sergio Gardner, Superintendent
Enclosure: Sludge cost workbook (Excel)
Lamarsh Creek Sanitary District: sludge recommendation    Page 4
```
