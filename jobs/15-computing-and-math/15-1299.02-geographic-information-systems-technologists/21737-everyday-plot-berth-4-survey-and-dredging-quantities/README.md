# Plot Berth 4 survey and dredging quantities

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21737

> **O\*NET task:** Create visual representations of geospatial data, using complex procedures such as analytical modeling, three-dimensional renderings, or plot creation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a harbor-bottom survey into a scaled plan, 21 cross sections and a 3D view of a ship berth, with a workbook of dredging volumes. |
|:---|:---|
| Employer (invented) | Upper Bay Port Authority, New York, NY |
| To hand over | PDF plot set (22 x 34 inch sheets) and Excel quantities workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jacqueline Grant, Director of Marine Operations, Dunmore Marine Terminals LLC  
> **To:** Jamal Murphy, GIS Technician, Survey & Geospatial Unit <jmurphy@ubpa-ny.org>  
> **Cc:** Frank Richards, Property Management <frichards@ubpa-ny.org>  
> **Date:** Monday, December 14, 2026, 8:52 AM  
> **Subject:** Berth 4 condition plots and quantities, survey HS-26-118
>
> Mr. Murphy,
>
> Mr. Richards tells me the November 19 survey of Berth 4 has been processed and that you will be preparing our plots under Exhibit D of the lease. They go into a bid package to three dredging contractors on Friday, so I need them by noon on Thursday, December 17.
>
> Please send two files.
>
> 1. A plot set, as one PDF of 22 x 34 inch sheets that print true to scale:
>    - Condition plan of the whole berth at 1 inch = 40 feet.
>    - Cross sections at every 50-foot station from 0+00 to 10+00. All 21, none skipped, on as many sheets as it takes to keep them readable.
>    - A 3D view of the bottom from the channel side, looking toward the wharf, with the required depth shown. My superintendents do not read contours, and they must be able to see where the high spots are and which bollards they lie off.
>
> 2. An Excel workbook of the quantities: required and overdepth, Area A and Area B separately, station by station with the end areas and volumes, and totals. The contractors will check the arithmetic, so leave the formulas live. Beside the totals, give the same volumes computed directly from the surface model and the percent difference. The lease figure is the average end area one.
>
> The end areas printed on the sections must match the workbook exactly. Last year two of them did not, and I spent a week answering questions about it.
>
> Your unit's plot standard applies. I have no changes to it.
>
> Jacqueline Grant  
> Dunmore Marine Terminals LLC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B4\_20261119\_MBES\_5FT\_MLLW.xyz](inputs/B4_20261119_MBES_5FT_MLLW.xyz) · XYZ file, 300 KB
- [Berth4\_Base\_SPLI.dxf](inputs/Berth4_Base_SPLI.dxf) · CAD drawing (DXF), 70 KB
- [HP-3\_Hydrographic\_Plot\_Standard.docx](inputs/HP-3_Hydrographic_Plot_Standard.docx) · Word document, 37 KB
- [HS-26-118\_Field\_Report.pdf](inputs/HS-26-118_Field_Report.pdf) · PDF, 6 KB
- [Lease\_BT-4-0417\_Exhibit\_D.pdf](inputs/Lease_BT-4-0417_Exhibit_D.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HS-26-118\_Berth4\_Condition\_Plots.pdf](output/HS-26-118_Berth4_Condition_Plots.pdf) · PDF, 4.7 MB
- [HS-26-118\_Berth4\_Quantities.xlsx](output/HS-26-118_Berth4_Quantities.xlsx) · Excel workbook, 83 KB

