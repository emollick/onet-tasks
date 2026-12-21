# Build a film-equipment firm's power and fuel database

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › demanding assignment for O\*NET task 16894

> **O\*NET task:** Build and maintain databases of information about energy alternatives, pollutants, natural environments, industrial processes, and other information related to ecological change.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a film-equipment rental firm's power, fuel and emissions database for the first half of 2026, with a release workbook and a decision memo. |
|:---|:---|
| Employer (invented) | Barham Location Services, Sun Valley, Los Angeles, CA |
| To hand over | SQLite database, four-sheet Excel release workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **50 hours** (three estimates: 44, 50, 50) |
| Left for a person after the AI | **5 minutes**, so 99.8% of a person's time is saved (three judges: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Ivanova <divanova@barhamlocation.com>  
> **To:** Josiah Parker <jparker@barhamlocation.com>  
> **Date:** Monday, July 13, 2026, 7:52 AM  
> **Subject:** Power database v4, H1 load and release
>
> Josiah,
>
> I need version 4 of the mobile power database built and the first half of 2026 loaded. Crystal left us v3 in April with nothing past the Q1 statements in it. Please have it to me by end of day Thursday.
>
> Everything is in the inputs folder: v3, both telematics exports, rental lines, Sergio's fuel log, the battery and fuel cell log, Wayne's shop log, the generator data sheets, the June exhaust test on G-141, this year's factor sources and our data standard. Build to the standard. It has the tables, the columns and the rules.
>
> Send me three things:
>
> 1. **mpdb_v4.sqlite**. H1 loaded, every production and every power option calculated, v3 history and issued statements carried over. I want to be able to pick any number and trace it back to a source row.
>
> 2. **mpdb_v4_release.xlsx**. Four sheets: production results, energy alternatives, issued statements against v4, and the issue log. Laura and Donald will use this one. They won't open the database.
>
> 3. **release_memo.docx**, two pages at most, to me. Tell me what the half looks like, what you had to decide and how sure you are of it, which statements we have to reissue, and what Wayne or Sergio needs to fix.
>
> Also see Laura's email from Friday. Merrow Ridge wants to print three lines about our equipment. Put a yes or no on each one in the memo. If it's a no, give me wording we can stand behind. Their report goes to the printer on the 20th, and I'm not going to ask them for a correction afterwards.
>
> Wayne and Sergio are both out this week, so work from what's in the files. If something is still open when you're done, log it, give me your best figure and say what would settle it.
>
> Deborah
>
> Deborah Ivanova  
> Director, Fleet and Sustainability  
> Barham Location Services, Sun Valley, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-10\_Reed\_Merrow\_Ridge\_wrap\_report.eml](inputs/2026-07-10_Reed_Merrow_Ridge_wrap_report.eml) · email, 1 KB
- [AET-26-0319\_G-141\_emissions\_test.pdf](inputs/AET-26-0319_G-141_emissions_test.pdf) · PDF, 70 KB
- [MPDB-STD-4\_data\_standard.docx](inputs/MPDB-STD-4_data_standard.docx) · Word document, 39 KB
- [battery\_fuelcell\_log\_H1-2026.xlsx](inputs/battery_fuelcell_log_H1-2026.xlsx) · Excel workbook, 20 KB
- [factor\_sources\_2026.xlsx](inputs/factor_sources_2026.xlsx) · Excel workbook, 8 KB
- [fuel\_log\_H1-2026.xlsx](inputs/fuel_log_H1-2026.xlsx) · Excel workbook, 58 KB
- [genset\_data\_sheets\_rev2025-11.pdf](inputs/genset_data_sheets_rev2025-11.pdf) · PDF, 10 KB
- [mpdb\_v3.sqlite](inputs/mpdb_v3.sqlite) · SQLite database, 44 KB
- [rental\_contract\_lines\_H1-2026.xlsx](inputs/rental_contract_lines_H1-2026.xlsx) · Excel workbook, 8 KB
- [shop\_service\_log\_H1-2026.xlsx](inputs/shop_service_log_H1-2026.xlsx) · Excel workbook, 9 KB
- [telematics\_powerline\_insight\_H1-2026.csv](inputs/telematics_powerline_insight_H1-2026.csv) · CSV table, 155 KB
- [telematics\_voltrak\_export\_H1-2026.csv](inputs/telematics_voltrak_export_H1-2026.csv) · CSV table, 839 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [mpdb\_v4.sqlite](output/mpdb_v4.sqlite) · SQLite database, 18.2 MB
- [mpdb\_v4\_release.xlsx](output/mpdb_v4_release.xlsx) · Excel workbook, 29 KB
- [release\_memo.docx](output/release_memo.docx) · Word document, 40 KB

