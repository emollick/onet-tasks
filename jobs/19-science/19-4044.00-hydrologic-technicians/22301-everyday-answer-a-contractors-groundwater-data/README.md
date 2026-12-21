# Answer a contractor's groundwater data request

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22301

> **O\*NET task:** Locate and deliver information or data as requested by customers, such as contractors, government entities, and members of the public.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Pull well details and water levels near a planned sewer route in Lemmon Valley, and prepare the data workbook, map and cover letter for the contractor bidding the job. |
|:---|:---|
| Employer (invented) | Sierra Front Hydrographic Cooperative, Reno, NV |
| To hand over | Excel data workbook, one-page PDF map and one-page Word cover letter |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Grace Harvey, gharvey@sfhc-water.org  
> **To:** Kayla Ivanova  
> **Date:** Monday, July 13, 2026  
> **Subject:** Well data for Ruby Crest (DR-2026-041)
>
> Hi Kayla,
>
> Hope the weekend was good! One for you, and it has a date on it. Piotr Smith at Ruby Crest Underground, over in Sparks, is bidding a sewer replacement in Lemmon Valley and wants groundwater levels along the route. His form is attached. He's nice, by the way, and very worried about water in his trench.
>
> I'd like to send him three things:
>
> 1. An Excel workbook (.xlsx) with the well list, all the water levels since January 1, 2017, the summary by well he asks for, and a notes sheet explaining the codes
> 2. A one-page map (PDF) with the wells, the pipe route and the half-mile limit. A plain one with a scale and north arrow is fine, no background needed
> 3. A one-page cover letter (Word) for me to sign. Date it Wednesday, July 15
>
> Everything should be in the folder. The inventory and both water-level files are Friday's exports and cover the whole valley, so you'll be pulling out his part. Some of the wells have loggers, so use the daily file too. You, Emeka and Nadia were out there last week, and those readings are in.
>
> Oh, and DR-02 has our rules on what we can release. Please keep an eye on the private wells, we promised those owners. I also put in the letter I sent Barbara Pena in April, since I liked how that one read.
>
> He asked me on the phone what pumping rate to plan for. I told him that's one for his engineer and we just send the data, so no need to get into it.
>
> Could I have it all by end of day Wednesday? He needs it Thursday.
>
> Thank you!!  
> Grace

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DR-02\_well\_data\_requests.pdf](inputs/DR-02_well_data_requests.pdf) · PDF, 6 KB
- [DR-2026-033\_cover\_letter\_example.docx](inputs/DR-2026-033_cover_letter_example.docx) · Word document, 37 KB
- [DR-2026-041\_request\_form.pdf](inputs/DR-2026-041_request_form.pdf) · PDF, 4 KB
- [LV\_water\_levels\_daily.csv](inputs/LV_water_levels_daily.csv) · CSV table, 298 KB
- [LV\_water\_levels\_discrete.csv](inputs/LV_water_levels_discrete.csv) · CSV table, 84 KB
- [LV\_well\_inventory.xlsx](inputs/LV_well_inventory.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DR-2026-041\_cover\_letter.docx](output/DR-2026-041_cover_letter.docx) · Word document, 37 KB
- [DR-2026-041\_water\_levels.xlsx](output/DR-2026-041_water_levels.xlsx) · Excel workbook, 215 KB
- [DR-2026-041\_well\_map.pdf](output/DR-2026-041_well_map.pdf) · PDF, 54 KB

DR-2026-041\_well\_map.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DR-2026-041_well_map.pdf, page 1" width="300"></a>

