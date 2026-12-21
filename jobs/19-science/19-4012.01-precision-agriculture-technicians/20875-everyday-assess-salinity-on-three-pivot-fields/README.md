# Assess salinity on three pivot fields

[All jobs](../../../README.md) › [Science](../../README.md) › [Precision Agriculture Technicians](../README.md) › everyday assignment for O\*NET task 20875

> **O\*NET task:** Analyze geospatial data to determine agricultural implications of factors such as soil quality, terrain, field productivity, fertilizers, or weather conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an EM38 soil survey and lab results into a report telling the farm manager whether salt allows each planned 2027 crop, and what each field needs. |
|:---|:---|
| Employer (invented) | Angel Peak Growers, Inc., Bloomfield, NM |
| To hand over | Salinity survey report (Word or PDF, with ECe maps) and supporting Excel workbook |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **35 minutes**, so 97.6% of a person's time is saved (three judges: 30 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Oscar Richardson, Precision Agriculture, Bloomfield  
> **From:** Ruth Tanaka  
> **Date:** Monday, September 14, 2026  
> **Subject:** Kutz Unit salinity survey: handover
>
> Dear Oscar,
>
> My transfer to the Cortez office takes effect on Wednesday, and I am leaving the Kutz Unit salinity survey in your care. The field work is finished and the laboratory results are in. The analysis has not been started.
>
> In August I surveyed three pivots with the EM38, and Nicholas Crabtree took the soil samples. Hector Young has these fields down for the following crops in 2027:
>
> - K-07: potatoes
> - K-12: pinto beans
> - K-15: a new stand of alfalfa
>
> Mr. Young needs to know, for each field, whether salinity allows the planned crop to stand. Where it does not, he needs to know which of his listed alternates would do, and what the field requires before the planned crop could be grown there. He will settle the plan at the meeting on Thursday, September 24, and has asked for our report by Tuesday, September 22.
>
> Please prepare:
>
> 1. The salinity survey report, as a Word document or PDF, addressed to Mr. Young with copies to Jacqueline Castro (Agronomy) and Clyde Turner (Irrigation). One report covers all three fields.
> 2. The supporting workbook, in Excel.
>
> Our standard AG-14 sets out the method, the ratings and the contents of both. The folder also holds the survey file, the sample locations, the laboratory report, the field boundaries, the soil map units, my field notes, and the draft crop plan with Mr. Turner's water figures. My notes record the readings that should be taken out before you begin.
>
> Thank you for taking this on.
>
> Respectfully,
>
> Ruth Tanaka  
> Precision Agriculture Technician  
> Angel Peak Growers, Inc.  
> ruth.tanaka@angelpeakgrowers.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AG-14\_Salinity\_Survey\_Standard\_Rev3.pdf](inputs/AG-14_Salinity_Survey_Standard_Rev3.pdf) · PDF, 57 KB
- [EM38\_survey\_KutzUnit\_Aug2026.csv](inputs/EM38_survey_KutzUnit_Aug2026.csv) · CSV table, 730 KB
- [KutzUnit\_2027\_crop\_plan\_draft2.xlsx](inputs/KutzUnit_2027_crop_plan_draft2.xlsx) · Excel workbook, 9 KB
- [KutzUnit\_field\_boundaries.geojson](inputs/KutzUnit_field_boundaries.geojson) · map data, 15 KB
- [KutzUnit\_soil\_map\_units.geojson](inputs/KutzUnit_soil_map_units.geojson) · map data, 8 KB
- [Lab\_report\_SJ26-0847.xlsx](inputs/Lab_report_SJ26-0847.xlsx) · Excel workbook, 15 KB
- [Survey\_field\_notes\_KutzUnit\_Aug2026.docx](inputs/Survey_field_notes_KutzUnit_Aug2026.docx) · Word document, 38 KB
- [soil\_sample\_sites\_GPS.csv](inputs/soil_sample_sites_GPS.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KutzUnit\_Salinity\_Survey\_Report\_2026.docx](output/KutzUnit_Salinity_Survey_Report_2026.docx) · Word document, 403 KB
- [KutzUnit\_Salinity\_Workbook\_2026.xlsx](output/KutzUnit_Salinity_Workbook_2026.xlsx) · Excel workbook, 1.4 MB

