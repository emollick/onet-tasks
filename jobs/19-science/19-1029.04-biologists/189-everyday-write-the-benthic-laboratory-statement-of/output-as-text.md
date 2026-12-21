# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EDD\_Benthic\_v3.xlsx

[Open the file](output/EDD_Benthic_v3.xlsx) · Excel workbook, 9 KB

**Sheet: ReadMe**

- Benthic laboratory electronic data deliverable (EDD), version 3
- Lazaretto Estuarine Research Institute - K. Abernathy, Data Manager - issued 2 Feb 2026
- One workbook per sampling event, one sheet per table, sheet names exactly as below. File name: LP26-SU\_EDD\_draft.xlsx or LP26-SU\_EDD\_final.xlsx.
- Tables: SAMPLE, ABUNDANCE, BIOMASS, QC\_SORT, QC\_TAXA, TAXA\_LOOKUP.
- Column names in row 1, data from row 2. No merged cells, no totals, no blank rows.
- Key fields are marked K. A key may not repeat within its table. Every TAXON\_CODE used must be in TAXA\_LOOKUP. Every SAMPLE\_ID must be in SAMPLE.
- Leave a field empty when it does not apply. Do not enter 0, NA or -99.
- Counts and weights are per whole grab. They are not converted to per m2.
- The Institute runs its import check on the draft file and sends back the error list with its comments.

**Sheet: Fields**

| Table | Field | Key | Type | Required | Definition |
|---|---|---|---|---|---|
| SAMPLE | SAMPLE\_ID | K | Text 18 | Y | As on the jar label, e.g. LP26-SU-CAP01-R1 |
| SAMPLE | DATE\_COLLECTED |   | Date | Y | yyyy-mm-dd, from chain of custody |
| SAMPLE | DATE\_RECEIVED |   | Date | Y | yyyy-mm-dd |
| SAMPLE | N\_JARS |   | Integer | Y | Jars received for this sample |
| SAMPLE | CONDITION |   | Code | Y | Receipt condition, see Codes |
| SAMPLE | RESIDUE\_ML |   | Integer | Y | Settled volume before sorting |
| SAMPLE | FRACTION\_SORTED |   | Decimal 4,3 | Y | 1.000 for a whole sort |
| SAMPLE | SORTER |   | Text 4 | Y | Initials |
| SAMPLE | SORT\_HOURS |   | Decimal 5,2 | Y |   |
| SAMPLE | LAB\_COMMENT |   | Text 250 | N |   |
| ABUNDANCE | SAMPLE\_ID | K | Text 18 | Y |   |
| ABUNDANCE | TAXON\_CODE | K | Text 10 | Y | From TAXA\_LOOKUP |
| ABUNDANCE | COUNT |   | Integer | \* | Whole-sample count. Empty for epifauna |
| ABUNDANCE | PRESENT |   | Code | \* | P for epifauna. Empty for counted taxa |
| ABUNDANCE | N\_MOUNTED |   | Integer | N | Oligochaeta and Chironomidae: number slide-mounted |
| ABUNDANCE | LEVEL\_REASON |   | Code | \* | Required when the name is above the target level, see Codes |
| ABUNDANCE | TAXONOMIST |   | Text 4 | Y | Initials |
| BIOMASS | SAMPLE\_ID | K | Text 18 | Y | Summer samples only |
| BIOMASS | TAXON\_CODE | K | Text 10 | Y | OLIGOCH and CHIRONOM are used for the two group-level weights |
| BIOMASS | DRY\_WT\_MG |   | Decimal 9,2 | Y | Pan tare removed |
| BIOMASS | ASH\_WT\_MG |   | Decimal 9,2 | Y | Pan tare removed |
| BIOMASS | AFDW\_MG |   | Decimal 9,2 | Y | Dry minus ash |
| BIOMASS | QUAL |   | Code | N | See Codes |
| QC\_SORT | SAMPLE\_ID | K | Text 18 | Y |   |
| QC\_SORT | N\_FIRST\_SORT |   | Integer | Y |   |
| QC\_SORT | N\_MISSED |   | Integer | Y | Found in the re-sort |
| QC\_SORT | EFFICIENCY\_PCT |   | Decimal 4,1 | Y | 100 x first / (first + missed) |
| QC\_SORT | QC\_SORTER |   | Text 4 | Y | Not the first sorter |
| QC\_SORT | ACTION |   | Text 250 | \* | Required when below 95 |
| QC\_TAXA | SAMPLE\_ID | K | Text 18 | Y |   |
| QC\_TAXA | N\_FIRST |   | Integer | Y | Count by first taxonomist |
| QC\_TAXA | N\_SECOND |   | Integer | Y | Count by second taxonomist |
| QC\_TAXA | N\_AGREE |   | Integer | Y | Individuals given the same name by both |
| QC\_TAXA | PDE\_PCT |   | Decimal 4,1 | Y | 100 x \|first - second\| / (first + second) |
| QC\_TAXA | PTD\_PCT |   | Decimal 4,1 | Y | 100 x (1 - agree / larger of the two counts) |
| QC\_TAXA | QC\_TAXONOMIST |   | Text 4 | Y |   |
| QC\_TAXA | ACTION |   | Text 250 | \* | Required when either limit is missed |
| TAXA\_LOOKUP | TAXON\_CODE | K | Text 10 | Y | Lab may assign. Keep the same code in every event |
| TAXA\_LOOKUP | SCIENTIFIC\_NAME |   | Text 80 | Y | Accepted name in WoRMS on the date of the draft |
| TAXA\_LOOKUP | NAME\_2025 |   | Text 80 | N | Name used in the Year 1 data, where different |
| TAXA\_LOOKUP | APHIA\_ID |   | Integer | Y | WoRMS identifier of the accepted name. Empty only for informal groups |
| TAXA\_LOOKUP | TAX\_GROUP |   | Text 20 | Y | Polychaeta, Oligochaeta, Bivalvia, ... |
| TAXA\_LOOKUP | REF\_COLLECTION |   | Y/N | Y | Y when a specimen is in the reference collection |
| \* Required when the definition applies. |   |   |   |   |   |