DR-2026-041\_cover\_letter.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="DR-2026-041_cover_letter.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Grace,
>
> The workbook, map and cover letter for Piotr are ready for you to look over and sign. The letter is dated Wednesday, July 15.
>
> **What he gets**
> - **Wells:** There are 13 wells in the workbook. One of them, LV-118, has no readings since 2014, so it is listed with a note saying so.
> - **Shallowest level:** 3.88 ft below ground, at LV-104 on April 13, 2017. LV-107, the closest well to the route, was at 7.50 ft the same day.
> - **September to November:** The shallow wells ranged from 7.24 to 16.91 ft below ground. LV-104 (12.5 ft deep) was dry in September and October 2022.
> - **Deep wells:** LV-102D, LV-203, LV-231 and LV-236 are listed separately, because their levels are far below the water table.
>
> **Private wells**
> - **LV-231 and LV-236 (restricted):** He gets their levels, ground elevation, depth, screen, use and quarter section only. They are not on the map, and a note there says why. He asked for log numbers, so the letter explains that these two are withheld.
> - **One well coded "not released":** It is left out of everything. The letter and the notes sheet say one well was withheld, without identifying it.
>
> **Please check**
> 1. **LV-203 on July 7:** Emeka coded LV-102D "nearby well pumping" at 09:20, with the remark "No. 3 running". Nadia's 12:45 reading at LV-203, which is No. 3, has no status code. If that pump had only just shut off, her reading should be coded R, and LV-203's "most recent" level would become April 22 (123.80 ft). I left the codes as exported. The same mismatch shows up in July 2022 and July 2024. It doesn't affect the shallow wells.
> 2. **Charge:** Barbara's letter said there was no charge. Nothing in the folder says so for this request, so I left that line out. Add it if it applies.
>
> LV-110 and LV-115 were in the older NGVD 29 datum, so I added 3.6 ft as DR-02 says. The letter doesn't mention pumping rates or dewatering.
>
> Files are in output/:
> - DR-2026-041_water_levels.xlsx
> - DR-2026-041_well_map.pdf
> - DR-2026-041_cover_letter.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right wells were chosen, the readings and summary figures match the source files, and private owners' details are protected. The map and one-page letter follow the office rules, so Grace can sign and send.
- **Nothing** (counts). The right wells were chosen, every reading and summary figure matches the source files, and private owners' details are protected. The map and one-page letter follow the office's rules, so Grace can sign and send.
- **Nothing**. Recalculating from the source files matched every well, reading and summary figure. Private owners' details are protected as promised, the map and one-page letter are complete, and pumping advice is left out as asked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook, map and letter are ready to sign and send. The right wells are included, every water level matches the source records, and the private owners' details are protected. The letter gives the key depths without straying into pumping advice, and no mistakes were found.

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
| What it does best | Every well choice, datum shift, measuring-point change and privacy rule is handled correctly, and the hand-reading depths match the source files. | Every reading is correctly converted to depth and elevation, and the private-well release rules are followed exactly across the workbook, map and letter. | Every well, reading and summary figure checks out against the source files, and the private owners' release terms are followed exactly. |
| What holds it back | The letter is dense, and leaves the contractor to find most wells' fall ranges in a wide summary sheet. | The cover letter is dense, and gives the fall levels only as one overall range, not well by well near the route. | The one-page letter is dense, and it does not spell out that fall levels sit within the planned trench depth. |
| Why this grade | I recomputed the well selection and hand-reading depths and found no errors. Private owners are protected, deep wells are kept apart from shallow ones, and the map and letter are ready to send. Most professionals would slip somewhere. | I recalculated the well selection and all 579 hand readings, and they matched. Measuring-point changes, datum shifts, dry visits and private wells, where people usually slip, are all handled correctly. Grace could sign and send it. | I recalculated the well selection, depths and summary figures and found no errors. Measuring-point changes, datum shifts, dry visits, pumping readings and private wells are all handled correctly, and Grace could sign and send it as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right wells are included, every reading and summary figure matches the source files, and the private wells are protected as promised. The letter and map are clear, one page each, and ready to sign and send.
- **Nothing** (counts). The right wells were chosen, every level and summary figure I recalculated matched the source files, and private owners' details are protected. The map and letter are clear and ready to sign.
- **Nothing**. The right wells were chosen, and every level and summary figure matches the source files when recalculated. Private well details are protected, the map is clear, and the letter is ready to sign. The one doubtful reading is flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook, map and letter are ready to send. Every water level and summary figure matches the source records, the private owners' details are protected, and shallow and deep wells are kept apart. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every reading is correctly converted, and the private wells are protected exactly as the owners were promised, across the workbook, map and letter. | Picks the right 13 wells, converts every reading correctly, and protects the private owners exactly as the release rules require. | It picks the right 13 wells, converts every reading correctly, and keeps the private owners' details out of all three files. |
| What holds it back | The letter is dense, and it does not tell the contractor that LV-203's latest reading may have been affected by recent pumping. | The cover letter packs its cautions into dense paragraphs and never mentions that LV-115 taps a mixed or uncertain aquifer. | The letter is dense with well numbers, and it gives fall extremes rather than plainly showing where water usually sits in fall. |
| Why this grade | The right wells were chosen, the depths I recalculated all matched, and private details were withheld. It also flagged a doubtful pumping code for Grace to check. Most experienced technicians would slip on at least one of these. | All 579 hand-measured depths matched my recalculation, private wells are properly shielded, and the map and letter are ready to send. It also flags a doubtful pump reading that many technicians would miss. | My recheck matched all 579 hand readings and the well selection. Privacy rules were followed exactly, the map and letter are ready to send, and it flagged a doubtful pump reading many technicians would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every well's distance to the route line, including past both ends. 14 wells fall within 2,640 ft: 13 releasable and 1 coded N (LV-238). This matches the well list and the withheld count.
- Rebuilt depth below ground for all 579 hand readings from the measuring point history, including the LV-107 and LV-115 changes and the negative LV-109 height. All match.
- Checked elevations, the 3.6 ft NGVD 29 shift for LV-110 and LV-115, and nearest-foot rounding for the 5 ft accuracy wells. All match.
- Compared all 6,270 daily values for LV-101 and LV-109 with the export. None are missing or different, and the gap dates in the notes are right.
- Recomputed shallowest, deepest, most recent and September to November figures for every well, with P, R and S readings excluded and dry visits handled as DR-02 says. All match.
- Checked the method, status and approval codes on every hand reading against the export, and confirmed that everything from October 1, 2025 on is provisional. All match.
- Checked the restricted wells LV-231 and LV-236. No owner, agreement number, coordinates, local number or log number appears in the workbook, map or letter, and neither well is plotted.
- Checked the map scale bar, half-mile limit, and a sample of well and manhole positions against the coordinates. They are correct, and the map is one page and readable.
- Checked the letter's figures, dates, address, closest-well claim, enclosures and both required statements. They are correct, and it fits one page with no pumping-rate advice.
- Checked the message's claim about LV-203 and LV-102D codes on July 7, 2026, and in July 2022 and July 2024. It is true, and the alternative figure of 123.80 ft on April 22 is right.

