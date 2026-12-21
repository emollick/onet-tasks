# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HM-07\_Index-Velocity\_Rating\_and\_Record\_r0.docx

[Open the file](output/HM-07_Index-Velocity_Rating_and_Record_r0.docx) · Word document, 440 KB

**HM-07 Index-Velocity Rating and Discharge Record**

| Method no.      | HM-07                                | Owner       | R. Owens                             |
|-----------------|--------------------------------------|-------------|--------------------------------------|
| Revision        | 0 (for check)                        | Reviewed by |                                      |
| Effective       | On signature                         | Used by     | Field crew and records               |
| Replaces        | Nothing. HM-04 Rev. 3 stays in force | Next review | After the second record year at TS01 |
| Approved (sign) |                                      | Date        |                                      |

**How to read it.** Clause numbers match HM-04 Rev. 3, so 4.6 here is the same subject as 4.6 there. Each clause carries a tag: **KEPT** (as HM-04), **CHANGED**, **DROPPED** (do not do it at these sites) or **NEW** (added at the end of its section). Where the reason is not plain from the clause, it follows in italics. Anything that belongs to one site is in an annex. Annex A is Timber Slough.

#### 1 Purpose and scope

1.1 **CHANGED** This method sets out how we measure discharge, build and maintain an index-velocity rating, and turn logged stage and velocity into a daily discharge record at a fixed gaging station.

1.2 **CHANGED** Use it where one stage can mean more than one discharge: backwater, a pool held from downstream, or flow that reverses. If one stage means one discharge within HM-04 5.6, use HM-04. *Why: at Timber Slough 10.1 ft carried 441 cfs on 27 May 2025 and 9.8 ft carried 1,057 cfs on 9 June.*

1.3 **CHANGED** Field staff work from sections 3, 4 and 6. Records staff work from sections 5 to 8. Both need the site annex. Write a new annex for each new site before its first record is computed.

1.4 **NEW** Terms. **Index velocity** is what the fixed meter (ADVM) reads in the part of the channel it can see. **Mean velocity** is discharge divided by the area of the whole section. The **standard section** is the surveyed section at the ADVM. The **rating** turns index velocity and stage into mean velocity. Then discharge = mean velocity x standard-section area at that stage.

#### 2 References

As HM-04: Sauer and Turnipseed, TM 3-A7. Turnipseed and Sauer, TM 3-A8. Rantz and others, Water-Supply Paper 2175. Mueller and others, TM 3-A22 (moving-bed tests). Added: Levesque and Oberg, Computing discharge using the index velocity method, USGS Techniques and Methods 3-A23.

#### 3 Station set-up

3.1 **KEPT** Each station has a gage datum tied to NAVD88 and at least two bench marks off the structure. Run levels at set-up, then once a year. Correct the staff if it is out by more than 0.02 ft.

3.2 **KEPT** The logger is set to Central Standard Time and stays there. It is not moved for daylight saving.

3.3 **CHANGED** The station description lists datum, bench marks, control, access and instrument details. Add the ADVM serial number, heading, pitch, roll, elevation, cell settings, index cells and standard-section date. Update it within five working days of any change.

3.4 **KEPT** At each visit read the staff and the logger together and write both down. If they differ by more than 0.03 ft, clean the sensor, read again, and reset only if the second reading still differs.

3.5 **NEW** Fix the ADVM to something that will not move, looking square across the channel. The rating belongs to that head in that position. If it is unbolted, turned or replaced, tell records the same day. A new rating starts from then.

3.6 **NEW** Log every cell, not only the onboard average. Choose the **index cells** once, from beam checks at the lowest pool: leave out the first cell (wake of the piling) and any cell where the amplitude stops falling with range. A rise of 5 counts or more over the cell before means the beam is hitting the surface, the bed or an object. Use the same index cells for the life of the rating.

3.7 **NEW** Do not change cell settings in the field to fix a bad cell. Records leaves the cell out instead. If the ADVM goes into setup mode for any reason, save the configuration before and after, and log the times and what changed. *Why: an onboard average that covers different cells before and after a date is two different velocities under one name.*

3.8 **NEW** Survey the standard section through the ADVM at set-up, once a year, and after any flood that 6.4 says moved the bed. Area runs from bank to bank of the channel that carries flow. Leave out low ground that fills with water but does not flow. Stop the area table where the water would go over the bank.

3.9 **NEW** Set alarms on velocity, not only on stage. A stage alarm cannot tell a flood from a pond. The office looks at the polled data every working day for the signs in 7.1. No alarm covers signal strength, so someone has to look.

#### 4 Discharge measurements

4.1 **KEPT** Use the boat ADCP where mean depth is over 1.5 ft. Use the wading rod and current meter below that.

4.2 **KEPT** Pick a measuring section that is straight and free of eddies. It need not be at the gage, as long as nothing enters or leaves between the two.

4.3 **CHANGED** ADCP measurements are at least four transects in reciprocal pairs with 720 seconds of total exposure. Add transects if any one is more than 5 percent from the mean. Below 0.2 ft/s that 5 percent cannot be met: run ten transects and at least 25 minutes instead, and record the scatter.

4.4 **CHANGED** Run a moving-bed test before every ADCP measurement **and use the result**. Loop test above about 1 ft/s; loop or stationary below. Bed speed = upstream closure / test time. If the transects used bottom track and bed speed is at least 0.04 ft/s and at least 1 percent of mean velocity, add bed speed x ADCP area to the discharge. Write both figures on the sheet. Transects on GPS need no correction. *Why: HM-04 recorded the test and stopped. Over a moving bed the boat thinks it is drifting upstream and reads low.*

4.5 **KEPT** Read the staff at the start and end of the measurement. If stage moved more than 0.1 ft, use the discharge-weighted mean gage height. (At these sites the staff must be the one at the ADVM.)

4.6 **CHANGED** Write start and end times in Central Standard Time. Set the field laptop to CST and leave it there. If it is on local time, write "local" and take an hour off in summer. *Why: each measurement is paired with the logger by the clock. An hour out pairs it with a different flow.*

4.7 **CHANGED** Rate each measurement Good (within 5 percent), Fair (within 8 percent) or Poor (worse than 8 percent), from conditions and transect spread. For slow flow also write the doubt in cfs. The grade does not decide whether it goes in the rating.

4.8 **CHANGED** Go no more than six weeks between measurements until the rating has 20, then no more than eight. Choose them by what the rating lacks, not by the calendar.

4.9 **NEW Look at the head before you measure.** Check signal strength against normal and look for drift. If something is on it, note the time, clear it, wait for two clean logged readings, then measure. Keep the boat out of the beams.

4.10 **NEW** Conditions to chase, in this order: faster than anything measured yet; upstream flow; high pool with little flow; the lowest flow that matters to the client. Set the call-out triggers in the annex. No boat work in darkness.

4.11 **NEW** Run and save a beam check at every service visit. Compare it with the last one at a similar stage. Log both the amplitude pattern and the normal signal strength.

#### 5 Building the rating

5.1 **CHANGED** Start a rating when there are ten eligible measurements covering at least three quarters of the stage range **and** of the index-velocity range on record. If the site reverses, at least one must be upstream flow.

5.2 **CHANGED** Every measurement is eligible, including slow, Poor and upstream ones. Leave one out only for a fault you can name in the discharge or in the ADVM reading, and list it with the reason. *Why: HM-04 drops flow under 0.20 ft/s and upstream flow. Those are the only measurements that show where the meter reads zero.*

5.3 **CHANGED** Do not take area and mean velocity from the measurement summary. Mean velocity for the rating = discharge (corrected by 4.4) / **standard-section** area at the mean gage height. *Why: the ADCP area is for another section. Mix the two and every discharge is out by the ratio of the areas.*

5.4 **CHANGED** Index velocity for a measurement: take the logged readings stamped from 15 minutes before the start to 15 minutes after the end, put a straight line through them, and read it at the middle of the measurement. (If the stamp is the start of the averaging interval, read it half an interval earlier.) Fit by least squares on plain axes: **V = Vi x (a + b x GH)**. Keep b only if it is more than twice its standard error. Add a constant only if it is too. Do not use logs. *Why: logs cannot take zero or upstream flow. The stage term is there because a meter at a fixed height sees a different part of the flow as the water deepens.*

5.5 **CHANGED** Carry the rating no further than 1.25 times the fastest measured index velocity, and never above the stage where water leaves the channel. There is no lower limit, but below the flow where 5.7 gives more than 10 percent, quote the uncertainty in cfs. *Why: half the lowest discharge means nothing where flow passes through zero.*

5.6 **CHANGED** The rating is accepted if it passes the table. A measurement is never dropped for missing the line. *Why: dropping the misses makes the rating look better than it is.*

| **Measured mean velocity** | **Accept the rating if**                                   | **One measurement outside the limit**                                        |
|----------------------------|------------------------------------------------------------|------------------------------------------------------------------------------|
| Over 0.4 ft/s, either way  | Two thirds within 5 percent, none more than 10 percent off | Recheck clock, moving bed, area and head. Keep it in unless a fault is found |
| 0.4 ft/s or less           | All within 0.04 ft/s                                       | Same. Percent is not used                                                    |

5.7 **NEW** State the 95 percent uncertainty of the rating as two parts. The **zero term** is twice the standard error of the constant when one is fitted, times the area. The **scale term** is twice the percent scatter of the measurements over 0.4 ft/s, plus an allowance for what scatter cannot show. Uncertainty of a day = square root of (zero term squared + scale term squared).

#### 6 Shifts

6.1 **DROPPED** Do not apply stage shifts. A measurement outside the 5.6 limits is a question, not a shift. Look for a cause: debris, head moved, cells changed, section changed, clock. *Why: a shift moves the stage scale of a stage-discharge curve. There is no such curve here.*

6.2 **CHANGED** If the cause has a date, the correction or new rating starts on that date. If no cause is found, keep the rating and measure again at the next chance. Do not prorate by time.

6.3 **CHANGED** Three misses in a row on the same side call for a new rating. A miss here means more than 3 percent, or more than 0.02 ft/s below 0.4 ft/s.

6.4 **NEW** Cheap check on the section: divide the ADCP area by the standard area at the same stage. The ratio should stay put. If it moves by more than 3 percent from its average, resurvey before computing further.

#### 7 Computing the record

7.1 **CHANGED** Screen stage for spikes, flat spots and gaps, as HM-04, and correct for staff readings by linear proration between visits where they differ by more than 3.4 allows. Screen velocity as well:

- bad-data values and missing rows;

- setup mode, from the field log;

- **signal strength** well above normal while velocity steps down and stage does not: debris on the head;

- cells that change their share of the total: debris, or a beam on the surface;

- a step in the onboard average on the date of a settings change.

7.2 **CHANGED** For each logged reading: index velocity is the mean of the index cells; look up area from stage; apply the rating; multiply. Daily mean discharge is the mean of the 15-minute discharges for the calendar day, Central Standard Time. Do not rate a daily mean velocity.

7.3 **DROPPED Do not set negative discharge to zero.** Upstream flow is real and is reported as negative. The daily value is net. Single readings below zero at very low flow are scatter and also stay in, because taking them out would bias the day high.

7.4 **CHANGED** Fill gaps under six hours by straight line, in stage and index velocity separately, unless stage shows a rise or a reversal inside the gap. Fill a longer gap by straight line only if both were steady on both sides (0.1 ft and 0.05 ft/s). Otherwise substitute and say what from. Do not use recession. *Why: a flood here can crest in three hours, and in backwater stage does not recede with flow.*

7.5 **CHANGED** Mark a day **e** if any reading in it was missing, filled or substituted. Show how many. *Why: HM-04 allowed six missing hours. Our agreement at TS01 (B-4.b) allows none, and one rule for every site is simpler.*

7.6 **NEW** If debris sits on the meter but it still reads in step with the flow, the logged velocity may be multiplied by a factor. Get the factor from the jump when it lodged, the jump when it cleared, and any measurement in between. If they disagree by more than 15 percent, treat the period as a gap.

7.7 **NEW** Mark a day **x** if any reading goes more than 5 percent past the fastest measured index velocity in either direction, or more than 0.2 ft above the highest measured stage.

7.8 **CHANGED** Report daily values as below. Below 100 cfs the last figure is 1 cfs. *Why: tenths and hundredths of a cfs claim more than a velocity meter in a wide pool can see.*

| **Daily discharge (cfs), either direction** | **Report to**         |
|---------------------------------------------|-----------------------|
| Below 100                                   | 1                     |
| 100 and over                                | 3 significant figures |

7.9 **NEW** Volumes come from unrounded daily values and are net. Give each with its uncertainty, assuming every day is off the same way. The peak is the highest 15-minute value, with date, time and whether it was measured.

7.10 **NEW** Count a **reversal** when the hourly mean index velocity goes more than 0.05 ft/s upstream. It runs from zero to zero. Report start, length, hardest flow and volume.

7.11 **NEW** Keep one row per 15-minute slot with the logger file line number, logged values, code, values used, area, velocity and discharge. Anyone must be able to go from a day to the file and back.

#### 8 Grading and review

8.1 **CHANGED** Grade each period on the HM-04 scale, but only where the 5.7 uncertainty is mostly percent. Elsewhere write the uncertainty in cfs in place of a grade.

| **Grade** | **95 percent of daily values are within**                             |
|-----------|-----------------------------------------------------------------------|
| Excellent | 5 percent                                                             |
| Good      | 10 percent                                                            |
| Fair      | 15 percent                                                            |
| Poor      | More than 15 percent                                                  |
| In cfs    | Daily mean velocity too slow for a percentage: give plus or minus cfs |

8.2 **KEPT** Records are worked by one person and checked by another before anything goes to the client.

8.3 **CHANGED** Keep the rating, the measurement list, the rating log and the raw logger files together in the station folder, with the ADVM configuration files, beam checks and section surveys. Never overwrite a raw file.

8.4 **NEW** Before release, compare the uncertainty with every use the client has told us about. If the record does not support one, say so in writing with the record.

#### 9 Revision history

| **Rev.** | **Date** | **Change**                           | **By** |
|----------|----------|--------------------------------------|--------|
| 0        |          | First issue. Built from HM-04 Rev. 3 |        |

#### Annex A TS01 Timber Slough at Kelly Crossing Road