**Sheet: Codes**

| Field | Code | Meaning |
|---|---|---|
| CONDITION | OK | Intact, preserved, labels agree |
| CONDITION | LK | Leaked, some preservative lost, sample still wet |
| CONDITION | DR | Dry or partly dry |
| CONDITION | LB | Label missing, unreadable or not matching chain of custody |
| LEVEL\_REASON | J | Juvenile |
| LEVEL\_REASON | D | Damaged or fragment |
| LEVEL\_REASON | I | Sexually immature (oligochaetes) |
| LEVEL\_REASON | M | Poor slide mount |
| PRESENT | P | Present, not counted |
| QUAL | E | Weight estimated (mounted or reference specimens included) |
| QUAL | U | AFDW below 0.01 mg. Enter 0.00 |

## Exhibit\_A\_Statement\_of\_Work\_Benthic\_Laboratory.docx

[Open the file](output/Exhibit_A_Statement_of_Work_Benthic_Laboratory.docx) · Word document, 59 KB

Exhibit A. Leading Point Subtidal Habitat Area, Patapsco River, Baltimore, Maryland. Monitoring in 2026, 2027 and 2029.

#### Purpose and background

1.  Leading Point Terminal Company, LLC (the Company) is buying laboratory services to sort, identify, count and weigh the bottom-dwelling invertebrates in grab samples from the Patapsco River.

2.  The Company deepened a ship berth at Leading Point in 2023 and 2024. As mitigation it placed 8.2 acres of clean sand, nominally 20 cm thick, over degraded silt on the shelf west of the berth, and dressed 1.4 of those acres with oyster shell. Placement finished in October 2024. The Company’s permits require it to show that an invertebrate community is establishing on the placed material.

3.  Monitoring runs in Years 1, 2, 3 and 5 after placement: 2025, 2026, 2027 and 2029. Year 1 is complete. Every later year is compared with Year 1 and with reference stations, so methods and names have to line up from one year to the next.

4.  Summer results feed the Chesapeake Bay Benthic Index of Biotic Integrity, which needs both counts and ash-free dry weight by taxon for each grab. Spring samples show recruitment and need counts only. The annual report goes to the agencies by 31 January, which is why the summer final data have a fixed latest date (Table 6, D-7).

#### Definitions

5.  **Acceptance**: the Company’s written acceptance of a deliverable under Section 9.

6.  **AFDW**: ash-free dry weight, the dry weight minus the ash weight.

7.  **Business day**: Monday to Friday, except federal holidays. “Day” on its own means a calendar day.

8.  **Constant weight**: two weighings at least four hours apart, after cooling in a desiccator, that differ by no more than 0.05 mg or 1 percent, whichever is larger.

9.  **Contract Year**: 1 April to 31 March. The first one starts on the award date.

10. **EDD**: the Institute’s electronic data deliverable format, version 3 (Attachment D).

11. **Event**: one spring or summer round of sampling, or the sampling under one Storm Extra order. **Event Receipt** is the day the Contractor has the last sample of the Event.

12. **Infauna** and **Epifauna**: Epifauna are the attached animals listed in the Epifauna row of Table 10. Infauna are all the other animals that Table 10 says to report.

13. **Institute**: the Lazaretto Estuarine Research Institute, the Company’s consultant for field work, technical review and reporting.

14. **PDE**, percent difference in enumeration: 100 × \|first count − second count\| / (first count + second count).

15. **PTD**, percent taxonomic disagreement: 100 × (1 − individuals given the same name by both taxonomists / the larger of the two counts).

16. **QC**: quality control. **SOP**: standard operating procedure.

17. **Reference Collection**: the project’s preserved specimens and slides, one or more lots per reported taxon, started in Year 1.

18. **Sample**: everything retained from one 0.044 m² grab, however many jars it fills. One grab is one Sample.

19. **Sorting efficiency**: 100 × organisms found in the first sort / (organisms found in the first sort + organisms missed).

20. **Split**: to sort less than the whole Sample. Mounting a random 50 animals under paragraph 5.14 is not a Split.

21. **Storm Extra**: a Sample ordered under paragraph 4.3.

22. **Strata**: CAP is placed sand. SHL is placed sand with oyster shell. ADJ is native silt-clay downslope of the placed material. REF is the reference area, silty sand to silt-clay.

23. **WoRMS**: the World Register of Marine Species.

24. **Year 1**: the August 2025 Event, already processed by another laboratory.

#### Scope

25. The Contractor shall supply all labor, equipment, materials and return freight to:

    1.  receive, check and store the Samples;

    2.  sort every Sample and identify and count its Infauna, including slide mounts;

    3.  measure AFDW by taxon in summer Samples and Storm Extras;

    4.  carry out the QC in Section 6;

    5.  update and return the Reference Collection; and

    6.  report the data in the EDD, with the records behind them.

26. The following are not part of the Contractor’s work. The Institute will collect and preserve the Samples, convert counts and weights to densities, calculate the index and write the annual report. A separate sediment laboratory will measure grain size and organic carbon.

