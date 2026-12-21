# Simulate three recovery cases for a pattern

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Petroleum Engineers](../README.md) › everyday assignment for O\*NET task 3596

> **O\*NET task:** Simulate reservoir performance for different recovery techniques, using computer models.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records, and no person has checked them.

| What was asked | Build a three-phase five-spot model of a depleted Texas oil unit and forecast 20 years of primary production, waterflood and polymer flood in the client's load file. |
|:---|:---|
| Employer (invented) | Salado Creek Reservoir Laboratories, San Antonio, TX |
| To hand over | Completed Excel forecast file with charts, plus zipped simulation model files |
| Result | **Not finished.** The AI handed in nothing. It tried six times, for 343 minutes in all. |

## What happened

| Try | Minutes | It ended because of | What is known of it |
|---:|---:|:---|:---|
| 1 | 70 | the time limit | At that time, every program was stopped after 260 seconds of computing time. |
| 2 | 37 | the machine was started again with new programs |  |
| 3 | 26 | the machine was started again with new programs |  |
| 4 | 70 | the time limit | All three forecasts were ready after 46 minutes. Then the AI checked the grid and the time steps, which the request does not ask for, and began a program for the workbook. |
| 5 | 70 | the time limit | It went on with the same check and waited for it. |
| 6 | 70 | the time limit | It wrote a second, faster simulator and a program for the workbook, and then waited for a new check of its own. |

The first two tries worked in one folder, the third in a new one, and the last three in another, where each found the files of the one before. At the end that folder held a simulator and the monthly volumes of all three forecasts, but no workbook and no zip file. The AI was not told that a try may take 70 minutes at most.

There was nothing to grade.

## The request

> **To:** Keoni Choi, Senior Reservoir Engineer, Salado Creek Reservoir Laboratories, San Antonio <kchoi@saladocreekreslabs.com>  
> **From:** Stephen Fontenot, Vice President of Engineering, Concepcion Creek Operating Company  
> **Date:** Tuesday, August 4, 2026  
> **Subject:** Tinaja Creek Unit: pattern simulation, three recovery cases
>
> Dear Mr. Choi,
>
> Thank you for the core report on TCU 14. We would now like your group to proceed with the pattern simulation discussed in our service agreement.
>
> Please build a three-phase model of one typical 40-acre five-spot and forecast 20 years, from July 1, 2026, for three cases:
>
> 1. Continued primary production
> 2. Waterflood
> 3. Polymer flood
>
> The case definitions, reservoir and fluid data, starting conditions and well limits are in our data sheet. Relative permeability and polymer data are in your own report, SCR-26-0417. I have also attached the production history, the pattern map and our blank forecast load file.
>
> Please return the following by August 18:
>
> - The forecast load file (.xlsx), completed on every sheet: monthly unit volumes for each case, the summary and the model basis. Please add one sheet with two charts, oil rate against time and cumulative oil against time, showing the three cases together.
> - The model itself (.zip): input files or code for all three runs, so that we can repeat them.
>
> Before you run the forecasts, please confirm that the opening oil rate in Case 1 is in line with our June 2026 production, and record the comparison on the model basis sheet.
>
> Daniel Hoffman on my staff will load the monthly volumes into our economics program, so the column layout must stay as it is. My partners will use the summary and charts to choose between the two floods at our September meeting. We will run the economics ourselves, and no written report is needed.
>
> Yours sincerely,
>
> Stephen Fontenot  
> Vice President of Engineering  
> Concepcion Creek Operating Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SCR-26-0417\_Core\_Analysis\_Report.pdf](inputs/SCR-26-0417_Core_Analysis_Report.pdf) · PDF, 134 KB
- [SCR-26-0417\_Routine\_Core\_Data\_TCU14.xlsx](inputs/SCR-26-0417_Routine_Core_Data_TCU14.xlsx) · Excel workbook, 8 KB
- [TCU\_Forecast\_Load\_File\_BLANK.xlsx](inputs/TCU_Forecast_Load_File_BLANK.xlsx) · Excel workbook, 33 KB
- [TCU\_Pattern\_Map.pdf](inputs/TCU_Pattern_Map.pdf) · PDF, 25 KB
- [TCU\_Production\_History\_2018-06\_to\_2026-06.csv](inputs/TCU_Production_History_2018-06_to_2026-06.csv) · CSV table, 3 KB
- [TCU\_Reservoir\_Data\_Sheet.xlsx](inputs/TCU_Reservoir_Data_Sheet.xlsx) · Excel workbook, 13 KB

## The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was begun. They can be wrong.

1. Volumes (unit, 12 patterns): OOIP at June 2018 conditions about 14.3 MMSTB (40 ac x 43,560 x 20 ft x layer porosity x 0.72 / Bo 1.0663 = 1.194 MMSTB per pattern), agreeing with the client's 14.3. Pore volume about 21.1 MMbbl; oil in place at 1 July 2026 about 12.75 MMSTB (0.621 PV / Bo 1.029).
2. Opening-rate check: June 2026 production is 6,832 STB in 30 days = 228 STB/D. Case 1 first-month average should be close to this (reference model 227-230 STB/D; within about 15% is sound).
3. Case 1, continued primary: 20-year oil about 0.12 MMSTB (0.9% of OOIP; 0.10-0.15 reasonable), about two thirds of it in the first 5 years; rate falls quickly towards 5-10 STB/D as pressure nears the 75 psia flowing limit. Ultimate recovery about 12.2% of OOIP.
4. Case 2, waterflood: cumulative oil about 1.78 MMSTB at 5 years, 2.74 at 10 years and 3.58 at 20 years (25% of OOIP; 3.3-3.9 reasonable). Little oil response for about 14-16 months during gas fill-up, peak about 2,200-2,450 STB/D near December 2027, water cut about 97% at the end, about 33.5 MMbbl (1.6 PV) injected. The 98% water-cut limit is not reached.
5. Case 3, polymer: cumulative oil about 1.65-1.75 MMSTB at 5 years, 3.0-3.15 at 10 years and 4.1-4.2 at 20 years (29% of OOIP; 3.8-4.5 reasonable). Peak about 1,800-1,950 STB/D in early 2028; about 26 MMbbl (1.2 PV) injected; final water cut about 97%.
6. Polymer against waterflood: roughly 0.54-0.62 MMSTB more oil after 20 years (about 4% of OOIP), but polymer is behind in the early years because the 1,600 psia injection limit cuts its rate to about 160 STB/D per injector after fill-up. Cumulative oil passes the waterflood about years 6 to 7.5 (2032-33). Coarse grids give the later date.
7. Polymer quantity: 0.35 PV x 21.1 MMbbl = 7.4 MMbbl of solution at 500 ppm by weight = about 1.32 million lb, fixed by the slug definition; about 2.1-2.5 lb per incremental barrel over waterflood. The slug takes about 8 years (to about mid-2034), not the 4.2 years the 400 STB/D target rate would suggest.
8. Reference values come from a fully implicit quarter five-spot black-oil model with 5 layers and 7x7 to 15x15 areal nodes, material balance error below 2e-6. Oil recovery moved by 1-3% with grid size and was unchanged by the choice of three-phase relative permeability method.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that tried to do it.
- [record.json](record.json): everything above as data.
- [request.md](request.md): the request as it was written.
