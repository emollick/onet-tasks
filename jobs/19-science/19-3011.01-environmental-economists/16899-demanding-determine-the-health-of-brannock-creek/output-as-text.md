# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Brannock\_Creek\_Condition\_Account\_2026.xlsx

[Open the file](output/Brannock_Creek_Condition_Account_2026.xlsx) · Excel workbook, 1.6 MB

**Sheet: Contents**

| Brannock Creek: condition account and workings, determination as of 30 September 2026 |   |
|---|---|
| Supports the determination letter of 30 October 2026 under Article 6 of the Brannock Creek Restoration Trust Agreement. |   |
| Class | Declining |
| Sheet | What it holds |
| Letter\_Figures | START HERE to trace the letter: each printed figure, its live value and its source cell |
| Determination | The five findings and the section 6.2 class test |
| Class\_Sensitivity | What class follows if a finding is wrong |
| Condition\_Account | The section 6.4 condition account in SEEA EA form: variables, indicators, index, weighted by Reach length |
| Benthic | Insect index by station and year, sampling noise, trends |
| Mayflies | Kinds and share of mayflies |
| Flow\_Adjusted | Chemistry trends with creek flow and season removed |
| Salt\_Reach\_A | Road salt against gas-pad brine; other causes in Upper Brannock |
| Outages\_Reach\_B | Plant outages, acid pulses, and the two false alarms left out |
| Loads\_Reach\_D\_E | What Mill Lick Run still delivers; the BC-4 move; the Authority intake |
| Fish | Trout biomass, ages, stocking |
| Submissions | S1-S13 and L1-L6 recomputed, as claimed and like for like |
| Water\_Cost | Authority treatment cost split between source and water quality |
| Chem\_Annual | Water-year averages by station |
| D\_ sheets | Source data as received (files 03 to 09 and 12). Columns added to the right of the source columns are formulas; D\_Taxa carries the source taxon list alongside |
| Conventions |   |
| Blue | Typed in: source data constants, judgments and assumptions |
| Black | Formula |
| Yellow | A judgment or a value not observed at the closing date |
| Water year | October to September, named for the year it ends in |
| Dates | Year-month-day |
| Flow-adjusted / equal flow | Read from a regression at the same creek flow and season, so wet and dry years can be compared |
| Choices made with the data, and why |   |
| BC-4 | Samples to March 2023 are from river mile 3.1 and are used for Reach D. Samples from April 2023 are from river mile 3.9, above Mill Lick Run, and are used for Reach C. The two are never joined. |
| 2024 insects | Taken in July after a flood; all other years are April. Left out of trends. Benthic section 4 shows the result with 2024 left in. |
| Opening and closing biology | Mean of the two April samples either side of the date: 2021 and 2022 for opening; 2025 and 2026, the last two, for closing. |
| Duplicates | Used to measure sampling noise, not in trends. Benthic section 4 shows the result with them averaged in. |
| Aluminum | Not used for trend. The reporting limit was 0.50 mg/L to June 2022 and 0.02 mg/L after. |
| Dorsey Run probe | Two low-pH episodes are instrument faults and are not counted (June 2023, September-October 2025). One outage in August 2023 is not in the log; it is dated from the probe. |
| Trout | Origin is not recorded. Reach A trout are taken as wild because the stocking register shows none there and young of the year appear in every survey. The 2026 trout at BC-3 are taken as hatchery fish. |
| Reach E since 2021 | Inferred from loads: intake (river mile 1.4) less BC-4 (river mile 3.9). Samples are a day apart, so single months are noisy; use the averages. |
| Gauge BG-1 | Flows from 1 April 2026 are provisional. Flow\_Adjusted repeats the BC-3 tests without them. |
| Two outside assumptions | Chloride-to-bromide ratio of shale-gas brine (100) and the chloride content of saturated brine (190,000 mg/L) are general published chemistry, not from the file. Both are editable on Salt\_Reach\_A. To fit what was measured in the creek, brine would need a ratio above about 4,000. |
| Reach findings | A Reach is judged as a whole from its stations. Both Reach A stations are below the SR 4032 crossing; tributaries and the water above it are not sampled. Determination rows 35-39 test what follows if only the sampled main stem is counted. |

**Sheet: Letter\_Figures**

| Every figure in the letter and annex, traced to its cell |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The No. column matches the small grey numbers in the letter. A figure used more than once keeps its first number. Values are live links; click the cell address to go to the working. |   |   |   |   |   |   |
| No. | Where it first appears | What it is | As printed in the letter | Live value | Where it comes from | Agrees? |
| 1 | Opening | Deteriorating length, miles | 13.8 | 13.8 | Determination!C16 | yes |
| 2 | Opening | Improving length, miles | none | 0 | Determination!C15 | yes |
| 3 | Opening | Reaches that do not support their use | three | 3 | Determination!C48 | yes |
| 4 | The finding for each Reach | State line, cold water stream | 50 | 50 | Determination!C43 | yes |
| 5 | The finding for each Reach | State line, high quality stream | 63 | 63 | Determination!C44 | yes |
| 6 | The finding for each Reach | Length of Reach A, miles | 13.8 | 13.8 | Determination!C5 | yes |
| 7 | The finding for each Reach | Insect index, BC-1, 2026 | 65.9 | 65.9 | Benthic!C20 | yes |
| 8 | The finding for each Reach | Insect index, BC-2, 2026 | 64.3 | 64.3 | Benthic!D20 | yes |
| 9 | The finding for each Reach | Kinds of mayfly at BC-1 (and BC-2), 2021 | nine | 9 | Mayflies!C14 | yes |
| 10 | The finding for each Reach | Kinds of mayfly at BC-1 (and BC-2), 2026 | four | 4 | Mayflies!C19 | yes |
| 11 | The finding for each Reach | Length of Reach B, miles | 6.6 | 6.6 | Determination!C6 | yes |
| 12 | The finding for each Reach | Insect index, DR-1, 2026 | 32.5 | 32.5 | Benthic!F20 | yes |
| 13 | The finding for each Reach | Trout surveys at DR-1 with no trout | four | 4 | Determination!C49 | yes |
| 14 | The finding for each Reach | Length of Reach C, miles | 14.9 | 14.9 | Determination!C7 | yes |
| 15 | The finding for each Reach | Insect index, BC-3, 2026 | 57.2 | 57.2 | Benthic!E20 | yes |
| 16 | The finding for each Reach | Insect index, BC-4, 2026 | 55.2 | 55.2 | Benthic!G20 | yes |
| 17 | The finding for each Reach | Insect index, BC-3, 2021 | 56.2 | 56.2 | Benthic!E15 | yes |
| 18 | The finding for each Reach | Length of Reach D, miles | 4.3 | 4.3 | Determination!C8 | yes |
| 19 | The finding for each Reach | Insect index, BC-4 at its old site, 2022 | 29.7 | 29.7 | Benthic!G16 | yes |
| 20 | The finding for each Reach | Mean pH at the intake, water year 2026 | 6.0 | 6 | Loads\_Reach\_D\_E!E35 | yes |
| 21 | The finding for each Reach | Mean iron at the intake, water year 2026, mg/L | 2.3 | 2.3483 | Loads\_Reach\_D\_E!E34 | yes |
| 22 | The finding for each Reach | Iron benchmark, mg/L | 1.5 | 1.5 | Determination!C45 | yes |
| 23 | The finding for each Reach | Length of Reach E, miles | 6.4 | 6.4 | Determination!C9 | yes |
| 24 | The finding for each Reach | Insect index, ML-1, 2021 | 10.5 | 10.5 | Benthic!H15 | yes |
| 25 | The finding for each Reach | Mean pH at ML-1, last three samples | 3.7 | 3.7333 | Loads\_Reach\_D\_E!E39 | yes |
| 26 | The finding for each Reach | Iron entering below RM 3.9 as share of the load expected from Mill Lick | 97 percent | 0.9718 | Loads\_Reach\_D\_E!F12 | yes |
| 27 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-1, 2021 | 76.0 | 76 | Benthic!C15 | yes |
| 28 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-1, 2022 | 73.2 | 73.2 | Benthic!C16 | yes |
| 29 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-1, 2023 | 71.5 | 71.5 | Benthic!C17 | yes |
| 30 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-1, 2025 | 68.7 | 68.7 | Benthic!C19 | yes |
| 31 | Upper Brannock is Deteriorating, and road salt is responsible | River miles from BC-1 to BC-2 | four | 3.9 | Determination!C40 | yes |
| 32 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-2, 2021 | 73.4 | 73.4 | Benthic!D15 | yes |
| 33 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-2, 2022 | 71.8 | 71.8 | Benthic!D16 | yes |
| 34 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-2, 2023 | 69.1 | 69.1 | Benthic!D17 | yes |
| 35 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, BC-2, 2025 | 66.0 | 66 | Benthic!D19 | yes |
| 36 | Upper Brannock is Deteriorating, and road salt is responsible | Hemlock Run, lowest April index 2021-26 | 81.1 | 81.1 | Benthic!B73 | yes |
| 37 | Upper Brannock is Deteriorating, and road salt is responsible | Hemlock Run, highest April index 2021-26 | 84.3 | 84.3 | Benthic!B74 | yes |
| 38 | Upper Brannock is Deteriorating, and road salt is responsible | Standard deviation of one sample, from same-day duplicates | three | 3.1927 | Benthic!E39 | yes |
| 39 | Upper Brannock is Deteriorating, and road salt is responsible | BC-1: fall in the index, April 2021 to April 2026 | ten | 10.1 | Benthic!B83 | yes |
| 40 | Upper Brannock is Deteriorating, and road salt is responsible | BC-2: fall in the index, April 2021 to April 2026 | nine | 9.1 | Benthic!B84 | yes |
| 41 | Upper Brannock is Deteriorating, and road salt is responsible | Kinds of mayfly at BC-1 (and BC-2), 2018 | ten | 10 | Mayflies!C11 | yes |
| 42 | Upper Brannock is Deteriorating, and road salt is responsible | Kinds of mayfly at Hemlock Run, 2026 | ten | 10 | Mayflies!B19 | yes |
| 43 | Upper Brannock is Deteriorating, and road salt is responsible | Salt applied above BC-1, winter 2016-17, tons | 188 | 188 | Salt\_Reach\_A!D9 | yes |
| 44 | Upper Brannock is Deteriorating, and road salt is responsible | Salt applied above BC-1, winter 2025-26, tons | 1,790 | 1790 | Salt\_Reach\_A!D18 | yes |
| 45 | Upper Brannock is Deteriorating, and road salt is responsible | SR 4032 share of the salt, 2025-26 | 60 percent | 0.5978 | Salt\_Reach\_A!H18 | yes |
| 46 | Upper Brannock is Deteriorating, and road salt is responsible | Mean chloride at BC-1, Oct 2012 to Oct 2017, mg/L | 5 | 5.0355 | Salt\_Reach\_A!B47 | yes |
| 47 | Upper Brannock is Deteriorating, and road salt is responsible | Mean chloride at BC-1, water year 2021, mg/L | 28 | 27.6833 | Chem\_Annual!C49 | yes |
| 48 | Upper Brannock is Deteriorating, and road salt is responsible | Mean chloride at BC-1, water year 2026, mg/L | 50 | 50.3583 | Chem\_Annual!C54 | yes |
| 49 | Upper Brannock is Deteriorating, and road salt is responsible | Bromide rise expected if the chloride were brine, mg/L (ratio of 100 assumed) | 0.4 | 0.3868 | Salt\_Reach\_A!D33 | yes |
| 50 | Upper Brannock is Deteriorating, and road salt is responsible | Bromide rise measured at BC-1, mg/L | 0.009 | 0.0092 | Salt\_Reach\_A!D26 | yes |
| 51 | Upper Brannock is Deteriorating, and road salt is responsible | Highest chloride at BC-1 before drilling began, 6 March 2018, mg/L | 58.3 | 58.3 | Salt\_Reach\_A!C48 | yes |
| 52 | Upper Brannock is Deteriorating, and road salt is responsible | Most chloride the 38-barrel release could hold, tons | 1.3 | 1.2653 | Salt\_Reach\_A!D41 | yes |
| 53 | Upper Brannock is Deteriorating, and road salt is responsible | Chloride carried past BC-1, water year 2026, tons | 678 | 677.673 | Salt\_Reach\_A!D42 | yes |
| 54 | Upper Brannock is Deteriorating, and road salt is responsible | Insect index, Hemlock Run, 2025 | 83.6 | 83.6 | Benthic!B19 | yes |
| 55 | Upper Brannock is Deteriorating, and road salt is responsible | Chloride benchmark at water intakes, mg/L | 250 | 250 | Determination!C46 | yes |
| 56 | Upper Brannock is Deteriorating, and road salt is responsible | Brook trout at BC-1, 2026, kg/ha | 34 | 33.5136 | Fish!H13 | yes |
| 57 | Upper Brannock is Deteriorating, and road salt is responsible | Young-of-the-year brook trout caught at BC-1, 2026 | 49 | 49 | Fish!J13 | yes |