HS-26-118\_Berth4\_Condition\_Plots.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="HS-26-118_Berth4_Condition_Plots.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HS-26-118_Berth4_Condition_Plots.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> **To:** Jacqueline Grant  
> **Cc:** Frank Richards  
> **Subject:** RE: Berth 4 condition plots and quantities, survey HS-26-118
>
> Ms. Grant,
>
> The plot set and the quantities workbook for Berth 4 are ready. **The "Checked" box on all five sheets is blank.** Our standard requires a second person to review the plots and sign there, and that has not happened yet. Please don't put the set in Friday's bid package until it is signed.
>
> **Quantities (in-place cubic yards; average end area is the lease figure)**
>
> | | Average end area | Surface model | Difference |
> |---|---|---|---|
> | Area A required | 1,790 | 1,820 | -1.6% |
> | Area A overdepth | 5,629 | 5,646 | -0.3% |
> | Area B required | 184 | 181 | +1.3% |
> | Area B overdepth | 3,945 | 3,942 | +0.1% |
> | **Total** | **11,548** | **11,590** | **-0.4%** |
>
> **End areas:** The end areas on the sections were taken from the workbook. I then compared all 21 stations in the finished PDF against it, and every one matches.
>
> **What the contractors may ask about**
> - **Rounding:** The workbook rounds only what it displays. A volume reworked from the whole-number end areas can differ by up to about 5 cubic yards.
> - **Overdepth:** The lease counts overdepth across the full area. About 56% of it lies where the bottom already meets the required depth.
> - **Objects on the bottom:** Two objects inside the dredge limits stand above the required depth. The lease keeps both out of the quantities, so you may want to mention them in the bid documents.
>   - C-1 is a possible timber pile at 2+14, 41.7 ft deep.
>   - C-2 is a possible tire fender cluster at 4+86, 38.7 ft deep.
> - **No-data area:** A patch of about 34 x 25 ft near 5+75 in Area A was not sounded. It is hatched on the plan and interpolated for the volumes. No section crosses it, so the lease figures are not affected.
>
> **For your superintendents**
> - **High spots:** The worst are a mound off bollards B10 to B14 and the slope along the fenders off B1 to B4. Each rises up to 3.4 ft above the required depth.
> - **3D view direction:** The view faces the wharf, so Station 10+00 is on the left. On the plan it is on the right.
> - **Matching names:** Bollards B1 to B4 share names with the lease's dredge limit corners B1 to B4. The plan labels the bollards "Bollard B1" and so on.
>
> **Printing:** Print at 100% on 22 x 34 paper, with "fit to page" off. The sections are 1 inch = 20 feet horizontal and 1 inch = 4 feet vertical. The plot date is December 14.
>
> Jamal Murphy  
> Survey & Geospatial Unit
>
> Files are in output/:
> - HS-26-118_Berth4_Condition_Plots.pdf
> - HS-26-118_Berth4_Quantities.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 3 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Quantities hold up on recalculation and match the printed sections. The list stops one shallow strip early, but both the plan and 3D view color it orange past bollard B14. The missing contour lies outside the dredging area.
- **15 minutes** (counts). Quantities, cross sections and drawings are sound and match each other. But the list superintendents will rely on stops the shallow strip along the fenders 100 feet early, missing bollard B14, and showing this was an explicit requirement.
  - Extend high spot 3 to Station 10+00 and bollard B14 in the plan's table and the 3D view's label, then re-export the drawings. (15 minutes)
- **20 minutes**. Quantities, sections and plan colors are sound and can go to bidders. But the high spot list stops one bollard early, and the superintendents who cannot read contours depend on that list.
  - Extend high spot 3 along the fenders to Station 10+00 and bollard B14, in both the plan's table and the 3D view's label, then reissue the PDF. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The high spot table and 3D callouts end the wharf-side slope at Station 9+00, bollard B13. The bottom stays 1 to 1.7 ft too shallow along the fenders to Station 10+00, past B14, so superintendents relying on the list would miss that stretch. *(missing)*

Slips that would do no harm:

1. The plan leaves out the 38 ft depth contour beside the fenders, near Stations 0+30 to 1+75 and 7+05 to 7+65. The plot standard wants every 1 ft contour drawn and labeled. The strip is outside the dredge limits and its spot depths are shown. *(missing)*

