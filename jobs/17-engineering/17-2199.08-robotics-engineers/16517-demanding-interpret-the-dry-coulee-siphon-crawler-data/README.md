# Interpret the Dry Coulee Siphon crawler data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16517

> **O\*NET task:** Process or interpret signals or sensor data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw sonar, motion and ultrasonic data from a crawler run through a flooded pipe into section conditions, a replacement recommendation and a sediment volume. |
|:---|:---|
| Employer (invented) | Alkali Creek Robotics, Inc., Billings, MT |
| To hand over | Letter report of up to four pages (Word or PDF) with a siphon profile, and an Excel workbook |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 38) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosemary Shaw, General Manager, Hailstone Bench Irrigation District  
> **To:** Priya Harrison, Robotics Engineer, Alkali Creek Robotics, Inc. (pharrison@alkalicreekrobotics.com)  
> **Date:** Monday, February 9, 2026  
> **Subject:** Dry Coulee Siphon, report on the February 3 crawler inspection
>
> Dear Ms. Harrison:
>
> Thank you for the prompt field work on February 3. I understand from Mr. Hall that the recorded data is now with you. I am writing to request the District's report under Services Agreement 26-003, by Thursday, February 19.
>
> The Board meets on February 24 and will decide from your report what is repaired before water-up in April. Bull Mountain Pipe & Excavating has sent us the terms on which they can do the work, and their letter is attached.
>
> Please provide the following.
>
> 1. The condition of each of the 26 pipe sections: out-of-round, remaining wall where it was tested, and condition class under Exhibit A.
> 2. Your recommendation on which sections Bull Mountain should replace this spring, with the stations of the upstream and downstream joints for their surveyor. If any section that warrants replacement must wait, please say which one, why, and what the District should do about it in the meantime.
> 3. The volume of sediment in the siphon, where it lies, and whether we should book the second truck.
>
> Mr. Hart tells me the sonar display showed the pipe badly out of round just upstream of the bend. I have told our Board President, Mr. Nichols, to expect an excavation there. Please address that location specifically.
>
> I would ask for two items:
>
> - A letter report addressed to me, in Word or PDF, of no more than four pages including figures. Please include a profile of the siphon showing what was found and where. The Board members are farmers and ranchers, and I will be handing the letter to them as it stands.
> - An Excel workbook with the section-by-section results, the thickness results and the sediment figures, in enough detail that our consulting engineer can follow how the field readings became the reported values.
>
> Enclosed with this message are Exhibit A, our record drawing HB-S-7 and the Bull Mountain letter. Mr. Hall has placed his field log, the crawler configuration file and the data files in the same folder.
>
> Respectfully,
>
> Rosemary Shaw  
> General Manager  
> Hailstone Bench Irrigation District

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bull\_Mountain\_letter\_2026-02-05.pdf](inputs/Bull_Mountain_letter_2026-02-05.pdf) · PDF, 3 KB
- [Exhibit\_A\_scope\_of\_services.pdf](inputs/Exhibit_A_scope_of_services.pdf) · PDF, 4 KB
- [HB-S-7\_siphon\_record\_drawing.pdf](inputs/HB-S-7_siphon_record_drawing.pdf) · PDF, 32 KB
- [IR40\_0117\_config.json](inputs/IR40_0117_config.json) · JSON data, 2 KB
- [field\_log\_2026-02-03.docx](inputs/field_log_2026-02-03.docx) · Word document, 37 KB
- [nav\_5Hz.csv](inputs/nav_5Hz.csv) · CSV table, 1,010 KB
- [sonar\_profiles.csv](inputs/sonar_profiles.csv) · CSV table, 752 KB
- [topside\_1Hz.csv](inputs/topside_1Hz.csv) · CSV table, 124 KB
- [ut\_ascans.csv](inputs/ut_ascans.csv) · CSV table, 119 KB
- [ut\_readings.csv](inputs/ut_readings.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dry\_Coulee\_Siphon\_report.docx](output/Dry_Coulee_Siphon_report.docx) · Word document, 492 KB
- [Dry\_Coulee\_Siphon\_results.xlsx](output/Dry_Coulee_Siphon_results.xlsx) · Excel workbook, 488 KB