A1 to A4 are for our crew and records staff. **A5 is written for the District and can be read on its own.**

##### A1 Station settings

| **Item**                      | **Setting**                                                                                                  |
|-------------------------------|--------------------------------------------------------------------------------------------------------------|
| **Index velocity**            | Mean of cells 2 to 5, 7 to 23 ft from the head. Not the logged vx_avg                                        |
| **Standard section**          | 26 March 2025, left bank pin to berm crest (station 0 to 104 ft). Swale behind the berm left out             |
| **Stage**                     | As logged. Every staff check is within 0.02 ft                                                               |
| **Normal signal strength**    | 20 to 34 dB. Over 36 dB, look at the meter                                                                   |
| **ADCP area / standard area** | 1.10 on average; 1.08 to 1.12 over 25 measurements. No change after the 20 February flood                    |
| **Rating measured over**      | Index velocity -0.43 to 3.19 ft/s. Stage 5.19 to 11.83 ft. Discharge 94 cfs upstream to 1,918 cfs downstream |
| **Rating must stop at**       | Index velocity 4.0 ft/s, or stage 13.9 ft (berm crest), whichever comes first                                |

(picture: Figure A1. Standard section, looking downstream, with the cells used.)

*Figure A1. Standard section, looking downstream, with the cells used.*

##### A2 The rating

**Mean velocity = index velocity x (0.7060 + 0.01823 x gage height)**

Discharge = mean velocity x standard-section area. Velocities in ft/s, gage height in ft. Rating no. 1, from 1 April 2025. Example: index velocity 1.00 ft/s at 8.00 ft gives 0.852 ft/s x 375 sq ft = 320 cfs.

(picture: Figure A2. Left: measured discharge against stage. Right: the same measurements against index velocity. Discharges are corrected for moving bed.)

*Figure A2. Left: measured discharge against stage. Right: the same measurements against index velocity. Discharges are corrected for moving bed.*

**How good it is.** 24 of the 25 measurements are in the fit. Standard error is 0.027 ft/s; without the stage term it would be 0.053. All 19 measurements faster than 0.4 ft/s are within 5 percent, with a scatter of 2.4 percent. All five slower ones are within 0.03 ft/s. It passes 5.6. The one measurement that used GPS, which a moving bed cannot touch, plots within 3 percent.

**Where it stops being good.**

| **Condition**                                                                                                             | **95 percent uncertainty**                                                                     | **Days** |
|---------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|----------|
| Mean velocity over 0.25 ft/s, inside the measured range. That is over about 50 cfs at low pool and 110 cfs at a 9 ft pool | 6 to 10 percent                                                                                | 43       |
| Slower than that, either direction                                                                                        | 0.02 ft/s x area, a little more near the top: 4 cfs at 5 ft, 6 at 7 ft, 9 at 9 ft, 10 at 10 ft | 312      |
| Past the highest measurement (20 February)                                                                                | 10 percent, by judgement                                                                       | 1        |
| Raft on the meter (24 to 30 October)                                                                                      | 15 percent, by judgement                                                                       | 7        |
| Battery gap (18 and 19 January)                                                                                           | 6 to 7 cfs, by judgement                                                                       | 2        |

The low end is limited by the zero. Fitted with a constant, the rating gives 0.002 ft/s at no flow, give or take 0.022. The boat cannot narrow that: at 5 cfs its own passes scattered by 19 percent. Upstream flow rests on one measurement.

**The calls behind it, and what each is worth.** HM-04 as written would have changed the result as shown.

| **Call**                                                           | **What the evidence was**                                                                                                                                     | **If we had not**                                                    |
|--------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| Took an hour off summer measurement times                          | With it off, all 50 staff readings in the measurement workbook match the logger within 0.07 ft. Left on, they miss by up to 2.1 ft                            | Scatter 6 to 7 times worse. Year 11% low                             |
| Used standard area, not ADCP area                                  | ADCP section is 10% larger at every stage                                                                                                                     | Every value 9% low                                                   |
| Corrected nos. 5, 8, 9 and 21 for moving bed                       | Loop tests show bed speeds of 0.05 to 0.21 ft/s. No. 12 also had a moving bed but used GPS. No. 3 (0.029 ft/s) is under the limit                             | Peak 8% low. Scatter 1.6 times worse                                 |
| Used cells 2 to 5 all year                                         | Beam checks show cells 7 and 8, and at times 6, hitting the surface at pools below about 5.7 ft. On 16 September the onboard average went from 35 ft to 23 ft | vx_avg is two velocities: 2% high before, 5% low after. Peak 10% low |
| Left no. 17 out                                                    | Raft on the head until 11:50 CST; the measurement was 09:20 to 09:58                                                                                          | A false point at 2.7 times the rating                                |
| Kept slow, Poor and upstream measurements (nos. 1, 11, 13, 19, 22) | They plot on the line                                                                                                                                         | No evidence for the zero or for upstream flow                        |
| Left the swale out of the area                                     | Dry at the 26 May crest, no sign of flow after 20 February. High-water line 1.5 ft below the berm crest                                                       | Peak 8% high                                                         |
| Kept negative flow                                                 | Boat measured 94 cfs upstream on 11 December                                                                                                                  | Year 0.5% high; four reversals lost                                  |
| Scaled the raft week by 2.80                                       | Three estimates: 2.70 when it lodged, 2.96 when it cleared, 2.74 from no. 17                                                                                  | October 45% low                                                      |

##### A3 The raft, 24 to 30 October 2025

(picture: Figure A3. Signal strength and velocity while the willow raft was on the meter (CST).)

*Figure A3. Signal strength and velocity while the willow raft was on the meter (CST).*

It lodged between 18:15 and 18:30 on the rising flood of 24 October. Signal strength went from 29 to 42 dB and velocity fell by more than half in one reading, while stage kept rising. It was in plain sight in the polled data for six days. That is why 3.9 asks for a look every working day.

##### A4 The six crew days left, to 30 September 2026

Two things limit this record. The larger is the meter's zero: it makes up most of the uncertainty in the annual volume and all of the trouble with the 5 cfs permit. A boat cannot fix it. Wading at the Old Mill Road culvert can, because the same few cfs pass there in a fast, shallow, measurable stream with a free drop. A wading of 5 cfs is good to a few tenths of a cfs. So four days each pair a wading at the culvert with a boat measurement at TS01, 1.6 miles downstream, and two are held for flow we have not caught.

| **Day** | **When**                                                                        | **What the crew does**                                                                 | **What it buys**                                                               |
|---------|---------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| 1       | By 15 May                                                                       | Culvert: levels on the apron, staff plate, first wading. TS01: boat measurement        | Culvert ready before 1 July. Keeps the eight-week limit (last was 27 March)    |
| 2       | 22 to 26 June                                                                   | TS01: **resurvey the section** and run levels. Culvert: second wading                  | Meets B-5.c after the spring floods and before the permit season               |
| 3       | 20 to 24 July                                                                   | Culvert wading, TS01 boat measurement, same morning, dry weather                       | Permit season; meter zero                                                      |
| 4       | By 11 September                                                                 | Same again at the lowest flow of the summer                                            | Permit season; meter zero                                                      |
| 5       | Call-out, flood. Hold to 30 September                                           | Boat at TS01 as near the crest as daylight allows                                      | Top of the rating. Target: faster than 3.2 ft/s index velocity or over 11.8 ft |
| 6       | Call-out, upstream flow or a pool over 9 ft with little flow. Hold to 14 August | Boat at TS01. If not called by 14 August, use it for a third paired day in late August | A second point on upstream flow, or a fifth look at the zero                   |

**Triggers.** Set velocity alarms at 1.5 ft/s (warning), 2.0 ft/s (flood) and -0.10 ft/s (upstream). Go on a flood if velocity is still rising at 2.0 ft/s and the crew can be working with two hours of daylight left. Last year 2.0 ft/s was passed five times, and flow stayed above it for 5 to 15 hours, so a four-hour call-out still finds fast water. Upstream spells lasted 8 to 11.5 hours. A flood comes first if both compete. B-5.d rules out boat work in the dark, so a night crest like 20 February will be caught on its falling side or not at all.

**Not in the six days.** Beam checks, staff readings and downloads stay with the monthly service visit. If day 5 is never called, it is not billed. If a flood on day 5 or later moves the area ratio by more than 3 percent, the survey has to be repeated, and that would need an amendment once the six days are gone. Levels at TS01 were last run on 16 September 2025; day 2 covers this year.

#### A5 For the District: what the first-year record tells you

These sections answer the four questions and the point about accuracy in Mr. Palmer's email of 2 April 2026. The record runs from 1 April 2025 to 31 March 2026. Times are Central Standard Time. "Plus or minus" means we expect the true figure to be inside that range 95 times in 100.

| **Question**          | **Short answer**                                                                                                                                     |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Net volume**     | About 35,300 acre-feet for the year, plus or minus 4,400. Months are below                                                                           |
| **2. Peak**           | 2,350 cfs at 03:45 on 20 February 2026. Trust it to 10 percent: 2,100 to 2,600. Nobody measured it                                                   |
| **3. Backwards flow** | It happens. Four times, 8 to 11.5 hours each, up to about 105 cfs. We measured one from a boat                                                       |
| **4. Permit, 5 cfs**  | **No. Please do not attach the daily values as proof.** They cannot show 5 cfs. A gage at the Old Mill Road culvert can, if it is in place by 1 July |
| **Accuracy**          | The 10 percent clause is met on 43 of 365 days. We propose wording that fits the site                                                                |

##### A5.1 Net volume

| **Month**      | **Net volume (ac-ft)** | **Plus or minus (ac-ft)** | **Highest day (cfs)** | **Remark**                                 |
|----------------|------------------------|---------------------------|-----------------------|--------------------------------------------|
| April 2025     | 3,440                  | 360                       | 706                   |                                            |
| May 2025       | 7,940                  | 630                       | 933                   |                                            |
| June 2025      | 3,610                  | 410                       | 483                   |                                            |
| July 2025      | 460                    | 250                       | 52                    | Nearly all low flow. Good to about half    |
| August 2025    | 730                    | 250                       | 178                   | One storm, on the 22nd, carried about half |
| September 2025 | 820                    | 240                       | 162                   |                                            |
| October 2025   | 2,660                  | 440                       | 333                   | Seven days estimated; debris on the meter  |
| November 2025  | 2,010                  | 320                       | 315                   |                                            |
| December 2025  | 1,370                  | 300                       | 174                   | Includes the largest backwards flow        |
| January 2026   | 2,890                  | 380                       | 295                   | Two days estimated; battery                |
| February 2026  | 5,750                  | 560                       | 1,340                 | 4,000 of this passed on 20 to 23 February  |
| March 2026     | 3,660                  | 410                       | 384                   |                                            |
| **Year**       | **35,330**             | **4,380**                 | **1,340**             |                                            |

**For the pump schedule.** The winter months (November to March) total about 15,700 acre-feet and each is good to 10 to 22 percent. That is sound enough to plan with. Two cautions. It is one winter: a single storm brought nearly 70 percent of February. And it is the water that got out past the gage on its own. It does not show water that could not drain while the river was up. The pool averaged over 7.5 ft on 53 days, and on 31 of those less than 110 cfs was leaving. Use the daily table for timing, not only the monthly totals.

##### A5.2 The 20 February flood

**2,350 cfs at 03:45 on 20 February 2026, plus or minus 10 percent.** It is also the highest discharge of the record year. Stage was 12.43 ft then and reached 12.48 ft at 04:15.

What the board can rely on: the meter worked all night, and flow stayed above 2,200 cfs from 03:30 to 06:00, so this is not one odd reading. The water stayed inside the channel. Our technician found the high-water line 1.5 ft below the berm crest that morning, which agrees with the gage.

What it rests on: the crest came in the dark, when crews may not work from the boat. The highest flow we have measured is 1,918 cfs, on 26 May 2025. The peak is 23 percent above that, so it depends on the meter and on our rating holding a little beyond where it has been tested. A measurement in a larger flood could move it. One crew day is held for that.

##### A5.3 Flow running backwards

| **Start (CST)**    | **Length (hours)** | **Hardest flow upstream (cfs)** | **Average (cfs)** | **Sent upstream (ac-ft)** | **Other evidence**                                                         |
|--------------------|--------------------|---------------------------------|-------------------|---------------------------|----------------------------------------------------------------------------|
| 13 May 2025, 02:45 | 8.0                | 62                              | 40                | 26                        | Foam seen drifting upstream; river release that morning                    |
| 1 Oct 2025, 06:00  | 8.0                | 51                              | 30                | 20                        | Gage only                                                                  |
| 11 Dec 2025, 06:30 | 11.5               | 106                             | 63                | 60                        | **Boat measurement: 94 cfs upstream, six passes.** Corps release overnight |
| 4 Feb 2026, 22:45  | 8.0                | 65                              | 40                | 26                        | Gage only                                                                  |
| **All four**       | **35.5**           | **106**                         |                   | **132**                   |                                                                            |

So it runs backwards rarely (under half a percent of the year) and gently, but it does happen. All four follow one pattern: the pool rises 1 to 2.5 ft with no storm flow coming down the slough, which is the river backing in. For two of them our crew noted a release on the river. For the other two we have not seen release records; asking the Corps for 1 October 2025 and 4 to 5 February 2026 would settle it. The strongest reply to the Corps is 11 December. Our crew was on the water and measured it with a separate instrument.

Single readings dip below zero about 5 percent of the time. Nearly all of that is the meter's scatter at low flow, and we do not count it.

##### A5.4 The 5 cfs permit condition

**The record does not support this use. This is our written notice under Exhibit B-6.** Please do not attach the daily values to the permit report as proof.

(picture: Figure A4. Daily mean discharge, July to September 2025, with its 95 percent range. Storm peaks run off the top.)

*Figure A4. Daily mean discharge, July to September 2025, with its 95 percent range. Storm peaks run off the top.*

At low pool the slough at Kelly Crossing is about 200 square feet of nearly still water. Five cfs through it moves at 0.025 ft per second, about a foot and a half a minute. The meter can be off by 0.02. So a daily value of 5 means somewhere between 1 and 9.