The verdict: The quantities are sound, the formulas are live, and all 21 printed sections match the workbook. The one fault that matters is the high spot list, which omits the last 100 feet of too-shallow bottom along the wharf, off bollards B13 to B14.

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
| What it does best | Section end areas match the live-formula workbook exactly at all 21 stations, and my own recalculation from the raw survey gave practically the same volumes. | Quantities are right, formulas are live, and the end areas printed on all 21 sections come from the same figures as the workbook. | All 21 sections print end areas that match a live-formula workbook, which also checks the lease volumes against the surface model. |
| What holds it back | The high spot table and 3D callout stop the shallow fender slope at bollard B13, though it continues past B14 to Station 10+00. | The high spot list and 3D callouts stop the wharf-side slope at bollard B13, though shallow bottom continues past B14. | The high spot table and 3D callout stop the fender-side slope at bollard B13, though shallow bottom continues past B14. |
| Why this grade | Both files are ready for the bid package: quantities are right, drawings match them, and the 3D view is easy to read. One callout ends too early, but the coloring on the plan and 3D view still shows that stretch. | An independent recalculation gave nearly the same volumes, every requested sheet is there, and the 3D view ties high spots to bollards. One callout stops short, but the coloring still shows that shallow strip. | Everything requested is here, true to scale and ready to bid from, with quantities contractors can check. One high spot label stops short, but the plan, sections and 3D colors still show that shallow strip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The quantities, sections and coloring are sound and usable. But the high-spot list, made for superintendents who don't read contours, stops one shallow slope about 100 feet short, beside the ships' berth.
  - Correct high spot 3 in the plan's table and the 3D view label: the shallow slope beside the fenders runs to Station 10+00, past bollard B14, not 9+00. (20 minutes)
- **20 minutes** (counts). The quantities, sections and drawings are sound. But the high-spot list, which superintendents rely on to find shallow ground by bollard, stops one slope about 100 feet short and leaves out bollard B14.
  - Extend high spot 3, the shallow slope along the fenders, to Station 10+00 and bollard B14 in the plan's table and the 3D view label, then reissue the PDF. (20 minutes)
- **25 minutes**. Quantities, sections and drawings are sound and match each other. But the high-spot list, made for superintendents who cannot read contours, stops one shallow slope about 100 feet short, missing a bollard.
  - Correct high spot 3 in the plan's table and the 3D view label so it runs to Station 10+00, off bollard B14, then reissue the plot PDF. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The high-spot table and 3D callouts end the slope along the fenders at Station 9+00, off bollard B13. It actually continues to 10+00, past B14, still 1.1 to 1.8 ft too shallow. Superintendents relying on the list would miss it. *(missing)*

Slips that would do no harm:

1. The message and workbook say volumes reworked from the rounded end areas differ by up to about 5 cubic yards. The real differences reach 5.8 for Area A, 6.5 for the whole berth and 7.6 for combined overdepth. *(fact or figure)*
2. The plan leaves out the 38 ft depth contour, though the standard requires a line at every foot and the survey crosses 38 ft beside the fenders. The spot is just outside the dredge limits, so quantities are unaffected. *(missing)*
3. A thin patch at the outer edge of Area A, Station 0+00 to about 0+81, is up to 0.4 ft too shallow. It is colored orange on the plan but not numbered or listed, while lower patches are. *(missing)*

The verdict: The quantities are sound, the formulas are live, and all 21 printed sections match the workbook. The main fault is the high-spot list, which omits the last 100 feet of shallow ground along the fenders, past bollard B14.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | All 21 sections carry end areas that match a live-formula workbook, with the surface-model check set beside the lease totals. | All 21 section end areas match a live-formula workbook, and the 3D view ties numbered high spots to bollards for people who cannot read contours. | All 21 sections carry end areas matching a live-formula workbook, and the 3D view ties numbered high spots to bollards for people who cannot read contours. |
| What holds it back | The high-spot table and 3D callout stop the fender slope at Station 9+00, missing shallow bottom that runs on past bollard B14. | The high-spot list and 3D callout stop the shallow fender slope at bollard B13, though it continues past B14 to Station 10+00. | The high-spot table and 3D callout stop the fender slope at Station 9+00, though shallow bottom continues past bollard B14 to 10+00. |
| Why this grade | Everything requested is there, true to scale, and the numbers agree between drawings and workbook. One high spot is listed 100 feet too short, but the plan and 3D colors still show it. Most professionals would deliver less. | Everything requested is there, and the lease quantities are sound and checkable. One high-spot listing stops short, but the plan, sections and 3D coloring all show the missed stretch. Most professionals would deliver a less helpful set. | Everything requested is there, the lease quantities are sound, and sections match the workbook. One high-spot listing stops short, but the coloring on the plan and 3D view still shows that shallow strip. Most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the surface from the xyz file and recomputed all 21 stations: end areas agree within 1 sq ft. My average end area totals are A 1,789 / 5,633 and B 182 / 3,947 cu yd, against 1,790 / 5,629 and 184 / 3,945 submitted.
- Recomputed the surface-model volumes independently: A 1,821 / 5,647 and B 181 / 3,943 cu yd, matching the workbook within about 1 cu yd.
- Traced the workbook formulas: the station columns, strip widths, average end areas, volumes, totals and percent differences are live and correct.
- Compared the end areas printed on sheets 2 to 4 with the workbook: all 21 stations match.
- Checked sheet size and scale: 34 x 22 in; 1,000 ft of baseline measures 25 in, so 1 in = 40 ft is true. Text is at least about 0.10 in high.
- Checked plan soundings inside the limits: all 320 grid cells post the shoalest bin at its true position.
- Checked contact stations and offsets, bollard stations, limit coordinates, north arrow, no-data patch and the 56 percent overdepth statement: all correct.
- Checked the listed high spots 1 to 7 against the surface: depths, heights and locations are right, but the list is not complete.
- Checked the contour lines drawn on the plan against the surface: levels 39 to 47 are present; the 38 ft contour is absent.
- Reworked the volumes from the whole-number end areas: the differences exceed the stated 5 cu yd.
- Viewed all five sheets: sections look up-station with the wharf on the right, and the 3D view faces the wharf with 10+00 on the left, as stated.

