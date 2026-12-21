# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TLS-1\_design\_proposal.docx

[Open the file](output/TLS-1_design_proposal.docx) · Word document, 427 KB

**TLS-1 trailer load sensor: design proposal**

For the Product Review Board, 24 September 2026. Chair: Charlotte Brooks. Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### What we ask the board to approve

**\$815,000 to develop one load sensor, TLS-1, for four customers: Sandhill, Loadline, Remolques Cadereyta and Coastal Bend.** Release \$420,000 now for the die, the package qualification and the electronics. Release the other \$395,000, for tooling and validation, when the hardware gates in section 10 have passed and Sandhill and Loadline have committed in writing.

#### What we would build

A gauge pressure sensor for the air-spring manifold, vented to outside air. The brake-system air enters the back of the silicon die and never touches the circuit. The sensor works out the tandem load itself and sends it over LIN. One part number serves all four customers. It costs **\$10.94** to make and sells for \$17.95 to \$21.00.

#### Why this sensor

In Sandhill’s pilot, 95 % of readings were only within about 1,700 lb of the scale, with a transducer already good to a quarter percent. The log shows two other causes. The pilot subtracted a fixed sea-level air pressure, so trailers read light in the mountains. And the suspension holds back part of the load until the trailer has rolled. Correct the air pressure and count only trailers that had rolled, and **all 114 weighings fall within 510 lb** (two with a suspension fault left out). TLS-1 removes the first error by venting. It tells the driver about the second.

**What the driver gets:** within ±510 lb of a certified scale at 34,000 lb, for 95 % of weighings, once the trailer has rolled 50 ft with the brakes released. Before that, a provisional reading within about ±1,000 lb, marked NOT SETTLED.

| **Key figure**                                                              | **TLS-1**                   | **Limit** |
|-----------------------------------------------------------------------------|-----------------------------|-----------|
| Payback on all one-time spend, from start of production (1 October 2027)    | 32.9 months                 | 36 months |
| Contribution margin in FY30: Sandhill / Loadline / Cadereyta / Coastal Bend | 39.7 / 38.8 / 35.5 / 44.9 % | 35 % each |
| Five-year contribution, volumes weighted by win probability                 | \$1.83 million              | –         |
| Predicted load error, trailer rolled, worst-case die                        | ±480 lb                     | ±510 lb   |
| Calibration chamber load, FY32: weighted / full forecast                    | 105 % / 168 %               | 100 %     |

#### What the board should know before it says yes

- **We say no to Sandhill’s quarter percent (R-08), and to a settled reading before the trailer moves (R-09).** Section 5 gives what they get instead. We give up the \$2.40 premium, worth about \$274,000 over five years. We could not earn it with any build open to us.

- **The case needs both Sandhill and Loadline.** Win only one, even at its full volume, and payback takes 38 to 39 months, past the 36-month limit. A volume shortfall of more than 12 % across all four breaks the limit too.

- **A second calibration chamber (\$640,000) is not in this request.** Weighted demand passes the present chamber in FY31, by 2 %. If all four customers come in at full forecast, it is needed for FY29, and payback including it is 35.7 months.

- **The package is qualified, but its first product only starts in November.** Water, ice, burst and the vent are the main technical risks. All are tested before tooling money is spent.

**We would withdraw** if the package fails burst or freezing, if the sensor cannot tell whether the trailer has rolled, or if Sandhill or Loadline walks away. Section 10 has the full list.

#### 1 What the pilot showed

Sandhill logged 192 weighings on five trailers and ten scales, from Pharr (35 m) to Lerma (2,575 m). Vernon Petrov’s best match for the error was ambient temperature. Elevation is the better one, and the cool mornings were on the plateau.

(picture: Left: load error falls with elevation along the line predicted by a fixed 14.70 psi. Right: after correction, rolled weighings centre on zero within 510 lb; unrolled weighings do not.)

Figure 1. Sandhill pilot, 190 weighings. Two tickets with a suspension fault (58, dump valve open; 122, height linkage off) are left out.

| **Weighings**                                     | **Number** | **95 % are within** | **Within 510 lb** |
|---------------------------------------------------|------------|---------------------|-------------------|
| As logged                                         | 192        | ±1,730 lb           | 101 (53 %)        |
| Corrected for outside air pressure, rolled or not | 190        | ±600 lb             | 167 (88 %)        |
| **Corrected, trailer rolled**                     | **114**    | **±290 lb**         | **114 (100 %)**   |
| Corrected, trailer not rolled                     | 76         | ±810 lb             | 53 (70 %)         |

- **Outside air.** The transducer was absolute and the logger took off a fixed 14.70 psi. At Lerma the air is at about 10.7 psi, so the trailer reads 1,680 lb light. The log follows that line with no fitting: 440 lb of error per psi measured, 430 expected from the trailers’ own slopes.

- **Not temperature.** With elevation held constant, the correlation between error and temperature drops from 0.63 to 0.04. On the Texas scales alone, from 19 to 46 °C, it is 0.14.

- **Not settled.** After loading, an unrolled trailer reads 390 lb light on average. After part unloading it reads 410 lb heavy. With the brakes set, friction in the suspension carries part of the change. No pressure sensor can see that part.

The trade has the same two problems. In the Fifth Wheel survey, 44 % of fleets said the reading was wrong until the trailer had rolled, and 37 % that it was wrong at the far end of the trip. The one vented electronic product scores best on agreement with the scale (3.5 of 5) and worst on reliability (2.4), because water gets into its vented plug. We want its accuracy without its plug.

#### 2 The sensor

##### Sensing die

| **Choice**           | **Value**                                  | **Reason**                                                                                                                            |
|----------------------|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **Process**          | Tessarine TG-150, gauge                    | Measures against outside air, so elevation drops out. No barometer needed.                                                            |
| **Calibrated range** | 0–100 psig                                 | Covers the 95 psig working limit and Cadereyta’s 19,000 kg (about 89 psig). Still gives a signal at 150 psig, reported as over range. |
| **Membrane**         | 470 µm drawn, 480 µm finished; 30 µm thick | 16 times as wide as thick. Only 25 and 30 µm layers offer a side that passes both checks below.                                       |
| **Pressure face**    | Etched cavity (back of the die)            | Keeps oil, water and methanol off the circuit. Allowable stress is 300 MPa here, not 450.                                             |
| **Die**              | 1.32 mm square, \$0.17                     | About 6,750 good die per wafer.                                                                                                       |

| **Hand check, worst-case tolerances**                   | **Result** | **Limit**        | **Margin** |
|---------------------------------------------------------|------------|------------------|------------|
| Edge stress at 450 psi burst (500 µm side, 29 µm thick) | 284 MPa    | 300 MPa          | 5 %        |
| Bridge span at 100 psig, +85 °C (460 µm, 31 µm)         | 13.7 mV/V  | at least 12 mV/V | 14 %       |
| Bridge span at 100 psig, –40 °C (500 µm, 29 µm)         | 23.4 mV/V  | at most 45 mV/V  | 48 %       |

Edge stress is 0.308·p·(a/h)² for a clamped square plate. Nominal span is 17.9 mV/V at 25 °C. Tessarine notes that others run membranes 14 to 22 times as wide as thick; loaded from the cavity side, ours may not exceed 17.7 at worst tolerance. The purchase order must state 470 µm, 30 µm and **pressure in the etched cavity**, so that the foundry checks the right limit.

##### Package and media entry

(picture: Labeled cross-section of the packaged sensor with an enlarged view of the die)

Figure 2. TLS-1 packaged sensor, section. Not to scale.

Air comes up the port and a bored glass pedestal into the back of the die (line package C). It meets only brass, solder, glass and silicon. The circuit sits on the dry side under a thin gel. The vent is an ePTFE membrane in the housing wall under a cap, away from the plug. The port is 1/4 NPT with a hex for one wrench. Any orientation works; port down is better where there is a choice, because water drains.

##### Electronics, output and calibration

- **LIN 2.2A at 19.2 kbit/s.** ES-4471 allows it, Loadline’s GW-5 has two LIN masters, and the 15.2 m harness is well inside LIN’s 40 m. It runs from 8–18 V with load-dump and reverse protection, and a digital message is not shifted by 0.5 V of ground offset.

- **One processor, our firmware.** The LIN set has a 16-bit core, so the load calculation and the settled check run in the sensor. SENT and analog sets are fixed-function and cannot do this.

- **Two-temperature calibration (–20 and +85 °C), 0–100 psig.** It leaves ±0.6 psi over –40 to +85 °C, at 44 units an hour on the present chamber.

#### 3 From pressure to a load the driver can use

**Load = Zero + Slope × gauge pressure.** The pilot trailers average 3,525 lb and 430 lb per psi, but slopes run from 422 to 435, so each trailer needs its own pair. The installer weighs it once empty and once loaded on a certified scale, rolled both times, and sends the two weights over LIN. The sensor keeps Zero and Slope for life, and reports in lb or kg. Nothing comes from the tractor, the gateway or a map.

| **Driver sees**               | **When**                                                                | **What to do**                                                                                               |
|-------------------------------|-------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| **34,120 lb SETTLED**         | The trailer has rolled since the load last changed                      | Use it. Within ±510 lb, 95 % of the time.                                                                    |
| **33,700 lb NOT SETTLED**     | Pressure has changed and the trailer has not rolled. Shown within 60 s. | Release the brakes and roll 50 ft. True load may be 1,000 lb more or less; after loading it is usually more. |
| **NO READING: bags down**     | Below 10 psig, for example after an automatic dump                      | Close the doors, let the bags fill, then roll.                                                               |
| **CHECK SUSPENSION / SENSOR** | Above 100 psig, pressure shifting while rolling, or an electrical fault | Do not use the number.                                                                                       |

**How it knows.** A rolling trailer shakes the bags, and the pressure ripples. The sensor looks for that ripple, then averages for 5 seconds (longer for livestock). This has not been tried on hardware, and a reefer unit or a forklift may imitate rolling. It is gate 6. One limit remains: a bag held low by a stuck valve or linkage can look like a light load. The two pilot tickets left out of Figure 1 were like that.

#### 4 The accuracy we can promise

**±510 lb at 34,000 lb on the tandem (1.5 %), for 95 % of weighings.** The prediction is ±480 lb for a worst-case die and ±430 lb for a typical one. Terms are independent 95 % values, combined by root-sum-square.

| **Error term, worst-case die at +85 °C**   | **psi**  | **lb**  | **Source**                                       |
|--------------------------------------------|----------|---------|--------------------------------------------------|
| Calibration residual, two temperatures     | 0.60     | 258     | Line, 0.6 % of 100 psi                           |
| Package drift, life and thermal hysteresis | 0.73     | 314     | Line, 100 µV/V on 13.7 mV/V                      |
| Electronics drift                          | 0.22     | 94      | Line, 30 µV/V on 13.7 mV/V                       |
| Reference pressure                         | 0.05     | 21      | Line                                             |
| Vent lag and splash                        | 0.05     | 21      | Line                                             |
| **Sensor total**                           | **0.97** | **419** | **±1.0 % of 100 psig**                           |
| Suspension, scale and set-up               | –        | 230     | Pilot ±287 lb, less its own transducer (±172 lb) |
| **Load reading, trailer rolled**           | **–**    | **478** | **Limit 510**                                    |

If we take nothing off for the pilot’s transducer, the answer is ±508 lb. It still passes, but there is no room to give any away. **Before rolling,** the pilot’s own scatter is ±810 lb. Our sensor brings it to ±910 lb, so we promise ±1,000.

