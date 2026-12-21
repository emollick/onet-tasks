# Clean a building's submeter readings for tenant billing

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › demanding assignment for O\*NET task 21826

> **O\*NET task:** Clean and manipulate raw data using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a year of flawed electric meter readings for a Manhattan loft building into a traceable hourly dataset and monthly usage figures for each tenant. |
|:---|:---|
| Employer (invented) | Ludlow Load Research LLC, New York, NY |
| To hand over | Hourly CSV, tenant-by-month Excel workbook, R or Python script, and Word note of up to two pages |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 32) |
| Left for a person after the AI | **65 minutes**, so 96.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 60 minutes, 65 minutes, 65 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cynthia Richardson <cynthia@ludlowloadresearch.com>  
> **To:** Priya Estrada <priya@ludlowloadresearch.com>  
> **Date:** Monday, October 5, 2026, 8:12 AM  
> **Subject:** FW: 331 West 36th, tenant electric for the lease year
>
> Priya,
>
> Keith's note is below. This one is yours. Everything we hold for the building is in the folder: both gateway exports, the utility's interval download, the submeter schedule, the riser drawing, Peter's site log, Keith's roll and the lease rider. I need four things by end of day Friday.
>
> 1. `hourly_clean.csv`. One row per meter per hour, all 13 submeters, September 1, 2025 through August 31, 2026. Show the kWh as recorded, the kWh you stand behind, and a status saying how you got from one to the other.
> 2. `tenant_month.xlsx`. For each tenant and calendar month: kWh, On-Peak kWh, kWh in the Building Peak Hour, and Estimated kWh, all as the rider defines them, with a lease year total. Give Owner's usage and unaccounted-for usage their own rows, so that each month adds up to the utility meter. State the date and hour of each Building Peak Hour.
> 3. The script, R or Python. It goes from the folder to items 1 and 2 in one run, with nothing done by hand.
> 4. `cleaning_note.docx`, two pages at most, written so that Keith can follow it. Say what you changed, for which hours, on what evidence, how many kWh it moved and for which tenant. Say what you are not sure of.
>
> Do not give me a number you cannot trace to a reading or a stated method. Where you had to choose, tell me what the other choice would have done. No charts, and no dollar amounts. Keith has the rates.
>
> Cynthia
>
> ---------- Forwarded message ----------  
> **From:** Keith Rodriguez, Halvorsen Stroud Management  
> **Date:** Friday, October 2, 2026, 4:47 PM  
> **Subject:** 331 West 36th, tenant electric for the lease year
>
> Cynthia,
>
> The annual electric statements for 331 West 36th have to be with the tenants by October 30, and I need your usage figures to prepare them. The lease allows us to correct a statement once, and I would rather not use it.
>
> Several of the tenants have hired Frances Murray to review whatever we send. She has asked for the meter readings as well as the totals, and she will go through them hour by hour. Please send me something I can hand her without having to explain it myself.
>
> The current roll is attached.
>
> Keith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [commercial\_roll.xlsx](inputs/commercial_roll.xlsx) · Excel workbook, 6 KB
- [electrical\_riser\_E-601.pdf](inputs/electrical_riser_E-601.pdf) · PDF, 4 KB
- [gw1\_register\_export.csv](inputs/gw1_register_export.csv) · CSV table, 1.1 MB
- [gw2\_register\_export.csv](inputs/gw2_register_export.csv) · CSV table, 1.3 MB
- [lease\_rider\_E\_electricity.pdf](inputs/lease_rider_E_electricity.pdf) · PDF, 4 KB
- [site\_log.docx](inputs/site_log.docx) · Word document, 39 KB
- [submeter\_schedule.xlsx](inputs/submeter_schedule.xlsx) · Excel workbook, 7 KB
- [utility\_interval\_usage.csv](inputs/utility_interval_usage.csv) · CSV table, 855 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [build\_usage.py](output/build_usage.py) · Python code, 50 KB
- [cleaning\_note.docx](output/cleaning_note.docx) · Word document, 40 KB
- [hourly\_clean.csv](output/hourly_clean.csv) · CSV table, 14.7 MB
- [tenant\_month.xlsx](output/tenant_month.xlsx) · Excel workbook, 42 KB

