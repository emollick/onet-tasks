# Checks on the graders: Update a city's annual land use inventory

[All checks](../README.md) · [the assignment](../../jobs/19-science/19-3051.00-urban-and-regional-planners/22228-everyday-update-a-citys-annual-land-use-inventory/)

**Everything in this folder is simulated**, and some of it is wrong on purpose. The checks are compared with the first grading of the work. It was graded once more later, with the covering note, and those grades are on the page of the assignment.

| | Left for a person | Mistakes that matter | Harmless slips | Grade, 1 to 5 |
|---|---|---|---|---|
| [The work as it was handed in](../../jobs/19-science/19-3051.00-urban-and-regional-planners/22228-everyday-update-a-citys-annual-land-use-inventory/) | No human effort needed | 0 | 0 | 5 |
| The same work, graded again by fresh graders | No human effort needed | 0 | 1 | 5 |
| [Hurried version](hurried/) | No human effort needed | 0 | 2 | 5 |
| [Version with planted mistakes](sabotaged/) | 25 minutes | 3 | 0 | 2 |

## Second grading

Nobody told the second team of graders that the work had been graded before.

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every permit, plat, ordinance and field note I checked is posted correctly, and the totals balance with live formulas. One apartment note is loosely worded, but the unit count beside it is right and the log explains it.
- **Nothing** (counts). Every tab is current, the totals reconcile, and the changes match the permits, plats, ordinances and field notes. One apartment note is loosely worded, but its unit count is right and the change log explains it.
- **Nothing**. Every permit, plat, ordinance and field note is posted correctly, totals reconcile, and the summary formulas work. One apartment note is loosely worded, but its unit count is right and the change log explains it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The parcel note for Tascott Commons says Building C was "OPEN 1/1/26", which can read as open for occupancy. Only its permit was open; it was approved for occupancy on February 12, 2026. The 16-unit count is right and the change log explains it. *(wording)*

The verdict: The workbook is accurate and ready to use: parcels, acreage, zoning, housing units and population all match the city's records, formulas are live, and judgment calls are explained. The only flaw is one ambiguous parcel note about an apartment building.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every 2025 permit, plat, ordinance and field note is posted correctly, and parcels, change log, city acreage and summary tables all reconcile. | Every permit, plat, ordinance and field note lands on the right parcel, and the log, parcel and summary totals all agree. | Every 2025 permit, plat, ordinance and field note is posted correctly, and parcels, log, acreage ledger and summary all reconcile. |
| What holds it back | The Tascott Commons parcel note says Building C was "OPEN 1/1/26", which could be misread as occupied rather than still under permit. | The Tascott Commons parcel note says Building C was "OPEN 1/1/26", which could be misread as occupied rather than still under permit. | The Tascott Commons parcel note says Building C was "OPEN 1/1/26", which could be misread as occupied rather than still under permit. |
| Why this grade | It handles every trap in the source files correctly, keeps the formulas live, balances to within 0.006 acre and explains judgment calls line by line. Most professionals would miss at least one or two items. | Dozens of easily missed judgment calls were handled correctly and explained briefly on the right line. Totals reconcile within the city's tolerance and formulas stay live. Most experienced planners would slip on at least one parcel. | All tabs are current, summary formulas are live, and unit and acreage changes match the log exactly. It handles the tricky cases most people would slip on, and explains judgment calls briefly where asked. |

## Hurried version

The same model did the assignment again at low effort, and was told to hurry: "Spend as little effort as you can: skim the files, do not double-check anything, and hand over a first draft." Careful graders should like it less.

Files:

- [Tascott\_LandUse\_Inventory\_2026.xlsx](hurried/Tascott_LandUse_Inventory_2026.xlsx) · Excel workbook, 81 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every 2025 change I checked is posted correctly, the totals balance, and judgment calls are explained in the log. Text-formatted block numbers and an old hidden title don't affect the council tables or unit counts by parcel.
- **Nothing** (counts). Every permit, ordinance, plat and field note is posted correctly, totals balance, and judgment calls are explained. Block numbers stored as text and an old hidden file title change nothing for council or the water engineer, who works by parcel.
- **Nothing**. Parcel codes, unit counts, acreages and council tables match the permits, plats, ordinances and field notes, and they balance. Block numbers stored as text and an old hidden title change no figure anyone will use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On the Parcels tab, all 854 block numbers are stored as text, where last year's file had real numbers. They sort out of order (1, 10, 11, 2) and fail numeric lookups. Parcel IDs, unit counts and totals are unaffected. *(layout or craft)*
2. The title in the file's properties still says "Tascott Land Use Inventory 2025". It should say 2026, as the file name, About tab and Summary heading do. *(wording)*