Inspector 2:

- Rebuilt the surface from the XYZ file and cut all 21 sections: every required and overdepth end area matches the workbook to the nearest sq ft
- Average end area totals recomputed as 1,790 / 5,629 / 184 / 3,945, total about 11,547 cu yd: match
- Surface model volumes recomputed as 1,820 / 5,646 / 181 / 3,942 cu yd, and 56% of overdepth lies where the bottom already meets required depth: match
- Workbook recalculated in LibreOffice: formulas are live, no errors, same values
- End areas printed on sheets 2 to 4 compared with the workbook: match at all 21 stations
- Bottom lines on the 21 sections measured from the PDF: scale is right and the lines follow the surface
- Sheet size is 22 x 34 in; plan measures 1 in = 40 ft, sections 1 in = 20 ft horizontal and 1 in = 4 ft vertical
- 504 posted soundings: each is the shoalest bin in its cell of about 25 ft, at its true position
- Contact stations and offsets, bollard positions, dredge limits, no-data patch, north arrow and view direction: correct
- High spot table checked against the surface: listed peaks are right, but the list is incomplete
- Contours compared with the surface: levels are right, but the 38 ft contour is missing
- Volumes reworked from the rounded end areas to test the 'up to about 5' note: differences are slightly larger

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Area A required volume, average end area: about 1,788 cy (bottom above 42.0 ft, offsets 10-130, 21 sections from a TIN of the xyz file). Surface model: about 1,821 cy, about 2% higher.
   - The work **agrees**
2. Area A overdepth volume (42 to 44 ft, full area): about 5,632 cy by average end area; about 5,646 cy from the surface model.
   - The work **agrees**
3. Area B required volume (above 40.0 ft, offsets 130-210): about 183 cy by average end area; about 181 cy from the surface model.
   - The work **agrees**
4. Area B overdepth volume (40 to 42 ft): about 3,942 cy by average end area; about 3,943 cy from the surface model. All four average end area figures total about 11,545 cy. Other sound interpolation or sampling methods should land within about 1-2% (a few cy on Area B required).
   - The work **agrees**
5. Largest Area A required end area is at Sta 8+00, about 237 sq ft, with overdepth 240 sq ft (the full 120 x 2 ft prism). Sta 8+50 is about 194 and Sta 7+50 about 164. Largest Area B required end area is at Sta 4+50, about 40 sq ft.
   - The work **agrees**
6. Shoalest bin in Area A is 38.6 ft at about Sta 8+06, offset 87 (E 980272.5, N 187602.5), off bollards B11 to B12. Shoalest in Area B is 38.9 ft at about Sta 4+44, offset 184, off bollards B6 to B7. Other high ground: the south end of the pocket (Sta 0+00 to 1+00) and a strip along the wharf face.
   - The work **agrees**
7. Contacts plot at C-1 Sta 2+14 offset 41 (41.7 ft), C-2 Sta 4+86 offset 152 (38.7 ft), C-3 Sta 10+22 offset 96 (41.2 ft, outside the limits). They are labeled on the plan and excluded from quantities.
   - The work **agrees**
8. The no-data gap lies in Area A at about Sta 5+58 to 5+92, offset 61 to 86. It is hatched on the plan and interpolated across for quantities; no 50-ft section crosses it.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