**Conditions on the ±510 lb:** trailer rolled 50 ft with brakes released since the last load change; set-up done once, as in section 3; 30,000 to 36,000 lb; –40 to +85 °C; sea level to 2,600 m; suspension sound and at ride height. The pilot ran between 11 and 46 °C, so the cold end rests on line data until gate 3.

#### 5 ES-4471 rev C: our answer on the quarter percent

*Text between the lines is written to go to Sandhill as it stands, once the board has approved.*

**We cannot accept R-08 as written, and we do not think you need it.** A sensor held to ±0.25 % would not cure what the pilot found. We accept the ±510 lb of R-07, once the trailer has rolled 50 ft. The price stays at \$19.20 and we are not asking for the \$2.40.

##### What your log shows

The pilot already had a quarter-percent transducer, and all five were still inside certificate afterward. Yet 95 % of readings were only within about 1,700 lb. Two things caused it, and neither is transducer accuracy.

- **Outside air pressure.** The PT-160A measures absolute pressure and the logger took off a fixed 14.70 psi. That is right near sea level. At Lerma, at 2,575 m, the air is at about 10.7 psi, so the trailer reads about 1,680 lb light. Temperature looked like the cause because the plateau is cooler. With elevation held constant, its correlation with the error falls from 0.63 to 0.04.

- **A suspension that has not settled.** Until the brakes are released and the trailer moves, friction in the suspension carries part of the change in load. After loading, the trailers read 390 lb light on average. After part unloading, 410 lb heavy.

| **Your weighings, leaving out the two with a suspension fault** | **Number** | **Within 510 lb** |
|-----------------------------------------------------------------|------------|-------------------|
| As logged                                                       | 190        | 101               |
| Corrected for outside air pressure, trailer not rolled          | 76         | 53                |
| **Corrected for outside air pressure, trailer rolled**          | **114**    | **114**           |

##### What a quarter percent would change

With the trailer rolled, we calculate ±480 lb on the tandem with our sensor. One that met R-08 would give about ±280 lb. Both are inside your 510. Neither helps an unrolled trailer. R-08 also covers drift for life from –40 to +85 °C, and there we have no build to offer: the most accurate one open to us works out at ±0.36 % of 150 psig, and it would add far more than \$2.40 to the price.

##### What we offer instead

| **Clause** | **ES-4471 rev C**                                      | **We offer**                                                                                                                                  |
|------------|--------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **R-05**   | 0 to 150 psig                                          | Calibrated 0 to 100 psig, about 46,500 lb on the tandem. 150 psig does no harm and is reported as over range.                                 |
| **R-07**   | ±510 lb for 95 % of weighings, 30,000 to 36,000 lb     | The same figure, over the same temperatures and elevations, once the trailer has rolled 50 ft with the brakes released.                       |
| **R-08**   | ±0.25 % of full scale (±0.375 psi), for life           | ±1.0 psi for 95 % of readings, from –40 to +85 °C, with drift for life included. Revision B allowed ±1.5 psi.                                 |
| **R-09**   | R-07 accuracy within 60 s, before the trailer is moved | Within 60 s, a provisional reading within ±1,000 lb for 95 % of weighings, marked NOT SETTLED. After 50 ft, the R-07 reading, marked SETTLED. |
| **R-11**   | Sea level to 2,600 m                                   | Accepted. The sensor is vented to outside air, so elevation cancels. No driver action.                                                        |

**At the dock,** the driver loads to the provisional number, pulls forward 50 ft in the yard, and reads again. He is still close enough to back in and move a pallet. No sensor that reads air pressure can give ±510 lb before the trailer moves, however accurate it is: your unrolled weighings show that.

**Conditions.** One set-up per trailer on a certified scale, empty and loaded, rolled both times. Suspension in working order and at ride height.

**Evidence still to come.** These figures are calculated from your pilot and from measured production data. We will confirm them on samples in a road trial from sea level to Lerma, with at least 93 settled weighings and no more than one outside 510 lb. That result shows 95 % coverage with 95 % confidence. Your pilot had no weighing below 11 °C, so we will show the cold end in a chamber.

**What we ask of you:** revise R-05, R-07, R-08 and R-09 to the right-hand column.

#### 6 ES-4471 rev C, clause by clause

| **Clause** | **Accepted?**      | **Our answer**                                                                                                                                                                                 |
|------------|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **R-01**   | Yes                | One part number for all vans and reefers, one sensor per tandem group, in the slider manifold.                                                                                                 |
| **R-02**   | Yes                | An indication for staying legal. Not for buying or selling goods.                                                                                                                              |
| **R-03**   | Yes                | Air meets only brass, solder, glass and silicon. Media and freezing tests on samples.                                                                                                          |
| **R-04**   | Yes                | Calibrated across 10 to 95 psig. A 150 psig supply does no harm.                                                                                                                               |
| **R-05**   | Changed            | Calibrated 0–100 psig; over-range flag above that. Spreading the calibration to 150 psig would add error in the range that is used, and R-07 would be missed.                                  |
| **R-06**   | Yes                | By calculation, a worst-case die at 450 psi is 5 % under its stress limit. Proof and burst test at –40, +25 and +85 °C.                                                                        |
| **R-07**   | Changed            | ±510 lb for 95 % of weighings accepted, once the trailer has rolled 50 ft with the brakes released (section 5).                                                                                |
| **R-08**   | No                 | Offered instead: ±1.0 psi for 95 % of readings, 0–100 psig, –40 to +85 °C, life drift included (section 5).                                                                                    |
| **R-09**   | Changed            | Within 60 s, a provisional reading within ±1,000 lb, marked NOT SETTLED. The R-07 reading after a 50 ft roll (section 5).                                                                      |
| **R-10**   | Yes                | Operation –40 to +85 °C. Storage at +105 °C shown in validation.                                                                                                                               |
| **R-11**   | Yes                | Vented to outside air. Elevation cancels, with no driver action or recalibration.                                                                                                              |
| **R-12**   | Yes                | Load is worked out in the sensor from its own pressure and its stored set-up.                                                                                                                  |
| **R-13**   | Yes                | Vent in the housing under a cap, not in the plug. 20 hot-wash cycles before tooling release.                                                                                                   |
| **R-14**   | Yes                | SAE J1455 chassis profile, gravel and salt, in validation.                                                                                                                                     |
| **R-15**   | Yes                | Runs on 8–18 V; 40 V load dump; reverse protected. 24 V jump start to be shown on samples.                                                                                                     |
| **R-16**   | Yes                | We recommend LIN 2.2A. 15.2 m is well within its reach.                                                                                                                                        |
| **R-17**   | Yes                | The reading is sent as a digital message, so ground shift cannot change it. Test at 9 V with ±0.5 V.                                                                                           |
| **R-18**   | Yes                | One visit to a certified scale: empty, then loaded. None after that.                                                                                                                           |
| **R-19**   | Yes                | 1/4 NPT, any orientation. Port down preferred, so that water drains.                                                                                                                           |
| **R-20**   | Yes, one exception | Reports open, short, supply, out of range, bags down and not settled. A bag held low by a stuck valve or linkage can pass for a lighter load; one pressure reading cannot always tell.         |
| **R-21**   | Yes                | Life drift is in our figures. 2,000,000 cycles of 10 to 90 psig in validation.                                                                                                                 |
| **R-22**   | Yes                | \$19.20 at 30,000 a year, FOB McAllen.                                                                                                                                                         |
| **R-23**   | Yes                | Ships to Sandhill or to the slider assembler, on Sandhill’s price.                                                                                                                             |
| **R-24**   | Yes                | PPAP level 3; production 1 October 2027. Samples in March 2027 have production die and electronics, in housings machined rather than tooled. This needs the die ordered in early October 2026. |

#### 7 Which programs we take

| **Customer**        | **Decision** | **FY30 units** | **Win** | **Price, \$** | **FY30 margin** | **Why**                                                                                                            |
|---------------------|--------------|----------------|---------|---------------|-----------------|--------------------------------------------------------------------------------------------------------------------|
| Sandhill            | Take         | 42,000         | 70 %    | 19.20         | 40 %            | Lead customer. Price without the R-08 premium.                                                                     |
| Loadline            | Take         | 46,000         | 60 %    | 18.90         | 39 %            | LIN suits its gateway; ±2 % is met once rolled. Accepts a “not ready” message.                                     |
| Remolques Cadereyta | Take         | 12,000         | 50 %    | 17.95         | 36 %            | Same bag, same part, no recalibration with altitude. Thinnest margin.                                              |
| Coastal Bend        | Take         | 1,200          | 40 %    | 21.00         | 45 %            | Takes the Sandhill part. No added spend.                                                                           |
| Kestrel             | Don’t count  | 36,000         | 65 %    | 19.20         | 40 %            | The same trailers as Sandhill. We ship to Kestrel under R-23, on Sandhill’s price.                                 |
| Brazos Bend         | Decline      | 26,000         | 50 %    | 34.00         | 66 %            | Wants to invoice from the reading. That takes a scale certified for trade, and ±1 % (340 lb) is tighter than ±480. |
| Halvorsen           | Decline      | 85,000         | 40 %    | 7.60          | -52 %           | Price is below our cost. Needs another output, and would fill the chamber.                                         |
| Tidewater           | Decline      | 2,500          | 35 %    | 36.00         | 68 %            | Needs hazardous-location approval (\$220,000, 11 months), 4–20 mA and ±1 %.                                        |
| Lone Prairie        | Decline      | 14,000         | 50 %    | 18.50         | 37 %            | All its trailers ride on steel springs. There is no air pressure to read.                                          |

Margins use TLS-1’s unit cost. **The costly refusal is Brazos Bend:** \$1.1 million of weighted contribution on paper. A customer billed from a ±480 lb reading will dispute it, and we would own the dispute. We would sell them TLS-1 as an overload guide if they keep a certified scale for tickets. **Counting Kestrel** would add \$684,000 that does not exist: with Sandhill it comes to more than the whole factory-fit market in four of the five years.

Two of the forecasts we use look high. Cadereyta’s 12,000 to 13,000 units exceed the 9,800 air-ride trailers it builds a year; capping it costs \$24,000 over five years and does not change the result. Retrofit suppliers’ plans have run 1.7 times actual sales; section 8 shows what that does. Each Loadline retrofit also needs a scale visit, and installer time is his biggest cost. We should settle that with him before he commits.

#### 8 Money and capacity

**Unit cost \$10.94:** die \$0.17, package \$0.58, LIN set \$1.71, other materials \$4.43, labor \$1.54, calibration \$1.68, yield loss \$0.53, freight \$0.30. **One-time spend \$815,000:** now, die masks and two lots \$265,000, package C qualification \$60,000, LIN set and firmware \$95,000; after the gates, tooling \$210,000, validation and PPAP \$185,000.