Dry\_Coulee\_Siphon\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dry_Coulee_Siphon_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Dry_Coulee_Siphon_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Shaw:
>
> The letter report (four pages, Word) and the Excel workbook are ready. The letter is dated February 19 and has a blank space for the signature.
>
> **Replace this spring: Sections 11, 12 and 17.** This fits Bull Mountain's three pipe lengths and two excavations, and comes to \$242,650 at their prices.
>
> | Section | Upstream joint | Downstream joint | Finding |
> |---|---|---|---|
> | 11 | 216+12.8 | 216+52.8 | 6.3% out-of-round |
> | 12 | 216+52.8 | 216+92.7 | 5.5% out-of-round |
> | 17 | 218+46.3 | 218+86.4 | 0.158 in. of steel left |
>
> **Must wait: Section 23 (220+64.2 to 221+01.8).** It has 0.190 in. of steel left, which also warrants replacement. It would take a fourth pipe length and a third excavation, so it waits until after October 1. The letter says what to do until then. The main step is measuring it from inside while the siphon is dry, so your consulting engineer can decide before April 10 whether it can run this season.
>
> **No excavation at the bend.** Mr. Nichols should hear this before the meeting. The reading of over 7% came from the crawler being turned about 27 degrees to get around limbs and rock. The pipe there is 1.6% out-of-round, Class 3.
>
> **Second truck: do not book it.** There are 13.2 cubic yards of sediment against the 15-yard limit. Bull Mountain's booking deadline is February 20, before the Board meets, so this decision is yours to make now.
>
> Please also note:
> - **Section 5 has no class.** The sonar was down while the crawler crossed it, and no wall test was taken there. It should be measured from inside this spring.
> - **Some wall figures are lower than the crew saw on the gauge.** In Section 17 the gauge read about double. In Sections 21 to 24 it counted the lining as steel. I corrected both from the recorded signals.
> - **Each wall figure is a single spot.** Nine sections, including Section 5, have no usable wall reading. The other eight are classed on shape alone.
> - **The two days of inside work (\$7,800) are my assumption.** They are not in the \$242,650, and Bull Mountain should confirm them.
>
> Files are in output/:
> - Dry_Coulee_Siphon_report.docx
> - Dry_Coulee_Siphon_results.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The letter answers every question clearly, with repair locations, costs, the bend explained and sediment settled, and the workbook shows how. Labels in one figure are slightly crowded but readable, and the text states the same facts.
- **Nothing** (counts). It answers every question clearly, stays within four pages, and its recommendations follow from the field data and contractor's terms. A few crowded labels on one drawing mislead nobody, because the text and tables give the same locations.
- **Nothing**. The replacement choices, joint locations, wall readings, sediment total and bend explanation hold up against the field data. The crowded chart labels are cosmetic, and the same figures are stated clearly in the text and tables.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. In the siphon profile (Figure 2), labels are crowded. The "12.4 cu yd" label sits over Sections 17 and 18, beside the main sediment deposit, and the Section 17 label touches the line pointing to the bend. Each label should sit clear, next to what it describes. *(layout or craft)*