KutzUnit\_Salinity\_Survey\_Report\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KutzUnit_Salinity_Survey_Report_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KutzUnit_Salinity_Survey_Report_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ruth,
>
> The Kutz Unit salinity report (Word, six pages) and its supporting workbook are finished. The report is addressed to Mr. Young, with copies to Ms. Castro and Mr. Turner.
>
> | Field | Planned crop | Expected yield, % of goal | Rating | Action |
> |---|---|---|---|---|
> | K-07 | Potatoes | 99.6% | Suited | Keep in the plan. |
> | K-12 | Pinto beans | 66% | Not suited | Plant winter wheat instead, which shows no salinity loss. |
> | K-15 | New alfalfa | 89% | Suited with conditions | Seed only the 63 acres northwest of a stake line. Leave out the 26 acres along the southeast rim. |
>
> - **K-12:** Beans need about 15.8 in. of gross leaching water first. At most 6.1 in. can be delivered before May 25. The wheat planting window closes October 10, so this cannot wait past the September 24 meeting.
> - **K-15:** The southeast 26 acres cause 99% of the loss. The water table there is at 3.2 ft, sodium is high, and there is no drain outlet. The report advises against leaching that ground until it has one.
>
> **Judgment calls to check**
> - **K-15 rating:** The 89% average falls in the "suited with conditions" band, and I made leaving out the southeast corner the main condition. I drew the stake line myself along the 2.0 dS/m contour; its coordinates are in the report.
> - **K-15 grain yields:** The AG-14 table gives wheat 87% in that corner, but your notes say this year's wheat was thin to bare there. The report says not to count on grain from it.
> - **K-12 in 2028:** Beans might return in 2028, but only if sampling in fall 2027 shows the salts have come down enough.
> - **Barley:** The crop plan gives no water use or planting window for it, so I could not work out its water needs.
>
> **Readings removed:** I took out the readings your notes list, plus those AG-14 excludes: outside the boundary or within 50 ft of the pivot point. That left 9,401 of 9,965.
>
> **Before it goes out:** The report is dated September 22 and shows Oscar Richardson as the sender. It also proposes follow-up work for Mr. Turner and Ms. Castro, which they have not yet seen.
>
> Files are in output/:
> - KutzUnit_Salinity_Survey_Report_2026.docx
> - KutzUnit_Salinity_Workbook_2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 1 |
| Without it | 20 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Each field gets a clear, well-supported answer, with alternates, maps and what must happen first, following the company standard. The two loose water remarks on K-15 change no rating or action, and the season total is right.
- **Nothing** (the middle answer). Each field gets a clear, well-supported answer, and the figures follow the company standard. The two wording slips about K-15 water change no rating, planting decision or water total, and the workbook shows the correct volumes.
- **Nothing**. Each field gets a clear, well-supported answer, with the maps, acreages and calculations the company standard asks for. The two loose remarks about K-15 water change no crop decision, and the season water figure is right.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite K-15 condition 3 to say seeding 63 acres uses about 277 of 402 acre-feet, leaving about 125, and add that calculation to the water table and workbook.
- **20 minutes** (counts). Rewrite the K-15 water condition to say seeding 63 acres needs about 277 of 402 acre-feet, leaving roughly 125, and add that sum to the water table and workbook.
- **20 minutes**. Rewrite the K-15 water condition to say seeding 63 acres uses about 277 of 402 acre-feet, leaving about 125, and add that sum to the water table and workbook.

**Confirmed mistakes**

Mistakes that matter:

1. For K-15 the report says the water allotment leaves "little to spare". That is true only if all 89 acres are alfalfa. Under its own advice to seed 63 acres, about 125 of 402 acre-feet are left over, and it never says so. *(reasoning or advice)*

Slips that would do no harm:

1. The report says to give K-15 alfalfa "12% extra" for leaching. The 12% is a share of all water applied; the extra over crop use is about 14%. The 52.4 inch season total printed beside it is correct. *(wording)*