| **1 July to 30 September 2025**                                                          | **Days** |
|------------------------------------------------------------------------------------------|----------|
| Shown to be 5 cfs or more (storm days and the days after)                                | 17       |
| Could be either side of 5 cfs                                                            | 74       |
| Below 5 cfs even at the top of its range (3 August, by 0.2 cfs; one in 92 can be chance) | 1        |
| Total                                                                                    | 92       |

You should also know that on 63 of the 92 days our figure itself is below 5 cfs (55 once rounded to whole cfs, as in the daily table). On quiet days it averages about 4, plus or minus 4. That is not evidence that you missed the condition, and it is not evidence that you met it. Attached as it stands, it would read as 55 failures. If the report for last summer is still to go in, we suggest it says that flow was recorded but the gage cannot resolve 5 cfs. This summer's work at the culvert should pin down the meter's zero and may let us say more about last summer. Please do not plan on it.

**What would work.** Measure where the water is quick. The Old Mill Road culvert, 1.6 miles upstream, has a concrete apron with a free drop of about 0.8 ft and can be waded below about 20 cfs. There one stage means one flow, and 5 cfs can be measured to within a few tenths.

- **By 15 May:** you confirm with the permitting agency that flow at the culvert is acceptable. Ask where the permit says the 5 cfs is to be measured. The two storm drains below the culvert are dry except in rain, so dry-weather flow at the culvert is the flow going down the slough.

- **By 29 May:** a written amendment. The agreement covers one station, and this is a second (B-1). It would add a stage recorder at the culvert, read every 15 minutes, with data checked weekly in season.

- **By 26 June:** recorder in and two wading measurements made. Two more follow in July and September, and a fifth is likely. The crew days come from the six already authorized. The recorder is extra and is not priced here.

- **1 July to 30 September:** a daily low-flow record, each day marked over or under 5 cfs. If a day is under, you will know within the week and can act on it.

If the recorder is not agreed in time, the fallback is a staff plate on the apron with the 5 cfs level marked after the first wadings, and a dated photograph by your staff each day. That shows one moment a day, not the whole day. Limits of either way: four or five wadings is fewer than we normally require for a rating, so we would use it for low flow only. A high river can drown the drop, and we will find that level in May. The pool also stores and releases water as it rises and falls, roughly 0.6 cfs for each 0.1 ft in a day, so the culvert and Kelly Crossing will not match exactly.

##### A5.5 The accuracy clause

**Ten percent is the right way to describe this gage when the water is moving, and the wrong way when it is not.** A percentage shrinks with the flow. The meter's error does not. It can be off by about 0.02 ft per second whatever the flow, and that small error is multiplied by the whole width and depth of the slough. At 500 cfs it is lost. At 10 cfs it is 40 percent, and at zero flow no percentage means anything.


… (the rest is in the original file)

## TS01\_first-year\_record\_2025-26.xlsx

[Open the file](output/TS01_first-year_record_2025-26.xlsx) · Excel workbook, 5.8 MB

**Sheet: Read me**

| TS01 Timber Slough at Kelly Crossing Road |   |
|---|---|
| First-year discharge record, 1 April 2025 to 31 March 2026. Computed by HM-07. |   |
| Status |   |
| Status | For check. Not released until checked and signed. |
| Worked by |   |
| Checked by / date |   |
| Signed by / date |   |
| Main results |   |
| Net volume, year | About 35,300 ac-ft, plus or minus 4,400 |
| Peak | 2,350 cfs on 20 Feb 2026 at 03:45 CST, plus or minus 10 percent. Not measured; from the rating. |
| Ran backwards | 4 times, 35.5 hours in all, up to 106 cfs upstream |
| Days marked e | 18 of 365 (9 of them rest on more than three filled or substituted readings) |
| Days within 10 percent | 43 of 365. Exhibit B-4.a asks for 347. See HM-07 A5.5 |
| Sheets |   |
| Results | Monthly and annual volumes, the peak, the 10 percent count, the July to September count |
| Daily table | Daily means laid out by month, one page, for the District |
| Reversals | The four times the slough ran backwards |
| Daily | One line per day: value, mark, uncertainty, and the rows it came from |
| Measurements | All 25 measurements, with the clock, moving-bed and area corrections shown |
| Rating | The rating, its fit, its limits, the uncertainty terms and the raft factor |
| Area | Surveyed section and stage-area table |
| Estimates | What was filled or substituted, when, how and why |
| Trace a day | Type a date, see its 96 readings and their logger file lines |
| Checks | Totals that must agree, and where to look hardest |
| 15-min | Every 15-minute slot of the year, from logged values to discharge |
| To trace a day by hand |   |
| 1 | Find the date on Daily. Columns B and C give its rows on 15-min. Columns D and E give its lines in the logger file. |
| 2 | On 15-min, columns A to I are the logger file as it stands. Column J is the mean of cells 2 to 5. Column K says whether the reading was used (ok) or filled. |
| 3 | Columns L and M are the stage and index velocity used. N looks up the area. O applies the rating. P is N times O. |
| 4 | The day is the plain mean of its 96 values in P. |
| Or | Type the date on Trace a day. |
| Codes on 15-min |   |
| ok | Used as logged |
| G | Short gap or bad reading. Straight line between neighbours |
| R | Raft on the meter. Logged velocity multiplied by the raft factor |
| B | Battery gap. Straight line |
| Colours | Blue figures are typed inputs. Orange cells are estimated. Red marks the day past the highest measurement. |
| Source files |   |
| Logger | TS01\_advm\_15min\_20250401-20260331.csv |
| Measurements | TS01\_discharge\_measurements.xlsx |
| Section | TS01\_standard\_section\_20250326.csv |
| Other | TS01\_field\_log\_2025-26.pdf, TS01\_beam\_checks.csv, TS01\_advm\_config\_20250327.txt, TS01\_advm\_config\_20250916.txt |

**Sheet: Results**

| TS01 first-year record: results |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 April 2025 to 31 March 2026, Central Standard Time. Upstream flow negative. All figures come from the Daily and 15-min sheets. |   |   |   |   |   |   |   |   |   |   |
| Monthly and annual volume |   |   |   |   |   |   |   |   |   |   |
| Month | Net volume (ac-ft) | 95% uncertainty, plus or minus (ac-ft) | Uncertainty (% of volume) | Mean discharge (cfs) | Highest day (cfs) | Lowest day (cfs) | Days marked e | Days marked x | Days within 10% (B-4.a) | Days in month |
| April 2025 | 3442.71 | 362.325 | 0.1052 | 57.8566 | 706 | 5 | 1 | 0 | 4 | 30 |
| May 2025 | 7936.18 | 627.894 | 0.0791 | 129.07 | 933 | -4 | 0 | 0 | 11 | 31 |
| June 2025 | 3609.68 | 412.656 | 0.1143 | 60.6627 | 483 | 5 | 1 | 0 | 5 | 30 |
| July 2025 | 456.388 | 246.126 | 0.5393 | 7.4224 | 52 | 2 | 1 | 0 | 0 | 31 |
| August 2025 | 731.291 | 245.953 | 0.3363 | 11.8933 | 178 | 1 | 1 | 0 | 1 | 31 |
| September 2025 | 815.007 | 237.639 | 0.2916 | 13.6966 | 162 | 2 | 1 | 0 | 2 | 30 |
| October 2025 | 2658.95 | 440.464 | 0.1657 | 43.2436 | 333 | -6 | 7 | 0 | 1 | 31 |
| November 2025 | 2005.32 | 316.894 | 0.158 | 33.7006 | 315 | 5 | 1 | 0 | 3 | 30 |
| December 2025 | 1370.97 | 303.694 | 0.2215 | 22.2967 | 174 | -25 | 1 | 0 | 4 | 31 |
| January 2026 | 2893.44 | 382.891 | 0.1323 | 47.0573 | 295 | 5 | 2 | 0 | 3 | 31 |
| February 2026 | 5747.96 | 561.173 | 0.0976 | 103.497 | 1340 | -6 | 0 | 1 | 4 | 28 |
| March 2026 | 3662.64 | 406.157 | 0.1109 | 59.5672 | 384 | 7 | 2 | 0 | 5 | 31 |
| Year | 35330.5 | 4378.23 | 0.1239 | 48.8013 | 1340 | -25 | 18 | 1 | 43 | 365 |
| Report volumes to the nearest 10 ac-ft. 1 cfs for a day = 1.983471 ac-ft. The uncertainty assumes every day in the month is off the same way, which is the cautious view: an error in where the meter reads zero does not average out. |   |   |   |   |   |   |   |   |   |   |
| The year's peak |   |   |   |   |   |   |   |   |   |   |
| Maximum discharge (cfs) | 2352.46 | Largest 15-minute value of the year. Report as 2,350 cfs |   |   |   |   |   |   |   |   |
| Date and time (CST) | 2026-02-20 03:45 | Start of the 5-minute average. Flow was above 2,200 cfs from 03:30 to 06:00 |   |   |   |   |   |   |   |   |
| Stage at that time (ft) | 12.43 |   |   |   |   |   |   |   |   |   |
| Highest stage (ft) | 12.48 | Reached at 04:15. The high-water line Aaron found, 1.5 ft below the berm crest, is 12.4 ft |   |   |   |   |   |   |   |   |
| Index velocity at the peak (ft/s) | 3.554 |   |   |   |   |   |   |   |   |   |
| 95% range, low (cfs) | 2117.21 | Report as 2,100 |   |   |   |   |   |   |   |   |
| 95% range, high (cfs) | 2587.7 | Report as 2,600 |   |   |   |   |   |   |   |   |
| Highest measured discharge (cfs) | 1918.25 | Measurement 9, 26 May 2025, after moving-bed correction. 1,767 as saved |   |   |   |   |   |   |   |   |
| Peak over highest measured | 0.2264 | Nobody measured the peak: it came and went in the dark |   |   |   |   |   |   |   |   |
| Second-highest flood (cfs) | 2034.45 | 26 May 2025 |   |   |   |   |   |   |   |   |
| Days against the 10 percent clause (B-4.a) |   |   |   |   |   |   |   |   |   |   |
| Days in the record | 365 |   |   |   |   |   |   |   |   |   |
| Days within 10 percent | 43 | The clause needs 95 percent of days, which is 347 |   |   |   |   |   |   |   |   |
| Share of days | 0.1178 |   |   |   |   |   |   |   |   |   |
| Share of the year's volume on those days | 0.5496 |   |   |   |   |   |   |   |   |   |
| 1 July to 30 September 2025 against 5 cfs |   |   |   |   |   |   |   |   |   |   |
| Days in the season | 92 |   |   |   |   |   |   |   |   |   |
| Days computed below 5.0 cfs (55 after rounding) | 63 | Before rounding. This is not a finding that the flow was below 5 |   |   |   |   |   |   |   |   |
| Days shown to be at or above 5 cfs | 17 | Computed value less its uncertainty is still 5 or more. All are storm days or the recession after one |   |   |   |   |   |   |   |   |
| Days the record cannot settle | 74 |   |   |   |   |   |   |   |   |   |
| Days shown to be below 5 cfs | 1 | 3 August, by 0.2 cfs. Among 92 days at 95 percent, one such day can be chance |   |   |   |   |   |   |   |   |

**Sheet: Daily table**

| TS01 Timber Slough at Kelly Crossing Road: daily mean discharge (cfs), 1 April 2025 to 31 March 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Calendar day, Central Standard Time. Net of both directions; upstream is negative.  e = estimated.  x = past the highest measurement. |   |   |   |   |   |   |   |   |   |   |   |   |
| Read with the uncertainty: below about 50 cfs at low pool (110 cfs at a 9 ft pool) a value is good to plus or minus 4 to 10 cfs, not to 10 percent. Not suitable as proof of a 5 cfs minimum flow (HM-07 A5.4). |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Apr 2025 | May 2025 | Jun 2025 | Jul 2025 | Aug 2025 | Sep 2025 | Oct 2025 | Nov 2025 | Dec 2025 | Jan 2026 | Feb 2026 | Mar 2026 |
| 1 | 6 | 281 | 134 | 8 | 1 | 4 | -6 | 25 | 9 | 6 | 22 | 25 |
| 2 | 7 | 117 | 78 | 4 | 4 | 2 | 8 | 20 | 8 | 5 | 20 | 18 |
| 3 | 8 | 71 | 56 | 6 | 1 | 5 | 9 | 13 | 7 | 7 | 14 | 18 |
| 4 | 114 | 68 | 39 | 5 | 3 | 4 | 5 | 12 | 82 | 6 | 12 | 174 |
| 5 | 109 | 48 | 26 | 3 | 4 | 2 | 4 | 10 | 64 | 7 | -6 | 211 |
| 6 | 33 | 131 | 21 | 4 | 3 | 5 | 6 | 7 | 25 | 10 | 15 | 71 |
| 7 | 20 | 198 | 16 | 3 | 5 | 16 | 120 | 8 | 16 | 6 | 17 | 55 |
| 8 | 16 | 62 | 12 | 2 | 4 | 55 | 35 | 95 | 11 | 13 | 10 | 42 |
| 9 | 10 | 36 | 483 | 4 | 3 | 13 | 17 | 33 | 11 | 292 | 10 | 30 |
| 10 | 11 | 29 | 191 | 2 | 4 | 7 | 10 | 17 | 10 | 84 | 10 | 20 |
| 11 | 10 | 20 | 84 | 42 | 2 | 5 | 8 | 11 | -25 | 43 | 178 | 17 |
| 12 | 7 | 13 | 50 | 52 | 2 | 5 | 5 | 9 | 8 | 42 | 122 | 15 |
| 13 | 9 | -4 | 35 | 15 | 4 | 4 | 3 | 9 | 10 | 35 | 49 | 12 |
| 14 | 8 | 20 | 86 | 13 | 2 | 5 | 6 | 6 | 21 | 27 | 28 | 10 |
| 15 | 6 | 11 | 215 | 5 | 4 | 3 | 3 | 7 | 15 | 19 | 24 | 53 |
| 16 | 8 | 8 | 58 | 3 | 4 | 4 | 3 | 7 | 10 | 16 | 18 | 384 |
| 17 | 5 | 6 | 37 | 5 | 2 | 4 | 7 | 5 | 7 | 14 | 15 | 103 |
| 18 | 6 | 403 | 24 | 3 | 4 | 2 | 4 | 5 | 174 | 10 | 14 | 59 |
| 19 | 13 | 102 | 16 | 5 | 2 | 4 | 6 | 6 | 70 | 9 | 11 | 60 |
| 20 | 361 | 57 | 14 | 6 | 2 | 4 | 3 | 99 | 33 | 9 | 1340 | 38 |
| 21 | 79 | 53 | 9 | 3 | 4 | 4 | 4 | 315 | 23 | 8 | 389 | 26 |
| 22 | 45 | 31 | 9 | 4 | 178 | 5 | 4 | 84 | 16 | 10 | 173 | 22 |
| 23 | 36 | 20 | 6 | 4 | 54 | 3 | 4 | 49 | 15 | 6 | 115 | 16 |
| 24 | 34 | 17 | 5 | 2 | 30 | 13 | 237 | 39 | 11 | 8 | 104 | 11 |
| 25 | 22 | 12 | 6 | 5 | 15 | 162 | 333 | 36 | 8 | 295 | 72 | 12 |
| 26 | 16 | 933 | 5 | 2 | 10 | 30 | 92 | 27 | 9 | 209 | 54 | 7 |
| 27 | 13 | 408 | 26 | 3 | 7 | 16 | 67 | 21 | 7 | 89 | 40 | 170 |
| 28 | 9 | 160 | 54 | 4 | 4 | 13 | 45 | 13 | 10 | 59 | 32 | 85 |
| 29 | 10 | 101 | 14 | 2 | 4 | 7 | 114 | 14 | 9 | 50 |   | 33 |
| 30 | 706 | 172 | 9 | 5 | 3 | 7 | 143 | 9 | 7 | 38 |   | 26 |
| 31 |   | 416 |   | 4 | 1 |   | 44 |   | 9 | 27 |   | 18 |
| Mean | 57.8566 | 129.07 | 60.6627 | 7.4224 | 11.8933 | 13.6966 | 43.2436 | 33.7006 | 22.2967 | 47.0573 | 103.497 | 59.5672 |
| Highest day | 706 | 933 | 483 | 52 | 178 | 162 | 333 | 315 | 174 | 295 | 1340 | 384 |
| Lowest day | 5 | -4 | 5 | 2 | 1 | 2 | -6 | 5 | -25 | 5 | -6 | 7 |
| Net ac-ft | 3440 | 7940 | 3610 | 460 | 730 | 820 | 2660 | 2010 | 1370 | 2890 | 5750 | 3660 |