… (89 more rows in the original file)

**Sheet: Determination**

| Determination as of 30 September 2026: findings and class test |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Findings (columns E and F) are judgments, typed in. Lengths are Schedule B. The class and every test below are live: change a finding and the class recalculates. |   |   |   |   |   |   |   |   |
| Reach | Name | Length, miles | Designated Use | Supports its use? (Y/N) | Direction | Evidence: use | Evidence: direction | Deciding evidence |
| A | Upper Brannock | 13.8 | HQ-CWF | Y | Deteriorating | Moderate | Strong | Insect index falling at both stations while Hemlock Run holds; six of ten kinds of mayfly gone. Still just above 63, with wild brook trout breeding |
| B | Dorsey Run | 6.6 | CWF | N | Unchanged | Strong | Strong | Index flat near 31 since 2018, far below 50; no trout; acid pulses from plant outages |
| C | Middle Brannock | 14.9 | CWF | Y | Unchanged | Moderate | Strong | Index above 50 at two stations; level since 2018; chemistry level once flow is allowed for |
| D | Lower Brannock | 4.3 | CWF | N | Unchanged | Moderate | Moderate | Last insect sample in the Reach 29.7 (2022); intake still near pH 6 with high iron, unchanged at equal flow |
| E | Mill Lick Run | 6.4 | CWF | N | Unchanged | Moderate | Moderate | Last insect sample 10.5 at pH 3.7 (2021); iron and sulfate it delivers match the old load |
| Assessed Length |   | 46 |   |   |   |   |   |   |
| Class tests, section 6.2 |   |   |   |   |   |   |   |   |
| Length supporting its use, miles |   | 28.7 |   |   |   |   |   |   |
| as share of Assessed Length |   | 0.6239 |   |   |   |   |   |   |
| Length Improving, miles |   | 0 |   |   |   |   |   |   |
| Length Deteriorating, miles |   | 13.8 |   |   |   |   |   |   |
| Length Unchanged, miles |   | 32.2 |   |   |   |   |   |   |
| (a) Every Reach supports its use? |   | no |   |   |   |   |   |   |
| (a) No Reach Deteriorating? |   | no |   |   |   |   |   |   |
| (b) More than half of length supports? |   | yes |   |   |   |   |   |   |
| (b) Improving exceeds Deteriorating? |   | no |   |   |   |   |   |   |
| (b) No supporting Reach is Deteriorating? |   | no |   |   |   |   |   |   |
| (c) Deteriorating does not exceed Improving? |   | no |   |   |   |   |   |   |
| (d) Deteriorating exceeds Improving? |   | yes |   |   |   |   |   |   |
| CLASS |   | Declining |   |   |   |   |   |   |
| 6.2(a) also asks whether use can reasonably be expected to continue. It is not needed here because (a) fails twice without it. |   |   |   |   |   |   |   |   |
| What the strength words mean |   |   |   |   |   |   |   |   |
| Strong | Independent lines of evidence agree, and the other explanations on file fail. |   |   |   |   |   |   |   |
| Moderate | The evidence points one way and is more likely right than not by a clear margin, but rests on a narrow gap, an indirect measure, or a gap in the record. |   |   |   |   |   |   |   |
| Weak | More likely than not, and no more. |   |   |   |   |   |   |   |
| If only the sampled main stem of Reach A were counted, not the whole Reach |   |   |   |   |   |   |   |   |
| River mile of station BC-1 (D\_Grab source, Stations sheet) |   | 16.8 |   |   |   |   |   |   |
| SR 4032 crossing is above it by, miles (register R-017) |   | 0.2 |   |   |   |   |   |   |
| Lower end of Reach A, river mile (Schedule B) |   | 12.4 |   |   |   |   |   |   |
| Main stem from the crossing to the end of Reach A, miles |   | 4.6 |   |   |   |   |   |   |
| Still longer than Improving length? |   | yes: still Declining |   |   |   |   |   |   |
| Distance from BC-1 to BC-2, river miles | BC-2 at 12.9 | 3.9 |   |   |   |   |   |   |
| Benchmarks quoted in the letter (Monitoring Plan, section 4) and counts |   |   |   |   |   |   |   |   |
| Insect index, cold water (CWF) |   | 50 |   |   |   |   |   |   |
| Insect index, high quality (HQ-CWF) |   | 63 |   |   |   |   |   |   |
| Iron, mg/L |   | 1.5 |   |   |   |   |   |   |
| Chloride, mg/L, at water supply intakes |   | 250 |   |   |   |   |   |   |
| Dissolved oxygen, minimum, mg/L |   | 5 |   |   |   |   |   |   |
| Reaches that do not support their use |   | 3 |   |   |   |   |   |   |
| Trout surveys at DR-1, all with no trout |   | 4 |   |   |   |   |   |   |

**Sheet: Class\_Sensitivity**

| Which findings, if wrong, change the class |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row starts from the determination and changes only what is named. Class is computed live from the section 6.2 tests. Blue-on-yellow cells are the ones changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Use A | B | C | D | E | Direction A | B | C | D | E | Supporting, miles | Improving, miles | Deteriorating, miles | Supporting and Deteriorating reaches | Class |
| Determination as made | Y | N | Y | N | N | Deteriorating | Unchanged | Unchanged | Unchanged | Unchanged | 28.7 | 0 | 13.8 | 1 | Declining |
| Use finding for Reach A reversed | N | N | Y | N | N | Deteriorating | Unchanged | Unchanged | Unchanged | Unchanged | 14.9 | 0 | 13.8 | 0 | Declining |
| Use finding for Reach B reversed | Y | Y | Y | N | N | Deteriorating | Unchanged | Unchanged | Unchanged | Unchanged | 35.3 | 0 | 13.8 | 1 | Declining |
| Use finding for Reach C reversed | Y | N | N | N | N | Deteriorating | Unchanged | Unchanged | Unchanged | Unchanged | 13.8 | 0 | 13.8 | 1 | Declining |
| Use finding for Reach D reversed | Y | N | Y | Y | N | Deteriorating | Unchanged | Unchanged | Unchanged | Unchanged | 33 | 0 | 13.8 | 1 | Declining |
| Use finding for Reach E reversed | Y | N | Y | N | Y | Deteriorating | Unchanged | Unchanged | Unchanged | Unchanged | 35.1 | 0 | 13.8 | 1 | Declining |
| Reach A Improving | Y | N | Y | N | N | Improving | Unchanged | Unchanged | Unchanged | Unchanged | 28.7 | 13.8 | 0 | 0 | Recovering |
| Reach A Unchanged | Y | N | Y | N | N | Unchanged | Unchanged | Unchanged | Unchanged | Unchanged | 28.7 | 0 | 0 | 0 | Holding |
| Reach B Improving | Y | N | Y | N | N | Deteriorating | Improving | Unchanged | Unchanged | Unchanged | 28.7 | 6.6 | 13.8 | 1 | Declining |
| Reach B Deteriorating | Y | N | Y | N | N | Deteriorating | Deteriorating | Unchanged | Unchanged | Unchanged | 28.7 | 0 | 20.4 | 1 | Declining |
| Reach C Improving | Y | N | Y | N | N | Deteriorating | Unchanged | Improving | Unchanged | Unchanged | 28.7 | 14.9 | 13.8 | 1 | Holding |
| Reach C Deteriorating | Y | N | Y | N | N | Deteriorating | Unchanged | Deteriorating | Unchanged | Unchanged | 28.7 | 0 | 28.7 | 2 | Declining |
| Reach D Improving | Y | N | Y | N | N | Deteriorating | Unchanged | Unchanged | Improving | Unchanged | 28.7 | 4.3 | 13.8 | 1 | Declining |
| Reach D Deteriorating | Y | N | Y | N | N | Deteriorating | Unchanged | Unchanged | Deteriorating | Unchanged | 28.7 | 0 | 18.1 | 1 | Declining |
| Reach E Improving | Y | N | Y | N | N | Deteriorating | Unchanged | Unchanged | Unchanged | Improving | 28.7 | 6.4 | 13.8 | 1 | Declining |
| Reach E Deteriorating | Y | N | Y | N | N | Deteriorating | Unchanged | Unchanged | Unchanged | Deteriorating | 28.7 | 0 | 20.2 | 1 | Declining |
| A Unchanged and C Improving | Y | N | Y | N | N | Unchanged | Unchanged | Improving | Unchanged | Unchanged | 28.7 | 14.9 | 0 | 0 | Recovering |
| A does not support its use, and C Improving | N | N | Y | N | N | Deteriorating | Unchanged | Improving | Unchanged | Unchanged | 14.9 | 14.9 | 13.8 | 0 | Holding |
| A Unchanged, and does not support its use | N | N | Y | N | N | Unchanged | Unchanged | Unchanged | Unchanged | Unchanged | 14.9 | 0 | 0 | 0 | Holding |
| A Improving and not supporting | N | N | Y | N | N | Improving | Unchanged | Unchanged | Unchanged | Unchanged | 14.9 | 13.8 | 0 | 0 | Holding |
| B and D Improving | Y | N | Y | N | N | Deteriorating | Improving | Unchanged | Improving | Unchanged | 28.7 | 10.9 | 13.8 | 1 | Declining |
| B and E Improving | Y | N | Y | N | N | Deteriorating | Improving | Unchanged | Unchanged | Improving | 28.7 | 13 | 13.8 | 1 | Declining |
| D and E Improving | Y | N | Y | N | N | Deteriorating | Unchanged | Unchanged | Improving | Improving | 28.7 | 10.7 | 13.8 | 1 | Declining |
| B, D and E all Improving | Y | N | Y | N | N | Deteriorating | Improving | Unchanged | Improving | Improving | 28.7 | 17.3 | 13.8 | 1 | Holding |
| C Improving and one of B, D, E Deteriorating (E) | Y | N | Y | N | N | Deteriorating | Unchanged | Improving | Unchanged | Deteriorating | 28.7 | 14.9 | 20.2 | 1 | Declining |
| A does not support, C does not support | N | N | N | N | N | Deteriorating | Unchanged | Unchanged | Unchanged | Unchanged | 0 | 0 | 13.8 | 0 | Declining |
| The Association's case: A Unchanged; B, C, D Improving; D supports | Y | N | Y | Y | N | Unchanged | Improving | Improving | Improving | Unchanged | 33 | 25.8 | 0 | 0 | Recovering |
| Mr. Castillo's L-points all accepted: A Unchanged; C Improving; D supports and Improving; B still does not support | Y | N | Y | Y | N | Unchanged | Unchanged | Improving | Improving | Unchanged | 33 | 19.2 | 0 | 0 | Recovering |
| How to read this. No single use finding matters. Of the ten single changes of direction, only A (either way) and C Improving change the class; B, D and E would all three have to be Improving. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Condition\_Account**