| **Weighted by win probability** | **FY28** | **FY29** | **FY30** | **FY31**  | **FY32**  |
|---------------------------------|----------|----------|----------|-----------|-----------|
| Units                           | 19,940   | 44,680   | 63,480   | 68,980    | 70,780    |
| Net revenue, \$ thousand        | 373      | 819      | 1,139    | 1,212     | 1,219     |
| Contribution, \$ thousand       | 155      | 330      | 444      | 457       | 444       |
| **Cumulative, \$ thousand**     | **155**  | **485**  | **929**  | **1,386** | **1,831** |
| Margin: Sandhill                | 42.1 %   | 40.9 %   | 39.7 %   | 38.5 %    | 37.3 %    |
| Margin: Loadline                | 41.2 %   | 40.0 %   | 38.8 %   | 37.5 %    | 36.3 %    |
| Margin: Cadereyta               | 38.1 %   | 36.8 %   | 35.5 %   | 34.2 %    | 32.9 %    |
| Margin: Coastal Bend            | 47.1 %   | 46.0 %   | 44.9 %   | 43.8 %    | 42.6 %    |
| Chamber load, weighted          | 30 %     | 66 %     | 94 %     | 102 %     | 105 %     |
| Chamber load, full forecast     | 47 %     | 105 %    | 150 %    | 163 %     | 168 %     |

Cumulative contribution passes \$815,000 at **32.9 months**. Cadereyta clears the 35 % floor in FY30, the year PG-07 tests, by \$0.09 of unit cost, and falls below it from FY31.

**Capacity.** The chamber gives 67,500 good parts a year. FY31 and FY32 need about 40 and 90 chamber hours beyond the 1,900 free today. We would look for those hours before buying a chamber. The chamber takes ten months, so the rule is: each 1 December, if signed volume for the next fiscal year is above 67,500, bring the board the \$640,000. On the full forecast the first such date is 1 December 2027.

| **What moves payback**                         | **Months** | **What moves payback**                          | **Months** |
|------------------------------------------------|------------|-------------------------------------------------|------------|
| Base case                                      | 32.9       | Trailer builds 15 % lower, Loadline as forecast | 35.0       |
| Sandhill won in full, Loadline lost            | 39.1       | All volumes 15 % lower                          | 36.8       |
| Loadline won in full, Sandhill lost            | 38.3       | Cadereyta lost                                  | 34.8       |
| Loadline sells 1/1.7 of its plan               | 37.6       | Unit cost \$0.50 higher                         | 34.6       |
| All four at full forecast, with second chamber | 35.7       | Weighted forecast, with second chamber          | 49.9       |

(picture: Cumulative contribution against one-time spend for the base case and for winning only one of the two large customers)

Figure 3. Cumulative contribution against the \$815,000 request. “Only” lines assume that customer’s full forecast, with the smaller programs as weighted.

#### 9 Alternatives considered

| **Alternative**                                               | **Load error, lb** | **Unit cost, \$** | **Why it lost**                                                                                                                                                                 |
|---------------------------------------------------------------|--------------------|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Concept A, August: sealed absolute die, SENT, one temperature | ±2,880             | 8.40              | Sealed and absolute, so it repeats the pilot: about 1,700 lb light on the plateau. One-temperature calibration adds ±1,130 lb. Loadline’s gateway cannot read SENT. **Binned.** |
| Absolute die with a barometer die, LIN                        | ±490               | 11.45             | Fixes elevation, but the extra die takes Cadereyta to 32.5 %, below the floor.                                                                                                  |
| Gauge die under fluorosilicone gel (package B)                | ±460               | 10.85             | A tie on numbers, \$0.09 cheaper. But gel, bond wires and circuit sit in oil, water and methanol and see every bag dump. Our fallback if package C fails.                       |
| Gauge die under dimethyl gel (package A)                      | ±390               | 10.51             | Cheapest. Compressor oil swells this gel. Proven only in clean air.                                                                                                             |
| Calibrated 0–150 psig                                         | ±560               | 10.94             | The wider span carries more error. Misses R-07.                                                                                                                                 |
| Three-temperature calibration                                 | ±420               | 12.17             | Better by 60 lb. Every large program falls below 35 %, and the chamber then makes only 39,900 a year, too few from FY29.                                                        |
| SENT output                                                   | ±480               | 10.24             | Cheaper, but Loadline’s gateway has no SENT receiver, SENT is meant for leads far shorter than 15.2 m, and the set cannot do the load calculation.                              |
| J1939 output                                                  | ±480               | 12.69             | Same reading. Every large program falls below 35 %.                                                                                                                             |
| Oil-filled header, three temperatures                         | ±330               | 17.68             | The most accurate we could build. Still ±0.36 %, not ±0.25 %, and margins vanish.                                                                                               |

Load error is for a rolled trailer with a worst-case die, at the worst elevation up to 2,600 m. Limit 510 lb. TLS-1 is ±480 lb at \$10.94.

#### 10 What must be shown on hardware, and when we would pull out

Nothing below has been shown yet. Pass values are our own proposals except where ES-4471 sets them. Gates 1 to 8 come before tooling is released; 9 and 10 before PPAP.

|     | **To show**              | **Test**                                                                                     | **Pass**                                                                                              |
|-----|--------------------------|----------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| 1   | Package C holds pressure | 30 parts with the largest, thinnest membranes, at –40, +25 and +85 °C                        | No release of air at 450 psi. After 300 psi for 5 min, shift under 0.1 psi                            |
| 2   | Span and drift           | First lot; thermal cycling and life test                                                     | Span at least 12 mV/V at +85 °C on every part; drift within 100 µV/V                                  |
| 3   | Sensor accuracy          | 30 parts, –40 to +85 °C, after two-temperature calibration                                   | 95 % of readings within ±1.0 psi                                                                      |
| 4   | Dirty air and ice        | Oil, water, methanol and dust; then 50 freezes with the port full of water, port up and down | No crack or leak. Shift under 0.2 psi. Port clears when thawed                                        |
| 5   | Vent                     | 20 hot-wash cycles (R-13), then 0 to 2,600 m in a chamber                                    | No water inside. Reading moves less than 0.1 psi                                                      |
| 6   | Settled check            | Five trailers, with reefer unit running and forklift inside; 60 dock events and 60 moves     | No false SETTLED in 60. SETTLED within 50 ft on at least 57 of 60 moves                               |
| 7   | Load reading             | Road trial, sea level to Lerma                                                               | At least 93 settled weighings, at most 1 outside 510 lb; 95 % of provisional readings within 1,000 lb |
| 8   | Electrical               | 15.2 m harness at 9 V with ±0.5 V ground shift; 24 V jump start                              | No lost or altered message. No damage                                                                 |
| 9   | Life                     | 2,000,000 cycles, 10 to 90 psig                                                              | No leak. Shift under 0.2 psi                                                                          |
| 10  | Assembly at Kestrel      | Wrench to its highest torque, then 150 psi leak test                                         | No leak. Shift under 0.1 psi                                                                          |

**We would withdraw the recommendation if:**

- **Package C fails gate 1 or 4.** Package B would need a different membrane and so new masks. We would return to the board.

- **The sensor cannot tell that the trailer has rolled (gate 6).** The driver would get an unmarked wrong number, which is what the market has now.

- **Water gets past the vent (gate 5),** or the road trial misses ±510 lb (gate 7).

- **Sandhill rejects our answer on R-07 to R-09, or Loadline does not commit.** Neither carries the spend alone. We need both in writing before tooling is released. Until then the board has \$420,000 at risk.

- **Unit cost goes above \$11.04.** Cadereyta then misses the floor and drops out. Above \$11.62 Loadline does too, and the case is gone.

##### Assumptions that are ours

Outside air follows the standard atmosphere; weather adds scatter to the pilot figures, not to a vented sensor. The pilot transducer’s ±0.25 % is taken as a 95 % value. March samples can use machined housings. The views on gel, ice and SENT reach are engineering judgment, not tests. Not in one-time spend: the first wafer release, 25 wafers at \$28,750, which is about 169,000 good die and covers demand into FY31. All figures are live in TLS-1_workbook.xlsx.

## TLS-1\_workbook.xlsx

[Open the file](output/TLS-1_workbook.xlsx) · Excel workbook, 140 KB

**Sheet: Summary**

| TLS-1 trailer load sensor: workbook for the Product Review Board, 24 September 2026 |   |   |   |   |
|---|---|---|---|---|
| Every number here is live. Change volumes, prices and Take flags on sheet Programs; everything else on sheet Inputs. |   |   |   |   |
| Result | Value | Limit | Status | Where it comes from |
| Unit cost, \$ | 10.9443 | 11.0374 | PASS | Unit\_cost. Limit is the tightest margin floor of the programs taken |
| One-time spend, \$ | 815000 |   |   | Unit\_cost |
| released now, \$ | 420000 |   |   | Die, package, electronics |
| released when the gates pass, \$ | 395000 |   |   | Tooling, validation and PPAP |
| Payback, months from SOP | 32.9292 | 36 | PASS | Business\_case |
| Five-year contribution, \$ | 1,830,584.36 |   |   | Business\_case |
| Sandhill margin, FY30 | 0.3974 | 0.35 | PASS | Business\_case |
| Loadline margin, FY30 | 0.3879 | 0.35 | PASS | Business\_case |
| Cadereyta margin, FY30 | 0.3555 | 0.35 | PASS | Business\_case |
| Coastal Bend margin, FY30 | 0.4491 | 0.35 | PASS | Business\_case |
| Burst stress, worst die, MPa | 284.07 | 300 | PASS | Membrane |
| Smallest span, worst die, mV/V | 13.6713 | 12 | PASS | Membrane (limit is a minimum) |
| Sensor error, worst die, psi | 0.9737 | 1 | PASS | Error\_budget. Limit is the ±1.0 psi we offer |
| Tandem load error, rolled, worst die, lb | 477.741 | 510 | PASS | Error\_budget |
| nothing taken off for the pilot transducer, lb | 507.733 | 510 | PASS | Error\_budget |
| Provisional reading, not rolled, lb | 909.248 | 1000 | PASS | Error\_budget. Limit is the ±1,000 lb we offer |
| Chamber load, weighted, FY32 | 1.0485 | 1 | OVER | Business\_case |
| Chamber load, full forecast, FY32 | 1.6769 | 1 | OVER | Business\_case. The second chamber is not in the request |
| Sheets |   |   |   |   |
| Inputs | Design choice, foundry, line, PG-07 and pilot constants, each with its source |   |   |   |
| Programs | Pipeline of 21 August: volumes, prices, probability, Take flag, reason |   |   |   |
| Pilot\_data, Pilot\_ref, Pilot\_results | Sandhill's 192 weighings, corrected for outside air pressure and split by rolled or not |   |   |   |
| Membrane | Plate calculation, and every membrane the process allows |   |   |   |
| Error\_budget | Sensor terms, then sensor plus trailer, in psi and lb |   |   |   |
| Unit\_cost | Unit cost, die cost, one-time spend |   |   |   |
| Business\_case | Units, margin, contribution, payback, calibration capacity |   |   |   |
| Sensitivity | Fifteen cases; add your own by editing a row |   |   |   |
| Options | Ten alternatives through the same formulas |   |   |   |

**Sheet: Programs**