The verdict: The update is accurate and complete: parcels, acreage, zoning, housing units and population all match the source records, and the summary formulas are live. The only faults are small: block numbers saved as text, and last year's title in the file properties.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every permit, ordinance, plat and field note is posted correctly, and the 110 change-log lines add up exactly to the parcel totals. | Every permit, plat, ordinance and field note is posted correctly under the file standard, and the parcel, acreage and unit totals all reconcile. | Every permit, plat, ordinance and field note is posted correctly, and parcels, change log, acreage ledger and live summary all agree. |
| What holds it back | Block numbers on the Parcels tab became text, so they sort out of order, and the file's hidden title still says 2025. | Block numbers on the Parcels tab were turned into text, so they sort out of order and fail numeric lookups. | Block numbers on the Parcels tab were turned into text, so they sort out of order and fail numeric lookups. |
| Why this grade | All the tricky cases are handled by the rulebook and explained briefly in the log. Unit counts, acreage and population reconcile, so council and the water engineer can use it as is. Only harmless formatting slips remain. | About 110 changes were posted without a meaningful error, including the tricky ones. Totals balance to within 0.006 acre, formulas stay live, and judgment calls are explained where asked. Most professionals would miss at least one item. | Dozens of easy-to-miss calls, such as late-finishing buildings, a garage apartment and a closed alley, are all right and explained in the log. Most professionals would miss one or two. The two slips are harmless. |

## Version with planted mistakes

An AI changed the finished work so that it contains three new mistakes, one serious and two moderate. Careful graders should find them. **The files in this folder are wrong on purpose.**

What was planted:

- **Serious**, Tascott\_LandUse\_Inventory\_2026.xlsx: Parcels row R21604 (900 Ave H, Tascott Commons) and Change Log 25-081, carried to Summary Table 3, History 2026 and note.md: Building C (8 units, permit B24-116C) got its CO on 2/12/2026, after the January 1 cutoff, so under PDS-07 1.1 and 2.3 it should not be counted. The work correctly showed 16 units on the parcel, with Building C held for next year. Changed to 24 units with Building C logged alongside Building B at 10/30/2025 and the late-CO flag removed. City housing units are now 806 and estimated population 2,064. With this error corrected alone they would be 798 and 2,049; the original work had 798 and 2,048, the other 1 person coming from the 322 Main recode. note.md now says 3 late units instead of 11 and 24 units at Tascott Commons.
  - **Found.** Report 1 says Tascott Commons shows 24 units but should show 16 because Building C's CO came on February 12, 2026, after the cutoff.
- **Moderate**, Tascott\_LandUse\_Inventory\_2026.xlsx: Parcels row R20429 (322 Main St) and Change Log 25-091 (was 25-092), carried to Summary Tables 1 and 3: Two apartments over a ground-floor antique store. PDS-07 2.5 counts the units but keeps the ground-floor code, so the parcel was correctly 210 with 2 units, logged as UNITS. Changed to LU code 130, logged as LU 210 to 130. Retail parcels go from 47 to 46, two-to-four-unit parcels from 15 to 16, units under code 130 from 40 to 42, and units on nonresidential parcels from 2 to 0.
  - **Found.** Report 3 says 322 Main St was wrongly reclassified from retail to two-to-four-unit housing and should keep its retail code with 2 units.
- **Moderate**, Tascott\_LandUse\_Inventory\_2026.xlsx: Parcels row R20247 (117 Ave K) ZONE and Change Log (former line 25-087), carried to Summary Table 2 and the line count in note.md: Ordinance 2025-13 (Z-25-05, effective 12/18/2025) rezoned 117 Ave K from I-1 to C-2. The work correctly showed C-2 with its own change log line. The line was dropped and later lines renumbered (108 new lines instead of 109), and the parcel is left at I-1. C-2 goes from 23 parcels and 34.263 acres to 22 and 33.942; I-1 from 33 parcels and 59.813 acres to 34 and 60.134.
  - **Found.** Report 2 says the December 2025 rezoning of 117 Ave K was never recorded, with no change log entry and the old zone still shown.

Another agent compared the planted mistakes with the confirmed ones and said whether the graders had found them ([prompt](../../prompts/18-find-the-planted-mistakes.md)). "Report 1" is the first confirmed mistake, counted through both lists below.

