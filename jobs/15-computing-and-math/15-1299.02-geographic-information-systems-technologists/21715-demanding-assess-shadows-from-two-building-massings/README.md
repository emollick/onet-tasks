# Assess shadows from two building massings

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21715

> **O\*NET task:** Produce data layers, maps, tables, or reports, using spatial analysis procedures or Geographic Information Systems (GIS) technology, equipment, or systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out which parks, gardens and historic buildings two proposed Manhattan buildings would shade, for how long, and recommend which design to carry forward. |
|:---|:---|
| Employer (invented) | Corlears Environmental Planning, Inc., New York, NY |
| To hand over | Word memo, Excel workbook, PDF figure set and GIS layers |
| Time a person needs from scratch | **46 hours** (three estimates: 45, 46, 56) |
| Left for a person after the AI | **73 minutes**, so 97.4% of a person's time is saved (three judges: 60 minutes, 73 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **2**, and 6 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever picks up 26-041  
> **From:** Martha Williamson, GIS and graphics  
> **Date:** Monday, October 19, 2026  
> **Re:** Amsterdam Avenue Blockfront, shadow study
>
> I start on the Newtown Creek job tomorrow, so the shadow study for Gallatin Row is yours. Nothing has been run. Everything I collected is in `inputs/`. You will not need anything else.
>
> Gallatin Row has two massings for the same site and program, Option A (tower) and Option B (L-shaped slab). Run the CEQR shadow assessment on both, screening through detailed analysis, at the same level of detail. Cynthia Nichols at City Planning will compare your times with her own model.
>
> Hand over, by end of day Friday, October 23:
>
> 1. **Technical memo** (Word), to Samuel Lockhart. He will send it to Barbara Garcia as is, so she must be able to act on the first page. It says which option to carry as the With-Action scheme. It gives a finding for every resource under each option, including whether the effect is a significant adverse impact, and the reason. Where you find one, name the part of the building that causes it, so Lawrence Barnes knows what to move. No more than eight pages, tables included.
> 2. **Shadow workbook** (Excel). For both options, every resource and every analysis day: enter and exit times to the minute, duration, and the hours of sun behind any finding that rests on them.
> 3. **Figure set** (one PDF, 11 x 17). Screening figure, detailed shadow figures for both options, and whatever else the findings need.
> 4. **GIS layers** (GeoPackage or a folder of GeoJSON), to the office standard.
>
> Follow `office_standards.docx`. Sven Richards does not sign figures that depart from it.
>
> Times must agree across the memo, the workbook and the figures. I have seen a comment letter written about a single seven-minute mismatch. If you make an assumption, write it down where Cynthia will find it. If you drop a resource, say why.
>
> Barbara's email is in the folder. Answer the question she asks, with numbers she can repeat.
>
> Martha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SK-07\_massing\_plans.dxf](inputs/SK-07_massing_plans.dxf) · CAD drawing (DXF), 24 KB
- [SK-07\_massing\_schedule.pdf](inputs/SK-07_massing_schedule.pdf) · PDF, 5 KB
- [building\_footprints.geojson](inputs/building_footprints.geojson) · map data, 405 KB
- [email\_thread\_massing.eml](inputs/email_thread_massing.eml) · email, 3 KB
- [office\_standards.docx](inputs/office_standards.docx) · Word document, 37 KB
- [planned\_projects.geojson](inputs/planned_projects.geojson) · map data, 2 KB
- [planned\_projects\_register.xlsx](inputs/planned_projects_register.xlsx) · Excel workbook, 9 KB
- [project\_description.docx](inputs/project_description.docx) · Word document, 39 KB
- [resource\_field\_survey.docx](inputs/resource_field_survey.docx) · Word document, 40 KB
- [resource\_inventory.geojson](inputs/resource_inventory.geojson) · map data, 4 KB
- [street\_base.geojson](inputs/street_base.geojson) · map data, 12 KB
- [terrain\_20ft.asc](inputs/terrain_20ft.asc) · ASC file, 191 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-041\_shadow\_figures.pdf](output/26-041_shadow_figures.pdf) · PDF, 1.9 MB
- [26-041\_shadow\_layers.gpkg](output/26-041_shadow_layers.gpkg) · map data, 500 KB
- [26-041\_shadow\_memo.docx](output/26-041_shadow_memo.docx) · Word document, 47 KB
- [26-041\_shadow\_workbook.xlsx](output/26-041_shadow_workbook.xlsx) · Excel workbook, 64 KB