Inspector 2:

- Well selection: recomputed distances from the route line and past both ends. 14 wells fall within 2,640 ft; one is coded N, leaving 13 as listed. The listed distances agree after true-ground scale correction.
- Hand readings: all 579 rows match the export on date, time, method, status and approval. Depths match using the MP height in effect on each date, including the LV-107 and LV-115 changes and the negative height at LV-109.
- Elevations: NGVD 29 wells LV-110 and LV-115 are shifted by +3.6 ft. Wells with 5 ft accuracy are rounded to the nearest foot. No mismatches.
- Daily values: all 6,270 rows for LV-101 and LV-109 match the export, with correct elevations. The record gaps listed in the notes are correct.
- Summary: recomputed shallowest, deepest, most recent and Sept-Nov range for every well, with dates and approval codes. All agree, including the dry handling at LV-104 and the exclusion of P, R and S readings.
- Release rules: LV-231 and LV-236 show no owner, agreement number, coordinates, full local number or log number, and they are off the map with a note. The N well is not identified in any outgoing file, and the count withheld is stated. No hidden sheets, hidden columns or comments were found.
- Map: plotted positions checked for a sample of wells and manholes, and the scale bar measured at 1 inch = 1,000 ft. They are correct, with true north. The half-mile limit, north arrow and labels are all readable.
- Cover letter: one page, dated July 15, with correct addressee and figures. Both required statements are word for word, the enclosures are correct, and there is no pumping-rate or dewatering advice.
- Message: the LV-203 / LV-102D status conflict on July 7, 2026 is real in the export and is properly flagged to Grace. The stated fallback reading, 123.80 ft on April 22, is correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Wells within 2,640 ft of the MH-1 to MH-8 route line: 14 in the inventory (LV-101, 102S, 102D, 104, 107, 109, 110, 110R, 115, 118, 203, 231, 236, 238). The farthest inside is LV-236 at about 2,012 ft; the nearest outside is LV-103 at about 2,902 ft. No well is close to the limit.
   - The work **agrees**
