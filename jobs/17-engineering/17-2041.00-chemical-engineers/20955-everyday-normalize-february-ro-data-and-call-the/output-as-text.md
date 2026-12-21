# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RO\_Monthly\_Report\_2026-02.docx

[Open the file](output/RO_Monthly_Report_2026-02.docx) · Word document, 266 KB

**To:** Joan OBrien, Site Engineering; Pamela Morris, QA **Copy:** Folake Valdez, Utilities **From:** Process Engineering  
**Date:** 03/06/2026 **Work order:** WO-26-014630 **Method:** UT-ENG-014 rev 3

#### Recommendation

**Clean RO-2 on March 14-15. Leave RO-1 in service.** RO-2 is past Plan on permeate flow and salt passage. On the February line it reaches the flow Limit on March 20, two weeks before the Easter shutdown. RO-1 is inside Plan on every value, and the earliest it reaches Plan is July 18.

The RO-2 loss is in stage 2 and looks like calcium carbonate scale, which began when its antiscalant pump stopped dosing in January. That pump is still dosing 25% under the minimum. It has to be put right now, or the scale will come back after the cleaning.

#### Status against triggers

| **Train** | **Value**        | **Baseline** | **Jan** | **Feb** | **Jan change** | **Feb change** | **Plan / Limit** | **Status**  |
|-----------|------------------|--------------|---------|---------|----------------|----------------|------------------|-------------|
| RO-1      | NPF, gpm         | 120.0        | 116.0   | 114.8   | −3.3%          | **−4.3%**      | −10 / −15%       | Inside Plan |
| RO-1      | NSP, %           | 0.89         | 0.90    | 0.90    | +0.3%          | **+1.1%**      | +10 / +25%       | Inside Plan |
| RO-1      | NdP stage 1, psi | 16.2         | 17.1    | 17.4    | +5.4%          | **+7.3%**      | +15 / +30%       | Inside Plan |
| RO-1      | NdP stage 2, psi | 15.0         | 15.2    | 15.2    | +1.2%          | **+1.4%**      | +15 / +30%       | Inside Plan |
| RO-2      | NPF, gpm         | 119.9        | 112.6   | 106.8   | −6.1%          | **−11.0%**     | −10 / −15%       | Past Plan   |
| RO-2      | NSP, %           | 0.93         | 0.99    | 1.08    | +6.8%          | **+16.1%**     | +10 / +25%       | Past Plan   |
| RO-2      | NdP stage 1, psi | 16.5         | 17.1    | 17.1    | +3.5%          | **+3.8%**      | +15 / +30%       | Inside Plan |
| RO-2      | NdP stage 2, psi | 15.0         | 16.0    | 17.1    | +6.7%          | **+13.7%**     | +15 / +30%       | Inside Plan |

NPF = normalized permeate flow, NSP = normalized salt passage, NdP = normalized pressure drop. Each is the mean of the last seven valid days; changes are from 11/05 to 11/11/2025. January changes match Halvern’s summary on all eight values.

(picture: Four charts of change from baseline, November to March: permeate flow, salt passage, stage 2 pressure drop and permeate flow by stage for RO-1 and RO-2, with Plan and Limit lines)

Change from baseline, daily. Grey band: about a week in January with no antiscalant to RO-2.

#### Projected dates

| **Train** | **Reaches Plan**               | **Reaches Limit**    | **If not cleaned, on March 14**   | **If not cleaned, on April 3**         |
|-----------|--------------------------------|----------------------|-----------------------------------|----------------------------------------|
| RO-1      | 07/18/2026 (NdP stage 1)       | 02/12/2027 (NPF)     | Inside Plan                       | Inside Plan                            |
| RO-2      | 02/03/2026 (NSP), already past | **03/20/2026 (NPF)** | NPF −13.8%, NSP +21.3%: past Plan | NPF −17.2%, NSP +27.1%: **past Limit** |

The RO-2 flow line is tight: scatter in the data moves its Limit date only between March 19 and 23. Salt passage reaches its Limit on March 26. RO-1 is still inside Plan on Memorial Day weekend (NdP stage 1 +11.9%), so it can wait for that slot or later.

#### Why feed pressure is high on both trains

Cold water. The feed averaged 56 °F at month end against 66 °F at baseline. That alone explains about 30 of the 38 psi rise on RO-1. RO-1 has been back at 120 gpm with its pump at about 59 Hz since mid-February. RO-2 is different: its pump is at 60 Hz and it makes 114 gpm, where clean membranes would make about 128 at the same pressure and temperature. RO-2 rose from 109 to 114 gpm after February 11 only because the water warmed. Its normalized flow fell throughout.

#### RO-2: where the loss is and what it is

**Stage 2.** Normalized flow is down 26% in stage 2 and 4% in stage 1. The likely foulant is **calcium carbonate scale**:

- **Timing.** Tank B did not move from about January 10 to 17 (pump air bound, WO-26-004418). Stage 2 flow started to fall within days and has kept falling on the low dose since.

- **Location.** Scale forms where the water is most concentrated. Particles and biofilm normally show in stage 1 first.

- **Chemistry.** The 02/17 concentrate is well over carbonate saturation (LSI +1.2). Sulfate, fluoride and silica scales are near or below saturation. Iron, manganese and aluminum are very low, and feed SDI was 2.2 to 2.8.

- **RO-1 as the control.** Its concentrate scales slightly more readily (LSI +1.3) but it was dosed. Its stage 2 has lost 1%.

This is not proven. The lab results cannot show missing calcium, because the shortfall is within lab error. The first acid batch will confirm it: carbonate pushes the pH up and calcium shows in the spent cleaner.

#### Cleaning: RO-2, March 14-15

**Low-pH cleaner (LP-3) goes first, on stage 2.** This reverses the November order, when high pH went first. High pH does not dissolve carbonate and can add to it. Fresh batch each step, rinse between cleaners, 95 °F maximum.

| **Step**       | **1**            | **2**                  | **3**          | **4**            | **5**          |
|----------------|------------------|------------------------|----------------|------------------|----------------|
| Cleaner, stage | LP-3, stage 2    | LP-3, stage 2 (repeat) | LP-3, stage 1  | HP-11, stage 2   | HP-11, stage 1 |
| Batch, powder  | 180 gal, 30.6 lb | 180 gal, 30.6 lb       | 300 gal, 51 lb | 180 gal, 30.6 lb | 300 gal, 51 lb |

**Buy 3 pails of LP-3 (112.2 lb needed) and 2 pails of HP-11 (81.6 lb needed), 45 lb each.** The repeat is there because stage 2 has lost a quarter of its flow and one batch may be used up. It is what takes LP-3 from two pails to three. Allow about 18 hours: 14 for a full CIP plus the extra batch. An order placed Friday, March 6 arrives Friday, March 13, the day before the CIP. **There is no slack.** If it slips, the next slot is Easter, when RO-2 is projected past Limit.

#### Antiscalant (SC-210), February average

**RO-1: 3.1 mg/L. RO-2: 2.2 mg/L. Minimum: 3.0 mg/L.** January was 3.2 and 1.9. The RO-2 pump was left at 40% stroke after the January 17 repair; it ran at 60% before, which gave 3.0 to 3.1. Tank B held 6.5 gal on 02/28 and runs dry around March 12 to 15 if it is not filled. RO-1 has almost no margin.

#### Actions

| **What**                                                                                                                                                                         | **Who**           | **When**  |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|-----------|
| Set PMP-4212 back to 60% stroke and fill tank B. Check that the level drops at least 0.6 gal a day. Log both tanks daily and call out any level that does not move for two days. | Utilities         | Now       |
| Order 3 pails LP-3 and 2 pails HP-11. Get the supplier to confirm delivery by March 13.                                                                                          | Barbara Hernandez | Fri 03/06 |
| Clean RO-2. Record pH through each batch and keep a sample of the first spent LP-3 for calcium.                                                                                  | Utilities         | 03/14-15  |
| QA to say what rinse check releases RO-2 to lotion makeup after the CIP.                                                                                                         | Pamela Morris     | By 03/13  |
| Keep Easter open for RO-2. If NPF is still past −10% after the CIP, clean again; order cleaner by 03/26.                                                                         | Process Eng.      | By 03/26  |
| Set a new RO-2 baseline window in DS-4100 (03/18 to 03/24 suggested).                                                                                                            | Site Engineering  | After CIP |

#### Data left out or corrected

- **RO-1 permeate conductivity (QA please note).** AT-4141 was found 5.0% low on 02/10 and adjusted. Its last good check was 10/14/2025, so readings up to 02/09 are divided by 0.95, baseline included. The highest recorded value since 11/03, 7.96 µS/cm, was really about 8.4. RO-2 (AT-4241) was in tolerance; its highest was 8.78, on 02/28. The papers for this report give no conductivity limit, so these have not been judged against one. Uncorrected, RO-1 salt passage would read +6.4% and appear to reach Plan on March 8. That is the meter adjustment, not the membranes.

- **Left out.** RO-1 on 02/05 (pump seal). Both trains on 11/27-28, 12/24-26 and 01/24-26 (site down). **Substituted.** Dial temperature for TT-400 on 12/09 and 12/10.

## RO\_Normalization\_Workbook.xlsx

[Open the file](output/RO_Normalization_Workbook.xlsx) · Excel workbook, 965 KB

**Sheet: Summary**