| Programs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paul: change the yellow cells. Set Take to 1 or 0 to add or drop a program; Business\_case, Sensitivity and Summary follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Customer | Application | FY28 | FY29 | FY30 | FY31 | FY32 | FY28 price, \$ | Win prob. | Take? | FY30 margin at our unit cost | Floor met in FY30? | Highest unit cost at floor, \$ | 5-yr weighted units | 5-yr weighted contribution at our unit cost, \$ |
| OP-118 | Sandhill Trailer Company | Factory-fit tandem load, vans and reefers | 14000 | 30000 | 42000 | 44000 | 44000 | 19.2 | 0.7 | 1 | 0.3974 | yes | 11.806 | 121800 | 861030 |
| OP-121 | Kestrel Undercarriage | Load sensor fitted to slider assembly | 11500 | 25500 | 36000 | 38000 | 38000 | 19.2 | 0.65 | 0 | 0.3974 | yes | 11.806 | 96850 | 684143 |
| OP-122 | Loadline Fleet Data | Retrofit load kit | 14000 | 32000 | 46000 | 52000 | 55000 | 18.9 | 0.6 | 1 | 0.3879 | yes | 11.6215 | 119400 | 806714 |
| OP-126 | Remolques Cadereyta | Factory-fit tandem load | 3000 | 8000 | 12000 | 13000 | 13000 | 17.95 | 0.5 | 1 | 0.3555 | yes | 11.0374 | 24500 | 143747 |
| OP-127 | Brazos Bend Aggregates + group | End-dump payload | 8000 | 18000 | 26000 | 28000 | 28000 | 34 | 0.5 | 0 | 0.6597 | yes | 20.9065 | 54000 | 1,130,227.61 |
| OP-129 | Halvorsen Brake Electronics | Brake application pressure, EBS | 30000 | 60000 | 85000 | 90000 | 90000 | 7.6 | 0.4 | 0 | -0.5223 | NO | 4.6732 | 142000 | -541521 |
| OP-130 | Tidewater Tank Trailers | Payload on fuel tankers | 500 | 1500 | 2500 | 2500 | 2500 | 36 | 0.35 | 0 | 0.6786 | yes | 22.1363 | 3325 | 75680.3 |
| OP-131 | Lone Prairie Flatbed | Factory-fit tandem load | 4000 | 9000 | 14000 | 15000 | 15000 | 18.5 | 0.5 | 0 | 0.3746 | yes | 11.3756 | 28500 | 182090 |
| OP-133 | Coastal Bend Livestock Trailers | Factory-fit tandem load | 600 | 1200 | 1200 | 1200 | 1200 | 21 | 0.4 | 1 | 0.4491 | yes | 12.9128 | 2160 | 19093.5 |
|   | Taken, unweighted |   | 31600 | 71200 | 101200 | 110200 | 113200 |   |   |   |   |   |   |   |   |
|   | Taken, weighted |   | 19940 | 44680 | 63480 | 68980 | 70780 |   |   |   |   |   |   |   |   |
| Checks on the forecast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Kestrel as a share of Sandhill |   | 0.8214 | 0.85 | 0.8571 | 0.8636 | 0.8636 |   |   |   |   |   |   |   |   |
|   | Vans and reefers built, thousand |   | 178 | 186 | 181 | 187 | 193 | Read off the chart in market brief 26-14 by eye, calendar years 2028–2032; ±2 thousand |   |   |   |   |   |   |   |
|   | Share with factory load indication |   | 0.15 | 0.21 | 0.28 | 0.34 | 0.38 | Market brief 26-14, section 2 |   |   |   |   |   |   |   |
|   | Whole factory-fit market, units |   | 26700 | 39060 | 50680 | 63580 | 73340 |   |   |   |   |   |   |   |   |
|   | Sandhill + Kestrel, share of it |   | 0.9551 | 1.4209 | 1.5391 | 1.2897 | 1.1181 | Over 100 % in most years: the two lines cannot both be real demand |   |   |   |   |   |   |   |
|   | Sandhill alone, weighted, share |   | 0.367 | 0.5376 | 0.5801 | 0.4844 | 0.42 |   |   |   |   |   |   |   |   |
|   | Cadereyta air-ride build, units |   | 9800 | 9800 | 9800 | 9800 | 9800 | Interview 4: 14,000 a year, 70 % air ride |   |   |   |   |   |   |   |
|   | Cadereyta contribution at risk if capped, \$ |   | 0 | 0 | 6639.92 | 9114.68 | 8582.17 | Left in the case because PG-07 asks for forecast times probability; capping it costs this much |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Yellow cells with blue text are inputs. Everything else in the workbook is calculated. Volumes and prices are on sheet Programs. |   |   |   |   |
| 1  Design choice (drives every sheet except Options) |   |   |   |   |
| Foundry process | TG-150 | TG-150 / TA-150 | Recommended: gauge |   |
| Package | C | A, B, C, D | Recommended: back-side entry |   |
| Electronics set | LIN | ANA, SENT, LIN, J1939 | Recommended: LIN 2.2A |   |
| Calibration recipe | 2T | 1T, 2T, 3T | Recommended: –20 and 85 °C |   |
| Calibrated full scale | 100 | psig | Own choice: covers R-04 (95 psig) and 19,000 kg |   |
| Membrane thickness | 30 | µm | TG-150 offers 15, 20, 25, 30 |   |
| Membrane side as drawn | 470 | µm | 300 to 900 in steps of 10 |   |
| 2  Foundry, quotation TQ-26-0819 of 19 August 2026 |   |   |   |   |
| Parameter | TG-150 | TA-150 | Unit |   |
| Finished side less drawn side | 10 | 0 | µm |   |
| Finished side tolerance ± | 20 | 5 | µm |   |
| Thickness tolerance ± | 1 | 1 | µm |   |
| Allowable edge stress, pressure on circuit face | 450 | 450 | MPa |   |
| Allowable edge stress, pressure in etched cavity | 300 | 0 | MPa (0 = not possible) |   |
| Die side less finished membrane | 840 | 620 | µm |   |
| Dicing street | 80 | 80 | µm |   |
| Usable wafer diameter | 142 | 142 | mm |   |
| Probe yield | 0.86 | 0.91 |   |   |
| Wafer price, probed | 1150 | 760 | \$ |   |
| Minimum order per release | 25 | 25 | wafers |   |
| π44 at 25 °C | 0 | 1/Pa | Quotation, table 2 |   |
| Temperature coefficient of π44 | -0.0019 | per °C | Quotation, table 2 |   |
| Net stress / peak edge stress | 0.66 |   | Quotation, table 2 |   |
| Clamped square plate, edge stress coefficient | 0.308 | σ = k·p·(a/h)² | Standard plate result (hand calculation) |   |
| psi to Pa | 6894.76 | Pa/psi |   |   |
| Rated burst | 450 | psi | ES-4471 R-06 |   |
| Proof | 300 | psi | ES-4471 R-06 |   |
| Hottest temperature | 85 | °C | ES-4471 R-10 |   |
| Coldest temperature | -40 | °C | ES-4471 R-10 |   |
| 3  McAllen line, released 31 August 2026 |   |   |   |   |
| Package | Cost, \$ | Drift, µV/V | Qualification, \$ | Pressure face |
| A | 0.14 | 90 | 20000 | circuit |
| B | 0.46 | 150 | 35000 | circuit |
| C | 0.58 | 100 | 60000 | cavity |
| D | 5.8 | 60 | 240000 | circuit |
| Electronics | Cost, \$ | Drift, µV/V | One-time, \$ | Load maths on board? |
| ANA | 0.92 | 30 | 40000 | no |
| SENT | 1.04 | 30 | 45000 | no |
| LIN | 1.71 | 30 | 95000 | yes |
| J1939 | 3.37 | 30 | 205000 | yes |
| Calibration recipe | Residual, % of cal. span | Units per running hour | One-time, \$ |   |
| 1T | 1.6 | 90 | 0 |   |
| 2T | 0.6 | 44 | 0 |   |
| 3T | 0.25 | 26 | 150000 |   |
| Minimum bridge span at calibrated full scale | 12 | mV/V | Electronics sheet |   |
| Maximum bridge span | 45 | mV/V | Electronics sheet |   |
| Reference pressure error | 0.05 | % of cal. span | Calibration sheet |   |
| Vent error (lag and splash) | 0.05 | psi | Common cost sheet |   |
| Barometric companion die, error | 0.15 | psi | Packages sheet |   |
| Barometric companion die, cost | 0.71 | \$ | Packages sheet |   |
| Chamber and operator rate | 74 | \$/running hour | Calibration sheet |   |
| Hours free for new parts | 1900 | h/year | Calibration sheet |   |
| Uptime on those hours | 0.85 |   | Calibration sheet |   |
| Glass pedestal and die attach | 0.31 | \$ | Common cost sheet |   |
| Circuit board, passives, solder | 0.88 | \$ | Common cost sheet |   |
| Port and housing, 1/4 NPT | 1.28 | \$ | Common cost sheet |   |
| Connector and overmold | 1.22 | \$ | Common cost sheet |   |

… (31 more rows in the original file)

**Sheet: Business\_case**