| Section 6.4 ecosystem condition account, Brannock Creek, 1 October 2021 to 30 September 2026 (SEEA EA form) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Three stages, as SEEA EA sets them out: (1) variables in their own units, (2) indicators rescaled from 0 to 1 against a reference level, (3) an index for each Reach, weighted by Reach length for the Creek. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| REFERENCE LEVEL (1.00): Hemlock Run, the unmined, unsalted stream of the same geology, i.e. how the Creek would look without mining or road salt. The first determination (2021) instead measured change against pre-plant 2014 conditions; its figures are not comparable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ZERO LEVEL (0.00): untreated mine water, as measured at Mill Lick Run 2013-21; for chloride, the 250 mg/L benchmark; for the insect index and habitat score, zero. The account describes condition. It supports the findings but does not make them: 6.3(a) puts the living community first. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reference and zero levels |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variable | SEEA EA class | Unit | Reference (1.00) | Zero (0.00) | Scale | Source of reference |   |   |   | Source of zero |   |   |   |   |   |
| Insect index (IBI) | Biotic: compositional state | 0-100 | 82.2 | 0 | straight | Hemlock Run, 13 spring samples |   |   |   | Floor of the index |   |   |   |   |   |
| Kinds of mayfly | Biotic: compositional state | number | 10 | 0 | straight | Hemlock Run, 13 spring samples |   |   |   | None present |   |   |   |   |   |
| Habitat score | Abiotic: physical state | 0-200 | 175.923 | 0 | straight | Hemlock Run, 13 spring samples |   |   |   | Floor of the score |   |   |   |   |   |
| pH | Abiotic: chemical state | pH | 7.0899 | 3.738 | straight | Hemlock Run, 2013-26 |   |   |   | Mill Lick Run, 2013-21 |   |   |   |   |   |
| Iron | Abiotic: chemical state | mg/L | 0.0988 | 13.0025 | log | Hemlock Run, 2013-26 |   |   |   | Mill Lick Run, 2013-21 |   |   |   |   |   |
| Sulfate | Abiotic: chemical state | mg/L | 13.1262 | 517.257 | log | Hemlock Run, 2013-26 |   |   |   | Mill Lick Run, 2013-21 |   |   |   |   |   |
| Chloride | Abiotic: chemical state | mg/L | 3.4375 | 250 | log | Hemlock Run, 2013-26 |   |   |   | Monitoring Plan benchmark (Chapter 93) |   |   |   |   |   |
| Weights (editable) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weight of the biotic side (insect index) in the Reach index |   |   | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Weight of the abiotic side (equal parts habitat, pH, iron, sulfate, chloride) |   |   | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Mayfly kinds are shown but not weighted, because the insect index already counts mayflies. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STAGE 1. Ecosystem condition variable account (biology and habitat: mean of the two April samples either side of each date; chemistry: flow-adjusted to the same standard flow, see Flow\_Adjusted) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variable | SEEA EA class | Unit | Reach A: opening | Reach A: closing | Reach B: opening | Reach B: closing | Reach C: opening | Reach C: closing | Reach D: opening | Reach D: closing | Reach E: opening | Reach E: closing | Creek, length-weighted: opening | Creek, length-weighted: closing | Change |
| Insect index (IBI) | Biotic: compositional state | 0-100 | 73.6 | 66.225 | 31.5 | 31.8 | 55 | 56.05 | 30.2 | 30.2 | 10.5 | 10.5 | 48.6987 | 46.8693 | -1.8293 |
| Kinds of mayfly | Biotic: compositional state | number | 8.5 | 4.5 | 1 | 0.5 | 7 | 5.5 | 0.5 | 0.5 | 0 | 0 | 5.0076 | 3.25 | -1.7576 |
| Habitat score | Abiotic: physical state | 0-200 | 163.75 | 161.75 | 158 | 155 | 161 | 164 | 156 | 156 | 145 | 145 | 158.701 | 158.642 | -0.0587 |
| pH | Abiotic: chemical state | pH | 7.1055 | 7.0672 | 7.1335 | 7.1509 | 7.088 | 7.0659 | 5.901 | 6.0223 | 3.6956 | 3.6956 | 6.5168 | 6.512 | -0.0048 |
| Iron | Abiotic: chemical state | mg/L | 0.1645 | 0.1545 | 0.9651 | 0.9617 | 0.6238 | 0.6286 | 2.4007 | 2.6488 | 12.5099 | 12.1577 | 2.3548 | 2.3271 | -0.0277 |
| Sulfate | Abiotic: chemical state | mg/L | 18.0784 | 17.8665 | 496.699 | 507.402 | 150.615 | 141.378 | 184.525 | 180.215 | 483.287 | 466.384 | 209.964 | 205.69 | -4.2749 |
| Chloride | Abiotic: chemical state | mg/L | 29.1323 | 52.2644 | 9.3569 | 8.7385 | 15.3831 | 24.548 | 12.6841 | 18.8499 | 6.3887 | 6.3887 | 17.1395 | 27.5354 | 10.3959 |
| Yellow = not observed at the closing date. Reach D biology and habitat and Reach E biology, habitat, pH and chloride are carried forward from the last sample because the chemistry still measurable downstream is unchanged; Reach E iron and sulfate are the opening value times the load ratio on … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wild trout, for information (kg/ha, July 2022 and 2026). Not indexed: surveyed in three Reaches only, and the 2026 catch at BC-3 was taken 10 days after stocking. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trout biomass |   | kg/ha | 32.3466 | 33.5136 | 0 | 0 | 1.5169 | hatchery | no survey | no survey | no survey | no survey |   |   |   |
| STAGE 2. Ecosystem condition indicator account (0 = zero level, 1 = reference level; capped at both ends) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variable | SEEA EA class | Unit | Reach A: opening | Reach A: closing | Reach B: opening | Reach B: closing | Reach C: opening | Reach C: closing | Reach D: opening | Reach D: closing | Reach E: opening | Reach E: closing | Creek, length-weighted: opening | Creek, length-weighted: closing | Change |
| Insect index (IBI) | Biotic: compositional state | 0 to 1 | 0.8954 | 0.8057 | 0.3832 | 0.3869 | 0.6691 | 0.6819 | 0.3674 | 0.3674 | 0.1277 | 0.1277 | 0.5924 | 0.5702 | -0.0223 |
| Kinds of mayfly | Biotic: compositional state | 0 to 1 | 0.85 | 0.45 | 0.1 | 0.05 | 0.7 | 0.55 | 0.05 | 0.05 | 0 | 0 | 0.5008 | 0.325 | -0.1758 |
| Habitat score | Abiotic: physical state | 0 to 1 | 0.9308 | 0.9194 | 0.8981 | 0.8811 | 0.9152 | 0.9322 | 0.8868 | 0.8868 | 0.8242 | 0.8242 | 0.9021 | 0.9018 | -0.0003 |
| pH | Abiotic: chemical state | 0 to 1 | 1 | 0.9932 | 1 | 1 | 0.9994 | 0.9928 | 0.6453 | 0.6815 | 0 | 0 | 0.8275 | 0.8268 | -0.0008 |
| Iron | Abiotic: chemical state | 0 to 1 | 0.8954 | 0.9083 | 0.5329 | 0.5336 | 0.6223 | 0.6207 | 0.3462 | 0.326 | 0.0079 | 0.0138 | 0.5801 | 0.5825 | 0.0024 |
| Sulfate | Abiotic: chemical state | 0 to 1 | 0.9129 | 0.9161 | 0.011 | 0.0052 | 0.3358 | 0.3531 | 0.2806 | 0.287 | 0.0185 | 0.0282 | 0.413 | 0.4207 | 0.0077 |
| Chloride | Abiotic: chemical state | 0 to 1 | 0.5015 | 0.3651 | 0.7664 | 0.7824 | 0.6504 | 0.5414 | 0.6954 | 0.603 | 0.8554 | 0.8554 | 0.6551 | 0.5725 | -0.0826 |
| STAGE 3. Ecosystem condition index |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Variable | SEEA EA class | Unit | Reach A: opening | Reach A: closing | Reach B: opening | Reach B: closing | Reach C: opening | Reach C: closing | Reach D: opening | Reach D: closing | Reach E: opening | Reach E: closing | Creek, length-weighted: opening | Creek, length-weighted: closing | Change |
| Biotic index (insect index) |   | 0 to 1 | 0.8954 | 0.8057 | 0.3832 | 0.3869 | 0.6691 | 0.6819 | 0.3674 | 0.3674 | 0.1277 | 0.1277 | 0.5924 | 0.5702 | -0.0223 |
| Abiotic index (habitat and chemistry) |   | 0 to 1 | 0.8481 | 0.8204 | 0.6417 | 0.6405 | 0.7046 | 0.6881 | 0.5708 | 0.5569 | 0.3412 | 0.3443 | 0.6756 | 0.6609 | -0.0147 |
| REACH CONDITION INDEX |   | 0 to 1 | 0.8717 | 0.813 | 0.5125 | 0.5137 | 0.6869 | 0.685 | 0.4691 | 0.4621 | 0.2345 | 0.236 | 0.634 | 0.6155 | -0.0185 |
| Change over the Review Period |   |   |   | -0.0587 |   | 0.0012 |   | -0.0019 |   | -0.007 |   | 0.0016 |   |   |   |
| Reach length, miles |   |   | 13.8 |   | 6.6 |   | 14.9 |   | 4.3 |   | 6.4 |   |   |   |   |
| Is the sign of the change in Reach A robust to the weights? Change with 100% biotic / 100% abiotic |   |   | -0.0897 | -0.0277 |   |   |   |   |   |   |   |   |   |   |   |
| Extent by finding is on the Determination sheet. Angler-days, water cost, volunteer hours and plant hours are services or management effort, not condition, so SEEA EA keeps them out of this account. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest change in any Reach other than A (size only) |   |   | 0.007 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Benthic**

| Stream insect index (IBI) by station and year, and tests of change |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Primary samples, live from D\_Benthic. All samples were taken in April except 2024, which was taken 9-10 July after the April flood. |   |   |   |   |   |   |   |   |   |
| Indices were recomputed from the raw taxa counts and agreed with the contractor's to within rounding (0.05 of a point). |   |   |   |   |   |   |   |   |   |
| 1. Index, primary samples |   |   |   |   |   |   |   |   |   |
| Year | HR-1 | BC-1 | BC-2 | BC-3 | DR-1 | BC-4 | ML-1 | Mean of Trust stations in the report card | Mean of the four stations that never moved (BC-1, BC-2, DR-1, BC-3) |
| 2013 | 82.2 | 80.8 | 78 | 24.9 | 12.7 | 21.8 | 12.8 | 38.5 | 49.1 |
| 2014 | 80 | 79.3 | 78.1 | 26.1 | 12.6 | 22 | 11.6 | 38.2833 | 49.025 |
| 2015 | 83.1 | 81.1 | 76.6 | 33.4 | 17.9 | 25.2 | 13.1 | 41.2167 | 52.25 |
| 2016 | 80.8 | 78.5 | 78.2 | 42.5 | 23.3 | 28.8 | 11.2 | 43.75 | 55.625 |
| 2017 | 83.7 | 81.2 | 77.3 | 46.4 | 28 | 30.7 | 13.3 | 46.15 | 58.225 |
| 2018 | 81.9 | 79.4 | 76.4 | 53.1 | 31 | 29.6 | 10.6 | 46.6833 | 59.975 |
| 2019 | 80.9 | 77.6 | 76.5 | 55.4 | 32.2 | 31.6 | 12.5 | 47.6333 | 60.425 |
| 2020 | 83.2 | 76.6 | 74.8 | 54 | 29 | 30.4 | 11 | 45.9667 | 58.6 |
| 2021 | 82.4 | 76 | 73.4 | 56.2 | 32.4 | 30.7 | 10.5 | 46.5333 | 59.5 |
| 2022 | 84.3 | 73.2 | 71.8 | 53.8 | 30.6 | 29.7 |   | 51.82 | 57.35 |
| 2023 | 81.4 | 71.5 | 69.1 | 56.3 | 32.5 | 54.1 |   | 56.7 | 57.35 |
| 2024 | 65.1 | 55.1 | 54.3 | 43.3 | 23.9 | 41.5 |   | 43.62 | 44.15 |
| 2025 | 83.6 | 68.7 | 66 | 54.9 | 31.1 | 56.7 |   | 55.48 | 55.175 |
| 2026 | 81.1 | 65.9 | 64.3 | 57.2 | 32.5 | 55.2 |   | 55.02 | 54.975 |
| 2. Sampling noise: same-day duplicate samples |   |   |   |   |   |   |   |   |   |
| Station | Year | Primary | Duplicate | Difference |   |   |   |   |   |
| BC-2 | 2013 | 78 | 81.8 | 3.8 |   |   |   |   |   |
| HR-1 | 2014 | 80 | 74.9 | -5.1 |   |   |   |   |   |
| DR-1 | 2015 | 17.9 | 19.4 | 1.5 |   |   |   |   |   |
| BC-3 | 2016 | 42.5 | 36.1 | -6.4 |   |   |   |   |   |
| BC-1 | 2017 | 81.2 | 82.8 | 1.6 |   |   |   |   |   |
| BC-4 | 2018 | 29.6 | 33.7 | 4.1 |   |   |   |   |   |
| BC-3 | 2019 | 55.4 | 52.8 | -2.6 |   |   |   |   |   |
| BC-2 | 2020 | 74.8 | 66.7 | -8.1 |   |   |   |   |   |
| HR-1 | 2021 | 82.4 | 86.1 | 3.7 |   |   |   |   |   |
| BC-1 | 2022 | 73.2 | 78.4 | 5.2 |   |   |   |   |   |
| BC-4 | 2023 | 54.1 | 52.5 | -1.6 |   |   |   |   |   |
| BC-3 | 2024 | 43.3 | 48.9 | 5.6 |   |   |   |   |   |
| DR-1 | 2025 | 31.1 | 27.1 | -4 |   |   |   |   |   |
| BC-2 | 2026 | 64.3 | 68.7 | 4.4 |   |   |   |   |   |
| Standard deviation of one sample (root mean squared difference / root 2) |   |   |   | 3.1927 |   |   |   |   |   |
| Largest duplicate difference, points |   |   |   | 8.1 |   |   |   |   |   |
| 3. Trend across the Review Period: spring samples of 2021, 2022, 2023, 2025 and 2026 (July 2024 left out) |   |   |   |   |   |   |   |   |   |
| Year | HR-1 | BC-1 | BC-2 | BC-3 | DR-1 | BC-1/BC-2 mean |   |   |   |
| 2021 | 82.4 | 76 | 73.4 | 56.2 | 32.4 | 74.7 |   |   |   |
| 2022 | 84.3 | 73.2 | 71.8 | 53.8 | 30.6 | 72.5 |   |   |   |
| 2023 | 81.4 | 71.5 | 69.1 | 56.3 | 32.5 | 70.3 |   |   |   |
| 2025 | 83.6 | 68.7 | 66 | 54.9 | 31.1 | 67.35 |   |   |   |
| 2026 | 81.1 | 65.9 | 64.3 | 57.2 | 32.5 | 65.1 |   |   |   |
| Slope, points a year | -0.2163 | -1.8733 | -1.8337 | 0.2233 | 0.0384 | -1.8535 |   |   |   |
| Standard error | 0.3632 | 0.1403 | 0.0915 | 0.348 | 0.2507 | 0.085 |   |   |   |
| 95% interval, low | -1.3722 | -2.3198 | -2.1251 | -0.8844 | -0.7594 | -2.124 |   |   |   |
| 95% interval, high | 0.9396 | -1.4268 | -1.5424 | 1.3309 | 0.8362 | -1.583 |   |   |   |
| p-value (two-sided) | 0.5935 | 0.0009 | 0.0003 | 0.5669 | 0.8881 | 0.0002 |   |   |   |
| Change over five years at that slope | -1.0814 | -9.3663 | -9.1686 | 1.1163 | 0.1919 | -9.2674 |   |   |   |
| Five-year change, low end | -6.861 | -11.5988 | -10.6253 | -4.4219 | -3.7971 | -10.6199 |   |   |   |
| Five-year change, high end | 4.6982 | -7.1338 | -7.7119 | 6.6545 | 4.1808 | -7.9149 |   |   |   |
| Value on the fitted line, April 2026 | 81.9977 | 66.1895 | 64.1523 | 56.2605 | 31.9198 | 65.1709 |   |   |   |
| Value on the fitted line, April 2027 | 81.7814 | 64.3163 | 62.3186 | 56.4837 | 31.9581 | 63.3174 |   |   |   |
| Value on the fitted line, April 2028 | 81.5651 | 62.443 | 60.4849 | 56.707 | 31.9965 | 61.464 |   |   |   |
| 4. Same test with other choices of years and samples (slope, points a year) |   |   |   |   |   |   |   |   |   |
| Choice | HR-1 | BC-1 | BC-2 | BC-3 | DR-1 |   |   |   |   |
| Spring 2022, 2023, 2025, 2026 only (inside the Review Period) | -0.42 | -1.74 | -1.81 | 0.54 | 0.24 |   |   |   |   |
| Spring 2018 to 2026, without 2024 | 0.0396 | -1.6428 | -1.6347 | 0.3104 | 0.1374 |   |   |   |   |
| 2021 to 2026 with July 2024 left in | -0.7114 | -2.2971 | -2.22 | -0.1343 | -0.1886 |   |   |   |   |