**Sheet: Reversals**

| When the slough ran backwards |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A reversal is counted when the 5-reading (about one hour) mean index velocity goes below -0.05 ft/s. It runs from where that mean first goes below zero to where it comes back (15-min sheet, column R). |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | First row in 15-min | Last row in 15-min | Start (CST) | End (CST) | Length (hours) | Hardest 15-min flow (cfs) | When | Mean flow while reversed (cfs) | Volume sent upstream (ac-ft) | Stage at start (ft) | Stage at end (ft) | What else shows it |
| 1 | 4045 | 4076 | 2025-05-13 02:45 | 2025-05-13 10:45 | 8 | -61.6611 | 2025-05-13 07:15 | -39.571 | 26.1627 | 5.45 | 6.84 | Aaron on site 09:20 CST: foam drifting upstream, river release that morning |
| 2 | 17594 | 17625 | 2025-10-01 06:00 | 2025-10-01 14:00 | 8 | -51.1554 | 2025-10-01 10:30 | -29.5134 | 19.513 | 5.01 | 6.04 | ADVM only. Stage rose a foot in eight hours with no storm flow from upstream |
| 3 | 24412 | 24457 | 2025-12-11 06:30 | 2025-12-11 18:00 | 11.5 | -105.63 | 2025-12-11 12:45 | -63.4588 | 60.3121 | 5.33 | 7.87 | Measured by boat: measurement 19, 11:20 to 12:03 CST, six passes, 94 cfs upstream the whole time. Corps release overnight |
| 4 | 29757 | 29788 | 2026-02-04 22:45 | 2026-02-05 06:45 | 8 | -64.9449 | 2026-02-05 03:15 | -39.5671 | 26.1601 | 5.49 | 6.93 | ADVM only. Stage rose 1.4 ft overnight with no storm flow from upstream |
| All |   |   |   |   | 35.5 | -105.63 |   |   | 132.148 |   |   |   |
| What is not counted |   |   |   |   |   |   |   |   |   |   |   |   |
| Single readings below zero |   |   |   |   |   |   |   |   |   |   |   | 1751 |
| Share of all 15-min readings |   |   |   |   |   |   |   |   |   |   |   | 0.05 |
| Outside the four events these are scatter. At low pool one reading scatters by about 0.02 ft/s either way and the true velocity is about 0.02 to 0.03, so some readings dip below zero with water still going downstream. In July and August there are a few spells of 2 to 6 hours averaging 3 to 4 cfs … |   |   |   |   |   |   |   |   |   |   |   |   |
| Days whose net mean is negative: 13 May, 1 October and 11 December 2025, and 5 February 2026. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Daily**

| Daily mean discharge, worked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Calendar day, Central Standard Time. Upstream flow negative. Each day is the mean of 96 readings; the row numbers say which. e = rests on missing or substituted data. x = rating carried past the highest measurement. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | First row in 15-min | Last row in 15-min | First line in logger file | Last line in logger file | Mean stage (ft) | Mean index velocity (ft/s) | Mean area (sq ft) | Mean discharge, unrounded (cfs) | Daily mean discharge, as reported (cfs) | Mark | 95% uncertainty, plus or minus (cfs) | Within 10%? (B-4.a) | Lowest 15-min (cfs) | Highest 15-min (cfs) | Readings filled or substituted |
| 2025-04-01 | 2 | 97 | 2 | 97 | 5.5731 | 0.0324 | 222.706 | 5.8231 | 6 |   | 4.4678 | no | -2.1825 | 13.0577 | 0 |
| 2025-04-02 | 98 | 193 | 98 | 193 | 5.606 | 0.0372 | 224.632 | 6.7338 | 7 |   | 4.5108 | no | -2.1296 | 17.3613 | 0 |
| 2025-04-03 | 194 | 289 | 194 | 289 | 5.4542 | 0.048 | 215.779 | 8.3492 | 8 |   | 4.3446 | no | -0.0444 | 19.1423 | 0 |
| 2025-04-04 | 290 | 385 | 290 | 385 | 6.009 | 0.4592 | 249.521 | 114.363 | 114 |   | 8.4846 | yes | -2.452 | 341.713 | 0 |
| 2025-04-05 | 386 | 481 | 386 | 481 | 5.8547 | 0.5413 | 239.504 | 108.85 | 109 |   | 8.0993 | yes | 46.1873 | 227.154 | 0 |
| 2025-04-06 | 482 | 577 | 482 | 577 | 5.4188 | 0.191 | 213.724 | 32.8883 | 33 |   | 4.708 | no | 18.9579 | 53.9691 | 0 |
| 2025-04-07 | 578 | 673 | 578 | 673 | 5.509 | 0.1113 | 218.963 | 19.6469 | 20 |   | 4.5351 | no | 9.6486 | 31.7538 | 0 |
| 2025-04-08 | 674 | 769 | 674 | 769 | 5.5239 | 0.0876 | 219.829 | 15.5298 | 16 |   | 4.4942 | no | 9.5272 | 25.996 | 0 |
| 2025-04-09 | 770 | 865 | 770 | 865 | 5.538 | 0.0563 | 220.657 | 10.0194 | 10 |   | 4.4539 | no | 2.0755 | 18.9335 | 0 |
| 2025-04-10 | 866 | 961 | 866 | 961 | 5.6233 | 0.0627 | 225.645 | 11.4352 | 11 |   | 4.5648 | no | 0.4124 | 19.5388 | 0 |
| 2025-04-11 | 962 | 1057 | 962 | 1057 | 5.5061 | 0.0594 | 218.8 | 10.4889 | 10 |   | 4.421 | no | 0.3073 | 19.3531 | 0 |
| 2025-04-12 | 1058 | 1153 | 1058 | 1153 | 5.4716 | 0.0405 | 216.786 | 7.0717 | 7 |   | 4.3564 | no | -2.9769 | 18.0964 | 0 |
| 2025-04-13 | 1154 | 1249 | 1154 | 1249 | 5.4424 | 0.0526 | 215.096 | 9.093 | 9 | e | 4.3364 | no | 0.1736 | 16.1497 | 1 |
| 2025-04-14 | 1250 | 1345 | 1250 | 1345 | 5.3226 | 0.045 | 208.174 | 7.532 | 8 |   | 4.1879 | no | -1.466 | 16.3555 | 0 |
| 2025-04-15 | 1346 | 1441 | 1346 | 1441 | 5.4067 | 0.0348 | 213.026 | 5.9431 | 6 |   | 4.2754 | no | -3.8489 | 19.6779 | 0 |
| 2025-04-16 | 1442 | 1537 | 1442 | 1537 | 5.4321 | 0.0439 | 214.496 | 7.5905 | 8 |   | 4.314 | no | -0.7766 | 15.3177 | 0 |
| 2025-04-17 | 1538 | 1633 | 1538 | 1633 | 5.4491 | 0.0271 | 215.482 | 4.6791 | 5 |   | 4.3188 | no | -6.0413 | 15.4409 | 0 |
| 2025-04-18 | 1634 | 1729 | 1634 | 1729 | 5.5829 | 0.0326 | 223.278 | 5.8849 | 6 |   | 4.4795 | no | -2.4921 | 16.2203 | 0 |
| 2025-04-19 | 1730 | 1825 | 1730 | 1825 | 5.5429 | 0.072 | 220.96 | 13.4186 | 13 |   | 4.492 | no | -1.409 | 176.981 | 0 |
| 2025-04-20 | 1826 | 1921 | 1826 | 1921 | 7.5411 | 1.1912 | 345.411 | 361.209 | 361 |   | 22.7469 | yes | 91.8472 | 653.007 | 0 |
| 2025-04-21 | 1922 | 2017 | 1922 | 2017 | 7.7646 | 0.2593 | 359.594 | 78.9955 | 79 |   | 8.6133 | no | 43.5267 | 113.13 | 0 |
| 2025-04-22 | 2018 | 2113 | 2018 | 2113 | 7.6908 | 0.1491 | 354.688 | 44.7885 | 45 |   | 7.5857 | no | 22.011 | 69.9816 | 0 |
| 2025-04-23 | 2114 | 2209 | 2114 | 2209 | 7.5637 | 0.1249 | 346.352 | 36.4077 | 36 |   | 7.2633 | no | 16.4708 | 56.1287 | 0 |
| 2025-04-24 | 2210 | 2305 | 2210 | 2305 | 6.7669 | 0.1364 | 295.189 | 33.5817 | 34 |   | 6.2381 | no | 19.8114 | 51.998 | 0 |
| 2025-04-25 | 2306 | 2401 | 2306 | 2401 | 6.1786 | 0.1045 | 258.791 | 22.2117 | 22 |   | 5.3447 | no | 12.634 | 34.1696 | 0 |
| 2025-04-26 | 2402 | 2497 | 2402 | 2497 | 5.9729 | 0.0774 | 246.371 | 15.5466 | 16 |   | 5.0149 | no | 6.487 | 27.5843 | 0 |
| 2025-04-27 | 2498 | 2593 | 2498 | 2593 | 5.7695 | 0.0695 | 234.261 | 13.2167 | 13 |   | 4.7519 | no | 1.9927 | 27.8906 | 0 |
| 2025-04-28 | 2594 | 2689 | 2594 | 2689 | 5.6549 | 0.0475 | 227.497 | 8.743 | 9 |   | 4.5801 | no | -0.3676 | 19.7605 | 0 |
| 2025-04-29 | 2690 | 2785 | 2690 | 2785 | 5.6193 | 0.0534 | 225.409 | 9.7392 | 10 |   | 4.5459 | no | -3.272 | 21.4774 | 0 |
| 2025-04-30 | 2786 | 2881 | 2786 | 2881 | 8.4551 | 1.6178 | 413.308 | 705.918 | 706 |   | 43.1542 | yes | 4.6808 | 1452.49 | 0 |
| 2025-05-01 | 2882 | 2977 | 2882 | 2977 | 8.9563 | 0.7385 | 441.398 | 281.066 | 281 |   | 19.0349 | yes | 131.396 | 537.45 | 0 |
| 2025-05-02 | 2978 | 3073 | 2978 | 3073 | 8.9019 | 0.3077 | 437.501 | 116.98 | 117 |   | 11.2172 | yes | 73.3237 | 152.127 | 0 |
| 2025-05-03 | 3074 | 3169 | 3074 | 3169 | 8.8485 | 0.19 | 433.74 | 71.472 | 71 |   | 9.6769 | no | 46.1807 | 100.193 | 0 |
| 2025-05-04 | 3170 | 3265 | 3170 | 3265 | 8.3454 | 0.198 | 398.995 | 67.7482 | 68 |   | 8.9556 | no | 45.7095 | 90.3959 | 0 |
| 2025-05-05 | 3266 | 3361 | 3266 | 3361 | 7.3298 | 0.1726 | 331.141 | 48.0245 | 48 |   | 7.2225 | no | 32.8136 | 70.8833 | 0 |
| 2025-05-06 | 3362 | 3457 | 3362 | 3457 | 7.0246 | 0.445 | 311.889 | 131.149 | 131 |   | 10.0414 | yes | 24.2277 | 474.187 | 0 |
| 2025-05-07 | 3458 | 3553 | 3458 | 3553 | 6.881 | 0.7581 | 302.636 | 197.934 | 198 |   | 13.3295 | yes | 86.2393 | 407.955 | 0 |
| 2025-05-08 | 3554 | 3649 | 3554 | 3649 | 6.0398 | 0.3037 | 250.415 | 62.4073 | 62 |   | 6.2533 | no | 42.2187 | 89.4215 | 0 |
| 2025-05-09 | 3650 | 3745 | 3650 | 3745 | 5.762 | 0.1917 | 233.813 | 36.4051 | 36 |   | 5.1613 | no | 22.2602 | 51.3801 | 0 |
| 2025-05-10 | 3746 | 3841 | 3746 | 3841 | 5.5967 | 0.1611 | 224.09 | 29.1885 | 29 |   | 4.8118 | no | 18.7032 | 40.2329 | 0 |
| 2025-05-11 | 3842 | 3937 | 3842 | 3937 | 5.3901 | 0.1201 | 212.068 | 20.4979 | 20 |   | 4.4161 | no | 7.6524 | 33.3815 | 0 |
| 2025-05-12 | 3938 | 4033 | 3938 | 4033 | 5.41 | 0.0763 | 213.218 | 13.0922 | 13 |   | 4.3361 | no | 4.4438 | 21.0973 | 0 |
| 2025-05-13 | 4034 | 4129 | 4034 | 4129 | 6.4234 | -0.0228 | 274.291 | -4.1585 | -4 |   | 5.4915 | no | -61.6611 | 25.2391 | 0 |
| 2025-05-14 | 4130 | 4225 | 4130 | 4225 | 6.3599 | 0.0897 | 270.036 | 19.7725 | 20 |   | 5.5295 | no | -0.2472 | 41.2835 | 0 |
| 2025-05-15 | 4226 | 4321 | 4226 | 4321 | 5.7109 | 0.0609 | 230.807 | 11.3861 | 11 |   | 4.6664 | no | -0.3615 | 22.8072 | 0 |
| 2025-05-16 | 4322 | 4417 | 4322 | 4417 | 5.4779 | 0.0458 | 217.16 | 8.0464 | 8 |   | 4.37 | no | -3.2597 | 16.799 | 0 |
| 2025-05-17 | 4418 | 4513 | 4418 | 4513 | 5.415 | 0.0357 | 213.506 | 6.1379 | 6 |   | 4.286 | no | -4.6459 | 17.8759 | 0 |
| 2025-05-18 | 4514 | 4609 | 4514 | 4609 | 7.4534 | 1.2754 | 341.149 | 403.373 | 403 |   | 25.1458 | yes | 1.9415 | 742.983 | 0 |
| 2025-05-19 | 4610 | 4705 | 4610 | 4705 | 7.6378 | 0.354 | 351.431 | 102.476 | 102 |   | 9.3384 | yes | 58.5778 | 207.31 | 0 |
| 2025-05-20 | 4706 | 4801 | 4706 | 4801 | 7.8483 | 0.1847 | 365.157 | 57.2489 | 57 |   | 8.0706 | no | 36.052 | 81.0958 | 0 |
| 2025-05-21 | 4802 | 4897 | 4802 | 4897 | 6.963 | 0.2054 | 307.77 | 52.9213 | 53 |   | 6.9261 | no | 34.4449 | 73.4232 | 0 |
| 2025-05-22 | 4898 | 4993 | 4898 | 4993 | 6.0279 | 0.151 | 249.712 | 30.9977 | 31 |   | 5.3293 | no | 14.6877 | 47.8801 | 0 |
| 2025-05-23 | 4994 | 5089 | 4994 | 5089 | 5.7402 | 0.1039 | 232.527 | 19.5945 | 20 |   | 4.7968 | no | 9.1849 | 31.4917 | 0 |
| 2025-05-24 | 5090 | 5185 | 5090 | 5185 | 5.5438 | 0.0935 | 220.995 | 16.6951 | 17 |   | 4.532 | no | 8.7495 | 27.4349 | 0 |
| 2025-05-25 | 5186 | 5281 | 5186 | 5281 | 5.4569 | 0.0666 | 215.933 | 11.5747 | 12 |   | 4.3741 | no | 1.2151 | 23.3041 | 0 |
| 2025-05-26 | 5282 | 5377 | 5282 | 5377 | 8.9752 | 1.8162 | 454.017 | 932.889 | 933 |   | 56.7051 | yes | 3.5022 | 2034.45 | 0 |
| 2025-05-27 | 5378 | 5473 | 5378 | 5473 | 10.0296 | 0.8815 | 519.495 | 407.619 | 408 |   | 26.5726 | yes | 227.139 | 732.394 | 0 |

