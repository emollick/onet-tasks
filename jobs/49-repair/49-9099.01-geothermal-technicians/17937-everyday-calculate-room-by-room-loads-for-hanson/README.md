# Calculate room-by-room loads for Hanson residence

[All jobs](../../../README.md) › [Repair](../../README.md) › [Geothermal Technicians](../README.md) › everyday assignment for O\*NET task 17937

> **O\*NET task:** Calculate heat loss and heat gain factors for residential properties to determine heating and cooling required by installed geothermal systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate room-by-room and whole-house heat loss and heat gain for a weatherized adobe home joining an electric cooperative's geothermal program, as an Excel workbook. |
|:---|:---|
| Employer (invented) | Cabresto Electric Cooperative, Inc., Questa, NM |
| To hand over | Excel workbook |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lawrence Vandenberg, Geothermal Services Supervisor <lvandenberg@cabrestoelectric.coop>  
> **To:** Geothermal Technician, Questa Service Center  
> **Date:** Tuesday, May 12, 2026, 8:14 AM  
> **Subject:** FW: Hanson residence, GS-2026-031: ready for load calculation
>
> Good morning,
>
> Please prepare the heat loss and heat gain calculation for the Hanson residence, as requested below. Follow GS-04, Revision 6, and provide the calculation record described in its Section 8 as one Excel workbook (.xlsx). Please keep the formulas live so that the figures can be traced.
>
> Calculate the house as it stands today. Where the weatherization completion record differs from the March site survey, the completion record governs.
>
> Yuki Novak will use your room loads for equipment selection and duct sizing, so neither of those is needed from you. Please send me the workbook by noon on Friday, May 15.
>
> Attached are the site survey, the floor plan, the completion record and GS-04.
>
> Respectfully,  
> Lawrence Vandenberg
>
> ---
>
> **From:** Monique Bryant, Member Services <mbryant@cabrestoelectric.coop>  
> **To:** Lawrence Vandenberg  
> **Cc:** Yuki Novak  
> **Date:** Monday, May 11, 2026, 3:42 PM  
> **Subject:** Hanson residence, GS-2026-031: ready for load calculation
>
> Dear Mr. Vandenberg,
>
> Ms. Emily Hanson of 47 Vallecito Lane, Questa, has signed the geothermal participation agreement. The weatherization work was accepted on April 21, and no further changes to the house are planned before the geothermal system is installed.
>
> May I ask that Geothermal Services calculate the heating and cooling loads for the home? Ms. Hanson reports that the primary bedroom has always been the coldest room in winter and the warmest on summer afternoons. She would like the new system to serve it properly, so we would be grateful for figures for each room as well as for the whole house.
>
> Thank you for your assistance.
>
> Sincerely,  
> Monique Bryant  
> Member Services Representative

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GS-04\_Rev6\_Heat\_Loss\_Heat\_Gain\_Standard.pdf](inputs/GS-04_Rev6_Heat_Loss_Heat_Gain_Standard.pdf) · PDF, 48 KB
- [GS-2026-031-A1\_Floor\_Plan.pdf](inputs/GS-2026-031-A1_Floor_Plan.pdf) · PDF, 36 KB
- [GS-2026-031\_Site\_Survey\_GS-11.xlsx](inputs/GS-2026-031_Site_Survey_GS-11.xlsx) · Excel workbook, 12 KB
- [LHP-26-058\_Weatherization\_Completion\_Record.pdf](inputs/LHP-26-058_Weatherization_Completion_Record.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GS-2026-031\_Hanson\_Load\_Calculation.xlsx](output/GS-2026-031_Hanson_Load_Calculation.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Mr. Vandenberg,
>
> The load calculation workbook for the Hanson residence is ready. It follows GS-04 Rev. 6 for the house as it stands after the April weatherization, and the formulas are live. I checked the room totals with a separate calculation, and they agree.
>
> | Btuh | Heating | Sensible cooling | Latent cooling |
> |---|---|---|---|
> | **House** | **34,200** | **10,800** | **800** |
> | Primary Bedroom | 5,580 | 1,940 | 0 |
>
> The Summary sheet prints on one page and shows all ten rooms and the house totals by component. No safety factor is included.
>
> **Primary Bedroom, for Ms. Novak**
> - **Supply:** The room carries 16% of the house heating load and 18% of the sensible cooling, but it has only 2 of the 15 existing supply registers (13%). Its heating load per square foot matches the Living Room's. Air delivery is therefore worth checking as part of the complaint.
> - **Afternoon heat:** The west window (W10) accounts for 929 of the room's 1,672 Btuh sensible cooling before ducts. GS-04 uses daily average sun and does not allow an afternoon adjustment. On clear afternoons the room's actual gain will be above 1,940 Btuh, so please allow for this in the air distribution.
> - **Not upgraded:** The room's two 1996 clear-glass windows were not replaced in April.
>
> **Judgments to confirm**
> - **Living Room west wall:** I counted only the south 6 ft as outdoor wall. The rest adjoins the addition.
> - **Wall above the addition ceiling:** The old adobe wall stands about 6 inches above the addition's lower ceiling. I left that strip out because the drawing calls the wall interior. If it faces the addition attic, it would add about 170 Btuh of heating for the whole house.
> - **Utility floor:** I calculated it as uninsulated, because the completion record says there was no room for batts. This helps make Utility the highest heating load per square foot in the house.
>
> The remaining assumptions, and a survey-to-completion-record comparison, are on the Design sheet. I left the "Prepared by" and "Reviewed by" lines blank for signature.
>
> The workbook is `output/GS-2026-031_Hanson_Load_Calculation.xlsx`.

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

- **Nothing**. The room and house figures follow the required standard, use the house's condition after the April improvements, and trace back to the source documents. The one-page summary and stated assumptions are ready for the equipment designer.
- **Nothing** (counts). The workbook follows the required standard, uses the house as it stands after the April work, gives correct figures for every room and the whole house, keeps formulas live, and includes the one-page summary requested.
- **Nothing**. Every room's heating and cooling figure follows the company standard, reflects the April improvements, and matches the plan and survey. Formulas are live, assumptions are stated, and the one-page summary is ready to pass on.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook correctly calculates heating and cooling for every room and the whole house, using the post-weatherization condition and the required standard. An independent recalculation matched its figures, its formulas are live, and no mistakes were found.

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
| What it does best | Every room load follows the standard correctly from post-weatherization conditions, with live formulas traceable from summary back to each wall and window. | Every room load traces through live formulas to the right standard factor, with the April weatherization changes correctly applied line by line. | Every room load traces through live formulas to the correct table value, with the April weatherization changes applied exactly where the completion record says. |
| What holds it back | The primary bedroom comfort complaint gets only a short note, and the detailed schedules print in very small type. | The note on the primary bedroom stops at figures and says little about why it runs cold or what the duct designer should watch. | The surface takeoff prints in very small type, and the primary bedroom comfort complaint gets only brief notes. |
| Why this grade | It avoids the traps in the files, such as the uninsulated utility floor, retained windows and garage walls. The totals are right, assumptions are stated, and the one-page summary is ready for the equipment designer to use. | The heating and cooling figures are right, the usual traps (uninsulated utility floor, garage walls, retained windows, partial west wall) are all handled, and the one-page summary and checks make it ready for equipment selection. | The figures match the standard, plan, survey and completion record, including the easily missed garage walls, uninsulated utility floor and shaded glass. Formulas are live, assumptions are stated, and the one-page summary is ready to use. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The heating and cooling figures follow the cooperative's standard, use the house as it stands after the April work, and trace back to the source documents. The few judgment calls are stated openly and barely affect the results.
- **Nothing** (counts). The heating and cooling figures follow the required standard, use the house's current condition, and add up for every room. Formulas are live, the summary fits one page, and judgment calls are stated openly with their small effect.
- **Nothing**. The room and house figures follow the cooperative's standard and use the house as it stands after April's work. Formulas are live, the summary fits one page, and the few judgment calls are stated and minor.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly calculates heating and cooling loads for every room and the whole house as it stands after the April weatherization. It follows the Cooperative's standard, keeps its formulas live and states its assumptions openly. No mistakes were found.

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
| What it does best | Every room load follows the standard correctly and traces through live formulas, with the April upgrades and tricky wall splits all handled properly. | Every load traces through live formulas to the standard's tables, with the April weatherization changes, split walls and overhang shading all handled correctly. | Every room load follows the standard correctly, including garage walls, the uninsulated utility floor and overhang shading, and each figure traces through live formulas. |
| What holds it back | The takeoff and multiplier sheets print very small, and a few minor judgments are left for the supervisor to confirm. | The detailed takeoff and room sheets are dense and print small, and a few notes in the message repeat what the workbook already says. | The HTM schedule prints very small, and a few minor judgment calls are left for the supervisor to confirm. |
| Why this grade | The figures I recalculated matched, the post-weatherization house was used throughout, and all four required record parts are there. It also explains the problem bedroom usefully. Most technicians would slip on at least one of the traps. | The room and house loads are right, the post-weatherization house is used throughout, and all four required record parts are there. It also explains the cold bedroom usefully. Most technicians would slip on at least one trap. | The heating and cooling figures are right for every room, the April upgrades are applied correctly, and the required record is complete. It also explains the cold bedroom usefully, which most technicians would not do. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all ten room loads in separate code from the survey, plan, completion record and GS-04. Heating, sensible and latent cooling match the workbook in every room and for the house (34,211 / 10,846 / 800 Btuh before rounding).
- Compared the GS-04 tables sheet with the standard: Tables 1 to 7 and 9 are correct. Table 8 carries the one-story column only, which is right for this house.
- Checked the post-weatherization inputs: R-49 attic, R-19 floor except Utility, R-8 sealed crawlspace ducts, new windows at U 0.28 / SHGC 0.27, steel door D2, and CFM50 1,480. All follow the completion record.
- Checked items left unchanged: W7 and W9 with storms, 1996 glass W10 to W12, 2011 low-e W1, W2 and SD1, R-38 and R-6 in the addition. All correct.
- Checked wall splits against the plan: Living Room west 6 ft outdoors, Kitchen east 10 ft outdoors and 5 ft to garage, Utility 15 ft to garage, slab edge 60 ft, gross outdoor wall 1,296 sq ft. All correct.
- Recalculated overhang shading: W1, W2 and W4 fully shaded, SD1 82.5%, W11 54.2%, none on gable or north windows. All correct.
- Traced formulas on Takeoff, Room loads and Summary: live, right ranges, and rounded only on Summary to 10 and 100 Btuh as GS-04 Section 8 requires.
- Checked infiltration, occupants, appliances and duct factors: ACF is applied, garage walls are excluded, latent infiltration is zero, and attic and crawlspace factors are on the right rooms.
- Checked message claims: 16% and 18% shares, 2 of 15 registers, 929 of 1,672 Btuh from W10, load per sq ft matching the Living Room, Utility highest per sq ft, and about 170 Btuh for the wall strip. All hold.
- Checked completeness against GS-04 Section 8 (a) to (d) and viewed page images 1 to 4 and 7: all parts are present, the Summary fits one page, and the pages viewed have nothing cut off.

Inspector 2:

- Independent room-by-room calculation in Python from GS-04, the survey, the plan and the completion record: all ten rooms match for heating and sensible cooling; house 34,211 and 10,846 Btuh, latent 800
- GS-04 Tables 1 to 9 as transcribed in the workbook: every value needed for this house matches the standard
- Post-weatherization conditions (R-49 attic, R-19 floor except Utility, R-8 sealed ducts, new windows W3-W6 and W8, retained W7 and W9, door D2, CFM50 1,480): all applied correctly
- Plan geometry (Living Room west wall 6 ft outdoors, Kitchen east wall 10 ft outdoors and 5 ft to garage, Utility to garage, slab edge 32/10/18 ft): correct
- Overhang shading: W1, W2 and W4 fully shaded, SD1 5.5 of 6.67 ft, W11 2.17 of 4 ft: correct
- Infiltration: 105.7 CFM winter and 52.9 CFM summer, shared over 1,296 sq ft of gross outdoor wall, with no share for garage walls: correct
- Internal gains, duct factors (0.09/0.04 and 0.12/0.16) and rounding to 10 and 100 Btuh: follow GS-04
- Formulas traced through HTM, Takeoff, Room loads and Summary: live, with correct references; all eight built-in checks are OK
- Section 8 items (a) to (d) are all present; the Summary prints on one page and the summary, design, HTM, takeoff and room-load pages show no cut-off content
- Message claims (16% and 18% shares, 2 of 15 registers, W10 at 929 of 1,672 Btuh, heating per sq ft equal to the Living Room, Utility highest, wall strip about 170 Btuh): hold up against the calculation

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. House heating load about 34,200 Btuh (34,211 unrounded), at 2 °F outdoors, 70 °F indoors (TD 68), including duct loss; about 21 Btuh per sq ft on 1,632 sq ft.
   - The work **agrees**
2. House cooling load about 10,800 Btuh sensible (10,846) plus 800 Btuh latent (4 occupants x 200; infiltration latent is zero because grains difference is -39) = about 11,600 Btuh total, at 85 °F outdoors, 75 °F indoors (TD 10).
   - The work **agrees**
3. Room heating, Btuh: Living Room 6,640; Kitchen / Dining 7,350; Hall 990; Bedroom 2 1,920; Bath 1 1,400; Bedroom 3 1,920; Utility / Laundry 4,450; Primary Bedroom 5,580; Primary Bath 1,620; Closet 2,360.
   - The work **agrees**
4. Room sensible cooling, Btuh: Living Room 1,870; Kitchen / Dining 3,500; Hall 1,040; Bedroom 2 300; Bath 1 260; Bedroom 3 300; Utility / Laundry 1,080; Primary Bedroom 1,940; Primary Bath 320; Closet 230. Latent: 400 each in Living Room and Kitchen / Dining.
   - The work **agrees**
5. Design infiltration from the April 17 test-out (1,480 CFM50, normal shielding, one story): 105.7 CFM winter, 52.9 CFM summer; 6,010 Btuh heating and 442 Btuh sensible cooling before duct load, shared over 1,296 sq ft of outdoor-facing wall.
   - The work **agrees**
6. Post-weatherization constructions apply: original house ceiling R-49 (U 0.020), crawlspace floor R-19 (U 0.048) except Utility uninsulated (U 0.250), W3/W4/W5/W6/W8 at U 0.28 SHGC 0.27, W7/W9 unchanged at U 0.72, D2 at U 0.20, crawlspace ducts 0.09/0.04, addition attic ducts unchanged at 0.12/0.16.
   - The work **agrees**
7. South overhang shading: W1, W2 and W4 fully shaded (N solar factor); SD1 82.5% shaded, cooling HTM 12.65; W11 54.2% shaded, cooling HTM 19.83. Unshaded west window W10 cooling HTM 46.45; skylight SK1 112.50.
   - The work **agrees**
8. Heating by component before ducts, Btuh: outdoor walls 7,739; garage walls 1,248; doors 1,273; glass 5,842; ceilings 2,385; floors and slab edge 6,655; infiltration 6,010; duct loss adds 3,059. D3 to the garage is counted with doors.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