… (19 more rows in the original file)

**Sheet: Mayflies**

| Mayflies: kinds (genera) and share of the insects in each primary sample |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Live from D\_Taxa. Mayflies are the order Ephemeroptera. They are the first group to go when dissolved salt rises. |   |   |   |   |   |   |
| Kinds of mayfly |   |   |   |   |   |   |
| Year | HR-1 | BC-1 | BC-2 | BC-3 | DR-1 | BC-4 |
| 2013 | 10 | 10 | 10 | 1 | 0 | 0 |
| 2014 | 10 | 10 | 10 | 0 | 1 | 2 |
| 2015 | 10 | 10 | 10 | 3 | 0 | 0 |
| 2016 | 10 | 10 | 10 | 2 | 0 | 0 |
| 2017 | 10 | 10 | 10 | 2 | 1 | 1 |
| 2018 | 10 | 10 | 10 | 5 | 1 | 0 |
| 2019 | 10 | 9 | 9 | 6 | 1 | 3 |
| 2020 | 10 | 9 | 9 | 6 | 2 | 1 |
| 2021 | 10 | 9 | 9 | 6 | 1 | 1 |
| 2022 | 10 | 8 | 8 | 8 | 1 | 0 |
| 2023 | 10 | 7 | 7 | 5 | 2 | 4 |
| 2024 | 6 | 5 | 4 | 3 | 2 | 7 |
| 2025 | 10 | 5 | 5 | 5 | 0 | 5 |
| 2026 | 10 | 4 | 4 | 6 | 1 | 6 |
| Mayflies as share of organisms counted |   |   |   |   |   |   |
| Year | HR-1 | BC-1 | BC-2 | BC-3 | DR-1 | BC-4 |
| 2013 | 0.3384 | 0.3774 | 0.348 | 0.0045 | 0 | 0 |
| 2014 | 0.4326 | 0.38 | 0.3945 | 0 | 0.005 | 0.0194 |
| 2015 | 0.4011 | 0.3961 | 0.3723 | 0.078 | 0 | 0 |
| 2016 | 0.3279 | 0.4256 | 0.3843 | 0.0419 | 0 | 0 |
| 2017 | 0.4364 | 0.3516 | 0.3405 | 0.0492 | 0.0632 | 0.0388 |
| 2018 | 0.3897 | 0.3617 | 0.3776 | 0.1946 | 0.0102 | 0 |
| 2019 | 0.3299 | 0.4061 | 0.3991 | 0.1813 | 0.1005 | 0.0236 |
| 2020 | 0.4121 | 0.3441 | 0.3443 | 0.1971 | 0.033 | 0.0047 |
| 2021 | 0.3791 | 0.3112 | 0.2979 | 0.2043 | 0.0529 | 0.0625 |
| 2022 | 0.3726 | 0.2872 | 0.2694 | 0.2105 | 0.0566 | 0 |
| 2023 | 0.37 | 0.2304 | 0.2304 | 0.1856 | 0.0939 | 0.1753 |
| 2024 | 0.3084 | 0.1368 | 0.0549 | 0.1554 | 0.0365 | 0.229 |
| 2025 | 0.3714 | 0.1651 | 0.1616 | 0.1604 | 0 | 0.1683 |
| 2026 | 0.401 | 0.0972 | 0.0863 | 0.1791 | 0.0762 | 0.2205 |
| BC-3: fewest and most kinds, April 2022, 2023 and 2025 |   |   |   | 5 | 8 |   |
| Correlation at BC-1, 2013-2026 without 2024: mean chloride in the water year against |   |   |   |   |   |   |
| Year | Chloride | Index | Mayfly kinds |   |   |   |
| 2013 | 4.9583 | 80.8 | 10 |   |   |   |
| 2014 | 5.1583 | 79.3 | 10 |   |   |   |
| 2015 | 5.1167 | 81.1 | 10 |   |   |   |
| 2016 | 5.15 | 78.5 | 10 |   |   |   |
| 2017 | 4.8583 | 81.2 | 10 |   |   |   |
| 2018 | 11.05 | 79.4 | 10 |   |   |   |
| 2019 | 13.2 | 77.6 | 9 |   |   |   |
| 2020 | 21.5083 | 76.6 | 9 |   |   |   |
| 2021 | 27.6833 | 76 | 9 |   |   |   |
| 2022 | 34.85 | 73.2 | 8 |   |   |   |
| 2023 | 43.05 | 71.5 | 7 |   |   |   |
| 2025 | 45.7364 | 68.7 | 5 |   |   |   |
| 2026 | 50.3583 | 65.9 | 4 |   |   |   |
| Correlation with chloride |   | -0.9684 | -0.9311 |   |   |   |

**Sheet: Flow\_Adjusted**

| Chemistry with the weather taken out: was there a change once creek flow is allowed for? |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dry years concentrate minerals; wet years dilute them. Each regression explains ln(concentration) (pH unlogged) by time (years since 1 Oct 2021), ln(BG-1 daily flow) and season (sine and cosine of month). |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening = value on the fitted line at 1 Oct 2021; closing = at 30 Sep 2026; both at the same standard flow, season-neutral. ML-1 uses Oct 2018 to Dec 2021 only, so it has an opening value and no closing value. |   |   |   |   |   |   |   |   |   |   |   |   |
| Standard flow at BG-1, cfs (median daily flow, 1 Oct 2021 to 30 Sep 2026) |   |   |   |   |   |   | 53.3 |   |   |   |   |   |
| Mean flow, water year 2022, cfs |   |   |   |   |   |   | 48.9301 |   |   |   |   |   |
| Mean flow, water year 2026, cfs (April to September 2026 values are provisional) |   |   |   |   |   |   | 93.6603 |   |   |   |   |   |
| Increase in flow, 2022 to 2026 |   |   |   |   |   |   | 0.9142 |   |   |   |   |   |
| Mean flow, water year 2021, cfs |   |   |   |   |   |   | 60.7381 |   |   |   |   |   |
| Station | Measure | Samples | Yearly change, flow-adjusted | Standard error | p-value | 95% low | 95% high | Share explained (R squared) | Opening, 1 Oct 2021 | Closing, 30 Sep 2026 | Yearly change, NOT flow-adjusted | Reading |
| HR-1 | pH | 20 | -0.0202 | 0.0175 | 0.2667 | -0.0575 | 0.0171 | 0.4445 | 7.1378 | 7.0368 | -0.0354 | no change shown |
| HR-1 | Iron | 20 | 0.0436 | 0.0249 | 0.1003 | -0.0095 | 0.0968 | 0.1808 | 0.0836 | 0.104 | 0.0328 | no change shown |
| HR-1 | Sulfate | 20 | -0.0166 | 0.0183 | 0.3778 | -0.0556 | 0.0223 | 0.0693 | 13.6616 | 12.5727 | -0.0065 | no change shown |
| HR-1 | Chloride | 20 | -0.033 | 0.0191 | 0.1046 | -0.0737 | 0.0077 | 0.1896 | 3.6895 | 3.1284 | -0.0273 | no change shown |
| HR-1 | Conductance | 20 | -0.0219 | 0.0122 | 0.0926 | -0.0479 | 0.0041 | 0.5143 | 96.2444 | 86.2524 | -0.0336 | no change shown |
| BC-1 | pH | 59 | -0.0015 | 0.0117 | 0.8976 | -0.025 | 0.022 | 0.3247 | 7.0613 | 7.0537 | -0.0129 | no change shown |
| BC-1 | Iron | 59 | -0.0167 | 0.0103 | 0.1099 | -0.0374 | 0.0039 | 0.1914 | 0.1457 | 0.134 | -0.0005 | no change shown |
| BC-1 | Sulfate | 59 | 0.002 | 0.0057 | 0.7294 | -0.0095 | 0.0135 | 0.0323 | 16.8507 | 17.0197 | 0.0045 | no change shown |
| BC-1 | Chloride | 59 | 0.1124 | 0.0155 | 0 | 0.0813 | 0.1435 | 0.6293 | 32.2832 | 56.628 | 0.0806 | rising |
| BC-1 | Conductance | 59 | 0.0635 | 0.0098 | 0 | 0.0438 | 0.0832 | 0.6159 | 195.055 | 267.961 | 0.0441 | rising |
| BC-1 | Manganese | 59 | 0.0065 | 0.0131 | 0.6194 | -0.0197 | 0.0328 | 0.0721 | 0.0293 | 0.0303 | 0.0112 | no change shown |
| BC-2 | pH | 58 | -0.0138 | 0.0113 | 0.2297 | -0.0365 | 0.009 | 0.1698 | 7.1497 | 7.0808 | -0.0202 | no change shown |
| BC-2 | Iron | 58 | -0.0094 | 0.0133 | 0.4833 | -0.0362 | 0.0173 | 0.0401 | 0.1834 | 0.1749 | -0.0065 | no change shown |
| BC-2 | Sulfate | 58 | -0.0062 | 0.0054 | 0.2535 | -0.0171 | 0.0046 | 0.1023 | 19.3061 | 18.7132 | -0.0094 | no change shown |
| BC-2 | Chloride | 58 | 0.1224 | 0.0148 | 0 | 0.0927 | 0.152 | 0.648 | 25.9813 | 47.9008 | 0.0899 | rising |
| BC-2 | Conductance | 58 | 0.063 | 0.0077 | 0 | 0.0476 | 0.0784 | 0.6994 | 187.75 | 257.25 | 0.0401 | rising |
| BC-2 | Manganese | 58 | 0.0013 | 0.0084 | 0.8811 | -0.0157 | 0.0182 | 0.0753 | 0.0302 | 0.0303 | 0.0055 | no change shown |
| DR-1 | pH | 59 | 0.0035 | 0.0106 | 0.7447 | -0.0179 | 0.0248 | 0.3161 | 7.1335 | 7.1509 | -0.0176 | no change shown |
| DR-1 | Iron | 59 | -0.0007 | 0.011 | 0.9504 | -0.0228 | 0.0215 | 0.8944 | 0.9651 | 0.9617 | -0.0677 | no change shown |
| DR-1 | Sulfate | 59 | 0.0043 | 0.0045 | 0.3526 | -0.0049 | 0.0134 | 0.992 | 496.699 | 507.402 | -0.1107 | no change shown |
| DR-1 | Chloride | 59 | -0.0137 | 0.0106 | 0.2027 | -0.0349 | 0.0076 | 0.0899 | 9.3569 | 8.7385 | -0.0125 | no change shown |
| DR-1 | Conductance | 59 | 0.0001 | 0.0047 | 0.9788 | -0.0093 | 0.0096 | 0.9896 | 1359.45 | 1360.31 | -0.1033 | no change shown |
| DR-1 | Manganese | 59 | -0.0024 | 0.0097 | 0.8064 | -0.0219 | 0.0171 | 0.914 | 1.0959 | 1.0828 | -0.0748 | no change shown |
| BC-3 | pH | 57 | -0.0044 | 0.0109 | 0.6869 | -0.0263 | 0.0175 | 0.1894 | 7.088 | 7.0659 | -0.017 | no change shown |
| BC-3 | Iron | 57 | 0.0016 | 0.0117 | 0.8953 | -0.022 | 0.0251 | 0.8932 | 0.6238 | 0.6286 | -0.0635 | no change shown |
| BC-3 | Sulfate | 57 | -0.0127 | 0.0055 | 0.0255 | -0.0237 | -0.0016 | 0.9857 | 150.615 | 141.378 | -0.1034 | falling |
| BC-3 | Chloride | 57 | 0.0935 | 0.0107 | 0 | 0.072 | 0.1149 | 0.67 | 15.3831 | 24.548 | 0.067 | rising |
| BC-3 | Conductance | 57 | -0.0003 | 0.0057 | 0.9535 | -0.0118 | 0.0111 | 0.9751 | 489.696 | 488.88 | -0.0718 | no change shown |
| BC-3 | Manganese | 57 | 0.0028 | 0.0111 | 0.7994 | -0.0194 | 0.025 | 0.9112 | 0.4255 | 0.4315 | -0.0701 | no change shown |
| Intake | pH | 60 | 0.0243 | 0.0084 | 0.0055 | 0.0074 | 0.0411 | 0.3474 | 5.901 | 6.0223 | 0.0034 | rising |
| Intake | Iron | 60 | 0.0197 | 0.0119 | 0.1045 | -0.0042 | 0.0435 | 0.8981 | 2.4007 | 2.6488 | -0.0613 | no change shown |
| Intake | Sulfate | 60 | -0.0047 | 0.0061 | 0.444 | -0.017 | 0.0076 | 0.9835 | 184.525 | 180.215 | -0.1089 | no change shown |
| Intake | Chloride | 60 | 0.0792 | 0.0031 | 0 | 0.073 | 0.0855 | 0.9491 | 12.6841 | 18.8499 | 0.0526 | rising |
| Intake | Permanganate dose | 60 | 0.0072 | 0.0082 | 0.3871 | -0.0093 | 0.0236 | 0.9448 | 24.7516 | 25.6537 | -0.0704 | no change shown |
| Intake | Manganese | 60 | -0.0001 | 0.0102 | 0.9887 | -0.0205 | 0.0202 | 0.9124 | 1.1831 | 1.1823 | -0.0724 | no change shown |
| ML-1 | pH | 36 | -0.022 | 0.018 | 0.23 | -0.0586 | 0.0146 | 0.1513 | 3.6956 | n/a | -0.0102 | no change shown |
| ML-1 | Iron | 36 | 0.0068 | 0.0285 | 0.8132 | -0.0513 | 0.0648 | 0.7175 | 12.5099 | n/a | 0.0517 | no change shown |
| ML-1 | Sulfate | 36 | 0.0109 | 0.0113 | 0.3395 | -0.012 | 0.0339 | 0.9782 | 483.287 | n/a | 0.096 | no change shown |
| ML-1 | Chloride | 36 | 0.0369 | 0.0215 | 0.096 | -0.0069 | 0.0806 | 0.2197 | 6.3887 | n/a | 0.0249 | no change shown |
| ML-1 | Conductance | 36 | 0.0096 | 0.0123 | 0.4378 | -0.0154 | 0.0346 | 0.9723 | 1182.56 | n/a | 0.0901 | no change shown |
| ML-1 | Manganese | 36 | -0.0218 | 0.017 | 0.2109 | -0.0565 | 0.013 | 0.9023 | 3.6926 | n/a | 0.0378 | no change shown |
| Changes for logged measures are in log units, close to percent a year; for pH they are pH units a year. |   |   |   |   |   |   |   |   |   |   |   |   |
| Check: BC-3 with provisional flows left out (samples to March 2026 only) |   |   |   |   |   |   |   |   |   |   |   |   |
| BC-3 | pH | 51 | 0.0012 | 0.013 | 0.9253 |   |   |   |   |   |   |   |
| BC-3 | Iron | 51 | 0.0047 | 0.0139 | 0.7372 |   |   |   |   |   |   |   |
| BC-3 | Sulfate | 51 | -0.0103 | 0.0064 | 0.1126 |   |   |   |   |   |   |   |
| BC-3 | Chloride | 51 | 0.0991 | 0.0129 | 0 |   |   |   |   |   |   |   |
| BC-3 | Conductance | 51 | 0.0033 | 0.0066 | 0.6158 |   |   |   |   |   |   |   |