… (308 more rows and more columns in the original file)

**Sheet: Measurements**

| Discharge measurements as used in the rating |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = typed in from the measurement workbook. Black = worked here. Measurement 17 is below the line: the raft was across the meter, so it is not in the fit. It is used to size the raft correction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Date | Start, local | End, local | Hour to take off | Start, CST | End, CST | GH mean (ft) | ADCP area (sq ft) | ADCP mean vel (ft/s) | Q as saved (cfs) | Nav ref | Moving-bed test | Test time (s) | Closure upstream (ft) | Bed speed (ft/s) |
| 1 | 2025-04-03 | 10:40 | 11:18 | 1 | 2025-04-03 09:40 | 2025-04-03 10:18 | 5.46 | 239 | 0.036 | 8.5 | BT | Stationary | 309 | 0.7 | 0.0023 |
| 2 | 2025-04-04 | 17:05 | 17:39 | 1 | 2025-04-04 16:05 | 2025-04-04 16:39 | 6.96 | 333 | 0.89 | 295 | BT | Stationary | 313 | 1.1 | 0.0035 |
| 3 | 2025-04-20 | 08:50 | 09:26 | 1 | 2025-04-20 07:50 | 2025-04-20 08:26 | 7.96 | 406 | 1.19 | 484 | BT | Loop | 417 | 12.2 | 0.0293 |
| 4 | 2025-04-30 | 07:50 | 08:21 | 1 | 2025-04-30 06:50 | 2025-04-30 07:21 | 7.51 | 382 | 1.03 | 392 | BT | Loop | 438 | 4.3 | 0.0098 |
| 5 | 2025-04-30 | 09:45 | 10:18 | 1 | 2025-04-30 08:45 | 2025-04-30 09:18 | 10.45 | 603 | 1.97 | 1186 | BT | Loop | 410 | 61.4 | 0.1498 |
| 6 | 2025-05-01 | 14:10 | 14:52 | 1 | 2025-05-01 13:10 | 2025-05-01 13:52 | 9.05 | 499 | 0.49 | 246 | BT | Stationary | 316 | 0.1 | 0.0003 |
| 7 | 2025-05-06 | 18:20 | 18:55 | 1 | 2025-05-06 17:20 | 2025-05-06 17:55 | 6.93 | 339 | 0.45 | 154 | BT | Stationary | 303 | 0.9 | 0.003 |
| 8 | 2025-05-26 | 09:20 | 09:52 | 1 | 2025-05-26 08:20 | 2025-05-26 08:52 | 9.41 | 524 | 1.61 | 844 | BT | Loop | 355 | 33.3 | 0.0938 |
| 9 | 2025-05-26 | 12:40 | 13:16 | 1 | 2025-05-26 11:40 | 2025-05-26 12:16 | 11.83 | 729 | 2.42 | 1767 | BT | Loop | 401 | 83.2 | 0.2075 |
| 10 | 2025-05-27 | 10:15 | 10:55 | 1 | 2025-05-27 09:15 | 2025-05-27 09:55 | 10.12 | 571 | 0.77 | 441 | BT | Stationary | 317 | 1 | 0.0032 |
| 11 | 2025-06-03 | 11:05 | 11:49 | 1 | 2025-06-03 10:05 | 2025-06-03 10:49 | 7.37 | 366 | 0.14 | 52.5 | BT | Stationary | 314 | 0.3 | 0.001 |
| 12 | 2025-06-09 | 11:20 | 11:53 | 1 | 2025-06-09 10:20 | 2025-06-09 10:53 | 9.83 | 559 | 1.89 | 1057 | GGA | Loop | 375 | 42.6 | 0.1136 |
| 13 | 2025-07-17 | 09:30 | 10:17 | 1 | 2025-07-17 08:30 | 2025-07-17 09:17 | 5.19 | 224 | 0.023 | 5.2 | BT | Stationary | 308 | 0.3 | 0.001 |
| 14 | 2025-08-22 | 11:40 | 12:14 | 1 | 2025-08-22 10:40 | 2025-08-22 11:14 | 7.29 | 365 | 1 | 366 | BT | Stationary | 304 | 0.3 | 0.001 |
| 15 | 2025-09-25 | 08:40 | 09:17 | 1 | 2025-09-25 07:40 | 2025-09-25 08:17 | 6.29 | 292 | 0.66 | 194 | BT | Stationary | 318 | 1.2 | 0.0038 |
| 16 | 2025-10-07 | 08:05 | 08:40 | 1 | 2025-10-07 07:05 | 2025-10-07 07:40 | 6.44 | 301 | 0.74 | 222 | BT | Stationary | 307 | 1.6 | 0.0052 |
| 18 | 2025-11-21 | 09:30 | 10:11 | 0 | 2025-11-21 09:30 | 2025-11-21 10:11 | 7.85 | 399 | 0.64 | 254 | BT | Stationary | 311 | 1.7 | 0.0055 |
| 19 | 2025-12-11 | 12:20 | 13:03 | 0 | 2025-12-11 12:20 | 2025-12-11 13:03 | 6.66 | 323 | -0.29 | -94.1 | BT | Stationary | 312 | 1.4 | 0.0045 |
| 20 | 2026-01-09 | 09:10 | 09:46 | 0 | 2026-01-09 09:10 | 2026-01-09 09:46 | 7.39 | 365 | 1.02 | 372 | BT | Loop | 333 | 3.1 | 0.0093 |
| 21 | 2026-01-25 | 13:40 | 14:14 | 0 | 2026-01-25 13:40 | 2026-01-25 14:14 | 8.5 | 452 | 1.32 | 597 | BT | Loop | 469 | 24 | 0.0512 |
| 22 | 2026-02-03 | 10:15 | 11:01 | 0 | 2026-02-03 10:15 | 2026-02-03 11:01 | 5.66 | 251 | 0.068 | 17.1 | BT | Stationary | 325 | 0.3 | 0.0009 |
| 23 | 2026-03-04 | 16:30 | 17:05 | 0 | 2026-03-04 16:30 | 2026-03-04 17:05 | 7.28 | 358 | 0.96 | 343 | BT | Stationary | 300 | 0.1 | 0.0003 |
| 24 | 2026-03-16 | 10:30 | 11:10 | 1 | 2026-03-16 09:30 | 2026-03-16 10:10 | 7.95 | 412 | 0.95 | 390 | BT | Stationary | 326 | 1.5 | 0.0046 |
| 25 | 2026-03-27 | 11:20 | 11:56 | 1 | 2026-03-27 10:20 | 2026-03-27 10:56 | 7.12 | 351 | 0.85 | 299 | BT | Stationary | 313 | 0.9 | 0.0029 |
| 17 | 2025-10-30 | 10:20 | 10:58 | 1 | 2025-10-30 09:20 | 2025-10-30 09:58 | 6.03 | 276 | 0.5 | 139 | BT | Stationary | 303 | 0.3 | 0.001 |
| How the columns work |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Times: the laptop kept local time. The hour comes off from 9 March to 2 November 2025 and from 8 March 2026. With it off, every staff reading agrees with the logger within 0.07 ft. Left on, they miss by up to 2.1 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Moving bed: Q used = Q as saved + bed speed x ADCP area. Applied where the transects used bottom track, the bed speed is at least 0.04 ft/s, and it is at least 1 percent of the mean velocity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measured mean velocity = Q used / standard area at the ADVM, not the ADCP area. The ADCP section is about 10 percent bigger than the section at the piling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Index velocity: a straight line through the logged readings stamped from 15 minutes before the start to 15 minutes after the end, read at the middle of the set (less 2.5 minutes, because the stamp is the start of a 5-minute average). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GH mean is the figure in the measurement workbook. It is read on the staff at the ADVM piling. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Rating**