| Business case |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Fiscal years from 1 October. SOP 1 October 2027 = start of FY28. Forecast × win probability × price, under PG-07. |   |   |   |   |   |   |
| Weighted units shipped | FY28 | FY29 | FY30 | FY31 | FY32 | 5 years |
| Sandhill Trailer Company | 9800 | 21000 | 29400 | 30800 | 30800 | 121800 |
| Kestrel Undercarriage | 0 | 0 | 0 | 0 | 0 | 0 |
| Loadline Fleet Data | 8400 | 19200 | 27600 | 31200 | 33000 | 119400 |
| Remolques Cadereyta | 1500 | 4000 | 6000 | 6500 | 6500 | 24500 |
| Brazos Bend Aggregates + group | 0 | 0 | 0 | 0 | 0 | 0 |
| Halvorsen Brake Electronics | 0 | 0 | 0 | 0 | 0 | 0 |
| Tidewater Tank Trailers | 0 | 0 | 0 | 0 | 0 | 0 |
| Lone Prairie Flatbed | 0 | 0 | 0 | 0 | 0 | 0 |
| Coastal Bend Livestock Trailers | 240 | 480 | 480 | 480 | 480 | 2160 |
| Total | 19940 | 44680 | 63480 | 68980 | 70780 | 267860 |
| Net price, \$ (after warranty reserve) | FY28 | FY29 | FY30 | FY31 | FY32 |   |
| Sandhill Trailer Company | 18.912 | 18.5338 | 18.1631 | 17.7998 | 17.4438 |   |
| Kestrel Undercarriage | 18.912 | 18.5338 | 18.1631 | 17.7998 | 17.4438 |   |
| Loadline Fleet Data | 18.6165 | 18.2442 | 17.8793 | 17.5217 | 17.1713 |   |
| Remolques Cadereyta | 17.6807 | 17.3271 | 16.9806 | 16.641 | 16.3082 |   |
| Brazos Bend Aggregates + group | 33.49 | 32.8202 | 32.1638 | 31.5205 | 30.8901 |   |
| Halvorsen Brake Electronics | 7.486 | 7.3363 | 7.1896 | 7.0458 | 6.9048 |   |
| Tidewater Tank Trailers | 35.46 | 34.7508 | 34.0558 | 33.3747 | 32.7072 |   |
| Lone Prairie Flatbed | 18.2225 | 17.858 | 17.5009 | 17.1509 | 16.8079 |   |
| Coastal Bend Livestock Trailers | 20.685 | 20.2713 | 19.8659 | 19.4686 | 19.0792 |   |
| Contribution margin | FY28 | FY29 | FY30 | FY31 | FY32 | FY30 floor |
| Sandhill Trailer Company | 0.4213 | 0.4095 | 0.3974 | 0.3851 | 0.3726 | PASS |
| Kestrel Undercarriage  (not taken) | 0.4213 | 0.4095 | 0.3974 | 0.3851 | 0.3726 | – |
| Loadline Fleet Data | 0.4121 | 0.4001 | 0.3879 | 0.3754 | 0.3626 | PASS |
| Remolques Cadereyta | 0.381 | 0.3684 | 0.3555 | 0.3423 | 0.3289 | PASS |
| Brazos Bend Aggregates + group  (not taken) | 0.6732 | 0.6665 | 0.6597 | 0.6528 | 0.6457 | – |
| Halvorsen Brake Electronics  (not taken) | -0.462 | -0.4918 | -0.5223 | -0.5533 | -0.585 | – |
| Tidewater Tank Trailers  (not taken) | 0.6914 | 0.6851 | 0.6786 | 0.6721 | 0.6654 | – |
| Lone Prairie Flatbed  (not taken) | 0.3994 | 0.3872 | 0.3746 | 0.3619 | 0.3489 | – |
| Coastal Bend Livestock Trailers | 0.4709 | 0.4601 | 0.4491 | 0.4378 | 0.4264 | PASS |
| Money, \$ | FY28 | FY29 | FY30 | FY31 | FY32 | 5 years |
| Net revenue | 373202 | 818536 | 1,138,882.18 | 1,212,422.90 | 1,219,082.72 | 4,762,125.31 |
| Unit cost × units | 218229 | 488991 | 694744 | 754938 | 774638 | 2,931,540.95 |
| Contribution | 154972 | 329544 | 444138 | 457485 | 444445 | 1,830,584.36 |
| Cumulative contribution | 154972 | 484517 | 928655 | 1,386,139.39 | 1,830,584.36 |   |
| Less one-time spend | -660028 | -330483 | 113655 | 571139 | 1,015,584.36 |   |
| One-time spend, \$ | 815000 |   |   |   |   |   |
| Payback, months from SOP | 32.9292 |   |   |   |   |   |
| PG-07 limit, months | 36 | PASS |   |   |   |   |
| Highest unit cost that still pays back in 36 months, \$ | 11.8315 |   |   |   |   |   |
| Lowest of the taken programs' floors, \$ | 11.0374 | Unit cost above this drops a program below the 35 % floor |   |   |   |   |
| Calibration capacity, CAL-3 | FY28 | FY29 | FY30 | FY31 | FY32 |   |
| Units calibrated per year, good and bad | 71060 | 71060 | 71060 | 71060 | 71060 |   |
| Good units per year (after final yield) | 67507 | 67507 | 67507 | 67507 | 67507 |   |
| Units needed, weighted | 19940 | 44680 | 63480 | 68980 | 70780 |   |
| Units needed, full forecast | 31600 | 71200 | 101200 | 110200 | 113200 |   |
| Load on chamber, weighted | 0.2954 | 0.6619 | 0.9403 | 1.0218 | 1.0485 |   |
| Load on chamber, full forecast | 0.4681 | 1.0547 | 1.4991 | 1.6324 | 1.6769 |   |
| Chamber hours needed beyond those free, weighted | 0 | 0 | 0 | 41.4579 | 92.1193 |   |
| The \$2.40 for R-08, if it could be earned | FY28 | FY29 | FY30 | FY31 | FY32 | 5 years |
| Weighted net premium, \$ | 23167.2 | 48651.1 | 66749.3 | 68529.3 | 67158.7 | 274256 |
| Chart data | FY28 | FY29 | FY30 | FY31 | FY32 |   |
| Cumulative contribution | 154972 | 484517 | 928655 | 1,386,139.39 | 1,830,584.36 |   |
| One-time spend | 815000 | 815000 | 815000 | 815000 | 815000 |   |

(1 chart on this sheet)

**Sheet: Sensitivity**

| Sensitivity |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Multipliers act on the weighted volumes. 1.43 for Sandhill means the order is won (1 / 0.70). Change any yellow cell. Payback limit 36 months. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Sandhill × | Loadline × | Cadereyta × | Coastal × | Others taken × | Price × | Price fall, per year | Unit cost +\$ | Spend +\$ | FY28, \$ | FY29, \$ | FY30, \$ | FY31, \$ | FY32, \$ | Payback, months |
| Base case, as on Business\_case | 1 | 1 | 1 | 1 | 1 | 1 | 0.02 | 0 | 0 | 154972 | 329544 | 444138 | 457485 | 444445 | 32.9292 |
| Sandhill order won, Loadline won, others as weighted | 1.4286 | 1.6667 | 1 | 1 | 1 | 1 | 0.02 | 0 | 0 | 231401 | 491288 | 662698 | 684788 | 667232 | 25.6716 |
| the same, with the second chamber | 1.4286 | 1.6667 | 1 | 1 | 1 | 1 | 0.02 | 0 | 640000 | 231401 | 491288 | 662698 | 684788 | 667232 | 37.2199 |
| Sandhill won, Loadline lost, others as weighted | 1.4286 | 0 | 1 | 1 | 1 | 1 | 0.02 | 0 | 0 | 123990 | 257692 | 343689 | 342763 | 324749 | 39.1379 |
| Loadline won, Sandhill lost, others as weighted | 0 | 1.6667 | 1 | 1 | 1 | 1 | 0.02 | 0 | 0 | 119853 | 263604 | 359509 | 383145 | 381253 | 38.2561 |
| Everything taken is won: full forecast, with the second chamber | 1.4286 | 1.6667 | 2 | 2.5 | 1 | 1 | 0.02 | 0 | 640000 | 245012 | 523535 | 705339 | 727954 | 707954 | 35.6787 |
| Weighted forecast, with the second chamber | 1 | 1 | 1 | 1 | 1 | 1 | 0.02 | 0 | 640000 | 154972 | 329544 | 444138 | 457485 | 444445 | 49.8592 |
| Loadline forecast cut by 1.7, as retrofit plans usually are | 1 | 0.5882 | 1 | 1 | 1 | 1 | 0.02 | 0 | 0 | 128436 | 271832 | 365324 | 372985 | 359832 | 37.5896 |
| All volumes 15 % lower | 0.85 | 0.85 | 0.85 | 0.85 | 1 | 1 | 0.02 | 0 | 0 | 131726 | 280113 | 377517 | 388862 | 377778 | 36.7913 |
| Trailer builds 15 % lower (market brief low case), Loadline as forecast | 0.85 | 1 | 0.85 | 0.85 | 1 | 1 | 0.02 | 0 | 0 | 141393 | 301136 | 406228 | 419644 | 408602 | 35.0028 |
| All volumes 10 % lower | 0.9 | 0.9 | 0.9 | 0.9 | 1 | 1 | 0.02 | 0 | 0 | 139475 | 296590 | 399724 | 411736 | 400000 | 35.3759 |
| Cadereyta lost | 1 | 1 | 0 | 1 | 1 | 1 | 0.02 | 0 | 0 | 144868 | 304013 | 407920 | 420456 | 409580 | 34.7703 |
| Unit cost 50 cents higher | 1 | 1 | 1 | 1 | 1 | 1 | 0.02 | 0.5 | 0 | 145002 | 307204 | 412398 | 422995 | 409055 | 34.5566 |
| Prices fall 3 % a year, not 2 % | 1 | 1 | 1 | 1 | 1 | 1 | 0.03 | 0 | 0 | 154972 | 321192 | 421014 | 420747 | 395443 | 33.6577 |
| One-time spend 10 % over | 1 | 1 | 1 | 1 | 1 | 1 | 0.02 | 0 | 81500 | 154972 | 329544 | 444138 | 457485 | 444445 | 35.1312 |
| Peak load above 100 % means the units could not be calibrated on CAL-3 alone; the contribution shown assumes they are made. One chamber doubles capacity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Unit\_cost**

| Unit cost |   |   |   |
|---|---|---|---|
| (Materials + assembly labor + calibration) / final yield + freight. Flat for five years (PG-07). |   |   |   |
| Item | \$ each | Share | Basis |
| Die | 0.1703 | 0.0156 | See below |
| Package and media entry | 0.58 | 0.053 | Package chosen on Inputs |
| Electronics set | 1.71 | 0.1562 | Set chosen on Inputs |
| Glass pedestal and die attach | 0.31 | 0.0283 | Common cost |
| Circuit board, passives, solder | 0.88 | 0.0804 | Common cost |
| Port and housing, 1/4 NPT | 1.28 | 0.117 | Common cost |
| Connector and overmold | 1.22 | 0.1115 | Common cost |
| Vent membrane with cap | 0.34 | 0.0311 | Common cost |
| Seals | 0.22 | 0.0201 | Common cost |
| Label and pack | 0.18 | 0.0164 | Common cost |
| Materials | 6.8903 |   |   |
| Assembly labor | 1.54 | 0.1407 | 2.8 min |
| Calibration | 1.6818 | 0.1537 | Chamber rate / throughput of the recipe |
| Yield loss | 0.5322 | 0.0486 |   |
| Freight | 0.3 | 0.0274 |   |
| Unit cost | 10.9443 |   |   |
| Die cost | Value |   | Basis |
| Die pitch, mm | 1.4 |   |   |
| Gross die per wafer | 7854 |   | Area less edge loss, usable diameter |
| Good die per wafer | 6754 |   |   |
| Die cost, \$ | 0.1703 |   |   |
| Good die in one minimum order | 168850 |   | One release of 25 wafers |
| Cost of one minimum order, \$ | 28750 |   | Stock, not in one-time spend |
| One-time spend | \$ | Release | Basis |
| Masks and two engineering lots | 265000 | Now |   |
| Package product qualification | 60000 | Now |   |
| Electronics set and firmware | 95000 | Now |   |
| Cold stage (3T only) | 0 | Now |   |
| Port, housing and overmold tooling | 210000 | After gates |   |
| Design validation and PPAP | 185000 | After gates |   |
| Second calibration chamber | 0 | Not requested |   |
| One-time spend | 815000 |   |   |
| released now | 420000 |   |   |
| released when the gates pass | 395000 |   |   |

**Sheet: Error\_budget**

| Error budget |   |   |   |   |   |
|---|---|---|---|---|---|
| 95 % values, independent terms combined by root-sum-square (PG-07). Worst die = smallest, thickest membrane at +85 °C, where a fixed drift in µV/V is largest in psi. |   |   |   |   |   |
| Sensor term | Worst die, psi | Typical die, psi | Worst die, lb | Typical die, lb | Source |
| Calibration residual | 0.6 | 0.6 | 257.88 | 257.88 | Line: % of calibrated span |
| Reference pressure | 0.05 | 0.05 | 21.49 | 21.49 | Line: 0.05 % of calibrated span |
| Package: offset drift, life and thermal hysteresis | 0.7315 | 0.5574 | 314.381 | 239.576 | Line: µV/V, divided by span |
| Electronics drift | 0.2194 | 0.1672 | 94.3144 | 71.8727 | Line: µV/V, divided by span |
| Vent lag and splash | 0.05 | 0.05 | 21.49 | 21.49 | Line: 0.05 psi |
| Sensor total, root-sum-square | 0.9737 | 0.8389 | 418.517 | 360.538 | psi × mean slope of the five pilot trailers |
| Sensor total, % of calibrated full scale | 0.0097 | 0.0084 |   |   |   |
| Sensor total, % of 150 psig | 0.0065 | 0.0056 |   |   |   |
| System, trailer rolled |   |   | Worst die, lb | Typical die, lb | Source |
| Pilot, rolled, corrected: suspension, scale, set-up and the pilot's own transducer |   |   | 287.466 | 287.466 | Measured, Pilot\_results |
| Pilot transducer, ±0.25 % of 160 psia |   |   | 171.92 | 171.92 | Maker's certificate; taken as 95 % |
| Suspension, scale and set-up alone |   |   | 230.391 | 230.391 | Pilot result less its transducer (switch on Inputs) |
| TLS-1 sensor |   |   | 418.517 | 360.538 |   |
| System total, rolled |   |   | 477.741 | 427.864 |   |
| Required by R-07 |   |   | 510 | 510 |   |
| Result |   |   | PASS | PASS |   |
| Same, nothing taken off for the pilot transducer |   |   | 507.733 | 461.112 | The cautious reading; also inside 510 lb, only just |
| System total, % of 34,000 lb |   |   | 0.0141 | 0.0126 |   |
| System, trailer not rolled |   |   | Worst die, lb |   | Source |
| Pilot, not rolled, corrected |   |   | 807.202 |   | Measured; a perfect sensor would still show this |
| With TLS-1 sensor, nothing taken off |   |   | 909.248 |   | Basis of the ±1,000 lb provisional reading |
| R-08 as written: ±0.25 % of 150 psig | psi | lb |   |   |   |
| R-08 limit | 0.375 | 161.175 |   |   |   |
| Best sensor our line and foundry could build (Options, column H) | 0.5442 | 233.911 |   |   |   |
| Best achievable, % of 150 psig | 0.0036 |   |   |   |   |
| Three-temperature calibration residual alone, % of span | 0.0025 |   |   |   |   |