27. The Company will hold and manage the contract through its Environmental and Permits Manager (the Company’s Representative). The Institute will answer technical questions and review the work, but cannot change quantities, prices or final due dates, or order Storm Extras.

#### Quantities and term

28. The contract has a Base Period and two options, set out in Table 1. The Company will exercise an option by written notice at least 60 days before it starts. There is no sampling in 2028, so there is no option for 1 April 2028 to 31 March 2029.

| Period          | Runs                                                       | Sampling covered       | Option notice no later than |
|-----------------|------------------------------------------------------------|------------------------|-----------------------------|
| **Base Period** | Award date (planned Friday 17 April 2026) to 31 March 2027 | Spring and summer 2026 | Not applicable              |
| **Option 1**    | 1 April 2027 to 31 March 2028                              | Spring and summer 2027 | 31 January 2027             |
| **Option 2**    | 1 April 2029 to 31 March 2030                              | Summer 2029            | 31 January 2029             |

Table 1. Contract periods

The option notice dates do not move for weekends or holidays.

29. Table 2 gives the number of Samples. The spring and summer quantities are firm for the Base Period and are the Company’s current estimate for the options.

| Stratum   | Stations                           | Spring grabs per station | Summer grabs per station | 2026 spring | 2026 summer | 2027 spring | 2027 summer | 2029 summer |
|-----------|------------------------------------|--------------------------|--------------------------|-------------|-------------|-------------|-------------|-------------|
| **CAP**   | 8 (CAP01 to CAP04, CAP06 to CAP09) | 2                        | 3                        | 16          | 24          | 16          | 24          | 24          |
| **SHL**   | 4 (SHL01 to SHL04)                 | 2                        | 3                        | 8           | 12          | 8           | 12          | 12          |
| **ADJ**   | 4 (ADJ01 to ADJ04)                 | None                     | 3                        | 0           | 12          | 0           | 12          | 12          |
| **REF**   | 6 (REF01 to REF06)                 | 2                        | 3                        | 12          | 18          | 12          | 18          | 18          |
| **Total** | **22**                             |                          |                          | **36**      | **66**      | **36**      | **66**      | **66**      |

Table 2. Samples by stratum and Event

Samples per Contract Year: 102 in the Base Period, 102 in Option 1 and 66 in Option 2.

30. If a storm, spill or ship strike disturbs the area, the Company may order up to six Storm Extras in any Contract Year. The Contractor shall process a Storm Extra only on a written order from the Company’s Representative. The order will give the number of Samples, the strata and the Sample ID prefix. The Contractor shall process each Storm Extra to the summer requirements, including biomass, on the turnaround in Table 6.

31. The Contractor shall finish all work on the Samples collected in a Contract Year, and on any Storm Extras ordered in it, at that year’s prices, even where a due date falls after 31 March.

#### Tasks and technical requirements

##### Task 1. Start-up

32. The Contractor shall hold a kickoff call with the Company and the Institute (D-1). The call shall cover key people, Sample delivery, the schedule and the draft QC plan.

33. The Contractor shall submit its SOPs for Tasks 2 to 7 and a QC plan (D-2). The QC plan shall state:

    1.  how QC Samples are picked at random, and who keeps the picks from the first sorter and first taxonomist;

    2.  how the hold in paragraph 5.18 is enforced and recorded;

    3.  how Samples with shell are handled and sorted; and

    4.  the full name, initials and role of each person who will sort, identify, weigh or check Samples.

34. The Contractor shall not start sorting until the Institute has accepted D-2 in writing.

35. In each option year the Contractor shall submit an updated D-2, or a letter stating that nothing has changed.

##### Task 2. Receipt and storage

36. The Contractor shall check every jar against the chain-of-custody form on arrival, record a condition code for each Sample (Attachment D, Codes sheet) and send the receipt report (D-3).

37. If a jar is missing or a Sample’s condition is anything but OK, the Contractor shall email the Institute within one business day, top up any leaked jar with 70 percent ethanol, and hold that Sample unsorted until the Institute replies. Within two business days the Institute will tell the Contractor to process the Sample or will withdraw it.

38. The Contractor shall keep Samples and sorted organisms in 70 percent ethanol until they are mounted, dried or returned.

39. The Contractor shall keep the sorted residue of every Sample in 70 percent ethanol until 90 days after Acceptance of that Event’s final data (D-7), and shall then dispose of it.

##### Task 3. Sorting

40. The Contractor shall record the settled volume of each Sample before sorting, then sort the whole Sample under at least 10x magnification and remove all Infauna.

41. The Contractor shall not Split a Sample unless the Institute has agreed in writing, for that Sample, before the Split. A request shall give the residue volume, the estimated count, the method and the fraction to be sorted. The Institute will reply within two business days. If a Sample is Split without agreement, the Contractor shall sort the remainder at no added charge.

42. In Samples with shell, the Contractor shall examine both faces and the crevices of each shell piece under magnification before putting it with the sorted residue.

43. The Contractor shall count only organisms that were alive at collection. Empty shells and tubes do not count. A fragment counts only if the head is present. A headless piece that can be assigned to a taxon is not counted, but is included in that taxon’s weight.

##### Task 4. Identification and counting

44. The Contractor shall identify and count Infauna to the target levels in Table 10, and record Epifauna as present. Any name left above the target level shall carry a LEVEL_REASON code.

45. The Contractor shall identify oligochaetes and chironomids from slide mounts. Where a Sample holds more than 50 oligochaetes, the Contractor shall mount a random 50 and apply the result to the total in proportion, rounded so that the taxa add up to the total. The same rule applies separately to chironomids.