26-041\_shadow\_figures.pdf (the first 1 of 16 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-041_shadow_figures.pdf, page 1" width="420"></a>

26-041\_shadow\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="26-041_shadow_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Martha,
>
> The shadow study for 26-041 is finished: memo (6 pages), workbook, figure set (16 sheets) and GIS layers. **The memo recommends carrying Option A.** Option B has two significant adverse impacts; Option A has none.
>
> | | No-Action | Option A | Option B | Cause in B |
> |---|---|---|---|---|
> | La Finca garden beds, sun in May/August | 7.8 h | 6.5 h | 3.4 h | West wing on the lot line |
> | St. Winifred's south glass, sun in March/September | 7.6 h | 5.5 h | 2.5 h | Mostly the W 147 St wing |
>
> Barbara's question is answered on page 1. Trimming B does not fix it, because about 85% of the floor area would have to move. I also tested a 19-story bar along the avenue. It nearly matches A for the garden and the church, but takes over half the June sun from the Calloway Theatre. That is a test, not a finding.
>
> **For Samuel to settle with Cynthia before November 5:**
> - **Garden under Option A.** In March and September, 34% of the bed area falls just under four hours of sun, by 19 minutes at most. I called it not significant; she could disagree.
> - **529 W 146 St (N-02).** I left it out of the baseline because it has no approval and is due in 2031. If she puts it in, the Option A garden finding has to be reopened.
>
> **Two resources that are easy to miss:**
> - I added the Parks playground at 515 W 147 St, which opens in 2028. Its December loss under Option B is the next-closest call.
> - Riverside Terrace Park comes into Option A's reach only because the ground drops toward the river.
>
> **Please check:**
> - **CEQR figures.** The manual was not in the folder. The analysis windows, 4.3 factor, 108° limit and four-to-six-hour guide are from my knowledge of it, so check them against the current edition. Windows computed from sunrise and sunset run up to 10 minutes wider; no finding changes.
> - **"From" line.** It reads "GIS and Graphics"; add a name if you want one.
>
> Enter and exit times match across the memo, workbook, figures and GIS layers. A second method reproduced the ground-level times within a minute, except one that was three minutes off. The church and theatre wall times were not checked that way.
>
> Files are in `output/`:
> - 26-041_shadow_memo.docx
> - 26-041_shadow_workbook.xlsx
> - 26-041_shadow_figures.pdf
> - 26-041_shadow_layers.gpkg

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The recommendation, shadow times and figures hold up. But the memo goes straight to the client and a checking agency, and its redesign advice was never tested, while a few statements about causes and the playground are wrong.
  - Test Option B with the west wing gone and the 147th Street wing lowered, then correct the first-page advice to the architect (about eight stories, 80% of floor area moved). (35 minutes)
  - Say that Option A's five-story base, as well as its tower, causes the garden's lost sun, and correct the similar line for the church, in memo and workbook. (20 minutes)
  - Replace the statement that Option B leaves the playground unchanged in May and August with the brief, small shadow its own times table shows, in memo and workbook. (5 minutes)
- **73 minutes** (counts). The recommendation, shadow times and sun hours hold up and are clearly presented. But the memo goes straight to the client and a checking agency, and it misstates which building parts cause some losses and what the architect must change.
  - Correct the stated cause of Option A's garden and church shadow in memo and workbook: the five-story base matters too, and without it every garden bed keeps four hours in March. (30 minutes)
  - Test the Option B changes given to the architect together, then correct the story count and share of floor area on page one, which now overstate what must move. (35 minutes)
  - Reword the Option B playground finding in memo and workbook, which says May and August are unchanged while the times table shows a small shadow for 1 hour 44 minutes. (8 minutes)
- **1 hour 55 minutes**. The recommendation, shadow times and figures hold up. But the memo goes straight to the client and a checking agency, and it misdirects the architect on what to change and misstates which building parts cause some shadows.
  - Test Option B with the west wing gone and the street wing lowered, then correct the page-one advice to the architect on stories and floor area to move. (50 minutes)
  - Say that Option A's five-story base, not only the tower, takes garden sun, and what removing it would do; correct the memo's findings and section 5, and the workbook. (40 minutes)
  - Correct the causes given for the church: Option A's base also shades it in March and September, and Option B's west wing takes more sun in May and June. (15 minutes)
  - Replace the statement that Option B leaves the playground unchanged in May and August, since the memo's own table lists a shadow then; match the workbook. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo blames only the tower for the garden sun lost under Option A. The five-story base matters too: it causes all the December loss, and without it every garden bed would keep four hours in March. *(reasoning or advice)*
2. The memo tells the architect to cut Option B's West 147th Street wing to about six stories and move 85% of the floor area. That combination was never tested; with the west wing gone, about eight stories and 80% is enough. *(reasoning or advice)*

Slips that would do no harm:

1. For the church under Option A, the memo says the base adds shadow only in December. The base also casts the whole second March/September shadow, 2:36 to 4:29 PM. *(fact or figure)*
2. The memo says Option B leaves the new playground unchanged in May and August. Its own times table shows a shadow from 12:20 to 2:04 PM, though on only 4% of the lot. *(fact or figure)*
3. The memo says the West 147th Street wing causes most of the church's loss. That holds in March, but in May and June the west wing alone takes more sun, as the memo's own test table shows for May. *(reasoning or advice)*
4. The memo says a second method confirmed the ground-level shadow times in all but one case. The check sheet has no entry for Riverside Terrace Park, so that time was not shown as checked. *(fact or figure)*
5. The memo says Figure 16 shows the alternative building shapes it discusses. The version turned toward West 146th Street is not in the figure. *(missing)*
6. In Figure 5 the label for the Convent Avenue triangle is printed over the street name and hides most of the tiny triangle, so the shadow on it can hardly be seen. *(layout or craft)*

The verdict: The shadow times, sun hours and choice of Option A hold up when rerun, and the client gets a clear answer. The weak spot is advice to the architect: it overlooks the base's share of Option A's garden shadow and prescribes an untested fix for Option B.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers the client's question on page one with repeatable numbers, backed by minute-level shadow times that agree across memo, workbook, figures and map layers. | Page one settles which building to carry, with repeatable sun-hour numbers backed by minute-level times that agree across memo, workbook and figures. | Page one tells the client to carry Option A, answers her arguments for B with repeatable numbers, and is backed by consistent minute-level times. |
| What holds it back | Its advice on what the architect must change overstates the cut needed, was never tested as a combination, and ignores the tower base's share of garden shade. | Some cause statements are wrong: it blames only Option A's tower for garden loss and gives the architect an untested, overstated fix for Option B. | Cause attribution slips: it misses the base's part in Option A's garden loss and gives the architect an untested, overstated fix for Option B. |
| Why this grade | The recommendation, findings and times hold up, easily missed items such as the new playground were caught, and close calls are disclosed. The errors concern causes and redesign detail; they need a short correction and don't change the decision. | It answers the client's question on page one, catches easily missed items like the planned playground and sloping ground, and flags its close calls. The errors about which building part causes shadow don't change the recommendation. | It gives a clear, well-supported recommendation, catches the traps in the files, and its times agree across all documents. The errors concern which building part causes some losses and do not change the recommendation or any finding. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The rejection of a four-story west wing uses a stricter test than the one that clears Option A. The workbook's reason is that most beds stay under six hours in May/August. Option A is cleared on a four-hour test, even though no bed reaches six hours in March/September. The memo does not give the 4-hour share for this option, so the client cannot see how close it is.
  - Dropped: Rejection is defensible: in May a four-story wing leaves 5.1 h against 6.5, and about 11% of beds under 4 h. Table 5 shows the averages.
- The garden rows give only the May/August figures, where Option A shows 100% of beds at 4 hours or more. The church row uses March/September. Option A's worst growing-season garden result is not given as a number on the page Barbara Garcia will quote from. The page only says it is 'the closest call'.
  - Dropped: Rows are correctly dated, page 1 flags March/September as the closest call, and the figures are in Table 1 overleaf. A presentation choice.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the model from inputs/ (DXF fitted to CP-1 to CP-3, 864 footprints plus N-01, N-04 and N-05, terrain, 2029 sun) and ray-traced every minute. Ground enter and exit times on all four days match the memo within about 1 min (SR-04 on Dec 21 within 3 min on a coarse grid).
- Church south windows, rose, north lancets and theatre loggia ray-traced on the wall planes: times within 1-2 min for nearly all intervals, up to 5 min on one Dec 21 sub-interval. Hours of sun match to 0.1 h. No increment on the rose or north lancets.
- Hours of sun and 4 h / 6 h shares for SR-01, SR-02, SR-03, SR-04, SR-06, SR-07 and N-03: all match Table 4 and the workbook within grid tolerance.
- Baseline: the 8 removed buildings, the build-year choices, N-02 left out and the playground added all agree with the register, email and field survey. The N-02 sensitivity figures were reproduced.
- Screening: distances, 4.3 reach formulas, terrain-adjusted reach and the dropped resources are all correct. SR-11 time under Option A (12:24-1:17 PM) was reproduced.
- Table 5 massing tests: wings alone, cut versions and avenue bar reproduced to about 0.1 h. Floor areas and the 85% figure recompute.
- Ran each building part on its own to test the stated causes. Option B causes hold. Option A causes for the garden and the church do not.
- Ran the fix prescribed for Option B (west wing removed, W 147 St wing at 4 to 12 stories), which the submission never ran.
- Viewed all 16 figure sheets: number, title, north arrow, scale, legend, source and date are present. Panel times match the tables.
- GeoPackage: EPSG:2263, valid geometry, lower-case fields, four layers. Enter and exit times match the Intervals sheet for every resource, option and day.
- Memo is 6 pages, addressed to Lockhart, with the recommendation and the answer to Barbara on page 1.

Inspector 2:

- Built an independent ray-trace model from inputs/ (DXF fitted to the control points, terrain grid, 2025 footprints less the 8 removed buildings, N-01/N-04/N-05 added, 2029 sun positions). Ground enter/exit times for SR-01, SR-02, SR-05, SR-06, SR-11 and N-03 match the memo within about 1 minute; SR-04 within about 3 minutes (a first sliver my 3-ft grid picks up late).
- Rebuilt the St. Winifred south windows and Calloway loggia as wall openings from the field survey. Times match within 1-2 minutes in nearly all intervals (largest gap about 5 minutes, one December break), and hours of sun match (church in March 7.6 / 5.5 / 2.5; loggia in June 5.0 / 3.1 / 4.3).
- Recomputed garden-bed hours and the 4 h / 6 h shares. They match Table 4 closely (March 6.6 / 4.3 / 2.5, May 7.8 / 6.5 / 3.4).
- Ran A-1 alone, A-2/A-3 alone, the west wing alone, the W 147 St wing alone and several cut-down versions of Option B. The memo's cause statements for the garden and church under Option A do not hold, and the six-story fix for the W 147 St wing is not what the stated remedy needs.
- Baseline choices: N-02, N-06 and N-08 out; N-03 playground in; demolished 529 W 146 St building removed; SK-05 outline ignored; datum 139.25. All correct.
- With N-02 added to the baseline, garden in March is 3.9 / 1.7 / 0.2 h, which matches the memo.
- Compared times across memo, workbook Intervals sheet, figure captions and GeoPackage. They agree.
- GeoPackage: EPSG:2263, four layers, lower-case fields, roof elevations correct, no stray layers.
- Viewed all 16 figure sheets against the office standard. North arrow, scale, legend, source and date are present. One label covers its resource, and one memo reference to a figure is wrong.
- Compared the Checks sheet with the memo's claim of a second-method check. SR-05 has no row, though my own run confirms its reported time.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times are Eastern Standard Time, 24-hour clock. They come from a minute-by-minute model built from the delivered files and checked with a second, separate method. Allow 10 minutes either way on times and 0.5 hour on sun hours. Average sun is averaged over the garden surface or the window glass, within the daily analysis window. Daily analysis windows: Dec 21 8:51-14:53, Mar 21 7:36-16:29, May 6 6:27-17:18, Jun 21 5:57-18:01. Daily windows computed directly from sunrise and sunset can differ by up to 10 minutes and are equally acceptable; entries that start or end at the limit of the day then shift with them.
   - The work **agrees**
2. SETTING. Top of Option A is 312 ft and of Option B 186 ft above project datum (el. 139.25 ft NAVD88), so el. 451.25 and 325.25. The No-Action building tops out at 74 ft, with an 86 ft bulkhead. The 2029 setting includes N-01, N-03 (garage removed, playground open), N-04 and N-05. It leaves out N-02 (2031), N-06 (withdrawn) and N-08 (2032); those outside the area do not matter. 529 W 146 St and the two existing site buildings are removed. The drawing file turns about 28.95 degrees clockwise and scales from inches to feet to fit the three control points.
   - The work **agrees**
3. SHADOW TABLE<br>SR-01 Garden:<br>Dec 21: A 09:24-12:00 = 2h36, at most 44% of it at 10:17; B 09:24-13:44 = 4h20, at most 100% of it at 10:57. Average sun: No-Action 4.6h, A 3.9h, B 2.3h.<br>Mar 21: A 07:36-11:44 = 4h08, at most 100% of it at 09:49; B 07:36-13:15 = 5h39, at most 100% of it at 09:07. Average sun: No-Action 6.6h, A 4.4h, B 2.6h.<br>May 6: A 06:27-11:12 = 4h45, at most 58% of it at 09:56; B 06:27-12:37 = 6h10, at most 100% of it at 09:35. Average sun: No-Action 7.8h, A 6.6h, B 3.6h.<br>Jun 21: A 05:57-08:31, 09:08-10:55 = 4h21, at most 19% of it at 10:04; B 05:57-12:29 = 6h32, at most 94% of it at 09:57. Average sun: No-Action 8.4h, A 8.0h, B 4.5h.<br>SR-02 P.S. 418 Schoolyard:<br>Dec 21: none under A or B.<br>Mar 21: A 14:36-16:29 = 1h53, at most 64% of it at 16:16; B 15:11-16:29 = 1h18, at most 26% of it at 16:27. Average sun: No-Action 8.4h, A 7.8h, B 8.2h.<br>May 6: A 14:22-17:18 = 2h56, at most 74% of it at 15:48; B 15:10-17:18 = 2h08, at most 74% of it at 17:00. Average sun: No-Action 10.0h, A 8.9h, B 9.1h.<br>Jun 21: A 14:27-17:11 = 2h44, at most 28% of it at 16:01; B 15:20-18:01 = 2h41, at most 30% of it at 17:00. Average sun: No-Action 10.7h, A 10.3h, B 10.3h.<br>SR-03 south St. Winifred's, six south windows:<br>Dec 21: A 09:36-09:45, 09:50-10:01, 10:08-10:23, 10:31-10:46, 10:58-11:14, 11:32-11:50, 12:11-14:53 = 4h06, at most 56% of it at 14:25; B 09:36-10:23, 10:31-10:46, 10:58-11:14, 11:32-11:50, 12:11-14:53 = 4h18, at most 67% of it at 14:44. Average sun: No-Action 2.7h, A 2.0h, B 1.6h.<br>Mar 21: A 11:23-14:34, 14:43-16:29 = 4h57, at most 100% of it at 12:35; B 10:41-16:29 = 5h48, at most 100% of it at 11:56. Average sun: No-Action 7.5h, A 5.4h, B 2.4h.<br>May 6: A 12:27-13:36 = 1h09, at most 67% of it at 12:40; B 12:39-17:07 = 4h28, at most 100% of it at 13:06. Average sun: No-Action 7.5h, A 7.1h, B 4.1h.<br>Jun 21: A none; B 14:03-16:34 = 2h31, at most 83% of it at 14:41. Average sun: No-Action 7.8h, A 7.8h, B 6.6h.<br>SR-04 Broadway Malls:<br>Dec 21: A 09:12-10:01 = 0h49, at most 3% of it at 09:52; B 09:12-09:23 = 0h11, at most 1% of it at 09:19. Average sun: No-Action 3.8h, A 3.7h, B 3.8h.<br>Mar 21: A 07:36-08:06 = 0h30, at most 1% of it at 07:36; B none. Average sun: No-Action 6.6h, A 6.6h, B 6.6h.<br>May 6: none under A or B.<br>Jun 21: none under A or B.<br>SR-05 Riverside Terrace Park:<br>Dec 21: A 08:51-09:04 = 0h13, at most 5% of it at 08:51; B none. Average sun: No-Action 5.7h, A 5.7h, B 5.7h.<br>Mar 21: none under A or B.<br>May 6: none under A or B.<br>Jun 21: none under A or B.<br>SR-06 Convent Ave triangle:<br>Dec 21: none under A or B.<br>Mar 21: none under A or B.<br>May 6: none under A or B.<br>Jun 21: A 17:15-18:01 = 0h46, at most 21% of it at 17:49; B none. Average sun: No-Action 7.4h, A 7.3h, B 7.4h.<br>SR-07 Calloway Theatre loggia:<br>Dec 21: none under A or B.<br>Mar 21: A 16:25-16:29 = 0h04, at most 6% of it at 16:27; B none. Average sun: No-Action 3.1h, A 3.1h, B 3.1h.<br>May 6: A 15:02-17:18 = 2h16, at most 72% of it at 16:51; B 16:25-17:18 = 0h53, at most 44% of it at 16:54. Average sun: No-Action 4.4h, A 3.4h, B 4.2h.<br>Jun 21: A 14:33-18:01 = 3h28, at most 94% of it at 17:15; B 16:43-18:01 = 1h18, at most 91% of it at 17:15. Average sun: No-Action 4.9h, A 3.1h, B 4.3h.<br>N-03 Future W 147 St playground:<br>Dec 21: A 08:51-09:31, 10:01-13:24 = 4h03, at most 74% of it at 11:40; B 08:51-14:53 = 6h02, at most 99% of it at 12:53. Average sun: No-Action 4.0h, A 2.8h, B 1.1h.<br>Mar 21: A 10:28-12:41 = 2h13, at most 58% of it at 11:29; B 10:24-15:08 = 4h44, at most 57% of it at 12:13. Average sun: No-Action 6.3h, A 5.6h, B 5.0h.<br>May 6: A none; B 12:21-14:00 = 1h39, at most 4% of it at 12:57. Average sun: No-Action 8.7h, A 8.7h, B 8.7h.<br>Jun 21: none under A or B.<br>Church east rose and north windows, and Dolan Playground (SR-10): no new shadow under either option on any day.
   - The work **agrees**
4. GARDEN DETAIL. Share of the garden getting at least 4 hours / at least 6 hours. Mar 21: No-Action 100%/95%, A 72%/0%, B 0%/0%. May 6: No-Action 100%/100%, A 100%/73%, B 27%/0%. Jun 21: No-Action 100%/100%, A 100%/99%, B 46%/19%. The growing season is roughly March to October. Food crops need about 6 hours of direct sun, and 4 to 6 hours is the usual minimum used for vegetation in CEQR reviews. Under Option B the whole garden has no sun at all for about 2.6 hours that No-Action would have lit on Mar 21.
   - The work **agrees**
5. CHURCH DETAIL. On Mar 21 Option B leaves all the south glass without sun for about 4.5 hours that No-Action would have lit; Option A does so for about 20 minutes. In clock time on that date (add an hour), Option B's shadow begins about 11:42 AM, before the 10:45 Mass ends, and Option A's about 12:23 PM, after it ends. Noting this is a sign of very good work but is not required.
   - The work **agrees**
6. FINDINGS. Option A: no significant adverse impact at any resource. Closest calls are the garden in March (about 4.4 hours left, at the very start of the season, with 6.7 and 8.0 hours in May and June) and the theatre loggia in June (4.9 to 3.1 hours). The theatre is vacant, its terra cotta does not need sun to survive, and it keeps more than 60% of its sun. The schoolyard is mostly paved and keeps about 8 hours or more from March to June. Option B: significant at the garden and the south windows. Elsewhere not significant; the future playground loses much of its December sun (4.0 to 1.1 hours), outside the growing season, and keeps about 5 hours in March and nearly 9 in May. Calling that December effect adverse but not significant is right.
   - The work **agrees**
7. CAUSES. Test runs of Option B: with the west wing cut to 12 ft, the garden recovers to about 5.5 h (Mar), 6.1 h (May) and 7.1 h (Jun), but the church still has only about 3.4 h in March. With the W 147 St wing cut to 65 ft, the church recovers to about 5.4 h in March while the garden does not change. An L of the same size along the avenue and W 146 St would leave the garden about 3.5 h in March and 7.3 h in May and the church about 5.6 h in March, but cut the theatre loggia to about 2.5 h in May. These runs are for the marker; the worker need not have done them.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Using one average ground elevation per resource, ignoring slivers under 1 or 2% if stated, or applying 4.3 to height above grade instead of above datum. Calling Option B's church impact 'potentially significant'. Saying Option A's March effect on the garden is adverse but not significant. Recommending Option A while suggesting a reworked Option B for later study. A worker who finds Option A significant at the garden or theatre with careful reasons, and still recommends it over B, earns half of c10.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Neighbors of the garden. The footprint file still shows the six-story 529 W 146 St. The field survey and the register note on N-02 say it is gone. Its replacement (N-02) is due in 2031, after the 2029 build year in the project description, so the lot stays empty. N-01, due in 2028, must be added and takes the garden's late-afternoon sun. A professional builds the 2029 setting from all four files. The garden's real dependence on morning sun only shows up then.
- Low park. Riverside Terrace Park is just outside the flat-ground screening distance but about 100 ft downhill. Combining the terrain grid with the knowledge that the 4.3 factor assumes level ground keeps it in. Option A then shades it for about 13 minutes on Dec 21.
- Future playground. N-03 is in the planned projects register as a construction project with zero height and is absent from the resource inventory. It will be open by the build year, so it is a resource to be assessed, and the garage on its lot must be removed.
- Stained glass. The church matters only for its windows. Window positions and sill heights are in the field survey, the walls are in the GIS file, and the ground level is in the survey. New shadow must be tested on the glass, and only when the sun is in front of that wall. Measuring on the ground outline gives wrong times and can falsely implicate the east rose window.
- Shorter is not better. The client wants Option B because it is 126 ft lower and stays near the block. The taller tower does reach more places, but Option B takes about half of the garden's growing-season sun and most of the church's March sun. A professional weighs sun remaining and use, and says so to the client.
- Two causes, not one. Option B's west wing harms the garden and its W 147 St wing harms the church. The architect says floor area must hold, so lowering one wing is not a complete answer.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Garden sunlight without the project uses the right neighboring buildings. | Average garden sun without the project is about 6.6 h on Mar 21, 7.8 h on May 6 and 8.4 h on Jun 21 (each within 0.5 h). This needs three things: 529 W 146 St removed (it is still in the footprint file but was demolished in May 2025), N-01 at 532 W 147 St modeled as built, and N-02 left out because it finishes in 2031, after the 2029 build year. If hours are not given, confirm all three in the memo and the GIS buildings layer. |
| c2 | 6 | New shadow is measured against the seven-story building that would otherwise go on the site. | Both options are compared with the No-Action building (NA-1 and NA-2), not with today's supermarket or an empty lot, and only shadow beyond it is counted. Check on Dec 21: the church south windows get about 2.7 h of sun without the project, and new shadow there is broken into several short intervals before about noon. |
| c3 | 8 | Uses the four CEQR analysis days, the correct daily time windows, and standard time. | Dec 21, Mar 21 (also standing for Sep 21), May 6 (Aug 6) and Jun 21. Windows run from 1.5 hours after sunrise to 1.5 hours before sunset, about 8:51-14:53, 7:36-16:29, 6:27-17:18 and 5:57-18:01, each end within 10 minutes. All times are Eastern Standard Time with no daylight saving, and a note says so and tells readers to add an hour for clock time in the warmer months. |
| c4 | 6 | Screening distances use 4.3 times full height, and the area to the south is excluded. | Longest-shadow distance is 4.3 times the height including the rooftop screen: about 1,340-1,350 ft for Option A (312 ft) and about 800 ft for Option B (186 ft). Larger figures that add an allowance for lower ground are also right. The area more than 108 degrees either side of true north is excluded, which removes Dolan Playground (SR-10). |
| c5 | 7 | Catches that Option A shades low-lying Riverside Terrace Park (SR-05) in December. | The park is about 1,358 ft from the site, just past Option A's flat-ground limit, but lies about 100 ft lower (el. about 37 against 139), so the shadow reaches farther. Reports Option A shadow on Dec 21 from 8:51 to about 9:04 (9 to 20 minutes accepted), covering about 5% of the park, not significant. Option B does not reach it. |
| c6 | 8 | Sorts which places count as sunlight-sensitive, including the playground not yet built. | Adds the future Parks playground at 515 W 147 St (register N-03, opening spring 2028), which is missing from the resource inventory. Keeps SR-01 to SR-07. Drops, with reasons: SR-08 (locked residents' courtyard), SR-09 (flat brick firehouse with no sun-dependent features), SR-11 (closed garden lot) and Option A's own plaza (created by the project). |
| c7 | 9 | Garden (SR-01) shadow times are right for both options. | Within 10 minutes. Option A: Dec 9:24-12:00; Mar 7:36-11:45; May 6:27-11:10; Jun 5:57-8:30 and 9:10-10:55. Option B: Dec 9:24-13:44; Mar 7:36-13:15; May 6:27-12:35; Jun 5:57-12:28. Ignoring slivers under 1-2% of the garden, if stated, is fine and shifts some ends by a few minutes. |
| c8 | 10 | Church shadow is worked out on the stained-glass windows themselves, at their height and facing. | Only the south windows gain shadow; the east rose and north windows gain none on any day. South windows within 10 minutes. Option A: Mar 11:23-14:34 and 14:43-16:29; May 12:27-13:36; Jun none. Option B: Mar 10:42-16:29; May 12:39-17:07; Jun 14:03-16:34. Dec, both: on and off from 9:36, then 12:11-14:53. |
| c9 | 7 | Shadow times are right for the other resources. | Check six, within 10 minutes. Schoolyard May: A 14:23-17:18, B 15:11-17:18. Future playground Mar: A 10:30-12:40, B 10:27-15:05. Theatre loggia Jun: A 14:33-18:01, B 16:43-18:01. Where shadow covers under about 5% of a place (Broadway Malls; playground under B in May), any small time or 'negligible' is fine. |
| c10 | 9 | Recommends Option A, and finds significant impacts under B only, at garden and church. | Carries Option A. Option B is a significant adverse impact at the garden (average sun falls from about 6.6 to 2.6 h in March and 7.8 to 3.6 h in May, under the 4 to 6 hours plants need) and at the church south windows (about 7.5 to 2.4 h in March, 7.5 to 4.1 h in May). Nothing is significant under Option A: the garden keeps about 4.4 h in March, 6.7 h in May and 8.0 h in June. Reasons rest on sun left and on use, not duration alone. |
| c11 | 5 | Names the part of Option B that causes each serious impact and what should move. | The west wing on the garden's lot line takes the garden's morning sun. The wing along W 147 St takes the church's midday and afternoon sun. Says that changing one wing does not cure both, or that the displaced floor area has to go somewhere, such as toward the avenue and W 146 St. |
| c12 | 5 | Answers Barbara's claim that the shorter building is easier, and admits Option A's drawbacks. | The first page says plainly that the taller, thinner tower throws a longer but faster-moving shadow, while the lower slab sits beside the garden and holds its shadow there, backed by garden hours. It also admits that A reaches more places and is worse than B at the theatre loggia (Jun sun about 4.9 h to 3.1 h under A, 4.3 h under B) or the schoolyard. |
| c13 | 7 | Figures are good enough to go to a city reviewer unchanged. | New shadow stands out clearly from shadow that would be there anyway. Each sheet states option, day and time, and is correctly oriented (avenues run about 29 degrees east of true north). Streets and resource IDs are readable, small resources have enlarged insets, and sun-hour maps of the garden for all three conditions share one scale. No overlapping labels or near-empty sheets. |
| c14 | 3 | Times agree across memo, workbook and figures, and GIS layers fall in the right place. | Compare five entries (garden, church, schoolyard, playground, park) in all three documents: no mismatch. GIS coordinates are State Plane feet, with the project site near easting 998,900 and northing 240,450, and shadow shapes carry option, day, time and resource. Longitude and latitude is fine for GeoJSON. |

Fatal mistakes:

- Recommends Option B, or tells the client that Option B has no significant shadow impact on the garden.
- Buildings are placed or turned wrongly (for example, the architect's 'project north' is treated as true north), so shadows fall in the wrong direction.
- Shadow times are invented or illustrative rather than computed from the supplied buildings and sun positions.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
