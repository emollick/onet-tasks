# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Engine\_Room\_Operating\_Sheet.pdf

[Open the file](output/Engine_Room_Operating_Sheet.pdf) · PDF, 8 KB

```
ENGINE ROOM OPERATING SHEET: ICE, COOLER AND CIP TANK ON SOLAR
Echeconnee Dairy Foods, Macon
Issue A for sign-off, September 25, 2026. Local time.
SET POINTS, IN CLOCK ORDER
Time
What to do
BAS point
Mon - Fri
Saturday
Sunday,
holiday
Until
now
All day
Milk cooler air. Do not change
CLR_SP
36 °F
36 °F
36 °F
36 °F
All day
CIP tank steam set point
HWT_STM_SP
167 °F
167 °F
167 °F
170 °F
04:00
Read average ice (TP-1 +
TP-2) / 2. Lower than this:
second machine was late or
down. Tell the supervisor
trend
1.45 in
or more
1.10 in
or more
0.70 in
or more
1.50 in
04:00
Night build ends. C-1 and C-2
off. C-3 carries the cooler
C1_SS, C2_SS
C3_SS
C-3
only
C-3
only
C-3
only
same
08:00 to
19:00
Solar mode armed. Starts by
itself when solar is being cut
back. Steps 1 to 8 at right
SOLAR_MODE
(new)
Auto
Auto
Auto
none
In solar
mode
Ice build stops at
ICE_CUTOUT_SP
1.45 in
1.45 in
1.45 in
no day
build
In solar
mode
CIP tank heaters, only on
solar left over. Stop at
HWEH_STG1-4
185 °F
185 °F
185 °F
off
20:00
Night build cut-out, set for the
next morning. Night before a
holiday: 0.80 in
ICE_CUTOUT_SP
1.50 in
Friday night
1.20 in
0.80 in
1.50 in
1.50 in
every
night
20:00
Start the build if ice is below
cut-in
1.45 in
Friday night
1.15 in
0.75 in
1.45 in
-
20:00 to
04:00
One machine, lead, slide 100
%. C-3 stays on the cooler
C1_SS or C2_SS
C1/C2_SLIDE_SP
lead
100 %
lead
100 %
lead
100 %
both
22:00
Build running and ice below
this: start the second machine
too
trend
1.00 in
1.00 in
1.00 in
-
WHEN THE SUN DOES NOT SHOW UP
A. Do nothing at first. C-3 holds the cooler and the ice from last night carries the day. Do not start C-1 or C-2 by
hand between 04:00 and 20:00. On a dull day that sets a new Service 1 peak.
B. Mon - Fri, every hour from 11:00, compare the ice with the line below. If it is under the line, load C-3 up to make
ice as well. Hold SVC2_IMPORT_KW at 715 kW or less. Stop when the ice is back on the line. The cooler comes
first, even above 715.
Ice line
11:00
12:00
13:00
14:00
15:00
16:00
17:00
18:00
19:00
inches
1.13
1.08
1.03
0.98
0.92
0.86
0.80
0.74
0.67
C. Ice at 0.55 in with an HTST running and still falling: call the refrigeration supervisor and take C-3 to 100 %. At
0.52 in start the lead machine at 50 %, whatever the meter says. Product comes before the demand charge. Log it.
D. Saturday and Sunday: nothing extra. Friday's 1.20 in carries Saturday. Sunday night builds to 1.50 in for Monday.
20:00 and 22:00 steps as above, every night.
E. SVC1_IMPORT_KW, PV_CURTAIL_PCT or PV_POA frozen or missing: turn solar mode off and run this box.
SOLAR MODE, BAS SEQUENCE
SPARE = solar being cut, kW, 5-min average. Zero when PV_CURTAIL_PCT =
100. Otherwise PV_AVAIL - 15 x PV_CURTAIL_PCT
PV_AVAIL = PV_POA x (2.18 - 0.0039 x OAT - 0.0002 x PV_POA), 1,500 at
most, times inverters on / 12.
1. Start lead. SPARE 100 kW for 10 min. Lead machine on at 50 %. Not if ice is
at 1.50 in.
2. Stop C-3 when the lead has run 5 min and suction holds 28 psig. Ammonia
recirc pumps stay on.
3. Load. Slide holds SVC1_IMPORT_KW at 100 kW, 50 to 100 %. Suction
comes first: never unload below what the cooler needs.
4. Start second. Lead at 100 %, SPARE 50 kW for 10 min, ice below 1.40 in.
Share the load evenly.
5. Heaters last. Machines at 100 % or ice at 1.45 in, and SPARE 75 kW for 5
min: one stage on. Wait 5 min for the next. Two stages until the MCC-4 feeder is
checked, then four.
6. Ice at 1.45 in. Second machine off, lead on the cooler only. At 1.50 in start
C-3, then stop the lead.
7. Sun fading. Import over 175 kW for 5 min: heater stages off, one a minute.
Over 200 kW for 10 min with slides at minimum: second off, C-3 on, then lead off.
8. Peak guard, 04:00 to 20:00. Import over 900 kW for 2 min: heaters off,
second off, lead to 50 % and off at 20 min run, C-3 on.
LIMITS THAT ALWAYS HOLD
Average ice
0.50 to 1.50 in, every hour
Sweet water, HTST
running
36 °F or below
CIP tank
165 to 185 °F
Service 1 import, array
on
75 kW or more. Relay 32 trips the array at 25 kW
C-1, C-2, C-3
4 starts a day each, 20 min minimum run
C-1, C-2 slide
50 % or more
Header
One machine on at all times
Battery chargers
Stay 21:00 to 03:00
Swap lead between C-1 and C-2 every Monday. Unload to 50 % before every stop.
While import is under 200 kW, shed one load at a time, 1 min apart.
Before solar mode goes live (Controls): confirm PV_CURTAIL_PCT is a percent
of 1,500 kW. Check the MCC-4 feeder for two machines plus heaters (548 kW with
two stages, 698 with four, pumps and fans extra). With Fall Line, drop one heater
stage while solar is being cut and see that relay 32 does not trip.
Not in force until signed
Refrigeration
Controls
QA
Engineering
```

## Memo\_Howell\_Lost\_Solar.docx

[Open the file](output/Memo_Howell_Lost_Solar.docx) · Word document, 89 KB

**MEMORANDUM**

**To:** Douglas Howell

**From:** Plant Engineering, through Karen Russell

**Date:** September 25, 2026

**Subject:** Our lost solar: what it is worth with the equipment we own

**Run C-1 and C-2 on the solar we now throw away, and shut C-3 down while they do it.** Use what is left for the CIP tank heaters. Worked hour by hour on last year's data, that takes \$30,000 a year off the bills with BAS changes only. Budget \$26,000. Do not buy the battery to recover lost energy.

I need two things from you: approval to put the attached operating sheet through sign-off, and your no to Jeremy at \$1.62 million.

#### What we are really losing

The import limit cost us **946 MWh** last year, give or take 70. Fall Line's 1,364 MWh counts 418 MWh the limit did not take: 103 from a system factor higher than this array reaches, 230 from hot modules, 51 from inverters that were down, and 34 from the inverters' own 1,500 kW ceiling. Fall Line's own data sheet gives the temperature loss, but their report leaves it out.

#### How much we can use, and how

We can use **507 MWh, or 54 %**. The array is on Service 1 with C-1 and C-2. C-3, the cooler fans and the battery chargers are on Service 2, where the solar cannot go. But all three compressors share one suction header. When C-1 carries the milk cooler on spare solar, C-3 stops and Service 2 buys less.

| **Step, in the order added**                                                                         | **Saving a year** |
|------------------------------------------------------------------------------------------------------|-------------------|
| C-1 or C-2 carries the milk cooler when solar is spare, C-3 off (1,810 hours). Cooler stays at 36 °F | \$11,533          |
| The same machines build ice in those hours instead of at night                                       | \$10,715          |
| CIP tank heaters take what is left, up to 185 °F. Steam set point 170 to 167 °F                      | \$4,825           |
| Less ice built on Friday, Saturday and holiday-eve nights, to leave room for weekend sun             | \$2,125           |
| One compressor on the night build, not two at part load. This one is efficiency, not solar           | \$792             |
| **Total**                                                                                            | **\$29,990**      |

#### What comes off the bills

| **Bill**                  | **Less bought** | **Saving a year** | **Note**                                   |
|---------------------------|-----------------|-------------------|--------------------------------------------|
| EMC Service 1, 70-4418-01 | 217,400 kWh     | \$14,099          | Night ice build, all off-peak              |
| EMC Service 2, 70-4418-02 | 160,000 kWh     | \$11,088          | C-3. \$1,824 of it is on-peak              |
| Gas                       | 5,108 therms    | \$4,802           | Calculated. The tank has no gas meter      |
| Demand, both services     | 0 kW            | \$0               | No month goes up. \$545 found, not claimed |
| **Total**                 |                 | **\$29,990**      | **Budget \$26,000. High case \$30,600**    |

The rebuilt bills match the EMC invoices to within \$1 for the year on each account. The \$26,000 takes 15 % off the spare solar for broken cloud and model error, gives no credit for the one-machine night build, and assumes the plan is out of use 5 % of the time. It is one year of weather, at today's rates. The EMC fuel rider is fixed only through December, and gas only through next September.

#### What is still lost, and why

**439 MWh is still lost.** Sundays and holidays are 279 of it. Nothing is in production, so almost no ice melts. Around midday the builders are close to full, the CIP tank is near 185 °F, and the cooler needs only one machine. Saturday afternoons lose 94 MWh for the same reasons. Weekdays lose only 66.

(picture)

#### Verdict on every idea

| **Idea**                                     | **Verdict**                 | **Number or reason**                                                                                                                                                                                                                                                                                   |
|----------------------------------------------|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Doug: cooler to 28 °F, 10 to 4               | **No**                      | Milk starts to freeze near 31 °F, and QA has not approved it. At 28 °F the coils have about 62 % of today's capacity, so they cannot pull ahead. Even with C-3 off every day from 4 to 8 p.m., the most it could save is \$9,600. Putting the cooler on solar is right, and the plan does it at 36 °F. |
| Doug: sell the extra, or join the accounts   | **No**                      | The agreement pays nothing for export and keeps the tie open. The feeder has no room. A new study needs a \$40,000 deposit.                                                                                                                                                                            |
| Tony: ice build on a 10 to 4 timer           | **No**                      | It saves \$13,800 in energy and adds \$15,300 in demand. On dull days it sets a new Service 1 peak, up to 176 kW higher. The machines must follow the sun, not the clock.                                                                                                                              |
| Tony: both builders full at 04:00, every day | **Yes, Mon to Fri**         | A weekday can melt 1,490 of the 1,560 ton-hours we can store. Starting at 1.40 in gains \$900 and breaks the 0.50 in limit when the sun fails. On Saturday, Sunday and holidays a full start protects nothing and costs \$1,900.                                                                       |
| Tony: leave C-3 on the cooler all day        | **No, when solar is spare** | C-3 does use about 5 % less power per ton. But we pay for all of it, and C-1 would run on solar we throw away. Worth \$11,300. C-3 keeps every other hour.                                                                                                                                             |
| Alexis: move battery charging to 10 to 4     | **No**                      | The chargers are on Service 2. It would use none of the lost solar and add \$12,100 a year: \$900 on-peak energy and \$11,100 demand.                                                                                                                                                                  |
| Miguel: run the 300 kW tank heaters          | **Yes, last in line**       | \$4,800 of gas. Only on spare solar: bought power costs 6.5 cents a kWh to save 4.0 cents of gas. The tank never goes below 167 °F.                                                                                                                                                                    |
| Miguel: production and CIP hours stay        | **Kept**                    | No change.                                                                                                                                                                                                                                                                                             |
| Nancy: sweet water at 36 °F or below         | **Kept**                    | Highest expected with an HTST running is 34.9 °F. Last year's highest was 35.2 °F.                                                                                                                                                                                                                     |
| Kimberly: dollars that come off a bill       | **Done**                    | See the table above, by account. By month in the workbook.                                                                                                                                                                                                                                             |
| Fall Line: \$1.62 million battery            | **No**                      | After this plan, storing every kWh still lost would save at most \$28,900 a year, a 56-year payback. Without the plan the most is \$63,700, or 25 years. This covers energy only; I have not valued demand.                                                                                            |

#### When the sun does not show up

On 53 of 258 weekdays there was not enough spare solar to start a compressor. Those days run as they do now, on ice built the night before. I also ran the full year with no spare solar at all. Ice never went below 0.57 in, no billing peak rose, and we were no worse off than today. If ice runs low on a dull day, C-3 makes more, held to 715 kW on Service 2.

#### What the numbers rest on