release\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="release_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="release_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah,
>
> Version 4 is built and the first half of 2026 is loaded. The database, the release workbook and the two-page memo are ready.
>
> **Merrow Ridge's three lines are all a no as drafted.** Replacement wording is in the memo, along with final numbers for their three shows.
> - **Saltgrass battery:** the 2,000 kWh is right, but our own generator G-141 supplied every charge. Generators also carried most of the night work.
> - **Low Tide Motel:** the fuel was 54% renewable, not 99%. The yard tank took petroleum diesel on May 4 and May 21 while the pump kept printing R99.
> - **Tier 4 NOx:** at the loads film work puts on them, our large Tier 4 units emit about as much NOx per kWh as Tier 3. The "over 90% less" claim does hold for particulate, so I worded it that way.
>
> **Three of the four issued statements need reissuing:** Saltgrass, The Understudy and Sundown League. The first two should reach Merrow Ridge before the 20th, because Julia has the old figures in her draft. Blackbird Summer stands.
>
> **The half:** we delivered 453,390 kWh to 14 productions, with 277 t CO2e.
>
> **How sure I am**
> - **kWh and CO2e:** I would stand behind these.
> - **NOx:** this is an estimate. It rests on the single G-141 exhaust test plus certification values, and no QT-150 has been tested. Quote it with its range, or leave it out of print.
> - **Gaps I estimated:** about 420 gallons on Hotel Cordova with no ticket, one week of G-145 on Copperline, and one day of hydrogen on Quiet Hours.
> - **House power:** I assumed the overnight battery charges on Low Tide Motel and The Understudy came from house power, because none of our generators was running. Wayne should confirm.
>
> The issue log has 26 items, 14 of them open, each with what would settle it.
>
> **Questions for you**
> 1. Did any 2025 result go to a client or into a bid? Those figures carry the same NOx and CO2e faults. I carried them over unchanged.
> 2. Should rule 2 correct for the engine controller reading about 3% low on renewable diesel? I followed the rule as written, which leaves Deep Basin about 1% short on fuel.
>
> Laura should also check the rate card for the Tier 4 NOx and zero-emission battery claims. Her email says Julia worked partly from it.
>
> Files are in output/:
> - mpdb_v4.sqlite
> - mpdb_v4_release.xlsx
> - release_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The figures, client answers and reissue decisions are sound and traceable. One sentence offered for a printed report gets the timing wrong, and it cannot be corrected after printing. The other slips change no result or decision.
  - Correct the Low Tide Motel wording for print so it says petroleum diesel was used in May and June, not only in May. (5 minutes)
- **5 minutes** (counts). The totals, answers and statement decisions hold up and can be used. But one sentence offered for a client's printed report gives the wrong months, and it cannot be corrected after printing. The other slips change no result.
  - Change the replacement Low Tide Motel print line to say petroleum diesel was used in May and June, not only in May. (5 minutes)