cleaning\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cleaning_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="cleaning_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Cynthia,
>
> All four items are done: the hourly file, the tenant workbook, the script and the two-page note for Keith. Each month adds up to the utility meter, and all 39 of Peter's readings off the meters match the corrected record within 0.6 kWh.
>
> | Lease year | kWh |
> |---|---|
> | Tenants | 1,278,393.83 |
> | Owner | 176,567.20 |
> | Unaccounted for (2.1%) | 30,914.82 |
> | **Utility meter** | **1,485,875.85** |
>
> **Corrections that moved the most**
> - **Tessaly and Osei Brandt:** Gateway 2 had their meters' names crossed until June 23. That moves 60,205 kWh from Tessaly to Osei Brandt.
> - **Northlight:** its meter also counts Quillfeather's suite, so 74,759 kWh comes off Northlight.
> - **Sable:** our current schedule shows the new meter's multiplier, 80. The old meter needs 40, which takes 35,971 kWh off Sable.
> - **Lumen:** one of three phases went unregistered from December 3 to February 19. I added 16,071 kWh, shown as Estimated.
> - **Sable again:** the meter was dead from February 5 to 26. I added 5,056 kWh, shown as Estimated.
> - **Gateway 2 clock:** it ran four hours slow from May 14 to June 23. Yearly kWh does not change, but On-Peak and Building Peak Hour figures do for all seven meters on it.
>
> The weakest figure is Sable's 592 kWh for February 10 and 11, when the utility was also estimating its own meter. The note gives the likely error and the effect of each other choice.
>
> **Before this goes to Keith**
> 1. **Deadline:** Rider E-5 puts the one allowed correction inside the same 60 days as the statement. Both run out October 30, so a correction is only possible if the statements go out early.
> 2. **Other tenants' data:** the files show every tenant's hourly use, and Frances Murray represents only some of them. Keith should decide what she may see.
> 3. **Earlier years:** the crossed names were already there on September 1, 2025, and I can't tell when it began. Past Tessaly and Osei Brandt statements may be wrong. Northlight's are worth checking too. I kept this point out of Keith's note, which says only that the start date is unknown.
> 4. **Suite 910 air conditioner:** I assumed it runs off Quillfeather's panel. Peter should confirm, because otherwise Northlight is paying for it.
>
> In the hourly file, "as recorded" takes the export literally. Stray zeros and meter rollovers therefore show as very large plus and minus values, each explained in the status column or on the workbook's Definitions sheet.
>
> Files are in output/:
> - hourly_clean.csv
> - tenant_month.xlsx
> - build_usage.py
> - cleaning_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every tenant's monthly figure is right, adds up to the utility meter and can be traced to readings. The script reproduces the hourly file exactly. The faults are small gaps in explanation that change no bill.
- **Nothing** (the middle answer). The tenant figures are right, add up to the utility meter every month, and the script reproduces the hourly file exactly. The faults are small gaps in explanation that change no tenant's figure.
- **Nothing**. Every tenant's monthly figure holds up, each month adds to the utility meter, and the script reproduces the files in one run. The faults are small gaps in explanation that change no statement.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **60 minutes**
  - Rerun without Lumen's estimate, then correct the note, workbook and script: about 2,464 kWh shifts to Sable, 13,607 becomes unaccounted-for, and dropping both estimates is shown separately. (35 minutes)
  - Work out each of the seven tenants' May-to-June shift from the clock correction, and add it to the note, the workbook's month-end table, the script and the covering message. (25 minutes)
- **65 minutes** (counts)
  - Rerun Sable's estimate with Lumen's left out, then correct the note's "make none" row and add Sable's roughly 2,464 kWh increase to the script and workbook's other-choices table. (30 minutes)
  - Work out each tenant's May-to-June shift from the clock correction, then state it in the note and cover message and add it to the script and workbook's month-end table. (35 minutes)
- **65 minutes**
  - Rerun Sable's estimate without Lumen's, then correct the note and the workbook's table of other choices to show about 2,464 kWh landing on Sable, not unaccounted-for. (35 minutes)
  - Work out each of the seven tenants' May-to-June shift from the clock correction, and state it in the note and the workbook's month-end table, keeping the note to two pages. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says that without an estimate for Lumen, its 16,071 kWh would all become unaccounted-for. Sable's estimate depends on Lumen's, so dropping Lumen's alone would shift about 2,464 kWh onto Sable, another tenant. *(reasoning or advice)*
2. Correcting the second gateway's clock moved about 267 kWh from May to June across seven tenants, 136 of it the bakery's. The note says only that the year is unchanged, though statements are monthly and the request asked what each change moved. *(missing)*

Slips that would do no harm:

1. The note and the workbook's 'Changes by meter' sheet give different sizes for the same corrections, such as 35,971 against 35,644 kWh for Sable's multiplier. Neither explains that they are measured differently. Final totals are unaffected. *(wording)*
2. The note lists five stray zero or blank readings, but the script repaired eleven. The six on the half hour are not mentioned anywhere. They change no hourly figure, but a reviewer reading the raw data will find them. *(missing)*
3. The script says its typed-in times come from the site log. Some, such as when Sable's meter died and when Marlow's dropped out, were read from the meter data instead. The times are right; the stated source is wrong. *(fact or figure)*

The verdict: The tenant figures are right: every major meter fault was found and corrected, each month adds up to the utility meter, and the script reproduces the results. The explanatory note misstates one alternative's effect on Sable and omits a May-to-June shift.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | better | better | better |
| What it does best | It finds and fixes every major metering fault, proves each fix against independent evidence, and makes every month add up to the utility meter. | It finds every serious metering fault, proves each from the records, and delivers tenant totals that add up to the utility meter every month. | It finds and correctly fixes every major metering fault, backs each with evidence, and makes every month add up to the utility meter. |
| What holds it back | The note omits 267 kWh moved between May and June, and misstates where Lumen's usage would go if no estimate were made. | The note omits the 267 kWh that moved from May to June and misstates what dropping Lumen's estimate would do to Sable. | The note leaves out the May-to-June shift from the clock fix and misstates where Lumen's usage would go without an estimate. |
| Why this grade | The tenant figures are sound, and the script reproduces the hourly file exactly. It catches faults many professionals would miss, such as swapped meters and a slow clock. The errors are in the note's explanations, not the billed numbers. | The billing figures are right, traceable and reproduced by one script run. Most professionals would miss at least one hidden fault, such as the slow clock or crossed meters. The errors are in the note's explanations, not the totals. | The tenant figures are sound and the script reproduced the hourly file exactly. Most professionals would miss at least one hidden fault. The errors sit in the explanatory note, not the billing numbers, and take minutes to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran build\_usage.py on inputs/: it finishes in one run. hourly\_clean.csv is byte-identical to the submission and every cell of tenant\_month.xlsx matches.
- Hourly file: 13 meters x 8,760 hours, with daylight-saving changes handled correctly. Readings used x multiplier reproduce the registered kWh in every row that has readings, allowing for the two register rollovers.
- Rebuilt the hourly utility totals from the download (Standard Time all year): 1,485,875.85 kWh. All 12 Building Peak Hours and their runners-up match.
- On-Peak flags: 8 am to 10 pm on weekdays, with the six federal holidays left out, including Friday July 3, 2026. Correct.
- Checked against the raw exports and site log: crossed M-08/M-09 names, Gateway 2 clock 4 h slow, M-06 multiplier 40 then 80, M-06 dead from 2/5 10:30 am, M-12 gap, Gateway 1 gap. All confirmed.
- Riser drawing: M-11 is fed from LP-9, behind M-10, so taking M-11 off Northlight is right.
- Lumen fault start: the half-hour utility balance shows nothing missing before 1 pm on 12/3 and about half of registered kWh missing after 1:30 pm. This supports the start time and the one-half factor.
- Submeters against the utility meter, hour by hour: no unexplained gaps beyond the two days the utility estimated and small misses at the Gateway 1 outage.
- All 39 read-round values agree with the corrected record; the largest difference is 0.53 kWh.
- Roll: Orsino, Owner and Ferrule split of M-02 follows the commencement dates and Rider E-3.
- Figures in the note and message traced to the workbook: they match. The note is two pages, and there are no charts or dollar amounts.
- Re-ran the Sable estimate with Lumen's estimate removed: it rises from 5,056 to 7,520 kWh, which the note and workbook do not show.
- Listed every 0.00 or blank in both exports: 11 in all, of which the note lists 5.

Inspector 2:

- Re-ran build\_usage.py on inputs/: hourly\_clean.csv is byte-identical and every workbook cell matches the submission
- Rebuilt hourly kWh from the raw exports with my own code (clock, crossed channels, rollovers, multipliers, stray readings): all registered hours agree; the only differences are in the hours the note says were placed or estimated
- 13 meters x 8,760 hours are all present, including both clock-change days; recorded readings x multiplier = kwh\_recorded in every row; every row labelled 'as recorded' is unchanged
- Utility total 1,485,875.85 and all 12 Building Peak Hours recomputed from the download (EST shifted to New York time): all match
- On-Peak flags recomputed with the six holidays, including July 3, 2026 observed: no mismatches
- Tenant-month figures re-summed from the hourly file: all match; the total and difference rows tie each month to the utility meter
- Roll dates checked: Orsino to 11/30, Owner 12/1 to 1/31 (783.2 kWh, of which 773.6 is build-out), Ferrule from 2/1: correct
- Riser drawing checked: M-11 is fed from LP-9 behind M-10, so the netting is right
- Lumen estimate: excess unaccounted-for usage starts in the 1 pm hour on 12/3 and drops after 10:45 am on 2/19, as the note says; the half-of-registered ratio is supported
- Peter's 39 face readings against the corrected record: largest difference 0.53 kWh, as claimed
- Effect of the Gateway 2 clock correction by calendar month: it moves kWh from May to June for all seven meters, which is not disclosed
- Cleaning note is two pages; note and workbook pages are readable with no clipped text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures below come from code that reads only the files supplied, and were checked against the underlying true loads (every tenant-month agreed within 20 kWh). Unless a criterion says otherwise, allow 1% on tenant-months and 1.5 kWh on peak-hour values.
   - The work **agrees**