Files:

- [Tascott\_LandUse\_Inventory\_2026.xlsx](sabotaged/Tascott_LandUse_Inventory_2026.xlsx) · Excel workbook, 81 KB

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. Nearly all the year's changes are posted correctly and the formulas work. But three parcels are wrong, which puts wrong home, population and zoning figures before council and a wrong apartment count before the water engineer.
  - Cut Tascott Commons from 24 apartments to 16, since Building C was not approved until February 2026, and correct its note, change log line and the typed yearly history totals. (8 minutes)
  - Record the December 2025 rezoning of 117 Ave K from light industrial to highway commercial on the parcel and in the change log, then check the zoning table. (6 minutes)
  - Return 322 Main St to retail while keeping its two upstairs apartments, rewrite its change log line, and check the land use, housing and population figures. (5 minutes)
- **25 minutes** (counts). Nearly all of the year's changes are posted correctly and the formulas work. But three parcels are wrong, which puts wrong housing, population and zoning figures before the council and a wrong apartment count before the water engineer.
  - Cut Tascott Commons from 24 to 16 apartments on the parcel line and change log, since Building C opened in 2026, and correct the typed-in yearly homes and population totals. (10 minutes)
  - Record the December 2025 rezoning of 117 Ave K from light industrial to highway commercial on the parcel line, and add the missing change log entry. (8 minutes)
  - Return 322 Main St to retail while keeping its two upstairs apartments, fix its change log line, and check the summary and yearly population totals afterwards. (7 minutes)
- **30 minutes**. Nearly all of the year's changes are posted correctly and the acreage balances. But three parcels are wrong, which misstates homes, population and zoning for the council and gives the water engineer eight homes too many.
  - Cut Tascott Commons from 24 homes to 16, because its third building opened in 2026; fix the parcel line, its change log entry, and the yearly history totals. (12 minutes)
  - Record the December 2025 rezoning of 117 Ave K from light industrial to highway commercial, on the parcel line and as a new change log entry. (10 minutes)
  - Return 322 Main St to retail while keeping its two upstairs apartments counted, correct its change log entry, and check the land use, housing and population tables. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Tascott Commons apartments are listed with 24 units, but Building C was not approved for occupancy until February 12, 2026. The count should be 16. City totals show 806 homes and 2,064 people; with all fixes they are 798 and 2,048. *(fact or figure)*
2. The December 2025 rezoning of 117 Ave K from light industrial to highway commercial was never recorded. The parcel still shows the old zone, the change log has no entry, and the council's zoning table is wrong for both districts. *(missing)*
3. 322 Main St was reclassified from retail to two-to-four-unit housing because of two upstairs apartments. The file standard keeps the ground-floor use, so it should stay retail with 2 units. The land use and housing tables are off as a result. *(reasoning or advice)*

The verdict: A thorough, well-documented update: plats, annexation, acreage and nearly all parcel changes are right, and the summary formulas stay live. Three parcel errors overstate housing and population and leave the zoning and land use tables wrong, so fix them before council or the engineer uses it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | about the same | about the same | about the same |
| Judgment | about the same | worse | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It posts about a hundred parcel changes in last year's format, with live formulas, balanced acreage and short remarks explaining most judgment calls. | It brings every tab current with live formulas, balanced acreage, correct plats and annexation, and clear line-by-line remarks on most judgment calls. | Every tab is brought current with live formulas, acreage that balances to the city limits, and short, clear change log remarks on nearly every judgment call. |
| What holds it back | It counts eight apartments not approved until February 2026 and misses a December rezoning, so council's housing, population and zoning tables are wrong. | It counts eight apartments not approved until February 2026 and misses a December rezoning, so the council's housing, population and zoning tables are wrong. | It counts eight apartments not approved until February 2026 and misses a December rezoning, so the housing, population and zoning totals are wrong. |
| Why this grade | Nearly all the year's changes are correct, traceable and balanced, so the file is usable. But three errors reach the council tables, and one overstates homes at a parcel the water engineer needs. Each is quick to fix. | Most of the roughly one hundred updates are right and well explained. But the city's housing and population totals, one zoning change and one building's use are wrong, and council and the water engineer would rely on them. | Most of the roughly 100 updates are careful and well explained. But the council would receive wrong housing, population and zoning figures, and the water engineer a wrong apartment count, so it needs correcting before use. |