- The lost solar is calculated, not metered. I fitted the array's output to 1,693 hours when nothing limited it, then applied that to the 2,030 hours when import sat at the limit. Almost every bright hour is limited, so the fit is least certain there. Hence the give or take 70 MWh.

- Run with today's set points, the model comes within \$260 of last year's metered cost. That \$260 is inside the first line of the savings table.

- Production, CIP hours, weather and rates repeat last year. BB-2 stays at 16 of 20 circuits. CIP water use is the spring 2026 typical day, all year.

- Six hours of missing engine room data on January 18 are filled in. The May 17 melt-out in Tony's report does not appear in the trend; I used the trend.

#### To settle before it goes live

- **MCC-4 feeder.** Two compressors and four heater stages draw 698 kW together, and the drawings do not give the feeder rating. Start with two stages (548 kW). That costs \$320 a year until it is checked.

- **The array's trip relay.** It opens at 25 kW import, and we run near 77. Test one heater stage dropping off with Fall Line on site.

- **The PV limit signal.** I have read it as a percent of 1,500 kW. Alexis should confirm.

- **Sign-off.** Tony for the weekend ice levels and C-3, Nancy for sweet water.

After the first full month, compare metered kWh on both accounts with the workbook. If the saving is short, we will find out why then, not at year end.

## Solar\_Hourly\_Analysis.xlsx

[Open the file](output/Solar_Hourly_Analysis.xlsx) · Excel workbook, 14.6 MB

**Sheet: Summary**

| Echeconnee Dairy: using our own solar with the equipment we own |   |   |   |
|---|---|---|---|
| September 2025 through August 2026, hour by hour. Today = meters and BAS trend. Recommended = set points on the Inputs sheet. |   |   |   |
| Result, 12 months | Value | Unit | Where |
| Solar lost to the import limit today | 945.943 | MWh | Lost\_Solar |
| Fall Line figure | 1364.28 | MWh | Lost\_Solar |
| Extra solar we can use | 506.53 | MWh | Monthly A |
| Still lost | 439.413 | MWh | Monthly A |
| Service 1 bills: energy + WPCA | 14099.3 | \$ | Monthly E |
| Service 2 bills: energy + WPCA | 11088.4 | \$ | Monthly E |
| Boiler gas | 4801.87 | \$ | Monthly E; calculated, gas to the tank is not metered |
| Calculated saving | 29989.5 | \$ a year | Monthly E |
| Demand saving found but not claimed | 544.708 | \$ a year | Monthly B, C. One bad hour a month would cancel it |
| Limits held in every hour | Yes |   | Checks |
| Bills, clocks and balances tie | Yes |   | Checks |
| How good the saving is |   |   |   |
| Case (low and high are typed from the Ideas runs) | \$ a year |   | What is in it |
| Low: the figure to budget | 26000 |   | Surplus 15 % less, no credit for one-machine night builds, plan out of use 5 % of the time |
| Calculated | 29989.5 |   | Set points followed every hour of the metered year |
| High | 30600 |   | Surplus 8 % more (PV output 3 % above the model) |
| Assumptions |   |   |   |
| 1. One year of data. Same production, CIP, weather and rates as September 2025 through August 2026. WPCA-4 is known only through December 2026; gas at \$0.94 through next September. |   |   |   |
| 2. Solar lost is calculated: array output predicted from the logger, less output metered, in hours when Service 1 import sat at 75 to 81 kW. Plus or minus 3 % on predicted output is about plus or minus 72 MWh. |   |   |   |
| 3. The hour is the smallest step. The BAS has to follow the sun minute by minute to get the hourly figure; broken cloud will take some of it. The low case takes 15 % off the surplus for this. |   |   |   |
| 4. Service 1 base load is metered import plus PV less C-1 and C-2. It is not changed. Condenser fans, sweet-water pumps and ammonia pumps run as now. |   |   |   |
| 5. BB-2 has 16 of 20 circuits. Storage and build rate are the vendor table x 36/20. Ice on both builders moves together. |   |   |   |
| 6. In solar mode the header carries the cooler and the ice on C-1/C-2, C-3 is off. Condensing temperature is taken at 200 TR per running machine, the high side. |   |   |   |
| 7. CIP draw is the typical-day table (spring 2026), used for the full year. Gas saved = heat put in by the heaters / 81 %. |   |   |   |
| 8. BAS has no data 01/18/2026 09:00-14:59. Those six Sunday hours are interpolated. |   |   |   |
| 9. ER-26-014 says both builders were melted clear on May 17, 2026. The BAS trend does not show it: ice reads 1.36 to 1.51 in all that day. The trend is used as it stands. Worth asking Tony. |   |   |   |
| 10. BB-1 probe reads 0.02 in high and BB-2 0.01 in low. The average is off by 0.005 in and is not corrected. |   |   |   |
| Sheets |   |   |   |
| Monthly | Results by month, both bills rebuilt and tied to EMC invoices |   |   |
| Trace | Type a date and hour, see every step |   |   |
| Checks | Every limit, every hour |   |   |
| Lost\_Solar | The 946 MWh and how it differs from 1,364 |   |   |
| Ideas | Value of each step, and every idea tested |   |   |
| Inputs, Curves | Set points, rates, equipment tables |   |   |
| Hourly | 8,760 rows of live formulas |   |   |
| Ideas\_Hourly | The ice timer and the charger move, hour by hour |   |   |
| Src\_EMC, Src\_PV, Src\_BAS | The three data files as received |   |   |

**Sheet: Monthly**

| Results by month: today against recommended |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Today = metered data. Recommended = Hourly sheet. Bills are rebuilt from LP-7 and tied to the EMC invoices. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Solar, kWh |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | PV available | PV metered today | Lost to import limit today | Extra solar used | Still lost | Share of lost solar recovered | C-1/C-2 energy today | C-1/C-2 energy rec. | C-3 energy today | C-3 energy rec. | Heater energy rec. |   |   |   |   |
| 2025-09-01 | 284265 | 200046 | 84229.6 | 44264.7 | 39964.8 | 0.5255 | 33336.3 | 48118.5 | 64042 | 49927.1 | 9890.35 |   |   |   |   |
| 2025-10-01 | 285645 | 197380 | 88171 | 41952.7 | 46218.2 | 0.4758 | 29642.5 | 41755.6 | 54447.9 | 42056.6 | 12225.9 |   |   |   |   |
| 2025-11-01 | 243988 | 169215 | 74602 | 38068.7 | 36533.3 | 0.5103 | 25114.2 | 35621.1 | 47879.3 | 37320.2 | 11297.4 |   |   |   |   |
| 2025-12-01 | 203439 | 158956 | 44451.3 | 27162.3 | 17289 | 0.6111 | 27228.9 | 34414.6 | 47869.4 | 40013 | 6143.77 |   |   |   |   |
| 2026-01-01 | 201199 | 149098 | 52137.9 | 27084.6 | 25053.3 | 0.5195 | 26458.9 | 33424.2 | 48790.6 | 41296.7 | 7234.24 |   |   |   |   |
| 2026-02-01 | 250405 | 175568 | 74770.5 | 36462.4 | 38308.1 | 0.4877 | 24129.3 | 33709.3 | 43634.9 | 33856.5 | 11697.5 |   |   |   |   |
| 2026-03-01 | 283077 | 190834 | 92105.7 | 38415.1 | 53690.6 | 0.4171 | 27193.6 | 38520.3 | 51536.9 | 39814.6 | 10775.3 |   |   |   |   |
| 2026-04-01 | 264690 | 202446 | 62184.5 | 36796.8 | 25387.6 | 0.5917 | 29003.5 | 42995.6 | 57208.6 | 44345.8 | 7582.66 |   |   |   |   |
| 2026-05-01 | 360531 | 246530 | 114005 | 58666.9 | 55338 | 0.5146 | 30912.2 | 52435.5 | 61495.1 | 42678.9 | 14822.9 |   |   |   |   |
| 2026-06-01 | 296536 | 220682 | 75771.4 | 44010.6 | 31760.8 | 0.5808 | 35219 | 51765.5 | 70502.1 | 55132.7 | 7771.94 |   |   |   |   |
| 2026-07-01 | 333789 | 243308 | 90395.8 | 60981.9 | 29413.9 | 0.6746 | 37603.3 | 60673.3 | 73487.5 | 52866.3 | 11569.5 |   |   |   |   |
| 2026-08-01 | 307407 | 214275 | 93118.1 | 52663.2 | 40454.9 | 0.5656 | 36345.3 | 56710.3 | 73495.9 | 55074.9 | 10183.7 |   |   |   |   |
| 12 months | 3,314,972.47 | 2,368,335.40 | 945943 | 506530 | 439413 | 0.5355 | 362187 | 530144 | 694390 | 534384 | 121195 |   |   |   |   |
| B. Service 1 (account 70-4418-01) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | On-peak kWh today | Off-peak kWh today | Peak kW today | Ratchet kW today | Billing kW today | Bill today \$ | Peak kW rec. | Ratchet kW rec. | Billing kW rec. | On-peak kWh rec. | Off-peak kWh rec. | Bill rec. \$ | EMC invoice \$ | Rebuilt less invoice \$ | Energy + WPCA saving \$ |
| 2025-09-01 | 41986.9 | 344619 | 1126.1 | 1009.3 | 1126.1 | 42629 | 1120.3 | 1009.3 | 1120.3 | 41986.9 | 325027 | 41277.4 | 42629 | 0.0014 | 1271.54 |
| 2025-10-01 | 0 | 397436 | 1124.2 | 1013.5 | 1124.2 | 41592.6 | 1124.2 | 1009.3 | 1124.2 | 0 | 379823 | 40449.5 | 41592.8 | -0.1676 | 1143.13 |
| 2025-11-01 | 0 | 369189 | 1111.4 | 1013.5 | 1111.4 | 39582.7 | 1111.4 | 1009.3 | 1111.4 | 0 | 352924 | 38527.1 | 39582.6 | 0.1001 | 1055.57 |
| 2025-12-01 | 0 | 417876 | 1127.4 | 1013.5 | 1127.4 | 42963.3 | 1127.4 | 1009.3 | 1127.4 | 0 | 404043 | 42065.5 | 42963.3 | -0.0106 | 897.755 |
| 2026-01-01 | 0 | 424121 | 1116.9 | 1013.5 | 1116.9 | 43223.7 | 1116.9 | 1009.3 | 1116.9 | 0 | 411236 | 42387.4 | 43223.7 | -0.0606 | 836.243 |
| 2026-02-01 | 0 | 350687 | 1097.5 | 1013.5 | 1097.5 | 38190.1 | 1097.5 | 1009.3 | 1097.5 | 0 | 335502 | 37204.6 | 38190.2 | -0.0572 | 985.501 |
| 2026-03-01 | 0 | 385985 | 1112.6 | 1013.5 | 1112.6 | 40689.3 | 1112.6 | 1009.3 | 1112.6 | 0 | 369672 | 39630.6 | 40689.2 | 0.0665 | 1058.72 |
| 2026-04-01 | 0 | 374376 | 1101.7 | 1013.5 | 1101.7 | 39785.5 | 1101.7 | 1009.3 | 1101.7 | 0 | 359154 | 38797.6 | 39785.4 | 0.0884 | 987.91 |
| 2026-05-01 | 0 | 338333 | 1108.2 | 1013.5 | 1108.2 | 37536 | 1108.2 | 1009.3 | 1108.2 | 0 | 316012 | 36087.3 | 37536 | -0.0178 | 1448.61 |
| 2026-06-01 | 37717.1 | 333915 | 1118.1 | 1013.5 | 1118.1 | 41372.6 | 1118.1 | 1009.3 | 1118.1 | 37761.2 | 314179 | 40096.4 | 41372.6 | 0.0239 | 1276.22 |
| 2026-07-01 | 34034.2 | 340794 | 1092 | 1013.5 | 1092 | 41069.6 | 1092 | 1009.3 | 1092 | 34139.4 | 314347 | 39364.2 | 41069.6 | -0.065 | 1705.33 |
| 2026-08-01 | 39728.7 | 345741 | 1096.8 | 1013.5 | 1096.8 | 42058.8 | 1096.8 | 1008.27 | 1096.8 | 39789 | 323566 | 40626 | 42058.8 | -0.089 | 1432.77 |
| 12 months | 153467 | 4,423,072.90 | 1127.4 |   | 1127.4 | 490693 | 1127.4 |   | 1127.4 | 153677 | 4,205,485.10 | 476514 | 490693 | -0.1875 | 14099.3 |
| C. Service 2 (account 70-4418-02) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | On-peak kWh today | Off-peak kWh today | Peak kW today | Ratchet kW today | Billing kW today | Bill today \$ | Peak kW rec. | Ratchet kW rec. | Billing kW rec. | On-peak kWh rec. | Off-peak kWh rec. | Bill rec. \$ | EMC invoice \$ | Rebuilt less invoice \$ | Energy + WPCA saving \$ |
| 2025-09-01 | 74981.2 | 365811 | 776.4 | 721.1 | 776.4 | 42666 | 769.742 | 721.1 | 769.742 | 71315.2 | 355362 | 41508.4 | 42665.9 | 0.0738 | 1065.63 |
| 2025-10-01 | 0 | 440083 | 736.9 | 721.1 | 736.9 | 39015.6 | 736.9 | 721.1 | 736.9 | 0 | 427692 | 38211.4 | 39015.6 | -0.0098 | 804.192 |
| 2025-11-01 | 0 | 400265 | 739.7 | 721.1 | 739.7 | 36470.1 | 739.7 | 721.1 | 739.7 | 0 | 389706 | 35784.8 | 36470.1 | 0.0115 | 685.286 |
| 2025-12-01 | 0 | 424606 | 729.1 | 721.1 | 729.1 | 37903.5 | 729.1 | 721.1 | 729.1 | 0 | 416750 | 37393.7 | 37903.5 | 0.0254 | 509.88 |
| 2026-01-01 | 0 | 422313 | 728.8 | 721.1 | 728.8 | 37750.6 | 728.8 | 721.1 | 728.8 | 0 | 414819 | 37264.2 | 37750.5 | 0.0832 | 486.351 |
| 2026-02-01 | 0 | 386739 | 744.6 | 721.1 | 744.6 | 35659.8 | 744.6 | 721.1 | 744.6 | 0 | 376960 | 35025.2 | 35659.9 | -0.0949 | 634.618 |
| 2026-03-01 | 0 | 428133 | 738.3 | 721.1 | 738.3 | 38259.4 | 738.3 | 721.1 | 738.3 | 0 | 416411 | 37498.6 | 38259.3 | 0.0747 | 760.78 |
| 2026-04-01 | 0 | 431507 | 785.9 | 721.1 | 785.9 | 39135.3 | 781.165 | 721.1 | 781.165 | 0 | 418645 | 38235.1 | 39135.2 | 0.0303 | 834.794 |
| 2026-05-01 | 0 | 440304 | 785.9 | 721.1 | 785.9 | 39706.1 | 781.881 | 721.1 | 781.881 | 0 | 421488 | 38429.5 | 39706.1 | 0.0501 | 1221.17 |
| 2026-06-01 | 76671 | 372827 | 797 | 721.1 | 797 | 43584.2 | 792.225 | 721.1 | 792.225 | 72589.7 | 361539 | 42354.3 | 43584.3 | -0.0565 | 1163.99 |
| 2026-07-01 | 80810.3 | 387027 | 795.6 | 721.1 | 795.6 | 44924 | 790.927 | 721.1 | 790.927 | 75259.3 | 371957 | 43294.7 | 44923.9 | 0.1075 | 1564.8 |
| 2026-08-01 | 73564.9 | 383002 | 804.4 | 717.3 | 804.4 | 44018.4 | 795.589 | 713.003 | 795.589 | 69609.5 | 368536 | 42539.9 | 44018.4 | -0.0168 | 1356.9 |
| 12 months | 306027 | 4,882,617.60 | 804.4 |   | 804.4 | 479093 | 795.589 |   | 795.589 | 288774 | 4,739,864.63 | 467540 | 479093 | 0.2784 | 11088.4 |
| D. Boiler gas for the CIP hot-water tank (calculated from the draw; not metered) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Steam heat today kWh | Steam heat rec. kWh | Gas today therms | Gas rec. therms | Gas saving therms | Gas saving \$ |   |   |   |   |   |   |   |   |   |
| 2025-09-01 | 33624.2 | 23662.7 | 1416.43 | 996.794 | 419.633 | 394.455 |   |   |   |   |   |   |   |   |   |
| 2025-10-01 | 35125.3 | 22899.4 | 1479.66 | 964.641 | 515.019 | 484.118 |   |   |   |   |   |   |   |   |   |
| 2025-11-01 | 30838.9 | 19541.5 | 1299.09 | 823.19 | 475.904 | 447.35 |   |   |   |   |   |   |   |   |   |
| 2025-12-01 | 33757.7 | 27613.9 | 1422.05 | 1163.24 | 258.808 | 243.279 |   |   |   |   |   |   |   |   |   |
| 2026-01-01 | 33440.8 | 26633.8 | 1408.7 | 1121.95 | 286.744 | 269.539 |   |   |   |   |   |   |   |   |   |
| 2026-02-01 | 31022.3 | 19288.7 | 1306.82 | 812.541 | 494.281 | 464.624 |   |   |   |   |   |   |   |   |   |
| 2026-03-01 | 33690.9 | 22524.5 | 1419.24 | 948.849 | 470.388 | 442.165 |   |   |   |   |   |   |   |   |   |
| 2026-04-01 | 33757.7 | 26175 | 1422.05 | 1102.63 | 319.421 | 300.256 |   |   |   |   |   |   |   |   |   |
| 2026-05-01 | 33440.8 | 19045.1 | 1408.7 | 802.279 | 606.419 | 570.034 |   |   |   |   |   |   |   |   |   |
| 2026-06-01 | 33624.2 | 25425 | 1416.43 | 1071.03 | 345.394 | 324.671 |   |   |   |   |   |   |   |   |   |
| 2026-07-01 | 35125.3 | 23555.8 | 1479.66 | 992.292 | 487.368 | 458.126 |   |   |   |   |   |   |   |   |   |