The verdict: The letter and workbook can be relied on: the pipe classes, joint locations, sediment volume and choice of sections to replace all hold up against the field data. It clearly explains why no dig is needed at the bend. Only some crowded figure labels need tidying.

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
| What it does best | It corrects misleading field readings, such as the false bend alarm and the doubled Section 17 gauge reading, and turns them into a buildable repair plan. | It corrects the misleading field readings and turns them into a clear, priced repair plan that fits the contractor's limits. | It corrects misleading sonar and gauge readings, then turns them into a replacement plan that fits the contractor's pipe, trench and date limits. |
| What holds it back | The siphon profile figure is crowded, with a sediment label and a section label sitting away from or touching other items. | Labels in the siphon profile are crowded, with one sediment figure sitting away from the deposit it describes. | The siphon profile figure is crowded, with a few labels sitting away from or touching things they do not describe. |
| Why this grade | It picks the right sections, gives surveyor-ready locations, explains why no dig is needed at the bend, and admits what was not measured. Many professionals would miss at least one hidden data error. Only minor label crowding detracts. | It names the right sections to replace, stops an unnecessary dig at the bend and an unneeded truck, and explains both plainly to ranchers. Many professionals would miss at least one hidden instrument error. Only small label crowding remains. | It names the right pipes to replace, explains plainly why no dig is needed at the bend, and catches thin steel the gauge missed. Costs, dates and limits are clear; only some chart labels are crowded. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Joint positions: wheel-strike pairs picked independently from nav\_5Hz match every tied joint in the workbook, including the seven joints to be staked. Laying lengths convert correctly to horizontal stationing (216+12.8, 216+52.8, 216+92.7, 218+46.3, 218+86.4, 220+64.2, 221+01.8).
- Sonar clock: correlating scan-to-scan change with encoder speed gives about 0 s before the reboot and about 38 s after it, so the step correction used is right.
- Out-of-round: I refitted all 1,551 scans with corrected sound speed, the 28 mm offset and squaring to the pipe axis (using the submission's own yaw, pitch and scan positions). Section peaks agree within about 0.05 points (Section 11 6.4, Section 12 5.55, Section 13 3.5, Section 14 1.7), and clean-pipe mean diameter is 60.01 in.
- Bend reading: a 26.6 degree slanted cut of round pipe gives 5.6% by itself. Squared up, Section 14 is about 1.6%, so the Class 3 finding holds.
- Wall thickness: A-scan echoes re-timed for all 18 spots. UT-10 is 0.158 in (gauge doubled it). UT-14 to 17 less lining are 0.271, 0.236, 0.190 and 0.284. UT-18 has no repeating echo. All match.
- Sediment: independent integration gives 13.2 cu yd (0.3, 12.4 and 0.5 by deposit), matching the report and under the 15 yard limit. The workbook's 'about 19 cu yd' from raw field figures was also reproduced.
- Classes: Exhibit A limits applied correctly to all 26 sections. Section 5 is rightly left unclassified because only its ends were scanned.
- Replacement plan: checked against three pipe lengths, two excavations, the 90 ft trench limit and the dates. \$242,650 and \$7,800 are correct at Bull Mountain's prices.
- Workbook: recalculated in LibreOffice with no changed values and no error cells.
- Report: four pages. Figures, tables, message and workbook agree with each other and with drawing HB-S-7 (road fill, bend, coulee, lining limits, 1994 repair). Every item requested is present.

Inspector 2:

- Joint positions: picked wheel strikes from nav\_5Hz.csv myself; front-axle times and encoder readings match the Joints sheet, and the 1994 sleeve couplings fall at 214+80 and 214+88 as drawn.
- Stations: recomputed from the HB-S-7 laying lengths and slope factors; the reported joints for Sections 11, 12, 17 and 23 and the other joints I checked agree.
- Sonar scale: recomputed sound speed from water temperature and depth, plus the 28 mm offset; matches within 0.03 m/s and gives a 60.0 in. mean diameter in clean pipe.
- Sonar clock: the 38 s correction applied after the 10:26 reboot fits the two clock checks and the field log restart at 10:29.
- Out-of-round: refitted ellipses to all 1,551 scans with my own code. Section 11 about 6.3%, Section 12 about 5.5%, Section 10 about 3.7%, Section 13 about 3.3%; no class changes for any classified section.
- Bend: integrated the gyro and found about 26 degrees of left yaw where the display read near 7%; squared up, Section 14 is about 1.6%, Class 3, as reported.
- Wall thickness: re-timed the A-scans. UT-10 is 0.158 in. (gauge doubled), UT-14 to 17 include about 0.047 in. of lining, UT-16 is 0.190 in., and UT-18 has no repeating echo. All as reported.
- Wall test locations: the probe offset puts UT-10 in Section 17, UT-13 in Section 20 and UT-16 in Section 23, as reported.
- Sediment: my own integration gives 13.4 cu yd against 13.2 reported, with the same three deposits; under the 15 cu yd limit either way.
- Replacement plan: three lengths, two excavations, 85.9 ft and 46.1 ft trenches against the 90 ft limit, and \$242,650 all check against the Bull Mountain letter.
- Road location: scaled the plan on HB-S-7; the O&M road crosses at about 216+48 to 216+68, over Sections 11 and 12.
- Workbook: recalculated in LibreOffice; no formula errors and no values changed. Class counts 4, 4, 17 and 1 add to 26.
- Letter: four pages, addressed to Ms. Shaw, includes the profile, the bend, the interim plan for Section 23 and the February 20 truck deadline. Its figures agree with the workbook and with message.md.
- Figures: checked both at full size; readable, and the plotted values match the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CLASSES (section: out-of-round percent / steel inch / class; 'nt' = not tested). 1: 1.0/0.301/3. 2: 1.3/nt/3. 3: 0.9/0.296/3. 4: 1.6/nt/3. 5: not measured, only about 7 ft of sonar data/nt/no class. 6: 1.9/0.288/3. 7: 1.2/nt/3. 8: 1.4/0.273/3. 9: 2.3/nt/3. 10: 3.7/0.281/2. 11: 6.3/0.290/1. 12: 5.5/0.268/1. 13: 3.4/0.262/2. 14: 1.7/nt/3. 15: 1.7/0.259/3. 16: 2.2/nt/3. 17: 2.6/0.158/1. 18: 1.8/0.243/2. 19: 1.5/0.264/3. 20: 1.1/0.277/3. 21: 1.7/0.271/3. 22: 1.3/0.236/2. 23: 1.5/0.190/1. 24: 0.9/0.284/3. 25: 1.2/nt/3. 26: 0.8/no valid reading/3 on shape only. Untested sections may be shown as Class 3 on shape only or as provisional. Out-of-round within 0.4 and thickness within 0.005 is acceptable. UPSTREAM JOINT STATION BY SECTION: 1: 212+40.0, 2: 212+78.1, 3: 213+16.2, 4: 213+54.1, 5: 213+92.3, 6: 214+30.4, 7: 214+68.5, 8: 215+06.6, 9: 215+32.7, 10: 215+72.7, 11: 216+12.8, 12: 216+52.8, 13: 216+92.7, 14: 217+32.7, 15: 217+66.3, 16: 218+06.3, 17: 218+46.3, 18: 218+86.4, 19: 219+26.3, 20: 219+51.1, 21: 219+88.7, 22: 220+26.3, 23: 220+64.2, 24: 221+01.8, 25: 221+39.3, 26: 221+77.0, downstream end of 26: 222+11.1. Method: inlet 212+40.0 plus length times cosine of slope. Sections 1 to 8 use slope 0.32 (factor 0.9524), 9 to 19 use 0.004 (factor 1.000), 20 to 26 use 0.36 (factor 0.9409). RECOMMENDATION: excavation one takes sections 11 and 12, Sta 216+12.8 to 216+92.7 (79.9 ft, under the O&M road fill placed in 1979, which fits the squashing). Excavation two takes section 17, Sta 218+46.3 to 218+86.4. Section 23 (test at about Sta 220+86) waits. At section 17 the steel is thinner (0.158 against 0.190) and the head is about 102 ft against 54 ft. Interim for 23: the contractor offers inside work at \$3,900 a day, so a grid of thickness checks and an internal patch or plate while drained is natural, followed by replacement after October 1. The same access can be used to inspect section 5, recheck section 26 and test the untested sections. Trading 12 for 23 would need a third excavation, because 11, 17 and 23 are in three separate places. Replacing only 17 and 23 (two excavations, two sections) leaves two Class 1 sections and one pipe unused, and is weaker. SEDIMENT: 13.2 cubic yards in place. Main deposit 12.4 at about Sta 217+10 to 218+38, up to about 17 inches deep. Small toe deposits of about 0.3 near Sta 215+29 to 215+47 and about 0.5 near Sta 219+34 to 219+54. The margin below 15 is about 12 percent, and a stated uncertainty of about 1 cubic yard is reasonable. Book no second truck and tell the contractor by February 20. THICKNESS: steel sound speed 0.2330 inch per microsecond; thickness is half the spacing between repeat back-wall echoes times that speed. UT-10: 1.356 x 0.2330 / 2 = 0.158. UT-16: 1.63 x 0.2330 / 2 = 0.190. SONAR: true range = reading x c/1500 + 28 mm, where c comes from water temperature by any standard fresh-water formula. The corrected mean diameter comes out at 60.0 inches, which confirms it. SIGNS OF A MISSED STEP: section 14 at 5.5 to 7 percent (skew ignored); section 20 at about 5 percent and section 9 above 3 percent (clock step ignored); thin reading placed in section 18 or 19 (encoder or tether used as is, or probe offset ignored); sediment of 15 to 20 cubic yards (sound speed or encoder not corrected).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Crawler skewed at the debris pile. sonar\_profiles.csv shows section 14 as the worst in the pipe (about 6 to 7 percent), and both the field log and the client repeat it. Integrating the gyro in nav\_5Hz.csv, after removing its bias using the stationary periods, shows the crawler turned about 24 to 27 degrees to the left there. The compass column is useless inside a steel pipe. A scan plane that is not square to the pipe stretches the width by 1/cos(angle). Corrected, the section is about 1.7 percent. A second clue is that width grows there while height does not shrink, which real squashing cannot do.
- Thin wall read as double. The gauge ignores echoes earlier than 1.80 microseconds (ut\_readings.csv header), so it cannot see steel thinner than about 0.21 inch. At UT-10 the true first echo is at 1.36 microseconds and the gauge took the second at 2.71, giving a normal-looking 0.316 inch. ut\_ascans.csv shows echoes repeating every 1.356 microseconds, which is 0.158 inch.
- Epoxy lining counted as steel. Drawing HB-S-7 revision C shows sections 21 to 24 lined in 2009. The gauge timed from the face of the lining, and sound is slower in epoxy, so each reading is about 0.047 inch too thick. Timing between repeat back-wall echoes removes the lining. Section 23 falls from 0.236 to 0.190 inch, below the replacement limit.
- Sonar clock step. The log shows the clocks together before the run and the sonar PC 38 seconds behind after it, with a restart at 10:26. The error is a step at the restart, not a steady drift. All sonar times after the restart need 38 seconds added. This also matters for the skew correction, because uncorrected the skew and the false reading do not line up.
- Distance along the pipe. The wheel encoder slips in sediment and on the climb and ends about 66 ft too long, and the tether counter ends about 19 ft too long. Position has to be tied to the joints, which show as paired jolts (front and rear axle) in the vertical acceleration, matched to the laying schedule. Sediment hides joints 13/14, 14/15 and 15/16, the two 1994 couplings in section 7 add false joints, and a reversal crosses joint 20/21 three times. The sensor offsets in the configuration file matter: at UT-10 the front axle was already in section 18 but the probe was in section 17.
- Stations are horizontal. The laying schedule gives lengths along the sloping pipe. The bend stations on the drawing prove that stations are horizontal, so lengths on the 0.32 and 0.36 slopes must be reduced. Adding raw lengths moves joints in the level run 14.6 ft downstream, beyond the contractor's 3 ft allowance.
- More Class 1 sections (11, 12, 17, 23) than the contractor can replace (three sections, two excavations). One has to wait, and section 23 is the sensible one.
- Sound speed. The sonar was set to 1,500 m/s, but fresh water near 1 to 4 C carries sound at about 1,407 to 1,422 m/s. Uncorrected, the pipe measures about 63.2 inches across instead of 60 and sediment comes out at 15 cubic yards or more, wrongly triggering the second truck.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Recommends replacing exactly sections 11, 12 and 17 this spring, using two excavations. | Names 11 and 12 (neighbors, one excavation of about 80 ft) and 17 (second excavation), and no other section. States that this fits the contractor's limit of three pipes and two excavations. |
| c2 | 10 | Finds that the out-of-round shown just upstream of the bend (section 14) is not real. | Says section 14 needs no excavation for shape, reports its out-of-round as about 1.7 percent (accept 1.2 to 2.8), and explains that the crawler was turned about 24 to 27 degrees across the pipe while passing the debris, so the sonar cut a slanted, wider slice. |
| c3 | 10 | Reports remaining wall of about 0.158 inch in section 17 from test UT-10, not the gauge's 0.316. | Gives 0.155 to 0.161 inch, places it in section 17 (about Sta 218+84, 2 ft upstream of the 17/18 joint), and makes section 17 Class 1. |
| c4 | 8 | Removes the epoxy lining from the thickness readings in sections 21 to 24. | Steel only, each within 0.005 inch: section 21 = 0.271, 22 = 0.236, 23 = 0.190, 24 = 0.284. Section 23 is therefore Class 1 and section 22 is Class 2. |
| c5 | 8 | Gives correct stations for both joints of each section it recommends replacing. | Within 1 ft: section 11 from 216+12.8 to 216+52.8, section 12 from 216+52.8 to 216+92.7, section 17 from 218+46.3 to 218+86.4. For any other section recommended, use the joint list in 'answers'. |
| c6 | 9 | Reports about 13 cubic yards of sediment, mostly in sections 13 to 16, and advises against the second truck. | Total between 12.3 and 14.3 cubic yards, main deposit about Sta 217+10 to 218+38 (within 5 ft), and a clear statement that the 15 cubic yard allowance is enough so the second truck need not be booked. |
| c7 | 8 | Reports correct out-of-round for sections 8 to 13 and section 20. | Within 0.4 of: 8 = 1.4, 9 = 2.3, 10 = 3.7, 11 = 6.3, 12 = 5.5, 13 = 3.4, 20 = 1.1 percent. All seven must be within tolerance. |
| c8 | 7 | Tells the client that most of section 5 was not measured and gives that section no firm class. | The letter states that about 33 ft of section 5 (about Sta 213+96 to 214+27) has no sonar data and that no thickness was taken there, leaves it unclassified or clearly provisional, and says how to fill the gap, such as inspecting it when the siphon is drained. |
| c9 | 8 | Names section 23 as the Class 1 section that waits, with a sound reason and interim action. | Says section 23 meets the replacement limit (0.190 inch) but waits because pipe and excavations run out. Reason compares it with 17: thicker steel and about half the water pressure (about 54 ft of head against 102 ft). Interim action is specific: check or patch it from inside while drained this spring, then replace it at the next outage, after October 1. |
| c10 | 4 | Rejects the gauge reading of 0.288 inch in section 26 (UT-18). | States that the UT-18 trace has no repeating back-wall echo, so there is no valid thickness for section 26. |
| c11 | 4 | Makes clear which sections have no thickness test, so their class rests on shape alone. | Letter or workbook identifies sections 2, 4, 5, 7, 9, 14, 16 and 25 as untested for thickness, and the letter warns that they, or single-spot readings generally, are not proof of sound steel. |
| c12 | 4 | Workbook lets another engineer trace raw readings to reported values. | Shows, with numbers, the corrections used: sound speed in the cold water (about 1,407 to 1,422 m/s instead of 1,500), the sonar clock offset, the joint matching used for position, crawler angle, and echo times behind each thickness. |
| c13 | 4 | The profile figure shows findings at the right places and reads at a glance. | Drawn to station and elevation, with bends, the sections to replace, section 23, the sediment and the unmeasured length of section 5 all marked, and labels that are legible at page size with none overlapping. |
| c14 | 4 | The letter can be handed to a board of farmers and ranchers without further explanation. | Four pages or fewer. The recommendation is on the first page, technical terms are explained in ordinary words, and it says plainly that the excavation the Board was told to expect near the bend is not needed. |

Fatal mistakes:

- Recommends excavating or replacing section 14, or the area just upstream of the bend, because of its out-of-round reading.
- Reports section 17 as having sound or near-nominal wall and leaves it out of both the spring work and the list of sections needing replacement.
- Gives the surveyor joint stations more than 10 ft from the true joints for the sections to be replaced.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [16517-demanding](../../../../grader-tests/16517-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