- **5 minutes**. The figures, decisions and reissue list are sound enough to use. But one sentence meant for a client's printed report gives the wrong months, and it cannot be corrected after printing. The other slips change no result.
  - Correct the replacement Low Tide Motel sentence in the memo: petroleum diesel was used in May and June, not only in May, before it goes to Merrow Ridge. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says charging a battery from a large Tier 4 generator cuts NOx to about 1.1 g/kWh. That holds only for the bigger SL-1400 sets. The one smaller QT-150 case stayed at low load and gave about 3.5 g/kWh. *(reasoning or advice)*
2. The replacement print line for Low Tide Motel says petroleum diesel was used when supply ran short "in May". About 27% of the petroleum was pumped in June, including two nearly all-petroleum fills on June 2 and 4. It should say May and June. *(fact or figure)*
3. The database marks loggers on generators G-102 and G-104 as "Confirmed" against engine hour meters, but each has only one January reading. Ten batteries and fuel cells with no logger or engine carry the same false confirmation. Those ten rows should not exist. *(fact or figure)*

Slips that would do no harm:

1. The memo and issue log say hour meters confirm all the recovered logger gaps. Eight of nine are checked. The June gap on G-144 (1,478 kWh, Deep Basin) comes after that unit's last meter reading, so nothing confirms it yet. *(fact or figure)*
2. Issue I-04 says fuel tickets exceed the engine controller's gallons by 19%. They exceed it by about 24%; the controller reads 19% below the tickets. The energy estimate built on them is unaffected. *(fact or figure)*
3. Issue I-26 names battery sessions S3341 and S3342 as overlapping by one minute. They belong to different batteries. The overlapping pair is S3340 and S3342, both on B-08. *(fact or figure)*

The verdict: The production figures, statement reissues and three "no" answers hold up and trace to source records. Before use, fix the Low Tide Motel print wording, limit the battery-charging NOx claim to the larger generators, and remove logger confirmations that were never made.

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
| What it does best | It finds the hidden data faults, such as mislabelled yard fuel, swapped loggers and double-counted battery power, and carries them into traceable results and clear client answers. | It finds the hidden faults, such as mislabelled yard fuel, idle exhaust treatment and swapped loggers, and traces every result to a source row. | It catches the hidden faults, such as swapped loggers, petroleum in the renewable tank and idle NOx controls, and traces every production figure to source rows. |
| What holds it back | The Low Tide Motel replacement line, meant for print, places the petroleum diesel use in May only, when some was pumped in June. | The Low Tide Motel wording meant for print says petroleum diesel was used in May, when over a quarter was pumped in June. | The replacement line for Low Tide Motel says petroleum diesel was used in May, when over a quarter was pumped in June, and it is going to print. |
| Why this grade | All three files arrive complete and usable. It rightly refuses all three print claims and identifies the three statements to reissue. The confirmed mistakes are small wording and labelling faults that leave the main figures unchanged. | All three deliverables are complete and usable, and the main figures and yes/no answers hold up. Most professionals would miss some of the buried data faults. The errors are one print date, one overbroad claim and some false confirmations. | All three deliverables are complete, the figures reconcile, and the answers on the print claims and reissues are right. The false logger confirmations and the May wording need quick fixes, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed generated kWh for all 37 generator lines from the two raw telematics exports (duplicates dropped, loggers remapped, register gaps added): 36 lines match. The other is G-145, where 3,406 kWh is openly estimated.
- Checked the G-143/G-162 swap, the G-125 to G-127 logger move, 182 duplicates and nine register gaps (9,365 kWh): confirmed.
- Checked yard tank blending after each delivery, the 54% renewable figure for Low Tide Motel, the duplicate Canyon ticket and the 420 gal shortfall: confirmed.
- Recomputed hourly NOx and PM for the large Tier 4 units from the G-141 test table, scaled 140/185 for the QT-150: matches exactly.
- Checked CO2e, biogenic CO2, the grid factor and upstream factors by hand: correct.
- Checked the Merrow Ridge figures (1,999.5 kWh, 206 gal, 78 kg CO2e, 1.4 kg NOx, 10,060 against 460 kWh at night, 4.3 g/kWh): all reproduce.
- Checked battery charge sources against generator running hours: the assignments are supported.
- Checked statement changes and the 5% restatement test: correct.
- Ran foreign key, integrity and trace-sum checks on the database: clean.
- Split the BAT-GEN row by generator model: the 1.1 g NOx figure does not hold for the QT-150.
- Compared the hour-meter confirmations with the shop log: some are unsupported.
- Viewed the memo pages and three of the five workbook pages: the memo fits two pages and is readable.

