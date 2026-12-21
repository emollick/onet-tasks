# Update the galvanizing plant inventory database

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16894 of [Industrial Ecologists](../../../jobs/19-science/19-2041.03-industrial-ecologists/README.md)

> **O\*NET task:** Build and maintain databases of information about energy alternatives, pollutants, natural environments, industrial processes, and other information related to ecological change.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/19-science/19-2041.03-industrial-ecologists/16894-everyday-load-second-quarter-returns-into-yard/README.md).

| What was asked | Load six galvanizing plants' 2025 energy, materials, waste and emissions data into a trade association's life cycle inventory database, check it, and issue the new release. |
|:---|:---|
| Employer (invented) | Gulf States Galvanizers Council, Houston, TX |
| To hand over | Excel workbook (updated database, v2026.1) |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gloria Burke <gburke@gsgcouncil.org>  
> **To:** Mei White <mwhite@gsgcouncil.org>  
> **Date:** Monday, April 13, 2026, 9:12 AM  
> **Subject:** 2025 plant data into the LCI database
>
> Hi Mei,
>
> Hope the weekend was good. All six returns for 2025 are finally in, so it's time for the yearly update. Can you load them and get me v2026.1 of the database by end of day Friday? The EPD modelers pick up the new averages the Monday after.
>
> Everything's in the folder: last year's release (v2025.1), the data manual, and the returns. Four came on the Excel form, Port Allen sent the PDF, and Brenham came as an email through Joe, same as always.
>
> A few things I noticed when I skimmed them:
>
> - Coastal Bend is new, so they need setting up from scratch. They have a couple of things we've never had a line for.
> - Richard at Buffalo Bayou finally ran down that 2024 dross question. It's in his notes, so please fix 2024 while you're in there.
> - Port Allen's water meter was out most of the year. Do the usual.
>
> Run the normal checks on the new year. If something looks off and the return doesn't explain it, don't sit on the release. Put the question in the QA log, worded so I can paste it straight into an email, and I'll chase the plants next week.
>
> All I need back is the one Excel workbook, with every table brought up to date and the formulas still live, same layout as last year. No write-up needed, the logs will tell me what I need to know.
>
> Thanks!  
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GSGC\_LCI\_DB\_v2025.1.xlsx](inputs/GSGC_LCI_DB_v2025.1.xlsx) · Excel workbook, 136 KB
- [GSGC\_LCI\_Data\_Manual\_rev5.docx](inputs/GSGC_LCI_Data_Manual_rev5.docx) · Word document, 39 KB
- [LCI-2\_2025\_P01\_Buffalo\_Bayou.xlsx](inputs/LCI-2_2025_P01_Buffalo_Bayou.xlsx) · Excel workbook, 10 KB
- [LCI-2\_2025\_P02\_Calcasieu.xlsx](inputs/LCI-2_2025_P02_Calcasieu.xlsx) · Excel workbook, 10 KB
- [LCI-2\_2025\_P03\_Brenham.eml](inputs/LCI-2_2025_P03_Brenham.eml) · email, 2 KB
- [LCI-2\_2025\_P05\_Mobile\_River.xlsx](inputs/LCI-2_2025_P05_Mobile_River.xlsx) · Excel workbook, 10 KB
- [LCI-2\_2025\_P06\_Port\_Allen.pdf](inputs/LCI-2_2025_P06_Port_Allen.pdf) · PDF, 7 KB
- [LCI-2\_2025\_P07\_Coastal\_Bend.xlsx](inputs/LCI-2_2025_P07_Coastal_Bend.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GSGC\_LCI\_DB\_v2026.1.xlsx](output/GSGC_LCI_DB_v2026.1.xlsx) · Excel workbook, 178 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders did not see it.