46. The Contractor shall use the name accepted in WoRMS on the date of the draft data. Where that differs from the Year 1 name, the Contractor shall give both names side by side in the TAXA_LOOKUP table. For example, Year 1 reported *Neanthes succinea*, which is now *Alitta succinea*.

47. From the first draft on, TAXA_LOOKUP shall list all 50 Year 1 names in Table 13, whether or not the taxon was found again. Each taxon shall keep the same code in every Event.

##### Task 5. Biomass

48. The Contractor shall measure AFDW for each counted taxon in each summer Sample and each Storm Extra. Spring Samples are not weighed.

49. **Hold before drying.** The Contractor shall not dry any organism from an Event until, for that whole Event:

    1.  every sorting and taxonomic check in Table 3 is done;

    2.  every missed limit has been corrected under paragraph 6.5; and

    3.  specimens for the Reference Collection have been set aside.

50. The Contractor shall dry specimens at 60 °C to constant weight, weigh them, ash them at 500 °C for four hours, cool them in a desiccator and weigh them again. Weights shall be recorded to 0.01 mg.

51. The Contractor shall remove bivalves longer than 10 mm from the shell first and process only the tissue. Smaller bivalves, and gastropods, are processed whole.

52. The Contractor shall report Oligochaeta and Chironomidae as one group weight each. The Contractor shall estimate the weight of slide-mounted animals, and of specimens kept for the Reference Collection, from the mean weight of similar animals in the same Sample or, failing that, the same stratum and Event. Estimated weights shall carry the QUAL code E.

##### Task 6. Reference Collection

53. The Contractor shall check the Reference Collection against Table 13 when it arrives and list anything missing or damaged in D-3.

54. The Contractor shall add at least one labeled lot for every reported taxon not already in the collection. The QC taxonomist shall confirm each new lot. Labels shall give the taxon name, Sample ID, collection date and identifier.

55. Where a name has changed, the Contractor shall add a label with the accepted name and leave the original label in place.

56. The Contractor shall return the collection (D-8) with an inventory, all slides, and all organisms from that Contract Year that were not ashed, including the spring organisms. The Contractor shall pack and label ethanol-preserved material to U.S. Department of Transportation rules. The collection and all returned organisms belong to the project and stay permanently with the Institute.

##### Task 7. Data and reporting

57. The Contractor shall send a status email (D-4) giving the number of Samples received, sorted, identified and weighed, QC results so far, any problem, and the expected date of the next deliverable.

58. The draft data package (D-6) shall hold:

    1.  the EDD, with every table filled in;

    2.  a QC report with the result, date and initials for every check in Table 3, the cause and correction of each missed limit, and all balance-check and blank-pan results, which have no table in the EDD; and

    3.  a list of the initials used, with each person’s full name and role.

59. The final data package (D-7) shall hold the corrected contents of D-6 and:

    1.  a written reply to each Institute comment; and

    2.  legible scans of every bench sheet for the Event: receipt, sorting, identification, slides, weighing and QC.

60. The EDD shall follow Attachment D, with these clarifications:

    1.  for the BIOMASS table, a Storm Extra is treated as a summer Sample;

    2.  a spring EDD keeps the BIOMASS sheet with its column names and no data;

    3.  a Storm Extra EDD file is named with the prefix given in the order; and

    4.  QC_SORT and QC_TAXA hold the results of the first check, before any correction. The SAMPLE, ABUNDANCE and BIOMASS tables hold the corrected data.

#### Quality control

61. The Contractor shall carry out the checks in Table 3 for every Event.

62. The Contractor shall pick QC Samples at random, within the stratum minimums in Table 3. The Contractor shall not tell the first sorter or first taxonomist which Samples are picked until that person has finished the Sample.

63. A sorting check shall cover the Sample’s entire residue. Organisms found in the check shall be added to the Sample’s count and, where weighed, its biomass.

64. “Blind” means that the QC taxonomist works from the organisms and slides without seeing the first names or counts. The two taxonomists shall then settle every difference, and the settled names and counts go in the ABUNDANCE table.

| Check                                    | How often                                                                                                                                   | Done by                           | Limit                                                        |
|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|--------------------------------------------------------------|
| **Sorting efficiency**                   | 10 percent of the Event’s Samples, rounded up, with at least one from each stratum sampled. That is 4 of 36 in spring and 7 of 66 in summer | A different sorter from the first | 95 percent or better for each Sample checked                 |
| **PDE**                                  | 10 percent of the Event’s Samples, rounded up, with at least one from each stratum sampled (4 in spring, 7 in summer)                       | The QC taxonomist, working blind  | 5 percent or less for each Sample checked                    |
| **PTD**                                  | The same Samples as PDE                                                                                                                     | The QC taxonomist, working blind  | 15 percent or less for each Sample checked                   |
| **Balance check with traceable weights** | Start and end of each weighing session                                                                                                      | Weighing analyst                  | Within 0.05 mg                                               |
| **Blank pans, dried, ashed and weighed** | One per 20 Sample pans, or part of 20                                                                                                       | Weighing analyst                  | Within 0.05 mg of zero change                                |
| **Completeness**                         | Each Event                                                                                                                                  | Contractor                        | 100 percent of Samples received in OK condition are reported |

Table 3. QC checks and limits

A Storm Extra order is its own Event, so an order for one or two strata needs one or two Samples checked.

65. When a Sample misses a sorting, PDE or PTD limit, the Contractor shall:

    1.  email the Institute a corrective action notice (D-5);

    2.  find the cause and state it in writing;

    3.  correct every Sample in the Event that could share the cause, not only the one checked. A spot check is not a correction. For sorting, the minimum is a full re-sort of every other Sample that the same person sorted in the same stratum or, where the cause is the material and not the person, of every other Sample in the stratum. For taxonomy, it is re-examination of the taxa in disagreement in every Sample of the Event; and

    4.  check one more random Sample from the corrected group against the same limit, and repeat these steps until one passes.