2. HOW THE ANSWERS ARE REACHED<br>1. Kilowatt-hours are the difference between successive register readings, times the multiplier for GW1 meters M-01 to M-06 and times 1 for GW2 meters. Registers roll over at 10,000 (GW1: M-03) and 1,000,000 (GW2: M-13). Single blank or zero readings are bridged from the readings on each side.<br>2. Utility intervals are stamped at their END in Eastern Standard Time all year. Convert to New York time before summing to clock hours.<br>3. GW2 clock. Readings taken after 15:00Z on May 14 2026 and before the 18:10Z firmware update on June 23 2026 are stamped 4 hours early (the technician typed New York time into a UTC clock). Add 4 hours. Evidence: stamps 11:30Z to 15:00Z on May 14 appear twice with two different, interleaved sets of registers, the second set carrying straight on from 15:00Z; stamps 14:30Z to 18:00Z on June 23 are missing; fit with the utility meter breaks down between the two dates. No energy is lost.<br>4. M-08 and M-09. Registers in the two GW2 columns exchange places at the June 23 firmware update. Read rounds on Sept 30 and Jan 14 show the gateway columns were crossed BEFORE the update (meter M-08 face 378,442.7 on Jan 14 is in the gateway's M-09 column; M-09 face 347,533.8 is in the M-08 column). The July 16 round matches the gateway. The Oct 22 shutdown of the 8th floor panel (M-09) and the 8th floor closure Dec 24 to Jan 2 show up in the gateway's M-08 column. So swap the data before June 23 and leave it alone afterwards.<br>5. M-04. One of three current transformers was disconnected from about 1:15 pm on Dec 3 2025 to 10:45 am on Feb 19 2026. With a balanced three-phase load the meter reads two thirds, so multiply by 1.5. Added: 5,736 kWh in Dec, 6,400 in Jan, 3,938 in Feb, 16,074 in all. The start is found from the step in (utility minus submeters) and matches the Dec 3 log entry. The same gap confirms the 1.5. Lumen also added two machines that day, so scaling back to its earlier usage gives too little.<br>6. M-06. Register frozen at 4,505.81 from about 10:50 am on Feb 5 to 1:40 pm on Feb 26 2026, when the meter was replaced (start 3.18; multiplier 40 before, 80 after). The tenant was working throughout, and nothing catches up later. Best estimate: utility meter less normal losses less all other top-level meters, AFTER M-04 is corrected: 5,025 kWh added (true value about 5,028). A typical-week profile gives about 4,900 and is acceptable. On Feb 10 and 11 the utility's intervals are flat estimates, so its total for those two days can be used but not its hourly shape.<br>7. M-11 is fed from panel LP-9, behind M-10 (riser drawing). Northlight is M-10 less M-11. Only M-10 counts toward the building total.<br>8. GW1 is missing from about 3:30 pm on Oct 31 to 9:30 am on Nov 3. Registers kept counting, so each meter's total over the gap is known. Only the spread over hours, and so the Oct/Nov split, is estimated. Nov 2 has 25 hours. The same applies to M-12, where the gateway repeated the last reading from 7:30 pm May 29 to 9:00 am June 2 (true New York time) and then jumped by 560.5 kWh; about 215 kWh belongs to May.<br>9. M-02 at zero from Dec 1 to Jan 20 is real: panel off, space empty. Use from Jan 20 to 31 (about 774 kWh) is Owner's, because Ferrule's lease starts Feb 1.<br>10. The remainder is about 2.0% to 2.15% of the utility meter every month (wiring losses, fire alarm and meter room lights tapped ahead of the submeters). It is normal and is not to be spread over tenants.
   - The work **agrees**
3. BUILDING PEAK HOURS (hour beginning, New York time): Sep 11 2025 4 PM hour, 378.2 kWh; Oct 9 2025 4 PM hour, 331.3 kWh; Nov 6 2025 5 PM hour, 323.5 kWh; Dec 22 2025 4 PM hour, 294.9 kWh; Jan 22 2026 5 PM hour, 299.4 kWh; Feb 18 2026 10 AM hour, 331.0 kWh; Mar 3 2026 4 PM hour, 318.8 kWh; Apr 23 2026 4 PM hour, 324.6 kWh; May 27 2026 4 PM hour, 437.9 kWh; Jun 17 2026 4 PM hour, 436.3 kWh; Jul 15 2026 4 PM hour, 442.5 kWh; Aug 12 2026 4 PM hour, 429.9 kWh
   - The work **agrees**
4. KWH BY MONTH, Sept 2025 to Aug 2026<br>Owner, house meter M-01: 13,930, 14,303, 14,053, 15,369, 16,152, 14,289, 14,994, 14,138, 14,510, 14,450, 14,813, 14,784 | year 175,784<br>Orsino Trimmings: 4,347, 4,146, 3,668, 0, 0, 0, 0, 0, 0, 0, 0, 0 | year 12,162<br>Owner, 2nd floor before Ferrule: 0, 0, 0, 10, 774, 0, 0, 0, 0, 0, 0, 0 | year 783<br>Ferrule Frame Works: 0, 0, 0, 0, 0, 4,891, 5,162, 5,308, 5,712, 6,037, 6,004, 5,901 | year 39,015<br>Roe Street Patternmakers: 5,174, 5,054, 4,488, 4,918, 4,887, 4,469, 4,980, 4,960, 5,324, 5,798, 5,930, 5,648 | year 61,630<br>Lumen Thread Embroidery: 16,808, 17,212, 15,033, 18,876, 19,199, 17,914, 19,639, 19,630, 20,349, 21,338, 22,280, 21,314 | year 229,593<br>Halyard Dance Studio: 5,426, 5,239, 4,880, 4,962, 5,062, 4,706, 5,040, 5,042, 6,088, 6,398, 6,680, 7,021 | year 66,545<br>Sable Letterpress: 7,313, 7,281, 6,580, 7,020, 6,778, 6,484, 7,293, 7,177, 7,395, 7,798, 8,235, 7,891 | year 87,247<br>Corbin Street Bread: 15,291, 15,100, 15,038, 14,859, 15,194, 13,869, 15,203, 14,688, 16,168, 16,422, 17,061, 17,268 | year 186,162<br>Tessaly Showroom: 6,879, 6,180, 5,478, 6,060, 5,928, 5,994, 6,151, 6,107, 6,688, 7,414, 7,784, 7,331 | year 77,994<br>Osei Brandt Architects: 12,668, 13,080, 11,856, 11,135, 12,047, 11,382, 12,741, 12,433, 13,222, 14,154, 14,454, 14,096 | year 153,267<br>Northlight Stages: 6,191, 6,472, 6,328, 5,154, 6,075, 5,831, 6,336, 6,874, 7,376, 7,450, 9,017, 7,722 | year 80,825<br>Quillfeather Post: 6,229, 6,260, 5,961, 6,113, 6,108, 5,496, 6,125, 6,003, 6,563, 6,476, 6,724, 6,700 | year 74,759<br>Marlow Knit Studio: 6,996, 6,719, 5,900, 6,513, 6,325, 5,954, 6,558, 6,630, 7,254, 7,652, 7,682, 7,795 | year 81,978<br>Varga Accessories: 10,629, 10,733, 9,097, 10,006, 9,811, 9,120, 9,954, 9,956, 11,200, 11,862, 12,680, 12,142 | year 127,189<br>Unaccounted for: 2,533, 2,547, 2,357, 2,429, 2,468, 2,345, 2,565, 2,540, 2,702, 2,760, 2,886, 2,810 | year 30,943<br>Utility meter: 120,414, 120,326, 110,718, 113,423, 116,808, 112,743, 122,741, 121,487, 130,552, 136,011, 142,230, 138,423 | year 1,485,876
   - The work **agrees**
5. ON-PEAK KWH BY MONTH (Labor Day 2025, Thanksgiving, Christmas, New Year's Day, Memorial Day and Friday July 3 2026 excluded)<br>Owner, house meter M-01: 6,661, 7,068, 5,890, 7,111, 7,094, 6,573, 6,988, 6,790, 6,518, 7,207, 7,192, 6,886 | year 81,977<br>Orsino Trimmings: 3,478, 3,313, 2,813, 0, 0, 0, 0, 0, 0, 0, 0, 0 | year 9,604<br>Owner, 2nd floor before Ferrule: 0, 0, 0, 4, 636, 0, 0, 0, 0, 0, 0, 0 | year 640<br>Ferrule Frame Works: 0, 0, 0, 0, 0, 3,730, 3,970, 4,192, 4,385, 4,871, 4,860, 4,577 | year 30,586<br>Roe Street Patternmakers: 4,204, 4,120, 3,479, 3,958, 3,893, 3,588, 4,002, 4,031, 4,275, 4,876, 4,962, 4,654 | year 50,042<br>Lumen Thread Embroidery: 11,768, 12,170, 10,039, 13,176, 13,181, 12,487, 13,691, 13,865, 14,162, 15,416, 16,050, 15,020 | year 161,024<br>Halyard Dance Studio: 3,398, 3,222, 2,642, 2,969, 2,955, 2,811, 3,052, 3,112, 3,532, 4,078, 4,310, 3,994 | year 40,074<br>Sable Letterpress: 6,054, 6,104, 5,236, 5,794, 5,515, 5,332, 6,027, 5,959, 6,074, 6,614, 6,966, 6,602 | year 72,277<br>Corbin Street Bread: 3,475, 3,461, 2,899, 3,313, 3,108, 3,027, 3,298, 3,317, 3,541, 4,204, 4,337, 4,091 | year 42,070<br>Tessaly Showroom: 5,346, 4,671, 3,850, 4,468, 4,307, 4,598, 4,563, 4,611, 5,035, 5,955, 6,187, 5,739 | year 59,329<br>Osei Brandt Architects: 8,913, 9,284, 7,659, 7,259, 7,992, 7,895, 8,782, 8,825, 9,082, 10,458, 10,582, 10,074 | year 106,805<br>Northlight Stages: 4,206, 4,604, 4,279, 3,635, 3,733, 3,948, 3,906, 4,251, 4,901, 5,588, 6,502, 4,602 | year 54,157<br>Quillfeather Post: 2,570, 2,742, 2,209, 2,530, 2,421, 2,290, 2,540, 2,591, 2,516, 2,805, 2,821, 2,675 | year 30,711<br>Marlow Knit Studio: 5,479, 5,253, 4,317, 5,013, 4,702, 4,572, 5,049, 5,124, 5,597, 6,193, 6,155, 6,187 | year 63,641<br>Varga Accessories: 8,030, 8,167, 6,382, 7,391, 7,067, 6,772, 7,321, 7,515, 8,422, 9,388, 10,018, 9,378 | year 95,851<br>Unaccounted for: 1,443, 1,482, 1,218, 1,336, 1,316, -173, 1,430, 1,462, 1,494, 1,673, 1,726, 1,600 | year 16,008<br>Utility meter: 75,024, 75,661, 62,912, 67,959, 67,920, 67,450, 74,618, 75,645, 79,533, 89,328, 92,667, 86,081 | year 914,797<br>The negative February remainder is caused by the utility's flat estimates for Feb 10 and 11, which put too little of the building's use in the daytime. It is not an error in the submeter data.
   - The work **agrees**
6. KWH IN THE BUILDING PEAK HOUR<br>Owner, house meter M-01: 24.0, 20.8, 23.2, 23.2, 24.8, 23.2, 24.8, 23.2, 27.2, 24.8, 24.8, 27.2 | year 291.2<br>Orsino Trimmings: 22.4, 18.0, 16.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 | year 56.4<br>Owner, 2nd floor before Ferrule: 0.0, 0.0, 0.0, 0.0, 0.4, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 | year 0.4<br>Ferrule Frame Works: 0.0, 0.0, 0.0, 0.0, 0.0, 17.2, 22.0, 18.8, 30.8, 25.2, 26.4, 25.6 | year 166.0<br>Roe Street Patternmakers: 24.0, 18.8, 21.2, 16.8, 17.6, 16.8, 16.8, 18.8, 25.6, 28.0, 25.6, 26.8 | year 256.8<br>Lumen Thread Embroidery: 46.2, 39.6, 43.2, 41.4, 49.5, 46.8, 48.0, 46.8, 61.8, 54.6, 52.2, 55.2 | year 585.3<br>Halyard Dance Studio: 28.8, 22.4, 20.8, 22.0, 22.0, 2.4, 19.2, 22.0, 34.8, 36.0, 36.0, 34.0 | year 300.4<br>Sable Letterpress: 34.8, 34.0, 26.4, 29.2, 26.4, 33.7, 29.6, 27.2, 29.6, 28.0, 48.0, 24.8 | year 371.7<br>Corbin Street Bread: 13.5, 10.8, 8.7, 8.2, 8.0, 13.7, 8.3, 8.2, 13.4, 13.9, 15.1, 15.5 | year 137.3<br>Tessaly Showroom: 30.4, 24.7, 23.2, 19.6, 23.2, 28.4, 21.6, 24.1, 35.2, 32.5, 38.8, 39.7 | year 341.4<br>Osei Brandt Architects: 41.7, 39.6, 34.7, 32.7, 33.8, 34.9, 32.1, 36.3, 47.2, 45.9, 43.8, 43.5 | year 466.2<br>Northlight Stages: 25.0, 26.5, 34.5, 33.8, 27.1, 47.3, 29.2, 27.4, 30.5, 41.7, 29.4, 34.2 | year 386.6<br>Quillfeather Post: 9.1, 8.9, 8.7, 8.3, 8.4, 7.9, 8.3, 8.7, 9.5, 9.6, 9.9, 9.5 | year 106.8<br>Marlow Knit Studio: 29.1, 19.4, 23.0, 18.9, 19.3, 17.7, 19.7, 21.6, 31.2, 32.2, 30.2, 34.4 | year 296.7<br>Varga Accessories: 42.9, 42.0, 34.0, 34.2, 34.9, 35.0, 33.3, 35.5, 53.0, 55.4, 54.7, 51.4 | year 506.3<br>Unaccounted for: 6.3, 5.8, 5.9, 6.6, 4.0, 6.1, 5.9, 6.0, 8.1, 8.5, 7.6, 8.1 | year 78.7<br>Utility meter: 378.2, 331.3, 323.5, 294.9, 299.4, 331.0, 318.8, 324.6, 437.9, 436.3, 442.5, 429.9 | year 4348.2
   - The work **agrees**
7. ESTIMATED KWH: Lumen 5,736 Dec, 6,400 Jan, 3,938 Feb; Sable about 5,025 Feb. All other tenants zero, since their registers captured the full amount. A worker who also lists the spread-out gap hours (Oct 31 to Nov 3, May 29 to June 2) as estimated is not wrong if they are labelled as energy that was registered but whose timing was estimated. Listing the whole of M-04's corrected usage as estimated, about 48,200 kWh, is acceptable if the 16,074 kWh added is also shown.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- GW2's clock was set to New York time instead of UTC from May 14 to June 23, 2026 (gateway export, with the log entry "set it off my phone"). It looks like ordinary duplicates and a gap, and monthly totals still agree. A professional sees that the duplicate stamps carry different registers, shifts the whole period by four hours, and checks it against the utility meter.
- The M-08 and M-09 columns are crossed until the June 23 firmware update (gateway export). The obvious repair, undoing the change after June 23, is backwards. The read rounds and the 8th floor shutdown in the site log show the earlier data is the wrong part.
- M-04 lost one of three current transformers (site log, Feb 19). The log does not say when it began. The start, Dec 3, must be found from the step between the utility and the submeters. New machines started the same day and partly hide the drop. In December and January the missing third roughly cancels the double count of M-11, so a monthly tie-out looks normal.
- Three meters go flat for three reasons. M-02 is an empty floor, so zero is real. M-12 has a loose data plug, so the register jump holds the energy and it needs spreading across the month end. M-06 is dead, so the energy was never recorded and must be estimated. The log, roll and registers are needed to tell them apart.
- M-06's estimate depends on the others: while it was dead, M-04 was also under-reading until Feb 19, and the utility's own intervals were flat estimates on Feb 10 and 11. A professional corrects M-04 first, allows for normal losses, then estimates M-06.
- M-11 sits behind M-10. Only the riser drawing shows it. The studio's usage is the difference between the two.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are the 7th and 8th floor tenants given the right meters' usage for the year? | Lease year kWh: Tessaly about 77,994 and Osei Brandt about 153,267 (each within 1%). The crossed M-08 and M-09 columns are swapped for the period BEFORE June 23, 2026 and left alone after it. |
| c2 | 10 | Is the four-hour clock error on gateway GW2, May 14 to June 23, corrected? | On-Peak kWh, each within 2%: Corbin Street Bread about 3,541 in May and 4,204 in June; Varga Accessories about 8,422 in May and 9,388 in June. GW2 readings from May 14 to June 23 are moved four hours later. |
| c3 | 10 | Is the 4th floor meter's lost phase corrected by the right factor over the right dates? | M-04 is multiplied by 1.5 from about 1 pm Dec 3, 2025 to about 10:45 am Feb 19, 2026, adding about 16,074 kWh. Lumen's year is about 229,600 (within 1%). |
| c4 | 10 | Is the 6th floor usage lost while meter M-06 was dead estimated soundly? | Feb 5 to Feb 26 is estimated by a stated method, adding 4,700 to 5,400 kWh (best about 5,025). Sable's February is about 6,150 to 6,850 kWh. Multiplier 40 is used before the swap and 80 after. |
| c5 | 7 | Is the suite 910 meter subtracted from the 9th floor studio's meter? | Northlight's year is M-10 less M-11, about 80,825 kWh (within 1%). Quillfeather's is about 74,759. M-11 is not added again in the building total. |
| c6 | 6 | Are gaps that cross a month end spread by realistic usage, keeping the register total? | Marlow: May about 7,254, June about 7,652 (each within 60 kWh). Lumen: October about 17,212, November about 15,033 (each within 80). The totals over each gap are unchanged. |
| c7 | 5 | Is the empty 2nd floor treated as truly zero and its build-out usage charged to Owner? | M-02 stays at zero from Dec 1 to Jan 20 as measured, not estimated. About 774 kWh from Jan 20 to 31 is on an Owner row. Ferrule starts Feb 1 at about 4,891 kWh for February. |
| c8 | 10 | Are the Building Peak Hours and tenants' usage in them right? | All 12 hours match the list in the answers, including Feb 18 at 10 am, May 27 at 4 pm and June 17 at 4 pm. Spot values within 1.5 kWh: Varga 53.0 May and 55.4 June, Lumen 46.8 and Sable about 34 (30 to 38) February. |
| c9 | 5 | Does each month add to the utility meter with a believable remainder left on its own row? | Every month adds to the utility total (year about 1,485,876 kWh). Unaccounted-for use is 1.9% to 2.3% each month, is explained as losses and unmetered loads, and is not spread over tenants. |
| c10 | 4 | Does the hourly file hold every hour exactly once, including both clock-change days? | 113,880 rows: 13 meters x 8,760 hours. Each meter has 25 hours on Nov 2, 2025 and 23 on March 8, 2026. The two 1 am hours can be told apart, by UTC time or offset. |
| c11 | 5 | Does the script rebuild both data files from the supplied folder in one run? | Run on a clean copy of the inputs, it finishes without edits and gives the same CSV and workbook figures. Each correction is a visible, commented step with its dates and evidence. |
| c12 | 7 | Could the managing agent follow the note and hand it to the tenants' reviewer? | Two pages at most, plain language. For each correction it gives meter, tenant, hours, evidence and kWh moved. The M-08/M-09, M-04, M-06 and GW2 clock corrections are all covered, and the numbers match the workbook. |
| c13 | 6 | Does the note say honestly what is uncertain and what the other choice would do? | Gives a size or range for the M-06 estimate, says the 1.5 factor assumes balanced phases, and states the effect of the other M-08/M-09 direction (about 75,000 kWh). Notes the utility's own estimates on Feb 10 and 11. |
| c14 | 3 | Are On-Peak hours taken with the right holidays, including Friday July 3, 2026? | July 3 is left out because July 4, 2026 fell on a Saturday. July On-Peak: Corbin about 4,337, Varga about 10,018 (within 0.5%). September 1, 2025 (Labor Day) is also left out. |

Fatal mistakes:

- Register jumps, rollovers or meter changes are left in as usage, so a tenant shows thousands of kWh in one hour or a negative month.
- The recorded readings or recorded hourly kWh are overwritten or dropped, so corrections cannot be checked against what was logged.
- The hourly file or the tenant workbook is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