| Index-velocity rating no. 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mean velocity = index velocity x (a + b x gage height). Discharge = mean velocity x standard-section area. Index velocity is the mean of ADVM cells 2 to 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The fit (least squares, all 24 measurements in the fit) |   |   | Discharge (cfs) for a given stage and index velocity |   |   |   |   |   |   |   |   |   |   |   |   |
| a | 0.706 | Slope at zero gage height | GH (ft) | -0.4 | -0.2 | 0.05 | 0.1 | 0.25 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 3.35 |
| b (per ft) | 0.0182 | How much the slope climbs with each foot of stage. The meter sits at 2.90 ft whatever the stage, so as the water deepens it sees a lower, slower part of the flow | 5 | -60.5261 | -30.2631 | 7.5658 | 15.1315 | 37.8288 | 75.6577 | 151.315 | 226.973 | 302.631 | 378.288 | 453.946 | 506.906 |
| Standard error of a | 0.0217 |   | 5.5 | -70.4504 | -35.2252 | 8.8063 | 17.6126 | 44.0315 | 88.0629 | 176.126 | 264.189 | 352.252 | 440.315 | 528.378 | 590.022 |
| Standard error of b (per ft) | 0.0023 | b is about 7.5 times its own standard error, so the stage term earns its place | 6 | -80.8858 | -40.4429 | 10.1107 | 20.2215 | 50.5536 | 101.107 | 202.215 | 303.322 | 404.429 | 505.536 | 606.644 | 677.419 |
| Measurements in the fit | 24 | Upstream, slow and Poor ones are in. Measurement 17 is out | 6.5 | -91.8375 | -45.9188 | 11.4797 | 22.9594 | 57.3985 | 114.797 | 229.594 | 344.391 | 459.188 | 573.985 | 688.782 | 769.139 |
| Standard error of the fit (ft/s) | 0.0273 |   | 7 | -103.315 | -51.6577 | 12.9144 | 25.8289 | 64.5721 | 129.144 | 258.288 | 387.433 | 516.577 | 645.721 | 774.865 | 865.266 |
| Standard error with no stage term (ft/s) | 0.0529 | A single slope is twice as rough | 7.5 | -115.329 | -57.6647 | 14.4162 | 28.8324 | 72.0809 | 144.162 | 288.324 | 432.485 | 576.647 | 720.809 | 864.971 | 965.884 |
| Measurements faster than 0.4 ft/s | 19 |   | 8 | -127.89 | -63.9448 | 15.9862 | 31.9724 | 79.931 | 159.862 | 319.724 | 479.586 | 639.448 | 799.31 | 959.172 | 1071.08 |
| of those, within 5 percent of the rating | 19 |   | 8.5 | -141.003 | -70.5014 | 17.6253 | 35.2507 | 88.1267 | 176.254 | 352.507 | 528.76 | 705.014 | 881.267 | 1057.52 | 1180.9 |
| largest miss among them (%) | 4.8793 |   | 9 | -154.683 | -77.3413 | 19.3353 | 38.6707 | 96.6766 | 193.353 | 386.707 | 580.06 | 773.413 | 966.766 | 1160.12 | 1295.47 |
| Does still water read zero? (same fit with a constant added) |   |   | 9.5 | -168.943 | -84.4717 | 21.1179 | 42.2358 | 105.59 | 211.179 | 422.358 | 633.538 | 844.717 | 1055.9 | 1267.08 | 1414.9 |
| Constant (ft/s) | 0.0022 | Far smaller than its standard error, so it is left out of the rating | 10 | -183.795 | -91.8975 | 22.9744 | 45.9488 | 114.872 | 229.744 | 459.488 | 689.231 | 918.975 | 1148.72 | 1378.46 | 1539.28 |
| Standard error of the constant (ft/s) | 0.0109 | This is what limits low flow: twice this is about 0.02 ft/s, or 4 cfs at low pool | 10.5 | -199.248 | -99.6239 | 24.906 | 49.812 | 124.53 | 249.06 | 498.12 | 747.18 | 996.24 | 1245.3 | 1494.36 | 1668.7 |
| Where the rating has been measured |   |   | 11 | -215.312 | -107.656 | 26.914 | 53.828 | 134.57 | 269.14 | 538.28 | 807.42 | 1076.56 | 1345.7 | 1614.84 | 1803.24 |
| Fastest index velocity measured (ft/s) | 3.1904 | Measurement 9 | 11.5 | -232.002 | -116.001 | 29.0003 | 58.0006 | 145.001 | 290.003 | 580.006 | 870.009 | 1160.01 | 1450.01 | 1740.02 | 1943.02 |
| Fastest upstream index velocity measured (ft/s) | -0.427 | Measurement 19 | 12 | -249.333 | -124.667 | 31.1667 | 62.3333 | 155.833 | 311.666 | 623.333 | 935 | 1246.67 | 1558.33 | 1870 | 2088.17 |
| Highest stage measured (ft) | 11.83 | Measurement 9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest stage measured (ft) | 5.19 | Measurement 13 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark x above this index velocity (ft/s) | 3.3499 | Highest measured plus 5 percent |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark x below this index velocity (ft/s) | -0.4483 | Fastest upstream measured plus 5 percent |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark x above this stage (ft) | 12.03 | Highest measured plus 0.2 ft |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Uncertainty used in the record (95 percent) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zero term (ft/s) | 0.02 | Twice the standard error of the constant. Multiply by area for cfs |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scale term | 0.06 | Twice the 2.4 percent scatter of the faster measurements is 5 percent. Raised to 6 for error the scatter cannot show: boat ADCP bias and the moving-bed correction |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scale term, day marked x | 0.1 | Judgement. The rating is carried past the highest measurement |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scale term, raft days | 0.15 | Judgement. The three estimates of the raft factor lie between 2.7 and 3.0 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zero term, battery days (ft/s) | 0.03 | Judgement. Straight line through a steady spell |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Raft factor, 24 to 30 October 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From the drop when the raft lodged, 24 Oct 18:22 | 2.6956 | Straight lines through five readings each side, met at the jump |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From the jump when it was cut loose, 30 Oct 11:45 | 2.9606 | Same, five readings each side |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From measurement 17, taken with the raft in place | 2.7362 | Index velocity the rating needs for 139 cfs, over what the meter read |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factor used | 2.7975 | Multiplies the mean of cells 2 to 5 on rows coded R. A straight average of the three |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery gap, 18 to 19 January 2026 (ends of the straight line) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stage before (ft) | 5.4867 | Mean of the last 12 readings before |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stage after (ft) | 5.4733 | Mean of the first 12 readings after |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Index velocity before (ft/s) | 0.0559 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Index velocity after (ft/s) | 0.0564 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Survey in use | 26 March 2025 | Resurvey is due by 30 September 2026 under B-5.c |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | Line for chart |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | -0.5 | -0.5 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 3.5 | 3.5 |

(2 charts on this sheet)

**Sheet: Area**

| Standard section at the ADVM piling, and stage-area table |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Survey of 26 March 2025, looking downstream. Gage height = elevation less 426.35 ft. Main channel only, left bank pin to berm crest. The swale behind the berm is left out: it is ponded and has not carried slough flow. |   |   |   |   |   |   |   |   |
| Station (ft) | Elevation (ft NAVD88) | Gage height (ft) | Remark | Segment factor | Used in area? | Gage height (ft) | Area (sq ft) | How to read it: each 15-min stage, to the nearest 0.01 ft, looks up its area here. Every area is worked from the surveyed points in columns A to C, as trapezoids. At the next survey, type the new points in column B (keep the station order) and everything downstream recomputes. Two neighbouring … |
| 0 | 442.56 | 16.21 | LB pin | -3.5398 | yes | 4.5 | 162.274 |   |
| 8 | 441.43 | 15.08 |   | -0.9804 | yes | 4.51 | 162.814 |   |
| 14 | 438.37 | 12.02 |   | -0.831 | yes | 4.52 | 163.354 |   |
| 20 | 434.76 | 8.41 |   | -0.7599 | yes | 4.53 | 163.895 |   |
| 25 | 431.47 | 5.12 |   | -0.8772 | yes | 4.54 | 164.436 |   |
| 29 | 429.19 | 2.84 | at ADVM piling | -1.6529 | yes | 4.55 | 164.977 |   |
| 33 | 427.98 | 1.63 |   | -4.6667 | yes | 4.56 | 165.519 |   |
| 40 | 427.23 | 0.88 |   | -11.1111 | yes | 4.57 | 166.062 |   |
| 48 | 426.87 | 0.52 |   | -36.3636 | yes | 4.58 | 166.605 |   |
| 56 | 426.76 | 0.41 | thalweg | 8.3333 | yes | 4.59 | 167.148 |   |
| 63 | 427.18 | 0.83 |   | 3.9326 | yes | 4.6 | 167.692 |   |
| 70 | 428.07 | 1.72 |   | 2.2727 | yes | 4.61 | 168.236 |   |
| 76 | 429.39 | 3.04 |   | 1.3825 | yes | 4.62 | 168.78 |   |
| 82 | 431.56 | 5.21 |   | 1.0638 | yes | 4.63 | 169.326 |   |
| 88 | 434.38 | 8.03 |   | 1.0204 | yes | 4.64 | 169.871 |   |
| 94 | 437.32 | 10.97 |   | 1.0684 | yes | 4.65 | 170.417 |   |
| 99 | 439.66 | 13.31 |   | 3.9683 | yes | 4.66 | 170.964 |   |
| 104 | 440.29 | 13.94 | top of berm |   | yes | 4.67 | 171.511 |   |
| 110 | 439.97 | 13.62 |   |   | no | 4.68 | 172.058 |   |
| 117 | 438.18 | 11.83 |   |   | no | 4.69 | 172.606 |   |
| 125 | 436.77 | 10.42 | swale, ponded |   | no | 4.7 | 173.154 |   |
| 134 | 436.46 | 10.11 | swale, ponded |   | no | 4.71 | 173.703 |   |
| 143 | 436.99 | 10.64 |   |   | no | 4.72 | 174.252 |   |
| 152 | 438.42 | 12.07 |   |   | no | 4.73 | 174.802 |   |
| 160 | 440.93 | 14.58 |   |   | no | 4.74 | 175.352 |   |
| 168 | 442.68 | 16.33 | RB pin |   | no | 4.75 | 175.903 |   |
|   |   |   |   |   |   | 4.76 | 176.454 |   |
|   |   |   |   |   |   | 4.77 | 177.005 |   |
|   |   |   |   |   |   | 4.78 | 177.557 |   |
|   |   |   |   |   |   | 4.79 | 178.109 |   |
|   |   |   |   |   |   | 4.8 | 178.662 |   |
|   |   |   |   |   |   | 4.81 | 179.215 |   |
|   |   |   |   |   |   | 4.82 | 179.769 |   |
|   |   |   |   |   |   | 4.83 | 180.323 |   |
|   |   |   |   |   |   | 4.84 | 180.878 |   |
|   |   |   |   |   |   | 4.85 | 181.433 |   |
|   |   |   |   |   |   | 4.86 | 181.989 |   |
|   |   |   |   |   |   | 4.87 | 182.545 |   |
|   |   |   |   |   |   | 4.88 | 183.101 |   |
|   |   |   |   |   |   | 4.89 | 183.658 |   |
|   |   |   |   |   |   | 4.9 | 184.215 |   |
|   |   |   |   |   |   | 4.91 | 184.773 |   |
|   |   |   |   |   |   | 4.92 | 185.331 |   |
|   |   |   |   |   |   | 4.93 | 185.89 |   |
|   |   |   |   |   |   | 4.94 | 186.449 |   |
|   |   |   |   |   |   | 4.95 | 187.009 |   |
|   |   |   |   |   |   | 4.96 | 187.569 |   |
|   |   |   |   |   |   | 4.97 | 188.129 |   |
|   |   |   |   |   |   | 4.98 | 188.69 |   |
|   |   |   |   |   |   | 4.99 | 189.252 |   |
|   |   |   |   |   |   | 5 | 189.814 |   |
|   |   |   |   |   |   | 5.01 | 190.376 |   |
|   |   |   |   |   |   | 5.02 | 190.939 |   |
|   |   |   |   |   |   | 5.03 | 191.502 |   |
|   |   |   |   |   |   | 5.04 | 192.066 |   |
|   |   |   |   |   |   | 5.05 | 192.63 |   |
|   |   |   |   |   |   | 5.06 | 193.194 |   |

… (894 more rows in the original file)

(1 chart on this sheet)

**Sheet: Estimates**

| Estimated periods and other treatment of the logger file |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Codes are in column K of the 15-min sheet. The logger file itself is unchanged; bad readings are shown as logged. |   |   |   |   |   |   |
| Code | From (CST) | To (CST) | Readings | What happened | What was done | Days marked e |
| G | 2025-04-13 03:30 | 2025-04-13 03:30 | 1 | Bad-data value -99.999 in every cell | Straight line between the good readings either side. Stage was good and is used as logged. | 13 Apr 2025 |
| G | 2025-06-21 14:30 | 2025-06-21 14:45 | 2 | Logger skipped the row | Straight line between the good readings either side. | 21 Jun 2025 |
| G | 2025-07-02 19:15 | 2025-07-02 19:30 | 2 | Bad-data value -99.999 in every cell | Straight line between the good readings either side. Stage was good and is used as logged. | 2 Jul 2025 |
| G | 2025-08-03 05:15 | 2025-08-03 05:15 | 1 | Logger skipped the row | Straight line between the good readings either side. | 3 Aug 2025 |
| G | 2025-09-16 09:15 | 2025-09-16 09:45 | 3 | Meter in setup mode (field log 10:15 to 11:00 local) | Straight line between the good readings either side. Stage was good and is used as logged. | 16 Sep 2025 |
| R | 2025-10-24 18:30 | 2025-10-30 11:45 | 550 | Willow and a tire across the head. SNR jumped from about 29 to 41 dB and velocity fell by more than half in one reading. Cut loose 30 Oct at 11:50 CST | Mean of cells 2 to 5 multiplied by the raft factor on the Rating sheet. The 11:45 reading on 30 Oct is missing and is a straight line. Stage was good | 24 to 30 Oct 2025 |
| G | 2025-11-13 09:00 | 2025-11-13 09:00 | 1 | Bad-data value -99.999 in every cell | Straight line between the good readings either side. Stage was good and is used as logged. | 13 Nov 2025 |
| G | 2025-12-27 23:00 | 2025-12-27 23:00 | 1 | Logger skipped the row | Straight line between the good readings either side. | 27 Dec 2025 |
| B | 2026-01-18 03:15 | 2026-01-19 10:30 | 126 | Battery died. Logger came back on solar | Straight line in stage and velocity between the 3-hour means before and after. Stage differs by 0.01 ft and velocity by less than 0.001 ft/s across the gap, so nothing happened in it | 18 and 19 Jan 2026 |
| G | 2026-03-08 11:45 | 2026-03-08 11:45 | 1 | Bad-data value -99.999 in every cell | Straight line between the good readings either side. Stage was good and is used as logged. | 8 Mar 2026 |
| G | 2026-03-22 16:15 | 2026-03-22 16:15 | 1 | Logger skipped the row | Straight line between the good readings either side. | 22 Mar 2026 |
| Other choices that touch every reading |   |   |   |   |   |   |
| Index velocity is the mean of cells 2 to 5 (7 to 23 ft) for the whole year. The logged vx\_avg is not used: it covered 7 to 35 ft until 16 September and 7 to 23 ft after, so it changes meaning part way through. It also took in cells 7 and 8, which hit the water surface at low pool. |   |   |   |   |   |   |
| Stage is used as logged. Every staff reading in the field log is within 0.02 ft of the logger, inside the 0.03 ft limit, so no correction is applied. |   |   |   |   |   |   |
| No reading was removed as a spike. The largest departure of one reading from its neighbours is about 0.2 ft/s, in fast water, and is within the normal scatter. |   |   |   |   |   |   |
| Negative discharge is kept. |   |   |   |   |   |   |
| Cells 2 to 5 were checked against stage. Their share of the total does not change from 4.9 to 12.5 ft, so they stay clear of the surface at every stage on record. The closest approach is cell 5 at the lowest pool; the beam checks show no hump there. |   |   |   |   |   |   |

**Sheet: Trace a day**