**Sheet: Membrane**

| Membrane sizing |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Hand calculation, fully clamped square plate: edge stress σ = 0.308·p·(a/h)²; bridge output = ½·π44·0.66·σ per volt. |   |   |   |   |   |   |   |   |   |
| Chosen design | Nominal | Smallest side, thickest | Largest side, thinnest | Unit |   |   |   |   |   |
| Finished membrane side, a | 480 | 460 | 500 | µm |   |   |   |   |   |
| Thickness, h | 30 | 31 | 29 | µm |   |   |   |   |   |
| a/h | 16 | 14.8387 | 17.2414 |   |   |   |   |   |   |
| Pressure face | cavity |   |   |   |   |   |   |   |   |
| Allowable edge stress at burst | 300 |   |   | MPa |   |   |   |   |   |
| Edge stress at 450 psi burst | 244.637 | 210.414 | 284.07 | MPa |   |   |   |   |   |
| Edge stress at 300 psi proof | 163.091 | 140.276 | 189.38 | MPa |   |   |   |   |   |
| Span at calibrated full scale, 25 °C | 17.94 | 15.4304 | 20.8318 | mV/V |   |   |   |   |   |
| Span at calibrated full scale, +85 °C | 15.8949 | 13.6713 | 18.457 | mV/V |   |   |   |   |   |
| Span at calibrated full scale, –40 °C | 20.1556 | 17.336 | 23.4046 | mV/V |   |   |   |   |   |
| Span at 150 psig, –40 °C | 30.2335 | 26.004 | 35.1069 | mV/V |   |   |   |   |   |
| Check | Value | Limit | Margin | Result |   |   |   |   |   |
| Burst stress, worst die | 284.07 | 300 | 0.0531 | PASS |   |   |   |   |   |
| Smallest span, worst die at +85 °C | 13.6713 | 12 | 0.1393 | PASS |   |   |   |   |   |
| Largest span, worst die at –40 °C | 23.4046 | 45 | 0.4799 | PASS |   |   |   |   |   |
| Die side | 1.32 |   |   | mm |   |   |   |   |   |
| Every membrane that could be drawn, for the pressure face and full scale chosen on Inputs. Stress is for the worst die at 450 psi, MPa; span is the worst die at +85 °C, mV/V. Green needs burst, 12 mV/V and 45 mV/V together. |   |   |   |   |   |   |   |   |   |
| Drawn side, µm | 15 µm: stress | 15 µm: min span | 20 µm: stress | 20 µm: min span | 25 µm: stress | 25 µm: min span | 30 µm: stress | 30 µm: min span | Passing thickness |
| 300 | 530.951 | 20.3973 | 288.272 | 11.8406 | 180.671 | 7.7244 | 123.741 | 5.4336 |   |
| 310 | 563.617 | 21.8283 | 306.008 | 12.6713 | 191.786 | 8.2663 | 131.354 | 5.8148 |   |
| 320 | 597.258 | 23.3078 | 324.273 | 13.5301 | 203.234 | 8.8266 | 139.195 | 6.2089 |   |
| 330 | 631.875 | 24.8358 | 343.068 | 14.4171 | 215.013 | 9.4053 | 147.262 | 6.616 |   |
| 340 | 667.467 | 26.4122 | 362.392 | 15.3323 | 227.124 | 10.0023 | 155.557 | 7.0359 |   |
| 350 | 704.034 | 28.0372 | 382.245 | 16.2756 | 239.567 | 10.6177 | 164.079 | 7.4688 |   |
| 360 | 741.575 | 29.7107 | 402.628 | 17.2471 | 252.342 | 11.2514 | 172.828 | 7.9146 |   |
| 370 | 780.092 | 31.4328 | 423.541 | 18.2467 | 265.448 | 11.9035 | 181.805 | 8.3733 |   |
| 380 | 819.585 | 33.2033 | 444.982 | 19.2745 | 278.887 | 12.574 | 191.009 | 8.845 | 25 |
| 390 | 860.052 | 35.0223 | 466.953 | 20.3304 | 292.657 | 13.2629 | 200.44 | 9.3296 | 25 |
| 400 | 901.494 | 36.8898 | 489.454 | 21.4145 | 306.759 | 13.9701 | 210.099 | 9.8271 |   |
| 410 | 943.912 | 38.8059 | 512.484 | 22.5268 | 321.192 | 14.6957 | 219.984 | 10.3375 |   |
| 420 | 987.305 | 40.7704 | 536.043 | 23.6672 | 335.958 | 15.4397 | 230.097 | 10.8608 |   |
| 430 | 1031.67 | 42.7835 | 560.132 | 24.8358 | 351.055 | 16.202 | 240.437 | 11.3971 |   |
| 440 | 1077.02 | 44.845 | 584.751 | 26.0325 | 366.484 | 16.9827 | 251.005 | 11.9462 |   |
| 450 | 1123.33 | 46.9551 | 609.898 | 27.2574 | 382.245 | 17.7818 | 261.799 | 12.5083 | 30 |
| 460 | 1170.63 | 49.1137 | 635.576 | 28.5104 | 398.338 | 18.5993 | 272.821 | 13.0834 | 30 |
| 470 | 1218.89 | 51.3208 | 661.782 | 29.7916 | 414.763 | 19.4351 | 284.07 | 13.6713 | 30 |
| 480 | 1268.14 | 53.5763 | 688.518 | 31.101 | 431.519 | 20.2893 | 295.547 | 14.2722 | 30 |
| 490 | 1318.36 | 55.8804 | 715.784 | 32.4385 | 448.607 | 21.1618 | 307.251 | 14.8859 |   |
| 500 | 1369.55 | 58.2331 | 743.578 | 33.8042 | 466.027 | 22.0528 | 319.182 | 15.5127 |   |
| 510 | 1421.72 | 60.6342 | 771.903 | 35.1981 | 483.779 | 22.962 | 331.34 | 16.1523 |   |
| 520 | 1474.86 | 63.0838 | 800.756 | 36.6201 | 501.863 | 23.8897 | 343.725 | 16.8048 |   |
| 530 | 1528.98 | 65.5819 | 830.139 | 38.0702 | 520.278 | 24.8358 | 356.338 | 17.4703 |   |
| 540 | 1584.08 | 68.1285 | 860.052 | 39.5485 | 539.026 | 25.8002 | 369.178 | 18.1487 |   |
| 550 | 1640.14 | 70.7237 | 890.494 | 41.055 | 558.105 | 26.7829 | 382.245 | 18.84 |   |
| 560 | 1697.19 | 73.3673 | 921.465 | 42.5897 | 577.516 | 27.7841 | 395.54 | 19.5443 |   |
| 570 | 1755.21 | 76.0595 | 952.966 | 44.1524 | 597.258 | 28.8036 | 409.062 | 20.2614 |   |
| 580 | 1814.2 | 78.8002 | 984.996 | 45.7434 | 617.333 | 29.8415 | 422.811 | 20.9915 |   |
| 590 | 1874.17 | 81.5893 | 1017.56 | 47.3625 | 637.739 | 30.8977 | 436.787 | 21.7345 |   |
| 600 | 1935.12 | 84.427 | 1050.65 | 49.0098 | 658.477 | 31.9724 | 450.99 | 22.4904 |   |
| 610 | 1997.04 | 87.3132 | 1084.26 | 50.6852 | 679.547 | 33.0654 | 465.421 | 23.2593 |   |

**Sheet: Options**