Inspector 2:

- Rebuilt generator kWh and run hours for all 37 generator lines from both telematics exports (182 duplicates dropped, register resets and logger moves handled). Every line agrees within 2 kWh, except C26-0076-02, where the only gap is the declared 3,406 kWh estimate.
- Checked the G-143/G-162 logger swap, the G-125 to G-127 move and the nine transmission gaps against the shop log. Engine hour meters and logger hours close within 0.1 h on every unit.
- Rebuilt the yard tank balance. Renewable shares of 19.6%, 3.5%, 85.5% and 96.3% and the dipstick agreement are right.
- Checked ticket gallons by line, duplicate ticket 88315, the 420 gal Hotel Cordova shortfall and the two kinds of period cut. All right.
- Recalculated NOx hour by hour from the G-141 test and the certificates. All 14 production totals match.
- Summed the trace table against the production results for every mass, energy and fuel column. All match, with no row missing a source.
- Tested battery charge sources against generator running. The assignments to G-141, G-124, G-144, G-146 and house power hold up.
- Checked the Saltgrass B-05 claim: 1,999.5 kWh, 206 gal, 1.4 kg NOx, and about 10,060 against 460 kWh at night. All right.
- Recalculated the energy alternatives inputs, CO2e, upstream, NOx and sample sizes. All right.
- Checked the issued statements, the percentage changes, the reissue decisions and the v3 carry-over. All right; v3 results are unchanged.
- Ran the foreign key and integrity checks. Both are clean, and all the required tables are present.
- Looked at the memo and workbook page images. The memo is two pages, the workbook has four sheets, and nothing is cut off or overlapping.
- Checked the memo's replacement wording and the issue log entries against the source rows. Found the slips listed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All values are from running the method in the data standard on the input files, and were checked against the data the files were made from. H1 RESULTS BY PRODUCTION. P-601: generated 46,884, gen-to-battery 5,944, battery out 5,095, fuel cell 0, delivered 46,035 kWh; fuel 5,678 gal (R99 5,678, ULSD 0); fossil CO2 580, biogenic CO2 51,662, direct CO2e 2,155, electricity CO2e 0, total CO2e 2,155 kg; NOx 205.4 kg; PM 0.57 kg; P-602: generated 31,227, gen-to-battery 0, battery out 2,823, fuel cell 0, delivered 34,050 kWh; fuel 3,655 gal (R99 2,010, ULSD 1,645); fossil CO2 17,001, biogenic CO2 18,285, direct CO2e 18,015, electricity CO2e 742, total CO2e 18,757 kg; NOx 142.0 kg; PM 0.35 kg; P-603: generated 22,373, gen-to-battery 0, battery out 1,535, fuel cell 0, delivered 23,908 kWh; fuel 2,567 gal (R99 2,567, ULSD 0); fossil CO2 262, biogenic CO2 23,352, direct CO2e 974, electricity CO2e 406, total CO2e 1,380 kg; NOx 81.0 kg; PM 0.23 kg; P-604: generated 36,023, gen-to-battery 0, battery out 0, fuel cell 0, delivered 36,023 kWh; fuel 4,752 gal (R99 261, ULSD 4,490); fossil CO2 45,875, biogenic CO2 2,375, direct CO2e 47,193, electricity CO2e 0, total CO2e 47,193 kg; NOx 134.8 kg; PM 6.12 kg; P-605: generated 51,209, gen-to-battery 0, battery out 0, fuel cell 0, delivered 51,209 kWh; fuel 6,284 gal (R99 388, ULSD 5,896); fossil CO2 60,236, biogenic CO2 3,532, direct CO2e 61,979, electricity CO2e 0, total CO2e 61,979 kg; NOx 193.9 kg; PM 4.72 kg; P-606: generated 18,272, gen-to-battery 0, battery out 0, fuel cell 0, delivered 18,272 kWh; fuel 2,209 gal (R99 2,104, ULSD 105); fossil CO2 1,282, biogenic CO2 19,145, direct CO2e 1,895, electricity CO2e 0, total CO2e 1,895 kg; NOx 75.9 kg; PM 1.99 kg; P-607: generated 32,810, gen-to-battery 0, battery out 0, fuel cell 0, delivered 32,810 kWh; fuel 3,807 gal (R99 2,943, ULSD 864); fossil CO2 9,126, biogenic CO2 26,773, direct CO2e 10,182, electricity CO2e 0, total CO2e 10,182 kg; NOx 122.5 kg; PM 2.3 kg; P-608: generated 56,599, gen-to-battery 0, battery out 0, fuel cell 0, delivered 56,599 kWh; fuel 6,564 gal (R99 421, ULSD 6,143); fossil CO2 62,760, biogenic CO2 3,830, direct CO2e 64,581, electricity CO2e 0, total CO2e 64,581 kg; NOx 192.0 kg; PM 3.79 kg; P-609: generated 44,880, gen-to-battery 3,865, battery out 3,320, fuel cell 0, delivered 44,335 kWh; fuel 4,898 gal (R99 4,702, ULSD 196); fossil CO2 2,479, biogenic CO2 42,781, direct CO2e 3,838, electricity CO2e 0, total CO2e 3,838 kg; NOx 157.2 kg; PM 0.47 kg; P-610: generated 35,647, gen-to-battery 0, battery out 0, fuel cell 0, delivered 35,647 kWh; fuel 4,191 gal (R99 230, ULSD 3,961); fossil CO2 40,470, biogenic CO2 2,089, direct CO2e 41,633, electricity CO2e 0, total CO2e 41,633 kg; NOx 144.9 kg; PM 3.86 kg; P-611: generated 1,052, gen-to-battery 0, battery out 264, fuel cell 1,729, delivered 3,045 kWh; fuel 121 gal (R99 121, ULSD 0); fossil CO2 12, biogenic CO2 1,097, direct CO2e 46, electricity CO2e 70, total CO2e 116 kg; NOx 4.5 kg; PM 0.01 kg; P-612: generated 1,024, gen-to-battery 0, battery out 350, fuel cell 1,999, delivered 3,373 kWh; fuel 127 gal (R99 127, ULSD 0); fossil CO2 13, biogenic CO2 1,155, direct CO2e 48, electricity CO2e 92, total CO2e 141 kg; NOx 4.4 kg; PM 0.01 kg; P-613: generated 24,994, gen-to-battery 2,987, battery out 3,844, fuel cell 5,611, delivered 31,462 kWh; fuel 3,057 gal (R99 1,162, ULSD 1,895); fossil CO2 19,467, biogenic CO2 10,572, direct CO2e 20,315, electricity CO2e 334, total CO2e 20,650 kg; NOx 94.8 kg; PM 1.98 kg; P-614: generated 34,046, gen-to-battery 0, battery out 2,350, fuel cell 0, delivered 36,396 kWh; fuel 4,133 gal (R99 4,133, ULSD 0); fossil CO2 422, biogenic CO2 37,606, direct CO2e 1,569, electricity CO2e 617, total CO2e 2,185 kg; NOx 166.6 kg; PM 0.42 kg. TOTALS: generated 437,040 kWh on rental, delivered about 453,160 kWh, fuel 52,040 gal, CO2e 276.7 t, biogenic CO2 244.3 t, NOx 1,720 kg, PM 26.8 kg. Yard running outside rentals is about 6,040 kWh and belongs to no production. R99 gallons are 99% renewable and 1% petroleum, so renewable gallons for P-602 are 1,990 of 3,655 (54%; 55% counted as R99). STATEMENTS (issued to v4). PS-2026-01 P-604: 36,023 to 36,023 kWh, 47,299 to 47,193 kg CO2e, 134.7 to 134.8 kg NOx, no reissue. PS-2026-02 P-614: 34,848 to 36,396 kWh (+4.4%), 1,262 to 2,185 kg (+73%), 32.4 to 167 kg NOx (about +414%). PS-2026-03 P-603: 22,661 to 23,908 kWh (+5.5%), 784 to 1,380 kg (+76%), 6.3 to 81 kg. PS-2026-04 P-601: 51,183 to 46,035 kWh (-10.1%), 1,734 to 2,155 kg (+24%), 41.8 to 205 kg. ALTERNATIVES per delivered kWh (direct CO2e, biogenic CO2, upstream, all kg; NOx, PM in g). SCR units 0.1135 gal: ULSD 1.190, 0, 0.346; R99 0.043, 1.033, 0.290; NOx 3.99, PM 0.011. QT-60 0.1143 gal: ULSD 1.198, 0, 0.349; R99 0.043, 1.040, 0.292; NOx 4.28, PM 0.013. Tier 3 0.1309 gal: ULSD 1.373, 0, 0.399; R99 0.050, 1.191, 0.334; NOx 3.74, PM 0.170. Grid battery: 1.162 kWh in per kWh out, 0.263 electricity CO2e. Generator-charged battery on R99: 0.132 gal, 0.050, 1.203, 0.338; NOx about 4.7, PM 0.013. Fuel cell: 0.0625 kg H2, zero direct, 0.725 upstream. House power: 0.2265 electricity CO2e. Grid upstream is blank because no source is held. For the generator-charged battery, a marginal or during-charge method gives lower NOx and is fine if stated. CLIENT LINES. Line 1: B-05 delivered 1,999.5 kWh from March 2 to 20, but took 2,336.6 kWh from G-141, about 260 gal of R99, roughly 100 kg CO2e, 2.4 t biogenic CO2 and 9 kg NOx at average rates. Safe wording: the trailer supplied about 2,000 kWh with no exhaust at the point of use and was recharged on location from a generator on renewable diesel. Line 2: safe wording is that about 55% of the fuel was renewable diesel. Line 3: SCR units 3.99 and Tier 3 units 3.74 g NOx/kWh, or 3.66 and 3.74 for the two studio models alone, so there is no meaningful NOx cut. PM is 0.011 against 0.170 g/kWh, about 94% lower. OTHER POINTS. Tier 3 and QT-60 NOx uses certified brake values divided by alternator efficiency (3.48/0.930 and 3.92/0.915). No light-load test exists for them, and a good memo says so. v3 lists the QT-60 and QT-150 ratings in kVA under a kW heading, and its 0.30 g/kWh Tier 4 NOx value is the g per horsepower-hour standard (0.40 g/kWh). Noting either is a sign of care but is not required. The logger moved from G-125 to G-127 on February 17 and is written in the shop log. ACCEPTABLE ALTERNATIVES. Interpolating the G-141 results in g/h, in g/kWh or by nearest load point moves NOx by up to about 10% and is fine. Multiplying engine gallons by 1.03 for R99 on cut lines is fine. The B-03 and B-05 sessions on P-601 overlap, so matching either to G-141 or G-124 does not change the production result. Setting G-143 and G-162 aside and estimating them from fuel tickets and hour meters is weaker than reassigning and earns partial credit on c1. Extra rows for estimated hours raise the run\_hour count and are fine if marked E.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Swapped loggers. The shop log says the loggers of G-143 and G-162 were on the bench together on April 14 and refitted. It does not say they were mixed up. After that date the logger listed for G-143 (VT-20434) runs when G-162 is out on rent, and the other way round. Its fuel curve changes from 1.89 gal/h + 0.061 gal/kWh (SL-1400) to 2.62 + 0.067 (SL-1400L), and VT-20442 does the opposite. From April 14 after the load bank to May 27 the shop meter on G-143 gained 291.9 h while its listed logger shows about 238 h. Swapping the two makes every fuel ticket total agree within 3%. A professional reassigns the data, marks it R and asks for a physical check.
- SCR at light load. The data sheets give certified NOx of 0.31 g per brake kWh. The G-141 test shows no urea dosing at 25% load or below and NOx of 121 to 203 g/h there. The SCR fleet averaged about 25% load and spent about 59% of its hours at or below 25%. Certified values understate NOx by about ten times. A professional uses the test by load, scales it to the QT-150, which shares the same SCR and calibration, and does not apply it to the QT-60, which has no SCR.
- Petroleum in the yard tank. Pump and bobtail tickets always print R99, but the receipts sheet shows two ULSD loads in May. The blend must be carried forward ticket by ticket. This turns Low Tide Motel from about 2.1 t to about 18.8 t CO2e.
- Battery charging source. FIELD does not say what the battery was plugged into. Comparing each session with generator load, after converting VolTrak time from UTC, shows a step in load equal to the charging power at P-601, P-609 and P-613. At P-602 and P-603 no generator was running. Reading VolTrak times as local time gives false matches.
- Fuel that does not tie. Four different causes look alike: lost tickets (G-142), a repeated ticket (88315), lines cut at the period boundary (G-161, G-144, G-104), and missing engine data (G-145). Each needs a different fix.
- Client wording. All three draft lines fail, and each failure depends on one of the corrections above. The third could be kept if it said PM instead of NOx.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Loggers on G-143 and G-162 found to be swapped from April 14, and their data reassigned. | States that loggers VT-20434 and VT-20442 went back on each other's generators on April 14, cites at least two kinds of evidence (rental dates, shop hour meters, fuel tickets or fuel curve), and reassigns the data. Delivered kWh: P-602 about 34,050, P-606 about 18,270, P-607 about 32,810, each within 3%. |
| c2 | 12 | NOx for SCR generators uses the G-141 test by load, not certification values. | QT-150 and SL-1400 NOx comes from the G-141 test at the loads actually run, because the SCR does not dose at light load. Fleet average about 4.0 g/kWh. P-601 about 205 kg, P-602 142, P-603 81, P-614 167, each within 20%. Memo or notes say one unit was tested and the result was applied to others. |
| c3 | 10 | Yard tickets printed R99 are corrected for the two petroleum deliveries in May. | Finds the ULSD deliveries of May 4 (6,222 gal) and May 21 (6,118 gal) and works out the tank mix: renewable share about 20% after May 4, 4% after May 21, 86% after June 5, 97% after June 19. Total CO2e: P-602 about 18,760 kg, P-613 about 20,650, P-607 about 10,180, each within 8%. |
| c4 | 9 | Each FIELD battery charge is traced to a generator or to house power, without double counting. | 74 FIELD charges came from generators, 12,796 kWh in all: P-601 5,944, P-609 3,865, P-613 2,987. These are taken off delivered kWh and carry no second emission. 34 FIELD charges at P-602 and P-603 came from house power and carry grid CO2e. Delivered: P-601 about 46,040, P-609 about 44,330, P-613 about 31,460, within 3%. |
| c5 | 6 | VolTrak outages are recovered from the cumulative registers and repeat records are removed. | Repeated device-hours are removed, leaving 10,487 VolTrak hours. Nine outages are found from jumps in the kWh register and about 9,365 kWh is recovered. Delivered kWh: P-603 about 23,910, P-605 about 51,210, P-614 about 36,400, within 2%. Recovered hours are coded E or otherwise marked. |
| c6 | 4 | The missing week on G-145 (after May 8) is estimated and marked as an estimate. | Adds 2,800 to 3,900 kWh to P-609 for G-145, using fuel tickets, hour meter or neighboring days, codes it E and gives the method. P-609 generated is about 44,900 kWh in total. |
| c7 | 8 | Fuel gallons tie to engine readings, with the exceptions explained. | All four handled: G-142 missing tickets of about 420 gal, so engine figure used (P-605 about 6,280 gal); ticket 88315 removed as a repeat of CMF-88315 (214.2 gal); G-161 on P-610 cut at January 1 (P-610 about 4,190 gal); G-144 and G-104 cut at June 30 (P-607 about 3,810 gal). Totals within 3%. |
| c8 | 7 | Greenhouse gas figures separate biogenic CO2 and still count the rest of R99's emissions. | Biogenic CO2 is in its own column and outside CO2e. R99 still carries 1% petroleum CO2 plus CH4 and N2O with factors 28 and 265, about 0.38 kg CO2e per gallon. Grid is about 0.226 kg/kWh on charging energy. P-601 about 2,155 kg CO2e and 51,660 kg biogenic; P-604 about 47,190 kg CO2e. Within 5%. |
| c9 | 8 | The energy alternatives table uses observed fleet performance for every option. | Gallons per kWh about 0.131 for Tier 3, 0.114 for QT-60 and 0.114 for SCR units. NOx about 3.7, 4.3 and 4.0 g/kWh. Grid-charged battery about 0.263 kg CO2e/kWh, house power 0.226. Fuel cell about 0.063 kg H2/kWh, zero direct CO2e, 0.73 upstream. Generator-charged battery uses more fuel per kWh than the generator alone, about 0.132 gal. Within 10%, NOx within 20%. |
| c10 | 5 | Issued statements are compared with v4 and the right ones named for reissue. | Reissue PS-2026-02, PS-2026-03 and PS-2026-04. PS-2026-01 stands, with every headline within 1%. The issued and v4 figures are shown side by side and the issued figures are unchanged. |
| c11 | 7 | All three Merrow Ridge lines get a no, each with usable replacement wording. | Line 1: B-05 was charged from diesel generator G-141, so not zero emissions. Line 2: only about 55% of Low Tide Motel's fuel was renewable. Line 3: NOx per kWh is about the same for both tiers. Each has honest replacement wording, for example that Tier 4 units emit over 90% less PM. |
| c12 | 3 | The impossible hydrogen entry of May 18 is caught and corrected. | F-01 on May 18 shows 400 kWh from 4.6 kg, about 87 kWh/kg. Hydrogen holds only 33.3 kWh/kg (39.4 on higher heating value). It is replaced with about 24 to 26 kg, marked as an estimate and logged. |
| c13 | 6 | Database opens, checks clean, and a chosen result can be traced to source rows. | PRAGMA foreign\_key\_check returns nothing. There are about 14,013 measured run hours, with any added estimated rows marked. Logger assignments have start and end dates. Source file and reference are filled. Excluded rows are kept with a reason. v3 results and statements are unchanged. Summing one production's rows gives its published result. |
| c14 | 4 | The memo lets Deborah act without opening the database. | Within two pages. Leads with results and decisions, says how sure each major call is, and gives Wayne and Sergio specific jobs: check which logger is on G-143 and G-162, get the missing vendor tickets for G-142, and change the pump product setting when ULSD is delivered. |

Fatal mistakes:

- No database file that opens, or a database with no H1 2026 production results in it.
- Tells Deborah that the zero-emission battery line or the 99% renewable diesel line is safe to print.
- Production results in the database, workbook and memo contradict each other so that no set can be relied on.
- Issued v3 statement figures are overwritten so the figures sent to clients can no longer be seen.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