The verdict: The ratings, acreages, yields and leaching figures for all three fields are sound, and the advice is clear enough to act on. The main flaw is on K-15, where the report makes water sound tight although its recommended split leaves about 30% unused.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives a clear, correct decision for each field up front, and recognises that K-15's salty corner needs a drain before any leaching. | It gives a clear, correct answer for each field and recognises that K-15's salty corner needs a drain before any leaching. | It gives a clear, correct verdict and action for each field, and explains why one K-15 corner must be drained before anyone tries leaching it. |
| What holds it back | It says K-15 water is tight, when seeding only 63 acres leaves about 125 acre-feet spare that the manager should know about. | It says K-15 water is tight, when seeding only the recommended 63 acres leaves about 125 acre-feet unused, and never tells the manager. | It calls K-15 water tight without saying that seeding only 63 acres leaves about 125 acre-feet of the allotment unused. |
| Why this grade | The manager can settle all three fields from page one, with sound maps, traceable calculations and practical advice. The K-15 water remark is misleading but errs on the cautious side and changes no rating or recommendation. | The farm manager can settle all three fields from page one, backed by clear maps and a traceable workbook. The water remark on K-15 is misleading but errs on the cautious side and changes no crop decision. | The farm manager can settle all three fields from page one, backed by sound maps, calculations and a traceable workbook. The missed K-15 water surplus errs on the cautious side and changes no crop decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The ratings, maps and yields are sound and answer the farm manager's questions. But the main replacement crop is recommended without saying the canal cannot deliver its full water need before harvest, which matters to Thursday's decision.
  - Warn that spring water limits leave K-12 wheat short of its stated need, and correct the leftover leaching water and 2028 bean outlook in the report and workbook. (30 minutes)
- **35 minutes** (counts). The maps, ratings and K-07 and K-15 advice are sound. But the farm manager would commit K-12 to wheat without being told that the spring water limit leaves the crop well short of its stated need.
  - Warn that the spring water limit leaves K-12 wheat short before harvest, recheck wheat against the other crops, and correct the leftover leaching water in the report and workbook. (35 minutes)
- **35 minutes**. The ratings, maps and field advice are sound and follow the company standard. But the main recommendation for one field, wheat, omits a known spring water limit the farm manager needs before deciding.
  - Warn that the 2-inch spring water limit could leave the recommended K-12 wheat short of water before harvest, and correct the leftover-water and bean-return figures that depend on it. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report recommends winter wheat on K-12 needing 26.3 in. of water, but never warns that the district's 2 in. limit before May 25 applies. Only about 19 in. can be delivered by mid-July harvest, so the 9.7 in. "left over" for leaching is also unsound. *(reasoning or advice)*

Slips that would do no harm:

1. The K-15 conditions say to give alfalfa "12% extra for leaching". The 12% is a share of all water applied; the extra over crop use is about 14%. The 52.4 in. season total beside it is correct. *(wording)*

The verdict: The field ratings, maps, yields and leaching figures are sound, and the K-15 drainage advice is right. The main fault is recommending winter wheat on K-12 without warning that spring water limits would leave it well short of the irrigation stated.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It isolates the salty, waterlogged corner of K-15 with a staked line and coordinates, and explains why leaching must wait for a drain. | It gives a correct rating and clear action for each field, and isolates K-15's salty corner with stake coordinates and a drain-before-leaching warning. | It isolates K-15's salty southeast corner, explains the rising water table, and rightly says not to leach there until a drain exists. |
| What holds it back | It recommends winter wheat on K-12 without warning that the spring water limit leaves the crop well short of its stated need. | It recommends wheat on K-12 without warning that the spring water limit leaves the crop short, so its leftover leaching water is overstated. | It recommends winter wheat on K-12 without warning that the district's spring water limit leaves the crop well short of its stated need. |
| Why this grade | All three field ratings are sound, the farm manager gets clear decisions up front, and a traceable workbook backs them. The missed spring water limit on wheat is real, but does not overturn the salinity findings. | All three field ratings are right, the maps and workbook are thorough, and the farm manager can decide from page one. The missed spring water limit on wheat matters, but it does not overturn the crop choice. | All three field ratings are sound and traceable, with clear maps and actions the farm manager can use. The missed spring water limit on wheat needs raising at the meeting, but most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cleaned the 9,965 survey readings from scratch: removal counts by reason and kept readings (3,456 / 3,331 / 2,614) match exactly.
- Refitted the calibrations (five nearest readings, 1.0 m channel, 25 °C factor): intercepts, slopes and R² of 0.958 / 0.971 / 0.982 match.
- Re-gridded the fields by a different interpolation method: class acres agree within about 1 acre, mean ECe within 0.01, and every crop yield within 0.1 point.
- Recomputed ratings, K-15 split results, the 99% loss share, acres above threshold and bean acres at 85%: all agree.
- Recomputed leaching requirements, reclamation depths, seasonal gross water, allotments, the shortfall and the May 25 to June 10 pivot run: arithmetic is right.
- Compared all 152 laboratory rows in the workbook with the lab report: no differences. Duplicates are within 7% and the SAR list is complete.
- Checked the grid coordinates, stake line end points, site and well sides of the line, the Turley soil edge and the gas line acres: all hold.
- Viewed the report pages and maps: readable, match the tables, and rating colors are correct.
- Checked the water plan for the recommended K-12 wheat against the spring limit and pivot flow: the stated seasonal water cannot be delivered before harvest.