| Design alternatives |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Same formulas as the main sheets, one column per alternative. Column B follows Inputs. Each circuit-face membrane is the largest that clears burst, so each alternative is shown at its best. |   |   |   |   |   |   |   |   |   |   |   |
|   | Recommended | Concept A, August sketch | Concept A repaired: absolute + barometer | Fluorosilicone gel, circuit face | Dimethyl gel, circuit face | Calibrated 0–150 psig | Best accuracy we can build | Three-temperature calibration | J1939 output | SENT output | One-temperature calibration |
| Process | TG-150 | TA-150 | TA-150 | TG-150 | TG-150 | TG-150 | TG-150 | TG-150 | TG-150 | TG-150 | TG-150 |
| Package | C | A | B | B | A | C | D | C | C | C | C |
| Electronics | LIN | SENT | LIN | LIN | LIN | LIN | LIN | LIN | J1939 | SENT | LIN |
| Recipe | 2T | 1T | 2T | 2T | 2T | 2T | 3T | 3T | 2T | 2T | 1T |
| Calibrated span, psi | 100 | 165 | 115 | 100 | 100 | 150 | 150 | 100 | 100 | 100 | 100 |
| Drawn side, µm | 470 | 340 | 400 | 590 | 590 | 470 | 530 | 470 | 470 | 470 | 470 |
| Thickness, µm | 30 | 20 | 20 | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| Barometer die (1/0) | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Vented housing (1/0) | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Pressure face | cavity | circuit | circuit | circuit | circuit | cavity | circuit | cavity | cavity | cavity | cavity |
| Finished side, µm | 480 | 340 | 400 | 600 | 600 | 480 | 540 | 480 | 480 | 480 | 480 |
| Largest a/h | 17.2414 | 18.1579 | 21.3158 | 21.3793 | 21.3793 | 17.2414 | 19.3103 | 17.2414 | 17.2414 | 17.2414 | 17.2414 |
| Smallest a/h | 14.8387 | 15.9524 | 18.8095 | 18.7097 | 18.7097 | 14.8387 | 16.7742 | 14.8387 | 14.8387 | 14.8387 | 14.8387 |
| Burst stress, worst die, MPa | 284.07 | 315.074 | 434.195 | 436.787 | 436.787 | 284.07 | 356.338 | 284.07 | 284.07 | 284.07 | 284.07 |
| Allowable, MPa | 300 | 450 | 450 | 450 | 450 | 300 | 450 | 300 | 300 | 300 | 300 |
| Smallest span, mV/V | 13.6713 | 26.0707 | 25.2622 | 21.7345 | 21.7345 | 20.5069 | 26.2055 | 13.6713 | 13.6713 | 13.6713 | 13.6713 |
| Largest span, mV/V | 23.4046 | 42.8323 | 41.1393 | 35.9869 | 35.9869 | 35.1069 | 44.038 | 23.4046 | 23.4046 | 23.4046 | 23.4046 |
| Membrane | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| Calibration residual, psi | 0.6 | 2.64 | 0.69 | 0.6 | 0.6 | 0.9 | 0.375 | 0.25 | 0.6 | 0.6 | 1.6 |
| Reference and vent, psi | 0.0707 | 0.0825 | 0.0762 | 0.0707 | 0.0707 | 0.0901 | 0.0901 | 0.0707 | 0.0707 | 0.0707 | 0.0707 |
| Package drift, psi | 0.7315 | 0.5696 | 0.6828 | 0.6901 | 0.4141 | 0.7315 | 0.3434 | 0.7315 | 0.7315 | 0.7315 | 0.7315 |
| Electronics drift, psi | 0.2194 | 0.1899 | 0.1366 | 0.138 | 0.138 | 0.2194 | 0.1717 | 0.2194 | 0.2194 | 0.2194 | 0.2194 |
| Barometer, psi | 0 | 0 | 0.15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Sensor total, psi | 0.9737 | 2.7087 | 0.9946 | 0.9276 | 0.7453 | 1.1838 | 0.5442 | 0.8067 | 0.9737 | 0.9737 | 1.7743 |
| Sensor total, lb | 418.517 | 1164.19 | 427.5 | 398.662 | 320.344 | 508.784 | 233.911 | 346.699 | 418.517 | 418.517 | 762.6 |
| Error at 2,600 m if set up at Pharr, lb | 0 | 1692.86 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| System, rolled, at worst elevation, lb | 477.741 | 2879.62 | 485.63 | 460.447 | 394.589 | 558.517 | 328.32 | 416.269 | 477.741 | 477.741 | 796.642 |
| R-07 met (±510 lb) | yes | NO | yes | yes | yes | NO | yes | yes | yes | yes | NO |
| Die cost, \$ | 0.1703 | 0.0583 | 0.0652 | 0.2012 | 0.2012 | 0.1703 | 0.1854 | 0.1703 | 0.1703 | 0.1703 | 0.1703 |
| Unit cost, \$ | 10.9443 | 8.3952 | 11.4548 | 10.8505 | 10.5137 | 10.9443 | 17.6806 | 12.1699 | 12.6917 | 10.239 | 10.0395 |
| One-time spend, \$ | 815000 | 650000 | 715000 | 790000 | 775000 | 815000 | 1145000 | 965000 | 925000 | 765000 | 815000 |
| Cadereyta margin, FY30 | 0.3555 | 0.5056 | 0.3254 | 0.361 | 0.3808 | 0.3555 | -0.0412 | 0.2833 | 0.2526 | 0.397 | 0.4088 |
| Loadline margin, FY30 | 0.3879 | 0.5304 | 0.3593 | 0.3931 | 0.412 | 0.3879 | 0.0111 | 0.3193 | 0.2901 | 0.4273 | 0.4385 |
| Sandhill margin, FY30 | 0.3974 | 0.5378 | 0.3693 | 0.4026 | 0.4212 | 0.3974 | 0.0266 | 0.33 | 0.3012 | 0.4363 | 0.4473 |
| Payback, same programs, months | 32.9292 | 24.0151 | 31.679 | 31.983 | 30.6852 | 32.9292 | over 60 | 42.2212 | 43.8415 | 29.7657 | 30.5078 |
| Good units a year on CAL-3 | 67507 | 138082 | 67507 | 67507 | 67507 | 67507 | 39890.5 | 39890.5 | 67507 | 67507 | 138082 |
| Why it lost | Recommended. | Reads about 1,700 lb light on the plateau. One-temperature calibration is too coarse. No SENT input at Loadline. Oil swells the gel. | Elevation solved, but the barometer die takes Cadereyta below the floor, and the gel still wets the circuit. | Ties on accuracy, saves cents. Gel, bond wires and circuit sit in oil, water and methanol, with rapid dumps. Fallback if package C fails. | Same, and dimethyl silicone swells in compressor oil. Proven only in clean air. | Residual and reference scale with span: misses R-07. | Even this misses R-08 (0.375 psi), and it costs several times what the \$2.40 brings in. | Better accuracy we do not need. Every large program drops below the margin floor. | Same reading as LIN. Every large program drops below the margin floor. | No SENT receiver in the gateway, 15.2 m run on a link meant for short leads, no room for load maths. | Residual alone exceeds R-07. |
| Payback uses the recommended programs in every column, even where a customer could not use that output. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pilot\_results**

| Pilot results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All figures are live from Pilot\_data. "Corrected" replaces the fixed 14.70 psi by the standard air pressure at the scale's elevation. |   |   |   |   |   |   |
| Group | Weighings | Mean, lb | 95 % within ±, lb | Within 510 lb | Share | Largest, lb |
| As logged, all tickets | 192 | -732.319 | 1731.43 | 101 | 0.526 | 14757.5 |
| As logged, rolled, no suspension fault | 114 | -614.421 | 1727.24 | 66 | 0.5789 | 1863.93 |
| Corrected for air pressure, rolled and not rolled | 190 |   | 600 | 167 | 0.8789 | 946.29 |
| Corrected, rolled | 114 | -5.4301 | 287.466 | 114 | 1 | 510 |
| Corrected, not rolled | 76 |   | 807.202 | 53 | 0.6974 | 946.29 |
| Direction of the error before rolling |   |   |   |   |   |   |
| Corrected, not rolled | Weighings | Mean, lb | Std. dev., lb |   |   |   |
| After loading: trailer reads light | 53 | -394.75 | 203.538 |   |   |   |
| After part unload: trailer reads heavy | 23 | 412.729 | 222.615 |   |   |   |
| Is it temperature or elevation? |   |   |   |   |   |   |
| Correlation, error with ambient temperature | 0.6339 | Vernon's 0.6 |   |   |   |   |
| Correlation, error with elevation | -0.8842 | Stronger |   |   |   |   |
| Correlation, temperature with elevation | -0.7006 | Cool mornings are on the plateau |   |   |   |   |
| Temperature, elevation held constant (partial correlation) | 0.0434 | Nothing left for temperature |   |   |   |   |
| Elevation, temperature held constant (partial correlation) | -0.7974 | Elevation stands on its own |   |   |   |   |
| Texas scales only, error with temperature | 0.1435 | 19 to 46 °C, 35 to 205 m elevation |   |   |   |   |
| Measured lb of error per psi of outside air, rolled | 439.971 | Slope of the rolled readings |   |   |   |   |
| Expected from the trailers' own slope, lb/psi | 429.8 | The two agree |   |   |   |   |
| Outside air at Lerma, 2,575 m, psi | 10.7301 | Standard atmosphere |   |   |   |   |
| Error the fixed 14.70 causes there, lb | -1678.36 | Predicted, after set-up at Pharr |   |   |   |   |
| By scale |   |   |   |   |   |   |
| Scale | Elevation, m | Weighings | Mean error as logged, lb | Mean error corrected, lb | Predicted from elevation, lb |   |
| S01  Certified truck scale, Pharr, TX | 35 | 18 | 64.4444 | 64.4444 | 0 |   |
| S02  Certified truck scale, Laredo, TX | 134 | 13 | -82.3077 | -8.9928 | -73.5387 |   |
| S03  Certified truck scale, San Antonio, TX | 205 | 10 | -200 | -74.2509 | -125.849 |   |
| S04  Certified truck scale, Wilmer, TX | 143 | 16 | -38.75 | 41.5804 | -80.1893 |   |
| S05  Báscula pública, Apodaca, NL | 405 | 10 | -306.435 | -34.5095 | -271.288 |   |
| S06  Báscula pública, Ramos Arizpe, COAH | 1390 | 10 | -1018.75 | -71.6725 | -947.631 |   |
| S07  Báscula pública, San Luis Potosí, SLP | 1864 | 8 | -1248.89 | 2.7729 | -1250.39 |   |
| S08  Báscula pública, El Marqués, QRO | 1905 | 8 | -1313.28 | -32.9072 | -1275.92 |   |
| S09  Báscula pública, Cuautitlán Izcalli, MEX | 2252 | 9 | -1540.05 | -51.5335 | -1487.75 |   |
| S10  Báscula pública, Lerma, MEX | 2575 | 12 | -1658.69 | 15.1498 | -1678.36 |   |
| Rolled weighings without a suspension fault. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Pilot\_data**