66. The closing balance check shall pass before any pan from that session goes into the furnace or is discarded. If a balance check misses its limit, the Contractor shall correct the balance and re-weigh every pan weighed since the last check that passed.

67. If a blank pan misses its limit, the Contractor shall find the cause, re-weigh that blank and its Sample pans, and describe the result in the QC report. If the blank still misses, the Contractor shall email the Institute with the Samples affected before submitting the draft. The Institute will decide within two business days whether the weights can be used.

#### Items furnished to the contractor

68. The Institute will supply the items in Table 4 and pay freight to the Contractor.

| Item                       | Description                                                                                                                                                                                                                        | When                                                                                      |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| **Samples**                | Washed on a 0.5 mm screen, fixed at least seven days in 10 percent buffered formalin with rose bengal, then rinsed and moved to 70 percent ethanol. In 1 L wide-mouth jars, each with an outside label and a waterproof inside tag | Within 14 days of the last field day. Planned dates are in Table 5                        |
| **Chain-of-custody forms** | List every Sample ID and number of jars. IDs give prefix, station and replicate, for example LP26-SU-CAP01-R1                                                                                                                      | With the Samples                                                                          |
| **Reference Collection**   | 50 entries from Year 1, as listed in Table 13                                                                                                                                                                                      | With the first Samples of 2026, and again with the first Samples of each exercised option |
| **EDD format**             | Attachment D                                                                                                                                                                                                                       | With this statement of work                                                               |
| **Draft data comments**    | Technical comments and the error list from the Institute’s EDD import check                                                                                                                                                        | See Table 7                                                                               |

Table 4. Items furnished

| Event           | Sample ID prefix | First field day | Last field day | At the laboratory no later than |
|-----------------|------------------|-----------------|----------------|---------------------------------|
| **2026 spring** | LP26-SP          | 11 May 2026     | 15 May 2026    | 29 May 2026                     |
| **2026 summer** | LP26-SU          | 3 August 2026   | 7 August 2026  | 21 August 2026                  |
| **2027 spring** | LP27-SP          | 10 May 2027     | 14 May 2027    | 28 May 2027                     |
| **2027 summer** | LP27-SU          | 2 August 2027   | 6 August 2027  | 20 August 2027                  |
| **2029 summer** | LP29-SU          | 6 August 2029   | 10 August 2029 | 24 August 2029                  |

Table 5. Planned field and hand-over dates

Summer weather days run into the following week.

69. If field work moves, the Institute will email the new dates. Due dates that run from Event Receipt then move with it.

70. Summer bottom salinity at the site has ranged from 6 to 14 ppt, so the fauna is a low- to high-mesohaline mix.

#### Deliverables and schedule

71. The Contractor shall deliver the items in Table 6. Calendar dates in this statement of work assume the planned award date and the dates in Table 5. If those change, the rule governs.

72. A due date that falls on a weekend or federal holiday moves to the next business day. Dates shown are already adjusted. The 10 December date in D-7 changes only as paragraph 9.6 allows.

[TABLE]

Table 6. Deliverables

A Storm Extra order is its own Event. D-3 to D-7 apply to it by the same rules, except the 10 December date.

#### Review and acceptance

73. Table 7 shows who reviews each deliverable and how long they have.

[TABLE]

Table 7. Reviews

74. A draft (D-6) is complete when it has every part listed in paragraph 5.27, covers every Sample that the Institute has not withdrawn under paragraph 5.6, and has no open corrective action. The Institute will confirm within five business days that a draft is complete, or say what is missing. If parts are missing, the review time starts when they arrive.

75. A final (D-7) is acceptable when:

    1.  the EDD passes the Institute’s import check with no errors;

    2.  every QC check was done at the rate in Table 3 and every missed limit was corrected under paragraph 6.5;

    3.  every Institute comment has been answered; and

    4.  it has every part listed in paragraph 5.28.

76. D-8 is acceptable when the contents match the inventory, every reported taxon has at least one lot, and the slides and organisms listed in paragraph 5.25 are present.

77. If the Company rejects a deliverable, it will give the reasons in writing. The Contractor shall correct and resubmit it within five business days at no added charge, and the review time starts again.

78. If the Institute’s comments on a complete draft arrive later than Table 7 allows, the due date for D-7, including the 10 December date, moves by the same number of days. If the draft itself was late, the Institute may use its full 14 days and the 10 December date does not move.

#### Qualifications and technical submittals

79. The Contractor’s firm shall meet these minimums:

    1.  at least three projects completed since 1 January 2020, each with 50 or more benthic samples from estuarine waters sorted, identified and counted;

    2.  at least one of those projects from Chesapeake Bay or another Mid-Atlantic estuary (New York to North Carolina), in salinity between 5 and 18 ppt;

    3.  at least one project since that date that reported AFDW by taxon; and

    4.  at least one project since that date that reported both re-sort efficiency and second-taxonomist results.

80. The Contractor shall assign these key people:

    1.  a **lead taxonomist** with at least five years of identifying estuarine or marine benthic invertebrates to species, including Mid-Atlantic polychaetes, mollusks and crustaceans;

    2.  a **QC taxonomist**, a different person, with at least three years of the same experience. This person may be a subcontractor, and shall not check a Sample that he or she first identified;

    3.  for slide mounts, people with at least two years of identifying oligochaetes to species and chironomids to genus. This applies to the first identification and to the check, and the two taxonomists above may fill the role; and

    4.  a **sorting lead** with at least two years of supervising benthic sorting, including samples with shell or coarse sand.