2. Release: 13 wells are listed. LV-238 (code N) is left out of every file, and the letter says one well was withheld at the owner's request. LV-231 (NW 1/4 Sec 27, T21N R19E) and LV-236 (NW 1/4 Sec 34, T21N R19E) are code R: no coordinates, owner, PA number, full local number or state log number, and not plotted on the map. LV-118 is listed with no readings in the period (last measured by January 2014).
   - The work **agrees**
3. Readings released from January 1, 2017: 579 hand readings at 12 wells, plus 6,270 daily values (LV-101 3,385; LV-109 2,885). Readings from October 1, 2025 on are provisional.
   - The work **agrees**
4. Depth below land surface = reading below MP minus the MP height in effect. MP changes matter at LV-107 (2.35 ft, then 1.62 ft from 2019-05-14) and LV-115 (1.10 ft, then 1.85 ft from 2017-06-21). LV-109 is a flush vault with MP -0.42 ft, so 0.42 ft is added.
   - The work **agrees**
5. NGVD 29 wells get +3.6 ft: LV-110 land surface becomes 4,937.60 ft and LV-115 becomes 4,939.6 ft NAVD 88. Water-level elevations at LV-115, LV-231 and LV-236 (land surface accuracy 5 ft) are rounded to the nearest foot.
   - The work **agrees**
6. Shallow wells, depth below land surface in ft (shallowest / deepest / most recent; Sep-Nov range). LV-101: 4.01 on 2017-04-17 / 10.89 on 2022-09-21 / 9.78 on 2026-07-06; 7.24-10.89. LV-102S: 9.17 on 2017-04-13 / 14.51 on 2022-10-19 / 13.79 on 2026-07-07; 12.12-14.51. LV-104: 3.88 on 2017-04-13 / dry at 12.5 ft (visits 2022-09-19 and 2022-10-18) / 11.08 on 2026-07-06; 8.22 to dry. LV-107: 7.50 on 2017-04-13 / 13.43 on 2022-10-19 / 12.56 on 2026-07-07; 10.79-13.43. LV-109: 11.39 on 2023-04-28 / 16.91 on 2022-10-06 / 15.71 on 2026-07-07; 14.03-16.91. LV-110: 5.56 on 2017-04-13 / 11.34 on 2021-07-14 / 11.34 on 2021-07-14 (destroyed August 2021); 9.02-11.14. LV-110R: 6.86 on 2023-04-21 / 12.16 on 2022-10-19 / 11.26 on 2026-07-07; 9.74-12.16. LV-115 (62 ft deep, aquifer code M): 15.91 on 2017-06-21 / 20.08 on 2022-10-19 / 19.13 on 2026-07-07; 17.78-20.08.
   - The work **agrees**
7. Deep confined wells, kept apart, blank-status readings only (P, R and S excluded). LV-102D: 59.34 on 2017-04-13 / 67.13 on 2025-10-22 / 62.40 on 2026-04-22 (the July 2026 reading is coded S); 63.99-67.13. LV-203: 116.52 on 2017-04-13 / 132.34 on 2025-10-22 / 128.25 on 2026-07-07; 128.57-132.34. LV-231: 69.37 on 2017-04-13 / 76.27 on 2025-10-22 / 72.85 on 2026-04-22; 72.89-76.27. LV-236: 56.14 on 2017-04-13 / 62.36 on 2025-10-22 / 59.24 on 2026-04-22; 59.39-62.36.
   - The work **agrees**
8. The shallowest water in any released well is 3.88 ft below land surface at LV-104 on 2017-04-13 (elevation 4,928.04 ft NAVD 88). The letter gives main figures, carries both DR-02 statements, refers him to the Nevada Division of Water Resources for driller's logs, and gives no dewatering rate or design advice.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
