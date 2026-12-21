# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_RAS2025\_sample\_design\_memo.docx

[Open the file](inputs/01_RAS2025_sample_design_memo.docx) · Word document, 39 KB

**Trout River Electric Cooperative**

Member Research and Load Analysis \| Jacksonville, Florida

**TO:** Charlotte Roberts, Manager, Member Research and Load Analysis  
**FROM:** Keisha Baker, Senior Survey Statistician  
**DATE:** August 6, 2025  
**RE:** Sample design for the 2025 Residential Appliance Survey (RAS)

#### 1. Purpose and population

The RAS estimates the share of member homes that have each major electric end use. Load Forecasting multiplies those shares by the number of residential accounts, so the survey has to represent accounts, not persons. The last round was in 2021.

Target population: occupied homes with active residential electric service from the cooperative in our four service districts (Duval North, Duval West, Clay, Nassau/Baker). The unit of analysis is the residential account. One adult who knows the home answers for the household; we do not select a person at random within the home because all but two or three items describe the home.

#### 2. Sampling frame

The frame is the billing system extract of August 1, 2025, which had 104,386 active accounts on residential rates. After exclusions 87,726 accounts remain. Counts for each exclusion are in the frame workbook. The main points:

- Non-dwelling services (barns, wells, docks, gates) are on a residential rate but are not homes. They are out of scope.

- Accounts with fewer than 12 months of billing at the address are removed because annual kWh is needed to stratify. These are homes, so this is undercoverage. They will include more new construction, renters and recent movers than the frame as a whole.

- Accounts under 600 kWh a year are treated as vacant or seasonal.

- Apartments in master-metered complexes have no individual account and cannot be reached through this frame.

- The 200 accounts used for the July pretest are removed so that no household is surveyed twice.

An address-based sample from the postal delivery file was considered and not used. Our service territory interlocks with neighboring utilities at the street level, so a large part of an address sample would be ineligible, and it would carry no usage data.

#### 3. Stratification

There are eight strata, formed from dwelling type in the billing record and annual kWh for August 2024 to July 2025. Usage is the best predictor on the frame of electric heating, pools and other large loads. Net metering accounts form their own stratum because their billed kWh is net of solar output and cannot be used to classify them, and because Load Forecasting needs separate figures for solar homes.

| **Stratum** | **Definition**                                    | **Frame accounts** | **Share of frame** |
|-------------|---------------------------------------------------|--------------------|--------------------|
| 11 SF-Low   | Single-family, under 10,000 kWh/yr                | 17,842             | 20.3%              |
| 12 SF-Mid   | Single-family, 10,000-16,999 kWh/yr               | 22,915             | 26.1%              |
| 13 SF-High  | Single-family, 17,000+ kWh/yr                     | 15,268             | 17.4%              |
| 21 MH-Low   | Manufactured home, under 13,000 kWh/yr            | 7,406              | 8.4%               |
| 22 MH-High  | Manufactured home, 13,000+ kWh/yr                 | 6,127              | 7.0%               |
| 31 MF-Low   | Multifamily, under 8,500 kWh/yr                   | 9,654              | 11.0%              |
| 32 MF-High  | Multifamily, 8,500+ kWh/yr                        | 6,083              | 6.9%               |
| 40 Solar    | Net metering accounts, any dwelling type or usage | 2,431              | 2.8%               |
| Total       |                                                   | 87,726             | 100.0%             |

#### 4. Sample size and allocation

The precision targets agreed with Load Forecasting, at 95 percent confidence for a 50 percent estimate, are ±3.0 points for all homes and ±8 points for each of manufactured homes and multifamily homes. I have assumed a design effect of 1.2 from unequal weights. That requires 1,250 completed questionnaires overall.

Proportional allocation would give only about 35 completes from solar accounts. I have therefore sampled the solar and manufactured home strata at higher rates and the single-family strata at lower rates. Multifamily stays close to its share of the frame. The weights correct for this. The cost is a somewhat larger design effect for the all-homes estimates, which is within the 1.2 assumed.

| **Group**                 | **Initial release** | **Expected yield** | **Expected completes** |
|---------------------------|---------------------|--------------------|------------------------|
| Single-family (11-13)     | 2,160               | 33%                | 713                    |
| Manufactured home (21-22) | 800                 | 27%                | 216                    |
| Multifamily (31-32)       | 720                 | 26%                | 187                    |
| Solar (40)                | 320                 | 42%                | 134                    |
| Total                     | 4,000               | 31%                | 1,250                  |

#### 5. Selection and replicates

Within each stratum, accounts are sorted by district, ZIP code and annual kWh, and a systematic sample is taken with a random start and a fixed interval. This spreads the sample across districts without making them explicit strata.

6,000 accounts will be drawn in 12 replicates of 500. Each replicate is a valid small sample with the same stratum allocation. Replicates 1 to 8 (4,000 accounts) will be released at the start. Replicates 9 to 12 are a reserve. If the reserve is needed, whole replicates are released and receive the full contact sequence, so that base weights depend only on the number of accounts released in each stratum.

#### 6. Changes from 2021

The 2021 survey was a simple random sample of 3,000 accounts, by mail only, with 968 usable returns (33 percent response). It was weighted by post-stratification to dwelling type only. The 2025 design differs in stratification, in mode (web, paper and telephone) and in weighting. Trend comparisons should allow for this in addition to any change in question wording.

## 02\_RAS2025\_frame\_and\_selection.xlsx

[Open the file](inputs/02_RAS2025_frame_and_selection.xlsx) · Excel workbook, 9 KB

**Sheet: Frame build**

| RAS 2025 - frame build |   |   |
|---|---|---|
| Step | Accounts | Reason / rule |
| Active residential-rate accounts, extract of 08/01/2025 | 104386 | CIS query RES\_ACTIVE, rates R-1, R-1S, R-NM |
| less: non-dwelling services | -6214 | Service class = barn, well, dock, gate, sign, outbuilding |
| less: under 12 months of billing at premise | -7158 | No full year of kWh; cannot be stratified |
| less: under 600 kWh per year | -1973 | Treated as vacant or seasonal |
| less: second and later accounts of same member | -806 | Member with more than one home: primary mailing premise kept |
| less: no-contact flag or unusable mailing address | -309 | Member request, or failed address standardization |
| less: July 2025 pretest sample | -200 | Pretest accounts not to be contacted again |
| Total | 87726 | Eligible sampling frame |

**Sheet: Strata and sample**

| RAS 2025 - strata, selection and release |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stratum | Label | Definition | Frame accounts | Accounts per replicate | Selected (reps 1-12) | Released (reps 1-10) |
| 11 | SF-Low | Single-family, under 10,000 kWh/yr | 17842 | 90 | 1080 | 900 |
| 12 | SF-Mid | Single-family, 10,000-16,999 kWh/yr | 22915 | 100 | 1200 | 1000 |
| 13 | SF-High | Single-family, 17,000+ kWh/yr | 15268 | 80 | 960 | 800 |
| 21 | MH-Low | Manufactured home, under 13,000 kWh/yr | 7406 | 50 | 600 | 500 |
| 22 | MH-High | Manufactured home, 13,000+ kWh/yr | 6127 | 50 | 600 | 500 |
| 31 | MF-Low | Multifamily, under 8,500 kWh/yr | 9654 | 45 | 540 | 450 |
| 32 | MF-High | Multifamily, 8,500+ kWh/yr | 6083 | 45 | 540 | 450 |
| 40 | Solar | Net metering accounts, any dwelling type or usage | 2431 | 40 | 480 | 400 |
| Total |   |   | 87726 | 500 | 6000 | 5000 |
| Selection: systematic, random start, within stratum. Sort order: district, ZIP, annual kWh. |   |   |   |   |   |   |
| Drawn 08/12/2025. Updated 10/06/2025 after release of replicates 9 and 10. Replicates 11 and 12 were not used. |   |   |   |   |   |   |