| Pilot data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A–N are Sandhill's log, unchanged. Columns O onward are calculated. Column S marks the two tickets with a suspension fault (from the remarks); set it to 0 to put them back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Date | Time | Trailer | Scale | Event | Rolled | Ambient °C | Reported, psig | Indicated, lb | Scale tandem | Unit | Ticket | Remarks | Scale, lb | Elevation, m |
| 1 | 2026-03-09 | 08:05 | SHT-P2 | S04 | After loading | N | 22 | 67.89 | 32540 | 32780 | lb | 04-60597 |   | 32780 | 143 |
| 2 | 2026-03-09 | 08:35 | SHT-P2 | S04 | After loading | Y | 33 | 67.94 | 32560 | 32780 | lb | 04-14128 |   | 32780 | 143 |
| 3 | 2026-03-09 | 09:22 | SHT-P1 | S01 | After loading | N | 27 | 72.92 | 34960 | 35200 | lb | 01-42228 |   | 35200 | 35 |
| 4 | 2026-03-09 | 09:47 | SHT-P1 | S01 | After loading | Y | 25 | 73.8 | 35340 | 35200 | lb | 01-21931 |   | 35200 | 35 |
| 5 | 2026-03-09 | 14:21 | SHT-P2 | S03 | In transit | Y | 22 | 68.13 | 32650 | 32740 | lb | 03-82577 |   | 32740 | 205 |
| 6 | 2026-03-09 | 16:12 | SHT-P1 | S05 | After loading | N | 41 | 73.88 | 35380 | 16330 | kg | 05-16259 |   | 36001.5 | 405 |
| 7 | 2026-03-10 | 08:56 | SHT-P2 | S02 | In transit | Y | 32 | 67.25 | 32270 | 32680 | lb | 02-88169 |   | 32680 | 134 |
| 8 | 2026-03-10 | 09:09 | SHT-P1 | S06 | In transit | Y | 26 | 73.2 | 35080 | 16300 | kg | 06-80927 |   | 35935.3 | 1390 |
| 9 | 2026-03-10 | 09:11 | SHT-P2 | S02 | After loading | N | 27 | 71.72 | 34180 | 34420 | lb | 02-97233 |   | 34420 | 134 |
| 10 | 2026-03-10 | 13:03 | SHT-P2 | S01 | In transit | Y | 36 | 73.42 | 34910 | 34400 | lb | 01-59584 |   | 34400 | 35 |
| 11 | 2026-03-10 | 15:02 | SHT-P1 | S09 | In transit | Y | 13 | 72.02 | 34580 | 16270 | kg | 09-49512 |   | 35869.2 | 2252 |
| 12 | 2026-03-10 | 15:17 | SHT-P1 | S09 | After part unload | N | 27 | 45.88 | 23320 | 10990 | kg | 09-85437 |   | 24228.8 | 2252 |
| 13 | 2026-03-18 | 07:54 | SHT-P3 | S01 | After loading | N | 36 | 62.6 | 30680 | 30960 | lb | 01-44352 |   | 30960 | 35 |
| 14 | 2026-03-18 | 08:44 | SHT-P4 | S01 | After loading | N | 35 | 73.56 | 34680 | 34720 | lb | 01-21549 |   | 34720 | 35 |
| 15 | 2026-03-18 | 18:44 | SHT-P4 | S06 | In transit | Y | 33 | 71.49 | 33800 | 15740 | kg | 06-26763 |   | 34700.8 | 1390 |
| 16 | 2026-03-19 | 08:30 | SHT-P3 | S03 | In transit | Y | 28 | 62.24 | 30530 | 30900 | lb | 03-29794 |   | 30900 | 205 |
| 17 | 2026-03-19 | 08:36 | SHT-P4 | S09 | In transit | Y | 16 | 69.34 | 32900 | 15700 | kg | 09-45713 |   | 34612.6 | 2252 |
| 18 | 2026-03-19 | 09:00 | SHT-P3 | S03 | After loading | N | 34 | 66.48 | 32370 | 33160 | lb | 03-41368 |   | 33160 | 205 |
| 19 | 2026-03-19 | 14:07 | SHT-P3 | S04 | In transit | Y | 35 | 67.63 | 32870 | 33140 | lb | 04-97079 | raining | 33140 | 143 |
| 20 | 2026-03-19 | 14:32 | SHT-P3 | S04 | After part unload | N | 36 | 40.43 | 21040 | 20880 | lb | 04-28311 |   | 20880 | 143 |
| 21 | 2026-03-22 | 07:01 | SHT-P5 | S01 | After loading | N | 25 | 63.85 | 31160 | 31680 | lb | 01-15582 |   | 31680 | 35 |
| 22 | 2026-03-22 | 07:28 | SHT-P5 | S01 | After loading | Y | 41 | 65.78 | 32000 | 31680 | lb | 01-51858 |   | 31680 | 35 |
| 23 | 2026-03-22 | 07:33 | SHT-P1 | S01 | After loading | N | 40 | 62.15 | 30320 | 30920 | lb | 01-56160 |   | 30920 | 35 |
| 24 | 2026-03-22 | 07:54 | SHT-P1 | S01 | After loading | Y | 27 | 63.38 | 30850 | 30920 | lb | 01-44315 |   | 30920 | 35 |
| 25 | 2026-03-22 | 11:34 | SHT-P5 | S05 | In transit | Y | 29 | 64.14 | 31290 | 14340 | kg | 05-81029 |   | 31614.3 | 405 |
| 26 | 2026-03-22 | 12:30 | SHT-P1 | S02 | In transit | Y | 42 | 63.85 | 31060 | 30840 | lb | 02-58276 |   | 30840 | 134 |
| 27 | 2026-03-22 | 18:45 | SHT-P1 | S03 | In transit | Y | 44 | 62.41 | 30440 | 30800 | lb | 03-31606 |   | 30800 | 205 |
| 28 | 2026-03-22 | 19:00 | SHT-P1 | S03 | After loading | N | 37 | 67.26 | 32530 | 32720 | lb | 03-80308 |   | 32720 | 205 |
| 29 | 2026-03-23 | 08:06 | SHT-P5 | S08 | In transit | Y | 25 | 62.05 | 30380 | 14320 | kg | 08-94277 |   | 31570.2 | 1905 |
| 30 | 2026-03-23 | 08:24 | SHT-P1 | S04 | In transit | Y | 26 | 67.93 | 32810 | 32720 | lb | 04-80082 |   | 32720 | 143 |
| 31 | 2026-03-23 | 08:38 | SHT-P5 | S08 | After part unload | N | 16 | 47.88 | 24250 | 11340 | kg | 08-26894 |   | 25000.4 | 1905 |
| 32 | 2026-03-23 | 08:52 | SHT-P1 | S04 | After part unload | N | 29 | 65.99 | 31980 | 31420 | lb | 04-80179 |   | 31420 | 143 |
| 33 | 2026-03-23 | 09:23 | SHT-P1 | S04 | After part unload | Y | 30 | 64 | 31120 | 31420 | lb | 04-12221 |   | 31420 | 143 |
| 34 | 2026-03-31 | 08:01 | SHT-P2 | S02 | After loading | N | 32 | 68.45 | 32780 | 33400 | lb | 02-71716 |   | 33400 | 134 |
| 35 | 2026-03-31 | 09:34 | SHT-P3 | S02 | After loading | N | 32 | 61.38 | 30150 | 30520 | lb | 02-73832 |   | 30520 | 134 |
| 36 | 2026-03-31 | 09:55 | SHT-P3 | S02 | After loading | Y | 24 | 62.07 | 30450 | 30520 | lb | 02-74629 |   | 30520 | 134 |
| 37 | 2026-03-31 | 11:37 | SHT-P2 | S05 | In transit | Y | 36 | 68.83 | 32950 | 15110 | kg | 05-66977 |   | 33311.8 | 405 |
| 38 | 2026-03-31 | 15:07 | SHT-P3 | S05 | In transit | Y | 40 | 61.43 | 30170 | 13830 | kg | 05-47677 |   | 30489.9 | 405 |
| 39 | 2026-03-31 | 15:26 | SHT-P3 | S05 | After loading | N | 39 | 66.3 | 32290 | 14910 | kg | 05-65728 |   | 32870.9 | 405 |
| 40 | 2026-04-01 | 07:31 | SHT-P2 | S07 | In transit | Y | 19 | 66.41 | 31910 | 15080 | kg | 07-64471 |   | 33245.7 | 1864 |
| 41 | 2026-04-01 | 08:00 | SHT-P3 | S06 | In transit | Y | 26 | 64.84 | 31660 | 14880 | kg | 06-33699 |   | 32804.8 | 1390 |
| 42 | 2026-04-01 | 12:06 | SHT-P2 | S09 | In transit | Y | 22 | 66.24 | 31840 | 15060 | kg | 09-83914 |   | 33201.6 | 2252 |
| 43 | 2026-04-01 | 13:58 | SHT-P3 | S07 | In transit | Y | 18 | 64.45 | 31490 | 14860 | kg | 07-28582 |   | 32760.7 | 1864 |
| 44 | 2026-04-01 | 17:10 | SHT-P2 | S10 | In transit | Y | 21 | 65.07 | 31340 | 15020 | kg | 10-96373 |   | 33113.4 | 2575 |
| 45 | 2026-04-01 | 17:35 | SHT-P2 | S10 | After part unload | N | 18 | 45.58 | 23000 | 11100 | kg | 10-65302 |   | 24471.3 | 2575 |
| 46 | 2026-04-02 | 09:30 | SHT-P3 | S09 | In transit | Y | 12 | 63.68 | 31150 | 14830 | kg | 09-17207 |   | 32694.6 | 2252 |
| 47 | 2026-04-02 | 12:54 | SHT-P3 | S10 | In transit | Y | 17 | 63.28 | 30980 | 14800 | kg | 10-81380 |   | 32628.4 | 2575 |
| 48 | 2026-04-02 | 13:21 | SHT-P3 | S10 | After part unload | N | 13 | 35.89 | 19060 | 9240 | kg | 10-30420 |   | 20370.7 | 2575 |
| 49 | 2026-04-05 | 07:08 | SHT-P5 | S02 | After loading | N | 32 | 62.32 | 30500 | 30920 | lb | 02-23765 |   | 30920 | 134 |
| 50 | 2026-04-05 | 08:07 | SHT-P4 | S02 | After loading | N | 26 | 64.84 | 30990 | 31640 | lb | 02-62462 |   | 31640 | 134 |
| 51 | 2026-04-05 | 08:36 | SHT-P4 | S02 | After loading | Y | 35 | 65.97 | 31470 | 31640 | lb | 02-75636 |   | 31640 | 134 |
| 52 | 2026-04-05 | 10:40 | SHT-P5 | S05 | In transit | Y | 29 | 63.18 | 30870 | 14010 | kg | 05-83474 |   | 30886.8 | 405 |
| 53 | 2026-04-05 | 16:39 | SHT-P4 | S06 | In transit | Y | 29 | 64.13 | 30700 | 14320 | kg | 06-33593 |   | 31570.2 | 1390 |
| 54 | 2026-04-05 | 16:44 | SHT-P5 | S06 | In transit | Y | 29 | 60.63 | 29770 | 13980 | kg | 06-58907 |   | 30820.6 | 1390 |
| 55 | 2026-04-05 | 17:05 | SHT-P4 | S06 | After loading | N | 33 | 64.59 | 30890 | 14620 | kg | 06-30637 |   | 32231.6 | 1390 |
| 56 | 2026-04-06 | 07:31 | SHT-P5 | S07 | In transit | Y | 25 | 60.12 | 29550 | 13980 | kg | 07-86004 |   | 30820.6 | 1864 |
| 57 | 2026-04-06 | 12:47 | SHT-P5 | S09 | In transit | Y | 11 | 58.86 | 29000 | 13950 | kg | 09-24334 |   | 30754.5 | 2252 |

… (135 more rows and more columns in the original file)

**Sheet: Pilot\_ref**

| Pilot scales and trailers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Copied from Sandhill's log. Elevation is the item nobody had plotted. |   |   |   |   |   |   |   |
| Scale | Description | Lat | Long | Elevation, m | Unit | Increment |   |
| S01 | Certified truck scale, Pharr, TX | 26.18 | -98.19 | 35 | lb | 20 |   |
| S02 | Certified truck scale, Laredo, TX | 27.56 | -99.5 | 134 | lb | 20 |   |
| S03 | Certified truck scale, San Antonio, TX | 29.38 | -98.4 | 205 | lb | 20 |   |
| S04 | Certified truck scale, Wilmer, TX | 32.6 | -96.68 | 143 | lb | 20 |   |
| S05 | Báscula pública, Apodaca, NL | 25.78 | -100.19 | 405 | kg | 10 |   |
| S06 | Báscula pública, Ramos Arizpe, COAH | 25.56 | -100.95 | 1390 | kg | 20 |   |
| S07 | Báscula pública, San Luis Potosí, SLP | 22.1 | -100.93 | 1864 | kg | 20 |   |
| S08 | Báscula pública, El Marqués, QRO | 20.58 | -100.28 | 1905 | kg | 20 |   |
| S09 | Báscula pública, Cuautitlán Izcalli, MEX | 19.65 | -99.22 | 2252 | kg | 10 |   |
| S10 | Báscula pública, Lerma, MEX | 19.29 | -99.51 | 2575 | kg | 20 |   |
| Trailer | Type | VIN (masked) | Model year | Slope, lb/psi | Zero, lb | Commissioned | Suspension |
| SHT-P1 | 53 ft dry van | 1S13-…-0417 | 2025 | 430.8 | 3550 | 2026-03-02 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P2 | 53 ft dry van | 1S13-…-0422 | 2025 | 427.8 | 3500 | 2026-03-03 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P3 | 53 ft reefer | 1S14-…-0098 | 2024 | 435 | 3452 | 2026-03-04 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P4 | 53 ft reefer | 1S14-…-0103 | 2024 | 422.3 | 3613 | 2026-03-05 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| SHT-P5 | 48 ft dry van | 1S12-…-0551 | 2025 | 433.1 | 3511 | 2026-03-06 | Arroyo Norte AR-230 slider, 2 × 17k axles |
| Mean |   |   |   | 429.8 | 3525.2 |   |   |
| Air at Pharr | 14.6351 | psi, standard atmosphere at 35 m. Trailers were set up here, so this is the pressure built into their zeros. |   |   |   |   |   |