… (425 more rows in the original file)

**Sheet: Salt\_Reach\_A**

| Reach A: where the chloride comes from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Station BC-1 unless stated. 1 cfs x 1 mg/L = 5.394 lb a day. Tons are short tons (2,000 lb). |   |   |   |   |   |   |   |
| 1. Road salt applied above BC-1 and chloride in the creek |   |   |   |   |   |   |   |
| Water year | SR 4032, tons | Commerce Park, tons | Total salt, tons | Chloride in that salt, tons (x 35.45/58.44) | Mean chloride at BC-1, mg/L | Chloride carried past BC-1, tons a year (grab samples) | SR 4032 share |
| 2013 | 205 | 0 | 205 | 124.354 | 4.9583 | 71.1577 | 1 |
| 2014 | 248 | 0 | 248 | 150.438 | 5.1583 | 55.4967 | 1 |
| 2015 | 240 | 0 | 240 | 145.585 | 5.1167 | 50.2891 | 1 |
| 2016 | 196 | 0 | 196 | 118.895 | 5.15 | 40.3196 | 1 |
| 2017 | 188 | 0 | 188 | 114.042 | 4.8583 | 63.5532 | 1 |
| 2018 | 560 | 0 | 560 | 339.699 | 11.05 | 173.522 | 1 |
| 2019 | 690 | 150 | 840 | 509.548 | 13.2 | 160.588 | 0.8214 |
| 2020 | 640 | 180 | 820 | 497.416 | 21.5083 | 160.666 | 0.7805 |
| 2021 | 810 | 330 | 1140 | 691.53 | 27.6833 | 217.294 | 0.7105 |
| 2022 | 845 | 350 | 1195 | 724.893 | 34.85 | 255.293 | 0.7071 |
| 2023 | 790 | 340 | 1130 | 685.464 | 43.05 | 324.131 | 0.6991 |
| 2024 | 860 | 610 | 1470 | 891.709 | 44.8 | 586.134 | 0.585 |
| 2025 | 1010 | 680 | 1690 | 1025.16 | 45.7364 | 537.885 | 0.5976 |
| 2026 | 1070 | 720 | 1790 | 1085.82 | 50.3583 | 677.673 | 0.5978 |
| Correlation of salt tonnage with mean chloride, 14 winters |   |   |   |   | 0.9657 |   |   |
| Salt 2025-26 divided by 2016-17 |   |   |   |   | 9.5213 |   |   |
| 2. Fingerprint of the added chloride: before (water years 2013-17) against the Review Period (2022-26) |   |   |   |   |   |   |   |
| Measure, mg/L | BC-1 2013-17 | BC-1 2022-26 | Added at BC-1 | BC-2 2013-17 | BC-2 2022-26 | Added at BC-2 |   |
| Chloride | 5.0483 | 43.7254 | 38.6771 | 5.165 | 36.1155 | 30.9505 |   |
| Sodium | 2.6283 | 26.0424 | 23.414 | 2.5783 | 21.0966 | 18.5182 |   |
| Bromide | 0.016 | 0.0252 | 0.0092 | 0.0162 | 0.0237 | 0.0075 |   |
| Calcium | 12.635 | 13.4085 | 0.7735 | 14.385 | 15.2431 | 0.8581 |   |
| Sulfate | 17.155 | 16.9644 | -0.1906 | 19.0533 | 19.0517 | -0.0016 |   |
| Added chloride / added bromide (by weight) |   |   | 4210.37 |   |   | 4113.81 |   |
| Added sodium / added chloride (by weight). Pure rock salt = 0.65 |   |   | 0.6054 |   |   | 0.5983 |   |
| ASSUMPTION: chloride/bromide weight ratio of shale-gas brine (general published chemistry, about 80 to 150; not from the file) |   |   | 100 |   |   |   |   |
| Bromide the creek should have gained if the added chloride were brine, mg/L |   |   | 0.3868 |   |   |   |   |
| Bromide actually gained, as share of that |   |   | 0.0238 |   |   |   |   |
| Times too little bromide for brine |   |   | 42.1037 |   |   |   |   |
| 3. The September 2019 release |   |   |   |   |   |   |   |
| Volume, barrels (register R-023) |   |   | 38 |   |   |   |   |
| Litres per barrel |   |   | 158.987 |   |   |   |   |
| ASSUMPTION: chloride at the most salt water can hold (saturated brine), mg/L |   |   | 190000 |   |   |   |   |
| Most chloride the whole release could contain, tons |   |   | 1.2653 |   |   |   |   |
| Chloride carried past BC-1 in water year 2026, tons |   |   | 677.673 |   |   |   |   |
| Ratio |   |   | 535.571 |   |   |   |   |
| 4. Timing: chloride at BC-1 before the gas pad (drilling began 4 June 2018) and after the road opened (10 November 2017) |   |   |   |   |   |   |   |
| Period | Mean chloride, mg/L | Highest, mg/L | Samples |   |   |   |   |
| Oct 2012 to Oct 2017 | 5.0355 | 6 | 62 |   |   |   |   |
| Nov 2017 (after opening) to May 2018 | 14.9333 | 58.3 | 6 |   |   |   |   |
| Jun to Sep 2018 | 8.425 | 9.2 | 4 |   |   |   |   |
| Highest pre-pad reading: BC-1, 6 March 2018 (D\_Grab) |   |   |   |   |   |   |   |
| 5. Why chloride is highest in late summer (BC-1, water years 2022-26) |   |   |   |   |   |   |   |
| Month | Mean chloride, mg/L | Mean flow at BC-1, cfs | Mean chloride load, lb a day | Mean chloride before the widening, 2013-17, mg/L |   |   |   |
| 10 | 43.52 | 6.86 | 1601.04 | 4.84 |   |   |   |
| 11 | 45.02 | 6.24 | 1382.77 | 5.1 |   |   |   |
| 12 | 58.1 | 7.06 | 2191.46 | 4.98 |   |   |   |
| 1 | 39.98 | 8.96 | 2012.79 | 4.98 |   |   |   |
| 2 | 45.62 | 19.34 | 5123.31 | 5.1 |   |   |   |
| 3 | 40.8 | 14.1 | 3028.62 | 5.02 |   |   |   |
| 4 | 32.36 | 25.2 | 4278.82 | 4.96 |   |   |   |
| 5 | 36.54 | 15.8 | 3090.89 | 5.16 |   |   |   |
| 6 | 34.82 | 18.88 | 3592.99 | 4.7 |   |   |   |
| 7 | 44.96 | 7.18 | 1779.02 | 5.4 |   |   |   |
| 8 | 46.16 | 7.78 | 1967.13 | 5.18 |   |   |   |
| 9 | 56.24 | 4.06 | 1280.72 | 5.16 |   |   |   |

… (12 more rows in the original file)

**Sheet: Outages\_Reach\_B**