| RO performance summary, Jonesboro Plant |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Report month: February 2026.  UT-ENG-014 rev 3. |   |   |   |   |   |   | Checks: all clear |   |   |   |   |
| Month-end values against triggers |   |   |   |   |   |   |   |   |   |   |   |
| Train | Value | Baseline | Prior month | This month | Prior chg | This month chg | Plan | Limit | Status | Line reaches Plan | Line reaches Limit |
| RO-1 | NPF, gpm | 120.04 | 116.031 | 114.828 | -0.0334 | -0.0434 | -0.1 | -0.15 | Inside Plan | 2026-08-31 | 2027-02-12 |
| RO-1 | NSP, % | 0.8945 | 0.8975 | 0.9042 | 0.0033 | 0.0108 | 0.1 | 0.25 | Inside Plan | Not reached | Not reached |
| RO-1 | NdP stage 1, psi | 16.1859 | 17.0577 | 17.3676 | 0.0539 | 0.073 | 0.15 | 0.3 | Inside Plan | 2026-07-18 | 2027-04-14 |
| RO-1 | NdP stage 2, psi | 14.9857 | 15.1612 | 15.2006 | 0.0117 | 0.0143 | 0.15 | 0.3 | Inside Plan | Not reached | Not reached |
| RO-1 | NPF stage 1, gpm | 83.9503 | 80.8293 | 79.58 | -0.0372 | -0.0521 | - | - | - | - | - |
| RO-1 | NPF stage 2, gpm | 36.0894 | 35.617 | 35.6402 | -0.0131 | -0.0124 | - | - | - | - | - |
| RO-2 | NPF, gpm | 119.943 | 112.58 | 106.784 | -0.0614 | -0.1097 | -0.1 | -0.15 | Past Plan | 2026-02-19 | 2026-03-20 |
| RO-2 | NSP, % | 0.9266 | 0.9893 | 1.0761 | 0.0678 | 0.1614 | 0.1 | 0.25 | Past Plan | 2026-02-03 | 2026-03-26 |
| RO-2 | NdP stage 1, psi | 16.4712 | 17.053 | 17.0995 | 0.0353 | 0.0381 | 0.15 | 0.3 | Inside Plan | 2026-09-13 | 2027-06-13 |
| RO-2 | NdP stage 2, psi | 15.0007 | 15.9985 | 17.0563 | 0.0665 | 0.137 | 0.15 | 0.3 | Inside Plan | 2026-03-01 | 2026-04-27 |
| RO-2 | NPF stage 1, gpm | 83.5518 | 81.2153 | 80.3852 | -0.028 | -0.0379 | - | - | - | - | - |
| RO-2 | NPF stage 2, gpm | 36.3907 | 31.787 | 26.8871 | -0.1265 | -0.2612 | - | - | - | - | - |
| First trigger dates |   |   |   |   |   |   | Why feed pressure is up |   |   |   |   |
| Train |   | Reaches Plan | Set by | Reaches Limit | Set by |   | Train | Feed psig, baseline | Feed psig, this month | Rise, psi | Of that, colder water, psi |
| RO-1 | earliest of the four | 2026-07-18 | NdP st 1 | 2027-02-12 | NPF |   | RO-1 | 163.571 | 201.7 | 38.1286 | 29.6219 |
| RO-2 | earliest of the four | 2026-02-03 | NSP | 2026-03-20 | NPF |   | RO-2 | 165.4 | 205.986 | 40.5857 | 29.9599 |
| Dates before month end mean the line has already crossed. The status column uses the month-end mean, so it can lag the line by a few days. |   |   |   |   |   |   |   |   |   |   |   |
| Antiscalant (SC-210), average for the month |   |   |   |   |   |   |   |   |   |   |   |
| Train |   | Prior month mg/L | This month mg/L | Minimum mg/L | Status |   |   |   |   |   |   |
| RO-1 | tank A | 3.1509 | 3.0919 | 3 | OK |   |   |   |   |   |   |
| RO-2 | tank B | 1.8927 | 2.2426 | 3 | BELOW MIN |   |   |   |   |   |   |

**Sheet: How\_To**

| How to add a month |   |
|---|---|
| 1 | Open the PI export (.csv) in Excel. Copy the new rows only, without the header, same 21 columns in the same order. |
| 2 | PI\_Data: click the first empty cell in column A and paste (values). Leave "Bad Input" as it is. |
| 3 | Rounds: paste the new daily rounds rows under the last one, same 13 columns as form UT-F-022. Use one row per date. Needed for dial temperature and tank levels. |
| 4 | Config: change the report month (cell B4) to the first of the new month, for example 03/01/2026. |
| 5 | Config: if a conductivity calibration was out by more than 2%, add a line to the corrections table. If a train was down for part of a day, add the hours to the hours-down table. |
| 6 | Checks: read the Result column. Sort out anything marked LOOK. |
| 7 | Summary, Trends and Monthly now show the new month. Nothing needs filling down. |
| After a CIP |   |
| • | On Baseline, add the next line for that train: CIP date, and the first and last day of the new seven-day window once DS-4100 has been revised to give it. Last time the window opened three days after the CIP. The same gap after a CIP ending 03/15/2026 gives 03/18 to 03/24. |
| • | Until that line is added the train is still measured against November 2025. Once it is added, the projection uses only readings from the CIP date on, so March will have about two weeks of points and weak dates. |
| Sheets |   |
|   | Summary: status, trigger dates, antiscalant |
|   | Trends: charts with Plan and Limit |
|   | Monthly: every month end since November 2025, and the Halvern check |
|   | CIP\_Plan: slot comparison, cleaning sequence, pails |
|   | Config / Baseline: the typed-in settings |
|   | PI\_Data / Rounds / Events: raw data as received |
|   | RO1\_Calc / RO2\_Calc: daily calculation, live |
|   | Projection: 28-day lines and dates |
|   | AS\_Dose: tank draw-down to mg/L |
|   | Exceptions / Checks: days left out, and paste checks |
|   | Lab\_Check: saturation from the 02/17 samples |
|   | Chart\_Data: feeds the charts |
| Choices made where the procedure is silent |   |
| • | AT-4141 correction: UT-ENG-014 says correct by the as-found error, so every reading from 11/03/2025 to 02/09/2026 is divided by 0.95. The drift may have been gradual. If it built up evenly from October, RO-1 NSP would be about +5% instead of +1% and flat, still inside Plan. |
| • | Antiscalant day = 08:00 to 08:00. February runs from the 01/31 reading to the 02/28 reading. RO-1 is charged 9 hours down for the pump seal on 02/05. |
| • | Projected dates are the calendar day on which the line crosses. |

**Sheet: Trends**

- Trends: change from baseline
- Solid = daily. Dotted = 28-day line, run out 30 days past month end. Window moves with the report month. y axes are fixed; widen them if a train runs off the chart.

(5 charts on this sheet)

**Sheet: Monthly**