> Hi Gloria,
>
> v2026.1 is ready, with all six 2025 returns loaded. The layout and formulas carry over from last year, and the new-year results match a separate recalculation from the returns.
>
> **Two questions to send to the plants.** Both are in QA_Log, worded to paste. The values are loaded as reported, so they are in the averages the EPD modelers will pick up.
>
> | Plant | What looks off | 2025 average now | If the plant were at its 2024 rate |
> |---|---|---|---|
> | Mobile River (Q-2025-04) | Grid electricity is up 34% per 1,000 kg, with a jump in June that never comes back down | 49.9 kWh | 46.9 kWh |
> | Port Allen (Q-2025-06) | Skimmings are about half of 2024 | 7.87 kg | 8.51 kg |
>
> Port Allen's zinc balance also fails, at 92.8%. It looks like the same cause, so it is logged as Q-2025-07 and Q-2025-06 covers it.
>
> **The things you noticed**
> - **Buffalo Bayou:** 2024 dross is corrected to 540,780 lb. The 2024 dross average drops from 8.415 to 7.163 kg per 1,000 kg, and both old QA rows are closed. Anyone using the 2024 dross average needs the new number.
> - **Port Allen water:** filled at the 2024 rate, which gives 630.5 thousand gallons, coded as an estimate.
> - **Coastal Bend:** set up as P07, with new lines for secondary zinc ingot and on-site solar. Its low grid electricity is explained by the solar.
>
> The other flags were explained in the returns and are closed: acid use and spent acid at Calcasieu, and gas at Brenham. Brenham's new furnace also moves it to the low-NOx code for 2025.
>
> **Before Averages goes out:** Coastal Bend is the only plant using the two new lines, so their minimum and maximum columns show its own figures. The same is already true of Mobile River for sulfuric acid and well water, and in 2025 for Prime Western zinc too.
>
> **Dates I assumed:** release, load and QA dates are all Friday, April 17, 2026. Received dates are the dates on the forms, and for Brenham the day Joe forwarded the email. Please correct any that differ.
>
> Files are in /work/output:
> - GSGC_LCI_DB_v2026.1.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All six plants' figures are loaded correctly, the 2024 error is fixed, and the formulas work and recalculate cleanly. Every unusual figure is logged, with clear questions ready to send to the plants.
- **Nothing** (counts). All six plants' figures match their returns, averages recompute correctly with live formulas, and the 2024 dross error is fixed properly. Every unusual figure is logged, and the open questions are ready to paste into emails.
- **Nothing**. All six plants' figures are loaded and converted correctly, the 2024 error is fixed, the missing water figure is filled by the rules, formulas still work, and open questions are ready to paste into emails.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The updated database is ready to release: all six plants' 2025 figures match their returns, the 2024 dross error is properly corrected, and the formulas are live. Every unusual figure is logged, with clear questions ready to send. No mistakes were found.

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
| What it does best | Every return is loaded correctly with live formulas, and every out-of-range figure is caught, explained or turned into a ready-to-send question. | All six plant returns are loaded correctly with live formulas, and every check that should have flagged did, with specific questions ready to send. | All six returns are loaded correctly with live formulas, and every check flag the manual requires is caught, explained or turned into a ready-to-send question. |
| What holds it back | The one gap-filled water figure is typed in as a rounded number instead of being calculated by a live formula. | The second Port Allen flag only points to another log row, so one open item has no question of its own to paste. | The question on Port Allen's skimmings leaves out the failed zinc balance, which sits in a separate log row that only points back to it. |
| Why this grade | My recheck of the plant figures, conversions and flags found no errors. The new plant, the 2024 correction and the missing water reading follow the manual, and the plant questions can be pasted straight into emails. | The database is ready to release. Unit traps, the new plant, the 2024 correction and the missing water figure all follow the manual, and the open questions are clear. Most professionals would slip on at least one of these. | I reran the year-on-year checks and found exactly the flags it logged. The 2024 correction, missing water figure, new plant, solar and recycled zinc all follow the manual. Most professionals would slip on at least one. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Extracted every line of the four Excel returns by code and compared it with the 2025 Activity rows, including zinc stock adjustment and monthly totals: no differences
- Read the Port Allen PDF and Brenham email values against Activity: all match, including white weight of 14,440.7 tons, the default spent acid density, and the E/C/M quality codes
- Checked the new UnitConv rows (HCl 20 Be at 9.67 lb/gal and 31.45%, P05 gas at 1,037 Btu/cf) against the manual and the return: correct
- Re-ran C1, C2 and C3 for all six plants, including the first-return test for P07 and the zinc and water totals: the same eight flags as the QA\_Log, with matching percentages
- Rebuilt the P06 water gap-fill: 617.2 x 19,191/18,786 = 630.5 thousand gal = 2,386.7 m3, as loaded
- Checked the P01 2024 dross correction: R0291 superseded, R0578 added as Rev 2, average 8.415 to 7.163, closure 99.1%, +6.4% on 2023; all confirmed
- Recomputed all 771 Inventory rows from Activity, EmisFactors and burner codes (P03 and P07 as LNB): all agree
- Checked that every flow, including I-15 and I-16, is in Inventory for each 2025 plant and in Averages for 2025: complete
- Compared old rows with v2025.1: only the intended cells changed
- Checked formula patterns down each column and recalculated in LibreOffice: formulas are live and consistent, with no errors
- Checked the figures quoted in the open questions (P05 monthly electricity steps, P06 skimmings, 98.7% closure): correct
- Read README, Plants, PlantYear, Flows and Change\_Log against the manual's release rules: up to date

Inspector 2:

- Compared every 2025 Activity value, unit and conversion with the four Excel forms (by code), the Port Allen PDF and the Brenham email: all match, including the monthly electricity and gas sums and zinc as opening stock plus purchases less closing stock
- Checked the special conversions: P05 gas at 1,037 Btu/cf, P07 HCl 20 Be at 9.67 lb/gal and 31.45%, P02 dry bead caustic, P02 skimmings in short tons, default spent acid density for P03, P06 and P07, and P03 white weight of 14,440.7 tons: all correct
- Checked DQ codes: E for the P02 tie wire, P03 scrap and P06 water, C for factor-based lines, M elsewhere: in line with the manual and last year's practice
- Recalculated the whole workbook in LibreOffice: no errors, and all stored values match the recalculated ones
- Checked formula patterns down every formula column in PlantYear, Activity, Inventory, Averages and Zn\_Balance: consistent and live in all rows
- Compared with v2025.1 cell by cell: only the expected cells changed in existing rows (README, P03 note, R0291 status, Q-2024-01 and Q-2024-02)
- Checked completeness: 210 new Inventory rows (6 plants x 35 flows), 35 new Averages rows, 6 new Zn\_Balance rows, and Rec\_ID, Conv\_ID, QA\_ID and flow numbers carried on without duplicates
- Re-ran C1, C2 and C3 independently, including the first-return range test for P07 with zinc and water totals: exactly the eight flags logged, with the same percentages
- Checked the P01 2024 dross correction: 886,960 to 540,780 lb, 2024 average 8.415 to 7.163, maximum 11.618 to 8.407, closure 99.1%, +6.4% on 2023: all reproduce
- Checked the P06 water gap-fill: 0.1371 m3 per 1,000 kg times 2025 production gives 2,386.7 m3: correct
- Checked figures quoted in the open QA questions (P05 electricity step from about 94,000 to 147,000 kWh, P06 skimmings 166,320 against 336,040 lb, closure 98.7% at the 2024 rate): all correct
- Checked burner codes and NOx: P03 is LNB for 2025 only, P05 and P07 LNB, the others STD, and Inventory A-04 follows them
- Checked Plants, README, Change\_Log, filters, freeze panes, number formats and the page images: up to date and readable, same layout as last year

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Production-weighted 2025 averages per 1,000 kg galvanized steel (sum of plant totals over sum of white weight, six plants): grid electricity 49.92 kWh; natural gas 1,928.9 MJ HHV; HCl (100%) 7.994 kg; zinc SHG 52.72 kg, PW 9.87 kg, secondary 1.439 kg; dross 7.090 kg; ash 7.868 kg; spent acid 34.96 kg; municipal water 0.1059 m3; fossil CO2 103.03 kg; NOx 0.0639 kg.
   - The work **agrees**
2. 2024 correction: P01 dross goes from 886,960 lb to 540,780 lb. The old Activity row becomes status S and a Rev 2 row is added. The 2024 average dross falls from 8.415 to 7.163 kg per 1,000 kg, P01's 2024 zinc closure goes from 105.9% to 99.1%, and Q-2024-01 and Q-2024-02 are closed.
   - The work **agrees**
3. 2025 zinc closures: P01 98.7%, P02 101.3%, P03 97.6%, P05 99.4%, P06 92.8% (flag), P07 102.1%. Zinc in is opening stock plus purchases less closing stock, times zinc content. P07 includes 397,750 lb of secondary ingot at 98.2% Zn.
   - The work **agrees**
4. 2025 change flags over 20%: P02 HCl +30.4% and spent acid +22.0% (explained by the tank relining, closed); P03 gas -25.6% (new furnace, closed); P05 grid electricity +34.1% (unexplained, monthly bills step up from June, open); P06 ash -51.6% (unexplained, open, probably the same cause as its low zinc closure); P07 grid electricity 29.92 kWh against a 2024 low of 41.64 (explained by on-site solar, closed).
   - The work **agrees**
5. P06 municipal water is gap-filled: 2024 rate 0.13709 m3 per 1,000 kg times 17,409.8 t of 2025 production gives about 2,387 m3 (about 630.5 thousand gallons), coded E, with a closed log row.
   - The work **agrees**
6. New reference rows: plant P07 (ERCT grid, low-NOx burners), flows I-15 secondary zinc (Zn content 0.982) and I-16 on-site solar electricity (268,340 kWh), conversions for P05 2025 gas at 1,037 Btu/cf (1,094.09 MJ/Mcf) and 20 Be HCl (9.67 lb/gal x 31.45% = 1.3795 kg/gal).
   - The work **agrees**
7. P03 burner code changes from STD to LNB for 2025, so its NOx is 0.0381 kg per 1,000 kg, half of what the old code would give. P03 white weight is 13,740 x 1.051 = 14,440.7 short tons.
   - The work **agrees**
8. Row counts if all rules are followed: Activity 578 rows (425 + 1 correction + 152 for 2025), Inventory 771 (561 + 6 plants x 35 flows), Averages 134 (99 + 35), Zn\_Balance 23.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