| Dorsey plant outages and the acid pulses that followed |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Log times from the operator's book. Pulse = hours with sonde pH below 6.0 between the log start and six hours after the log end. Blue = typed from the log; everything else is live on D\_Sonde and D\_Grab. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Feed off | Feed on | Cause in log | Hours off | Hours with pH below 6 | Lowest pH | Mean pH in pulse | Day of week it began | Monthly samples taken during it | Days from feed back on to next monthly sample | Days since previous outage ended |
| 1 | 2021-11-13 02:29 | 2021-11-15 | Feed pump tripped | 45.5167 | 46 | 4.48 | 4.7657 | Sat | 0 | 22.4271 |   |
| 2 | 2022-02-18 19:45 | 2022-02-20 23:00 | Ice storm, generator would not start | 51.25 | 53 | 4.02 | 4.3085 | Fri | 0 | 8.4688 | 95.8229 |
| 3 | 2022-05-28 11:27 | 2022-05-30 01:00 | Slaker jammed | 37.55 | 38 | 4.41 | 4.6826 | Sat | 0 | 8.3854 | 96.5187 |
| 4 | 2022-08-20 04:08 | 2022-08-22 17:00 | Ran out of lime | 60.8667 | 61 | 4.5 | 4.7262 | Sat | 0 | 14.7188 | 82.1306 |
| 5 | 2022-12-23 21:30 | 2022-12-26 23:00 | Slurry line froze | 73.5 | 75 | 4.05 | 4.3223 | Fri | 0 | 7.4688 | 123.188 |
| 6 | 2023-03-25 16:35 | 2023-03-27 01:00 | Trash rack plugged | 32.4167 | 33 | 4.54 | 4.8282 | Sat | 0 | 8.3854 | 88.7326 |
| 7 | 2023-08-12 13:00 | 2023-08-14 09:00 | NOT LOGGED. Relief operator; times inferred from the sonde | 44 | 44 | 4.18 | 4.4252 | Sat | 0 | 22.0521 | 138.5 |
| 8 | 2023-10-21 01:08 | 2023-10-22 17:00 | Mixer gearbox | 39.8667 | 39 | 4.67 | 4.9641 | Sat | 0 | 15.7188 | 67.6722 |
| 9 | 2024-01-13 06:26 | 2024-01-15 15:00 | Snow, power out | 56.5667 | 57 | 4.32 | 4.5565 | Sat | 0 | 21.8021 | 82.5597 |
| 10 | 2024-04-12 03:20 | 2024-04-14 21:00 | Flood, no access | 65.6667 | 67 | 4.32 | 4.6028 | Fri | 0 | 22.5521 | 87.5139 |
| 11 | 2024-07-20 18:35 | 2024-07-22 06:00 | Lightning, controller | 35.4167 | 36 | 4.66 | 4.91 | Sat | 0 | 15.1771 | 96.8993 |
| 12 | 2024-11-29 09:36 | 2024-12-01 23:00 | Holiday weekend, alarm did not call | 61.4 | 62 | 4.37 | 4.5731 | Fri | 0 | 1.4688 | 130.15 |
| 13 | 2025-02-15 23:06 | 2025-02-17 16:00 | Slurry line plugged | 40.9 | 43 | 3.87 | 4.2609 | Sat | 0 | 14.7604 | 76.0042 |
| 14 | 2025-04-29 17:13 | 2025-05-03 09:00 | Windstorm, generator quit | 87.7833 | 88 | 4.11 | 4.3394 | Tue | 0 | 3.0521 | 71.0507 |
| 15 | 2025-08-16 05:07 | 2025-08-17 11:00 | Float switch stuck | 29.8833 | 30 | 4.42 | 4.7463 | Sat | 0 | 50.9688 | 104.838 |
| 16 | 2025-11-15 14:39 | 2025-11-17 14:00 | Silo hose split | 47.35 | 47 | 4.61 | 4.8709 | Sat | 0 | 14.8438 | 90.1521 |
| 17 | 2026-01-24 20:12 | 2026-01-27 18:00 | Slurry line froze | 69.8 | 70 | 4.32 | 4.5217 | Sat | 0 | 6.6771 | 68.2583 |
| 18 | 2026-05-23 08:45 | 2026-05-25 05:00 | Breaker tripped | 44.25 | 45 | 4.12 | 4.4518 | Sat | 0 | 8.2188 | 115.615 |
| 19 | 2026-07-18 15:49 | 2026-07-20 19:00 | Slaker motor | 51.1833 | 52 | 4.18 | 4.4619 | Sat | 0 | 14.6354 | 54.4507 |
| Outages that sent acid water down Dorsey Run |   |   |   | 19 |   |   |   |   |   |   |   |
| of which in the log |   |   |   | 18 |   |   |   |   |   |   |   |
| Hours with pH below 6 |   |   |   | 986 |   |   |   |   |   |   |   |
| Hours with a sonde reading, Review Period |   |   |   | 43430 |   |   |   |   |   |   |   |
| Share of hours |   |   |   | 0.0227 |   |   |   |   |   |   |   |
| Lowest pH |   |   |   | 3.87 |   |   |   |   |   |   |   |
| Highest of the event minimums |   |   |   | 4.67 |   |   |   |   |   |   |   |
| Shortest pulse, hours |   |   |   | 30 |   |   |   |   |   |   |   |
| Longest pulse, hours |   |   |   | 88 |   |   |   |   |   |   |   |
| Outages a year |   |   |   | 3.8 |   |   |   |   |   |   |   |
| Longest run of days between outages |   |   |   | 138.5 |   |   |   |   |   |   |   |
| Outages beginning on a Friday or Saturday |   |   |   | 18 |   |   |   |   |   |   |   |
| Monthly samples taken during any of them |   |   |   | 0 |   |   |   |   |   |   |   |
| Closest a monthly sample came after one, days |   |   |   | 1.4688 |   |   |   |   |   |   |   |
| Monthly samples at DR-1 in the Review Period |   |   |   | 59 |   |   |   |   |   |   |   |
| Lowest pH in those samples |   |   |   | 6.9 |   |   |   |   |   |   |   |
| of which with iron above 1.5 mg/L |   |   |   | 4 |   |   |   |   |   |   |   |
| Monthly samples at DR-1 taken on a Tuesday, Review Period |   |   |   | 59 |   |   |   |   |   |   |   |
| Highest pH in those samples |   |   |   | 7.4 |   |   |   |   |   |   |   |
| Feed hours logged (59 months; August 2023 was not read) |   |   |   | 42141 |   |   |   |   |   |   |   |
| Hours in those months |   |   |   | 43080 |   |   |   |   |   |   |   |
| Share of hours in operation |   |   |   | 0.9782 |   |   |   |   |   |   |   |
| Low sonde readings that were NOT outages, and how that was established |   |   |   |   |   |   |   |   |   |   |   |
|   | From | To | Why excluded | Hours below pH 6 (not counted) | Mean conductance, uS/cm | Monthly sample pH in the window |   |   |   |   |   |
|   | 2023-06-10 | 2023-06-14 10:59 | Probe hanging in air: conductance reads about 3 where the creek reads about 1,200; log of 14 June says the cable had been moved | 99 | 3.4646 | none |   |   |   |   |   |
|   | 2025-09-20 | 2025-10-14 10:59 | Probe fouled: slow slide over weeks, not a drop in an hour; back to normal after cleaning on 14 October; the hand sample of 7 October read 7.1 while the probe read 6.0 | 174 | 1490.22 | 7.1 |   |   |   |   |   |
|   | 2024-09-10 08:00 | 2024-09-10 18:10 | Planned shutdown with the inflow held in pond 2. No pulse, which shows what a contained stoppage looks like | 0 |   |   |   |   |   |   |   |
| Check: all sonde hours below pH 6 |   |   |   | 1259 |   |   |   |   |   |   |   |
| Outage hours plus the two excluded episodes |   |   |   | 1259 |   |   |   |   |   |   |   |
| August 2023: the operator could not say when feed was off; the probe shows one pulse, 12-14 August. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Loads\_Reach\_D\_E**

| Mill Lick Run (Reach E) and Lower Brannock (Reach D) since monitoring stopped |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Whatever passes the intake at river mile 1.4 but not the SR 981 bridge at river mile 3.9 entered in between. Mill Lick Run is the only recorded mine discharge there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load, lb a day = concentration x flow x 5.394. Bridge samples are Tuesdays, intake samples the Wednesday after. Intake flow is gauge BG-1, at the intake. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   | Sulfate | Iron |   |   |   |   |   |   |   |   |   |   |
| Slope of ln(load at ML-1) on ln(flow at BG-1 that day), Oct 2018 to Dec 2021 |   |   |   | 0.3558 | 0.6299 |   |   |   |   |   |   |   |   |   |   |
| Intercept |   |   |   | 8.6065 | 3.8702 |   |   |   |   |   |   |   |   |   |   |
| Scale factor so the relation reproduces the measured total |   |   |   | 1.0024 | 1.0135 |   |   |   |   |   |   |   |   |   |   |
| Mean load measured at ML-1, Oct 2018 to Dec 2021, lb a day |   |   |   | 22764.8 | 619.306 |   |   |   |   |   |   |   |   |   |   |
| Mean load entering between RM 3.9 and RM 1.4, Apr 2023 to Sep 2026, lb a day |   |   |   | 23062.2 | 662.677 |   |   |   |   |   |   |   |   |   |   |
| Mean load expected from Mill Lick at those flows if nothing had changed, lb a day |   |   |   | 23898.1 | 681.879 |   |   |   |   |   |   |   |   |   |   |
| Entering / expected |   |   |   | 0.965 | 0.9718 |   |   |   |   |   |   |   |   |   |   |
| Mean load at the intake, Apr 2023 to Sep 2026, lb a day |   |   |   | 55673.5 | 823.98 |   |   |   |   |   |   |   |   |   |   |
| Share of the intake load that enters below RM 3.9 |   |   |   | 0.4142 | 0.8042 |   |   |   |   |   |   |   |   |   |   |
| Paired sampling dates, Apr 2023 to Sep 2026 |   |   |   | 42 | 42 |   |   |   |   |   |   |   |   |   |   |
| Water year 2026 only: entering / expected |   |   |   | 1.0021 | 0.9682 |   |   |   |   |   |   |   |   |   |   |
| Check of the method while ML-1 was still sampled (Oct 2018 to Dec 2021) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load at BC-3 plus load at ML-1, mean, lb a day |   |   |   | 51468.1 | 742.955 |   |   |   |   |   |   |   |   |   |   |
| Load at the intake on the same months, mean, lb a day |   |   |   | 55841.1 | 776.651 |   |   |   |   |   |   |   |   |   |   |
| The BC-4 move: same station number, different reach |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Window |   |   |   | Flow BC-4 / BC-3 | pH at BC-4 | Iron at BC-4 | pH at intake | Iron at intake |   | River mile, BC-4 to March 2023 (Monitoring Plan, rev. 5) | River mile, BC-4 from April 2023 (Stations sheet) | River mile, mouth of Mill Lick Run (Schedule B) | River mile, Authority intake |   |   |
| Twelve months before (Apr 2022 to Mar 2023), river mile 3.1 |   |   |   | 1.392 | 5.825 | 3.6592 | 6 | 3.3825 |   | 3.1 | 3.9 | 3.6 | 1.4 |   |   |
| Twelve months after (Apr 2023 to Mar 2024), river mile 3.9 |   |   |   | 1.1231 | 7.0583 | 0.6392 | 5.9583 | 2.9858 |   |   |   |   |   |   |   |
| Last sample at the old site 7 March 2023; first at the bridge 4 April 2023 (Monitoring Plan revision 5 dated 20 March 2023; flow ratio and pH step together). |   |   |   |   |   |   |   |   |   | pH at BC-4, March 2023 sample |   |   | 5.9 |   |   |
|   |   |   |   |   |   |   |   |   |   | pH at BC-4, April 2023 sample |   |   | 7.1 |   |   |
| Reach D at the Authority intake, river mile 1.4, Review Period |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monthly samples |   |   |   | 60 |   |   |   |   |   |   |   |   |   |   |   |
| Mean pH |   |   |   | 5.965 |   |   |   |   |   |   |   |   |   |   |   |
| Samples below pH 6.0 |   |   |   | 26 |   |   |   |   |   |   |   |   |   |   |   |
| Mean iron, mg/L |   |   |   | 2.7258 |   |   |   |   |   |   |   |   |   |   |   |
| Samples above 1.5 mg/L iron |   |   |   | 57 |   |   |   |   |   |   |   |   |   |   |   |
| Mean iron in water year 2026, mg/L |   |   |   | 2.3483 |   |   |   |   |   |   |   |   |   |   |   |
| Mean pH in water year 2026 |   |   |   | 6 |   |   |   |   |   |   |   |   |   |   |   |
| Mean iron in water year 2022, mg/L |   |   |   | 2.8917 |   |   |   |   |   |   |   |   |   |   |   |
| Iron at BC-4 (river mile 3.9), water year 2026, mg/L |   |   |   | 0.5575 |   |   |   |   |   |   |   |   |   |   |   |
| pH at BC-4 (river mile 3.9), water year 2026 |   |   |   | 7.125 |   |   |   |   |   |   |   |   |   |   |   |
| Last pH at ML-1: mean of water year 2022 samples (October to December 2021) |   |   |   | 3.7333 |   |   |   |   |   |   |   |   |   |   |   |
| Paired monthly data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Intake sample | BC-4 sample | Water year | Flow at intake, cfs | Sulfate, intake | Iron, intake | Flow at BC-4, cfs | Sulfate, BC-4 | Iron, BC-4 | Sulfate load at intake | Iron load at intake | Sulfate load at BC-4 | Iron load at BC-4 | Sulfate entering between | Iron entering between | Flow at ML-1, cfs |
| 2018-10-03 | 2018-10-02 | 2019 | 49.5 | 179 | 2.4 | 30.6 | 283 | 4.19 | 47793.5 | 640.807 | 46711 | 691.586 | 1082.58 | -50.7791 |   |
| 2018-11-07 | 2018-11-06 | 2019 | 33.7 | 237 | 2.6 | 31.1 | 239 | 4.7 | 43081.3 | 472.622 | 40093.1 | 788.441 | 2988.28 | -315.819 | 5.2 |
| 2018-12-05 | 2018-12-04 | 2019 | 152.8 | 97 | 1.39 | 77.1 | 133 | 2.23 | 79947.7 | 1145.64 | 55311.7 | 927.407 | 24636 | 218.236 | 15.1 |
| 2019-01-02 | 2019-01-01 | 2019 | 70.3 | 148 | 2.39 | 46.3 | 184 | 3.24 | 56121.3 | 906.284 | 45952.6 | 809.165 | 10168.8 | 97.119 | 7.7 |
| 2019-02-06 | 2019-02-05 | 2019 | 69.9 | 144 | 2.36 | 83.8 | 143 | 3.03 | 54293.8 | 889.816 | 64638.5 | 1369.61 | -10344.6 | -479.796 | 15.5 |
| 2019-03-06 | 2019-03-05 | 2019 | 175 | 86 | 1.49 | 65 | 162 | 2.74 | 81179.7 | 1406.49 | 56798.8 | 960.671 | 24380.9 | 445.814 | 10.7 |
| 2019-04-03 | 2019-04-02 | 2019 | 85.4 | 139 | 2.22 | 101.6 | 123 | 2.49 | 64030 | 1022.64 | 67407.7 | 1364.6 | -3377.72 | -341.958 | 18.2 |
| 2019-05-08 | 2019-05-07 | 2019 | 109.3 | 112 | 1.98 | 102 | 115 | 2.24 | 66031.2 | 1167.34 | 63271.6 | 1232.42 | 2759.57 | -65.084 | 18.8 |
| 2019-06-05 | 2019-06-04 | 2019 | 69.7 | 161 | 2.04 | 63.6 | 151 | 2.65 | 60529.8 | 766.962 | 51801.8 | 909.105 | 8728.03 | -142.143 | 11.8 |
| 2019-07-03 | 2019-07-02 | 2019 | 100.2 | 112 | 1.98 | 122.6 | 108 | 2.21 | 60533.6 | 1070.15 | 71420.9 | 1461.48 | -10887.2 | -391.335 | 22.6 |
| 2019-08-07 | 2019-08-06 | 2019 | 47.5 | 218 | 2.52 | 46.9 | 182 | 3.14 | 55854.9 | 645.662 | 46042.1 | 794.353 | 9812.76 | -148.691 | 8.7 |
| 2019-09-04 | 2019-09-03 | 2019 | 55 | 171 | 2.33 | 32.5 | 238 | 3.52 | 50730.6 | 691.241 | 41722.6 | 617.074 | 9007.98 | 74.1675 |   |
| 2019-10-02 | 2019-10-01 | 2020 | 11.3 | 476 | 4.37 | 11 | 514 | 6.02 | 29013.2 | 266.361 | 30497.7 | 357.191 | -1484.43 | -90.8296 |   |
| 2019-11-06 | 2019-11-05 | 2020 | 19 | 331 | 3.84 | 16.2 | 383 | 4.24 | 33922.9 | 393.546 | 33467.6 | 370.503 | 455.254 | 23.0432 | 2.7 |
| 2019-12-04 | 2019-12-03 | 2020 | 19.8 | 353 | 3.96 | 24.1 | 342 | 3.52 | 37700.8 | 422.933 | 44458.4 | 457.584 | -6757.6 | -34.6511 | 4.4 |
| 2020-01-08 | 2020-01-07 | 2020 | 21.1 | 315 | 3.88 | 22 | 297 | 3.94 | 35851.2 | 441.596 | 35244.4 | 467.552 | 606.825 | -25.9559 | 4 |
| 2020-02-05 | 2020-02-04 | 2020 | 190.4 | 80 | 1.44 | 42.1 | 204 | 2.77 | 82161.4 | 1478.91 | 46325.8 | 629.032 | 35835.6 | 849.873 | 7.6 |
| 2020-03-04 | 2020-03-03 | 2020 | 53.1 | 163 | 2.52 | 56.8 | 186 | 2.14 | 46686.7 | 721.782 | 56986.5 | 655.652 | -10299.8 | 66.1304 | 9.2 |
| 2020-04-08 | 2020-04-07 | 2020 | 145.8 | 99 | 1.71 | 86.9 | 131 | 2.37 | 77858.1 | 1344.82 | 61404.8 | 1110.91 | 16453.3 | 233.911 | 16.2 |
| 2020-05-06 | 2020-05-05 | 2020 | 84.8 | 133 | 1.68 | 77.6 | 153 | 2.08 | 60835.7 | 768.451 | 64041.9 | 870.635 | -3206.19 | -102.184 | 15.4 |
| 2020-06-03 | 2020-06-02 | 2020 | 54.4 | 194 | 2.11 | 54.6 | 178 | 3.58 | 56926.1 | 619.145 | 52423.2 | 1054.35 | 4502.91 | -435.209 | 10 |
| 2020-07-08 | 2020-07-07 | 2020 | 36 | 243 | 2.52 | 31.9 | 241 | 3.31 | 47186.7 | 489.344 | 41468.5 | 569.547 | 5718.18 | -80.2034 | 6.6 |