81. The Contractor shall have this equipment in the laboratory that does the work:

    1.  stereo microscopes of at least 10x, and a compound microscope of at least 400x for slides;

    2.  an analytical balance that reads to 0.01 mg, calibrated within the past 12 months, and check weights traceable to national standards; and

    3.  a drying oven that holds 60 °C and a muffle furnace that holds 500 °C.

82. No laboratory or taxonomist certification is required.

83. The Contractor shall not add or replace a lead taxonomist, QC taxonomist, slide taxonomist or sorting lead, even for part of an Event, without the Company’s prior written approval. A request shall include a résumé that shows the minimum is met. The Company will reply within five business days, on the Institute’s advice. Work done by anyone not approved shall be redone by an approved person at no added charge.

84. Bidders shall send the technical submittals in Table 8.

| No.      | Submittal                                                                                                                                                                          | Shows                    |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| **TS-1** | Project list with client, contact, dates, water body, salinity, number of samples, and whether AFDW and QC results were reported                                                   | Paragraph 10.1           |
| **TS-2** | Résumés for each key person, with years of experience by animal group and region                                                                                                   | Paragraph 10.2           |
| **TS-3** | Work plan, up to four pages: people and hours for sorting, identification and biomass in a 66-Sample summer Event, with a timeline that meets D-6 and shows the hold before drying | Capacity to meet Table 6 |
| **TS-4** | Outline QC plan, up to four pages, covering the points in paragraph 5.2                                                                                                            | Section 6                |
| **TS-5** | One past estuarine data set in electronic form, client name removed, with counts, AFDW by taxon, re-sort results and second-taxonomist results                                     | Working practice         |
| **TS-6** | Equipment list and the latest balance calibration certificate                                                                                                                      | Paragraph 10.3           |
| **TS-7** | Name, location and role of any subcontractor, or a statement that there are none                                                                                                   | Who does the work        |

Table 8. Technical submittals

#### Basis of payment

85. The Company will pay the unit prices in the Price Schedule (a separate Excel file) for the pay items in Table 9.

| Item numbers         | Pay item                                              | Unit                             | Main paragraphs | Invoiced      |
|----------------------|-------------------------------------------------------|----------------------------------|-----------------|---------------|
| **1.01, 2.01**       | Spring sample: sort, identify and count               | Sample                           | 5.9 to 5.16     | In two stages |
| **1.02, 2.02, 3.01** | Summer sample: sort, identify and count               | Sample                           | 5.9 to 5.16     | In two stages |
| **1.03, 2.03, 3.02** | Summer biomass: ash-free dry weight by taxon          | Sample                           | 5.17 to 5.21    | In two stages |
| **1.04, 2.04, 3.03** | Reference Collection update and return                | Lump sum, once per Contract Year | 5.22 to 5.25    | Once          |
| **1.05, 2.05, 3.04** | Storm Extra sample: sort, identify, count and biomass | Sample, only if ordered          | 4.3             | In two stages |

Table 9. Pay items

86. For items invoiced in two stages, the Contractor shall invoice 60 percent of the unit price when the Institute confirms that a complete D-6 has been received (paragraph 9.2), and 40 percent on Acceptance of D-7.

87. For the Reference Collection, the Contractor shall invoice the lump sum once, on Acceptance of D-8.

88. One unit price applies to every Sample under an item, whatever its stratum, number of jars, volume, count or sorting time. Attachment B shows how much these vary.

89. The unit prices include slide mounts, QC, rework, reports, calls, storage, disposal and return freight. None of these is a separate pay item.

90. The Contractor shall invoice only the Samples reported in the D-6 or D-7 that the invoice is for. A Sample that the Institute withdraws under paragraph 5.6 is not invoiced.

#### Target level of identification

1.  Table 10 sets the level to which each group is identified and how it is reported.

| Group                                                                       | Target level                   | Notes                                                                           |
|-----------------------------------------------------------------------------|--------------------------------|---------------------------------------------------------------------------------|
| **Polychaeta**                                                              | Species                        |                                                                                 |
| **Oligochaeta**                                                             | Species if mature              | Slide mount. Immature worms are reported as with or without capilliform chaetae |
| **Bivalvia, Gastropoda**                                                    | Species                        | *Macoma* too small to separate is reported as *Macoma* sp. (juv.)               |
| **Amphipoda, Isopoda, Cumacea, Decapoda**                                   | Species                        | *Ameroculodes* is reported as a species complex                                 |
| **Chironomidae**                                                            | Genus                          | Slide mount                                                                     |
| **Nemertea**                                                                | Species where characters allow | Otherwise phylum                                                                |
| **Turbellaria, Phoronida**                                                  | Genus                          |                                                                                 |
| **Epifauna: barnacles, mussels on shell, oyster spat, bryozoans, hydroids** | Lowest practical               | Present only. Not counted, not weighed                                          |
| **Nematodes, copepods, ostracods, mysids, fish, plankton**                  | None                           | Not reported                                                                    |

Table 10. Target level of identification

#### Year 1 workload

2.  These figures are from the August 2025 Event, processed by another laboratory. It covered 69 Samples from 23 stations. One sand station (CAP05) has since been retired. No spring Samples have been processed yet, so there are no spring figures.

[TABLE]

Table 11. Year 1 workload by stratum, mean per Sample with range in parentheses

Hours are for sorting only. The Year 1 record does not give identification or biomass hours.