**Sheet: Frame by district**

| Eligible frame by stratum and district |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Stratum | Label | Duval North | Duval West | Clay | Nassau/Baker | Total |
| 11 | SF-Low | 4770 | 4416 | 5967 | 2689 | 17842 |
| 12 | SF-Mid | 6236 | 5641 | 7682 | 3356 | 22915 |
| 13 | SF-High | 4175 | 3781 | 5015 | 2297 | 15268 |
| 21 | MH-Low | 1174 | 2029 | 1852 | 2351 | 7406 |
| 22 | MH-High | 945 | 1694 | 1543 | 1945 | 6127 |
| 31 | MF-Low | 4563 | 2938 | 1759 | 394 | 9654 |
| 32 | MF-High | 2855 | 1839 | 1162 | 227 | 6083 |
| 40 | Solar | 493 | 541 | 1014 | 383 | 2431 |
| Total |   | 25211 | 22879 | 25994 | 13642 | 87726 |

**Sheet: Frame by account tenure**

| Eligible frame by stratum and years as account holder |   |   |   |   |   |
|---|---|---|---|---|---|
| Stratum | Label | Under 3 years | 3 to 9 years | 10 years or more | Total |
| 11 | SF-Low | 3408 | 5578 | 8856 | 17842 |
| 12 | SF-Mid | 4277 | 7182 | 11456 | 22915 |
| 13 | SF-High | 2953 | 4665 | 7650 | 15268 |
| 21 | MH-Low | 2121 | 2447 | 2838 | 7406 |
| 22 | MH-High | 1682 | 2086 | 2359 | 6127 |
| 31 | MF-Low | 5045 | 3193 | 1416 | 9654 |
| 32 | MF-High | 3123 | 2038 | 922 | 6083 |
| 40 | Solar | 287 | 1014 | 1130 | 2431 |
| Total |   | 22896 | 28203 | 36627 | 87726 |

## 03\_RAS2025\_questionnaire\_development\_log.xlsx

[Open the file](inputs/03_RAS2025_questionnaire_development_log.xlsx) · Excel workbook, 15 KB

**Sheet: Item log**