… (17 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Trace**

| Trace one hour from source data to result |   |   |   |   |   |
|---|---|---|---|---|---|
| Type a date and an hour (0 to 23, local start of hour). Every column of the Hourly sheet is listed below in calculation order. |   |   |   |   |   |
| Date | 2026-07-08 | Rows in the source sheets: |   |   |   |
| Hour (local start) | 14 | Src\_EMC row 7459, Src\_BAS row 7458, Src\_PV row 7457 |   |   |   |
| Hour number | 7455 | For the repeated hour on 11/02/2025 01:00 this finds the second one; the first is one row higher. |   |   |   |
| Hourly row | 7461 |   |   |   |   |
| Column | Value | Unit | Hourly col. | Group | How it is calculated |
| Hour no. | 7455 |   | A | Time | 1 to 8,760 in elapsed order |
| Local start | 2026-07-08 14:00 |   | B | Time | From BAS time stamp (local, start of hour) |
| EMC hour ending | 15 | HE | C | Time | Src\_EMC |
| PV clock | 2026-07-08 13:00 | EST | D | Time | Src\_PV, one row earlier than local in elapsed hours |
| Clocks agree | 1 | 1=yes | E | Time | EMC date = BAS date, PV stamp = elapsed EST, local - EST = 0 or 1 h |
| Month | 2026-07-01 | 1st of | F | Time |   |
| Hour | 14 | 0-23 | G | Time |   |
| Day type | Wk |   | H | Time | Wk / Sat / Sun / Hol |
| Morning served | Wk |   | I | Time | From 20:00, the day type of tomorrow |
| On-peak | 1 | 1=yes | J | Time | Mon-Fri 14:00-19:00, Jun-Sep |
| Energy rate | 0.1057 | \$/kWh | K | Time | LP-7 energy + WPCA |
| Svc 1 import | 79.9 | kWh | L | Source data | Src\_EMC |
| Svc 2 import | 704.8 | kWh | M | Source data | Src\_EMC |
| POA | 932 | W/m² | N | Source data | Src\_PV |
| Module temp | 61.8 | °C | O | Source data | Src\_PV |
| Inverters on | 12 | count | P | Source data | Src\_PV |
| PV metered | 1009.5 | kWh | Q | Source data | Src\_PV |
| Wet bulb | 74.3 | °F | R | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| SW flow | 216 | gpm | S | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| SW supply | 34.01 | °F | T | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| SW return | 43.98 | °F | U | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| BB-1 ice | 0.96 | in | V | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| BB-2 ice | 0.93 | in | W | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| Cooler load | 138.2 | TR | X | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| C-1 | 0 | kW | Y | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| C-2 | 0 | kW | Z | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| C-3 | 119.8 | kW | AA | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| Sat. cond. | 86.3 | °F | AB | Source data | Src\_BAS (six hours on 01/18/26 interpolated) |
| Sweet-water load | 89.73 | TR | AC | Today: derived | gpm x (return - supply) / 24 |
| Ice average | 0.945 | in | AD | Today: derived | (BB-1 + BB-2) / 2 |
| PV available | 1500 | kWh | AE | Today: derived | min(POA x kW DC x factor x temp. correction x inverters/12, 125 x inverters) |
| Solar lost to import limit | 490.5 | kWh | AF | Today: derived | Available - metered, only if import is at the limit |
| Surplus | 490.5 | kWh | AG | Recommended: ice and machines | Solar lost today x test multiplier |
| Ice at start of hour | 1844.36 | TR-h | AH | Recommended: ice and machines | Last hour + built - melted |
| Curve row | 5 |   | AI | Recommended: ice and machines | Segment of the ice curve |
| Ice thickness | 1.427 | in | AJ | Recommended: ice and machines | From inventory |
| Max ice build | 279.458 | TR | AK | Recommended: ice and machines | From thickness, 36 circuits |
| Solar mode request | 2 | machines | AL | Recommended: ice and machines | Surplus against start set points, 08:00-19:00 |
| Night cut-out | 1983.6 | TR-h | AM | Recommended: ice and machines | By morning served |
| Night build request | 0 | 1=yes | AN | Recommended: ice and machines | 20:00-04:00; on below cut-in, off at cut-out |
| Night machines | 0 | count | AO | Recommended: ice and machines | One; two from 22:00 if ice is low |
| Cond. temp, C-1/C-2 | 90.3 | °F | AP | Recommended: ice and machines | Wet bulb + approach at running load, 75 minimum |
| Capacity, each | 196.29 | TR | AQ | Recommended: ice and machines | C-1/C-2 at that temperature |
| Full-load power, each | 193.167 | kW | AR | Recommended: ice and machines | Capacity x BHP/TR x 0.746 / motor eff. |
| Refrigeration the surplus can drive | 392.58 | TR | AS | Recommended: ice and machines | Part-load curve read backwards |
| Solar mode load | 271.77 | TR | AT | Recommended: ice and machines | Cooler, plus ice up to the day cut-out, 50 % slide minimum |
| C-3 low-ice help | 0 | TR | AU | Recommended: ice and machines | Mon-Fri 11:00-20:00, ice below the line, within the Service 2 limit |
| Solar mode runs | 1 | 1=yes | AV | Recommended: ice and machines | Requested, and ice stays under the hard stop |
| Mode | 1 |   | AW | Recommended: ice and machines | 0 C-3 only, 1 solar, 2 night build, 3 C-3 low-ice help |
| C-1/C-2 running | 2 | count | AX | Recommended: ice and machines |   |
| C-1/C-2 load | 271.77 | TR | AY | Recommended: ice and machines |   |
| Slide, each | 0.6923 | fraction | AZ | Recommended: ice and machines | Night: full load for part of the hour |
| C-1 + C-2 | 299.249 | kWh | BA | Recommended: ice and machines | TR/(slide x capacity) x full-load kW x part-load power |

… (24 more rows in the original file)

**Sheet: Checks**

| Limits and checks, all 8,760 hours |   |   |   |   |   |
|---|---|---|---|---|---|
| Limit | Required | Today | Recommended | Pass | Where it comes from / note |
| Ice average, lowest, in | &gt;= 0.50 | 0.535 | 0.5742 | Yes | ER-26-014 |
| Ice average, highest, in | &lt;= 1.50 | 1.52 | 1.5 | Yes | ER-26-014. Today includes probe scatter at the 1.50 cut-out |
| Sweet water off the builders with an HTST running, highest, °F | &lt;= 36.0 | 35.22 | 34.8947 | Yes | N. Begay. Recommended = typical line at that ice thickness + 0.35 °F, the widest scatter logged under 0.80 in |
| Service 1 import with the array generating, lowest, kW | &gt;= 75 | 75 | 75 | Yes | DG-2021-037 Ex. B, B-2 |
| Service 1: months in which billing demand rises | 0 |   | 0 | Yes | Monthly, block B |
| Service 2: months in which billing demand rises | 0 |   | 0 | Yes | Monthly, block C |
| C-1 starts in a day, highest | &lt;= 4 |   | 4 | Yes | Hour data. Swap lead between C-1 and C-2 weekly |
| C-2 starts in a day, highest | &lt;= 4 |   | 2 | Yes |   |
| C-3 starts in a day, highest | &lt;= 4 |   | 3 | Yes |   |
| C-1/C-2 slide, lowest when running | &gt;= 0.50 |   | 0.5 | Yes | Operating limits |
| Hours with no machine on the header | 0 |   | 0 | Yes | Operating limits |
| CIP tank, lowest, °F | &gt;= 165 |   | 167 | Yes | M. Esposito |
| CIP tank, highest, °F | &lt;= 185 |   | 185 | Yes | High limit |
| C-1 + C-2 + heaters in one hour, highest, kW |   |   | 697.651 |   | All on MCC-4. Breaker 52-1D and feeder rating are not on E-101; check before all four stages run with two machines |
| Reconciliation |   |   |   |   |   |
| Check | Expected | Found |   | Pass | Note |
| Hours with all three clocks in step | 8760 | 8760 |   | Yes | EMC hour ending, BAS server clock and PV logger (EST) |
| Service 1 rebuilt bills less EMC invoices, 12 months, \$ | 0 | -0.1875 |   | Yes | Rounding of kWh on the invoice |
| Service 2 rebuilt bills less EMC invoices, 12 months, \$ | 0 | 0.2784 |   | Yes |   |
| Ice inventory: start + built - melted - end, TR-h | 0 | 0 |   | Yes |   |
| Ice left at the end less ice at the start, TR-h |   | 274.283 |   |   | More ice at the end than at the start; worth under \$20 and not credited |
| Solar: available - metered - lost - model scatter, MWh | 0 | 0 |   | Yes |   |
| Saving by bill equals hourly saving + gas, \$ | 29989.5 | 29989.5 |   | Yes |   |
| Equipment model against the trend |   |   |   |   |   |
| Check | Model | Metered | Difference |   | Note |
| C-1 + C-2 night energy with today's set points, MWh | 357.6 | 362.2 | -0.0127 |   | The same logic run with today's set points (see Ideas, row "Today's settings") |
| C-3 power, model over metered, average of 8,754 h | 1.005 | 1 |   |   | Standard deviation 2.7 %. Nearly all C-3 hours use the metered kW directly |
| Ice build rate, model less measured change in inventory + melt, TR | -0.7 | 0 |   |   | 1,204 two-machine hours. Confirms 36 circuits, not 40 |
| Ice melt, measured change in inventory against gpm x ΔT / 24, TR | 0.2 | 0 |   |   | 7,359 hours with no build |
| Condensing temperature, model less logged, °F | 0.03 | 0 |   |   | Standard deviation 0.2 °F |
| These five are one-time comparisons made outside the workbook, typed in. Everything above them is live. |   |   |   |   |   |

**Sheet: Lost\_Solar**

| How much solar we are losing, and Fall Line's 1,364 MWh |   |   |   |
|---|---|---|---|
| Step | MWh | Change | How |
| Fall Line expected energy (POA x 2,150 x 0.90) | 3732.62 |   | FLA-26-088 method, reproduced from the logger. Their report: 3,732.7 |
| Use the system factor this array shows when it is not limited | 3629.76 | -102.854 | 0.8752 instead of 0.90 |
| Correct for module temperature | 3399.39 | -230.376 | -0.37 % per °C, data sheet. Fall Line quotes it but did not apply it |
| Take out inverters that were off line | 3348.71 | -50.681 | INV\_ONLINE. Repairs, not import limit |
| Cap each inverter at 125 kW AC | 3314.97 | -33.7349 | Clipping. 2,150 kW DC on 1,500 kW AC |
| PV metered at 52-PV | 2368.34 |   | Src\_PV |
| Lost to the import limit | 945.943 |   | Hours with Service 1 import at or below 81 kW |
| Model scatter in hours with no limit | 0.6944 |   | Should be close to zero |
| Fall Line's lost energy | 1364.28 |   | Their report: 1,364.3 |
| Share of it that is the import limit | 0.6934 |   |   |
| Is the PV model good? |   |   |   |
| Check | Value |   | Meaning |
| Hours used for the fit | 1693 |   | Import over 150 kW, POA over 50 W/m² |
| Average ratio | 0.8752 |   | Input pv\_k is set to this |
| Standard deviation of one hour | 0.0106 |   | 1.2 % of reading |
| Hours at the limit (import 81 kW or less, sun up) | 2030 |   |   |
| Hours with import over 81 and up to 100 kW, sun up | 38 |   | Few, so the 81 kW cut is not sensitive |
| Limited energy if available output were 3 % lower | 874.206 |   | Low end |
| Limited energy if available output were 3 % higher | 1017.68 |   | High end |
| Nearly every hour above 600 W/m² is limited, so the model is fitted below that level and used above it. That is the reason for the plus or minus 3 %. |   |   |   |
| Where the lost solar falls, MWh |   |   |   |
| Day type | Lost today | Extra used | Still lost |
| Monday to Friday | 375.125 | 309.512 | 65.6132 |
| Saturday | 212.927 | 118.525 | 94.4014 |
| Sunday | 340.655 | 73.117 | 267.538 |
| Holiday | 17.2362 | 5.3757 | 11.8605 |
| Total | 945.943 | 506.53 | 439.413 |

**Sheet: Ideas**

| What each piece is worth, and the ideas on the email thread |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Tables 1 and 2 are typed results of re-running this workbook with the inputs shown. To repeat one, type the values in Inputs and read Summary and Checks. Table 3 is live. All \$ are savings against the metered year. |   |   |   |   |   |   |   |   |   |   |
| 1. Built up one change at a time, from today to the recommendation. Each row keeps the changes above it |   |   |   |   |   |   |   |   |   |   |
| Case | Inputs changed from the recommended set | Extra solar used MWh | Service 1 \$ | Service 2 \$ | Gas \$ | Total \$ | Ice low in | Hours below 0.50 in | Largest rise in a Svc 1 monthly peak kW | Note |
| Today's settings | all four night cut-outs 1.50; cooler 0; ice 0; stages 0; both machines 1; help 0; steam 170 | 0 | 267 | -7 | 0 | 260 | 0.526 | 0 | 0 | Should be zero. It is the error of the model against the meters |
| + C-1/C-2 carry the cooler in surplus hours, C-3 off | cooler 1 | 206.4 | 596 | 10937 | 0 | 11533 | 0.526 | 0 | 0 | Service 2 energy becomes free Service 1 solar |
| + they also build ice | ice 1 | 358.7 | 11204 | 11044 | 0 | 22248 | 0.539 | 0 | 0 | Night ice build on Service 1 falls |
| + immersion heaters on what is left | stages 4; steam 167 | 480.5 | 11204 | 11044 | 4825 | 27073 | 0.539 | 0 | 0 | Gas only, 3.96 cents a kWh |
| + lower Saturday, Sunday and holiday night cut-outs | Sat 1.20; Sun and holiday 0.80 | 507.3 | 13328 | 11084 | 4786 | 29198 | 0.539 | 0 | 0 | Makes room for weekend sun |
| + one machine on the night build | both machines 0 | 506.5 | 14070 | 11121 | 4802 | 29993 | 0.548 | 0 | 0 | Full load is cheaper per ton than two at part load |
| + C-3 low-ice help = RECOMMENDED | help 1 | 506.5 | 14100 | 11088 | 4802 | 29990 | 0.574 | 0 | 0 | A safeguard, 16 h in the year; worth nothing by itself |
| 2. Other settings and stress tests |   |   |   |   |   |   |   |   |   |   |
| Case | Inputs changed from the recommended set | Extra solar used MWh | Service 1 \$ | Service 2 \$ | Gas \$ | Total \$ | Ice low in | Hours below 0.50 in | Largest rise in a Svc 1 monthly peak kW | Note |
| No surplus all year | surplus multiplier 0 | 0 | 1874 | 5 | 3 | 1882 | 0.569 | 0 | 0 | Stress test. Sun never shows. Ice holds, nothing is lost against today |
| No surplus all year and 5 % more sweet-water load | multiplier 0; load 1.05 | 0 | 986 | -238 | 3 | 751 | 0.531 | 0 | 0 | Stress test |
| 5 % more sweet-water load | load 1.05 | 512.5 | 13625 | 10989 | 4736 | 29350 | 0.611 | 0 | 0 | The extra load itself costs money, so the saving reads low |
| Tony: full at 04:00 all seven days | all four night cut-outs 1.50; | 479.2 | 12199 | 11054 | 4843 | 28096 | 0.613 | 0 | 0 | Costs about \$1,900 a year against the recommendation. Almost all of it is the weekend |
| Weekday night cut-out 1.40 | Mon-Fri 1.40 | 515.5 | 15994 | 10450 | 4466 | 30910 | 0.551 | 0 | 0 | Small gain |
| Weekday 1.40, no surplus all year | Mon-Fri 1.40; multiplier 0 | 0 | 3751 | -1987 | 3 | 1767 | 0.483 | 1 | 0 | Below the ice limit |
| Weekday night cut-out 1.30 | Mon-Fri 1.30 | 520.4 | 17147 | 9998 | 4263 | 31408 | 0.345 | 13 | 0 | Below the ice limit in the actual year |
| Surplus 15 % less | multiplier 0.85 | 471.1 | 13636 | 10799 | 3925 | 28360 | 0.574 | 0 | 0 | Broken cloud and PV model error |
| Surplus 15 % less, both machines at night | multiplier 0.85; both machines 1 | 471.4 | 12864 | 10751 | 3895 | 27510 | 0.574 | 0 | 0 | Low case before downtime |
| Surplus 8 % more | multiplier 1.08 | 520.2 | 14291 | 11181 | 5158 | 30629 | 0.574 | 0 | 0 | PV output 3 % above the model |
| No heaters | stages 0; steam 170 | 385.3 | 14100 | 11088 | 0 | 25188 | 0.574 | 0 | 0 |   |
| Heaters only | cooler 0; ice 0; help 0; both machines 1; all four night cut-outs 1.50 | 164.8 | 267 | -7 | 6529 | 6790 | 0.526 | 0 | 0 | Miguel: the heaters alone |
| Two heater stages instead of four | stages 2 | 498.4 | 14100 | 11088 | 4481 | 29669 | 0.574 | 0 | 0 | Highest load on MCC-4 falls from 698 to 548 kW. Start this way until the feeder is checked |
| 3. Ideas that are not in the model logic |   |   |   |   |   |   |   |   |   |   |
| Idea | Basis | kWh moved or used | Energy saving \$ (minus = cost) | Demand saving \$ (minus = cost) | Net \$ a year |   |   |   |   | Note |
| Tony: C-1/C-2 on a 10:00-16:00 timer | Ideas\_Hourly. 10:00-16:00 every day, no night build | 231102 | 13751.1 | -15343.9 | -1592.83 |   |   |   |   | Uses some sun, but on dull days the machines add to a full plant load and set a new Service 1 peak. Net loss in the year |
| Alexis: move battery charging to 10:00-16:00 | Ideas\_Hourly. 128 kW, six shifts a week | 238080 | -944.064 | -11129.7 | -12073.8 |   |   |   |   | The chargers are on Service 2. The array is on Service 1. No lost solar is used. Two of the six hours are on-peak Jun-Sep, and the load lands on top of daytime C-3 and the blow mold |
| Doug: milk cooler at 28 °F, 10:00-16:00 | Ceiling: C-3 off every day 16:00-20:00, at no cost to get there | 129168 | 9589.14 | 0 | ceiling only |   |   |   |   | A ceiling, not an estimate. Milk starts to freeze at about 31 °F. At 28 °F the coils, fed at 15 °F, have 13 °F of difference in place of 21 °F, about 62 % of their capacity. C-3 is on Service 2. Not approved by QA |
| Tony: leave C-3 on the cooler around the clock | Table 1, second row less first, as a cost of not changing |   | -11273 | 0 | -11273 |   |   |   |   | C-3 does use less per ton, about 5 % less kW at full load. But its power is bought on Service 2, and C-1 would run on solar we throw away |
| Doug: sell the extra, or net the two accounts | DG-2021-037 Ex. B, B-4, B-5, B-7; LP-7 | 0 | 0 | 0 | 0 |   |   |   |   | No payment for export, no hosting capacity on feeder 4471, tie stays open |
| Fall Line: \$1.62 million battery, after this plan | Ceiling: every kWh still lost is stored with no losses and replaces a bought one | 439413 | 28941.8 |   | ceiling only |   |   |   |   | Energy only; demand not valued. No battery of 4,000 kWh could catch it all: most of it falls on Sundays |
| Battery: simple payback at that ceiling, years |   |   | 55.9743 |   |   |   |   |   |   |   |
| Battery if it caught every kWh lost today, \$ a year |   |   | 63679.7 |   |   |   |   |   |   |   |
| Simple payback at that, years |   |   | 25.4398 |   |   |   |   |   |   |   |
| Billing demand under the timer and the charger move (LP-7, with ratchet) |   |   |   |   |   |   |   |   |   |   |
| Month | Svc 1 billing kW today | Svc 1 peak, timer | Svc 1 billing kW, timer | Change kW | Cost \$ | Svc 2 billing kW today | Svc 2 peak, chargers moved | Svc 2 billing kW, moved | Cost \$ |   |
| 2025-09-01 | 1126.1 | 1262.39 | 1262.39 | 136.291 | 1880.81 | 776.4 | 836.8 | 836.8 | 833.52 |   |
| 2025-10-01 | 1124.2 | 1124.2 | 1136.15 | 11.9518 | 164.934 | 736.9 | 812.7 | 812.7 | 1046.04 |   |
| 2025-11-01 | 1111.4 | 1111.4 | 1136.15 | 24.7518 | 341.574 | 739.7 | 802.1 | 802.1 | 861.12 |   |
| 2025-12-01 | 1127.4 | 1268.35 | 1268.35 | 140.946 | 1945.05 | 729.1 | 794.8 | 794.8 | 906.66 |   |
| 2026-01-01 | 1116.9 | 1262.19 | 1262.19 | 145.288 | 2004.97 | 728.8 | 803.3 | 803.3 | 1028.1 |   |
| 2026-02-01 | 1097.5 | 1121.38 | 1136.15 | 38.6518 | 533.394 | 744.6 | 805.6 | 805.6 | 841.8 |   |
| 2026-03-01 | 1112.6 | 1149.25 | 1149.25 | 36.6498 | 505.767 | 738.3 | 801.6 | 801.6 | 873.54 |   |
| 2026-04-01 | 1101.7 | 1224.32 | 1224.32 | 122.619 | 1692.14 | 785.9 | 868.2 | 868.2 | 1135.74 |   |
| 2026-05-01 | 1108.2 | 1108.2 | 1136.15 | 27.9518 | 385.734 | 785.9 | 858 | 858 | 994.98 |   |
| 2026-06-01 | 1118.1 | 1239.69 | 1239.69 | 121.593 | 1677.99 | 797 | 873 | 873 | 1048.8 |   |
| 2026-07-01 | 1092 | 1268.36 | 1268.36 | 176.355 | 2433.7 | 795.6 | 857.8 | 857.8 | 858.36 |   |
| 2026-08-01 | 1096.8 | 1225.63 | 1225.63 | 128.83 | 1777.85 | 804.4 | 855.2 | 855.2 | 701.04 |   |
| 12 months |   |   |   |   | 15343.9 |   |   |   | 11129.7 |   |

**Sheet: Inputs**

| Inputs and set points |   |   |   |
|---|---|---|---|
| Blue = typed input. Change one and the whole workbook recalculates. Set points on this sheet are the ones on the operating sheet. |   |   |   |
| Item | Value | Unit | Source / basis |
| Set points - recommended operation |   |   |   |
| Night ice cut-out serving a Mon-Fri production morning | 1.5 | in | As now. Full at 04:00 Monday to Friday |
| Night ice cut-out serving a Saturday morning | 1.2 | in | One HTST, 8 h. Carries Saturday with no sun |
| Night ice cut-out serving a Sunday morning | 0.8 | in | No HTST running |
| Night ice cut-out serving a holiday morning | 0.8 | in | No HTST running |
| Night cut-in below cut-out | 0.05 | in | Limits short starts |
| Daytime (solar) ice-build cut-out | 1.45 | in | 0.05 in below the hard limit, leaves room for C-1 at minimum load |
| Ice hard stop | 1.5 | in | ER-26-014 |
| Surplus to start first machine (C-1 or C-2) | 100 | kW | Break-even is about 45 kW; 100 avoids short runs |
| Surplus to start second machine | 230 | kW | Two machines at 50 % need about 230 kW |
| Solar mode earliest hour | 8 | h | Local time |
| Solar mode latest hour (stop) | 19 | h | Local time |
| In solar mode C-1/C-2 carry the milk cooler, C-3 off (1 = yes) | 1 | 0/1 |   |
| In solar mode C-1/C-2 also build ice (1 = yes) | 1 | 0/1 |   |
| Immersion heater stages allowed (75 kW each) | 4 | 0-4 | Set 0 to switch the heaters off |
| Night build: both machines always (1) or one machine plus helper (0) | 0 | 0/1 | Today = 1 |
| Second machine joins the night build from 22:00 if ice is below | 1 | in |   |
| Low-ice help from C-3 allowed (1 = yes) | 1 | 0/1 |   |
| Low-ice help: earliest hour | 11 | h | Mon-Fri, to 20:00 |
| Low-ice help: ice wanted at 20:00 | 0.6 | in | 0.10 in above the limit |
| Low-ice help: melt allowed per remaining hour | 85 | TR-h/h | Average weekday production load is about 80 |
| Low-ice help: Service 2 import limit | 715 | kW | Below the lowest monthly Service 2 peak (728.8) and the ratchet (717.3 to 721.1) |
| HWT-1 steam coil set point | 167 | °F | Now 170. Skids need 165 |
| HWT-1 heater stop | 185 | °F | High limit |
| Operation today, for comparison |   |   |   |
| HWT-1 steam coil set point today | 170 | °F | Engine\_Room\_Equipment\_Data, CIP hot water |
| Service 1 surplus solar |   |   |   |
| PV nameplate DC | 2150 | kW DC | DG-2021-037 Ex. B |
| PV system factor at 25 °C | 0.8752 | - | Fitted to 1,693 unlimited hours in this data; see Lost\_Solar. Fall Line used 0.90 |
| PV temperature coefficient | -0.0037 | per °C | FLA-26-088 (data sheet) |
| Inverter rating | 125 | kW AC each | DG-2021-037 Ex. B |
| Import at or below which an hour is taken as limited | 81 | kW | Plant controller holds 75 to 80 kW; see Lost\_Solar |
| Surplus multiplier (test only) | 1 | x | 1 = actual year. 0 = a year in which the sun never gives a surplus |
| Sweet-water load multiplier (test only) | 1 | x | 1 = actual year |
| Rates |   |   |   |
| On-peak energy | 0.0995 | \$/kWh | LP-7 |
| Off-peak energy | 0.0587 | \$/kWh | LP-7 |
| WPCA-4 rider | 0.0062 | \$/kWh | LP-7, through December 2026 |
| Demand charge | 13.8 | \$/kW | LP-7 |
| Customer charge | 285 | \$/month | LP-7 |
| Ratchet | 0.9 | x | LP-7 |
| Natural gas, delivered | 0.94 | \$/therm | K. Powell email 9/9/2026 |
| Boiler efficiency | 0.81 | - | K. Powell email 9/9/2026, combustion test |
| Equipment constants |   |   |   |
| C-1/C-2 motor efficiency | 0.945 | - | Engine\_Room\_Equipment\_Data |
| C-3 motor x VFD efficiency | 0.9215 | - | Engine\_Room\_Equipment\_Data |
| kW per BHP | 0.746 | kW/hp |   |
| C-1/C-2 power at 50 % load | 0.64 | fraction | Part-load table; straight line 50 to 80 % |
| C-1/C-2 power at 80 % load | 0.85 | fraction | Part-load table; straight line 80 to 100 % |
| C-3 full-load capacity used for low-ice help | 251 | TR | At 95 °F, worst case |
| Minimum condensing temperature | 75 | °F | Engine\_Room\_Equipment\_Data |
| Condenser approach at 200 TR and below | 12 | °F | Engine\_Room\_Equipment\_Data |
| Condenser approach at 400 TR | 16 | °F | Engine\_Room\_Equipment\_Data |
| Ice coil circuits in service, in builders | 1.8 | builders | ER-26-014: BB-1 20 of 20, BB-2 16 of 20 |
| Tank volume | 10000 | gal | Engine\_Room\_Equipment\_Data |
| Make-up water | 95 | °F | Engine\_Room\_Equipment\_Data |
| Delivered water | 165 | °F | Engine\_Room\_Equipment\_Data |

… (6 more rows in the original file)

**Sheet: Curves**

| Equipment curves used by the Hourly sheet |   |   |   |   |   |
|---|---|---|---|---|---|
| Compressor ratings at 15 °F suction (Engine\_Room\_Equipment\_Data) |   |   |   |   |   |
| Sat. cond. °F | C-1/C-2 capacity TR | C-1/C-2 BHP per TR | C-3 capacity TR | C-3 BHP per TR |   |
| 75 | 206 | 0.95 | 268 | 0.885 |   |
| 85 | 200 | 1.13 | 260 | 1.05 |   |
| 95 | 193 | 1.35 | 251 | 1.25 |   |
| Ice builder, one complete builder (20 circuits). Multiply by 1.8 for the two as they stand today. |   |   |   |   |   |
| Thickness in | Storage TR-h | Max build TR | Slope in per TR-h | Slope TR per in | Sweet-water supply °F, typical |
| 0.25 | 102 | 555 | 0.0019 | -956 | 36.6 |
| 0.5 | 237 | 316 | 0.0015 | -324 | 35.4 |
| 0.75 | 404 | 235 | 0.0013 | -168 | 34.18 |
| 1 | 604 | 193 | 0.0011 | -100 | 33.95 |
| 1.25 | 837 | 168 | 0.0009 | -72 | 33.62 |
| 1.5 | 1102 | 150 | 0.0008 | -48 | 33.46 |
| 1.75 | 1400 | 138 |   |   | 33.3 |
| Sweet-water column: least-squares fit to 8,754 logged hours. Logged values run up to 0.6 °F above the line (0.35 °F above it when ice is under 0.80 in). The 0.25 and 1.75 in points are extrapolated and are not used in the result. |   |   |   |   |   |
| Ice inventory at the set points, both builders, TR-h |   |   |   |   |   |
| Morning served | Cut-out in | Cut-out TR-h | Cut-in TR-h |   |   |
| Wk | 1.5 | 1983.6 | 1888.2 |   |   |
| Sat | 1.2 | 1422.72 | 1338.84 |   |   |
| Sun | 0.8 | 799.2 | 727.2 |   |   |
| Hol | 0.8 | 799.2 | 727.2 |   |   |
| Day cut-out | 1.45 | 1888.2 |   |   |   |
| Hard stop | 1.5 | 1983.6 |   |   |   |
| Help target at 20:00 | 0.6 | 546.84 |   |   |   |
| Low limit 0.50 in | 0.5 | 426.6 |   |   |   |
| CIP hot-water draw at 165 °F, gal/h (Production\_CIP\_Schedule\_Rev31, FQ-331) |   |   |   |   |   |
| Hour starting | Monday | Tue - Fri | Saturday | Sunday / holiday |   |
| 00:00 | 0 | 600 | 600 | 0 |   |
| 01:00 | 0 | 200 | 200 | 0 |   |
| 02:00 | 0 | 0 | 0 | 400 |   |
| 03:00 | 0 | 0 | 0 | 400 |   |
| 04:00 | 200 | 200 | 150 | 0 |   |
| 05:00 | 200 | 200 | 150 | 0 |   |
| 06:00 | 0 | 0 | 0 | 0 |   |
| 07:00 | 0 | 0 | 0 | 0 |   |
| 08:00 | 0 | 0 | 0 | 0 |   |
| 09:00 | 0 | 0 | 0 | 0 |   |
| 10:00 | 0 | 0 | 0 | 0 |   |
| 11:00 | 0 | 0 | 0 | 0 |   |
| 12:00 | 700 | 700 | 900 | 0 |   |
| 13:00 | 500 | 500 | 1300 | 0 |   |
| 14:00 | 0 | 0 | 1200 | 0 |   |
| 15:00 | 0 | 0 | 700 | 0 |   |
| 16:00 | 0 | 0 | 300 | 0 |   |
| 17:00 | 0 | 0 | 0 | 0 |   |
| 18:00 | 0 | 0 | 0 | 0 |   |
| 19:00 | 0 | 0 | 0 | 0 |   |
| 20:00 | 1500 | 1500 | 0 | 0 |   |
| 21:00 | 1700 | 1700 | 0 | 0 |   |
| 22:00 | 1500 | 1500 | 0 | 0 |   |
| 23:00 | 1100 | 1100 | 0 | 0 |   |

**Sheet: Hourly**

| Hourly analysis, September 2025 to August 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every cell is a live formula. Row n here reads Src\_EMC row n-2, Src\_BAS row n-3 and Src\_PV row n-4 (the PV logger stays on EST, so its first row is our second hour). Blue band = today, green band = recommended. Yellow rows = BAS gap, interpolated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time |   |   |   |   |   |   |   |   |   |   | Source data |   |   |   |   |
| Hour no. | Local start | EMC hour ending | PV clock | Clocks agree | Month | Hour | Day type | Morning served | On-peak | Energy rate | Svc 1 import | Svc 2 import | POA | Module temp | Inverters on |
|   |   | HE | EST | 1=yes | 1st of | 0-23 |   |   | 1=yes | \$/kWh | kWh | kWh | W/m² | °C | count |
| 1 to 8,760 in elapsed order | From BAS time stamp (local, start of hour) | Src\_EMC | Src\_PV, one row earlier than local in elapsed hours | EMC date = BAS date, PV stamp = elapsed EST, local - EST = 0 or 1 h |   |   | Wk / Sat / Sun / Hol | From 20:00, the day type of tomorrow | Mon-Fri 14:00-19:00, Jun-Sep | LP-7 energy + WPCA | Src\_EMC | Src\_EMC | Src\_PV | Src\_PV | Src\_PV |
| 1 | 2025-09-01 | 1 | 2025-08-31 23:00 | 1 | 2025-09-01 | 0 | Wk | Wk | 0 | 0.0649 | 348.7 | 603.5 | 0 | 0 | 12 |
| 2 | 2025-09-01 01:00 | 2 | 2025-09-01 00:00 | 1 | 2025-09-01 | 1 | Wk | Wk | 0 | 0.0649 | 328.7 | 591.5 | 0 | 20.2 | 12 |
| 3 | 2025-09-01 02:00 | 3 | 2025-09-01 01:00 | 1 | 2025-09-01 | 2 | Wk | Wk | 0 | 0.0649 | 344.2 | 593.3 | 0 | 19.7 | 12 |
| 4 | 2025-09-01 03:00 | 4 | 2025-09-01 02:00 | 1 | 2025-09-01 | 3 | Wk | Wk | 0 | 0.0649 | 379.1 | 588.8 | 0 | 17 | 12 |
| 5 | 2025-09-01 04:00 | 5 | 2025-09-01 03:00 | 1 | 2025-09-01 | 4 | Wk | Wk | 0 | 0.0649 | 1058.1 | 626.3 | 0 | 19.4 | 12 |
| 6 | 2025-09-01 05:00 | 6 | 2025-09-01 04:00 | 1 | 2025-09-01 | 5 | Wk | Wk | 0 | 0.0649 | 1059.5 | 655.4 | 0 | 19.8 | 12 |
| 7 | 2025-09-01 06:00 | 7 | 2025-09-01 05:00 | 1 | 2025-09-01 | 6 | Wk | Wk | 0 | 0.0649 | 1098 | 626.2 | 0 | 20.6 | 12 |
| 8 | 2025-09-01 07:00 | 8 | 2025-09-01 06:00 | 1 | 2025-09-01 | 7 | Wk | Wk | 0 | 0.0649 | 1079.8 | 636.1 | 8 | 21.5 | 12 |
| 9 | 2025-09-01 08:00 | 9 | 2025-09-01 07:00 | 1 | 2025-09-01 | 8 | Wk | Wk | 0 | 0.0649 | 684.9 | 649.9 | 228 | 29.2 | 12 |
| 10 | 2025-09-01 09:00 | 10 | 2025-09-01 08:00 | 1 | 2025-09-01 | 9 | Wk | Wk | 0 | 0.0649 | 186.6 | 630.5 | 481 | 36.9 | 12 |
| 11 | 2025-09-01 10:00 | 11 | 2025-09-01 09:00 | 1 | 2025-09-01 | 10 | Wk | Wk | 0 | 0.0649 | 78.5 | 664.2 | 665 | 45.5 | 12 |
| 12 | 2025-09-01 11:00 | 12 | 2025-09-01 10:00 | 1 | 2025-09-01 | 11 | Wk | Wk | 0 | 0.0649 | 79.1 | 665.2 | 839 | 51.7 | 12 |
| 13 | 2025-09-01 12:00 | 13 | 2025-09-01 11:00 | 1 | 2025-09-01 | 12 | Wk | Wk | 0 | 0.0649 | 78.2 | 666.2 | 923 | 56.3 | 12 |
| 14 | 2025-09-01 13:00 | 14 | 2025-09-01 12:00 | 1 | 2025-09-01 | 13 | Wk | Wk | 0 | 0.0649 | 75.1 | 693.4 | 953 | 57.9 | 12 |
| 15 | 2025-09-01 14:00 | 15 | 2025-09-01 13:00 | 1 | 2025-09-01 | 14 | Wk | Wk | 1 | 0.1057 | 75.6 | 701.4 | 931 | 58.9 | 12 |
| 16 | 2025-09-01 15:00 | 16 | 2025-09-01 14:00 | 1 | 2025-09-01 | 15 | Wk | Wk | 1 | 0.1057 | 77.3 | 691.2 | 774 | 55 | 12 |
| 17 | 2025-09-01 16:00 | 17 | 2025-09-01 15:00 | 1 | 2025-09-01 | 16 | Wk | Wk | 1 | 0.1057 | 76.6 | 693.4 | 653 | 49.9 | 12 |
| 18 | 2025-09-01 17:00 | 18 | 2025-09-01 16:00 | 1 | 2025-09-01 | 17 | Wk | Wk | 1 | 0.1057 | 276.3 | 702 | 467 | 45.3 | 12 |
| 19 | 2025-09-01 18:00 | 19 | 2025-09-01 17:00 | 1 | 2025-09-01 | 18 | Wk | Wk | 1 | 0.1057 | 666.2 | 686.1 | 239 | 37 | 12 |
| 20 | 2025-09-01 19:00 | 20 | 2025-09-01 18:00 | 1 | 2025-09-01 | 19 | Wk | Wk | 0 | 0.0649 | 1126.1 | 667.2 | 28 | 30.9 | 12 |
| 21 | 2025-09-01 20:00 | 21 | 2025-09-01 19:00 | 1 | 2025-09-01 | 20 | Wk | Wk | 0 | 0.0649 | 857.6 | 627.9 | 0 | 27.4 | 12 |
| 22 | 2025-09-01 21:00 | 22 | 2025-09-01 20:00 | 1 | 2025-09-01 | 21 | Wk | Wk | 0 | 0.0649 | 840.8 | 767.5 | 0 | 27.5 | 12 |
| 23 | 2025-09-01 22:00 | 23 | 2025-09-01 21:00 | 1 | 2025-09-01 | 22 | Wk | Wk | 0 | 0.0649 | 801.1 | 754.7 | 0 | 26.2 | 12 |
| 24 | 2025-09-01 23:00 | 24 | 2025-09-01 22:00 | 1 | 2025-09-01 | 23 | Wk | Wk | 0 | 0.0649 | 787.6 | 727.8 | 0 | 24 | 12 |
| 25 | 2025-09-02 | 1 | 2025-09-01 23:00 | 1 | 2025-09-01 | 0 | Wk | Wk | 0 | 0.0649 | 667.2 | 748 | 0 | 24 | 12 |
| 26 | 2025-09-02 01:00 | 2 | 2025-09-02 00:00 | 1 | 2025-09-01 | 1 | Wk | Wk | 0 | 0.0649 | 520.2 | 741 | 0 | 21.4 | 12 |
| 27 | 2025-09-02 02:00 | 3 | 2025-09-02 01:00 | 1 | 2025-09-01 | 2 | Wk | Wk | 0 | 0.0649 | 481 | 723.5 | 0 | 22 | 12 |
| 28 | 2025-09-02 03:00 | 4 | 2025-09-02 02:00 | 1 | 2025-09-01 | 3 | Wk | Wk | 0 | 0.0649 | 502.7 | 595 | 0 | 21.9 | 12 |
| 29 | 2025-09-02 04:00 | 5 | 2025-09-02 03:00 | 1 | 2025-09-01 | 4 | Wk | Wk | 0 | 0.0649 | 1047.8 | 657.5 | 0 | 21.7 | 12 |
| 30 | 2025-09-02 05:00 | 6 | 2025-09-02 04:00 | 1 | 2025-09-01 | 5 | Wk | Wk | 0 | 0.0649 | 1077.7 | 661.3 | 0 | 20.5 | 12 |
| 31 | 2025-09-02 06:00 | 7 | 2025-09-02 05:00 | 1 | 2025-09-01 | 6 | Wk | Wk | 0 | 0.0649 | 1082 | 655.6 | 0 | 23.2 | 12 |
| 32 | 2025-09-02 07:00 | 8 | 2025-09-02 06:00 | 1 | 2025-09-01 | 7 | Wk | Wk | 0 | 0.0649 | 1062.5 | 662 | 7 | 22.8 | 12 |
| 33 | 2025-09-02 08:00 | 9 | 2025-09-02 07:00 | 1 | 2025-09-01 | 8 | Wk | Wk | 0 | 0.0649 | 820.1 | 659.8 | 139 | 27.2 | 12 |
| 34 | 2025-09-02 09:00 | 10 | 2025-09-02 08:00 | 1 | 2025-09-01 | 9 | Wk | Wk | 0 | 0.0649 | 416.5 | 659.5 | 348 | 35.7 | 12 |
| 35 | 2025-09-02 10:00 | 11 | 2025-09-02 09:00 | 1 | 2025-09-01 | 10 | Wk | Wk | 0 | 0.0649 | 144.9 | 662.7 | 533 | 41.4 | 12 |
| 36 | 2025-09-02 11:00 | 12 | 2025-09-02 10:00 | 1 | 2025-09-01 | 11 | Wk | Wk | 0 | 0.0649 | 76.1 | 684.5 | 582 | 45.4 | 12 |
| 37 | 2025-09-02 12:00 | 13 | 2025-09-02 11:00 | 1 | 2025-09-01 | 12 | Wk | Wk | 0 | 0.0649 | 77.8 | 697.6 | 840 | 54 | 12 |
| 38 | 2025-09-02 13:00 | 14 | 2025-09-02 12:00 | 1 | 2025-09-01 | 13 | Wk | Wk | 0 | 0.0649 | 75.6 | 697.1 | 835 | 55.2 | 12 |
| 39 | 2025-09-02 14:00 | 15 | 2025-09-02 13:00 | 1 | 2025-09-01 | 14 | Wk | Wk | 1 | 0.1057 | 76.8 | 685 | 654 | 50.8 | 12 |
| 40 | 2025-09-02 15:00 | 16 | 2025-09-02 14:00 | 1 | 2025-09-01 | 15 | Wk | Wk | 1 | 0.1057 | 76 | 687.5 | 751 | 51.5 | 12 |
| 41 | 2025-09-02 16:00 | 17 | 2025-09-02 15:00 | 1 | 2025-09-01 | 16 | Wk | Wk | 1 | 0.1057 | 75.5 | 711.3 | 628 | 50 | 12 |
| 42 | 2025-09-02 17:00 | 18 | 2025-09-02 16:00 | 1 | 2025-09-01 | 17 | Wk | Wk | 1 | 0.1057 | 314.8 | 708.3 | 436 | 43.8 | 12 |
| 43 | 2025-09-02 18:00 | 19 | 2025-09-02 17:00 | 1 | 2025-09-01 | 18 | Wk | Wk | 1 | 0.1057 | 790.2 | 690.9 | 149 | 35.5 | 12 |
| 44 | 2025-09-02 19:00 | 20 | 2025-09-02 18:00 | 1 | 2025-09-01 | 19 | Wk | Wk | 0 | 0.0649 | 1011.6 | 682.1 | 20 | 30.3 | 12 |
| 45 | 2025-09-02 20:00 | 21 | 2025-09-02 19:00 | 1 | 2025-09-01 | 20 | Wk | Wk | 0 | 0.0649 | 889.1 | 622.6 | 0 | 29 | 12 |
| 46 | 2025-09-02 21:00 | 22 | 2025-09-02 20:00 | 1 | 2025-09-01 | 21 | Wk | Wk | 0 | 0.0649 | 879 | 770.8 | 0 | 27.5 | 12 |
| 47 | 2025-09-02 22:00 | 23 | 2025-09-02 21:00 | 1 | 2025-09-01 | 22 | Wk | Wk | 0 | 0.0649 | 808.9 | 764.6 | 0 | 24.8 | 12 |
| 48 | 2025-09-02 23:00 | 24 | 2025-09-02 22:00 | 1 | 2025-09-01 | 23 | Wk | Wk | 0 | 0.0649 | 795.5 | 743.3 | 0 | 23.7 | 12 |
| 49 | 2025-09-03 | 1 | 2025-09-02 23:00 | 1 | 2025-09-01 | 0 | Wk | Wk | 0 | 0.0649 | 592 | 721.7 | 0 | 22 | 12 |
| 50 | 2025-09-03 01:00 | 2 | 2025-09-03 00:00 | 1 | 2025-09-01 | 1 | Wk | Wk | 0 | 0.0649 | 502.2 | 726.3 | 0 | 21.3 | 12 |
| 51 | 2025-09-03 02:00 | 3 | 2025-09-03 01:00 | 1 | 2025-09-01 | 2 | Wk | Wk | 0 | 0.0649 | 520 | 689.2 | 0 | 19.9 | 12 |
| 52 | 2025-09-03 03:00 | 4 | 2025-09-03 02:00 | 1 | 2025-09-01 | 3 | Wk | Wk | 0 | 0.0649 | 504.6 | 600.3 | 0 | 19.3 | 12 |
| 53 | 2025-09-03 04:00 | 5 | 2025-09-03 03:00 | 1 | 2025-09-01 | 4 | Wk | Wk | 0 | 0.0649 | 1043.8 | 631.5 | 0 | 19 | 12 |
| 54 | 2025-09-03 05:00 | 6 | 2025-09-03 04:00 | 1 | 2025-09-01 | 5 | Wk | Wk | 0 | 0.0649 | 1069.1 | 632.7 | 0 | 20.3 | 12 |

… (8,706 more rows and more columns in the original file)

**Sheet: Ideas\_Hourly**

| Two ideas tested hour by hour: the 10:00-16:00 ice timer, and moving the battery chargers to 10:00-16:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Timer: C-1 and C-2 build ice 10:00-16:00 every day, sun or no sun, to 1.50 in, and not at night. C-3 keeps the cooler. Chargers: 128 kW moved from 21:00-03:00 to 10:00-16:00, Mon-Sat. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Local start | Month | Timer: ice at start | Curve row | Ice | Max build | Timer on | Cond. temp | Capacity each | Full-load kW each | Ice built | Slide | C-1 + C-2 | Solar used | Svc 1 import | Svc 1 energy saving |
|   |   | TR-h |   | in | TR | 1=yes | °F | TR | kW | TR-h | fraction | kWh | kWh | kWh | \$ |
| 2025-09-01 | 2025-09-01 | 1697.4 | 5 | 1.35 | 289.44 | 0 | 76.8 | 204.92 | 158.92 | 0 | 0 | 0 | 0 | 348.7 | 0 |
| 2025-09-01 01:00 | 2025-09-01 | 1684.92 | 5 | 1.3435 | 290.288 | 0 | 76.1 | 205.34 | 157.204 | 0 | 0 | 0 | 0 | 328.7 | 0 |
| 2025-09-01 02:00 | 2025-09-01 | 1673.83 | 5 | 1.3376 | 291.041 | 0 | 75.5 | 205.7 | 155.726 | 0 | 0 | 0 | 0 | 344.2 | 0 |
| 2025-09-01 03:00 | 2025-09-01 | 1661.34 | 5 | 1.3311 | 291.89 | 0 | 75 | 206 | 154.489 | 0 | 0 | 0 | 0 | 379.1 | 0 |
| 2025-09-01 04:00 | 2025-09-01 | 1648.58 | 5 | 1.3244 | 292.756 | 0 | 75 | 206 | 154.489 | 0 | 0 | 0 | 0 | 1058.1 | 0 |
| 2025-09-01 05:00 | 2025-09-01 | 1585.24 | 5 | 1.2912 | 297.058 | 0 | 75.2 | 205.88 | 154.984 | 0 | 0 | 0 | 0 | 1059.5 | 0 |
| 2025-09-01 06:00 | 2025-09-01 | 1503.32 | 4 | 1.248 | 302.752 | 0 | 75.5 | 205.7 | 155.726 | 0 | 0 | 0 | 0 | 1098 | 0 |
| 2025-09-01 07:00 | 2025-09-01 | 1422.85 | 4 | 1.2001 | 311.386 | 0 | 76.1 | 205.34 | 157.204 | 0 | 0 | 0 | 0 | 1079.8 | 0 |
| 2025-09-01 08:00 | 2025-09-01 | 1332.73 | 4 | 1.1464 | 321.056 | 0 | 77.2 | 204.68 | 159.898 | 0 | 0 | 0 | 0 | 684.9 | 0 |
| 2025-09-01 09:00 | 2025-09-01 | 1252.44 | 4 | 1.0985 | 329.67 | 0 | 78.4 | 203.96 | 162.813 | 0 | 0 | 0 | 0 | 186.6 | 0 |
| 2025-09-01 10:00 | 2025-09-01 | 1163.94 | 4 | 1.0457 | 339.166 | 1 | 83.8 | 200.72 | 175.628 | 339.166 | 0.8449 | 310.389 | 167.905 | 220.985 | -9.2473 |
| 2025-09-01 11:00 | 2025-09-01 | 1424.23 | 4 | 1.2009 | 311.238 | 1 | 84.5 | 200.3 | 177.253 | 311.238 | 0.7769 | 295.605 | 295.605 | 79.1 | 0 |
| 2025-09-01 12:00 | 2025-09-01 | 1657.89 | 5 | 1.3293 | 292.124 | 1 | 85.7 | 199.51 | 180.397 | 292.124 | 0.7321 | 289.527 | 289.527 | 78.2 | 0 |
| 2025-09-01 13:00 | 2025-09-01 | 1866.23 | 5 | 1.4385 | 277.972 | 1 | 86.3 | 199.09 | 182.092 | 202.192 | 0.6981 | 206.271 | 206.271 | 75.1 | 0 |
| 2025-09-01 14:00 | 2025-09-01 | 1983.6 | 6 | 1.5 | 270 | 1 | 87.1 | 198.53 | 184.338 | 76.0375 | 0.68 | 79.531 | 79.531 | 75.6 | 0 |
| 2025-09-01 15:00 | 2025-09-01 | 1983.6 | 6 | 1.5 | 270 | 1 | 87.4 | 198.32 | 185.176 | 76.23 | 0.6807 | 80.1476 | 80.1476 | 77.3 | 0 |
| 2025-09-01 16:00 | 2025-09-01 | 1983.6 | 6 | 1.5 | 270 | 0 | 83.5 | 200.9 | 174.929 | 0 | 0 | 0 | 0 | 76.6 | 0 |
| 2025-09-01 17:00 | 2025-09-01 | 1910.7 | 5 | 1.4618 | 274.952 | 0 | 83.2 | 201.08 | 174.229 | 0 | 0 | 0 | 0 | 276.3 | 0 |
| 2025-09-01 18:00 | 2025-09-01 | 1836.87 | 5 | 1.4231 | 279.966 | 0 | 82.8 | 201.32 | 173.292 | 0 | 0 | 0 | 0 | 666.2 | 0 |
| 2025-09-01 19:00 | 2025-09-01 | 1765.5 | 5 | 1.3857 | 284.814 | 0 | 82 | 201.8 | 171.412 | 0 | 0 | 0 | 0 | 1017 | 7.0806 |
| 2025-09-01 20:00 | 2025-09-01 | 1702.33 | 5 | 1.3526 | 289.106 | 0 | 81 | 202.4 | 169.045 | 0 | 0 | 0 | 0 | 493.6 | 23.6236 |
| 2025-09-01 21:00 | 2025-09-01 | 1691.17 | 5 | 1.3467 | 289.863 | 0 | 80 | 203 | 166.662 | 0 | 0 | 0 | 0 | 493.6 | 22.5333 |
| 2025-09-01 22:00 | 2025-09-01 | 1679.2 | 5 | 1.3405 | 290.676 | 0 | 78.8 | 203.72 | 163.779 | 0 | 0 | 0 | 0 | 503.5 | 19.3142 |
| 2025-09-01 23:00 | 2025-09-01 | 1671.13 | 5 | 1.3362 | 291.224 | 0 | 77.6 | 204.44 | 160.872 | 0 | 0 | 0 | 0 | 505.6 | 18.3018 |
| 2025-09-02 | 2025-09-01 | 1658.27 | 5 | 1.3295 | 292.098 | 0 | 81.3 | 202.22 | 169.757 | 0 | 0 | 0 | 0 | 540.9 | 8.1969 |
| 2025-09-02 01:00 | 2025-09-01 | 1645.72 | 5 | 1.3229 | 292.95 | 0 | 80 | 203 | 166.662 | 0 | 0 | 0 | 0 | 520.2 | 0 |
| 2025-09-02 02:00 | 2025-09-01 | 1632.37 | 5 | 1.3159 | 293.857 | 0 | 79.6 | 203.24 | 165.704 | 0 | 0 | 0 | 0 | 481 | 0 |
| 2025-09-02 03:00 | 2025-09-01 | 1619.5 | 5 | 1.3092 | 294.731 | 0 | 79.7 | 203.18 | 165.944 | 0 | 0 | 0 | 0 | 502.7 | 0 |
| 2025-09-02 04:00 | 2025-09-01 | 1606.03 | 5 | 1.3021 | 295.647 | 0 | 79.4 | 203.36 | 165.224 | 0 | 0 | 0 | 0 | 1047.8 | 0 |
| 2025-09-02 05:00 | 2025-09-01 | 1534.38 | 5 | 1.2646 | 300.513 | 0 | 79.4 | 203.36 | 165.224 | 0 | 0 | 0 | 0 | 1077.7 | 0 |
| 2025-09-02 06:00 | 2025-09-01 | 1448.03 | 4 | 1.2151 | 308.684 | 0 | 79.9 | 203.06 | 166.423 | 0 | 0 | 0 | 0 | 1082 | 0 |
| 2025-09-02 07:00 | 2025-09-01 | 1349.8 | 4 | 1.1565 | 319.224 | 0 | 80.7 | 202.58 | 168.332 | 0 | 0 | 0 | 0 | 1062.5 | 0 |
| 2025-09-02 08:00 | 2025-09-01 | 1260.19 | 4 | 1.1031 | 328.839 | 0 | 80.8 | 202.52 | 168.57 | 0 | 0 | 0 | 0 | 820.1 | 0 |
| 2025-09-02 09:00 | 2025-09-01 | 1168.29 | 4 | 1.0483 | 338.699 | 0 | 82.1 | 201.74 | 171.647 | 0 | 0 | 0 | 0 | 416.5 | 0 |
| 2025-09-02 10:00 | 2025-09-01 | 1077.33 | 3 | 0.9931 | 349.474 | 1 | 86.9 | 198.67 | 183.778 | 349.474 | 0.8795 | 334.347 | 0 | 479.247 | -21.6991 |
| 2025-09-02 11:00 | 2025-09-01 | 1335.15 | 4 | 1.1478 | 320.796 | 1 | 88.1 | 197.83 | 187.124 | 320.796 | 0.8108 | 321.138 | 40.2768 | 356.961 | -18.2279 |
| 2025-09-02 12:00 | 2025-09-01 | 1562.9 | 5 | 1.2795 | 298.576 | 1 | 88.5 | 197.55 | 188.231 | 298.576 | 0.7557 | 308.318 | 308.318 | 77.8 | 0 |
| 2025-09-02 13:00 | 2025-09-01 | 1776.11 | 5 | 1.3913 | 284.094 | 1 | 88.8 | 197.34 | 189.059 | 284.094 | 0.7198 | 300.175 | 300.175 | 75.6 | 0 |
| 2025-09-02 14:00 | 2025-09-01 | 1977.29 | 5 | 1.4967 | 270.429 | 1 | 89.8 | 196.64 | 191.804 | 95.042 | 0.6876 | 103.99 | 71.8439 | 108.947 | -3.3979 |
| 2025-09-02 15:00 | 2025-09-01 | 1983.6 | 6 | 1.5 | 270 | 1 | 90 | 196.5 | 192.35 | 88.6317 | 0.687 | 97.3539 | 97.3539 | 76 | 0 |
| 2025-09-02 16:00 | 2025-09-01 | 1983.6 | 6 | 1.5 | 270 | 0 | 85.9 | 199.37 | 180.963 | 0 | 0 | 0 | 0 | 75.5 | 0 |
| 2025-09-02 17:00 | 2025-09-01 | 1899.37 | 5 | 1.4559 | 275.721 | 0 | 85.9 | 199.37 | 180.963 | 0 | 0 | 0 | 0 | 314.8 | 0 |
| 2025-09-02 18:00 | 2025-09-01 | 1822.99 | 5 | 1.4158 | 280.909 | 0 | 85.2 | 199.86 | 178.978 | 0 | 0 | 0 | 0 | 790.2 | 0 |
| 2025-09-02 19:00 | 2025-09-01 | 1746.43 | 5 | 1.3757 | 286.11 | 0 | 84.9 | 200.06 | 178.178 | 0 | 0 | 0 | 0 | 1011.6 | 0 |
| 2025-09-02 20:00 | 2025-09-01 | 1677.5 | 5 | 1.3396 | 290.792 | 0 | 84.3 | 200.42 | 176.79 | 0 | 0 | 0 | 0 | 511.1 | 24.5322 |
| 2025-09-02 21:00 | 2025-09-01 | 1667.05 | 5 | 1.3341 | 291.502 | 0 | 83.5 | 200.9 | 174.929 | 0 | 0 | 0 | 0 | 520.6 | 23.2602 |
| 2025-09-02 22:00 | 2025-09-01 | 1656.36 | 5 | 1.3285 | 292.227 | 0 | 82.5 | 201.5 | 172.589 | 0 | 0 | 0 | 0 | 490.5 | 20.6642 |
| 2025-09-02 23:00 | 2025-09-01 | 1644.34 | 5 | 1.3222 | 293.044 | 0 | 81.5 | 202.1 | 170.231 | 0 | 0 | 0 | 0 | 502.9 | 18.9897 |
| 2025-09-03 | 2025-09-01 | 1631.92 | 5 | 1.3157 | 293.887 | 0 | 76.7 | 204.98 | 158.676 | 0 | 0 | 0 | 0 | 501.6 | 5.867 |
| 2025-09-03 01:00 | 2025-09-01 | 1618.59 | 5 | 1.3087 | 294.793 | 0 | 75.8 | 205.52 | 156.465 | 0 | 0 | 0 | 0 | 502.2 | 0 |
| 2025-09-03 02:00 | 2025-09-01 | 1604.33 | 5 | 1.3012 | 295.762 | 0 | 75 | 206 | 154.489 | 0 | 0 | 0 | 0 | 520 | 0 |
| 2025-09-03 03:00 | 2025-09-01 | 1590.02 | 5 | 1.2937 | 296.734 | 0 | 75 | 206 | 154.489 | 0 | 0 | 0 | 0 | 504.6 | 0 |
| 2025-09-03 04:00 | 2025-09-01 | 1578.54 | 5 | 1.2877 | 297.514 | 0 | 75 | 206 | 154.489 | 0 | 0 | 0 | 0 | 1043.8 | 0 |
| 2025-09-03 05:00 | 2025-09-01 | 1507.41 | 5 | 1.2504 | 302.345 | 0 | 75 | 206 | 154.489 | 0 | 0 | 0 | 0 | 1069.1 | 0 |
| 2025-09-03 06:00 | 2025-09-01 | 1427.35 | 4 | 1.2028 | 310.903 | 0 | 75.6 | 205.64 | 155.972 | 0 | 0 | 0 | 0 | 1052.2 | 0 |
| 2025-09-03 07:00 | 2025-09-01 | 1335.79 | 4 | 1.1482 | 320.727 | 0 | 76.2 | 205.28 | 157.45 | 0 | 0 | 0 | 0 | 1062.3 | 0 |

… (8,704 more rows and more columns in the original file)

**Sheet: Src\_EMC**

| # Tobesofkee EMC - Interval Data Request IDR-26-1183   Customer: ECHECONNEE DAIRY FOODS INC   Prepared 09/08/2026 |   |   |   |   |
|---|---|---|---|---|
| # Svc 1 = Acct 70-4418-01 / Meter 88120477   Svc 2 = Acct 70-4418-02 / Meter 90236615   Schedule LP-7 (both) |   |   |   |   |
| # Values are kWh delivered to customer in the clock hour ENDING at HE, eastern prevailing time. DST: 11/02/2025 has HE 1-25, 03/08/2026 has HE 1-23. VEE status A=actual E=estimated |   |   |   |   |
| DATE | HE | SVC1\_KWH | SVC2\_KWH | VEE |
| 09/01/2025 | 1 | 348.7 | 603.5 | A |
| 09/01/2025 | 2 | 328.7 | 591.5 | A |
| 09/01/2025 | 3 | 344.2 | 593.3 | A |
| 09/01/2025 | 4 | 379.1 | 588.8 | A |
| 09/01/2025 | 5 | 1058.1 | 626.3 | A |
| 09/01/2025 | 6 | 1059.5 | 655.4 | A |
| 09/01/2025 | 7 | 1098 | 626.2 | A |
| 09/01/2025 | 8 | 1079.8 | 636.1 | A |
| 09/01/2025 | 9 | 684.9 | 649.9 | A |
| 09/01/2025 | 10 | 186.6 | 630.5 | A |
| 09/01/2025 | 11 | 78.5 | 664.2 | A |
| 09/01/2025 | 12 | 79.1 | 665.2 | A |
| 09/01/2025 | 13 | 78.2 | 666.2 | A |
| 09/01/2025 | 14 | 75.1 | 693.4 | A |
| 09/01/2025 | 15 | 75.6 | 701.4 | A |
| 09/01/2025 | 16 | 77.3 | 691.2 | A |
| 09/01/2025 | 17 | 76.6 | 693.4 | A |
| 09/01/2025 | 18 | 276.3 | 702 | A |
| 09/01/2025 | 19 | 666.2 | 686.1 | A |
| 09/01/2025 | 20 | 1126.1 | 667.2 | A |
| 09/01/2025 | 21 | 857.6 | 627.9 | A |
| 09/01/2025 | 22 | 840.8 | 767.5 | A |
| 09/01/2025 | 23 | 801.1 | 754.7 | A |
| 09/01/2025 | 24 | 787.6 | 727.8 | A |
| 09/02/2025 | 1 | 667.2 | 748 | A |
| 09/02/2025 | 2 | 520.2 | 741 | A |
| 09/02/2025 | 3 | 481 | 723.5 | A |
| 09/02/2025 | 4 | 502.7 | 595 | A |
| 09/02/2025 | 5 | 1047.8 | 657.5 | A |
| 09/02/2025 | 6 | 1077.7 | 661.3 | A |
| 09/02/2025 | 7 | 1082 | 655.6 | A |
| 09/02/2025 | 8 | 1062.5 | 662 | A |
| 09/02/2025 | 9 | 820.1 | 659.8 | A |
| 09/02/2025 | 10 | 416.5 | 659.5 | A |
| 09/02/2025 | 11 | 144.9 | 662.7 | A |
| 09/02/2025 | 12 | 76.1 | 684.5 | A |
| 09/02/2025 | 13 | 77.8 | 697.6 | A |
| 09/02/2025 | 14 | 75.6 | 697.1 | A |
| 09/02/2025 | 15 | 76.8 | 685 | A |
| 09/02/2025 | 16 | 76 | 687.5 | A |
| 09/02/2025 | 17 | 75.5 | 711.3 | A |
| 09/02/2025 | 18 | 314.8 | 708.3 | A |
| 09/02/2025 | 19 | 790.2 | 690.9 | A |
| 09/02/2025 | 20 | 1011.6 | 682.1 | A |
| 09/02/2025 | 21 | 889.1 | 622.6 | A |
| 09/02/2025 | 22 | 879 | 770.8 | A |
| 09/02/2025 | 23 | 808.9 | 764.6 | A |
| 09/02/2025 | 24 | 795.5 | 743.3 | A |
| 09/03/2025 | 1 | 592 | 721.7 | A |
| 09/03/2025 | 2 | 502.2 | 726.3 | A |
| 09/03/2025 | 3 | 520 | 689.2 | A |
| 09/03/2025 | 4 | 504.6 | 600.3 | A |
| 09/03/2025 | 5 | 1043.8 | 631.5 | A |
| 09/03/2025 | 6 | 1069.1 | 632.7 | A |
| 09/03/2025 | 7 | 1052.2 | 634.1 | A |
| 09/03/2025 | 8 | 1062.3 | 638 | A |

… (8,704 more rows in the original file)

**Sheet: Src\_PV**

| # Site: ECHECONNEE DAIRY PV-1   Logger CR-1000X s/n 41877   Clock: EST (UTC-5) all year, no DST   Timestamp = start of averaging hour |   |   |   |   |
|---|---|---|---|---|
| # POA\_WM2 plane-of-array irradiance; TMOD\_C back-of-module temp; INV\_ONLINE count of inverters communicating (12 installed, 125 kW each); PV\_AC\_KW = revenue-grade meter at 52-PV |   |   |   |   |
| TIMESTAMP | POA\_WM2 | TMOD\_C | INV\_ONLINE | PV\_AC\_KW |
| 2025-09-01 00:00 | 0 | 20.2 | 12 | 0 |
| 2025-09-01 01:00 | 0 | 19.7 | 12 | 0 |
| 2025-09-01 02:00 | 0 | 17 | 12 | 0 |
| 2025-09-01 03:00 | 0 | 19.4 | 12 | 0 |
| 2025-09-01 04:00 | 0 | 19.8 | 12 | 0 |
| 2025-09-01 05:00 | 0 | 20.6 | 12 | 0 |
| 2025-09-01 06:00 | 8 | 21.5 | 12 | 0 |
| 2025-09-01 07:00 | 228 | 29.2 | 12 | 421.3 |
| 2025-09-01 08:00 | 481 | 36.9 | 12 | 875.1 |
| 2025-09-01 09:00 | 665 | 45.5 | 12 | 988.5 |
| 2025-09-01 10:00 | 839 | 51.7 | 12 | 972.9 |
| 2025-09-01 11:00 | 923 | 56.3 | 12 | 998.8 |
| 2025-09-01 12:00 | 953 | 57.9 | 12 | 1027.2 |
| 2025-09-01 13:00 | 931 | 58.9 | 12 | 1051.7 |
| 2025-09-01 14:00 | 774 | 55 | 12 | 1040.2 |
| 2025-09-01 15:00 | 653 | 49.9 | 12 | 1025.3 |
| 2025-09-01 16:00 | 467 | 45.3 | 12 | 824.9 |
| 2025-09-01 17:00 | 239 | 37 | 12 | 429.3 |
| 2025-09-01 18:00 | 28 | 30.9 | 12 | 51 |
| 2025-09-01 19:00 | 0 | 27.4 | 12 | 0 |
| 2025-09-01 20:00 | 0 | 27.5 | 12 | 0 |
| 2025-09-01 21:00 | 0 | 26.2 | 12 | 0 |
| 2025-09-01 22:00 | 0 | 24 | 12 | 0 |
| 2025-09-01 23:00 | 0 | 24 | 12 | 0 |
| 2025-09-02 00:00 | 0 | 21.4 | 12 | 0 |
| 2025-09-02 01:00 | 0 | 22 | 12 | 0 |
| 2025-09-02 02:00 | 0 | 21.9 | 12 | 0 |
| 2025-09-02 03:00 | 0 | 21.7 | 12 | 0 |
| 2025-09-02 04:00 | 0 | 20.5 | 12 | 0 |
| 2025-09-02 05:00 | 0 | 23.2 | 12 | 0 |
| 2025-09-02 06:00 | 7 | 22.8 | 12 | 0 |
| 2025-09-02 07:00 | 139 | 27.2 | 12 | 255 |
| 2025-09-02 08:00 | 348 | 35.7 | 12 | 642.9 |
| 2025-09-02 09:00 | 533 | 41.4 | 12 | 923.8 |
| 2025-09-02 10:00 | 582 | 45.4 | 12 | 972.2 |
| 2025-09-02 11:00 | 840 | 54 | 12 | 983.9 |
| 2025-09-02 12:00 | 835 | 55.2 | 12 | 1024.2 |
| 2025-09-02 13:00 | 654 | 50.8 | 12 | 1041.3 |
| 2025-09-02 14:00 | 751 | 51.5 | 12 | 1003.8 |
| 2025-09-02 15:00 | 628 | 50 | 12 | 995.3 |
| 2025-09-02 16:00 | 436 | 43.8 | 12 | 757.7 |
| 2025-09-02 17:00 | 149 | 35.5 | 12 | 274.4 |
| 2025-09-02 18:00 | 20 | 30.3 | 12 | 35.2 |
| 2025-09-02 19:00 | 0 | 29 | 12 | 0 |
| 2025-09-02 20:00 | 0 | 27.5 | 12 | 0 |
| 2025-09-02 21:00 | 0 | 24.8 | 12 | 0 |
| 2025-09-02 22:00 | 0 | 23.7 | 12 | 0 |
| 2025-09-02 23:00 | 0 | 22 | 12 | 0 |
| 2025-09-03 00:00 | 0 | 21.3 | 12 | 0 |
| 2025-09-03 01:00 | 0 | 19.9 | 12 | 0 |
| 2025-09-03 02:00 | 0 | 19.3 | 12 | 0 |
| 2025-09-03 03:00 | 0 | 19 | 12 | 0 |
| 2025-09-03 04:00 | 0 | 20.3 | 12 | 0 |
| 2025-09-03 05:00 | 0 | 22 | 12 | 0 |
| 2025-09-03 06:00 | 7 | 22.2 | 12 | 0 |
| 2025-09-03 07:00 | 224 | 29.1 | 12 | 412.2 |
| 2025-09-03 08:00 | 463 | 38.6 | 12 | 810.1 |

… (8,703 more rows in the original file)

… (1 more sheets in the original file: Src\_BAS)