… (74 more rows and more columns in the original file)

**Sheet: Fish**

| Trout biomass and who the trout were |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Biomass = weight of all trout caught over wetted area (the contractor's method). Trout under 90 mm are that year's young. Live from D\_Fish. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey | Station | Date | Area, hectares | Brook, kg/ha | Brown, kg/ha | Rainbow, kg/ha | All trout, kg/ha | Trout caught | Young of the year (under 90 mm) | Shortest, mm | Longest, mm | Mean length, mm | Other fish caught |
| EF14-BC-1 | BC-1 | 2014-07-22 | 0.1128 | 28.5807 | 0 | 0 | 28.5807 | 127 | 48 | 52 | 210 | 118.118 | 129 |
| EF14-DR-1 | DR-1 | 2014-07-23 | 0.08 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   | 0 |
| EF14-BC-3 | BC-3 | 2014-07-24 | 0.432 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   | 4 |
| EF18-BC-1 | BC-1 | 2018-07-17 | 0.1152 | 28.5651 | 0 | 0 | 28.5651 | 136 | 55 | 54 | 211 | 116.368 | 114 |
| EF18-DR-1 | DR-1 | 2018-07-18 | 0.082 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   | 10 |
| EF18-BC-3 | BC-3 | 2018-07-19 | 0.435 | 0 | 0.571 | 0 | 0.571 | 2 | 0 | 214 | 247 | 230.5 | 260 |
| EF22-BC-1 | BC-1 | 2022-07-19 | 0.1128 | 32.3466 | 0 | 0 | 32.3466 | 129 | 44 | 53 | 224 | 123.961 | 128 |
| EF22-DR-1 | DR-1 | 2022-07-20 | 0.078 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   | 8 |
| EF22-BC-3 | BC-3 | 2022-07-21 | 0.426 | 0 | 0.7815 | 0.7354 | 1.5169 | 4 | 0 | 163 | 302 | 236 | 241 |
| EF26-BC-1 | BC-1 | 2026-07-21 | 0.1104 | 33.5136 | 0 | 0 | 33.5136 | 136 | 49 | 55 | 217 | 121.015 | 127 |
| EF26-DR-1 | DR-1 | 2026-07-22 | 0.084 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   | 14 |
| EF26-BC-3 | BC-3 | 2026-04-28 | 0.432 | 0 | 19.0664 | 34.9377 | 54.0042 | 91 | 0 | 238 | 351 | 288.363 | 257 |
| Stocking before the 2026 survey at BC-3 (river mile 7.2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date stocked |   |   | 2026-04-18 |   |   |   |   |   |   |   |   |   |   |
| Days before the survey |   |   | 10 |   |   |   |   |   |   |   |   |   |   |
| Rainbow and brown trout stocked |   |   | 1450 |   |   |   |   |   |   |   |   |   |   |
| Mean length stocked, mm |   |   | 284.48 |   |   |   |   |   |   |   |   |   |   |
| Trout stocked 2023 to 2026, total |   |   | 5620 |   |   |   |   |   |   |   |   |   |   |

… (13 more sheets in the original file: Submissions, Water\_Cost, Chem\_Annual, D\_Grab, D\_Benthic, D\_Taxa, D\_Fish, D\_Sonde, D\_PlantLog, D\_Gauge, D\_Intake, D\_Source, D\_Register)

## Brannock\_Creek\_Determination\_Letter\_2026.docx

[Open the file](output/Brannock_Creek_Determination_Letter_2026.docx) · Word document, 168 KB

**CARNAHAN VOSS LLP**

October 30, 2026

Linda Dean  
Vice President, Institutional Trusts  
Three Rivers Fiduciary Trust Company  
Pittsburgh, Pennsylvania

**Brannock Creek Restoration Trust: five-year condition determination as of September 30, 2026 (Article 6)**

Dear Ms. Dean:

**We place Brannock Creek in the class Declining, section 6.2(d) of the Trust Agreement, as of September 30, 2026.** One Reach, Upper Brannock, is Deteriorating. No Reach is Improving. Section 6.2(d) asks whether Deteriorating Reaches exceed Improving Reaches in length, and they do: 13.8 miles to none. \[1, 2\]

Neither class proposed to you is available. Recovered, which Mr. Castillo asks for on behalf of the Settling Party, requires every Reach to support its Designated Use, and three do not. Recovering, which the Association asks for, requires that Improving Reaches exceed Deteriorating ones in length and that no Reach supporting its use is Deteriorating. Both tests fail. \[3\]

This does not mean the mine drainage work failed. The recovery of Middle Brannock is real and has held, but it was complete before the Review Period opened on October 1, 2021. Since then the Creek’s healthiest Reach has been losing its insects to road salt. The class was Recovering in 2021 because that determination measured change from before the treatment plant started in 2014. The question now, under sections 6.1 and 6.3(b), is what has changed since October 1, 2021.

#### The finding for each Reach

Two yardsticks recur. The **insect index** scores the insects living on the stream bed from 0 to 100; the State’s line is 50 for a cold water stream (CWF) and 63 for a high quality one (HQ-CWF). **Hemlock Run** is a similar stream outside the watershed with no mine, highway or gas pad. If both streams move, suspect weather; if only Brannock moves, the cause is here. “Strong” means independent lines of evidence agree and the other explanations on file fail. “Moderate” means clearly more likely than not, but with a narrow margin or a gap in the record. Small grey numbers are row numbers on the workbook sheet Letter_Figures, which leads to the cell behind each figure. \[4, 5\]

[TABLE]

(picture)

**Figure 1.** Left: the insect index. Upper Brannock falls through the Review Period (shaded) while Middle Brannock, Dorsey Run and Hemlock Run are level. Hollow points are July 2024, sampled late after a flood and set aside. Right: at BC-1, mayflies disappear as chloride rises. Data: workbook sheets Benthic, Mayflies and Salt_Reach_A.

#### Upper Brannock is Deteriorating, and road salt is responsible

At BC-1, just below the highway crossing, the April index read 76.0, 73.2, 71.5, 68.7, 65.9 in 2021, 2022, 2023, 2025 and 2026. At BC-2, four miles downstream, it read 73.4, 71.8, 69.1, 66.0, 64.3. Hemlock Run stayed between 81.1 and 84.3. A single sample can miss by about three points either way. A fall of ten points at one station and nine at the other, a step down at every April sampling, is not that. We set July 2024 aside because every station, Hemlock Run included, was sampled late that year after a flood; leaving it in would only steepen the fall. The index also understates the loss, because hardier insects have filled the gaps. Both stations had ten kinds of mayfly in 2018; each now has four. Hemlock Run still has ten. \[7, 8, 10, 27⁠–⁠42\]

The cause is salt from SR 4032 and the Ridgeline Commerce Park. Salt spread above BC-1 rose from 188 tons in the winter of 2016–17 to 1,790 in 2025–26, 60 percent of it on the highway. Chloride, which is the part of salt that stays in water, averaged 5 mg/L before the highway was widened in November 2017, 28 in water year 2021 and 50 in 2026. Salt is also the only thing measured there that changed in step with the insects. The other explanations fail: \[43⁠–⁠48\]

- **Gas-pad brine (S13).** Shale brine is rich in bromide. On published figures for it, the added chloride should have brought about 0.4 mg/L of bromide; the creek gained 0.009. Chloride reached 58.3 mg/L in March 2018, three months before drilling began. The 2019 spill could have held at most 1.3 tons of chloride; the creek now carries about 678 tons a year past BC-1. Summer peaks do not rescue the theory: salt soaks into the ground in winter and seeps out when the creek is low. \[49⁠–⁠53\]

- **Mine drainage.** Iron, acidity and sulfate at both stations are low and unchanged.

- **Weather, or the 2024 flood.** Hemlock Run had the same weather and was back to 83.6 by April 2025. Upper Brannock was falling before the flood and kept falling after it. \[54\]

- **The November 2021 timber harvest.** The index was already falling before it, and habitat scores and summer water temperature have barely moved.

- **“Far below the 250 mg/L standard.”** That figure protects drinking water intakes, not insects. We do not infer harm from a chloride number; we count the insects that are gone. \[55\]

We rate the evidence on cause as strong. The highway and the Commerce Park drain to the same stretch of creek, so we cannot divide the effect between them beyond the tonnage each spreads.

The Reach still supports its use, but only just. Both stations are above 63. Brook trout, which the Trust has no record of stocking here, are at 34 kg/ha with 49 young of the year. Two trout surveys four years apart cannot outweigh a loss the insects show at every sampling. A reader could fairly say that a stream missing six of its ten kinds of mayfly no longer holds the community a high quality stream calls for. We think the index and the breeding trout tip the balance the other way, and the class is the same on either view. On the present line BC-2 drops below 63 next spring and BC-1 the spring after. \[5, 56⁠–⁠59\]

#### Dorsey Run does not support its use, and plant outages are the main reason

Every April since 2018 the index has been between 29.0 and 32.5. The monthly samples look clean because of when they are taken. The hourly probe below the plant shows that 19 times in five years the lime feed stopped and untreated mine water ran down the stream for 30 to 88 hours, with pH bottoming between 3.9 and 4.7. The operator’s log records 18 of them; the other came while a relief operator was on duty. Eighteen began on a Friday or Saturday. All 59 monthly samples were taken on Tuesdays, and none caught one. The longest respite was 139 days, and many stream insects need about a year to complete a generation. We left out two false alarms, when the probe hung out of the water (June 2023) and when it was fouled (autumn 2025). \[60⁠–⁠71\]

Mr. Castillo’s explanation, that insects simply lag behind clean water, fails on the neighboring Reach. Both were relieved by the same plant in 2014. By 2018 Middle Brannock had gone from 26.1 to 53.1; Dorsey Run went from 12.6 to 31.0 and stopped. Poor habitat fails too: its habitat score is close to Middle Brannock’s. One contributor we cannot exclude is dissolved minerals, which are nearly three times as high in the treated water as in Middle Brannock. That would share the blame, not change the finding. We rate the evidence on cause as moderate. \[72⁠–⁠76\]

#### Middle Brannock supports its use and is Unchanged

The index rose from 24.9 in 2013 to 56.2 in 2021 and 57.2 in 2026: 97 percent of the gain came before the Review Period. The later signs of improvement on file are not improvement. Sulfate fell 34 percent because average creek flow went from 49 to 94 cubic feet a second and diluted it. Compared at equal creek flow it fell 6 percent, and iron, pH and conductance did not change. The aluminum “fall” is a change of laboratory. The trout were 91 adult rainbow and brown trout, with no young, caught 10 days after 1,450 hatchery fish were released along that stretch. Chloride arriving from Upper Brannock, meanwhile, is rising here too. \[15, 17, 77⁠–⁠85\]

The rest of the living community shows no trend either: six kinds of mayfly in 2021 and six in 2026, with five to eight in the Aprils between; and 241 fish other than trout in 2022 and 257 in 2026. The Reach supports its use because the index is clear of 50 at both stations, every April since 2018 at BC-3 and since the station arrived in 2023 at BC-4. We call that moderate, not strong, because a cold water stream should hold wild trout and the 2022 survey, before any stocking, found only four. \[86⁠–⁠92\]

#### Lower Brannock and Mill Lick Run do not support their use; untreated Mill Lick discharges are responsible

The jump at station BC-4, from 29.7 in 2022 to 54.1 in 2023, is a change of address. In March 2023 the station moved from river mile 3.1, below the mouth of Mill Lick Run, to river mile 3.9, above it and in Middle Brannock. Its pH stepped from 5.9 to 7.1 between one monthly sample and the next. At the Authority’s intake at mile 1.4, the one point still measured in Lower Brannock, there was no such step. There, 57 of 60 samples in the Review Period exceeded the iron limit. At equal flow iron is no lower than in 2021, and pH has gained only a tenth (5.9 to 6.0). \[19, 93⁠–⁠102\]

Mr. Castillo says Mill Lick Run was dropped and should carry no weight. It was suspended because the culvert is unsafe, and section 6.1 covers every Reach. It can still be measured from downstream. Iron that passes the intake but not the BC-4 bridge must enter between them, and Mill Lick is the only mine discharge recorded there. That iron averages 663 pounds a day; Mill Lick’s record to 2021 predicts 682. It is 80 percent of all the iron at the intake. The plant’s leftovers are not to blame: water reaches mile 3.9 at pH 7.1 with 0.6 mg/L of iron. The Orr and Tillbrook No. 2 discharges on Mill Lick Run, for which the file shows no treatment, are. These ratings are moderate because no insects have been sampled in Lower Brannock since April 2022, or in Mill Lick Run since April 2021. \[103⁠–⁠107\]

#### Which findings, if wrong, would change the class

| **If this were the truth instead**                                                                       | **The class would be**    |
|----------------------------------------------------------------------------------------------------------|---------------------------|
| Upper Brannock is Unchanged                                                                              | **Holding**               |
| Upper Brannock is Improving                                                                              | **Recovering**            |
| Middle Brannock is Improving (Upper Brannock still Deteriorating): 14.9 miles against 13.8 \[1, 108\]    | **Holding**               |
| Upper Brannock is Unchanged and Middle Brannock is Improving                                             | **Recovering**            |
| Dorsey Run, Lower Brannock and Mill Lick Run are all three Improving: 17.3 miles against 13.8 \[1, 109\] | **Holding**               |
| Any one or two of those three are Improving; or Middle Brannock is Deteriorating                         | **Declining (no change)** |
| Any one finding on whether a Reach supports its use is reversed                                          | **Declining (no change)** |

No single error leads to Recovered. Two findings therefore carry the class: that Upper Brannock is Deteriorating, and that Middle Brannock is not Improving. Both meet the balance of probabilities comfortably, but we have more doubt about the second. On Upper Brannock the evidence leaves little room for another reading. On Middle Brannock our best estimate of the five-year change is one index point, but sampling error allows anything from a loss of four to a gain of seven. Anyone arguing for Holding must show improvement since October 2021, not since 2013, and nothing on file does. It matters because Middle Brannock is the longer Reach, by 1.1 miles. Expect a second argument, that both Upper Brannock stations lie below the highway. The Agreement classes whole Reaches. Yet if you counted only the 4.6 miles of main stem below the crossing, the class would still be Declining, because nothing is Improving. \[110⁠–⁠114\]

#### Condition account, weight given to the submissions, and limits

**Condition account (section 6.4).** On a scale where 1.00 is Hemlock Run, the Creek as a whole, weighted by length, went from 0.63 to 0.62. Upper Brannock went from 0.87 to 0.81, and no other Reach moved by as much as 0.01 (the largest change was 0.007). The account supports the findings; it does not make them. \[115⁠–⁠119\]

**Submissions (section 6.7).** Both are dated within the 30 days allowed. We gave weight to the measurements in both, which reproduce from the Trust’s files, and to the Association’s warning in S13 that salt is rising. We gave little weight to the Association’s averages, because Mill Lick Run left them and BC-4 moved; at the four stations that stayed put the mean index fell from 59.5 to 55.0. We gave little weight to Mr. Castillo’s conclusions, which compare across the start of the Review Period, across the BC-4 move, and between dry and wet years. Even if all his points were accepted, his own L2 reports an index of 32.5 in Dorsey Run, so that Reach does not yet have its community and Recovered is not met. The Annex takes each point in turn. \[12, 120, 121\]

**Limits.** Chloride is sampled monthly, so winter peaks are missed. The crew does not record whether trout are wild. Creek flows since April 2026 are provisional. None of these would alter the two findings that carry the class.

As section 6.6 requires, we have not considered what the class will cause the Trustee to do, and we make no recommendation on how Trust money is spent.

Sincerely,

Jennifer Peters  
Carnahan Voss LLP, Independent Evaluator

Enclosures: Annex; workbook Brannock_Creek_Condition_Account_2026.xlsx

#### Annex. Reliance on the points in the two submissions

S1 to S13 are from the Association’s Report Card 2026. L1 to L6 are from Mr. Castillo’s letter of October 14, 2026. “Rely” means as evidence of the condition of the Creek. No point can be relied on without a qualification.

| **Point** | **Subject**                     | **May you rely on it?**      | **Why**                                                                                                                                                                                                                                                                                                                |
|-----------|---------------------------------|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **S1**    | pH within 6 to 9                | May not rely                 | At the four stations that stayed in place, 100 percent of samples were already within the range in 2021. The rise from 68 percent comes from Mill Lick Run dropping out and BC-4 moving above it. \[122, 123\]                                                                                                         |
| **S2**    | Iron down 86%                   | May not rely                 | At the four unmoved stations iron went from 0.53 to 0.44 mg/L, and at equal flow it did not change at any of them. The rest of the claimed fall is the change of stations. \[124, 125\]                                                                                                                                |
| **S3**    | Aluminum down 93%               | May not rely                 | The 0.50 for Middle Brannock is the old laboratory’s reporting limit, not a measurement; every 2021 sample there was below it, and a finer method began in July 2022. The all-station fall is mostly Mill Lick Run leaving the average and BC-4 moving. \[126\]                                                        |
| **S4**    | Sulfate, all stations           | May not rely                 | Where stations stayed put the fall is 199 to 149 mg/L, not 266 to 143. Most of that is dilution, because flow was 54 percent higher in 2026. \[127⁠–⁠131\]                                                                                                                                                               |
| **S5**    | Conductance, Middle Brannock    | May not rely                 | The readings are right, but 2026 was much wetter than 2021. At equal flow there was no change (490 then, 489 now). \[132, 133\]                                                                                                                                                                                        |
| **S6**    | Insect index, average           | May not rely                 | At the four stations sampled in the same place both years the average fell from 59.5 to 55.0. An average also hides the Reaches that fail, such as Dorsey Run at 32.5. \[12, 120, 121\]                                                                                                                                |
| **S7**    | Trout, Middle Brannock          | May not rely                 | These were hatchery fish: 91 rainbow and brown trout, all 238 mm or longer, caught 10 days after 1,450 were stocked. Class A describes wild trout, and the 2022 survey, before any stocking, found four trout. \[83⁠–⁠85, 92, 134\]                                                                                      |
| **S8**    | Angler-days                     | May not rely                 | The counts are sound, but 86 percent of the growth falls in April and May, when the stocked fish go in. They show where hatchery trout are released, not how the Creek is. \[135\]                                                                                                                                     |
| **S9**    | Plant hours                     | May not rely                 | The 98 percent is right, but the harm is done in the rest: 19 outages sent acid water down Dorsey Run for 30 to 88 hours each. Treatment was not “around the clock”. \[62⁠–⁠64, 136\]                                                                                                                                    |
| **S10**   | Water treatment cost            | May not rely                 | About 81 percent of the fall comes from switching supply: new wells took groundwater from 12 percent to 53 percent of the total. At equal flow, the main chemical dose that Brannock water needs has not fallen. \[137⁠–⁠139\]                                                                                           |
| **S11**   | Dissolved oxygen                | May rely, with qualification | Every sample is above 5.0 mg/L, as stated. Samples are taken between 8 am and 1 pm, so they miss the low point, which comes before dawn. \[140\]                                                                                                                                                                       |
| **S12**   | Volunteers and planting         | May rely, with qualification | The figures are right, though more stems were planted in 2025 (2,300). They measure effort, not the condition of the Creek. \[141\]                                                                                                                                                                                    |
| **S13**   | Salt in the headwaters          | May rely, with qualification | Rely on the rise, which is the most important warning in either submission: chloride at BC-1 went from 5 mg/L before the highway was widened to 50 in 2026. Do not rely on the cause, because bromide, timing and quantity all point to road salt and not to brine. \[46, 48\]                                         |
| **L1**    | Recovery of Middle Brannock     | May rely, with qualification | The recovery is real and is not sampling noise. But 97 percent of the index gain was in place by April 2021, so it shows that the Reach supports its use, not that it is Improving. \[78\]                                                                                                                             |
| **L2**    | Dorsey Run “restored”           | May not rely                 | All 59 samples were in range because all were taken on Tuesdays and missed all 19 acid pulses. Lag does not explain an index that has stayed at or below 32.5 since 2018 while Middle Brannock, relieved by the same plant, recovered in four years. \[12, 62, 69\]                                                    |
| **L3**    | Recovery accelerating           | May not rely                 | The 2024 figure is a false low: sampling was delayed to July after a flood, and unaffected Hemlock Run fell 16 points too. From April 2023 to April 2026 the same five stations slipped from 56.7 to 55.0. \[142⁠–⁠144\]                                                                                                 |
| **L4**    | Lower Brannock supports its use | May not rely                 | BC-4 moved upstream in March 2023, past Mill Lick Run and out of Lower Brannock, so the two figures describe different Reaches. At the intake in Lower Brannock iron still averages 2.3 mg/L. \[21\]                                                                                                                   |
| **L5**    | Upper Brannock “excellent”      | May rely, with qualification | Rely on the index being above 63 and on the breeding brook trout, which is why we find the Reach still supports its use. Do not rely on “always” or on the absence of decline: the index fell ten points at BC-1 and nine at BC-2, and a stream can decline while its water still meets every benchmark. \[5, 39, 40\] |
| **L6**    | Chemistry still improving       | May not rely                 | The 34 percent fall in sulfate is mostly dilution, because creek flow nearly doubled between those two years. At equal flow sulfate fell 6 percent, and iron, pH and conductance did not change. \[79, 82\]                                                                                                            |