| RAS 2025 - questionnaire development log |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Log no. | 2025 item | 2021 item | Topic | Disposition | 2021 wording | 2025 wording (response options in the questionnaire) | Testing evidence | Reason / decision | Decision date | Decided by | Trend with 2021 |
| 1 | A1 | 1 | Primary residence (eligibility) | Revised | Do you live at this address? | Is the address shown on your letter the home where you live for most of the year? | Cog. rd 1: P04 (owns a river camp) answered "yes" about a place used on weekends. | Reworded so that the item screens for primary residence. Reasons for "No" separated so cases can be coded ineligible. | 2025-06-17 | Working group | n/a (screener) |
| 2 | A2 | 2 | Dwelling type | Revised | What type of home do you have? Single family / Duplex or townhouse / Mobile home / Apartment or condo / Other | Which best describes your home? | Cog. rd 1: 2 of 3 double-wide residents chose "single-family house". Rd 2: all 3 manufactured-home participants answered correctly with new label. | "Manufactured" added and single-/double-wide named. Apartment split at 5 units to match the load model classes. | 2025-07-01 | Working group | With caution - 2021 probably undercounts manufactured homes |
| 3 | A3 | 3 | Own or rent | Unchanged | same | Do you own or rent this home? | No problems in either round. | Carried forward. Needed for weighting. | 2025-04-24 | Working group | Yes |
| 4 | A4 | 4 | Year built | Revised | About when was your home built? (Before 1970 / 1970s / 1980s / 1990s / 2000 or later / Don't know) | About when was your home built? | Not probed. | "2000 or later" split in three for building-code vintages (E. Chapman request). | 2025-04-24 | E. Chapman / C. Roberts | Yes, after collapsing 2000+ |
| 5 | A5 | 5 | Heated/cooled floor area | Revised | About how many square feet is your home? \_\_\_\_ sq ft | About how many square feet of your home are heated or cooled? | 2021 file: 21% blank or unusable. Cog. rd 1: 4 of 9 included garage or lanai. | Open number replaced by ranges; exclusion instruction added. | 2025-06-17 | Working group | No - different measure (total vs. conditioned area) |
| 6 | A6 | 6 | Window type | Unchanged | same | What kind of glass do most of your windows have? | Not probed. | Carried forward for building-shell inputs. | 2025-04-24 | Working group | Yes |
| 7 | A7 | - | Weekday occupancy | New | - | In a typical week, on how many weekdays (Monday to Friday) is someone at home for most of the day? | Cog. rd 1: "daytime" read as any hour by P02, P07. Changed to "most of the day"; no problems in rd 2. | Daytime load shape has changed with work from home; no measure in 2021. | 2025-07-01 | Working group | New |
| 8 | B1 | 7 | Main heating equipment | Revised | What is your main heating system? Central heat / Heat pump / Space heater / Fireplace or stove / Other / None | What is the MAIN equipment used to heat your home? | Cog. rd 1: 5 of 9 said "central heat and air"; 3 of those 5 had heat pumps when the outdoor unit or thermostat was checked. Rd 2: 5 of 6 correct with description. | Response options defined by what the member can see. "Central heat" removed. | 2025-07-01 | Working group | No - 2021 heat pump share understated by unknown amount |
| 9 | B2 | 8 | Main heating fuel | Unchanged | same | What fuel does that equipment use? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 10 | B3 | 9 | Supplemental heating | Unchanged | same | What other equipment do you use to help heat your home? | Not probed. | Carried forward. | 2025-04-24 | Working group | Yes |
| 11 | B4 | 10 | Main cooling equipment | Revised | What is your main cooling system? Central air / Window or wall units / Other / None | What is the MAIN equipment used to cool your home? | Cog. rd 1: P06 with mini-split chose "other". | Mini-split option added. | 2025-06-17 | Working group | Yes, central and window units; mini-split was in "other" |
| 12 | B5 | 11 | Age of cooling system | Unchanged | same | About how old is your main cooling equipment? | Renters often "don't know" (both rounds); accepted. | Carried forward. | 2025-04-24 | Working group | Yes |
| 13 | B6 | 12 | Number of window/wall units | Unchanged | same | How many window or wall air conditioners do you use? | Not probed. | Carried forward. | 2025-04-24 | Working group | Yes |
| 14 | B7 | 13 | Thermostat type | Revised | Do you have a programmable thermostat? Yes / No | What kind of thermostat controls your heating and cooling? | Cog. rd 1: digital display taken to mean "programmable" by P03, P08. | Three types needed for the thermostat rebate program (J. Williams). | 2025-07-01 | J. Williams / C. Roberts | No - digital models were reported as programmable in 2021 |
| 15 | B8 | 14 | Summer setting | Unchanged | same | In summer, what temperature is the home usually kept at when someone is home? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 16 | B9 | 15 | Winter setting | Unchanged | same | In winter, what temperature is the home usually kept at when someone is home? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 17 | - | 16 | Ceiling fans | Dropped (2021 item) | How many ceiling fans are in your home? | - | - | Near-universal in 2021 (94% had at least one); not used in the load model. | 2025-04-24 | E. Chapman / C. Roberts | Series ends |
| 18 | C1 | 17 | Water heater fuel | Unchanged | same | What fuel does your main water heater use? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 19 | C2 | 18 | Water heater type | Revised | Is your water heater a tank or tankless type? | What type of water heater is it? | Cog. rd 2: P12 recognized own heat pump unit from "fan unit on top". | Heat pump water heaters added for rebate tracking. | 2025-07-01 | J. Williams / C. Roberts | Yes, tankless vs. any tank |
| 20 | C3 | 19 | Water heater age | Unchanged | same | About how old is your water heater? | Not probed. | Carried forward. | 2025-04-24 | Working group | Yes |
| 21 | - | 20 | Water heater timer | Dropped (2021 item) | Does your water heater have a timer? Yes / No / Don't know | - | - | 38% "don't know" in 2021; timer program closed in 2022. | 2025-04-24 | J. Williams / C. Roberts | Series ends |
| 22 | D1 | 21 | Range/cooktop fuel | Unchanged | same | What fuel does the range or cooktop you use most use? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 23 | D2 | - | Induction cooktop | New | - | Is it an induction cooktop? (Induction heats only magnetic pans. The surface itself does not glow.) | Cog. rd 1: 3 of 9 took any smooth glass top to be induction. Definition added; rd 2 no false "yes". | Efficiency program planning. | 2025-07-01 | J. Williams / C. Roberts | New |
| 24 | D3 | 22 | Refrigerators in use | Revised | How many refrigerators do you have? | How many refrigerators are plugged in and running at your home now, including any in a garage or outbuilding? | Cog. rd 1: P01, P09 counted an unplugged unit; P05 left out the garage one. | Operating units are what the load model needs. | 2025-06-17 | Working group | With caution - 2021 counts units owned |
| 25 | D4 | 23 | Separate freezers | Unchanged | same | How many separate freezers do you use? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 26 | - | 24 | Trash compactor | Dropped (2021 item) | Do you have a trash compactor? Yes / No | - | - | 2% in 2021; no load significance. | 2025-04-24 | E. Chapman / C. Roberts | Series ends |
| 27 | D5 | 25 | Dishwasher | Unchanged | same | Do you have a dishwasher that you use? | Not probed. | Carried forward. | 2025-04-24 | Working group | Yes |
| 28 | D6 | 26 | Clothes washer | Unchanged | same | Do you have a clothes washer in your home? | Not probed. | Carried forward. | 2025-04-24 | Working group | Yes |
| 29 | D7 | 27 | Clothes dryer | Unchanged | same | Do you have a clothes dryer in your home, and what fuel does it use? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 30 | - | 28 | Waterbed heater | Dropped (2021 item) | Do you have a heated waterbed? Yes / No | - | - | Under 1% in 2021. On the form since the 1990s. | 2025-04-24 | E. Chapman / C. Roberts | Series ends |
| 31 | E1 | 29 | Swimming pool | Unchanged | same | Do you have a swimming pool that only your household uses? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 32 | E2 | - | Pool pump type | New | - | Is the pool pump single-speed or variable-speed? | Cog. rd 1 and 2: the 3 pool owners could all answer. | Pool pump rebate; pump type drives summer peak estimate. | 2025-07-01 | J. Williams / C. Roberts | New |
| 33 | E3 | 30 | Hot tub | Unchanged | same | Do you have a hot tub or spa that is heated with electricity? | Not probed. | Carried forward. | 2025-04-24 | Working group | Yes |
| 34 | E4 | 31 | Well pump | Unchanged | same | Does your home get its water from a well with an electric pump? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 35 | E5 | 32 | Televisions | Revised | How many of each do you have? Color TV \_\_\_  Black and white TV \_\_\_ | How many televisions are used in your home? | Not probed. | Black-and-white line removed; number box replaced by ranges. | 2025-04-24 | Working group | Yes, 2021 color TV count recoded to ranges |
| 36 | - | 33 | VCR/DVD player | Dropped (2021 item) | Do you have a VCR or DVD player? Yes / No | - | - | Not used in the load model. | 2025-04-24 | E. Chapman / C. Roberts | Series ends |
| 37 | E6 | - | Dehumidifier | New | - | Do you use a stand-alone dehumidifier? | No problems in rd 2 (added after rd 1). | Contact center reports growing use; possible year-round load. | 2025-06-17 | Working group | New |
| 38 | F1 | 34 | Plug-in vehicles | Revised | Do you own an electric car? Yes / No | How many plug-in vehicles does your household have? Please count vehicles that are all-electric and plug-in hybrids. | Cog. rd 1: P07 counted a regular hybrid; P03 left out a leased EV ("own"). | "Own" removed, plug-in defined, count obtained. | 2025-07-01 | Working group | No - 2021 included some regular hybrids |
| 39 | F2 | - | Charging location | New | - | Where is the vehicle you use most usually charged? | Tested with the 4 plug-in households across rounds; no problems. | EV load shape. | 2025-07-01 | Working group | New |
| 40 | F3 | - | Home charger type | New | - | What do you use to charge at home? | Replaces the kW rating item cut after rd 1. All could answer by voltage or plug shape. | EV load shape. | 2025-07-01 | Working group | New |
| 41 | F4 | - | Home charging start time | New | - | When does home charging usually start? | Rd 1 asked for time of "charging"; P03 gave hours plugged in. Changed to "start" for rd 2. | Periods match the co-op's peak windows. | 2025-07-01 | E. Chapman / C. Roberts | New |
| 42 | F5 | - | Plug-in purchase intent | New | - | How likely is your household to buy or lease a plug-in vehicle in the next 3 years? | Pretest: 4% missing. Cog.: "5 years" was guesswork; shortened to 3. | Forecast scenario input. Report as stated intent only. | 2025-07-01 | Working group | New |
| 43 | F6 | 35 | Rooftop solar | Unchanged | same | Does your home have solar panels that produce electricity? | No problems. | Carried forward. Can be checked against net metering records. | 2025-04-24 | Working group | Yes |
| 44 | F7 | - | Battery storage | New | - | Do you have a home battery that stores electricity from your solar panels or the grid? | Cog. rd 2: P11, P14 understood as intended. | Battery attachments are not complete in interconnection records. | 2025-07-01 | Working group | New |
| 45 | F8 | 36 | Backup generator | Revised | Do you have a generator? Yes / No | Do you have a backup generator for your home? | Cog. rd 2: 3 of 6 have one; all classified correctly. | Two types needed for outage planning. | 2025-07-01 | Working group | Yes, any generator vs. none |
| 46 | - | - | Charger kW rating | Cut (2025 draft) | - | What is the kilowatt (kW) rating of your home charger? \_\_\_\_ \[draft 1 only\] | Cog. rd 1: neither of 2 plug-in owners knew it. | Cut after rd 1; replaced by F3. | 2025-06-17 | Working group | n/a |
| 47 | - | - | Interest in off-peak rate | Cut (2025 draft) | - | \[140-word rate description\] How interested would you be in this rate? \[drafts 1-3\] | Pretest: 48 sec median, 9 of 61 broke off or skipped here. | Cut after pretest. Length and burden; Energy Services will run a separate rate study. | 2025-07-31 | J. Williams / C. Roberts | n/a |
| 48 | - | - | Co-op control of thermostat | Cut (2025 draft) | - | Would you allow the co-op to adjust your thermostat on peak days in return for a bill credit? \[drafts 1-3\] | Pretest comments: 5 members asked whether the co-op was planning to control their thermostats. | Cut after pretest. Risk to trust in the survey and to response. | 2025-07-31 | H. Johnston / C. Roberts | n/a |
| 49 | G1 | 37 | Household size by age | Revised | How many people live in your home? \_\_\_\_ | How many people live in this home for most of the year? Please include yourself. | No problems. | Age groups added. Total is the sum of the three rows. | 2025-04-24 | Working group | Yes, total household size |
| 50 | G2 | 38 | Age of respondent | Unchanged | same | What is your age? | No problems. | Carried forward. | 2025-04-24 | Working group | Yes |
| 51 | G3 | - | Medical equipment | New | - | Does anyone in your home depend on medical equipment that runs on electricity? | Cog. rd 2: no objection from 6 participants. Two asked if this would put them on the priority list. | Added for outage planning. Note added that this does not enroll the home in the medical priority program. | 2025-07-01 | Working group | New |
| 52 | G4 | 39 | Household income | Revised | same question; top category was "\$75,000 or more", no "prefer not to say" | What was your total household income before taxes last year? | Pretest: 16% missing with the 2021 categories. | Top categories extended. "Prefer not to say" added so refusals are separate from skips. | 2025-07-31 | Working group | Yes, after collapsing \$75,000+ |
| 53 | G5 | 40 | Comments | Unchanged | same | Is there anything else you would like to tell us about how your household uses electricity? | - | Carried forward. | 2025-04-24 | Working group | n/a (open text) |

**Sheet: Drafts and milestones**

| Drafts and milestones |   |   |   |
|---|---|---|---|
| Date | Milestone | Items | Notes |
| 2025-03-20 | Kickoff meeting | 40 (2021) | Load Forecasting (E. Chapman), Energy Services (J. Williams), Member Research. Agreed purpose, uses of data, 12-minute target. |
| 2025-04-24 | Item review | 40 (2021) | Every 2021 item checked against the load model input list. 5 items dropped. |
| 2025-05-22 | Draft 1 | 46 | New items drafted on EVs, solar storage, pool pumps, induction, weekday occupancy, medical equipment, rate interest and thermostat control. |
| 2025-05-30 | Expert review | 46 | K. Baker and D. Santos reviewed each item against a question appraisal checklist. Minor edits only; not logged by item. |
| 2025-06-12 | Cognitive interviews, round 1 (June 10-12) | 46 | 9 interviews. |
| 2025-06-17 | Draft 2 | 47 | Charger kW cut. F3 and E6 added. A1, A5, B4, D3 settled. |
| 2025-06-26 | Cognitive interviews, round 2 (June 24-26) | 47 | 6 interviews. |
| 2025-07-01 | Draft 3 (pretest version) | 47 | A2, A7, B1, B7, C2, D2, E2, F1-F5, F7, F8, G3 settled. |
| 2025-07-22 | Web pretest (July 8-22) | 47 | 200 invited, 61 completed. Median 14.6 minutes. |
| 2025-07-31 | Post-pretest decisions | 45 | Off-peak rate and thermostat control items cut. Income categories changed (G4). |
| 2025-08-01 | Final English version approved | 45 | C. Roberts. |
| 2025-08-22 | Final Spanish version approved | 45 | Two translators working separately, reconciled with a reviewer (D. Santos). Tested with 2 Spanish-language interviews in round 2 using the draft translation. |
| 2025-08-26 | Print files and web instrument released | 45 | Form RAS-25 (English), RAS-25S (Spanish). Same items and order in web, paper and telephone versions. |

**Sheet: Codes**

| Codes used in this log |   |
|---|---|
| Code | Meaning |
| Unchanged | Wording and response options same as 2021 |
| Revised | In 2021; wording, instructions or response options changed |
| New | Not in 2021; fielded in 2025 |
| Dropped (2021 item) | In 2021; not carried to 2025 |
| Cut (2025 draft) | Drafted for 2025; removed during testing, never fielded |
| Working group | C. Roberts, M. Bailey, K. Baker, E. Chapman, J. Williams |

## 04\_RAS2025\_testing\_summary.docx

[Open the file](inputs/04_RAS2025_testing_summary.docx) · Word document, 39 KB

**Trout River Electric Cooperative**

Member Research and Load Analysis \| Jacksonville, Florida

**TO:** RAS Working Group  
**FROM:** Miguel Bailey and Donald Santos, Member Research  
**DATE:** July 28, 2025  
**RE:** Cognitive interviews and pretest, 2025 Residential Appliance Survey

#### 1. Cognitive interviews

We completed 15 interviews in two rounds: 9 on June 10-12 and 6 on June 24-26. Participants were recruited by telephone from member accounts to cover dwelling type, home tenure and equipment of interest. They are not a statistical sample. Interviews took place at the Dunn Avenue office or in the member's home, lasted about 50 minutes and were recorded with consent. Each participant received a \$50 bill credit. Two round 2 interviews were in Spanish.

Participants filled in the paper draft while thinking aloud. We then used scripted probes on selected items ("What does heat pump mean to you?", "Which refrigerators did you count?"). For 11 of the 15 we could check the answer on main heating equipment by looking at the outdoor unit or thermostat, or at a photograph the member sent.

| **ID** | **Round** | **Home**              | **Tenure** | **Age** | **Lang.** | **Equipment / notes**             |
|--------|-----------|-----------------------|------------|---------|-----------|-----------------------------------|
| P01    | 1         | Single-family         | Own        | 62      | EN        | Pool                              |
| P02    | 1         | Manufactured (double) | Own        | 47      | EN        |                                   |
| P03    | 1         | Single-family         | Own        | 39      | EN        | Leased EV                         |
| P04    | 1         | Single-family         | Own        | 58      | EN        | Owns a river camp                 |
| P05    | 1         | Manufactured (double) | Own        | 71      | EN        |                                   |
| P06    | 1         | Manufactured (double) | Rent       | 33      | EN        | Mini-split                        |
| P07    | 1         | Apartment, 5+ units   | Rent       | 28      | EN        | Hybrid, not plug-in               |
| P08    | 1         | Single-family         | Own        | 51      | EN        | Pool; plug-in hybrid              |
| P09    | 1         | Townhouse             | Rent       | 44      | EN        |                                   |
| P10    | 2         | Manufactured (single) | Rent       | 36      | EN        |                                   |
| P11    | 2         | Single-family         | Own        | 55      | EN        | EV; solar; battery; generator     |
| P12    | 2         | Manufactured (double) | Own        | 66      | EN        | Heat pump water heater; generator |
| P13    | 2         | Single-family         | Own        | 49      | ES        | Pool                              |
| P14    | 2         | Single-family         | Own        | 42      | EN        | EV; solar; generator              |
| P15    | 2         | Manufactured (double) | Own        | 53      | ES        |                                   |

##### Main findings

- Heating equipment. Five of nine round 1 participants answered "central heat and air", although "central heat" was meant for furnaces. Three of the five had heat pumps. With the options described by what the member can see ("one outdoor unit that both heats and cools"), five of six were right in round 2. The sixth, a renter, could not say what type of equipment the home had.

- Dwelling type. Two of three double-wide residents chose "single-family house" in round 1. Adding "manufactured" and naming single-wide and double-wide solved this in round 2.

- Floor area. Four of nine counted a garage or lanai. Several guessed. We recommend ranges and an instruction.

- Thermostats. Two participants took any digital display to be "programmable".

- Refrigerators. Two counted a unit that was not plugged in. One forgot the refrigerator in the garage.

- Plug-in vehicles. One participant counted a regular hybrid. One left out a leased vehicle because the question said "own". Neither plug-in owner in round 1 knew the kW rating of the charger. Both could say whether it used a regular outlet.

- Induction cooktops. Three of nine assumed that a smooth glass top is induction. The added definition worked in round 2.

#### 2. Web pretest

On July 8 we invited 200 accounts, drawn at random from the May billing extract, to complete draft 3 on the web. Invitations were by letter with one email reminder. Sixty-one completed by July 22. The purpose was to check length, skips and missing data, not to make estimates. Only the web version in English was pretested. The paper and telephone versions were reviewed in-house.

| **Measure**                               | **Result**                         |
|-------------------------------------------|------------------------------------|
| Invited / completed                       | 200 / 61                           |
| Median completion time                    | 14.6 minutes (target 12)           |
| Longest single item                       | Off-peak rate interest, 48 seconds |
| Broke off at or skipped the off-peak item | 9 of 61                            |
| Missing on household income               | 16%                                |
| Missing on 3-year plug-in purchase intent | 4%                                 |
| Skip errors                               | None in web version                |
| Comments objecting to thermostat control  | 5 members                          |

#### 3. Recommendations after the pretest

- Cut the off-peak rate item and the thermostat control item. Estimated saving is a little under two minutes. We suggest accepting a length somewhat above 12 minutes in place of further cuts.

- Extend the income categories and add "prefer not to say".

- Keep the order of sections: home and equipment first, household questions last.

#### 4. What the testing did not cover

Only two participants lived in attached or multifamily rental housing, and no telephone interview was tested. Items carried forward from 2021 were probed only when a participant had difficulty.

## 05\_RAS2025\_questionnaire\_final.pdf

[Open the file](inputs/05_RAS2025_questionnaire_final.pdf) · PDF, 52 KB

```
--- page 1 of 7 ---
2025 Residential Appliance Survey
Trout River Electric Cooperative  |  Form RAS-25 (English, paper)  |  Final, August 26, 2025
Thank you for helping your cooperative plan for the electricity that members will need. The questions should be 
answered by an adult who knows the home and its equipment. Most people finish in about 12 minutes.
Your answers are confidential. They will be reported only in combination with those of other members. Taking part 
is voluntary and has no effect on your service. Each household that completes the survey receives a $10 credit on 
its bill.
Mark one box for each question unless the instructions say otherwise. You may also answer online at the address 
in your letter. Para recibir este cuestionario en español, llame al número que aparece en su carta.
A. YOUR HOME
A1.  Is the address shown on your letter the home where you live for most of the year?
  Yes
☐
  No, it is a seasonal or second home  → STOP. Please return the questionnaire.
☐
  No, I rent it to someone else  → STOP. Please return the questionnaire.
☐
  No, it is vacant or is not a home  → STOP. Please return the questionnaire.
☐
A2.  Which best describes your home?
  Single-family house, not attached to another home
☐
  Townhouse or duplex
☐
  Manufactured or mobile home (single-wide, double-wide or larger)
☐
  Apartment or condominium in a building with 2 to 4 units
☐
  Apartment or condominium in a building with 5 or more units
☐
  Something else
☐
A3.  Do you own or rent this home?
  Own (with or without a mortgage)
☐
  Rent
☐
  Occupy without payment of rent
☐
A4.  About when was your home built?
  Before 1970
☐
  1970 to 1979
☐
  1980 to 1989
☐
  1990 to 1999
☐
  2000 to 2009
☐
  2010 to 2019
☐
  2020 or later
☐
  Don't know
☐
RAS-25   08/2025

--- page 2 of 7 ---
A5.  About how many square feet of your home are heated or cooled?  Do not count a garage, porch or attic that 
is not heated or cooled.
  Less than 1,000
☐
  1,000 to 1,499
☐
  1,500 to 1,999
☐
  2,000 to 2,499
☐
  2,500 to 2,999
☐
  3,000 or more
☐
  Don't know
☐
A6.  What kind of glass do most of your windows have?
  Single pane
☐
  Double pane or better
☐
  Don't know
☐
A7.  In a typical week, on how many weekdays (Monday to Friday) is someone at home for most of the day?
  None
☐
  1 or 2 days
☐
  3 or 4 days
☐
  All 5 days
☐
B. HEATING AND COOLING
B1.  What is the MAIN equipment used to heat your home?  Mark one.
  Heat pump (one outdoor unit that both heats and cools)
☐
  Central furnace with ducts, separate from the air conditioner
☐
  Ductless mini-split
☐
  Electric baseboard or wall heaters
☐
  Portable heaters
☐
  Fireplace or stove
☐
  Something else
☐
  Home is not heated
☐
  Don't know
☐
B2.  What fuel does that equipment use?
  Electricity
☐
  Natural gas
☐
  Propane (bottled gas)
☐
  Wood
☐
  Something else
☐
  Don't know
☐
B3.  What other equipment do you use to help heat your home?  Mark all that apply.
  None
☐
  Portable electric heaters
☐
  Fireplace or wood stove
☐
  Propane or kerosene heater
☐
  Something else
☐
RAS-25   08/2025

--- page 3 of 7 ---
B4.  What is the MAIN equipment used to cool your home?  Mark one.
  Central air conditioner or heat pump with ducts
☐
  Ductless mini-split
☐
  Window or wall units
☐
  Something else
☐
  Home is not cooled  → Go to B7
☐
B5.  About how old is your main cooling equipment?
  Less than 5 years
☐
  5 to 9 years
☐
  10 to 14 years
☐
  15 years or more
☐
  Don't know
☐
B6.  How many window or wall air conditioners do you use?
  None
☐
  1
☐
  2
☐
  3 or more
☐
B7.  What kind of thermostat controls your heating and cooling?
  Manual (dial, lever or basic digital)
☐
  Programmable, not connected to the internet
☐
  Smart or Wi-Fi (can be changed from a phone)
☐
  No thermostat
☐
  Don't know
☐
B8.  In summer, what temperature is the home usually kept at when someone is home?
  72°F or lower
☐
  73 to 75°F
☐
  76 to 78°F
☐
  79°F or higher
☐
  Cooling is off / not applicable
☐
  Don't know
☐
B9.  In winter, what temperature is the home usually kept at when someone is home?
  65°F or lower
☐
  66 to 68°F
☐
  69 to 71°F
☐
  72°F or higher
☐
  Heating is off / not applicable
☐
  Don't know
☐
RAS-25   08/2025

--- page 4 of 7 ---
C. WATER HEATING
C1.  What fuel does your main water heater use?
  Electricity
☐
  Natural gas
☐
  Propane (bottled gas)
☐
  Solar
☐
  Something else
☐
  Don't know
☐
C2.  What type of water heater is it?
  Standard tank
☐
  Heat pump water heater (tank with a fan unit on top)
☐
  Tankless (on demand)
☐
  Don't know
☐
C3.  About how old is your water heater?
  Less than 5 years
☐
  5 to 9 years
☐
  10 to 14 years
☐
  15 years or more
☐
  Don't know
☐
D. KITCHEN AND LAUNDRY
D1.  What fuel does the range or cooktop you use most use?
  Electricity
☐
  Natural gas
☐
  Propane (bottled gas)
☐
  No range or cooktop  → Go to D3
☐
D2.  Is it an induction cooktop? (Induction heats only magnetic pans. The surface itself does not glow.)
  Yes
☐
  No
☐
  Don't know
☐
D3.  How many refrigerators are plugged in and running at your home now, including any in a garage or 
outbuilding?
  None
☐
  1
☐
  2
☐
  3 or more
☐
D4.  How many separate freezers do you use?  Do not count the freezer that is part of a refrigerator.
  None
☐
  1
☐
  2 or more
☐
RAS-25   08/2025

--- page 5 of 7 ---
D5.  Do you have a dishwasher that you use?
  Yes
☐
  No
☐
D6.  Do you have a clothes washer in your home?
  Yes
☐
  No
☐
D7.  Do you have a clothes dryer in your home, and what fuel does it use?
  Yes, electric
☐
  Yes, natural gas or propane
☐
  No dryer in the home
☐
E. POOLS, PUMPS AND OTHER EQUIPMENT
E1.  Do you have a swimming pool that only your household uses?
  Yes
☐
  No  → Go to E3
☐
E2.  Is the pool pump single-speed or variable-speed?
  Single-speed
☐
  Variable-speed (or two-speed)
☐
  Don't know
☐
E3.  Do you have a hot tub or spa that is heated with electricity?
  Yes
☐
  No
☐
E4.  Does your home get its water from a well with an electric pump?
  Yes
☐
  No
☐
  Don't know
☐
E5.  How many televisions are used in your home?
  None
☐
  1
☐
  2
☐
  3
☐
  4 or more
☐
E6.  Do you use a stand-alone dehumidifier?
  Yes, most of the year
☐
  Yes, some of the year
☐
  No
☐
RAS-25   08/2025

--- page 6 of 7 ---
F. VEHICLES, SOLAR AND BACKUP POWER
F1.  How many plug-in vehicles does your household have? Please count vehicles that are all-electric and plug-in 
hybrids.  Do not count hybrids that cannot be plugged in.
  None  → Go to F5
☐
  1
☐
  2 or more
☐
F2.  Where is the vehicle you use most usually charged?
  At home
☐
  At work
☐
  At a public charger
☐
  Somewhere else
☐
F3.  What do you use to charge at home?
  A regular wall outlet (120 volt)
☐
  A 240-volt charger or outlet
☐
  We do not charge at home  → Go to F5
☐
  Don't know
☐
F4.  When does home charging usually start?
  6 a.m. to noon
☐
  Noon to 5 p.m.
☐
  5 p.m. to 9 p.m.
☐
  9 p.m. to 6 a.m.
☐
  No usual time
☐
F5.  How likely is your household to buy or lease a plug-in vehicle in the next 3 years?
  Very likely
☐
  Somewhat likely
☐
  Not very likely
☐
  Not at all likely
☐
  Don't know
☐
F6.  Does your home have solar panels that produce electricity?
  Yes
☐
  No
☐
F7.  Do you have a home battery that stores electricity from your solar panels or the grid?
  Yes
☐
  No
☐
F8.  Do you have a backup generator for your home?
  No
☐
  Yes, portable (moved and started by hand)
☐
  Yes, standby (permanently installed, starts automatically)
☐
RAS-25   08/2025

--- page 7 of 7 ---
G. YOUR HOUSEHOLD
G1.  How many people live in this home for most of the year? Please include yourself.  Enter a number in each 
row. Enter 0 if none.
Under 18:  ______
18 to 64:  ______
65 or older:  ______
G2.  What is your age?
  18 to 34
☐
  35 to 44
☐
  45 to 54
☐
  55 to 64
☐
  65 to 74
☐
  75 or older
☐
  Prefer not to say
☐
G3.  Does anyone in your home depend on medical equipment that runs on electricity?
  Yes
☐
  No
☐
  Prefer not to say
☐
This answer does not enroll your home in the medical priority program. To enroll, call Member Services.
G4.  What was your total household income before taxes last year?
  Less than $25,000
☐
  $25,000 to $49,999
☐
  $50,000 to $74,999
☐
  $75,000 to $99,999
☐
  $100,000 to $149,999
☐
  $150,000 or more
☐
  Prefer not to say
☐
G5.  Is there anything else you would like to tell us about how your household uses electricity?
______________________________________________________________
______________________________________________________________
Thank you. Please return the questionnaire in the postage-paid envelope.
RAS-25   08/2025
```

## 06\_RAS2025\_field\_log.xlsx

[Open the file](inputs/06_RAS2025_field_log.xlsx) · Excel workbook, 12 KB

**Sheet: Contact schedule**

| RAS 2025 - contact schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Step | Contact | Replicates 1-8 | Pieces / cases | Replicates 9-10 | Pieces / cases | Who receives it | Content |
| 1 | Invitation letter (first class) | 2025-09-09 | 4000 | 2025-10-06 | 1000 | All released accounts | Letter signed by H. Johnston, web address and PIN, Spanish on reverse, \$2 bill enclosed, \$10 bill credit promised on completion |
| 2 | Email invitation | 2025-09-12 | 2503 | 2025-10-09 | 624 | Accounts with an email address on file | Direct link with PIN |
| 3 | Reminder postcard | 2025-09-16 | 4000 | 2025-10-14 | 1000 | All released accounts | Thank-you / reminder |
| 4 | Paper questionnaire packet | 2025-09-30 | 3292 | 2025-10-28 | 839 | Nonrespondents | Form RAS-25, letter, business reply envelope. RAS-25S sent on request or where the account language flag is Spanish |
| 5 | Email reminder | 2025-10-07 | 1844 | 2025-11-04 | 483 | Nonrespondents with email | Direct link |
| 6 | Final postcard | 2025-10-14 | 3088 | 2025-11-07 | 783 | Nonrespondents | Closing date and web address |
| 7 | Telephone follow-up | 10/20 - 11/14 | 1129 | 11/12 - 11/21 | 293 | Nonrespondents in strata 21, 22, 31, 32 with a telephone number | Interview by telephone. Up to 5 attempts on different days and times |
| Web survey opened 09/09/2025. All modes closed 11/21/2025. No holiday mail date changes other than 10/13 (reminder postcard for reps 9-10 sent 10/14). |   |   |   |   |   |   |   |
| Printing and mailing: Arlington Mail &amp; Print. Telephone interviewing: Ortega Interviewing Services, 9 interviewers (3 bilingual), project training 10/16/2025. |   |   |   |   |   |   |   |

**Sheet: Field decisions**

| Field decisions |   |   |   |
|---|---|---|---|
| Date | Decision | Reason | Approved by |
| 2025-09-24 | Help line hours extended to 8 p.m. | Most calls were about the PIN | T. Jenkins |
| 2025-10-02 | Replicates 9 and 10 released (1,000 accounts) | 534 completes from 4,000 accounts through 09/30. Projection was about 1,000 at close, against a target of 1,250. Both replicates get the full contact sequence on a later start | C. Roberts, K. Baker |
| 2025-10-02 | Replicates 11 and 12 held | Two replicates projected to be enough. Later release would not leave time for all contacts | C. Roberts, K. Baker |
| 2025-10-10 | Telephone follow-up limited to manufactured home and multifamily strata | Completes in these strata were furthest below plan; budget covered about 1,400 cases | C. Roberts |
| 2025-11-14 | Field closing date confirmed as 11/21, no extension | Reps 9-10 will have had every contact; Thanksgiving week follows | C. Roberts |

**Sheet: Returns by week**

| Usable questionnaires by week (after data cleaning) |   |   |   |   |
|---|---|---|---|---|
| Week beginning | Web | Paper | Telephone | All |
| 2025-09-08 | 153 | 0 | 0 | 153 |
| 2025-09-15 | 215 | 0 | 0 | 215 |
| 2025-09-22 | 131 | 0 | 0 | 131 |
| 2025-09-29 | 80 | 0 | 0 | 80 |
| 2025-10-06 | 86 | 59 | 0 | 145 |
| 2025-10-13 | 87 | 101 | 0 | 188 |
| 2025-10-20 | 45 | 52 | 13 | 110 |
| 2025-10-27 | 27 | 22 | 16 | 65 |
| 2025-11-03 | 26 | 40 | 15 | 81 |
| 2025-11-10 | 16 | 22 | 12 | 50 |
| 2025-11-17 | 33 | 4 | 7 | 44 |
| Total | 899 | 300 | 63 | 1262 |

**Sheet: Final dispositions**

| Final dispositions by stratum, all modes |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Code | Disposition | 11 SF-Low | 12 SF-Mid | 13 SF-High | 21 MH-Low | 22 MH-High | 31 MF-Low | 32 MF-High | 40 Solar | All |
| 1.1 | Complete | 219 | 274 | 219 | 80 | 91 | 74 | 76 | 195 | 1228 |
| 1.2 | Partial, usable (through Section D) | 8 | 8 | 4 | 0 | 1 | 2 | 2 | 9 | 34 |
| 2.11 | Refusal | 25 | 31 | 21 | 16 | 14 | 15 | 11 | 8 | 141 |
| 2.12 | Break-off before Section D | 8 | 7 | 5 | 2 | 2 | 4 | 3 | 1 | 32 |
| 2.30 | Removed in quality review | 1 | 2 | 0 | 0 | 2 | 0 | 1 | 1 | 7 |
| 3.19 | Nothing returned / no contact | 597 | 631 | 499 | 380 | 360 | 329 | 334 | 164 | 3294 |
| 3.30 | Undeliverable mail | 31 | 29 | 32 | 17 | 18 | 18 | 15 | 5 | 165 |
| 4.00 | Not eligible (A1 or returned mail: seasonal, rented out, vacant, not a home) | 11 | 18 | 20 | 5 | 12 | 8 | 8 | 17 | 99 |
| Total | Released | 900 | 1000 | 800 | 500 | 500 | 450 | 450 | 400 | 5000 |
| Codes are AAPOR Standard Definitions categories, mail survey of specifically named persons. |   |   |   |   |   |   |   |   |   |   |
| Overall response rate, AAPOR RR4 = 27.0%. Usable partials count as respondents. e = 0.936, the eligible share of cases with known eligibility. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Data processing**

| Data processing notes |   |
|---|---|
| Topic | Note |
| Web | Median completion time 12.3 minutes. Range checks and skips built in. |
| Paper | Keyed by Arlington Mail &amp; Print. 10% of forms keyed twice; 0.3% of fields differed and were corrected. Skip errors were resolved by rule: the filter question governs. |
| Telephone | Same wording as the web version, read aloud. "Don't know" accepted but not offered. Average 16 minutes. 10% of interviews monitored. |
| Partials | Kept if answered through Section D. 34 cases. |
| Duplicates | 14 accounts answered by both web and paper. The more complete one was kept; if equal, the earlier. |
| Quality review | 7 web cases removed: finished in under 3 minutes, or gave contradictory answers throughout. Treated as nonresponse. |
| Missing answers | Left missing in the data file. No imputation except own/rent, which is needed for weighting. |
| Language | 34 of 1,262 usable questionnaires were completed in Spanish. |
| Incentives | \$2 bill in every invitation. \$10 bill credit posted to all completing accounts by 12/19/2025. |
| Confidentiality | Names, addresses and account numbers held in a separate file. The analysis file carries only a case ID. Account data are linked by Member Research staff only. |

## 07\_RAS2025\_weighting\_notes.txt

[Open the file](inputs/07_RAS2025_weighting_notes.txt) · text, 5 KB

```
RAS 2025 - WEIGHTING NOTES                                   K. Baker
Running notes. Latest at the bottom. Final file = 08_RAS2025_weights_v2.xlsx
======================================================================

12/01/2025  Setup
- Closed file from T. Jenkins: 1,262 usable cases (1,228 complete + 34 partial).
  Partials get a weight. They run through Section D, so some items in E-G
  are missing for them.
- Unit = residential account. No within-household selection step, so no
  adjustment for number of adults.
- Weights must sum to the frame count, 87,726. E. Chapman applies the
  saturations to account counts.

12/02/2025  Base weights
- Base = frame accounts / RELEASED accounts, by stratum. Released = reps 1-10
  (5,000), not the 4,000 in the August memo. Reps 11-12 never went out and
  are ignored.
- Reps 9-10 had the same contact sequence as 1-8, so the ten reps are treated
  as one sample. No separate adjustment by release.
- Stratum is as assigned on the frame. 23 respondents reported a dwelling type
  in A2 that differs from billing. They stay in the stratum they were drawn
  from, because that fixes the selection probability. Their own answer to A2 is
  used in analysis.

12/04/2025  Nonresponse adjustment
- Looked at response by stratum, district, account years, email on file.
  Largest gap is email on file: 31% of released cases with email gave a
  usable return, 16% without. Stratum next. Account years also matter
  but are picked up in the raking.
- Cells = stratum x email (16).
- Rule: no cell under 25 respondents. Three fell short: 31 no email (18),
  32 no email (12), 40 no email (11). In each case merged with the email cell
  of the SAME stratum. Leaves 13 cells. Did not merge across strata, since
  base weights differ.
- Factor = (released - not eligible) / usable respondents.
- Cases with unknown eligibility are treated as eligible here. Known
  ineligibles (99) get no weight and are not redistributed.
- Considered a logistic response propensity model. Not used: only four usable
  frame variables, would give nearly the same classes, and cells are easier for
  an outside reader to check.

12/09/2025  Raking
- Margins: stratum (8), district (4), account years (3), own/rent (2).
- First three from the frame. Under-3-year accounts are 26.1% of the frame and
  18.3% of respondents, so this margin does real work.
- Own/rent is not in billing. Control is the ACS 5-year owner share for
  occupied homes in our block groups. Caution: ACS covers all occupied homes
  there, incl. master-metered apartments and homes new to service, which the
  frame does not. Accepted, because renters are the group we most clearly
  under-represent: owners are 74.7% after the nonresponse step.
- A3 is blank for 33 cases. Random hot deck within stratum, flagged. No other
  item is imputed.
- NOT used: age of respondent (no benchmark for account holders, and the
  respondent need not be the account holder); income (too much missing);
  education and race (not asked).
- All controls put on the 87,726 base. I did not reduce for the not-eligible
  rate (99 of 5,000). The account count in the load model includes such
  accounts too, so a reduced total would not match it. Effect is
  on totals, not on percentages. Say so in the report.

12/11/2025  Trimming
- Cap = 2.5 x median raked weight = 160.85. 20 cases over the cap, cut back to it,
  then raked again to the same margins.
- Looked at 2.0x (more cases trimmed, little gain in variance) and
  3.0x (catches next to nothing). Kept 2.5x.
- Rake stops when every margin is within 0.001% of control. First rake 10
  passes, second 7. After the second rake the largest weight is 164.22, a
  little above the cap. Accepted; no further round.

12/12/2025  Version 1 sent to E. Chapman for a trial run.

01/08/2026  Review with C. Roberts and E. Chapman
- v1 used the owner share from ACS 2018-2022 (70.6%). Now 2019-2023 (71.2%).
- E. Chapman asked for a separate solar weight. Not needed: solar is its own
  stratum and the one weight serves both uses.
- Agreed: one weight for all analysis (final_wt), plus rel_wt for packages
  that read weights as case counts.

01/09/2026  Version 2 = FINAL. Everything from 12/02 on was rerun with the new
owner share; figures above are updated to v2. v1 withdrawn.
- Variance estimation for users: treat as a stratified sample, strata = the 8
  sampling strata, final_wt, Taylor linearization. No replicate weights.
  Ignore the finite population correction (largest sampling fraction
  is solar, 400 of 2,431, so solar errors will be slightly overstated).
- Design effects and margins of error have not been worked up. Compute from
  final_wt for the methodology report (Kish approximation is fine).
```

## 08\_RAS2025\_weights\_v2.xlsx

[Open the file](inputs/08_RAS2025_weights_v2.xlsx) · Excel workbook, 120 KB

**Sheet: Read me**

| RAS 2025 weights, version 2 (01/09/2026) |   |
|---|---|
| Variable | Description |
| case\_id | Survey case number (not the account number) |
| replicate | Sample replicate, 1-10 |
| stratum | Sampling stratum as assigned on the frame |
| district | Service district, from frame |
| acct\_years | Years as account holder at 08/01/2025, from frame |
| email\_on\_file | Email address on the account at sample draw (Y/N) |
| mode | Web, Paper or Phone |
| language | EN or ES |
| status | Complete, or Partial (usable) |
| complete\_date | Web/phone: date finished. Paper: date received |
| own\_rent\_reported | A3, collapsed. Blank = not answered. "Occupy without payment" is grouped with Rent, as in the ACS |
| own\_rent\_used | A3 after imputation; used in raking |
| own\_rent\_imputed | 1 = imputed |
| base\_wt | Frame accounts / released accounts in stratum |
| nr\_cell | Nonresponse adjustment cell. Stratum + E (email), N (no email) or X (collapsed) |
| nr\_factor | Nonresponse adjustment factor for the cell |
| nradj\_wt | base\_wt x nr\_factor |
| raked\_wt | After first raking, before trimming |
| trimmed | 1 = weight was cut back to the cap |
| final\_wt | Final weight. Sums to 87,726 accounts. USE THIS for estimates and totals |
| rel\_wt | final\_wt divided by its mean. Sums to the number of respondents |
| Replaces version 1 (12/12/2025), which should not be used. |   |

**Sheet: Nonresponse cells**

| Nonresponse adjustment cells |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cell | Stratum | Email on file | Released | Not eligible | Usable respondents | Adjustment factor |
| 11E | 11 SF-Low | Yes | 526 | 8 | 163 | 3.1779 |
| 11N | 11 SF-Low | No | 374 | 3 | 64 | 5.7969 |
| 12E | 12 SF-Mid | Yes | 636 | 13 | 216 | 2.8843 |
| 12N | 12 SF-Mid | No | 364 | 5 | 66 | 5.4394 |
| 13E | 13 SF-High | Yes | 489 | 11 | 166 | 2.8795 |
| 13N | 13 SF-High | No | 311 | 9 | 57 | 5.2982 |
| 21E | 21 MH-Low | Yes | 236 | 2 | 47 | 4.9787 |
| 21N | 21 MH-Low | No | 264 | 3 | 33 | 7.9091 |
| 22E | 22 MH-High | Yes | 232 | 5 | 56 | 4.0536 |
| 22N | 22 MH-High | No | 268 | 7 | 36 | 7.25 |
| 31X | 31 MF-Low | Both (collapsed) | 450 | 8 | 76 | 5.8158 |
| 32X | 32 MF-High | Both (collapsed) | 450 | 8 | 78 | 5.6667 |
| 40X | 40 Solar | Both (collapsed) | 400 | 17 | 204 | 1.8775 |
| Total |   |   | 5000 | 99 | 1262 |   |

**Sheet: Raking controls**

| Raking control totals (each margin sums to 87,726) |   |   |   |
|---|---|---|---|
| Margin | Category | Control total | Source |
| Sampling stratum | 11 SF-Low | 17842 | Frame, 08/01/2025 |
| Sampling stratum | 12 SF-Mid | 22915 | Frame, 08/01/2025 |
| Sampling stratum | 13 SF-High | 15268 | Frame, 08/01/2025 |
| Sampling stratum | 21 MH-Low | 7406 | Frame, 08/01/2025 |
| Sampling stratum | 22 MH-High | 6127 | Frame, 08/01/2025 |
| Sampling stratum | 31 MF-Low | 9654 | Frame, 08/01/2025 |
| Sampling stratum | 32 MF-High | 6083 | Frame, 08/01/2025 |
| Sampling stratum | 40 Solar | 2431 | Frame, 08/01/2025 |
| Service district | Clay | 25994 | Frame, 08/01/2025 |
| Service district | Duval North | 25211 | Frame, 08/01/2025 |
| Service district | Duval West | 22879 | Frame, 08/01/2025 |
| Service district | Nassau/Baker | 13642 | Frame, 08/01/2025 |
| Years as account holder | Under 3 | 22896 | Frame, 08/01/2025 |
| Years as account holder | 3 to 9 | 28203 | Frame, 08/01/2025 |
| Years as account holder | 10 or more | 36627 | Frame, 08/01/2025 |
| Own or rent | Own | 62461 | ACS 2019-2023 share (71.2% owner) x 87,726 |
| Own or rent | Rent | 25265 | ACS 2019-2023 share (71.2% owner) x 87,726 |

**Sheet: Weights**

| case\_id | replicate | stratum | district | acct\_years | email\_on\_file | mode | language | status | complete\_date | own\_rent\_reported | own\_rent\_used | own\_rent\_imputed | base\_wt | nr\_cell | nr\_factor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10013 | 1 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-21 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10017 | 7 | 11 | Duval North | 3 to 9 | N | Web | EN | Complete | 2025-09-16 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10018 | 10 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-11-07 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10020 | 5 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-09-13 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10026 | 6 | 11 | Duval North | Under 3 | N | Paper | EN | Complete | 2025-10-23 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10038 | 4 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-09-29 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10057 | 5 | 11 | Duval North | 10 or more | Y | Paper | EN | Complete | 2025-10-14 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10065 | 7 | 11 | Duval North | Under 3 | N | Paper | EN | Complete | 2025-10-08 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10070 | 10 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-11-19 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10072 | 1 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-09-16 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10079 | 7 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-20 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10083 | 9 | 11 | Duval North | 10 or more | N | Web | EN | Complete | 2025-10-14 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10087 | 4 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-09-14 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10089 | 9 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-10-23 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10104 | 5 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-10-05 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10109 | 9 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-11-21 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10111 | 10 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-11-03 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10125 | 3 | 11 | Duval North | 10 or more | N | Web | EN | Complete | 2025-09-25 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10140 | 6 | 11 | Duval North | 3 to 9 | N | Paper | EN | Complete | 2025-10-15 | Rent | Rent | 0 | 19.8244 | 11N | 5.7969 |
| 10142 | 9 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-10-15 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10150 | 1 | 11 | Duval North | 10 or more | Y | Paper | EN | Complete | 2025-10-14 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10151 | 4 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-09-14 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10155 | 6 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-10-06 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10158 | 9 | 11 | Duval North | 3 to 9 | Y | Paper | EN | Complete | 2025-11-05 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10159 | 6 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-10-01 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10171 | 7 | 11 | Duval North | 10 or more | N | Paper | EN | Complete | 2025-10-20 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10172 | 8 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-22 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10177 | 9 | 11 | Duval North | 3 to 9 | N | Web | EN | Complete | 2025-10-21 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10179 | 10 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-11-07 |   | Own | 1 | 19.8244 | 11E | 3.1779 |
| 10180 | 2 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-30 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10188 | 7 | 11 | Duval North | 10 or more | Y | Web | EN | Partial | 2025-09-21 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10192 | 8 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-22 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10196 | 9 | 11 | Duval North | 10 or more | N | Web | EN | Complete | 2025-10-11 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10200 | 10 | 11 | Duval North | Under 3 | N | Paper | EN | Complete | 2025-11-10 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10204 | 2 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-17 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10205 | 8 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-09-17 |   | Own | 1 | 19.8244 | 11E | 3.1779 |
| 10206 | 9 | 11 | Duval North | 10 or more | Y | Paper | EN | Complete | 2025-11-07 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10211 | 9 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-10-14 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10212 | 1 | 11 | Duval North | 10 or more | N | Paper | EN | Complete | 2025-10-14 | Rent | Rent | 0 | 19.8244 | 11N | 5.7969 |
| 10215 | 3 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-11-10 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10223 | 4 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-09-16 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10239 | 5 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-09-13 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10241 | 7 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-10-20 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10242 | 8 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-09-16 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10255 | 3 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-09-24 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10257 | 6 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-10-22 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10262 | 5 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-26 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10264 | 6 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-09-29 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10266 | 1 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-11-11 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10267 | 1 | 11 | Duval North | Under 3 | Y | Web | EN | Complete | 2025-10-16 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10272 | 2 | 11 | Duval North | 10 or more | Y | Paper | EN | Complete | 2025-10-15 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10287 | 4 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-09-17 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10288 | 9 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-11-05 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10290 | 3 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-11-03 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10292 | 4 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-28 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10293 | 5 | 11 | Duval North | 10 or more | N | Web | EN | Complete | 2025-09-23 | Own | Own | 0 | 19.8244 | 11N | 5.7969 |
| 10298 | 9 | 11 | Duval North | 10 or more | Y | Web | EN | Complete | 2025-10-28 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |
| 10308 | 1 | 11 | Duval North | 3 to 9 | Y | Web | EN | Complete | 2025-09-11 | Own | Own | 0 | 19.8244 | 11E | 3.1779 |
| 10309 | 7 | 11 | Duval North | Under 3 | Y | Paper | EN | Complete | 2025-10-14 | Rent | Rent | 0 | 19.8244 | 11E | 3.1779 |

… (1,203 more rows and more columns in the original file)
