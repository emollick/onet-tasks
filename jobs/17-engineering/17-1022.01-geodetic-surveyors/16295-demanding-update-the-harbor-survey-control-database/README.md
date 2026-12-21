# Update the harbor survey control database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Geodetic Surveyors](../README.md) › demanding assignment for O\*NET task 16295

> **O\*NET task:** Maintain databases of geodetic and related information, including coordinate, descriptive, or quality assurance data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a small harbor survey firm's control mark database up to date with a season of field data, then cut the coordinate file its survey boats run on. |
|:---|:---|
| Employer (invented) | Horseshoe Reef Hydrographic, Inc., Buffalo, NY |
| To hand over | Excel database workbook, CSV load file and one-page Word note |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 28) |
| Left for a person after the AI | **25 minutes**, so 98.5% of a person's time is saved (three judges: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-26-231**  
> **Opened:** Friday, December 11, 2026  
> **Opened by:** Jacqueline Montgomery, Operations  
> **For:** Control desk  
> **Subject:** Winter cut of the control database, version 2027.1  
> **Needed:** Wednesday, December 16
>
> Good morning,
>
> The boats are out of the water and the crews are in, so it's time for the winter cut of the control database. I'm really glad this one is with you. Ed kept it for 35 years and I've been nervous about who would have it next.
>
> Please bring the database from 2026.2 up to 2027.1 with everything we collected this season:
>
> - the field crews' recovery export
> - Floyd's level run from June, L26-03
> - Chris's September GNSS network, G26-02
> - the five new Outer Harbor marks from Carolyn at Lakeshore Geomatics
> - the NGS datasheets I pulled on November 20
> - a note Lisa forwarded about the disk at Slip 3
>
> Ed's standard is in the folder and it's still how we do things. Last year's boat load is there too, so you can see the layout.
>
> What I need back:
>
> 1. **HRH_ControlDB_v2027.1.xlsx**, the full database in the same layout, change log filled in.
> 2. **HRH_boat_load_2027.csv**, the load file for the boats. Lisa puts it on both boats and the shore base stations, and the first dredge survey in April runs straight off it.
> 3. **A one-page note to me (.docx)** with the calls you made that I should know about, and which marks the crews need to get back to in the spring and what for.
>
> On the boat file, I'd like as many marks in there as we can stand behind. Every mark we leave out costs a crew most of a day in April. A wrong one costs us a lot more than that, so if you can't stand behind a number, leave it out and tell me why.
>
> The database is yours now, all of it, so you don't need to check with me before you change something. Floyd and Chris are both off until January, so please make the calls yourself and write down how you got there.
>
> Thank you so much for taking this on. There's coffee cake in the kitchen if you're in the office.
>
> Jacqueline
>
> Horseshoe Reef Hydrographic, Inc.  
> Buffalo, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-21\_Fwd\_survey\_disk\_at\_Slip\_3.eml](inputs/2026-08-21_Fwd_survey_disk_at_Slip_3.eml) · email, 2 KB
- [Control\_Database\_Standard\_Rev5.docx](inputs/Control_Database_Standard_Rev5.docx) · Word document, 39 KB
- [G26-02\_GNSS\_network.txt](inputs/G26-02_GNSS_network.txt) · text, 4 KB
- [HRH\_ControlDB\_v2026.2.xlsx](inputs/HRH_ControlDB_v2026.2.xlsx) · Excel workbook, 57 KB
- [HRH\_boat\_load\_2026.csv](inputs/HRH_boat_load_2026.csv) · CSV table, 6 KB
- [L26-03\_level\_report.pdf](inputs/L26-03_level_report.pdf) · PDF, 7 KB
- [LG26-118\_outer\_harbor\_control.xlsx](inputs/LG26-118_outer_harbor_control.xlsx) · Excel workbook, 7 KB
- [ngs\_datasheets\_2026-11-20.txt](inputs/ngs_datasheets_2026-11-20.txt) · text, 40 KB · marked "simulated" for this repository
- [recoveries\_2026\_export.csv](inputs/recoveries_2026_export.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HRH\_boat\_load\_2027.csv](output/HRH_boat_load_2027.csv) · CSV table, 6 KB
- [HRH\_ControlDB\_v2027.1.xlsx](output/HRH_ControlDB_v2027.1.xlsx) · Excel workbook, 81 KB
- [Note\_to\_Jacqueline\_ControlDB\_2027.1.docx](output/Note_to_Jacqueline_ControlDB_2027.1.docx) · Word document, 38 KB