| Trace a day back to the logger file |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type a date in B4. The sheet pulls that day from the 15-min sheet. Column B is the line number in TS01\_advm\_15min\_20250401-20260331.csv (the header is line 1). |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | 2025-07-17 |   |   |   |   |   |   |   |   |   |   |   |
| First row | 10274 |   |   |   |   |   |   |   |   |   |   |   |
| Mean of the 96 (cfs) | 5.0809 |   |   |   |   |   |   |   |   |   |   |   |
| Daily sheet says (cfs) | 5.0809 | These two must match. |   |   |   |   |   |   |   |   |   |   |
| Time (CST) | Line in logger file | Stage logged | Cell 2 | Cell 3 | Cell 4 | Cell 5 | Code | Stage used | Index velocity used | Area | Mean velocity | Discharge (cfs) |
| 2025-07-17 | 10272 | 5.22 | 0.022 | -0.003 | 0.027 | -0.004 | ok | 5.22 | 0.0105 | 202.288 | 0.0084 | 1.7017 |
| 2025-07-17 00:15 | 10273 | 5.22 | -0.004 | 0.028 | 0.01 | 0.035 | ok | 5.22 | 0.0173 | 202.288 | 0.0138 | 2.7957 |
| 2025-07-17 00:30 | 10274 | 5.21 | 0.018 | 0.073 | 0.066 | 0.061 | ok | 5.21 | 0.0545 | 201.716 | 0.0437 | 8.8059 |
| 2025-07-17 00:45 | 10275 | 5.22 | 0.057 | 0.038 | -0.008 | 0.043 | ok | 5.22 | 0.0325 | 202.288 | 0.026 | 5.2673 |
| 2025-07-17 01:00 | 10276 | 5.23 | 0.019 | 0.06 | 0.039 | 0.049 | ok | 5.23 | 0.0418 | 202.86 | 0.0335 | 6.7871 |
| 2025-07-17 01:15 | 10277 | 5.22 | 0.025 | 0.04 | 0.077 | 0.054 | ok | 5.22 | 0.049 | 202.288 | 0.0393 | 7.9415 |
| 2025-07-17 01:30 | 10278 | 5.22 | 0.034 | 0.078 | 0.019 | 0.052 | ok | 5.22 | 0.0457 | 202.288 | 0.0367 | 7.4147 |
| 2025-07-17 01:45 | 10279 | 5.21 | 0.068 | 0.088 | 0.059 | 0.065 | ok | 5.21 | 0.07 | 201.716 | 0.0561 | 11.3103 |
| 2025-07-17 02:00 | 10280 | 5.22 | 0.04 | 0.012 | 0.038 | 0.073 | ok | 5.22 | 0.0408 | 202.288 | 0.0326 | 6.6044 |
| 2025-07-17 02:15 | 10281 | 5.21 | 0.04 | 0.097 | 0.068 | 0.062 | ok | 5.21 | 0.0668 | 201.716 | 0.0535 | 10.7852 |
| 2025-07-17 02:30 | 10282 | 5.21 | 0.053 | 0.053 | 0.009 | 0.036 | ok | 5.21 | 0.0377 | 201.716 | 0.0302 | 6.0995 |
| 2025-07-17 02:45 | 10283 | 5.22 | 0.081 | 0.058 | 0.099 | 0.052 | ok | 5.22 | 0.0725 | 202.288 | 0.0581 | 11.7501 |
| 2025-07-17 03:00 | 10284 | 5.21 | 0.073 | 0.079 | 0.102 | 0.118 | ok | 5.21 | 0.093 | 201.716 | 0.0745 | 15.0266 |
| 2025-07-17 03:15 | 10285 | 5.21 | 0.039 | 0.044 | 0.054 | 0.054 | ok | 5.21 | 0.0478 | 201.716 | 0.0382 | 7.7153 |
| 2025-07-17 03:30 | 10286 | 5.22 | 0.102 | 0.058 | 0.052 | 0.062 | ok | 5.22 | 0.0685 | 202.288 | 0.0549 | 11.1018 |
| 2025-07-17 03:45 | 10287 | 5.22 | 0.058 | 0.062 | 0.085 | 0.075 | ok | 5.22 | 0.07 | 202.288 | 0.0561 | 11.3449 |
| 2025-07-17 04:00 | 10288 | 5.2 | 0.029 | 0.031 | 0.07 | 0.074 | ok | 5.2 | 0.051 | 201.145 | 0.0408 | 8.2152 |
| 2025-07-17 04:15 | 10289 | 5.21 | 0.01 | 0.026 | 0.035 | 0.031 | ok | 5.21 | 0.0255 | 201.716 | 0.0204 | 4.1202 |
| 2025-07-17 04:30 | 10290 | 5.21 | 0.061 | 0.045 | 0.009 | 0.037 | ok | 5.21 | 0.038 | 201.716 | 0.0304 | 6.1399 |
| 2025-07-17 04:45 | 10291 | 5.2 | 0.067 | 0.02 | 0.053 | 0.078 | ok | 5.2 | 0.0545 | 201.145 | 0.0436 | 8.779 |
| 2025-07-17 05:00 | 10292 | 5.21 | 0.032 | 0.055 | 0.042 | 0.051 | ok | 5.21 | 0.045 | 201.716 | 0.036 | 7.2709 |
| 2025-07-17 05:15 | 10293 | 5.21 | 0.064 | 0.008 | 0.006 | 0.008 | ok | 5.21 | 0.0215 | 201.716 | 0.0172 | 3.4739 |
| 2025-07-17 05:30 | 10294 | 5.21 | 0.027 | 0.012 | 0.027 | 0.034 | ok | 5.21 | 0.025 | 201.716 | 0.02 | 4.0394 |
| 2025-07-17 05:45 | 10295 | 5.2 | 0.032 | 0.024 | 0.004 | 0.007 | ok | 5.2 | 0.0168 | 201.145 | 0.0134 | 2.6981 |
| 2025-07-17 06:00 | 10296 | 5.2 | 0.045 | 0.014 | 0.004 | 0.01 | ok | 5.2 | 0.0182 | 201.145 | 0.0146 | 2.9397 |
| 2025-07-17 06:15 | 10297 | 5.2 | 0.055 | 0.052 | 0.037 | 0.063 | ok | 5.2 | 0.0517 | 201.145 | 0.0414 | 8.336 |
| 2025-07-17 06:30 | 10298 | 5.19 | 0.028 | 0.049 | 0.066 | 0.081 | ok | 5.19 | 0.056 | 200.574 | 0.0448 | 8.9929 |
| 2025-07-17 06:45 | 10299 | 5.2 | 0.05 | 0.042 | 0.039 | 0.012 | ok | 5.2 | 0.0357 | 201.145 | 0.0286 | 5.7587 |
| 2025-07-17 07:00 | 10300 | 5.19 | 0.012 | 0.004 | 0.006 | 0.007 | ok | 5.19 | 0.0073 | 200.574 | 0.0058 | 1.1643 |
| 2025-07-17 07:15 | 10301 | 5.2 | 0.009 | 0.007 | -0.002 | 0.025 | ok | 5.2 | 0.0097 | 201.145 | 0.0078 | 1.5705 |
| 2025-07-17 07:30 | 10302 | 5.2 | 0.002 | -0.028 | 0 | 0.017 | ok | 5.2 | -0.0022 | 201.145 | -0.0018 | -0.3624 |
| 2025-07-17 07:45 | 10303 | 5.2 | -0.002 | -0.022 | 0.014 | -0.008 | ok | 5.2 | -0.0045 | 201.145 | -0.0036 | -0.7249 |
| 2025-07-17 08:00 | 10304 | 5.19 | 0.038 | 0.002 | 0.044 | 0.047 | ok | 5.19 | 0.0328 | 200.574 | 0.0262 | 5.2593 |
| 2025-07-17 08:15 | 10305 | 5.2 | 0.035 | 0.07 | 0.083 | 0.054 | ok | 5.2 | 0.0605 | 201.145 | 0.0484 | 9.7454 |
| 2025-07-17 08:30 | 10306 | 5.19 | 0.025 | 0.06 | 0.045 | 0.056 | ok | 5.19 | 0.0465 | 200.574 | 0.0372 | 7.4674 |
| 2025-07-17 08:45 | 10307 | 5.18 | 0.055 | 0.069 | 0.068 | 0.056 | ok | 5.18 | 0.062 | 200.004 | 0.0496 | 9.9259 |
| 2025-07-17 09:00 | 10308 | 5.19 | 0.06 | 0.047 | 0.06 | 0.058 | ok | 5.19 | 0.0563 | 200.574 | 0.045 | 9.0331 |
| 2025-07-17 09:15 | 10309 | 5.2 | 0.048 | 0.068 | 0.07 | 0.08 | ok | 5.2 | 0.0665 | 201.145 | 0.0533 | 10.7119 |
| 2025-07-17 09:30 | 10310 | 5.19 | 0.019 | -0.006 | 0.022 | 0.009 | ok | 5.19 | 0.011 | 200.574 | 0.0088 | 1.7665 |
| 2025-07-17 09:45 | 10311 | 5.19 | 0.057 | 0.029 | 0.029 | 0.066 | ok | 5.19 | 0.0452 | 200.574 | 0.0362 | 7.2666 |
| 2025-07-17 10:00 | 10312 | 5.17 | 0.057 | 0.071 | 0.074 | 0.049 | ok | 5.17 | 0.0628 | 199.434 | 0.0502 | 10.0151 |
| 2025-07-17 10:15 | 10313 | 5.18 | 0.062 | 0.041 | 0.05 | 0.066 | ok | 5.18 | 0.0548 | 200.004 | 0.0438 | 8.7652 |
| 2025-07-17 10:30 | 10314 | 5.19 | 0.07 | 0.065 | 0.048 | 0.09 | ok | 5.19 | 0.0683 | 200.574 | 0.0546 | 10.9601 |
| 2025-07-17 10:45 | 10315 | 5.17 | 0.015 | -0.006 | 0.052 | 0.017 | ok | 5.17 | 0.0195 | 199.434 | 0.0156 | 3.1123 |
| 2025-07-17 11:00 | 10316 | 5.17 | 0.057 | 0.062 | 0.038 | 0.069 | ok | 5.17 | 0.0565 | 199.434 | 0.0452 | 9.0175 |
| 2025-07-17 11:15 | 10317 | 5.19 | 0.046 | 0.039 | 0.059 | 0.058 | ok | 5.19 | 0.0505 | 200.574 | 0.0404 | 8.1097 |
| 2025-07-17 11:30 | 10318 | 5.18 | 0.013 | 0.003 | 0.019 | -0.003 | ok | 5.18 | 0.008 | 200.004 | 0.0064 | 1.2808 |
| 2025-07-17 11:45 | 10319 | 5.18 | 0.032 | 0.053 | 0.041 | 0.029 | ok | 5.18 | 0.0387 | 200.004 | 0.031 | 6.2037 |
| 2025-07-17 12:00 | 10320 | 5.17 | 0.041 | 0.054 | 0.069 | 0.027 | ok | 5.17 | 0.0478 | 199.434 | 0.0382 | 7.621 |
| 2025-07-17 12:15 | 10321 | 5.17 | 0.034 | 0.027 | 0.044 | 0.01 | ok | 5.17 | 0.0288 | 199.434 | 0.023 | 4.5886 |
| 2025-07-17 12:30 | 10322 | 5.17 | 0.001 | 0.055 | 0.056 | 0.032 | ok | 5.17 | 0.036 | 199.434 | 0.0288 | 5.7457 |
| 2025-07-17 12:45 | 10323 | 5.17 | -0.014 | 0.006 | -0.018 | -0.01 | ok | 5.17 | -0.009 | 199.434 | -0.0072 | -1.4364 |
| 2025-07-17 13:00 | 10324 | 5.17 | -0.002 | 0.04 | 0.041 | 0.002 | ok | 5.17 | 0.0203 | 199.434 | 0.0162 | 3.232 |

… (43 more rows in the original file)

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Each line should read OK. The last column is blank for the checker. |   |   |   |   |
| Check | This workbook | Should be | Result | Checked by / date |
| Rows in the logger file | 34909 | 34909 | OK |   |
| 15-minute slots in the year | 35040 | 35040 | OK |   |
| Slots with no logger row | 131 | 131 | OK |   |
| Last logger line used | 34910 | 34910 | OK |   |
| Codes: ok + G + R + B | 35040 | 35040 | OK |   |
| Sum of logged stage in the 15-min sheet (ft) | 209805 | 209805 | OK |   |
| Annual volume from 15-min values (ac-ft) | 35330.5 | 35330.5 | OK |   |
| Annual volume from the daily table, before rounding (ac-ft) | 35330.5 | 35330.5 | OK |   |
| Average of rated velocity misses in the fit (ft/s) | 0.0006 | 0 | OK |   |
| Area at 10.45 ft by hand-built trapezoids (sq ft) | 551.229 | 551.23 | OK |   |
| Measurements in the fit | 24 | 24 | OK |   |
| Every day has 96 readings behind it | 35040 | 35040 | OK |   |
| Annual volume from a separate calculation outside this workbook (ac-ft) | 35330.5 | 35330.5 | OK |   |
| Peak from a separate calculation outside this workbook (cfs) | 2352.46 | 2352.5 | OK |   |
| Where to spend the checking time |   |   |   |   |
| Measurements: the clock hour (column E), the four moving-bed corrections (5, 8, 9, 21) and why 12 has none. |   |   |   |   |
| Rating: the fit, and the raft factor. The factor is judgement. Without it October would be 45 percent lower. |   |   |   |   |
| Estimates: the start of the raft, 24 October 18:30. Look at SNR and cells 2 to 5 on the 15-min sheet either side of it. |   |   |   |   |
| Trace a day: try 20 February 2026 (crest), 11 December 2025 (upstream), 26 October 2025 (raft) and 17 July 2025 (low). |   |   |   |   |

**Sheet: 15-min**