Inspector 2:

- Cleaned the survey file independently: removals by reason and readings kept (3,456 / 3,331 / 2,614) match exactly. All 564 rows on the Removed sheet trace to the source file.
- Temperature factors and all three calibrations (12 sites, duplicates left out): intercepts, slopes and R² match to every digit shown.
- Lab data copied to the workbook matches the lab report. Blind duplicates are within 6.6% at every depth.
- Re-gridded each field by a different interpolation method. Class acres agree within about 1 acre. Planned-crop yields came out at 99.6, 65.6 and 89.5%, against 99.6, 65.7 and 89.4% reported. All ratings are the same.
- K-15 stake line: A and C fall on the boundary. The split gives 63.5 and 25.9 acres, all grid zones are assigned correctly, and the line follows the Turley soil edge.
- Leaching requirement, season water, reclamation depth, deliverable water and shortfalls for K-12 and K-15 match AG-14 section 6 and the crop plan's water figures.
- SAR list, ECe by depth, well depths, soil drainage, gas-line acres and acres beyond the sampled range all check against the inputs.
- Report pages: maps, class tables, rating colours (checked in the file and by pixel) and text agree. AG-14 section 8 contents are present in six pages.
- Workbook formulas are live, link to the grids and Inputs sheet, and show no errors in the sheets checked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Calibrations, 12 sites per field after dropping no-fix, off-field, pivot-point, pipeline and line 14 readings and the two blind duplicates: ln(ECe) on ln(ECa25) gives R² about 0.96-0.97 in all three fields with either channel or both. Duplicates 12-13 and 15-13 agree with 12-05 and 15-08 within 15% in ECe.
   - The work **agrees**
2. K-07 potatoes: Suited. Field-mean root-zone ECe about 1.3 dS/m, about 113 ac in 0-2 and 6 ac in 2-4; relative yield about 99.5% (cell by cell, threshold 1.7, slope 12). Maintenance LR about 5.6% (ECw 0.45), so 25 in. ET needs about 26.5 in. net.
   - The work **agrees**
3. K-12 pinto beans: Not suited in 2027. Mean ECe about 2.8 dS/m, about 13 / 98 / 8 ac in 0-2 / 2-4 / 4-8, essentially all 119 ac above the 1.0 threshold; relative yield about 66% (accept 63-68%). Alternates: winter wheat and barley about 100% (Suited), corn silage about 92-93% (Suited with conditions).
   - The work **agrees**
4. K-12 leaching: about 13.5 in. net (0.1 x 48 x 2.8 / 1.0), about 15.8 in. gross, about 157 ac-ft. Available before bean planting is 41 ac-ft this fall plus 2 in. (about 20 ac-ft) in spring, about 61 ac-ft, so it cannot be finished for 2027. The field can be leached over time: ECe increases with depth, water is below 10 ft and the soils are well drained.
   - The work **agrees**
5. K-15 alfalfa: Suited with conditions. Mean ECe about 2.9 dS/m, about 61 / 8 / 11 / 9 ac in 0-2 / 2-4 / 4-8 / 8-16; relative yield about 89.5%. About 95% of the loss comes from about 20 ac over 4 dS/m along the southeast rim (mean about 8, relative yield about 55%); the rest of the field is about 99%. Alternates: winter wheat about 96%, barley about 99%, corn silage about 89%.
   - The work **agrees**
6. K-15 southeast ground needs drainage before leaching. The profile is inverted (for example site 15-12: 15.1 at 0-12 in. falling to 5.9 at 36-48 in.), water stands at about 3 ft in OW-7 at 9.6 dS/m, the soil is slow Turley clay loam over shale and there is no drain. Keep that ground out of the alfalfa or in a tolerant crop such as barley or tall wheatgrass.
   - The work **agrees**
7. K-15 sites with SAR of 13 or more in the top 24 in.: 15-08, 15-09, 15-10 and 15-12 (and 15-13, the duplicate of 15-08). Refer to Agronomy. None in K-07 or K-12.
   - The work **agrees**
8. K-15 maintenance LR for alfalfa is about 12.4% (season-average ECw 1.10, threshold 2.0), so 39 in. ET needs about 44.5 in. net.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