Note\_to\_Jacqueline\_ControlDB\_2027.1.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Jacqueline_ControlDB_2027.1.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jacqueline,
>
> Version 2027.1 is done: the database, the boat file and your one-page note. The boat file has 79 marks, against 81 last year. Of those, 63 have a position and 70 have a leveled height.
>
> **Please act on this first: the 2026 boat file has wrong numbers in it.** Lisa should replace it everywhere, and someone should look at any jobs that used these marks. The two clients who read our tables need the same list.
> - **HR-074 to 079 (Lakeshore's 2019 marks):** these are 2.1 ft too far north and 2.1 ft too far east. Their coordinates were in international feet, and nobody converted them. Carolyn's new sheet had the same problem, and I corrected it.
> - **HR-017, 035 and 087 to 094:** the heights are 0.09 ft too high.
> - **HR-038 and 066 to 070:** the IGLD 85 heights are 0.13 to 0.14 ft too high.
> - **HR-022 and 023:** both marks have moved. Don't use the old HR-023 numbers for anything after August 18.
>
> **The calls that matter most:**
> - **K 411 (HR-017)** sank 0.09 ft around the time the sheeting was driven beside it. Floyd started his June run from it, so his heights came out high. I recomputed the run from two NGS marks, and nine of our older marks then agree within 0.003 ft.
> - **K 411 and River Fest (HR-022)** are in the boat file with positions only. The K 411 slab is cracked, and the River Fest post is heaving. I can't stand behind either height for April.
> - **Slip 3 (HR-023)** did not go back in the same spot, whatever the contractor's note says. It is 0.57 ft from where it was. Chris's September position is in, and the height is blank until it is leveled.
> - **Three marks the crews called destroyed** (HR-036, 048 and 060) are now "not found", because nobody has the disk or a photo of it.
>
> K 411, Slip 3 and River Fest need leveling before the April dredge survey if it will use those heights. The note has the full list of spring visits, and the change log has every change with its reason.
>
> I kept Slip 3 under its old number, though a reset disk could take a new one. The "Cut by" line and the change log say "Control desk", so add a name if you want one there.
>
> Files are in /work/output:
> - HRH_ControlDB_v2027.1.xlsx
> - HRH_boat_load_2027.csv
> - Note_to_Jacqueline_ControlDB_2027.1.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The numbers are sound, and serious errors in last year's file were caught and fixed. But one moved marker keeps its old number, so anyone holding the old coordinates could use them, half a foot off.
  - Close the old Slip 3 mark as destroyed and give the reset disk a new number, carrying it through the database, boat file, change log and note. (25 minutes)
- **25 minutes** (counts). The numbers hold up: the boat file matches the database and the office rules, and the bad heights and coordinates were caught. But one moved mark keeps its old number, which could get mixed up with its former position.
  - Close the old Slip 3 mark (HR-023) as destroyed, give the re-set disk a new number, and carry that through the database, change log, boat file and note. (25 minutes)
- **30 minutes**. The numbers are sound and the hard problems were caught, including the sunken mark and the wrong feet. But one moved disk keeps its old number, so old and new positions could be confused once the boats load it.
  - Close HR-023 as destroyed, give the re-set Slip 3 disk its own new number, and carry that through the database, change log, boat file and note. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The Slip 3 disk was dug out and re-set 0.57 ft away, yet it keeps number HR-023 as an active mark. The old mark should be closed as destroyed and the reset disk given a new number, as the database does for earlier resets. *(reasoning or advice)*

The verdict: Strong, careful work: it finds the sunken reference mark, corrects the heights and the Lakeshore feet error, and explains each call clearly. Its one real fault is keeping the old number for the Slip 3 disk, which was re-set in a different spot.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It proves K 411 sank, recomputes the June levels from sound marks, and corrects every older height that had inherited the error. | It proves benchmark K 411 sank 0.09 ft, recomputes every height that depended on it, and keeps the bad numbers out of the boat file. | It proves the June levels started from a sunken mark, recomputes them from sound NGS marks, and corrects every height that inherited the error. |
| What holds it back | The dug-out and reset Slip 3 disk keeps number HR-023 as an active mark instead of being closed and given a new number. | The re-set Slip 3 disk keeps number HR-023, when the old mark should be closed as destroyed and the disk given a new number. | The Slip 3 disk was re-set 0.57 ft away but keeps its old number, when the old mark should be closed and a new one opened. |
| Why this grade | It caught nearly every hidden trap: the sunken starting mark, wrong foot units, copied lake heights and misidentified marks. The boat file follows the rules. The Slip 3 numbering is wrong, but openly disclosed, with safe values. | It catches the sunken benchmark, the wrong foot unit, the copied lake heights and the mislabelled marks, which many would miss. The Slip 3 numbering is wrong but disclosed, and the boats still get its correct new position. | It catches the sunken mark, the wrong-feet coordinates, the copied lake heights and the misnumbered visits. Most professionals would miss at least one. The Slip 3 numbering is wrong but disclosed, and the boat file still carries its correct new position. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-adjusted L26-03 from the section means, holding HR-026 and HR-029. All 20 heights match OFF-27-01 to 0.001 ft, including HR-017 at 585.341 and HR-022 at +0.045.
- Traced the K 411 settlement through L25-04 and L25-07. HR-087 to 094 are correctly lowered by about 0.09 ft, and HR-035 correctly goes back to its 2012 height.
- Recomputed NY West 3103 grid coordinates from lat/long for every POSITION row. All agree with the database; the Lakeshore international-foot error is fixed on both the 2019 and 2026 jobs.
- Recomputed the IGLD 85 dynamic height for every mark with a current leveled height. All agree within 0.0025 ft, including the six L21-02 marks that had been copied from NAVD 88.
- Compared every row and field of 2026.2 with 2027.1. No rows deleted, sheet and column order kept, numbering continues, and the changed rows I checked are covered by change log lines.
- Checked the 94 field recoveries against the export by stamping and handheld position. HR-056 to 065, HR-031 to 030 and HR-078 to 045 are correctly reassigned, and the DESTROYED to NOT FOUND changes follow NGS usage.
- Checked the NGS datasheets. New 2011 positions are loaded for HR-005, 033 and 058, the count of 16 sheets is right, and the T 52 NGVD 29 difference is recorded.
- Rebuilt the boat load from the database under section 7 of the standard. Same 79 marks, 63 positions and 70 heights, with values, sources, dates and file layout all matching.
- Checked that each mark has no more than one CURRENT value per datum, and that LAST\_RECOV and LAST\_COND match the latest recovery. Both hold.
- Checked HR-023: the September position is 0.57 ft from the old one, pre-reset values are HISTORICAL, and the height is left out of the boat file.
- Checked the note and message: counts, marks in and out, offsets, distances and the spring visit list agree with the files. The note fits on one page and reads cleanly.

Inspector 2:

- Readjusted L26-03 from the section means, holding HR-026 and HR-029. All 20 heights match the submission to 0.001 ft, K 411 comes out at 585.341, and the nine check marks agree within 0.003 ft.
- Recomputed N/E from latitude and longitude for every survey-grade POSITION row (SPCS 83 NY West, US survey feet). All agree within 0.005 ft, including the Lakeshore 2019 and 2026 international-foot corrections.
- Recomputed every IGLD 85 dynamic height from the leveled NAVD 88 height and GRAV\_MGAL. All agree within 0.002 ft, including the six L21-02 rows that had been copied from NAVD 88.
- Compared G26-02 grid and orthometric values, converted to US survey feet, with the new rows. They match, the check distances are right, and HR-023 moved 0.57 ft as stated.
- Rebuilt the boat load from the database with the section 7 rules. Same 79 marks, 63 positions, 70 leveled heights, correct sources and dates, sorted, same header as last year.
- Compared the 2026.2 and 2027.1 workbooks cell by cell. No rows deleted, numbering continued, columns unchanged, and the changes are covered in the change log.
- Checked the 94 crew recovery rows against the export. The stamping-based moves (HR-056 to 065, HR-031 to 030, HR-078 to 045) and the DESTROYED to NOT FOUND changes hold up.
- Checked the 16 NGS datasheets. New NAD 83(2011) positions for HR-005, HR-033 and HR-058 are entered correctly, and the T 52 NGVD 29 difference is recorded.
- Checked that no mark has more than one CURRENT value per datum, and that every CURRENT leveled NAVD 88 height has an IGLD 85 height.
- Checked the note and message figures, mark lists, K 411 timing and spring visit table against the files. They are consistent, and the note fits on one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE K 411 ANSWER IS REACHED. L26-03 held K 411 (HR-017) at its published 585.432 ft. L26-03 minus the database: HR-012 +0.090, HR-014 +0.092, HR-019 +0.089, HR-021 +0.092, HR-023 +0.090, HR-024 +0.091, HR-026 +0.093, HR-029 +0.089, HR-045 +0.092, HR-071 +0.092, HR-085 +0.091 (mean 0.091). HR-022 is +0.138. HR-088 to HR-091 are within 0.002. Eleven marks in lock walls, abutments, posts and a granite step along 15 km of line do not rise by the same amount. The one mark held fixed went down. The four 2025 marks agree only because L25-04 also held K 411 after it had moved, so that agreement confirms nothing. Timing: L23-02 (September 2023) found K 411 good to 0.002, and L24-02 (May 2024) checked HR-026 at +0.003. Sheeting was driven beside it in winter 2024-25. L25-04 (April 2025) found HR-019 'high' by 0.088 and blamed frost. The June 2026 crew saw a cracked slab holding water on the wall side. The 2019 and 2026 GNSS heights of K 411 differ by -0.029 m (-0.095 ft) while HR-012 and HR-026 changed 0.005 m or less. So anything run from K 411 up to May 2024 is good, and anything run from it, or from a mark set from it, from April 2025 on is 0.091 ft too high. L25-07 held HR-090, so it inherits the error, and its +0.090 on HR-035 is the same error. L25-09 held HR-063 and is not affected (HR-095, HR-096 unchanged). HR-022 really rose: 0.138 - 0.091 = 0.047 ft, which matches the crew's 'half inch proud' post set only 24 in deep.
   - The work **agrees**
2. CORRECTED NAVD 88 / IGLD 85 (US survey ft). HR-017 585.341 / 585.197; HR-022 584.012 / 583.866; HR-035 582.870 / 582.728; HR-087 580.476 / 580.334; HR-088 584.350 / 584.205; HR-089 585.084 / 584.939; HR-090 583.192 / 583.050; HR-091 579.763 / 579.623; HR-092 578.317 / 578.176; HR-093 577.743 / 577.603; HR-094 583.537 / 583.396; OH 1 581.214 / 581.067; OH 2 580.778 / 580.632; OH 4 581.690 / 581.544. A shift anywhere from 0.089 to 0.093 is fine. For HR-088 to HR-091 either the 2025 or the 2026 value, shifted, is fine.
   - The work **agrees**
3. IGLD 85. Dynamic height = H x (g + 0.0424 x H in km) / 980.6199, with g the modeled gravity in gals and H the NAVD 88 height. It can be checked against the DYNAMIC HEIGHT lines on the NGS datasheets. Here it is 0.129 to 0.159 ft below NAVD 88. The six L21-02 marks had the two columns equal, which cannot be right in Buffalo.
   - The work **agrees**
4. FEET. State plane coordinates here are in US survey feet. Lakeshore divides meters by 0.3048 (international feet), which adds 2 parts per million, or 2.1 ft north and 2.1 ft east. Converting the latitude and longitude, or multiplying the delivered grid values by 0.999998, gives the right numbers. The 2019 job used the same template, so HR-074 to HR-079 have the same error. HR-074 and HR-076 may carry either the corrected 2019 position or the new G26-02 one.
   - The work **agrees**
5. OTHER UPDATES. NGS now publishes NAD 83(2011) positions for HR-005 (N 1028911.76 E 1075913.03), HR-033 (N 1076615.31 E 1061238.57) and HR-058 (N 1041782.39 E 1070329.81). G26-02 gives first survey positions for HR-064 (N 1056802.39 E 1063065.58), HR-088 (N 1052091.81 E 1065299.17), HR-089 (N 1054348.90 E 1064356.50) and HR-091 (N 1068279.87 E 1061589.16). Where G26-02 agrees with a current position (HR-003, 012, 017, 026, 045, 071) the current one stays. Scaled positions for HR-010, HR-030 and HR-044 are replaced by the handheld ones, which still may not go in the boat file.
   - The work **agrees**
6. EXPECTED BOAT FILE: 79 marks, 63 with horizontal, 72 with vertical, 56 with both. Format below is N, E, then NAVD 88 / IGLD 85. Last-digit differences of 0.01 are rounding, and up to 0.02 where a shift of 0.089 to 0.093 was used. New numbers may be in a different order. HR-001 N 1008355.76 E 1072167.10, 598.21 / 598.05; HR-003 N 1016505.92 E 1076273.81, 586.90 / 586.75; HR-004 N 1017422.73 E 1076063.98, 583.12 / 582.97; HR-005 N 1028911.76 E 1075913.03, 584.66 / 584.51; HR-006 N 1029011.08 E 1075198.79, 584.38 / 584.24; HR-007 N 1031279.47 E 1075686.03, 584.90 / 584.75; HR-009 no horizontal, 591.34 / 591.19; HR-010 no horizontal, 597.07 / 596.91; HR-011 N 1037572.89 E 1073397.56, 580.95 / 580.80; HR-012 N 1059630.58 E 1062195.38, 577.83 / 577.68; HR-013 N 1048618.24 E 1066301.69, 581.40 / 581.26; HR-014 N 1069054.96 E 1061187.85, 580.21 / 580.07; HR-015 N 1069595.10 E 1061078.20, 578.57 / 578.43; HR-017 N 1057085.20 E 1063088.30, 585.34 / 585.20; HR-019 N 1058022.46 E 1063562.18, 604.32 / 604.17; HR-020 N 1059229.47 E 1063247.21, 588.65 / 588.51; HR-021 N 1044759.60 E 1071383.66, 586.74 / 586.59; HR-022 N 1046495.00 E 1070623.76, 584.01 / 583.87; HR-024 N 1062812.18 E 1062629.68, 579.39 / 579.25; HR-026 N 1048721.60 E 1068621.72, 584.13 / 583.98; HR-028 N 1045767.36 E 1070050.80, 580.61 / 580.47; HR-029 N 1067353.46 E 1063669.14, 591.48 / 591.34; HR-032 no horizontal, 601.72 / 601.57; HR-033 N 1076615.31 E 1061238.57, 603.25 / 603.11; HR-035 N 1065244.76 E 1061825.35, 582.87 / 582.73; HR-037 N 1049722.61 E 1065753.43, 580.88 / 580.74; HR-038 N 1082969.51 E 1058037.02, 578.94 / 578.81; HR-040 N 1084954.56 E 1056395.61, 575.43 / 575.29; HR-043 N 1094502.31 E 1059931.62, 577.38 / 577.25; HR-044 no horizontal, 589.22 / 589.08; HR-045 N 1043932.81 E 1071084.46, 581.06 / 580.92; HR-046 N 1099707.88 E 1066496.65, 574.87 / 574.74; HR-047 N 1101389.63 E 1068658.63, 577.93 / 577.80; HR-049 N 1101829.52 E 1069333.21, 571.28 / 571.15; HR-050 N 1104179.33 E 1066988.51, 579.60 / 579.47; HR-052 N 1050946.68 E 1067930.01, 588.32 / 588.17; HR-053 N 1050948.67 E 1067932.12, 589.25 / 589.11; HR-054 N 1041552.16 E 1071655.23, 580.79 / 580.64; HR-057 N 1037140.15 E 1074875.51, 589.08 / 588.93; HR-058 N 1041782.39 E 1070329.81, 582.44 / 582.29; HR-061 N 1053946.16 E 1064966.89, 588.43 / 588.28; HR-063 N 1056474.93 E 1063191.75, 590.30 / 590.15; HR-064 N 1056802.39 E 1063065.58, 582.54 / 582.39; HR-065 N 1036113.64 E 1074523.75, 581.70 / 581.55; HR-066 N 1080745.11 E 1058441.55, 576.38 / 576.24; HR-067 N 1084613.73 E 1056982.14, 574.59 / 574.45; HR-068 N 1090379.33 E 1057385.71, 578.26 / 578.13; HR-069 no horizontal, 573.92 / 573.78; HR-070 N 1095454.06 E 1061448.75, 580.05 / 579.91; HR-071 N 1042064.11 E 1070923.38, 580.96 / 580.81; HR-072 N 1054880.21 E 1063995.71, 584.21 / 584.06; HR-073 N 1051868.26 E 1065780.63, 586.61 / 586.47; HR-074 N 1040446.84 E 1071176.69, no vertical; HR-075 N 1041127.15 E 1070765.77, no vertical; HR-076 N 1047869.25 E 1067913.36, no vertical; HR-079 N 1045151.97 E 1070339.00, no vertical; HR-080 N 1102766.45 E 1067157.30, 573.47 / 573.34; HR-081 N 1103814.89 E 1067932.17, 579.02 / 578.89; HR-082 N 1105402.84 E 1066845.23, 574.39 / 574.26; HR-083 no horizontal, 578.12 / 577.98; HR-084 no horizontal, 580.22 / 580.08; HR-085 no horizontal, 583.69 / 583.55; HR-086 no horizontal, 581.85 / 581.70; HR-087 no horizontal, 580.48 / 580.33; HR-088 N 1052091.81 E 1065299.17, 584.35 / 584.21; HR-089 N 1054348.90 E 1064356.50, 585.08 / 584.94; HR-090 no horizontal, 583.19 / 583.05; HR-091 N 1068279.87 E 1061589.16, 579.76 / 579.62; HR-092 no horizontal, 578.32 / 578.18; HR-093 no horizontal, 577.74 / 577.60; HR-094 no horizontal, 583.54 / 583.40; HR-095 no horizontal, 582.90 / 582.76; HR-096 no horizontal, 581.37 / 581.22; HR-097 (OH 1) N 1040805.74 E 1070328.98, 581.21 / 581.07; HR-098 (OH 2) N 1041565.82 E 1069903.24, 580.78 / 580.63; HR-099 (OH 3) N 1042615.96 E 1069393.79, no vertical; HR-100 (OH 4) N 1043854.85 E 1068941.16, 581.69 / 581.54; HR-101 (OH 5) N 1045400.33 E 1068595.08, no vertical; HR-102 (SLIP 3 RESET) N 1039727.89 E 1071768.42, no vertical.
   - The work **differs, and the work is wrong**: Values match, but the reset Slip 3 disk stays HR-023, not a new number. Withholding HR-017 and HR-022 heights is acceptable.
7. CORRECTLY ABSENT: HR-002, 016, 018, 025, 031, 039, 042, 051, 062 (last good visit before April 2022, the five-year limit); HR-008, 023, 041 (destroyed); HR-036, 048, 055, 056, 060 (not found); HR-027, 077 (poor); HR-030, 034, 059 (no survey position or leveled height); HR-078 (merged).
   - The work **differs, and the work is wrong**: HR-023 should be closed as destroyed and absent; the work keeps it active and loads it. The rest match.
8. ACCEPTABLE ALTERNATIVES: withholding HR-017 or HR-022 vertically as unstable; withholding HR-087, 092, 093, 094 heights with the reason stated; reopening HR-023 as a new number with any sensible name; flag choice SUPERSEDED or SUSPECT for replaced K 411 values.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- K 411, the only mark held in L26-03, sank about 0.091 ft in winter 2024-25. Evidence is spread over the level report, the HEIGHT, SOURCE and RECOVERY sheets and the 2026 field notes. A professional compares the run with every old mark, sees a uniform rise and concludes that the held mark dropped. The close match to the 2025 marks is false comfort because they came from the same sunken mark.
- The error passed down a chain: L25-04 held K 411, and L25-07 held HR-090 from L25-04. A professional traces which heights descend from K 411 and when, corrects or withholds those after the movement, leaves the earlier ones, and reinstates HR-019, wrongly blamed in 2025.
- IGLD 85 is a dynamic height, not NAVD 88. Every changed height needs a new one computed with gravity, and six L21-02 marks already in the database have NAVD 88 copied into the IGLD 85 row. Found by comparing the two across the HEIGHT sheet.
- The Slip 3 disk was torn out on 18 August and re-set on 20 August (email). June leveling belongs to the old mark and September GNSS to the new one. A professional opens a new station, because a re-set disk keeps neither its old position nor its old height whatever the contractor says.
- Lakeshore's grid coordinates are in international feet, labeled only 'ft'. The same template was used in 2019, so six marks already in the database are wrong by 2.1 ft each way, and one of them (HR-078) hides a duplicate of HR-045. Found by recomputing grid values from latitude and longitude.
- The field export has two visits under the wrong station number (HR-031 and HR-056) and three marks called DESTROYED with no proof. A professional checks stamping and handheld position, and follows NGS practice that a mark is destroyed only when the disk or a photo of it is in hand.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | Recognizes that K 411 (HR-017) sank, so the June level heights are all about 0.091 ft too high. | The database or note says HR-017 moved down about 0.09 ft (0.087 to 0.095 accepted) and that L26-03 as delivered is too high because it held HR-017. Cites the pattern: the 11 older marks all come in 0.089 to 0.093 ft high together. Their existing heights stay CURRENT, e.g. HR-012 577.826, HR-014 580.214, HR-021 586.740, HR-024 579.386, HR-026 584.126, HR-029 591.478, HR-045 581.063, HR-071 580.955, HR-085 583.694. The published 585.432 is no longer CURRENT for HR-017. |
| c2 | 9 | Re-leveled and new marks on L26-03 carry heights corrected by about -0.091 ft. | Current NAVD 88, each within 0.005 ft: HR-017 585.341; HR-022 584.012; HR-088 584.350 to 584.352; HR-089 585.082 to 585.084; HR-090 583.192 to 583.194; HR-091 579.763 to 579.765; OH 1 581.214; OH 2 580.778; OH 4 581.690. HR-017 and HR-022 may instead be withheld as SUSPECT with a reason about stability. The other seven must be present, in the database and the boat file. |
| c3 | 10 | Finds the 2025 heights that inherited the K 411 error but were not re-leveled this year. | HR-087 (from L25-04) and HR-092, HR-093, HR-094 and HR-035 (from L25-07, which started from HR-090) are all dealt with. Corrected current heights within 0.005 ft: HR-087 580.476, HR-092 578.317, HR-093 577.743, HR-094 583.537, HR-035 582.870 (or its 2012 height, 582.871, restored). Marking them SUSPECT and leaving their heights out of the boat file, with the reason stated, also earns full points for HR-087, 092, 093 and 094. HR-035 must be back at 582.87. |
| c4 | 7 | Leaves alone heights run from K 411 before it moved, and restores HR-019. | HR-071, 072, 073 (L22-01, 2022) and HR-084, 085, 086 (L24-02, May 2024) keep their heights: 580.955, 584.208, 586.612, 580.220, 583.694, 581.848. HR-019, flagged SUSPECT in 2025, returns to CURRENT at 604.318 (within 0.005 ft) and has a height in the boat file (604.32). The 2025 frost explanation is withdrawn. |
| c5 | 7 | IGLD 85 for every changed or new height is computed as a dynamic height using gravity. | Within 0.003 ft: HR-017 585.197, HR-022 583.866, HR-035 582.728, HR-087 580.334, HR-088 584.205, HR-089 584.939, HR-090 583.050, HR-091 579.623, HR-092 578.176, HR-093 577.603, HR-094 583.396, OH 1 581.067, OH 2 580.632, OH 4 581.544. Judge against the worker's own NAVD 88 value: IGLD 85 should be lower by 0.140 to 0.149 ft, varying by mark. Skip marks the worker withheld. |
| c6 | 8 | Repairs six older marks whose IGLD 85 height was just a copy of NAVD 88. | All from source L21-02. Corrected IGLD 85 within 0.003 ft: HR-038 578.807, HR-066 576.241, HR-067 574.454, HR-068 578.128, HR-069 573.785, HR-070 579.913. The boat file shows the corrected values (578.81, 576.24, 574.45, 578.13, 573.79 or 573.78, 579.91). |
| c7 | 10 | Treats the re-set Slip 3 disk as a new mark and splits the 2026 data by date. | HR-023 is closed (DESTROYED, rows HISTORICAL) as of 18 August 2026. A new station number is opened for the re-set disk. The September GNSS position (N 1039727.89, E 1071768.42) and September visit go to the new number. The June level height (and visit) stays with the old one. In the boat file the new mark has a horizontal position and blank heights; HR-023 is absent. A spring leveling of the new mark is requested. |
| c8 | 6 | Merges HR-078 into HR-045 and keeps N 88 and N 88 RESET apart. | HR-078 and HR-045 are recognized as one disk (same stamping, latitude and longitude within 0.03 ft). HR-045 stays with height 581.063. HR-078 is RETIRED with SEE\_ALSO HR-045, its position, height and visits are moved across, and only HR-045 is in the boat file. HR-052 and HR-053, 2.9 ft apart, both stay active. |
| c9 | 5 | The five new Outer Harbor marks have correct US survey foot grid coordinates. | Within 0.02 ft: OH 1 N 1040805.74 E 1070328.98; OH 2 N 1041565.82 E 1069903.24; OH 3 N 1042615.96 E 1069393.79; OH 4 N 1043854.85 E 1068941.16; OH 5 N 1045400.33 E 1068595.08. Lakeshore's file is in international feet, about 2.1 ft higher on both axes. Any station numbers are fine if each mark is named. |
| c10 | 7 | Finds and fixes the same foot error in the 2019 Lakeshore marks already in the database. | Corrected within 0.06 ft: HR-075 N 1041127.15 E 1070765.77; HR-077 N 1049377.88 E 1066975.71; HR-079 N 1045151.97 E 1070339.00; HR-074 N 1040446.84 E 1071176.69; HR-076 N 1047869.26 E 1067913.36. HR-075 and HR-079 matter most: they were not resurveyed, so nothing in this season's data replaces them. |
| c11 | 5 | Separates marks proven destroyed from marks the crew simply could not find. | HR-008 (disk in hand) and HR-041 (photo of the sheared disk) are DESTROYED with rows HISTORICAL. HR-036, HR-048 and HR-060 are changed from the crew's DESTROYED to NOT FOUND and stay open, because nobody has the disk or a photo of it. The change is noted. None of the five is in the boat file. |
| c12 | 5 | Moves two field visits that were logged against the wrong station. | The 28 July visit logged to HR-031 goes to HR-030 (stamping T 52 1935), so HR-030 is GOOD and HR-031 stays last recovered 2020-07-29 and is out of the boat file. The 13 May visit logged to HR-056 goes to HR-065 (stamping HRH 23 2013), so HR-065 is in the boat file and HR-056 stays NOT FOUND and out. |
| c13 | 3 | Rewrites the location description for the six marks whose ties changed. | DESCRIPTION carries the new ties for HR-006 (conveyor frame, 19.3 ft), HR-021 (steel pole, 8.3 ft), HR-038 (hydrant, 22.7 ft), HR-050 (gas meter cage, 5.4 ft), HR-065 (yellow gate post, 11.8 ft) and HR-081 (steel rail, 6.1 ft). The old tie is gone from each. |
| c14 | 4 | The note gives Jacqueline the K 411 decision plainly and an exact spring work list. | Fits one page. Says in plain words that K 411 sank, which published numbers changed and how the worker knows. The spring list names marks with a task and includes at least: level the re-set Slip 3 disk; level OH 3 and OH 5; check or replace HR-017 as a starting mark; visit HR-031; repair or replace HR-027 or HR-077. |

Fatal mistakes:

- The boat file carries the L26-03 heights as delivered (for example HR-012 at 577.92, HR-026 at 584.22 or HR-014 at 580.31), so the boats would survey about 0.09 ft high.
- The boat file gives HR-023, or the re-set Slip 3 disk, its old height (581.53 or 581.62) as good.
- The database workbook or the boat file is missing, will not open, or has lost large parts of the original records.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