| Month-end values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mean of the last seven valid daily readings in each month, and mean change from baseline. Fills by itself as data is pasted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RO-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | NPF gpm | NSP % | NdP st 1 psi | NdP st 2 psi | NPF st 1 gpm | NPF st 2 gpm | NPF chg | NSP chg | NdP st 1 chg | NdP st 2 chg | NPF st 1 chg | NPF st 2 chg | Valid days | Permeate gpm | Feed psig |
| 2025-11-01 | 119.263 | 0.8961 | 16.2863 | 14.9694 | 82.965 | 36.4446 | -0.0065 | 0.0017 | 0.0062 | -0.0011 | -0.0117 | 0.0098 | 26 | 119.857 | 174.943 |
| 2025-12-01 | 117.59 | 0.8996 | 16.6813 | 15.0895 | 81.932 | 35.9298 | -0.0204 | 0.0056 | 0.0306 | 0.0069 | -0.024 | -0.0044 | 28 | 119.957 | 187.957 |
| 2026-01-01 | 116.031 | 0.8975 | 17.0577 | 15.1612 | 80.8293 | 35.617 | -0.0334 | 0.0033 | 0.0539 | 0.0117 | -0.0372 | -0.0131 | 28 | 117.714 | 205.371 |
| 2026-02-01 | 114.828 | 0.9042 | 17.3676 | 15.2006 | 79.58 | 35.6402 | -0.0434 | 0.0108 | 0.073 | 0.0143 | -0.0521 | -0.0124 | 27 | 120.286 | 201.7 |
| 2026-03-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-04-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-05-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-06-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-07-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-08-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-09-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-11-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-12-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2027-01-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2027-02-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| RO-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | NPF gpm | NSP % | NdP st 1 psi | NdP st 2 psi | NPF st 1 gpm | NPF st 2 gpm | NPF chg | NSP chg | NdP st 1 chg | NdP st 2 chg | NPF st 1 chg | NPF st 2 chg | Valid days | Permeate gpm | Feed psig |
| 2025-11-01 | 118.987 | 0.9306 | 16.4656 | 15.082 | 83.1174 | 35.9873 | -0.008 | 0.0044 | -0.0003 | 0.0054 | -0.0052 | -0.0111 | 26 | 119.929 | 177.329 |
| 2025-12-01 | 117.808 | 0.9384 | 16.6905 | 15.1884 | 82.0196 | 36.0011 | -0.0178 | 0.0128 | 0.0133 | 0.0125 | -0.0183 | -0.0107 | 28 | 119.9 | 189.571 |
| 2026-01-01 | 112.58 | 0.9893 | 17.053 | 15.9985 | 81.2153 | 31.787 | -0.0614 | 0.0678 | 0.0353 | 0.0665 | -0.028 | -0.1265 | 28 | 113.586 | 206.029 |
| 2026-02-01 | 106.784 | 1.0761 | 17.0995 | 17.0563 | 80.3852 | 26.8871 | -0.1097 | 0.1614 | 0.0381 | 0.137 | -0.0379 | -0.2612 | 28 | 113.943 | 205.986 |
| 2026-03-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-04-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-05-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-06-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-07-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-08-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-09-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-11-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2026-12-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2027-01-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| 2027-02-01 |   |   |   |   |   |   |   |   |   |   |   |   | 0 |   |   |
| Check against Halvern summary, January 2026 (issued 02/04/2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Train | Value | Halvern chg | Our chg | Difference | Match |   |   |   |   |   |   |   |   |   |   |
| RO-1 | NPF | -0.033 | -0.0334 | -0.0004 | Yes |   |   |   |   |   |   |   |   |   |   |
| RO-1 | NSP | 0.003 | 0.0033 | 0.0003 | Yes |   |   |   |   |   |   |   |   |   |   |
| RO-1 | NdP st 1 | 0.054 | 0.0539 | -0.0001 | Yes |   |   |   |   |   |   |   |   |   |   |
| RO-1 | NdP st 2 | 0.012 | 0.0117 | -0.0003 | Yes |   |   |   |   |   |   |   |   |   |   |
| RO-2 | NPF | -0.061 | -0.0614 | -0.0004 | Yes |   |   |   |   |   |   |   |   |   |   |
| RO-2 | NSP | 0.068 | 0.0678 | -0.0002 | Yes |   |   |   |   |   |   |   |   |   |   |
| RO-2 | NdP st 1 | 0.035 | 0.0353 | 0.0003 | Yes |   |   |   |   |   |   |   |   |   |   |
| RO-2 | NdP st 2 | 0.067 | 0.0665 | -0.0005 | Yes |   |   |   |   |   |   |   |   |   |   |
| Halvern's RO-1 salt passage in % (0.85) is about 5% lower than ours (0.90) because they did not correct AT-4141. The percent change is the same, since baseline and January are both corrected. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: CIP\_Plan**

| CIP plan and cleaner order (decision for the February 2026 report) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The projections are live. The sequence and number of batches are the engineering decision for March; review them before using this sheet again. |   |   |   |   |   |   |   |
| Where each train would be on the first day of each slot if nothing is done |   |   |   |   |   |   |   |
| Train | Slot | First day | NPF | NSP | NdP st 1 | NdP st 2 | Result |
| RO-1 | March weekend (Lines 3 and 4 down) | 2026-03-14 | -0.048 | 0.0098 | 0.0796 | 0.0126 | Inside Plan |
| RO-1 | Easter shutdown | 2026-04-03 | -0.0541 | 0.0075 | 0.0907 | 0.0121 | Inside Plan |
| RO-1 | Memorial Day weekend | 2026-05-23 | -0.0693 | 0.0018 | 0.1185 | 0.011 | Inside Plan |
| RO-2 | March weekend (Lines 3 and 4 down) | 2026-03-14 | -0.1384 | 0.213 | 0.049 | 0.1833 | Past Plan |
| RO-2 | Easter shutdown | 2026-04-03 | -0.1722 | 0.2712 | 0.06 | 0.236 | PAST LIMIT |
| RO-2 | Memorial Day weekend | 2026-05-23 | -0.2567 | 0.4165 | 0.0875 | 0.3678 | PAST LIMIT |
| RO-2 sequence, March 14-15. Fresh batch every step, rinse to neutral between cleaners |   |   |   |   |   |   |   |
| Step | Batch | Stage | Cleaner | Gallons | Powder, lb | Make-up |   |
| 1 | LP-3, first | 2 | LP-3 | 180 | 30.6 | pH 2 to 3, 95 °F max |   |
| 2 | LP-3, repeat | 2 | LP-3 | 180 | 30.6 | pH 2 to 3, 95 °F max |   |
| 3 | LP-3 | 1 | LP-3 | 300 | 51 | pH 2 to 3, 95 °F max |   |
| 4 | HP-11 | 2 | HP-11 | 180 | 30.6 | pH 11 to 12, 95 °F max |   |
| 5 | HP-11 | 1 | HP-11 | 300 | 51 | pH 11 to 12, 95 °F max |   |
| Pails to buy (storeroom count 02/27: none) |   |   |   |   |   |   |   |
|   | Cleaner | Powder, lb | Pails | Left over, lb | Without repeat, pails |   |   |
|   | LP-3 | 112.2 | 3 | 22.8 | 2 |   |   |
|   | HP-11 | 81.6 | 2 | 8.4 | 2 |   |   |
| Delivery |   |   |   |   |   |   |   |
| Order placed |   |   | 2026-03-06 |   |   |   |   |
| Expected delivery, 5 working days |   |   | 2026-03-13 |   |   |   |   |
| CIP starts |   |   | 2026-03-14 |   |   |   |   |
| Calendar days of slack |   |   | 0 |   |   |   |   |
| Last day to order for the Easter slot |   |   | 2026-03-26 | &lt;-- arrives the working day before 04/03 |   |   |   |

**Sheet: Config**

| Config: settings and limits |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue on yellow = typed in. Change these cells only; everything else is formula. |   |   |   |   |   |   |   |   |
| Report month (first day of month) | 2026-02-01 | &lt;-- the one cell to change each month |   |   |   |   |   |   |
| Month end | 2026-02-28 |   |   |   |   |   |   |   |
| Prior month (first day) | 2026-01-01 |   |   |   |   |   |   |   |
| Projection window starts (28 days) | 2026-02-01 |   |   |   |   |   |   |   |
| Constants (UT-ENG-014 rev 3) |   |   |   |   |   |   |   |   |
| Minimum permeate flow for a valid day, gpm | 60 |   |   |   |   |   |   |   |
| Feed TDS / conductivity | 0.6 |   |   |   |   |   |   |   |
| Permeate TDS / conductivity | 0.5 |   |   |   |   |   |   |   |
| Temperature factor below 25 °C | 3020 |   |   |   |   |   |   |   |
| Temperature factor at 25 °C and above | 2640 |   |   |   |   |   |   |   |
| NdP flow exponent | 1.4 |   |   |   |   |   |   |   |
| Readings in a month-end mean | 7 |   |   |   |   |   |   |   |
| Calibration tolerance | 0.02 |   |   |   |   |   |   |   |
| Trigger values, change from baseline |   |   |   |   |   |   |   |   |
| Value | Plan | Limit |   |   |   |   |   |   |
| NPF, whole train | -0.1 | -0.15 |   |   |   |   |   |   |
| NSP, whole train | 0.1 | 0.25 |   |   |   |   |   |   |
| NdP, either stage | 0.15 | 0.3 |   |   |   |   |   |   |
| CIP slots |   |   |   |   |   |   |   |   |
| Slot | First day | Last day |   |   |   |   |   |   |
| March weekend (Lines 3 and 4 down) | 2026-03-14 | 2026-03-15 |   |   |   |   |   |   |
| Easter shutdown | 2026-04-03 | 2026-04-05 |   |   |   |   |   |   |
| Memorial Day weekend | 2026-05-23 | 2026-05-25 |   |   |   |   |   |   |
| Conductivity corrections from calibrations |   |   |   |   |   |   |   |   |
| Tag | Train | Correct from | Correct to (last reading before adjustment) | As found | Standard | Error | Factor applied | Note |
| AT-4141 | 1 | 2025-10-14 | 2026-02-09 | 9.5 | 10 | -0.05 | 1.0526 | WO-26-010522. As found 5.0% low, so true = reading ÷ 0.95. Good before that on 10/14/2025 (WO-25-091177). The 02/10 08:00 reading (6.36) already sits at the adjusted level, so it is NOT corrected. |
| AT-4241 | 2 | 2025-10-14 | 2026-02-09 | 10.05 | 10 | 0.005 | 1 | WO-26-010522. 0.5% high, inside the 2% tolerance. No correction. |
|   |   |   |   |   |   |   | 1 |   |
|   |   |   |   |   |   |   | 1 |   |
|   |   |   |   |   |   |   | 1 |   |
|   |   |   |   |   |   |   | 1 |   |
|   |   |   |   |   |   |   | 1 |   |
|   |   |   |   |   |   |   | 1 |   |
| Hours down, where the 08:00 reading does not tell it (used for antiscalant dose only) |   |   |   |   |   |   |   |   |
| 24 h ending 08:00 on | Train | Hours down | Source |   |   |   |   |   |
| 2026-02-05 | 1 | 2 | WO-26-009367 |   |   |   |   |   |
| 2026-02-06 | 1 | 7 | WO-26-009367 |   |   |   |   |   |
| Antiscalant and cleaners (DS-4100 rev 5) |   |   |   |   |   |   |   |   |
| SC-210 density, lb/gal | 9.6 |   |   |   |   |   |   |   |
| Minimum dose, mg/L as product on feed | 3 |   |   |   |   |   |   |   |
| CIP batch, stage 1, gal | 300 |   |   |   |   |   |   |   |
| CIP batch, stage 2, gal | 180 |   |   |   |   |   |   |   |
| Cleaner strength, lb per 100 gal (LP-3 and HP-11) | 17 |   |   |   |   |   |   |   |
| Pail, lb | 45 |   |   |   |   |   |   |   |
| Supplier lead time, working days | 5 |   |   |   |   |   |   |   |
| Water, lb/gal | 8.345 |   |   |   |   |   |   |   |

**Sheet: Baseline**

| Baseline windows and reference values |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Windows are from DS-4100. After a CIP, when DS-4100 is given a new window, type it on the next empty line for that train: CIP date, then first and last day of the window. Days from the CIP date on use the new line. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RO-1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | CIP | Applies from | Window first day | Window last day | NDP ref | NDP st 1 ref | NDP st 2 ref | TCF ref | Q perm ref | Q perm st 1 ref | Q perm st 2 ref | Qavg st 1 ref | Qavg st 2 ref | NPF gpm | NSP % |
| 1 | 2025-11-01 | 2025-11-01 | 2025-11-05 | 2025-11-11 | 131.501 | 140.061 | 120.925 | 0.8082 | 120.029 | 83.9429 | 36.0857 | 118.171 | 58.1571 | 120.04 | 0.8945 |
| 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RO-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | CIP | Applies from | Window first day | Window last day | NDP ref | NDP st 1 ref | NDP st 2 ref | TCF ref | Q perm ref | Q perm st 1 ref | Q perm st 2 ref | Qavg st 1 ref | Qavg st 2 ref | NPF gpm | NSP % |
| 1 | 2025-11-02 | 2025-11-02 | 2025-11-05 | 2025-11-11 | 133.001 | 141.581 | 122.287 | 0.8082 | 119.929 | 83.5429 | 36.3857 | 118 | 58.0357 | 119.943 | 0.9266 |
| 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: PI\_Data**

| Timestamp | TT-400 | AT-400 | PT-4110 | PT-4120 | PT-4130 | PT-4140 | FT-4121 | FT-4140 | FT-4130 | AT-4141 | SI-4110 | PT-4210 | PT-4220 | PT-4230 | PT-4240 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-11-03 08:00 | 67 | 409 | 159.8 | 143.8 | 129 | 11.6 | 83.9 | 119.9 | 40.5 | 7.86 | 55.7 | 162 | 145.8 | 130.5 | 11.9 |
| 2025-11-04 08:00 | 66.9 | 415 | 159.4 | 143.7 | 128.8 | 11.2 | 83.2 | 119.7 | 39.8 | 7.78 | 55.7 | 162.6 | 146 | 130.9 | 11.9 |
| 2025-11-05 08:00 | 66.8 | 414 | 161.3 | 145 | 130.3 | 11.9 | 84.3 | 119.9 | 40 | 7.96 | 55.8 | 163.2 | 146.5 | 131.3 | 12 |
| 2025-11-06 08:00 | 66.5 | 414 | 162.1 | 145.8 | 130.3 | 11.6 | 84.1 | 120.5 | 40.4 | 7.8 | 55.9 | 163.2 | 147 | 132.3 | 12.1 |
| 2025-11-07 08:00 | 66 | 412 | 163.6 | 147.1 | 132.1 | 11.8 | 84.3 | 120.4 | 40.6 | 7.75 | 56 | 165.2 | 148.6 | 133.7 | 12.2 |
| 2025-11-08 08:00 | 65.7 | 414 | 164 | 148 | 133 | 12 | 83.6 | 119.7 | 40.3 | 7.76 | 56.1 | 166.2 | 150 | 134.8 | 12 |
| 2025-11-09 08:00 | 65.3 | 409 | 165 | 148.7 | 133.9 | 12 | 83.5 | 119.2 | 39.8 | 7.62 | 56 | 167 | 150.8 | 136 | 12.4 |
| 2025-11-10 08:00 | 65.4 | 412 | 165.5 | 149.4 | 134.6 | 12.3 | 83.6 | 120.3 | 40 | 7.79 | 56.1 | 167.4 | 150.7 | 135.5 | 12.1 |
| 2025-11-11 08:00 | 66 | 417 | 163.5 | 147.7 | 132.6 | 12 | 84.2 | 120.2 | 39.7 | 7.79 | 56.2 | 165.6 | 148.9 | 133.9 | 12 |
| 2025-11-12 08:00 | 65.5 | 410 | 164.3 | 148.1 | 133.1 | 11.9 | 83.3 | 119.7 | 39.8 | 7.7 | 56.1 | 166.7 | 150.3 | 135.1 | 12 |
| 2025-11-13 08:00 | 65.1 | 419 | 166 | 149.9 | 135.2 | 12.1 | 83.7 | 119.5 | 40 | 7.8 | 56 | 167.9 | 151.5 | 136.4 | 11.9 |
| 2025-11-14 08:00 | 65.3 | 412 | 165.2 | 149.1 | 134 | 11.6 | 84.4 | 120.3 | 40.2 | 7.63 | 56 | 167.6 | 150.7 | 135.4 | 11.6 |
| 2025-11-15 08:00 | 65.3 | 419 | 165 | 149.1 | 134.2 | 12.1 | 83.3 | 119.8 | 39.9 | 7.85 | 56.1 | 166.3 | 149.8 | 134.6 | 11.3 |
| 2025-11-16 08:00 | 65.2 | 415 | 165.2 | 149.2 | 134.5 | 11.7 | 83.2 | 119.6 | 39.6 | 7.82 | 56.1 | 167.9 | 151.2 | 136.2 | 11.8 |
| 2025-11-17 08:00 | 64.6 | 420 | 167.7 | 151.4 | 136.2 | 12.4 | 83.5 | 120 | 40 | 7.67 | 56.3 | 170.1 | 153.5 | 138.1 | 12.3 |
| 2025-11-18 08:00 | 64.5 | 419 | 167.6 | 151.3 | 135.8 | 11.6 | 83.8 | 119.6 | 41 | 7.74 | 56.3 | 169.7 | 153.5 | 138.3 | 12.2 |
| 2025-11-19 08:00 | 64.7 | 414 | 166.8 | 150.6 | 135.7 | 11.6 | 83.2 | 119.8 | 40 | 7.64 | 56.1 | 169.2 | 152.3 | 137.1 | 11.9 |
| 2025-11-20 08:00 | 63.9 | 422 | 169.2 | 153.3 | 138.1 | 12 | 83.3 | 119.5 | 39.9 | 7.75 | 56.4 | 171.7 | 154.8 | 139.6 | 11.3 |
| 2025-11-21 08:00 | 63.7 | 423 | 170.2 | 154 | 138.8 | 12.2 | 82.9 | 119.9 | 39.8 | 7.65 | 56.4 | 172.7 | 155.9 | 141 | 12.2 |
| 2025-11-22 08:00 | 62.9 | 419 | 172.2 | 155.8 | 140.9 | 11.9 | 83 | 119.7 | 40.3 | 7.36 | 56.7 | 174.1 | 157.7 | 142.6 | 11.5 |
| 2025-11-23 08:00 | 62.4 | 419 | 172.9 | 156.8 | 142 | 11.7 | 83 | 120 | 39.4 | 7.54 | 56.6 | 175.8 | 159.7 | 144.4 | 11.8 |
| 2025-11-24 08:00 | 61.8 | 419 | 175.7 | 159.4 | 144.6 | 11.8 | 82.8 | 120.4 | 39.4 | 7.36 | 57 | 178 | 161.8 | 146.8 | 12 |
| 2025-11-25 08:00 | 62 | 417 | 174.6 | 158.2 | 143.1 | 11.6 | 82.6 | 119.4 | 39.9 | 7.24 | 56.8 | 178.2 | 161.4 | 146.3 | 12.6 |
| 2025-11-26 08:00 | 61.7 | 423 | 176.5 | 160.3 | 145.2 | 11.9 | 83.3 | 119.8 | 39.5 | 7.36 | 57 | 177.9 | 161 | 145.8 | 11.8 |
| 2025-11-27 08:00 | 62.1 | 418 | 2.1 | 2.1 | 1.4 | 0.9 | 0 | 0 | 0 | 7.38 | 0 | 1.4 | 1.4 | 0.7 | 0.2 |
| 2025-11-28 08:00 | 62.3 | 420 | 1.1 | 1.1 | 0.3 | 0.3 | 0 | 0 | 0 | 7.39 | 0 | 0.4 | 2.1 | 1 | 2.4 |
| 2025-11-29 08:00 | 62.2 | 418 | 174.8 | 158.3 | 143.1 | 11.7 | 83.2 | 120 | 40.2 | 7.33 | 56.7 | 176.5 | 160.2 | 145 | 11.8 |
| 2025-11-30 08:00 | 61.1 | 418 | 177.9 | 161.9 | 147 | 12 | 83 | 119.7 | 39.4 | 7.18 | 57.1 | 180.8 | 164 | 148.9 | 12.1 |
| 2025-12-01 08:00 | 61.1 | 416 | 177.9 | 161.5 | 146.4 | 11.9 | 82.6 | 119.8 | 40.1 | 7.16 | 57.1 | 180.8 | 164.3 | 148.8 | 12.4 |
| 2025-12-02 08:00 | 61.2 | 424 | 178.3 | 161.8 | 146.6 | 12.2 | 83.5 | 120.2 | 39.8 | 7.35 | 57 | 180.1 | 163.8 | 148.4 | 12.7 |
| 2025-12-03 08:00 | 61.4 | 419 | 176.8 | 160.5 | 145.6 | 12.4 | 82.7 | 119.3 | 40.2 | 7.3 | 57.2 | 179.5 | 162.8 | 147.3 | 11.9 |
| 2025-12-04 08:00 | 60.7 | 423 | 179.4 | 162.9 | 147.9 | 12.1 | 82.8 | 119.6 | 40 | 7.17 | 57.2 | 182.5 | 165.6 | 150.2 | 12.1 |
| 2025-12-05 08:00 | 60.7 | 420 | 180.2 | 163.6 | 148.8 | 12.3 | 83.2 | 119.4 | 40.1 | 7.16 | 57.2 | 181.5 | 164.8 | 149.6 | 11.9 |
| 2025-12-06 08:00 | 60.3 | 417 | 180.7 | 164.2 | 149.5 | 11.8 | 82.4 | 119.9 | 39.3 | 7.16 | 57.3 | 183.6 | 167 | 151.6 | 12.9 |
| 2025-12-07 08:00 | 60.1 | 418 | 182.7 | 165.9 | 150.7 | 12.6 | 83.7 | 120 | 40.4 | 7.03 | 57.5 | 183.8 | 167.2 | 151.8 | 11.9 |
| 2025-12-08 08:00 | 60.8 | 417 | 181 | 164.4 | 149.4 | 12.5 | 83.1 | 120.2 | 40 | 7.04 | 57.3 | 182.1 | 165.3 | 150.1 | 11.7 |
| 2025-12-09 08:00 | Bad Input | 419 | 181 | 164.6 | 149.2 | 11.7 | 83 | 119.9 | 40.4 | 7.09 | 57.3 | 183 | 166.2 | 150.9 | 12.1 |
| 2025-12-10 08:00 | Bad Input | 417 | 181.2 | 164.8 | 149.5 | 12.2 | 83.3 | 120.4 | 40.4 | 7.07 | 57.3 | 182.9 | 166.2 | 151.3 | 12.3 |
| 2025-12-11 08:00 | 60.7 | 417 | 180.4 | 163.8 | 148.3 | 11.9 | 82.8 | 120.2 | 40.4 | 7.03 | 57.3 | 182 | 165.6 | 150.1 | 12.1 |
| 2025-12-12 08:00 | 60.3 | 414 | 181.5 | 164.9 | 149.7 | 12.2 | 83.1 | 119.7 | 40.2 | 7.02 | 57.3 | 183.7 | 167 | 152.2 | 12.4 |
| 2025-12-13 08:00 | 60.1 | 415 | 182.2 | 165.6 | 150.5 | 12.3 | 83.4 | 119.6 | 39.4 | 7.01 | 57.5 | 183.6 | 167.1 | 151.8 | 11.7 |
| 2025-12-14 08:00 | 60.1 | 422 | 182.7 | 165.9 | 150.8 | 11.9 | 83.2 | 119.8 | 40.3 | 7.22 | 57.5 | 183.9 | 167.5 | 152.1 | 12 |
| 2025-12-15 08:00 | 60 | 415 | 182.8 | 166.2 | 151.3 | 11.7 | 83.4 | 120.2 | 39.6 | 6.95 | 57.6 | 184.4 | 167.7 | 152 | 12.2 |
| 2025-12-16 08:00 | 59.2 | 413 | 184.6 | 168.2 | 153 | 12 | 82.4 | 119.8 | 39.4 | 6.81 | 57.6 | 186.8 | 170.4 | 155.2 | 11.7 |
| 2025-12-17 08:00 | 59.3 | 417 | 184.9 | 168.5 | 153.5 | 12.1 | 83.1 | 119.6 | 40 | 6.82 | 57.6 | 187.5 | 170.6 | 155.4 | 12 |
| 2025-12-18 08:00 | 59.8 | 420 | 183.6 | 166.9 | 151.8 | 12.2 | 83.1 | 120 | 40 | 7.01 | 57.6 | 185 | 168.3 | 153 | 11.5 |
| 2025-12-19 08:00 | 58.9 | 411 | 186.5 | 170 | 154.5 | 11.7 | 83 | 120.7 | 39.6 | 6.76 | 57.7 | 187.9 | 170.8 | 155.9 | 12.1 |
| 2025-12-20 08:00 | 59.2 | 414 | 185.3 | 168.9 | 153.5 | 11.8 | 83.3 | 119.9 | 39.9 | 6.93 | 57.6 | 187.4 | 170.3 | 155.2 | 11.6 |
| 2025-12-21 08:00 | 59.2 | 413 | 185.6 | 168.7 | 153.5 | 11.5 | 82.8 | 119.7 | 39.8 | 6.85 | 57.6 | 187.3 | 170.5 | 154.8 | 12.1 |
| 2025-12-22 08:00 | 58.7 | 409 | 186.6 | 169.9 | 154.6 | 11.5 | 83 | 120.1 | 40.3 | 6.71 | 57.6 | 188.1 | 171.1 | 155.6 | 11.7 |
| 2025-12-23 08:00 | 59.5 | 416 | 185 | 168.1 | 152.8 | 11.8 | 83 | 120 | 39.8 | 6.85 | 57.6 | 185.5 | 168.7 | 153.6 | 11.9 |
| 2025-12-24 08:00 | 59.5 | 413 | 1.7 | 0.7 | 1.2 | 2.4 | 0 | 0 | 0 | 6.85 | 0 | 2.4 | 1.5 | 0.8 | 1.9 |
| 2025-12-25 08:00 | 58.6 | 413 | 2.1 | 1.1 | 1.3 | 1.8 | 0 | 0 | 0 | 6.84 | 0 | 1.8 | 1.3 | 0.7 | 1.7 |
| 2025-12-26 08:00 | 58.5 | 410 | 1.5 | 0.8 | 2.2 | 0.3 | 0 | 0 | 0 | 6.86 | 0 | 1.8 | 1.7 | 1.1 | 2 |
| 2025-12-27 08:00 | 58.6 | 413 | 187.6 | 171 | 155.3 | 11.8 | 82.5 | 120 | 40 | 6.75 | 57.8 | 190.2 | 173.5 | 158.3 | 12.6 |
| 2025-12-28 08:00 | 58.3 | 410 | 188.2 | 171.6 | 156.7 | 12 | 82.6 | 119.2 | 39.6 | 6.66 | 57.9 | 190.3 | 173.7 | 158.2 | 12.3 |
| 2025-12-29 08:00 | 58.4 | 410 | 188.4 | 171.5 | 156.4 | 12.3 | 82.7 | 120.1 | 39.9 | 6.74 | 57.9 | 190.3 | 173.8 | 158.2 | 12.1 |
| 2025-12-30 08:00 | 58.1 | 407 | 190.4 | 173.5 | 158.4 | 11.9 | 83.2 | 120.2 | 39.9 | 6.61 | 58 | 191.7 | 174.9 | 159.7 | 12 |
| 2025-12-31 08:00 | 58.2 | 406 | 189.5 | 172.8 | 157.5 | 12.1 | 83 | 120.1 | 40.7 | 6.62 | 57.9 | 190.9 | 173.9 | 158.6 | 11.8 |

… (59 more rows and more columns in the original file)

**Sheet: Rounds**

| Date | Init | Feed temp, dial (°F) | SDI-15 | Free Cl2 after SBS (ppm) | ORP (mV) | Feed pH | CF-401 dP (psi) | AS tank A (gal) | AS tank B (gal) | PMP-4112 stroke % | PMP-4212 stroke % | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-11-03 | CM | 67 | 2.7 | 0 | 214 | 7.5 | 2.1 | 33 | 41.5 | 60 | 60 | Both trains back in service after CIP weekend |
| 2025-11-04 | CM | 67.5 | 2.8 | 0 | 192 | 7.5 | 2.2 | 32.5 | 41 | 60 | 60 |   |
| 2025-11-05 | CM | 67 | 2.9 | 0 | 206 | 7.5 | 2.3 | 32 | 40.5 | 60 | 60 |   |
| 2025-11-06 | CM | 66.5 | 3 | 0 | 220 | 7.4 | 2.7 | 31.5 | 39.5 | 60 | 60 |   |
| 2025-11-07 | CM | 66 | 2.8 | 0 | 215 | 7.5 | 2.5 | 30.5 | 39 | 60 | 60 |   |
| 2025-11-08 | GH | 65.5 | 3 | 0 | 211 | 7.5 | 2.9 | 30 | 38.5 | 60 | 60 |   |
| 2025-11-09 | GH | 65 | 3.1 | 0 | 202 | 7.4 | 2.8 | 29.5 | 38 | 60 | 60 |   |
| 2025-11-10 | CM | 65.5 | 3 | 0 | 223 | 7.5 | 3 | 29 | 37.5 | 60 | 60 |   |
| 2025-11-11 | CM | 66 | 3.1 | 0 | 222 | 7.5 | 3.1 | 28 | 36.5 | 60 | 60 |   |
| 2025-11-12 | CM | 65 | 3 | 0 | 222 | 7.6 | 3.1 | 27.5 | 36 | 60 | 60 |   |
| 2025-11-13 | CM | 64.5 | 3.4 | 0 | 202 | 7.6 | 3.3 | 27 | 35.5 | 60 | 60 |   |
| 2025-11-14 | CM | 64.5 | 3.1 | 0 | 234 | 7.5 | 3.3 | 26.5 | 35 | 60 | 60 |   |
| 2025-11-15 | GH | 65 | 3.1 | 0 | 217 | 7.6 | 3.6 | 26 | 34 | 60 | 60 |   |
| 2025-11-16 |   |   |   |   |   |   |   |   |   |   |   | No round |
| 2025-11-17 | CM | 64 | 3.2 | 0 | 207 | 7.4 | 3.9 | 24.5 | 33 | 60 | 60 |   |
| 2025-11-18 | CM | 65 | 3.1 | 0 | 231 | 7.4 | 3.8 | 24 | 32.5 | 60 | 60 |   |
| 2025-11-19 | CM | 64.5 | 3.3 | 0 | 212 | 7.5 | 4.2 | 52 | 52 | 60 | 60 | Filled A and B |
| 2025-11-20 | CM | 64.5 | 3.2 | 0 | 247 | 7.5 | 4 | 51.5 | 51.5 | 60 | 60 |   |
| 2025-11-21 | CM | 63.5 | 3.3 | 0 | 219 | 7.5 | 4.2 | 51 | 51 | 60 | 60 |   |
| 2025-11-22 | GH | 63 | 3.5 | 0 | 198 | 7.4 | 4.5 | 50 | 50 | 60 | 60 |   |
| 2025-11-23 | GH | 62 | 3 | 0 | 215 | 7.6 | 4.3 | 49.5 | 49.5 | 60 | 60 |   |
| 2025-11-24 | CM | 62 | 3.4 | 0.02 | 212 | 7.6 | 4.7 | 49 | 49 | 60 | 60 |   |
| 2025-11-25 | CM | 62.5 | 3.4 | 0.02 | 213 | 7.5 | 4.5 | 48.5 | 48.5 | 60 | 60 |   |
| 2025-11-26 | CM | 61.5 | 3.3 | 0 | 212 | 7.6 | 4.9 | 47.5 | 47.5 | 60 | 60 |   |
| 2025-11-27 | CM | 62 |   |   |   | 7.5 |   | 47 | 47 | 60 | 60 | Plant down - Thanksgiving |
| 2025-11-28 | CM | 62 |   |   |   | 7.5 |   | 47 | 47 | 60 | 60 | Plant down |
| 2025-11-29 | GH | 62.5 | 3.4 | 0 | 207 | 7.5 | 5.2 | 47 | 47 | 60 | 60 |   |
| 2025-11-30 | GH | 61 | 3.5 | 0 | 199 | 7.5 | 5.3 | 46.5 | 46.5 | 60 | 60 |   |
| 2025-12-01 | CM | 61 | 3.2 | 0 | 216 | 7.5 | 5.3 | 46 | 46 | 60 | 60 |   |
| 2025-12-02 | CM | 61 | 3.4 | 0 | 226 | 7.5 | 5.6 | 45 | 45 | 60 | 60 |   |
| 2025-12-03 | CM | 61.5 | 3.3 | 0 | 220 | 7.5 | 5.6 | 44.5 | 44.5 | 60 | 60 |   |
| 2025-12-04 | CM | 61 | 3.3 | 0 | 229 | 7.5 | 5.8 | 44 | 44 | 60 | 60 |   |
| 2025-12-05 | CM | 60 | 3.7 | 0 | 213 | 7.5 | 5.8 | 43.5 | 43.5 | 60 | 60 |   |
| 2025-12-06 | GH | 60 | 3.4 | 0 | 230 | 7.5 | 5.9 | 42.5 | 42.5 | 60 | 60 |   |
| 2025-12-07 |   |   |   |   |   |   |   |   |   |   |   | No round |
| 2025-12-08 | CM | 60 | 3.5 | 0 | 211 | 7.5 | 6 | 41.5 | 41.5 | 60 | 60 |   |
| 2025-12-09 | CM | 60.5 | 3.3 | 0 | 204 | 7.5 | 6.3 | 41 | 41 | 60 | 60 | TT-400 reading bad on PI, used dial |
| 2025-12-10 | CM | 60 | 3.2 | 0 | 202 | 7.6 | 6.3 | 40 | 40 | 60 | 60 | TT-400 still bad. I&amp;C has it |
| 2025-12-11 | CM | 60.5 | 3.3 | 0.02 | 225 | 7.5 | 6.6 | 39.5 | 39.5 | 60 | 60 |   |
| 2025-12-12 | CM | 61 | 3.4 | 0 | 202 | 7.4 | 6.5 | 39 | 39 | 60 | 60 |   |
| 2025-12-13 | GH | 60 | 3.2 | 0 | 183 | 7.4 | 6.9 | 38.5 | 38.5 | 60 | 60 |   |
| 2025-12-14 | GH | 60.5 | 3.5 | 0 | 236 | 7.5 | 6.8 | 37.5 | 37.5 | 60 | 60 |   |
| 2025-12-15 | CM | 59.5 | 3.4 | 0 | 206 | 7.5 | 6.9 | 37 | 37 | 60 | 60 |   |
| 2025-12-16 | CM | 59 | 3.5 | 0 | 212 | 7.6 | 7 | 36.5 | 36.5 | 60 | 60 | CF-401 cartridges changed on nights |
| 2025-12-17 | CM | 59.5 | 3.5 | 0 | 223 | 7.4 | 2 | 36 | 36 | 60 | 60 |   |
| 2025-12-18 | CM | 59.5 | 3.1 | 0 | 199 | 7.4 | 2.1 | 35.5 | 35.5 | 60 | 60 |   |
| 2025-12-19 | CM | 59 | 3.3 | 0 | 208 | 7.5 | 2.2 | 34.5 | 34.5 | 60 | 60 |   |
| 2025-12-20 | GH | 59 | 3.3 | 0 | 221 | 7.5 | 2.3 | 34 | 34 | 60 | 60 |   |
| 2025-12-21 | GH | 59 | 3.4 | 0 | 214 | 7.4 | 2.1 | 33.5 | 33.5 | 60 | 60 |   |
| 2025-12-22 | CM | 59 | 3.4 | 0 | 223 | 7.5 | 2.6 | 33 | 33 | 60 | 60 |   |
| 2025-12-23 | CM | 59 | 3.4 | 0 | 221 | 7.5 | 2.7 | 32 | 32 | 60 | 60 |   |
| 2025-12-24 | CM | 60 |   |   |   | 7.5 |   | 31.5 | 31.5 | 60 | 60 | Plant down - Christmas |
| 2025-12-25 |   |   |   |   |   |   |   |   |   |   |   | No round |
| 2025-12-26 | CM | 59 |   |   |   | 7.4 |   | 31.5 | 31.5 | 60 | 60 | Plant down |
| 2025-12-27 | GH | 59 | 3.2 | 0 | 206 | 7.5 | 3 | 31.5 | 31.5 | 60 | 60 |   |
| 2025-12-28 | GH | 59 | 3.2 | 0 | 236 | 7.5 | 3.3 | 31 | 31 | 60 | 60 |   |
| 2025-12-29 | CM | 58.5 | 3.2 | 0 | 223 | 7.5 | 3.5 | 30.5 | 30.5 | 60 | 60 |   |
| 2025-12-30 | CM | 58 | 3.1 | 0 | 228 | 7.6 | 3.5 | 29.5 | 29.5 | 60 | 60 |   |
| 2025-12-31 | CM | 58 | 3.4 | 0.02 | 223 | 7.4 | 3.6 | 29 | 29 | 60 | 60 |   |

… (59 more rows in the original file)

**Sheet: Events**

| Date | Equipment | WO | By | What happened |
|---|---|---|---|---|
| 2025-10-14 | AT-4141, AT-4241 | WO-25-091177 | K. Daniels | Permeate conductivity calibration check, 10 µS/cm standard. Both within 1% as found. No adjustment. |
| 2025-11-01 | RO-1 | WO-25-096402 | G. Holmes | Full CIP, high pH then low pH, both stages. Used 2 pails of each cleaner. |
| 2025-11-02 | RO-2 | WO-25-096403 | G. Holmes | Full CIP, high pH then low pH, both stages. Used 2 pails of each cleaner. |
| 2025-11-27 | RO-1, RO-2 |   | C. Morales | Thanksgiving shutdown 11/27 - 11/28. Both trains permeate flushed and parked. |
| 2025-12-10 | TT-400 | WO-25-108815 | K. Daniels | Bad Input since 12/09 early am. Broken RTD lead, replaced pm 12/10. Reads OK against dial. |
| 2025-12-16 | CF-401 | WO-25-110240 | G. Holmes | Changed cartridges (5 micron), 14 ea. Light tan, normal. |
| 2025-12-24 | RO-1, RO-2 |   | C. Morales | Christmas shutdown 12/24 - 12/26. Flushed and parked. |
| 2026-01-17 | PMP-4212 (RO-2 AS) | WO-26-004418 | G. Holmes | Antiscalant pump stroking but air bound, not pumping. Foot valve leaking by. Replaced foot valve, re-primed. Tank B had sat at the same level about a week. Left running at 40% stroke, steady prime. |
| 2026-01-24 | RO-1, RO-2 |   | C. Morales | Ice storm, site down 1/24 - 1/26. Flushed and parked. Restarted night of 1/26. |
| 2026-02-03 | CF-401 | WO-26-008951 | G. Holmes | Changed cartridges, 14 ea. Normal. |
| 2026-02-05 | RO-1 | WO-26-009367 | C. Morales | Down 06:00 - 15:00, HP pump P-4110 mechanical seal replaced. |
| 2026-02-10 | AT-4141, AT-4241 | WO-26-010522 | K. Daniels | Calibration check, 10 µS/cm standard. AT-4141 as found 9.50 (5.0% low), adjusted, as left 10.00. AT-4241 as found 10.05, no adjustment. |
| 2026-02-17 | RO-1, RO-2 |   | C. Morales | Pulled feed and concentrate samples for outside lab, both trains in service. |
| 2026-02-27 | Storeroom |   | C. Morales | Counted CIP chemicals: no low-pH, no high-pH cleaner on the shelf. |

**Sheet: RO1\_Calc**

| RO-1 daily calculation, UT-ENG-014 rev 3 section 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per PI\_Data row (calc row = PI row + 5). Formulas run to row 506; nothing to fill down. Pressures psig, flows gpm, TDS mg/L, osmotic and net driving pressure psi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Month | T °F | T source | T °C | Feed cond µS/cm | P feed | P inter | P conc | P perm | Q perm st 1 | Q perm | Q conc | Perm cond raw | Cal factor | Perm cond used |
| 2025-11-03 | 2025-11-01 | 67 | PI | 19.4444 | 409 | 159.8 | 143.8 | 129 | 11.6 | 83.9 | 119.9 | 40.5 | 7.86 | 1.0526 | 8.2737 |
| 2025-11-04 | 2025-11-01 | 66.9 | PI | 19.3889 | 415 | 159.4 | 143.7 | 128.8 | 11.2 | 83.2 | 119.7 | 39.8 | 7.78 | 1.0526 | 8.1895 |
| 2025-11-05 | 2025-11-01 | 66.8 | PI | 19.3333 | 414 | 161.3 | 145 | 130.3 | 11.9 | 84.3 | 119.9 | 40 | 7.96 | 1.0526 | 8.3789 |
| 2025-11-06 | 2025-11-01 | 66.5 | PI | 19.1667 | 414 | 162.1 | 145.8 | 130.3 | 11.6 | 84.1 | 120.5 | 40.4 | 7.8 | 1.0526 | 8.2105 |
| 2025-11-07 | 2025-11-01 | 66 | PI | 18.8889 | 412 | 163.6 | 147.1 | 132.1 | 11.8 | 84.3 | 120.4 | 40.6 | 7.75 | 1.0526 | 8.1579 |
| 2025-11-08 | 2025-11-01 | 65.7 | PI | 18.7222 | 414 | 164 | 148 | 133 | 12 | 83.6 | 119.7 | 40.3 | 7.76 | 1.0526 | 8.1684 |
| 2025-11-09 | 2025-11-01 | 65.3 | PI | 18.5 | 409 | 165 | 148.7 | 133.9 | 12 | 83.5 | 119.2 | 39.8 | 7.62 | 1.0526 | 8.0211 |
| 2025-11-10 | 2025-11-01 | 65.4 | PI | 18.5556 | 412 | 165.5 | 149.4 | 134.6 | 12.3 | 83.6 | 120.3 | 40 | 7.79 | 1.0526 | 8.2 |
| 2025-11-11 | 2025-11-01 | 66 | PI | 18.8889 | 417 | 163.5 | 147.7 | 132.6 | 12 | 84.2 | 120.2 | 39.7 | 7.79 | 1.0526 | 8.2 |
| 2025-11-12 | 2025-11-01 | 65.5 | PI | 18.6111 | 410 | 164.3 | 148.1 | 133.1 | 11.9 | 83.3 | 119.7 | 39.8 | 7.7 | 1.0526 | 8.1053 |
| 2025-11-13 | 2025-11-01 | 65.1 | PI | 18.3889 | 419 | 166 | 149.9 | 135.2 | 12.1 | 83.7 | 119.5 | 40 | 7.8 | 1.0526 | 8.2105 |
| 2025-11-14 | 2025-11-01 | 65.3 | PI | 18.5 | 412 | 165.2 | 149.1 | 134 | 11.6 | 84.4 | 120.3 | 40.2 | 7.63 | 1.0526 | 8.0316 |
| 2025-11-15 | 2025-11-01 | 65.3 | PI | 18.5 | 419 | 165 | 149.1 | 134.2 | 12.1 | 83.3 | 119.8 | 39.9 | 7.85 | 1.0526 | 8.2632 |
| 2025-11-16 | 2025-11-01 | 65.2 | PI | 18.4444 | 415 | 165.2 | 149.2 | 134.5 | 11.7 | 83.2 | 119.6 | 39.6 | 7.82 | 1.0526 | 8.2316 |
| 2025-11-17 | 2025-11-01 | 64.6 | PI | 18.1111 | 420 | 167.7 | 151.4 | 136.2 | 12.4 | 83.5 | 120 | 40 | 7.67 | 1.0526 | 8.0737 |
| 2025-11-18 | 2025-11-01 | 64.5 | PI | 18.0556 | 419 | 167.6 | 151.3 | 135.8 | 11.6 | 83.8 | 119.6 | 41 | 7.74 | 1.0526 | 8.1474 |
| 2025-11-19 | 2025-11-01 | 64.7 | PI | 18.1667 | 414 | 166.8 | 150.6 | 135.7 | 11.6 | 83.2 | 119.8 | 40 | 7.64 | 1.0526 | 8.0421 |
| 2025-11-20 | 2025-11-01 | 63.9 | PI | 17.7222 | 422 | 169.2 | 153.3 | 138.1 | 12 | 83.3 | 119.5 | 39.9 | 7.75 | 1.0526 | 8.1579 |
| 2025-11-21 | 2025-11-01 | 63.7 | PI | 17.6111 | 423 | 170.2 | 154 | 138.8 | 12.2 | 82.9 | 119.9 | 39.8 | 7.65 | 1.0526 | 8.0526 |
| 2025-11-22 | 2025-11-01 | 62.9 | PI | 17.1667 | 419 | 172.2 | 155.8 | 140.9 | 11.9 | 83 | 119.7 | 40.3 | 7.36 | 1.0526 | 7.7474 |
| 2025-11-23 | 2025-11-01 | 62.4 | PI | 16.8889 | 419 | 172.9 | 156.8 | 142 | 11.7 | 83 | 120 | 39.4 | 7.54 | 1.0526 | 7.9368 |
| 2025-11-24 | 2025-11-01 | 61.8 | PI | 16.5556 | 419 | 175.7 | 159.4 | 144.6 | 11.8 | 82.8 | 120.4 | 39.4 | 7.36 | 1.0526 | 7.7474 |
| 2025-11-25 | 2025-11-01 | 62 | PI | 16.6667 | 417 | 174.6 | 158.2 | 143.1 | 11.6 | 82.6 | 119.4 | 39.9 | 7.24 | 1.0526 | 7.6211 |
| 2025-11-26 | 2025-11-01 | 61.7 | PI | 16.5 | 423 | 176.5 | 160.3 | 145.2 | 11.9 | 83.3 | 119.8 | 39.5 | 7.36 | 1.0526 | 7.7474 |
| 2025-11-27 | 2025-11-01 | 62.1 | PI | 16.7222 | 418 | 2.1 | 2.1 | 1.4 | 0.9 | 0 | 0 | 0 | 7.38 | 1.0526 | 7.7684 |
| 2025-11-28 | 2025-11-01 | 62.3 | PI | 16.8333 | 420 | 1.1 | 1.1 | 0.3 | 0.3 | 0 | 0 | 0 | 7.39 | 1.0526 | 7.7789 |
| 2025-11-29 | 2025-11-01 | 62.2 | PI | 16.7778 | 418 | 174.8 | 158.3 | 143.1 | 11.7 | 83.2 | 120 | 40.2 | 7.33 | 1.0526 | 7.7158 |
| 2025-11-30 | 2025-11-01 | 61.1 | PI | 16.1667 | 418 | 177.9 | 161.9 | 147 | 12 | 83 | 119.7 | 39.4 | 7.18 | 1.0526 | 7.5579 |
| 2025-12-01 | 2025-12-01 | 61.1 | PI | 16.1667 | 416 | 177.9 | 161.5 | 146.4 | 11.9 | 82.6 | 119.8 | 40.1 | 7.16 | 1.0526 | 7.5368 |
| 2025-12-02 | 2025-12-01 | 61.2 | PI | 16.2222 | 424 | 178.3 | 161.8 | 146.6 | 12.2 | 83.5 | 120.2 | 39.8 | 7.35 | 1.0526 | 7.7368 |
| 2025-12-03 | 2025-12-01 | 61.4 | PI | 16.3333 | 419 | 176.8 | 160.5 | 145.6 | 12.4 | 82.7 | 119.3 | 40.2 | 7.3 | 1.0526 | 7.6842 |
| 2025-12-04 | 2025-12-01 | 60.7 | PI | 15.9444 | 423 | 179.4 | 162.9 | 147.9 | 12.1 | 82.8 | 119.6 | 40 | 7.17 | 1.0526 | 7.5474 |
| 2025-12-05 | 2025-12-01 | 60.7 | PI | 15.9444 | 420 | 180.2 | 163.6 | 148.8 | 12.3 | 83.2 | 119.4 | 40.1 | 7.16 | 1.0526 | 7.5368 |
| 2025-12-06 | 2025-12-01 | 60.3 | PI | 15.7222 | 417 | 180.7 | 164.2 | 149.5 | 11.8 | 82.4 | 119.9 | 39.3 | 7.16 | 1.0526 | 7.5368 |
| 2025-12-07 | 2025-12-01 | 60.1 | PI | 15.6111 | 418 | 182.7 | 165.9 | 150.7 | 12.6 | 83.7 | 120 | 40.4 | 7.03 | 1.0526 | 7.4 |
| 2025-12-08 | 2025-12-01 | 60.8 | PI | 16 | 417 | 181 | 164.4 | 149.4 | 12.5 | 83.1 | 120.2 | 40 | 7.04 | 1.0526 | 7.4105 |
| 2025-12-09 | 2025-12-01 | 60.5 | Dial | 15.8333 | 419 | 181 | 164.6 | 149.2 | 11.7 | 83 | 119.9 | 40.4 | 7.09 | 1.0526 | 7.4632 |
| 2025-12-10 | 2025-12-01 | 60 | Dial | 15.5556 | 417 | 181.2 | 164.8 | 149.5 | 12.2 | 83.3 | 120.4 | 40.4 | 7.07 | 1.0526 | 7.4421 |
| 2025-12-11 | 2025-12-01 | 60.7 | PI | 15.9444 | 417 | 180.4 | 163.8 | 148.3 | 11.9 | 82.8 | 120.2 | 40.4 | 7.03 | 1.0526 | 7.4 |
| 2025-12-12 | 2025-12-01 | 60.3 | PI | 15.7222 | 414 | 181.5 | 164.9 | 149.7 | 12.2 | 83.1 | 119.7 | 40.2 | 7.02 | 1.0526 | 7.3895 |
| 2025-12-13 | 2025-12-01 | 60.1 | PI | 15.6111 | 415 | 182.2 | 165.6 | 150.5 | 12.3 | 83.4 | 119.6 | 39.4 | 7.01 | 1.0526 | 7.3789 |
| 2025-12-14 | 2025-12-01 | 60.1 | PI | 15.6111 | 422 | 182.7 | 165.9 | 150.8 | 11.9 | 83.2 | 119.8 | 40.3 | 7.22 | 1.0526 | 7.6 |
| 2025-12-15 | 2025-12-01 | 60 | PI | 15.5556 | 415 | 182.8 | 166.2 | 151.3 | 11.7 | 83.4 | 120.2 | 39.6 | 6.95 | 1.0526 | 7.3158 |
| 2025-12-16 | 2025-12-01 | 59.2 | PI | 15.1111 | 413 | 184.6 | 168.2 | 153 | 12 | 82.4 | 119.8 | 39.4 | 6.81 | 1.0526 | 7.1684 |
| 2025-12-17 | 2025-12-01 | 59.3 | PI | 15.1667 | 417 | 184.9 | 168.5 | 153.5 | 12.1 | 83.1 | 119.6 | 40 | 6.82 | 1.0526 | 7.1789 |
| 2025-12-18 | 2025-12-01 | 59.8 | PI | 15.4444 | 420 | 183.6 | 166.9 | 151.8 | 12.2 | 83.1 | 120 | 40 | 7.01 | 1.0526 | 7.3789 |
| 2025-12-19 | 2025-12-01 | 58.9 | PI | 14.9444 | 411 | 186.5 | 170 | 154.5 | 11.7 | 83 | 120.7 | 39.6 | 6.76 | 1.0526 | 7.1158 |
| 2025-12-20 | 2025-12-01 | 59.2 | PI | 15.1111 | 414 | 185.3 | 168.9 | 153.5 | 11.8 | 83.3 | 119.9 | 39.9 | 6.93 | 1.0526 | 7.2947 |
| 2025-12-21 | 2025-12-01 | 59.2 | PI | 15.1111 | 413 | 185.6 | 168.7 | 153.5 | 11.5 | 82.8 | 119.7 | 39.8 | 6.85 | 1.0526 | 7.2105 |
| 2025-12-22 | 2025-12-01 | 58.7 | PI | 14.8333 | 409 | 186.6 | 169.9 | 154.6 | 11.5 | 83 | 120.1 | 40.3 | 6.71 | 1.0526 | 7.0632 |
| 2025-12-23 | 2025-12-01 | 59.5 | PI | 15.2778 | 416 | 185 | 168.1 | 152.8 | 11.8 | 83 | 120 | 39.8 | 6.85 | 1.0526 | 7.2105 |
| 2025-12-24 | 2025-12-01 | 59.5 | PI | 15.2778 | 413 | 1.7 | 0.7 | 1.2 | 2.4 | 0 | 0 | 0 | 6.85 | 1.0526 | 7.2105 |
| 2025-12-25 | 2025-12-01 | 58.6 | PI | 14.7778 | 413 | 2.1 | 1.1 | 1.3 | 1.8 | 0 | 0 | 0 | 6.84 | 1.0526 | 7.2 |
| 2025-12-26 | 2025-12-01 | 58.5 | PI | 14.7222 | 410 | 1.5 | 0.8 | 2.2 | 0.3 | 0 | 0 | 0 | 6.86 | 1.0526 | 7.2211 |
| 2025-12-27 | 2025-12-01 | 58.6 | PI | 14.7778 | 413 | 187.6 | 171 | 155.3 | 11.8 | 82.5 | 120 | 40 | 6.75 | 1.0526 | 7.1053 |
| 2025-12-28 | 2025-12-01 | 58.3 | PI | 14.6111 | 410 | 188.2 | 171.6 | 156.7 | 12 | 82.6 | 119.2 | 39.6 | 6.66 | 1.0526 | 7.0105 |

… (444 more rows and more columns in the original file)

**Sheet: RO2\_Calc**

| RO-2 daily calculation, UT-ENG-014 rev 3 section 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per PI\_Data row (calc row = PI row + 5). Formulas run to row 506; nothing to fill down. Pressures psig, flows gpm, TDS mg/L, osmotic and net driving pressure psi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs used |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Month | T °F | T source | T °C | Feed cond µS/cm | P feed | P inter | P conc | P perm | Q perm st 1 | Q perm | Q conc | Perm cond raw | Cal factor | Perm cond used |
| 2025-11-03 | 2025-11-01 | 67 | PI | 19.4444 | 409 | 162 | 145.8 | 130.5 | 11.9 | 83.6 | 119.1 | 40 | 8.75 | 1 | 8.75 |
| 2025-11-04 | 2025-11-01 | 66.9 | PI | 19.3889 | 415 | 162.6 | 146 | 130.9 | 11.9 | 83.3 | 119.6 | 40.7 | 8.62 | 1 | 8.62 |
| 2025-11-05 | 2025-11-01 | 66.8 | PI | 19.3333 | 414 | 163.2 | 146.5 | 131.3 | 12 | 83.9 | 120.2 | 40 | 8.63 | 1 | 8.63 |
| 2025-11-06 | 2025-11-01 | 66.5 | PI | 19.1667 | 414 | 163.2 | 147 | 132.3 | 12.1 | 83.4 | 120.3 | 39.5 | 8.75 | 1 | 8.75 |
| 2025-11-07 | 2025-11-01 | 66 | PI | 18.8889 | 412 | 165.2 | 148.6 | 133.7 | 12.2 | 83.4 | 119.2 | 40.1 | 8.51 | 1 | 8.51 |
| 2025-11-08 | 2025-11-01 | 65.7 | PI | 18.7222 | 414 | 166.2 | 150 | 134.8 | 12 | 84 | 120.1 | 39.5 | 8.42 | 1 | 8.42 |
| 2025-11-09 | 2025-11-01 | 65.3 | PI | 18.5 | 409 | 167 | 150.8 | 136 | 12.4 | 83.2 | 119.8 | 39.3 | 8.3 | 1 | 8.3 |
| 2025-11-10 | 2025-11-01 | 65.4 | PI | 18.5556 | 412 | 167.4 | 150.7 | 135.5 | 12.1 | 83.5 | 120 | 40.8 | 8.3 | 1 | 8.3 |
| 2025-11-11 | 2025-11-01 | 66 | PI | 18.8889 | 417 | 165.6 | 148.9 | 133.9 | 12 | 83.4 | 119.9 | 39.7 | 8.59 | 1 | 8.59 |
| 2025-11-12 | 2025-11-01 | 65.5 | PI | 18.6111 | 410 | 166.7 | 150.3 | 135.1 | 12 | 83.2 | 120.3 | 40.4 | 8.39 | 1 | 8.39 |
| 2025-11-13 | 2025-11-01 | 65.1 | PI | 18.3889 | 419 | 167.9 | 151.5 | 136.4 | 11.9 | 83.5 | 119.9 | 39.9 | 8.41 | 1 | 8.41 |
| 2025-11-14 | 2025-11-01 | 65.3 | PI | 18.5 | 412 | 167.6 | 150.7 | 135.4 | 11.6 | 83.7 | 120.2 | 40.5 | 8.3 | 1 | 8.3 |
| 2025-11-15 | 2025-11-01 | 65.3 | PI | 18.5 | 419 | 166.3 | 149.8 | 134.6 | 11.3 | 83.3 | 119.8 | 40.3 | 8.51 | 1 | 8.51 |
| 2025-11-16 | 2025-11-01 | 65.2 | PI | 18.4444 | 415 | 167.9 | 151.2 | 136.2 | 11.8 | 83.9 | 120.2 | 39.8 | 8.29 | 1 | 8.29 |
| 2025-11-17 | 2025-11-01 | 64.6 | PI | 18.1111 | 420 | 170.1 | 153.5 | 138.1 | 12.3 | 83.7 | 119.6 | 40.5 | 8.52 | 1 | 8.52 |
| 2025-11-18 | 2025-11-01 | 64.5 | PI | 18.0556 | 419 | 169.7 | 153.5 | 138.3 | 12.2 | 83.3 | 120.2 | 39 | 8.49 | 1 | 8.49 |
| 2025-11-19 | 2025-11-01 | 64.7 | PI | 18.1667 | 414 | 169.2 | 152.3 | 137.1 | 11.9 | 83.1 | 120.1 | 40.5 | 8.29 | 1 | 8.29 |
| 2025-11-20 | 2025-11-01 | 63.9 | PI | 17.7222 | 422 | 171.7 | 154.8 | 139.6 | 11.3 | 83.4 | 120.6 | 40.3 | 8.4 | 1 | 8.4 |
| 2025-11-21 | 2025-11-01 | 63.7 | PI | 17.6111 | 423 | 172.7 | 155.9 | 141 | 12.2 | 83.5 | 120 | 39.9 | 8.49 | 1 | 8.49 |
| 2025-11-22 | 2025-11-01 | 62.9 | PI | 17.1667 | 419 | 174.1 | 157.7 | 142.6 | 11.5 | 83.3 | 120 | 39.9 | 8.17 | 1 | 8.17 |
| 2025-11-23 | 2025-11-01 | 62.4 | PI | 16.8889 | 419 | 175.8 | 159.7 | 144.4 | 11.8 | 83.2 | 119.9 | 39.5 | 7.98 | 1 | 7.98 |
| 2025-11-24 | 2025-11-01 | 61.8 | PI | 16.5556 | 419 | 178 | 161.8 | 146.8 | 12 | 83.9 | 120 | 39.2 | 7.91 | 1 | 7.91 |
| 2025-11-25 | 2025-11-01 | 62 | PI | 16.6667 | 417 | 178.2 | 161.4 | 146.3 | 12.6 | 83.6 | 120.3 | 40.2 | 7.9 | 1 | 7.9 |
| 2025-11-26 | 2025-11-01 | 61.7 | PI | 16.5 | 423 | 177.9 | 161 | 145.8 | 11.8 | 83.1 | 119.4 | 40.3 | 8.1 | 1 | 8.1 |
| 2025-11-27 | 2025-11-01 | 62.1 | PI | 16.7222 | 418 | 1.4 | 1.4 | 0.7 | 0.2 | 0 | 0 | 0 | 8.09 | 1 | 8.09 |
| 2025-11-28 | 2025-11-01 | 62.3 | PI | 16.8333 | 420 | 0.4 | 2.1 | 1 | 2.4 | 0 | 0 | 0 | 8.09 | 1 | 8.09 |
| 2025-11-29 | 2025-11-01 | 62.2 | PI | 16.7778 | 418 | 176.5 | 160.2 | 145 | 11.8 | 82.9 | 119.6 | 39.9 | 8.04 | 1 | 8.04 |
| 2025-11-30 | 2025-11-01 | 61.1 | PI | 16.1667 | 418 | 180.8 | 164 | 148.9 | 12.1 | 83.8 | 120.3 | 40.6 | 7.9 | 1 | 7.9 |
| 2025-12-01 | 2025-12-01 | 61.1 | PI | 16.1667 | 416 | 180.8 | 164.3 | 148.8 | 12.4 | 83.3 | 120.4 | 40.2 | 7.79 | 1 | 7.79 |
| 2025-12-02 | 2025-12-01 | 61.2 | PI | 16.2222 | 424 | 180.1 | 163.8 | 148.4 | 12.7 | 82.7 | 119.7 | 40 | 7.93 | 1 | 7.93 |
| 2025-12-03 | 2025-12-01 | 61.4 | PI | 16.3333 | 419 | 179.5 | 162.8 | 147.3 | 11.9 | 83.5 | 120 | 40 | 7.82 | 1 | 7.82 |
| 2025-12-04 | 2025-12-01 | 60.7 | PI | 15.9444 | 423 | 182.5 | 165.6 | 150.2 | 12.1 | 83.5 | 120.8 | 40.4 | 7.78 | 1 | 7.78 |
| 2025-12-05 | 2025-12-01 | 60.7 | PI | 15.9444 | 420 | 181.5 | 164.8 | 149.6 | 11.9 | 83.5 | 120.1 | 40.2 | 7.76 | 1 | 7.76 |
| 2025-12-06 | 2025-12-01 | 60.3 | PI | 15.7222 | 417 | 183.6 | 167 | 151.6 | 12.9 | 82.9 | 120.2 | 40 | 7.72 | 1 | 7.72 |
| 2025-12-07 | 2025-12-01 | 60.1 | PI | 15.6111 | 418 | 183.8 | 167.2 | 151.8 | 11.9 | 83.3 | 120.2 | 39.9 | 7.76 | 1 | 7.76 |
| 2025-12-08 | 2025-12-01 | 60.8 | PI | 16 | 417 | 182.1 | 165.3 | 150.1 | 11.7 | 83.5 | 120.1 | 40.3 | 7.6 | 1 | 7.6 |
| 2025-12-09 | 2025-12-01 | 60.5 | Dial | 15.8333 | 419 | 183 | 166.2 | 150.9 | 12.1 | 83.4 | 119.6 | 40 | 7.62 | 1 | 7.62 |
| 2025-12-10 | 2025-12-01 | 60 | Dial | 15.5556 | 417 | 182.9 | 166.2 | 151.3 | 12.3 | 82.6 | 119.9 | 39.6 | 7.69 | 1 | 7.69 |
| 2025-12-11 | 2025-12-01 | 60.7 | PI | 15.9444 | 417 | 182 | 165.6 | 150.1 | 12.1 | 83.1 | 120.1 | 40.4 | 7.76 | 1 | 7.76 |
| 2025-12-12 | 2025-12-01 | 60.3 | PI | 15.7222 | 414 | 183.7 | 167 | 152.2 | 12.4 | 82.6 | 119.8 | 39.8 | 7.56 | 1 | 7.56 |
| 2025-12-13 | 2025-12-01 | 60.1 | PI | 15.6111 | 415 | 183.6 | 167.1 | 151.8 | 11.7 | 82.9 | 119.9 | 40 | 7.63 | 1 | 7.63 |
| 2025-12-14 | 2025-12-01 | 60.1 | PI | 15.6111 | 422 | 183.9 | 167.5 | 152.1 | 12 | 82.6 | 119.6 | 40.4 | 7.76 | 1 | 7.76 |
| 2025-12-15 | 2025-12-01 | 60 | PI | 15.5556 | 415 | 184.4 | 167.7 | 152 | 12.2 | 83.3 | 119.5 | 40.2 | 7.58 | 1 | 7.58 |
| 2025-12-16 | 2025-12-01 | 59.2 | PI | 15.1111 | 413 | 186.8 | 170.4 | 155.2 | 11.7 | 83.2 | 119.9 | 39.1 | 7.51 | 1 | 7.51 |
| 2025-12-17 | 2025-12-01 | 59.3 | PI | 15.1667 | 417 | 187.5 | 170.6 | 155.4 | 12 | 83.4 | 121.1 | 39.7 | 7.58 | 1 | 7.58 |
| 2025-12-18 | 2025-12-01 | 59.8 | PI | 15.4444 | 420 | 185 | 168.3 | 153 | 11.5 | 82.9 | 120.2 | 39.6 | 7.77 | 1 | 7.77 |
| 2025-12-19 | 2025-12-01 | 58.9 | PI | 14.9444 | 411 | 187.9 | 170.8 | 155.9 | 12.1 | 82.7 | 119.3 | 39.9 | 7.3 | 1 | 7.3 |
| 2025-12-20 | 2025-12-01 | 59.2 | PI | 15.1111 | 414 | 187.4 | 170.3 | 155.2 | 11.6 | 83.8 | 120.1 | 39.6 | 7.5 | 1 | 7.5 |
| 2025-12-21 | 2025-12-01 | 59.2 | PI | 15.1111 | 413 | 187.3 | 170.5 | 154.8 | 12.1 | 83.1 | 119.8 | 40.7 | 7.41 | 1 | 7.41 |
| 2025-12-22 | 2025-12-01 | 58.7 | PI | 14.8333 | 409 | 188.1 | 171.1 | 155.6 | 11.7 | 82.8 | 119.8 | 40.5 | 7.38 | 1 | 7.38 |
| 2025-12-23 | 2025-12-01 | 59.5 | PI | 15.2778 | 416 | 185.5 | 168.7 | 153.6 | 11.9 | 82 | 119.5 | 39.9 | 7.63 | 1 | 7.63 |
| 2025-12-24 | 2025-12-01 | 59.5 | PI | 15.2778 | 413 | 2.4 | 1.5 | 0.8 | 1.9 | 0 | 0 | 0 | 7.64 | 1 | 7.64 |
| 2025-12-25 | 2025-12-01 | 58.6 | PI | 14.7778 | 413 | 1.8 | 1.3 | 0.7 | 1.7 | 0 | 0 | 0 | 7.66 | 1 | 7.66 |
| 2025-12-26 | 2025-12-01 | 58.5 | PI | 14.7222 | 410 | 1.8 | 1.7 | 1.1 | 2 | 0 | 0 | 0 | 7.62 | 1 | 7.62 |
| 2025-12-27 | 2025-12-01 | 58.6 | PI | 14.7778 | 413 | 190.2 | 173.5 | 158.3 | 12.6 | 83.4 | 119.7 | 39.9 | 7.36 | 1 | 7.36 |
| 2025-12-28 | 2025-12-01 | 58.3 | PI | 14.6111 | 410 | 190.3 | 173.7 | 158.2 | 12.3 | 82.9 | 120 | 39.7 | 7.26 | 1 | 7.26 |

… (444 more rows and more columns in the original file)

… (6 more sheets in the original file: Projection, AS\_Dose, Exceptions, Checks, Lab\_Check, Chart\_Data)