3.  **Price the shell Samples with care.** The 12 shell Samples were 17 percent of the Samples and took 33 percent of the sorting hours. They averaged twice the sorting time of sand Samples and more than three times that of ADJ Samples. Ten filled more than one jar and two filled four. Shell makes up 8 of the 36 Samples in spring and 12 of the 66 in summer.

4.  Two Samples, marked ½ in Table 12, were Split and only half was sorted. Their counts were doubled but their hours were not, so a whole sort would have taken longer than the table shows.

5.  Seven Samples had a sorting check. Five scored 95.6 to 98.5 percent. Both shell Samples checked were below the 95 percent limit, at 93.1 and 94.4 percent.

6.  The 69 Samples held 1,948 oligochaetes and 121 chironomids, an average of 28 and 2 per Sample.

| Sample     | Jars | mL    | No. | Hours | Sample     | Jars | mL    | No. | Hours | Sample   | Jars | mL  | No. | Hours |
|------------|------|-------|-----|-------|------------|------|-------|-----|-------|----------|------|-----|-----|-------|
| CAP01-R1   | 1    | 340   | 258 | 5.25  | CAP08-R3   | 1    | 390   | 214 | 4.75  | ADJ03-R2 | 1    | 130 | 109 | 2.50  |
| CAP01-R2   | 1    | 540   | 124 | 4.75  | CAP09-R1   | 1    | 340   | 217 | 5.00  | ADJ03-R3 | 1    | 100 | 92  | 2.50  |
| CAP01-R3   | 1    | 280   | 155 | 3.25  | CAP09-R2   | 1    | 280   | 58  | 2.75  | ADJ04-R1 | 1    | 130 | 77  | 2.25  |
| CAP02-R1 ½ | 1    | 560   | 246 | 5.50  | CAP09-R3   | 1    | 300   | 233 | 4.50  | ADJ04-R2 | 1    | 120 | 40  | 1.75  |
| CAP02-R2   | 1    | 570   | 104 | 4.00  | SHL01-R1   | 2    | 1,110 | 249 | 7.75  | ADJ04-R3 | 1    | 160 | 128 | 3.25  |
| CAP02-R3   | 1    | 520   | 182 | 4.25  | SHL01-R2   | 2    | 1,320 | 278 | 8.00  | REF01-R1 | 1    | 180 | 337 | 5.75  |
| CAP03-R1   | 1    | 210   | 116 | 3.25  | SHL01-R3   | 2    | 820   | 201 | 5.75  | REF01-R2 | 1    | 150 | 119 | 3.00  |
| CAP03-R2   | 1    | 360   | 120 | 3.25  | SHL02-R1   | 1    | 470   | 583 | 9.75  | REF01-R3 | 1    | 140 | 91  | 2.50  |
| CAP03-R3   | 1    | 380   | 247 | 4.75  | SHL02-R2   | 2    | 850   | 499 | 10.00 | REF02-R1 | 1    | 140 | 139 | 3.00  |
| CAP04-R1   | 1    | 310   | 381 | 5.75  | SHL02-R3 ½ | 2    | 920   | 488 | 10.50 | REF02-R2 | 1    | 100 | 276 | 4.75  |
| CAP04-R2   | 1    | 340   | 201 | 4.25  | SHL03-R1   | 2    | 890   | 317 | 7.00  | REF02-R3 | 1    | 210 | 169 | 3.25  |
| CAP04-R3   | 1    | 540   | 169 | 4.75  | SHL03-R2   | 4    | 2,350 | 306 | 11.75 | REF03-R1 | 1    | 160 | 148 | 2.75  |
| CAP05-R1   | 1    | 630   | 198 | 5.00  | SHL03-R3   | 3    | 1,800 | 182 | 10.25 | REF03-R2 | 1    | 140 | 143 | 3.25  |
| CAP05-R2   | 1    | 280   | 144 | 3.50  | SHL04-R1   | 4    | 2,460 | 104 | 10.25 | REF03-R3 | 1    | 140 | 58  | 1.75  |
| CAP05-R3   | 1    | 260   | 175 | 3.25  | SHL04-R2   | 1    | 680   | 300 | 6.75  | REF04-R1 | 1    | 110 | 74  | 2.25  |
| CAP06-R1   | 1    | 410   | 268 | 5.00  | SHL04-R3   | 2    | 990   | 144 | 5.75  | REF04-R2 | 1    | 240 | 186 | 4.25  |
| CAP06-R2   | 1    | 200   | 88  | 2.50  | ADJ01-R1   | 1    | 150   | 124 | 2.50  | REF04-R3 | 1    | 120 | 37  | 2.00  |
| CAP06-R3   | 1    | 310   | 312 | 6.00  | ADJ01-R2   | 1    | 120   | 81  | 2.00  | REF05-R1 | 1    | 220 | 372 | 6.25  |
| CAP07-R1   | 2    | 810   | 148 | 5.50  | ADJ01-R3   | 1    | 100   | 343 | 5.00  | REF05-R2 | 1    | 90  | 178 | 3.50  |
| CAP07-R2   | 1    | 430   | 157 | 3.75  | ADJ02-R1   | 1    | 130   | 65  | 2.25  | REF05-R3 | 1    | 170 | 220 | 4.25  |
| CAP07-R3   | 1    | 330   | 150 | 4.00  | ADJ02-R2   | 1    | 110   | 83  | 2.25  | REF06-R1 | 1    | 100 | 217 | 3.25  |
| CAP08-R1   | 2    | 1,100 | 135 | 6.50  | ADJ02-R3   | 1    | 60    | 65  | 2.00  | REF06-R2 | 1    | 190 | 249 | 4.25  |
| CAP08-R2   | 1    | 230   | 114 | 2.75  | ADJ03-R1   | 1    | 80    | 70  | 2.00  | REF06-R3 | 1    | 130 | 222 | 3.25  |