| Time, CST (start of 5-min average) | Line in logger file | Stage logged (ft) | vx\_c2 (ft/s) | vx\_c3 (ft/s) | vx\_c4 (ft/s) | vx\_c5 (ft/s) | vx\_avg (ft/s) NOT USED | SNR (dB) | Mean of cells 2 to 5 as logged (ft/s) | Code | Stage used (ft) | Index velocity used (ft/s) | Area (sq ft) | Mean velocity (ft/s) | Discharge (cfs) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-04-01 | 2 | 5.54 | 0.024 | 0.074 | 0.042 | 0.033 | 0.051 | 24.7 | 0.0432 | ok | 5.54 | 0.0432 | 220.77 | 0.0349 | 7.7057 |
| 2025-04-01 00:15 | 3 | 5.54 | 0.045 | 0.065 | 0.029 | 0.07 | 0.046 | 24.1 | 0.0522 | ok | 5.54 | 0.0522 | 220.77 | 0.0422 | 9.3092 |
| 2025-04-01 00:30 | 4 | 5.54 | 0.05 | 0.036 | 0.041 | 0.052 | 0.045 | 23.7 | 0.0447 | ok | 5.54 | 0.0447 | 220.77 | 0.0361 | 7.9729 |
| 2025-04-01 00:45 | 5 | 5.54 | 0.023 | 0.013 | 0.042 | 0.007 | 0.014 | 24.3 | 0.0213 | ok | 5.54 | 0.0213 | 220.77 | 0.0171 | 3.786 |
| 2025-04-01 01:00 | 6 | 5.53 | 0.084 | 0.055 | 0.076 | 0.079 | 0.07 | 23.2 | 0.0735 | ok | 5.53 | 0.0735 | 220.187 | 0.0593 | 13.0577 |
| 2025-04-01 01:15 | 7 | 5.54 | 0.039 | 0.057 | 0.042 | 0.051 | 0.047 | 23.8 | 0.0473 | ok | 5.54 | 0.0473 | 220.77 | 0.0381 | 8.4183 |
| 2025-04-01 01:30 | 8 | 5.54 | 0.023 | 0.041 | 0.011 | 0.026 | 0.028 | 23.9 | 0.0253 | ok | 5.54 | 0.0253 | 220.77 | 0.0204 | 4.4987 |
| 2025-04-01 01:45 | 9 | 5.54 | 0.035 | 0.034 | 0.035 | 0.004 | 0.035 | 25.3 | 0.027 | ok | 5.54 | 0.027 | 220.77 | 0.0218 | 4.8105 |
| 2025-04-01 02:00 | 10 | 5.54 | 0.028 | 0.05 | 0.056 | 0.039 | 0.044 | 24.7 | 0.0432 | ok | 5.54 | 0.0432 | 220.77 | 0.0349 | 7.7057 |
| 2025-04-01 02:15 | 11 | 5.55 | 0.003 | 0.015 | 0.043 | 0.039 | 0.025 | 24.2 | 0.025 | ok | 5.55 | 0.025 | 221.353 | 0.0202 | 4.4669 |
| 2025-04-01 02:30 | 12 | 5.54 | 0.047 | 0.028 | 0.044 | 0.047 | 0.042 | 24 | 0.0415 | ok | 5.54 | 0.0415 | 220.77 | 0.0335 | 7.3939 |
| 2025-04-01 02:45 | 13 | 5.54 | 0.016 | 0.031 | -0.011 | 0.016 | 0.027 | 24.4 | 0.013 | ok | 5.54 | 0.013 | 220.77 | 0.0105 | 2.3162 |
| 2025-04-01 03:00 | 14 | 5.54 | 0.023 | 0.056 | 0.072 | 0.047 | 0.048 | 23.6 | 0.0495 | ok | 5.54 | 0.0495 | 220.77 | 0.0399 | 8.8192 |
| 2025-04-01 03:15 | 15 | 5.54 | 0.004 | 0.036 | 0.044 | 0.06 | 0.03 | 22.9 | 0.036 | ok | 5.54 | 0.036 | 220.77 | 0.0291 | 6.414 |
| 2025-04-01 03:30 | 16 | 5.54 | 0.007 | -0.009 | 0.014 | 0.03 | 0.005 | 24.5 | 0.0105 | ok | 5.54 | 0.0105 | 220.77 | 0.0085 | 1.8707 |
| 2025-04-01 03:45 | 17 | 5.54 | -0.027 | 0.041 | 0.018 | 0.005 | 0.013 | 24.1 | 0.0092 | ok | 5.54 | 0.0092 | 220.77 | 0.0075 | 1.648 |
| 2025-04-01 04:00 | 18 | 5.55 | 0.016 | 0.072 | 0.071 | 0.045 | 0.051 | 24 | 0.051 | ok | 5.55 | 0.051 | 221.353 | 0.0412 | 9.1125 |
| 2025-04-01 04:15 | 19 | 5.54 | 0.056 | 0.048 | 0.054 | 0.081 | 0.059 | 23.9 | 0.0597 | ok | 5.54 | 0.0597 | 220.77 | 0.0482 | 10.6454 |
| 2025-04-01 04:30 | 20 | 5.54 | 0.053 | 0.087 | 0.085 | 0.063 | 0.076 | 23 | 0.072 | ok | 5.54 | 0.072 | 220.77 | 0.0581 | 12.828 |
| 2025-04-01 04:45 | 21 | 5.54 | 0.05 | 0.025 | 0.058 | 0.075 | 0.053 | 22.7 | 0.052 | ok | 5.54 | 0.052 | 220.77 | 0.042 | 9.2646 |
| 2025-04-01 05:00 | 22 | 5.54 | 0.023 | 0.042 | 0.023 | 0.022 | 0.028 | 22.9 | 0.0275 | ok | 5.54 | 0.0275 | 220.77 | 0.0222 | 4.8996 |
| 2025-04-01 05:15 | 23 | 5.54 | 0.049 | 0.041 | 0.027 | 0.041 | 0.039 | 22.1 | 0.0395 | ok | 5.54 | 0.0395 | 220.77 | 0.0319 | 7.0376 |
| 2025-04-01 05:30 | 24 | 5.54 | 0.038 | 0.043 | 0.044 | 0.013 | 0.034 | 21.9 | 0.0345 | ok | 5.54 | 0.0345 | 220.77 | 0.0278 | 6.1467 |
| 2025-04-01 05:45 | 25 | 5.55 | 0.019 | 0.036 | 0.033 | -0.007 | 0.031 | 22.7 | 0.0203 | ok | 5.55 | 0.0203 | 221.353 | 0.0163 | 3.6182 |
| 2025-04-01 06:00 | 26 | 5.55 | 0.014 | 0.009 | 0.019 | 0.052 | 0.019 | 22.4 | 0.0235 | ok | 5.55 | 0.0235 | 221.353 | 0.019 | 4.1989 |
| 2025-04-01 06:15 | 27 | 5.54 | -0.002 | 0.032 | 0.024 | -0.003 | 0.009 | 21.5 | 0.0127 | ok | 5.54 | 0.0127 | 220.77 | 0.0103 | 2.2716 |
| 2025-04-01 06:30 | 28 | 5.56 | 0.04 | 0.029 | 0.013 | -0.014 | 0.021 | 23.1 | 0.017 | ok | 5.56 | 0.017 | 221.937 | 0.0137 | 3.0462 |
| 2025-04-01 06:45 | 29 | 5.55 | 0.002 | 0.034 | 0.036 | 0.02 | 0.037 | 21.7 | 0.023 | ok | 5.55 | 0.023 | 221.353 | 0.0186 | 4.1096 |
| 2025-04-01 07:00 | 30 | 5.56 | 0.006 | 0.051 | 0.068 | 0.027 | 0.038 | 22 | 0.038 | ok | 5.56 | 0.038 | 221.937 | 0.0307 | 6.8092 |
| 2025-04-01 07:15 | 31 | 5.54 | 0.081 | 0.048 | 0.076 | 0.039 | 0.047 | 22.7 | 0.061 | ok | 5.54 | 0.061 | 220.77 | 0.0492 | 10.8681 |
| 2025-04-01 07:30 | 32 | 5.55 | 0.02 | 0.026 | 0.021 | 0.054 | 0.038 | 22.6 | 0.0302 | ok | 5.55 | 0.0302 | 221.353 | 0.0244 | 5.405 |
| 2025-04-01 07:45 | 33 | 5.56 | 0.054 | 0.047 | 0.032 | 0.05 | 0.051 | 22.1 | 0.0457 | ok | 5.56 | 0.0457 | 221.937 | 0.0369 | 8.1979 |
| 2025-04-01 08:00 | 34 | 5.56 | 0.053 | 0.056 | 0.045 | 0.047 | 0.046 | 22.9 | 0.0503 | ok | 5.56 | 0.0503 | 221.937 | 0.0406 | 9.0043 |
| 2025-04-01 08:15 | 35 | 5.56 | 0.052 | 0.048 | 0.06 | 0.04 | 0.049 | 22.2 | 0.05 | ok | 5.56 | 0.05 | 221.937 | 0.0404 | 8.9595 |
| 2025-04-01 08:30 | 36 | 5.54 | 0.033 | -0.014 | -0.008 | 0.027 | 0.015 | 22.9 | 0.0095 | ok | 5.54 | 0.0095 | 220.77 | 0.0077 | 1.6926 |
| 2025-04-01 08:45 | 37 | 5.56 | 0.02 | 0.024 | 0.049 | -0.004 | 0.026 | 22.1 | 0.0222 | ok | 5.56 | 0.0222 | 221.937 | 0.018 | 3.987 |
| 2025-04-01 09:00 | 38 | 5.56 | 0.02 | 0.014 | 0.023 | 0.029 | 0.031 | 22.8 | 0.0215 | ok | 5.56 | 0.0215 | 221.937 | 0.0174 | 3.8526 |
| 2025-04-01 09:15 | 39 | 5.56 | 0.026 | -0.007 | -0.012 | -0.008 | -0.004 | 23.2 | -0.0003 | ok | 5.56 | -0.0003 | 221.937 | -0.0002 | -0.0448 |
| 2025-04-01 09:30 | 40 | 5.54 | -0.035 | -0.025 | 0.02 | -0.009 | -0.015 | 23.5 | -0.0123 | ok | 5.54 | -0.0123 | 220.77 | -0.0099 | -2.1825 |
| 2025-04-01 09:45 | 41 | 5.57 | 0.013 | 0.009 | 0.02 | 0.011 | 0.014 | 24.2 | 0.0132 | ok | 5.57 | 0.0132 | 222.522 | 0.0107 | 2.381 |
| 2025-04-01 10:00 | 42 | 5.57 | 0.064 | 0.063 | 0.052 | 0.032 | 0.049 | 23.2 | 0.0527 | ok | 5.57 | 0.0527 | 222.522 | 0.0426 | 9.4793 |
| 2025-04-01 10:15 | 43 | 5.55 | 0.023 | 0.047 | 0.045 | 0.043 | 0.037 | 24.1 | 0.0395 | ok | 5.55 | 0.0395 | 221.353 | 0.0319 | 7.0578 |
| 2025-04-01 10:30 | 44 | 5.56 | 0.012 | 0.066 | 0.037 | 0.058 | 0.048 | 23.8 | 0.0432 | ok | 5.56 | 0.0432 | 221.937 | 0.0349 | 7.7499 |
| 2025-04-01 10:45 | 45 | 5.57 | 0.061 | -0.005 | -0.001 | 0.03 | 0.025 | 23.4 | 0.0213 | ok | 5.57 | 0.0213 | 222.522 | 0.0172 | 3.8187 |
| 2025-04-01 11:00 | 46 | 5.56 | 0.031 | 0.017 | 0.013 | 0.036 | 0.027 | 24.6 | 0.0243 | ok | 5.56 | 0.0243 | 221.937 | 0.0196 | 4.3453 |
| 2025-04-01 11:15 | 47 | 5.57 | 0.076 | 0.098 | 0.087 | 0.026 | 0.062 | 23.6 | 0.0717 | ok | 5.57 | 0.0717 | 222.522 | 0.0579 | 12.8936 |
| 2025-04-01 11:30 | 48 | 5.57 | 0.053 | 0.055 | 0.083 | 0.098 | 0.073 | 22.9 | 0.0722 | ok | 5.57 | 0.0722 | 222.522 | 0.0583 | 12.9834 |
| 2025-04-01 11:45 | 49 | 5.56 | 0.028 | 0.018 | 0.038 | 0.017 | 0.031 | 23.1 | 0.0253 | ok | 5.56 | 0.0253 | 221.937 | 0.0204 | 4.5245 |
| 2025-04-01 12:00 | 50 | 5.57 | 0.023 | 0.027 | 0.012 | 0.046 | 0.025 | 23.9 | 0.027 | ok | 5.57 | 0.027 | 222.522 | 0.0218 | 4.8519 |
| 2025-04-01 12:15 | 51 | 5.58 | 0.059 | 0.024 | 0.032 | 0.034 | 0.045 | 24.2 | 0.0372 | ok | 5.58 | 0.0372 | 223.106 | 0.0301 | 6.713 |
| 2025-04-01 12:30 | 52 | 5.57 | 0.029 | 0.05 | 0.025 | 0.018 | 0.031 | 24.5 | 0.0305 | ok | 5.57 | 0.0305 | 222.522 | 0.0246 | 5.4809 |
| 2025-04-01 12:45 | 53 | 5.57 | -0.006 | 0.01 | 0.014 | 0.059 | 0.021 | 24.9 | 0.0192 | ok | 5.57 | 0.0192 | 222.522 | 0.0155 | 3.4593 |
| 2025-04-01 13:00 | 54 | 5.58 | 0.08 | 0.074 | 0.059 | 0.058 | 0.067 | 24.1 | 0.0678 | ok | 5.58 | 0.0678 | 223.106 | 0.0547 | 12.2095 |
| 2025-04-01 13:15 | 55 | 5.58 | 0.019 | 0.032 | 0.014 | 0.034 | 0.036 | 23.7 | 0.0248 | ok | 5.58 | 0.0248 | 223.106 | 0.02 | 4.4603 |
| 2025-04-01 13:30 | 56 | 5.58 | 0.051 | 0.034 | 0.088 | 0.014 | 0.053 | 24.3 | 0.0467 | ok | 5.58 | 0.0467 | 223.106 | 0.0378 | 8.425 |
| 2025-04-01 13:45 | 57 | 5.58 | 0.014 | 0.04 | 0.054 | 0.028 | 0.033 | 22.1 | 0.034 | ok | 5.58 | 0.034 | 223.106 | 0.0275 | 6.1273 |
| 2025-04-01 14:00 | 58 | 5.57 | 0.021 | 0.051 | 0.023 | 0.049 | 0.028 | 23.5 | 0.036 | ok | 5.57 | 0.036 | 222.522 | 0.0291 | 6.4693 |
| 2025-04-01 14:15 | 59 | 5.58 | -0.011 | 0.004 | -0.024 | -0.016 | -0.006 | 23.5 | -0.0118 | ok | 5.58 | -0.0118 | 223.106 | -0.0095 | -2.1175 |
| 2025-04-01 14:30 | 60 | 5.57 | -0.003 | 0.012 | 0.017 | 0.028 | 0.017 | 22.3 | 0.0135 | ok | 5.57 | 0.0135 | 222.522 | 0.0109 | 2.426 |

… (34,981 more rows and more columns in the original file)