Table 12. Year 1 workload by Sample

mL is settled residue volume. No. is Infauna counted. Sample names leave off the LP25-SU- prefix.

#### Year 1 taxa and Reference Collection

7.  Table 13 lists the 50 names reported in Year 1. Each is one entry in the Reference Collection. Names are as reported in 2025 and have not been updated.

| Name reported                     | Group       | Count | Found | Name reported                  | Group        | Count | Found |
|-----------------------------------|-------------|-------|-------|--------------------------------|--------------|-------|-------|
| *Streblospio benedicti*           | Polychaeta  | 2,773 | 69    | *Acteocina canaliculata*       | Gastropoda   | 40    | 26    |
| *Marenzelleria viridis*           | Polychaeta  | 1,231 | 65    | *Haminoea solitaria*           | Gastropoda   | 19    | 14    |
| *Neanthes succinea*               | Polychaeta  | 1,467 | 66    | *Leptocheirus plumulosus*      | Amphipoda    | 710   | 65    |
| *Heteromastus filiformis*         | Polychaeta  | 819   | 66    | *Apocorophium lacustre*        | Amphipoda    | 528   | 52    |
| *Eteone heteropoda*               | Polychaeta  | 251   | 59    | *Melita nitida*                | Amphipoda    | 388   | 25    |
| *Laeonereis culveri*              | Polychaeta  | 175   | 46    | *Gammarus* sp.                 | Amphipoda    | 58    | 19    |
| *Polydora cornuta*                | Polychaeta  | 390   | 47    | *Ameroculodes* spp. complex    | Amphipoda    | 52    | 31    |

… (the rest is in the original file)

## Price\_Schedule\_Benthic\_Laboratory.xlsx

[Open the file](output/Price_Schedule_Benthic_Laboratory.xlsx) · Excel workbook, 9 KB

**Sheet: Price Schedule**

| Price Schedule: Benthic Laboratory Services |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Leading Point Terminal Company, LLC. Goes with Exhibit A, Statement of Work (SOW). |   |   |   |   |   |   |
| Fill in the yellow cells only: company details and one unit price per item, in U.S. dollars and cents. Everything else is calculated or locked. Each unit price covers all the work in the SOW for that item (SOW Section 11) and applies to every stratum, including Samples with shell. |   |   |   |   |   |   |
| Company details |   |   |   |   |   |   |
| Company |   |   |   |   |   |   |
| Address |   |   |   |   |   |   |
| Contact name and title |   |   |   |   |   |   |
| Email |   |   |   |   |   |   |
| Telephone |   |   |   |   |   |   |
| Signed by (name and title) |   |   |   |   |   |   |
| Date |   |   |   |   |   |   |
| Item no. | Description | SOW paragraph | Unit | Quantity | Unit price | Extended price |
| Base Period: award date to 31 March 2027 |   |   |   |   |   |   |
| 1.01 | Spring sample: sort, identify and count | 5.9 to 5.16 | sample | 36 |   | 0 |
| 1.02 | Summer sample: sort, identify and count | 5.9 to 5.16 | sample | 66 |   | 0 |
| 1.03 | Summer biomass: ash-free dry weight by taxon | 5.17 to 5.21 | sample | 66 |   | 0 |
| 1.04 | Reference Collection update and return | 5.22 to 5.25 | lump sum | 1 |   | 0 |
| Subtotal, Base Period |   |   |   |   |   | 0 |
| Option 1: 1 April 2027 to 31 March 2028 |   |   |   |   |   |   |
| 2.01 | Spring sample: sort, identify and count | 5.9 to 5.16 | sample | 36 |   | 0 |
| 2.02 | Summer sample: sort, identify and count | 5.9 to 5.16 | sample | 66 |   | 0 |
| 2.03 | Summer biomass: ash-free dry weight by taxon | 5.17 to 5.21 | sample | 66 |   | 0 |
| 2.04 | Reference Collection update and return | 5.22 to 5.25 | lump sum | 1 |   | 0 |
| Subtotal, Option 1 |   |   |   |   |   | 0 |
| Option 2: 1 April 2029 to 31 March 2030 |   |   |   |   |   |   |
| 3.01 | Summer sample: sort, identify and count | 5.9 to 5.16 | sample | 66 |   | 0 |
| 3.02 | Summer biomass: ash-free dry weight by taxon | 5.17 to 5.21 | sample | 66 |   | 0 |
| 3.03 | Reference Collection update and return | 5.22 to 5.25 | lump sum | 1 |   | 0 |
| Subtotal, Option 2 |   |   |   |   |   | 0 |
| TOTAL EVALUATED PRICE (Base Period + Option 1 + Option 2) |   |   |   |   |   | 0 |
| Storm Extras: work the Company may or may not order. Not part of the total evaluated price |   |   |   |   |   |   |
| Item no. | Description | SOW paragraph | Unit | Maximum quantity | Unit price | Contract period |
| 1.05 | Storm Extra sample: sort, identify, count and biomass | 4.3 | sample | 6 |   | Base Period |
| 2.05 | Storm Extra sample: sort, identify, count and biomass | 4.3 | sample | 6 |   | Option 1 |
| 3.04 | Storm Extra sample: sort, identify, count and biomass | 4.3 | sample | 6 |   | Option 2 |
| One all-in price per Sample, including biomass. The maximum is for each Contract Year. |   |   |   |   |   |   |
| Unit prices still to fill in (should be 0 before you submit) |   |   |   |   |   | 14 |
