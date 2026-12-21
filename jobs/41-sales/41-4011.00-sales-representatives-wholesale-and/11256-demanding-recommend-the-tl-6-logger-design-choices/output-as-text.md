# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TL-6\_requirements\_memo.docx

[Open the file](output/TL-6_requirements_memo.docx) · Word document, 45 KB

**To** Andre Hussain and the TL-6 design team

**Copy** Carol Cunningham, VP Sales

**From** \[your name\], Technical Sales, Missouri and Illinois

**Date** June 15, 2026, for the freeze review on Thursday, June 18

**With** TL-6_requirements_workbook.xlsx

#### 1. Recommendation

Andre, please freeze this set: **A3, B1, C1, D3, E2, F3, G1, H2, I2, J1**. It comes to **\$360 and 2,320 hours**, against your \$365 and 2,400. It meets the needs of nine accounts that expect to buy **771 units** in the first 24 months. The lean set meets the needs of two of them, 156 units. I ran all 7,776 valid combinations, and no other set inside both limits serves as many.

| **Set**                                      | **Codes**                     | **Cost** | **Hours** | **Units** | **Fits?** |
|----------------------------------------------|-------------------------------|----------|-----------|-----------|-----------|
| **Recommended**                              | A3 B1 C1 D3 E2 F3 G1 H2 I2 J1 | \$360    | 2,320     | **771**   | Yes       |
| Your lean                                    | A2 B2 C2 D2 E1 F1 G2 H1 I1 J1 | \$338    | 880       | 156       | Yes       |
| Runner-up: TL-5 style head, adds web service | A3 B2 C1 D3 E2 F3 G1 H2 I2 J3 | \$357    | 2,230     | 721       | Yes       |
| Mine with the two-cell head                  | A3 B2 C2 D3 E2 F3 G1 H2 I2 J1 | \$373    | 2,080     | 661       | No        |
| Mine with the display                        | A3 B1 C1 D3 E2 F3 G3 H2 I2 J1 | \$377    | 2,560     | 389       | No        |

Kai told you the weather station correction and the two-battery head worked for us. Having gone through the whole file, I disagree on both; section 4 says why. I would like four decisions on Thursday:

1.  **Freeze the set above.** If your hours for the slim tube grow before Thursday, freeze the runner-up instead. It gives up Corbin Hale (110) and gains Fenmore (60). Once the housing goes to tooling there is no going back.

2.  **Put the Bluetooth radio on the board now, without the app.** It adds \$4 and 40 hours (\$364 and 2,360) and keeps Wexley (40) possible after the board is frozen. The 771 does not depend on it, so leave it out if you need that last \$4.

3.  **Ask Carol for 100 more hours for J3**, the web service (140 if the radio goes in too). It opens Fenmore’s 60 units at no unit cost. It is portal work, so it does not hold up the drawings.

4.  **Choose a cable jacket and seals that can be certified for drinking water later** (section 6). That could open another 95 units.

#### 2. How many units there really are

The register shows 1,573. The real figure is **1,102**. Tri-Rivers is in there three times (the district and two bidders) and so is Fenmore. Marlow signed with a competitor in April. Landry-Voss’s 40 for stock are mostly Corbin Hale, already counted, and four entries are under your 10-unit line. Going the other way, Goose Creek’s board approved 85 structures, not 40, and Tri-Rivers is 152 with spares. Of the 1,102, 48 need satellite or a flow meter, which no TL-6 can be.

The 771: Tri-Rivers 152, Castor-Little River 120, Corbin Hale 110, Halloran & Pike 90, Goose Creek 85, Ridgeline 75, North Slough 55, Prairie Union 48, Dolan 36.

#### 3. The ten choices

“Units” are those in the 771 that your lean option would shut out. Two rows differ: C1 shows the accounts that set the battery test, and J1 shows everyone who relies on it.

| **Choice**                 | **Who, and what they are trying to do**                                                                                                                    | **Requirement you can test**                                                                                                                                                                                             | **Units** | **Your lean**                                     |
|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|---------------------------------------------------|
| **A3** Air die in the head | Corbin Hale, Ridgeline and Prairie Union file level records that regulators or engineers check. Sewer and levee crews need the unit to know its own level. | On the 30 ft range, total error within 0.05 ft, all sources, 35 to 85°F, with air pressure anywhere from 960 to 1,040 hPa. Within 0.10 ft after 24 h with the head under water, no visit.                                | 615       | **Differ.** A2 cannot hold 0.05 ft and blocks H2  |
| **B1** Slim tube           | Corbin Hale monitors 2 in. wells, about half of them flush with a parking lot.                                                                             | Whole unit, antenna included, passes a 2 in. Sch 80 pipe (1.94 in. bore) and closes under a locking plug with 4 in. of clearance.                                                                                        | 110       | **Differ.** B2 cannot go in                       |
| **C1** One cell            | Tri-Rivers cannot close a lane every few months. Goose Creek opens each structure once a year.                                                             | At least 24 months on one cell at 50°F to 3.1 V: 5 min samples, 4 uploads a day at 3.0 mAh each, 52 events a year with a text at start and end. Pack swapped at the surface by one person in 10 min, electronics closed. | 237       | **Differ.** Two cells are not needed and force B2 |
| **D3** Division 1          | Tri-Rivers, Goose Creek, Halloran & Pike (sewers) and Ridgeline (leachate risers) may only hang rated gear.                                                | Listed by a recognized lab for Class I Division 1, Groups C and D: every part in the structure, including battery pack and lid antenna.                                                                                  | 402       | **Differ.** D2 wins nobody                        |
| **E2** NEMA 6P             | Tri-Rivers, Goose Creek, Halloran & Pike, North Slough: the record of a flood matters most during the flood.                                               | NEMA 6P, plus 5 days under 10 ft of water. Logs throughout and reports within 1 h of draining.                                                                                                                           | 382       | **Differ.** 4X heads drown                        |
| **F3** Titanium option     | Ridgeline’s leachate and Prairie Union’s ash pond wells eat 316L.                                                                                          | Titanium body, diaphragm and weld. Zero shift within 0.05 ft after 12 months at chloride 3,800 mg/L, and at pH 5.5 with chloride 1,900 mg/L.                                                                             | 123       | **Differ.** Two accounts need it                  |
| **G1** LED only            | Nobody in the 771 needs a local reading.                                                                                                                   | As TL-5: logging, connected, fault. If the radio goes in: level on a phone with no cell service, within 0.25 ft.                                                                                                         | 0         | **Differ.** Radio now, app later                  |
| **H2** Event driven        | Tri-Rivers, Goose Creek and North Slough must act while water is rising.                                                                                   | Text received within 15 min of crossing the set point, with 5 min samples and signal of −117 dBm under an iron cover. Failed connections retry. Second text when the level drops back.                                   | 292       | **Differ.** Hourly is too late                    |
| **I2** Two ranges          | The 615 above need the 30 ft range. Castor’s wells (160 ft) and Dolan’s pits (180 ft) need the 200 ft.                                                     | 30 ft range: as A3. 200 ft range: within 0.5 ft at 160 ft and within 1 ft at 180 ft.                                                                                                                                     | 615       | **Differ.** One range uses up the error allowance |
| **J1** Our portal          | Texts and the portal are enough for all nine.                                                                                                              | Text and email alarms, 10 users per account, CSV download.                                                                                                                                                               | 771       | Agree                                             |

The 960 to 1,040 hPa range, the 5 day soak at 10 ft, the 1 h after draining and the 12 month titanium period are my numbers. The rest come from customers, the Tri-Rivers spec (SP-14) or its trial.

#### 4. Why I would move off the lean set

**Air pressure.** MOIST is coded before the unit is opened. By bench finding, the 63 returns are 31 vent tube problems, 26 flooded heads and 6 damaged cables or glands. Dropping the tube fixes the 31. The weather station then brings its own problem: the portal does the subtracting, so the unit never knows its true level. Normal weather moves the raw reading by about a foot, so it cannot check its own alarm limits. H2 could not be added later in firmware either, because the air reading would not be there.

**Battery and housing.** Life depends on signal and the number of uploads more than on the number of cells. Tri-Rivers’ trial units used 3.0 mAh per upload under a standard cover. Terry’s bench figure is 0.86. I put that into his model with 13,300 mAh per cell, his usable figure at 50°F, in place of the 19,000 on the label.

| **At Tri-Rivers, 5 min samples**                                                                   | **Cells** | **Life**      |
|----------------------------------------------------------------------------------------------------|-----------|---------------|
| Lean: uploads every hour, bench signal and label capacity (Terry’s figure)                         | 2         | 4.4 years     |
| Lean: uploads every hour, measured under a standard cover                                          | 2         | 11 months     |
| **Recommended: 4 uploads a day, plus a text when an event starts and ends**                        | **1**     | **26 months** |
| Same, but sampling every minute and uploading every 15 min during events (Terry’s example setting) | 1         | 18 months     |

The contract asks for 24 months, so one cell passes if the default event setting is texts only. Our 14 “no fault found” flat packs, all from sewers, wet wells and culverts, died at 5 to 7 months. The same model gives 6 months for one cell on hourly uploads, though the log does not say how those units were set.

With one cell enough, the slim tube is open to us. Corbin Hale will replace every unit they own if the whole thing goes down the well. We have lost three quotes (53 units) to a thinner logger, one of them at a price 15% above ours.

**Reporting.** Hourly can be an hour late. Tri-Rivers needs the text in 15 minutes, Goose Creek in 15 to 20, and North Slough’s river can rise 3 ft between check-ins. H2 is also what saves the battery: the unit can upload 4 times a day instead of 24 and still call at once.

**Hazardous rating.** It takes 900 hours, and 402 of the 771 units depend on it. Division 2 would win nobody. The sites are not open air: they are closed manholes, leachate risers and, at Fenmore, wet wells below grade with no fans. We lost six quotes (87 units) for want of a rating, and at least three of those buyers named Division 1.

**Enclosure.** Heads hang near the top, and that is where the water gets to. Tri-Rivers drowned three of eight in April. North Slough lost five in one flood.

**Titanium.** Prairie Union never asked for it. They asked us to fix the drift. All nine of their returns have a pitted 316L diaphragm, and swapping the board changed nothing. They will try us once more.

**Range.** At 200 ft full scale the cell alone can be 0.10 ft out. That is the whole Tri-Rivers allowance, which covers all errors combined. The 30 ft cell with A3 is 0.032 ft at worst.

#### 5. What we give up, and who we lose

We give up the display, store-bought D cells, a wired output and any reading on site. That leaves out 331 of the 1,102 units:

| **Account**             | **Units** | **What would get them back**                                              | **My view**                                       |
|-------------------------|-----------|---------------------------------------------------------------------------|---------------------------------------------------|
| Heartland Rural Water   | 95        | Drinking water certification. Cost and time not known                     | Keep it open (section 6)                          |
| Four-State Groundwater  | 64        | J2 (SDI-12): \$371 and 2,540 h, over by \$6 and 140 h                     | Let go. Nothing else can give way to fit it       |
| City of Fenmore         | 60        | J3: \$360 and 2,500 h, over by 100 h                                      | **Ask for the hours**                             |
| City of Wexley          | 40        | G2: \$364 and 2,640 h, over by 240 h                                      | **Radio now**, 280 h of app after the pilot build |
| City of Harlan Mills    | 30        | A flow meter. Level alone cannot bill by the gallon on pipes that back up | Decline                                           |
| Vandiver Crop Nutrients | 24        | A plain wired 4-20 mA sensor for less than a TL-5                         | Resell someone else’s                             |
| Black Fork Trust        | 18        | A satellite modem, so a different board                                   | Decline                                           |

J3 and the full G2 together come to \$364, 2,820 hours and 871 units. Fenmore is decided on November 12 and starts in February, a month before TL-6 ships, so he will need a firm date as well as the web service.

#### 6. What customers need that is not in the packet

- **Drinking water certification (NSF/ANSI/CAN 61).** Heartland wants the sensor hanging in finished water. He has not raised certification; I am inferring it, partly because another water district refused to put a TL-5 in its tank in 2024. The jacket, seals and potting get fixed on Thursday.

- **A rule for when the A3 air patch is under water.** It would read water as air. The unit should hold its last good air reading for alarms, and the portal should correct the record afterward. North Slough’s heads were under for four days; weather alone could move a held reading by half a foot in that time.

- **An alarm that goes out before the head goes under.** The antenna will not transmit from under water, so the set point has to be below the head, with time for a retry.

- **Water temperature correction.** At 26 ft, water at 85°F reads about 0.1 ft lower than cold water. That is the whole Tri-Rivers allowance.

#### 7. Carol’s four points

- **Display.** It was the top request in Samir’s survey, from 31 people who bought 44 units between them last year. It costs \$17 and 240 hours, which breaks both limits, and its window is not rated to go under water. That would lose four accounts and 382 units. Marlow’s winner had the hazardous rating as well as a display. For the owners: “A screen would please the counter trade and cost us the sewers and the levee.”

- **Battery headline.** Please do not print four years. It assumes bench signal and label capacity, and Tri-Rivers requires bidders to show their work. Once Terry confirms it on TL-6 hardware, I would say: “Two years under a manhole cover, texting you within 15 minutes, on one battery.” In open air with good signal the same unit should get close to five.

- **1,500 units.** The number to quote is 1,102 real, 771 served by this set.

- **Price.** At \$360 the list price does not have to move, which is all Castor-Little River asked for. Titanium (about \$46) is charged only on orders that need it. Eleven lost quotes are coded PRICE, but in four of them (62 of 146 units) the buyer paid more elsewhere.

#### 8. Where I am not sure

- **Tri-Rivers timing.** Bids are due August 13 and TL-6 ships in March 2027. We will not have a listing certificate at bid. Without their 152 units this set is still the best one, at 619. Please bring a date for the lab listing.

- **Battery margin is about 10%.** It rests on five manholes on one trunk and TL-5 modems. An average above 3.4 mAh per upload fails; such sites need one of the 20 cover antennas the district allows. The air die’s own draw is not in the model. Terry should rerun it.

- **Weather station error is my estimate.** A 0.05 ft limit on the 30 ft range leaves room for only 1 hPa. I expect a station 20 miles off to miss that in a front or a storm, but nobody has measured it.

- **Division 1 at Goose Creek and Fenmore is my reading** of an insurer’s “explosion proof” and a site description. Goose Creek’s insurer must accept intrinsically safe. Without Goose Creek the set is still the best, at 686.

- **Two accounts could change the answer.** Without Corbin Hale (110) the runner-up is better, 721 to 661. Without Ridgeline (75), dropping titanium for J3 is slightly better, 708 to 696. Both accounts look firm: Corbin Hale has given a number and Ridgeline has budget.

- **North Slough’s depth** over the sensor is not in the file. I assumed under 30 ft. Deeper than that, he would not get his tenth of a foot.

- **Units are not weighted for the chance of winning**, and I have not spoken to any customer.

## TL-6\_requirements\_workbook.xlsx

[Open the file](output/TL-6_requirements_workbook.xlsx) · Excel workbook, 132 KB

**Sheet: Summary**

| TL-6 customer requirements: workbook behind the memo |   |   |   |   |
|---|---|---|---|---|
| For Andre Hussain and the design team. Freeze review Thursday 06/18/2026. |   |   |   |   |
|   | My set | Engineering lean | Limit | Where |
| Codes | A3 B1 C1 D3 E2 F3 G1 H2 I2 J1 | A2 B2 C2 D2 E1 F1 G2 H1 I1 J1 |   | Choices |
| Unit cost, \$ | 360 | 338 | 365 | Alternatives |
| Engineering hours | 2320 | 880 | 2400 | Alternatives |
| Units served, first 24 months | 771 | 156 | 1102 | Limit column = distinct live named units, from Register cleaned |
| Battery at Tri-Rivers, months | 26.339 | 11.4914 | 24 | Battery. SP-14 asks for 24 |
| Worst-case error at 30 ft or less, ft | 0.0317 | 0.1669 | 0.1 | Accuracy. Tri-Rivers asks 0.10; three others ask 0.05. Lean assumes a station 2 hPa off |
| Sheets |   |   |   |   |
| Register cleaned | All 26 register lines, what counts and why |   |   |   |
| Demand | Options that work for each account: the matrix everything else runs on |   |   |   |
| Needs and sources | The evidence, need by need, with call note numbers |   |   |   |
| Choices | Packet costs and hours, my picks, units each option shuts out |   |   |   |
| Alternatives | 20 sets compared live, plus the search and the drop-out test |   |   |   |
| Who we lose | The seven accounts not served and what each would take |   |   |   |
| Battery | Terry's model with Tri-Rivers field numbers |   |   |   |
| Accuracy | Error budgets and the under-water case |   |   |   |
| Returns recoded | 128 returns by bench finding |   |   |   |
| Lost quotes recoded | 24 lost quotes by comment |   |   |   |
| Trial data | Raw daily readings, 894 rows |   |   |   |
| Assumptions and open points |   |   |   |   |
| •  Units are expected units over 24 months, not weighted for the chance of winning. Tri-Rivers is 152 of them and the bid is due 08/13/2026, seven months before release. |   |   |   |   |
| •  Goose Creek's "explosion proof boxes" is read as Division 1. Intrinsically safe is a different method from explosion proof; her insurer needs to accept it. |   |   |   |   |
| •  Fenmore's wet wells are read as Division 1 from Kai's description (below grade, no fans). Compliance should confirm against NFPA 820. |   |   |   |   |
| •  Heartland's need for drinking water certification is mine. He has not raised it. |   |   |   |   |
| •  North Slough's depth over the sensor is not in the file. Over 30 ft he would need the 200 ft range and would not get a tenth of a foot. |   |   |   |   |
| •  Battery: five manholes on one trunk, February to May, TL-5 modems. The extra draw of the A3 air die and any effect of Division 1 current limits are not in the model. |   |   |   |   |
| •  SP-14 1.05 A asks for five years of building battery units for wastewater. I have not checked that we can show it. |   |   |   |   |
| •  Costs and hours are the packet's. I have not tested them. |   |   |   |   |

**Sheet: Register cleaned**

| Opportunity register, cleaned |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every line of the 06/05/2026 register, what I did with it and why. Packet rule: named opportunities of 10 units or more, first 24 months. |   |   |   |   |   |   |   |
| Opp ID | Account | Description | Units in register | Units counted | Treatment | Why | Source (call note no. or document) |
| OP-2588 | Castor-Little River Irrigation Assn | Member well program, Bootheel | 120 | 120 | Count | Board voted yes to 120 wells | 48628 |
| OP-2591 | Corbin Hale Environmental | Fleet replacement, compliance sites | 110 | 110 | Count | Confirmed at visit | 48738 |
| OP-2594 | Dolan Stone Quarries | Pit sumps and settling ponds | 36 | 36 | Count | Budgeted over two years | 48544 |
| OP-2597 | Four-State Groundwater Network | Observation wells | 64 | 64 | Count | Money in place for all 64 | 48669 |
| OP-2602 | Goose Creek Sanitary District | Overflow structures and siphons, first phase | 40 | 85 | Count, raised | Register was not updated. Board approved the whole program: 85 structures, FY27 and FY28 | 48708 |
| OP-2605 | City of Fenmore | Lift stations | 60 | 60 | Count | Owner confirmed 60. Same job as OP-2640 and OP-2643, counted once here | 48779 |
| OP-2608 | Halloran &amp; Pike Engineers | I&amp;I study fleet | 90 | 90 | Count | Already cut from 120 to 90 after one city slipped to 2029 | 48731 |
| OP-2609 | Heartland Rural Water Purchasing Group | Standpipes, ground storage, clearwells (22 systems) | 95 | 95 | Count | Stage is only Interest. Members meet in September | 48741 |
| OP-2611 | Tri-Rivers Sewer District | LTCP phase 2 level monitoring | 140 | 152 | Count, raised | Contract is 140 installed plus 12 spares. Same job as OP-2634 and OP-2647, counted once here | SP-14 1.01 B |
| OP-2615 | North Slough Levee &amp; Drainage District | New levee segments | 55 | 55 | Count | New levee segments, corps money | 48650 |
| OP-2618 | Black Fork Conservation Trust | Springs and streams | 18 | 18 | Count, not a TL-6 job | No cell coverage at any site. Needs satellite | 48474 |
| OP-2621 | Ridgeline Waste Services | Replace all leachate units, 3 landfills | 75 | 75 | Count | Budget approved | 48575 |
| OP-2622 | Prairie Union Power Cooperative | Ash pond wells, 3 areas | 48 | 48 | Count | 48 wells by end of 2027 | 48581 |
| OP-2625 | City of Wexley | Road culvert flood warning | 40 | 40 | Count | Grant awarded | 48757 |
| OP-2628 | City of Marlow | Lift stations RFP 26-03 | 70 | 0 | Remove: lost | Awarded to a competitor, contract signed April 2026 | 48682 |
| OP-2631 | Vandiver Crop Nutrients | Liquid fertilizer tanks, 3 terminals | 24 | 24 | Count | Capital released, still wants 4-20 mA only | 48691 |
| OP-2634 | Pruett Controls | Contract 26-118, level points | 140 | 0 | Remove: duplicate | Bidder on Contract 26-118, the Tri-Rivers job (OP-2611) | 48720 |
| OP-2636 | City of Harlan Mills | Intertown wastewater billing points | 30 | 30 | Count, not a TL-6 job | Wants billing-grade flow on pipes that back up from the river. Level alone cannot give it | 48643 |
| OP-2640 | Pruett Controls | SCADA upgrade, lift station levels | 60 | 0 | Remove: duplicate | Integrator on the Fenmore SCADA job (OP-2605) | 48608 |
| OP-2643 | Landry-Voss Supply | Municipal SCADA job, wet wells, electrical sub | 60 | 0 | Remove: duplicate | 60 wet wells along Hwy 47, February start: the Fenmore job again | 48653 with 48603 |
| OP-2647 | Ozark Gateway Telemetry Services | Furnish and maintain level units, metro sewer district | 152 | 0 | Remove: duplicate | 140 plus 12 spares, due 8/13: the Tri-Rivers job again | 48716 |
| OP-2650 | Landry-Voss Supply | TL-6 stocking | 40 | 0 | Remove: double count | Distributor stocking. Mostly Corbin Hale buying singles (already in OP-2591), the rest walk-in with no named job of 10 or more | 48364, Watson 6/3 |
| OP-2652 | Kickapoo Golf &amp; Tennis | Irrigation pond | 1 | 0 | Remove: under 10 units | Packet counts named jobs of 10 or more | Packet section 2 |
| OP-2653 | Sutter Bros Nursery | Irrigation pond | 2 | 0 | Remove: under 10 units | Packet counts named jobs of 10 or more | Packet section 2 |
| OP-2654 | Tillman Farms | Wells | 2 | 0 | Remove: under 10 units | Packet counts named jobs of 10 or more | Packet section 2 |
| OP-2655 | St. Alban Marina | Fuel dock | 1 | 0 | Remove: under 10 units | Packet counts named jobs of 10 or more | Packet section 2 |
|   | Total |   | 1573 | 1102 |   | Distinct, live, named units |   |
|   | Less: jobs no TL-6 could do |   |   | 48 |   | Satellite (18) and flow metering (30) |   |
|   | Units a TL-6 could serve |   |   | 1054 |   | Base for the Demand and Alternatives sheets |   |
| How 1,573 becomes the counted figure |   |   |   |   |   |   |   |
|   | Step |   | Units |   |   |   |   |
|   | Register total as exported |   | 1573 |   |   |   |   |
|   | Tri-Rivers counted three times: remove Pruett and Ozark |   | -292 |   |   |   |   |
|   | Tri-Rivers: add 12 contract spares |   | 12 |   |   |   |   |
|   | Fenmore counted three times: remove Pruett and Landry-Voss |   | -120 |   |   |   |   |
|   | Marlow: lost in April |   | -70 |   |   |   |   |
|   | Landry-Voss stocking: already in Corbin Hale, or walk-in |   | -40 |   |   |   |   |
|   | Goose Creek: 40 becomes 85 |   | 45 |   |   |   |   |
|   | Four jobs under 10 units |   | -6 |   |   |   |   |
|   | Distinct, live, named units |   | 1102 |   |   |   |   |

**Sheet: Demand**

| Who needs what, as options that work for each account |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each cell lists the options that meet that account's need. Shaded = the account rules something out. Evidence for each is on the Needs and sources sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Units link to the cleaned register. Change a cell here and the Choices and Alternatives sheets recalculate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Opp ID | What they are trying to do | Units | A. Air pressure | B. Housing | C. Battery | D. Hazardous location | E. Enclosure | F. Wetted metal | G. Reading on site | H. Reporting | I. Range | J. Getting data out | Units served by my set | Served? |
| Tri-Rivers Sewer District | OP-2611 | Know when regulators and trunk manholes overflow, under a contract | 152 | A3 | B1 B2 | C1 C2 | D3 | E2 | F1 F2 F3 | G1 G2 G3 | H2 | I2 | J1 J2 J3 | 152 | yes |
| Castor-Little River Irrigation Assn | OP-2588 | Report well levels to the state, 120 member wells | 120 | A1 A2 A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E1 E2 | F1 F2 F3 | G1 G2 G3 | H1 H2 | I1 I2 | J1 J2 J3 | 120 | yes |
| Corbin Hale Environmental | OP-2591 | Defensible level records at compliance sites | 110 | A3 | B1 | C1 | D1 D2 D3 | E1 E2 | F1 F2 F3 | G1 G2 G3 | H1 H2 | I2 | J1 J2 J3 | 110 | yes |
| Heartland Rural Water Purchasing Group | OP-2609 | Tank and clearwell level where there is no power | 95 | A1 A2 A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E1 E2 | F1 F2 F3 | G1 G2 G3 | H1 H2 | I1 I2 | none | 0 | no |
| Halloran &amp; Pike Engineers | OP-2608 | 60 to 90 day sewer inflow studies | 90 | A3 | B1 B2 | C1 C2 C3 | D3 | E2 | F1 F2 F3 | G1 G2 G3 | H1 H2 | I2 | J1 J2 J3 | 90 | yes |
| Goose Creek Sanitary District | OP-2602 | Know a structure is spilling before a homeowner calls | 85 | A3 | B1 B2 | C1 C2 | D3 | E2 | F1 F2 F3 | G1 G2 G3 | H2 | I2 | J1 J2 J3 | 85 | yes |
| Ridgeline Waste Services | OP-2621 | Prove under a foot of leachate on the liner | 75 | A1 A3 | B1 B2 | C1 C2 C3 | D3 | E1 E2 | F2 F3 | G1 G2 G3 | H1 H2 | I2 | J1 J2 J3 | 75 | yes |
| Four-State Groundwater Network | OP-2597 | Feed level into loggers they already own | 64 | A1 A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E1 E2 | F1 F2 F3 | G1 G2 G3 | H1 H2 | I1 I2 | J2 | 0 | no |
| City of Fenmore | OP-2605 | High wet well level on the SCADA screen before basements flood | 60 | A3 | B1 B2 | C1 C2 C3 | D3 | E2 | F1 F2 F3 | G1 G2 G3 | H2 | I1 I2 | J2 J3 | 0 | no |
| North Slough Levee &amp; Drainage District | OP-2615 | Be called when the river passes a set level | 55 | A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E2 | F1 F2 F3 | G1 G2 G3 | H2 | I2 | J1 J2 J3 | 55 | yes |
| Prairie Union Power Cooperative | OP-2622 | Ash pond well levels that hold for federal reporting | 48 | A1 A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E1 E2 | F2 F3 | G1 G2 G3 | H1 H2 | I2 | J1 J2 J3 | 48 | yes |
| City of Wexley | OP-2625 | Close flooded road crossings, even with no phone service | 40 | A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E2 | F1 F2 F3 | G2 G3 | H2 | I1 I2 | J1 J2 J3 | 0 | no |
| Dolan Stone Quarries | OP-2594 | See pit sump level from the office | 36 | A1 A2 A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E1 E2 | F1 F2 F3 | G1 G2 G3 | H1 H2 | I1 I2 | J1 J2 J3 | 36 | yes |
| Vandiver Crop Nutrients | OP-2631 | Tank level into a plant controller | 24 | A1 A2 A3 | B1 B2 | C1 C2 C3 | D1 D2 D3 | E1 E2 | F1 F2 F3 | G1 G2 G3 | H1 H2 | I1 I2 | none | 0 | no |
| Total |   |   | 1054 |   |   |   |   |   |   |   |   |   |   | 771 |   |
| "none": no option in the packet wins this account. Heartland needs drinking water certification. Vandiver needs a wired sensor at a lower price (lost quote Q-7966: TL-5 with analog board was too much). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Black Fork (18, satellite) and Harlan Mills (30, flow) are in the 1,102 but not on this sheet: no TL-6 could do either job. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Needs and sources**

| Who needs what, and where it comes from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row per need that rules out an option or sets a test number. "Inferred" means the customer did not say it and I concluded it. |   |   |   |   |   |   |
| Account | Units | Choice | Need, with the number where there is one | Options that meet it | Source | Stated or inferred |
| Tri-Rivers Sewer District | 152 | A | Readings valid while surcharged and after draining, with no site visit. All errors within 0.10 ft | A3 | SP-14 2.02 B and F | Stated |
| Tri-Rivers Sewer District | 152 | C | 24 months on the battery at 5 min logging, 4 uploads a day, 52 events a year of 4.5 h, usable capacity at 50 F, upload energy measured under District covers. Swap in 10 minutes without opening the electronics | C1 C2 | SP-14 1.03 C, 2.02, 2.04; Welch email 4/23 | Stated |
| Tri-Rivers Sewer District | 152 | D | Every part in the structure listed for Class I Division 1 Group D | D3 | SP-14 2.03 B | Stated |
| Tri-Rivers Sewer District | 152 | E | Every part in the structure NEMA 6P. Structures surcharge to the rim. Three of eight trial heads drowned in April | E2 | SP-14 1.03 C, 2.03 A; note 48696; RMA-3547, 3547, 3550 | Stated |
| Tri-Rivers Sewer District | 152 | F | 316L or better | F1 F2 F3 | SP-14 2.03 C | Stated |
| Tri-Rivers Sewer District | 152 | H | Text within 15 minutes of crossing the set point, second text on the way down | H2 | SP-14 2.02 E | Stated |
| Tri-Rivers Sewer District | 152 | I | 0 to 26 ft, within 0.10 ft, all errors combined, 35 to 85 F | I2 | SP-14 2.02 A and B | Stated |
| Tri-Rivers Sewer District | 152 | J | Portal, 10 users, CSV. No SCADA connection | any | SP-14 2.06; note 48663 | Stated |
| Goose Creek Sanitary District | 85 | C | One opening a year, in the fall, and no battery work between: 12 months | C1 C2 | Note 48532 | Stated |
| Goose Creek Sanitary District | 85 | D | Insurer wants "explosion proof boxes" on the combined system. Taken as Division 1 | D3 | Notes 48532, register OP-2602 | Inferred |
| Goose Creek Sanitary District | 85 | E | Structures fill to the frame in a real storm | E2 | Note 48708 | Stated |
| Goose Creek Sanitary District | 85 | A | Same flooding, so the same need for readings that recover without a visit | A3 | Note 48708 | Inferred |
| Goose Creek Sanitary District | 85 | H | Text within 15 to 20 minutes of a spill starting. The earlier "every five minutes on my phone" was not the real need | H2 | Note 48532, replaces 48389 | Stated |
| Goose Creek Sanitary District | 85 | I | An inch, 0.08 ft | I2 | Note 48532 | Stated |
| Goose Creek Sanitary District | 85 | J | Texts and the portal. SCADA not in this round | any | Note 48708 | Stated |
| Halloran &amp; Pike Engineers | 90 | D | Safety director pulled everything unrated out of sanitary manholes. Lost quote went to gear with the Division 1 tag | D3 | Notes 48405, 48731; Q-7714, Q-7950 | Stated |
| Halloran &amp; Pike Engineers | 90 | E | Has to live through a full pipe. Lost two rentals this spring | E2 | Notes 48520, 48731 | Stated |
| Halloran &amp; Pike Engineers | 90 | A | Same flooding, so the vent path cannot be open | A3 | Note 48731 | Inferred |
| Halloran &amp; Pike Engineers | 90 | I | A tenth of a foot | I2 | Note 48731 | Stated |
| Halloran &amp; Pike Engineers | 90 | C | Alkaline cells "would be nice", for air freight. Not a condition | any | Note 48520 | Stated |
| Halloran &amp; Pike Engineers | 90 | G | Bluetooth "would be nice". Not a condition | any | Note 48520 | Stated |
| Corbin Hale Environmental | 110 | A | No vented cable: in their purchasing standard since January | A3 | Notes 48555, 48738 | Stated |
| Corbin Hale Environmental | 110 | A | 0.05 ft against the tape, checked by the state. A weather station cannot be held to that | A3 | Note 48555; Accuracy sheet | Inferred |
| Corbin Hale Environmental | 110 | B | Whole unit goes down a 2 in. well. Flush-mount lid sits about 4 in. over the casing | B1 | Notes 48467, 48738; Q-7752, Q-7895, Q-7979 | Stated |
| Corbin Hale Environmental | 110 | I | Sensor hangs 20 to 25 ft under water, 0.05 ft | I2 | Notes 48467, 48555 | Stated |
| Corbin Hale Environmental | 110 | C | 15 min readings, data once a day | C1 | Note 48738 | Stated |
| North Slough Levee &amp; Drainage District | 55 | H | Called when the water passes his number. The river can rise 3 ft between check-ins | H2 | Notes 48276, 48650 | Stated |
| North Slough Levee &amp; Drainage District | 55 | E | Heads under water four days in May 2025, all five dead | E2 | Notes 48344, 48650; RMA-3427 to 3442 | Stated |
| North Slough Levee &amp; Drainage District | 55 | A | Needs event alarms and survives flooding, so the unit must hold its own air reading | A3 | Packet H2; Terry's Event mode sheet | Inferred |
| North Slough Levee &amp; Drainage District | 55 | I | A tenth of a foot. Depth over the sensor is not in the file: I assumed under 30 ft | I2 | Note 48650 | Inferred |
| North Slough Levee &amp; Drainage District | 55 | D | No gas, no rating needed | any | Note 48650 | Stated |
| North Slough Levee &amp; Drainage District | 55 | C | Yearly battery change is fine | any | Note 48650 | Stated |
| Ridgeline Waste Services | 75 | F | Will not buy 316 again. Chloride 3,800 mg/L, TDS over 11,000 mg/L | F2 F3 | Notes 48427, 48575; six pitted sensors in the return log | Stated |
| Ridgeline Waste Services | 75 | D | Consultant classes the risers Class I Division 1 | D3 | Note 48575 | Stated |
| Ridgeline Waste Services | 75 | I | 0.05 ft, to prove less than 1 ft of head | I2 | Note 48301 | Stated |
| Ridgeline Waste Services | 75 | A | 0.05 ft rules out a remote weather station | A1 A3 | Note 48301; Accuracy sheet | Inferred |
| Prairie Union Power Cooperative | 48 | F | Asked only to "fix the drift". Nine of nine returns are pitted 316L at pH 5.5 and chloride about 1,900 mg/L, and a board swap changed nothing | F2 F3 | Notes 48487, 48581; RMA log, nine Prairie Union rows | Inferred |
| Prairie Union Power Cooperative | 48 | I | 0.05 ft against the tape | I2 | Notes 48268, 48581 | Stated |
| Prairie Union Power Cooperative | 48 | A | 0.05 ft rules out a remote weather station | A1 A3 | Accuracy sheet | Inferred |
| City of Fenmore | 60 | J | Level and high alarm on his SCADA or not at all. He says 4-20 mA; his integrator prefers the web service | J2 J3 | Notes 48603, 48608, 48779 | Stated |
| City of Fenmore | 60 | D | Wet wells below grade with a hatch, a gooseneck and no fans. An unventilated wet well is Division 1 under NFPA 820 as I know it. Compliance to confirm | D3 | Note 48452; compare Q-7991 | Inferred |
| City of Fenmore | 60 | E | Wells flood over the hatch every couple of years | E2 | Note 48779 | Stated |
| City of Fenmore | 60 | A | Needs event alarms and survives flooding | A3 | Note 48779 | Inferred |
| City of Fenmore | 60 | H | High level on screen within a few minutes | H2 | Note 48779 | Stated |
| City of Wexley | 40 | G | Council rule: a crew must read level at the site with no phone service. Screen or phone-to-box, either | G2 G3 | Notes 48515, 48757 | Stated |
| City of Wexley | 40 | E | Culverts run over the headwall, so the unit goes under. That rules out the display window | E2 | Note 48515 | Stated |
| City of Wexley | 40 | H | Flash flood warning needs a call at the crossing, not at the next upload | H2 | Note 48317 | Inferred |
| City of Wexley | 40 | A | A true level on site with no phone service needs air pressure in the unit | A3 | Note 48515; packet A2 | Inferred |
| City of Wexley | 40 | I | A quarter of a foot | any | Note 48757 | Stated |
| Castor-Little River Irrigation Assn | 120 | - | List price no higher than TL-5. No features asked for | any set inside \$365 | Note 48628; packet section 2 | Stated |
| Castor-Little River Irrigation Assn | 120 | I | Up to 160 ft of water over the sensor, half a foot, one reading a day | I1 I2 | Note 48456 | Stated |
| Dolan Stone Quarries | 36 | I | Up to 180 ft, a foot either way. Text at check-in is enough | I1 I2 | Notes 48330, 48544 | Stated |
| Four-State Groundwater Network | 64 | J | SDI-12 to the logger he has. No interest in our portal | J2 | Notes 48368, 48669; Q-7869 | Stated |
| Four-State Groundwater Network | 64 | A | No portal means no weather station correction | A1 A3 | Note 48368 | Inferred |
| Heartland Rural Water Purchasing Group | 95 | J | Sensor hangs in finished drinking water, so wetted parts need NSF/ANSI/CAN 61. He has not said so. Another water district refused to put ours in the tank | none in packet | Notes 48418, 48741; Q-7731 | Inferred |
| Vandiver Crop Nutrients | 24 | J | 4-20 mA to the PLC, line power, no cellular, at less than TL-5 plus analog board | none in packet | Notes 48444, 48691; Q-7966 | Stated |

**Sheet: Choices**

| The ten choices: cost, hours and what each option shuts out |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Cost and hours are from the packet, section 3. Green is my pick. "Units shut out" comes from the Demand sheet. |   |   |   |   |   |   |   |   |   |
| Choice | Option | What it is | Cost, \$ | Hours | Engineering lean | My pick | Shut out: units in my set | Shut out: all TL-6 units | Comment |
| A. Air pressure | A1 | Vented cable, as TL-5 | 31 | 0 |   |   | 492 | 592 | Vent path floods when the head floods. Fails Corbin Hale outright |
| A. Air pressure | A2 | Absolute cell, portal corrects from weather station | 0 | 120 | lean |   | 615 | 779 | Level only exists in the portal, so the unit cannot alarm (H2) or show a true level on site (Wexley) |
| A. Air pressure | A3 | Absolute cell with its own air pressure die | 14 | 260 |   | PICK | 0 | 0 | Needs a rule for when the air patch is under water. See Accuracy |
| B. Housing | B1 | Slim tube, 1.75 in., one cell only | 3 | 420 |   | PICK | 0 | 0 |   |
| B. Housing | B2 | TL-5 style head, 5 x 7 in. | 0 | 150 | lean |   | 110 | 110 | Will not go down a flush-mount 2 in. well |
| C. Battery | C1 | One D lithium, potted pack | 0 | 0 |   | PICK | 0 | 0 | See Battery: enough with H2 and 4 uploads a day |
| C. Battery | C2 | Two D lithium, potted pack | 16 | 30 | lean |   | 110 | 110 | Forces B2, so it costs \$16 and Corbin Hale |
| C. Battery | C3 | Four alkaline D, user supplied | 5 | 90 |   |   | 347 | 347 | Not accepted for Tri-Rivers or Goose Creek: user-changed loose cells, against a 10 minute pack swap and Division 1. My reading |
| D. Hazardous location | D1 | General purpose | 0 | 0 |   |   | 402 | 462 |   |
| D. Hazardous location | D2 | Class I Division 2, Groups C and D | 6 | 260 | lean |   | 402 | 462 | No account in the file is satisfied by Division 2 that is not satisfied by general purpose |
| D. Hazardous location | D3 | Class I Division 1, Groups C and D, intrinsically safe | 22 | 900 |   | PICK | 0 | 0 | Includes lab fees and one resubmittal |
| E. Enclosure | E1 | NEMA 4X | 0 | 0 | lean |   | 382 | 482 | All six live accounts that flood would lose heads, as with TL-5 |
| E. Enclosure | E2 | NEMA 6P / IP68 | 9 | 140 |   | PICK | 0 | 0 |   |
| F. Wetted metal | F1 | 316L | 0 | 0 | lean |   | 123 | 123 |   |
| F. Wetted metal | F2 | Titanium on every unit | 38 | 60 |   |   | 0 | 0 |   |
| F. Wetted metal | F3 | 316L standard, titanium as a factory option | 0 | 160 |   | PICK | 0 | 0 | Titanium adds about \$46 to that order only |
| G. Reading on site | G1 | Magnet wake and LED | 0 | 0 |   | PICK | 0 | 40 |   |
| G. Reading on site | G2 | Bluetooth and phone app | 4 | 320 | lean |   | 0 | 0 | Needed only by Wexley. 40 h of the 320 is the radio on the board |
| G. Reading on site | G3 | LCD in the lid | 17 | 240 |   |   | 0 | 0 | Window holds NEMA 4X, so it cancels E2 |
| H. Reporting | H1 | Fixed schedule | 0 | 0 | lean |   | 292 | 392 | TL-5 checks limits at upload, so a call can be an hour or more late |
| H. Reporting | H2 | Event driven, unit checks its own limits | 0 | 380 |   | PICK | 0 | 0 |   |
| I. Range | I1 | One range, 0 to 200 ft | 0 | 0 | lean |   | 615 | 615 | 0.10 ft at 200 ft full scale, before any air error |
| I. Range | I2 | Two ranges, 0 to 30 and 0 to 200 ft | 0 | 60 |   | PICK | 0 | 0 |   |
| J. Getting data out | J1 | Our portal, texts, email | 0 | 0 | lean | PICK | 0 | 243 |   |
| J. Getting data out | J2 | Wired output: SDI-12, Modbus, 4-20 mA | 11 | 220 |   |   | 0 | 119 | Four-State needs it. Fenmore asked for 4-20 mA but his integrator prefers J3. Vandiver needs it and a lower price |
| J. Getting data out | J3 | Portal pushes data by web service | 0 | 180 |   |   | 0 | 183 | Portal work, touches neither board nor housing |
| Column I includes Heartland (95) and Vandiver (24) against every option in group J, because nothing in the packet wins them. |   |   |   |   |   |   |   |   |   |
| Totals against the limits |   |   |   |   |   |   |   |   |   |
| Set |   |   | Cost, \$ | Hours |   | Room: \$ | Room: hours |   |   |
| Starting point and limits |   | Start \$312, ceiling \$365, pool 2,400 h | 312 | 0 |   | 365 | 2400 |   |   |
| My set |   |   | 360 | 2320 |   | 5 | 80 |   |   |
| Engineering lean |   |   | 338 | 880 |   | 27 | 1520 |   |   |
| My set, plus Bluetooth radio on the board only |   | Radio \$4 and 40 h. The app (280 h) comes later | 364 | 2360 |   | 1 | 40 |   |   |

**Sheet: Alternatives**

| My set against the alternatives |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cost, hours and units are live: change an option code and the row recalculates. "As built" applies two rules from the packet (see foot). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | A | B | C | D | E | F | G | H | I | J | Cost, \$ | Hours | Fits both limits? | Units served | Valid build? |
| Recommended | A3 | B1 | C1 | D3 | E2 | F3 | G1 | H2 | I2 | J1 | 360 | 2320 | yes | 771 | yes |
| Engineering lean (packet) | A2 | B2 | C2 | D2 | E1 | F1 | G2 | H1 | I1 | J1 | 338 | 880 | yes | 156 | yes |
| Recommended, plus J3 web service | A3 | B1 | C1 | D3 | E2 | F3 | G1 | H2 | I2 | J3 | 360 | 2500 | NO | 831 | yes |
| Recommended, plus G2 Bluetooth and app | A3 | B1 | C1 | D3 | E2 | F3 | G2 | H2 | I2 | J1 | 364 | 2640 | NO | 811 | yes |
| Recommended, plus J3 and G2 | A3 | B1 | C1 | D3 | E2 | F3 | G2 | H2 | I2 | J3 | 364 | 2820 | NO | 871 | yes |
| Recommended, plus J2 wired output | A3 | B1 | C1 | D3 | E2 | F3 | G1 | H2 | I2 | J2 | 371 | 2540 | NO | 895 | yes |
| Recommended, with G3 display | A3 | B1 | C1 | D3 | E2 | F3 | G3 | H2 | I2 | J1 | 377 | 2560 | NO | 389 | yes |
| Recommended, with A2 weather station | A2 | B1 | C1 | D3 | E2 | F3 | G1 | H2 | I2 | J1 | 346 | 2180 | yes | 156 | yes |
| Recommended, with D2 Division 2 | A3 | B1 | C1 | D2 | E2 | F3 | G1 | H2 | I2 | J1 | 344 | 1680 | yes | 369 | yes |
| Recommended, with E1 NEMA 4X | A3 | B1 | C1 | D3 | E1 | F3 | G1 | H2 | I2 | J1 | 351 | 2180 | yes | 389 | yes |
| Recommended, with F1 (no titanium option) | A3 | B1 | C1 | D3 | E2 | F1 | G1 | H2 | I2 | J1 | 360 | 2160 | yes | 648 | yes |
| Recommended, with H1 fixed schedule | A3 | B1 | C1 | D3 | E2 | F3 | G1 | H1 | I2 | J1 | 360 | 1940 | yes | 479 | yes |
| Recommended, with I1 one range | A3 | B1 | C1 | D3 | E2 | F3 | G1 | H2 | I1 | J1 | 360 | 2260 | yes | 156 | yes |
| Recommended, with two-cell head (B2, C2) | A3 | B2 | C2 | D3 | E2 | F3 | G1 | H2 | I2 | J1 | 373 | 2080 | NO | 661 | yes |
| Runner-up and fallback: TL-5 style head, one cell, J3 | A3 | B2 | C1 | D3 | E2 | F3 | G1 | H2 | I2 | J3 | 357 | 2230 | yes | 721 | yes |
| No titanium, J3 instead | A3 | B1 | C1 | D3 | E2 | F1 | G1 | H2 | I2 | J3 | 360 | 2340 | yes | 708 | yes |
| TL-5 style head, one cell, G2 | A3 | B2 | C1 | D3 | E2 | F3 | G2 | H2 | I2 | J1 | 361 | 2370 | yes | 701 | yes |
| Skip the rating, add wired output and G2 | A3 | B1 | C1 | D1 | E2 | F3 | G2 | H2 | I2 | J2 | 353 | 1960 | yes | 473 | yes |
| Display and two-cell head, rest as mine | A3 | B2 | C2 | D3 | E2 | F3 | G3 | H2 | I2 | J1 | 390 | 2320 | NO | 279 | yes |
| Survey favorites: display and store-bought D cells | A2 | B2 | C3 | D1 | E1 | F1 | G3 | H1 | I1 | J1 | 334 | 600 | yes | 156 | yes |
| Rule 1: a display (G3) drops a NEMA 6P housing to NEMA 4X, because the packet says the window holds 4X and no better. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule 2: event alarms (H2) do not work with the weather station correction (A2). Terry's workbook says the unit acts on the number in its own memory with no round trip to the portal; with A2 that number still has the weather in it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Castor-Little River is counted as served by every set that stays inside \$365, because list price then does not rise. A set over \$365 would put its 120 units at risk too. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Is there a better set? All 7,776 valid combinations, tested with the same rules |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3,559 fit both limits. The recommended set serves the most units of any of them. Best five that fit: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set |   |   |   |   |   |   |   |   |   |   | Cost, \$ | Hours |   | Units |   |
| A3 B1 C1 D3 E2 F3 G1 H2 I2 J1 (recommended) |   |   |   |   |   |   |   |   |   |   | 360 | 2320 |   | 771 |   |
| A3 B2 C1 D3 E2 F3 G1 H2 I2 J3 |   |   |   |   |   |   |   |   |   |   | 357 | 2230 |   | 721 |   |
| A3 B1 C1 D3 E2 F1 G1 H2 I2 J3 |   |   |   |   |   |   |   |   |   |   | 360 | 2340 |   | 708 |   |
| A3 B2 C1 D3 E2 F3 G2 H2 I2 J1 |   |   |   |   |   |   |   |   |   |   | 361 | 2370 |   | 701 |   |
| A3 B2 C1 D3 E2 F3 G1 H2 I2 J1 |   |   |   |   |   |   |   |   |   |   | 357 | 2050 |   | 661 |   |
| Does the answer change if an account drops out? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account that drops out |   |   |   |   |   |   |   |   |   |   | Best set still mine? | Units left, my set |   | Best possible |   |
| Tri-Rivers (152): the largest, and bid before release |   |   |   |   |   |   |   |   |   |   | yes | 619 |   | 619 |   |
| Corbin Hale (110) |   |   |   |   |   |   |   |   |   |   | no: B2 + J3 | 661 |   | 721 |   |
| Halloran &amp; Pike (90) |   |   |   |   |   |   |   |   |   |   | yes | 681 |   | 681 |   |
| Goose Creek (85) |   |   |   |   |   |   |   |   |   |   | yes | 686 |   | 686 |   |
| Ridgeline (75) |   |   |   |   |   |   |   |   |   |   | no: F1 + J3 | 696 |   | 708 |   |
| North Slough (55) |   |   |   |   |   |   |   |   |   |   | yes | 716 |   | 716 |   |
| Prairie Union (48) |   |   |   |   |   |   |   |   |   |   | yes | 723 |   | 723 |   |
| Tri-Rivers and Goose Creek together |   |   |   |   |   |   |   |   |   |   | yes | 534 |   | 534 |   |
| Tri-Rivers and Halloran together |   |   |   |   |   |   |   |   |   |   | yes | 529 |   | 529 |   |
| These two tables are results of running every combination, not live formulas. Any row can be checked by typing its codes into the live table above. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Who we lose**

| Who we lose with the recommended set, and what gets each back |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cost and hours are the totals for the recommended set plus the change. |   |   |   |   |   |   |
| Account | Units | What would get them back | Set cost, \$ | Set hours | Over by | My view |
| Heartland Rural Water Purchasing Group | 95 | NSF/ANSI/CAN 61 certification of the sensor, cable jacket and seals. Not in the packet |   |   | Unknown | Largest loss and the earliest stage. Choose a jacket and seal compound now that can be certified later, so the freeze does not close it |
| Four-State Groundwater Network | 64 | J2 wired output on every unit | 371 | 2540 | \$6 and 140 h | Over both limits, and nothing else can give way: J2 with A3, D3 and E2 is \$368 before any other choice. It would also answer Fenmore's literal request for 4-20 mA, but his integrator does not want to land 60 loops and a power supply at each station. Let it go |
| City of Fenmore | 60 | J3 web service | 360 | 2500 | 100 h | Best use of extra hours in the file. Portal work, so it does not hold up the drawings. Job is decided 11/12/2026 and starts February 2027, a month before release |
| City of Wexley | 40 | G2 Bluetooth and app | 364 | 2640 | 240 h | Put the radio on the board now (\$4, 40 h) and write the app after the pilot build (280 h). Grant runs to end of 2028 |
| City of Harlan Mills | 30 | An area-velocity flow meter |   |   | Not a TL-6 | Do not sell him level with a chart. It cannot bill by the gallon on pipes that back up |
| Vandiver Crop Nutrients | 24 | A plain wired 4-20 mA sensor at a lower price |   |   | Not a TL-6 | Resell someone else's transmitter |
| Black Fork Conservation Trust | 18 | A satellite modem, so a different board |   |   | Not a TL-6 | Decline |
| Total not served | 331 |   |   |   |   |   |
| Served by the recommended set | 771 |   |   |   |   |   |
| Distinct, live, named units | 1102 | agrees with the cleaned register |   |   |   |   |
| Also going without: counter and walk-in buyers who want a screen and store-bought D cells. 31 survey cards, 44 units bought between them last year (Watson, 6/3). |   |   |   |   |   |   |

**Sheet: Battery**

| Battery life: Terry's model with field numbers put in |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are inputs. Life = usable capacity / (daily use + 1% a year self-discharge). |   |   |   |   |   |   |   |   |   |   |   |
| 1. What an upload costs at Tri-Rivers (averages of the Trial data sheet) |   |   |   |   |   |   |   |   |   |   |   |
| Mounting | Unit-days | Signal, dBm | Modem on, s/day | Current, mA | mAh/day | mAh per scheduled upload | Connect tries/day | Missed uploads, % |   |   |   |
| Standard cover | 496 | -116.982 | 259.655 | 166.361 | 11.9982 | 2.9995 | 6.9778 | 0.0227 |   |   |   |
| Cover antenna | 280 | -103.73 | 145.904 | 128.229 | 5.1972 | 1.2993 | 4.4143 | 0 |   |   |   |
| Outside on pole | 117 | -87.5846 | 112.692 | 109.291 | 3.4205 | 0.8551 | 4.0427 | 0 |   |   |   |
| Standard cover, trial unit 1 | 117 | -117.078 | 260.496 | 166.598 | 12.0706 | 3.0176 |   |   |   |   |   |
| Standard cover, trial unit 2 | 103 | -116.878 | 267.563 | 166.709 | 12.3961 | 3.099 |   |   |   |   |   |
| Standard cover, trial unit 4 | 103 | -116.751 | 252.534 | 166.233 | 11.6539 | 2.9135 |   |   |   |   |   |
| Standard cover, trial unit 7 | 103 | -116.922 | 258.262 | 165.447 | 11.8586 | 2.9646 |   |   |   |   |   |
| Standard cover, trial unit 6 (to 04/14) | 70 | -117.403 | 259.143 | 166.986 | 12.0037 | 3.0009 |   |   |   |   |   |
| Terry's bench figure (28 s at 110 mA, RSRP -85) |   | -85 |   | 110 |   | 0.8556 |   |   |   |   |   |
| Field upload under a standard cover, times the bench figure |   |   |   |   |   | 3.506 |   |   |   |   |   |
| Unit 6 got a cover antenna on the morning of 04/15; that day is left out. Units 2, 4 and 7 flooded 04/17 to 04/19 and were replaced in May; serial numbers change, positions do not. Modem-on time is the daily total, so failed tries are in it, as SP-14 2.04 B 2 asks. |   |   |   |   |   |   |   |   |   |   |   |
| 2. Inputs |   |   |   |   |   |   |   |   |   |   |   |
| Usable capacity per D cell at 50 F (10 C), 200 mA pulses to 3.1 V, mAh | 13300 | Terry, Cell data sheet. SP-14 2.04 B 1 asks for exactly this |   |   |   |   |   |   |   |   |   |
| Label capacity per D cell, mAh | 19000 | Terry. 4 mA continuous to 2.0 V, which is not how the modem draws |   |   |   |   |   |   |   |   |   |
| Sleep current, uA | 45 | Terry, measured on TL-6 prototype board |   |   |   |   |   |   |   |   |   |
| Charge per sample, mAh | 0.008 | Terry. The air die in A3 may add to this: not measured |   |   |   |   |   |   |   |   |   |
| Self-discharge per year | 0.01 | Cell data sheet: under 1% at 20 C |   |   |   |   |   |   |   |   |   |
| Events per year | 52 | SP-14 1.03 C |   |   |   |   |   |   |   |   |   |
| Hours per event | 4.5 | SP-14 1.03 C |   |   |   |   |   |   |   |   |   |
| 3. Life by case |   |   |   |   |   |   |   |   |   |   |   |
| Case | Cells | Usable mAh per cell | Sample every, min | Scheduled uploads/day | mAh per upload | Extra uploads/year (events) | Extra samples/year (events) | Use, mAh/day | Life, months | Life, years | What it shows |
| Lean as published: two cells, hourly, bench signal | 2 | 19000 | 5 | 24 | 0.8556 | 0 | 0 | 23.9173 | 50.0558 | 4.1713 | Terry's 4.4 years. No self-discharge in his sheet, so a little higher there |
| Same, with usable capacity | 2 | 13300 | 5 | 24 | 0.8556 | 0 | 0 | 23.9173 | 35.4831 | 2.9569 | Label capacity alone overstates life by about 40% |
| Lean at Tri-Rivers: two cells, hourly, standard cover | 2 | 13300 | 5 | 24 | 2.9995 | 0 | 0 | 75.3731 | 11.4914 | 0.9576 | Under a year. Fails SP-14 and Goose Creek, and alarms still up to an hour late |
| One cell, hourly, standard cover | 1 | 13300 | 5 | 24 | 2.9995 | 0 | 0 | 75.3731 | 5.7734 | 0.4811 | Return log: 14 flat packs at 5 to 7 months from sewers, wet wells and culverts, no fault found |
| RECOMMENDED at Tri-Rivers: one cell, 4 a day, text at crossing and at clear | 1 | 13300 | 5 | 4 | 2.9995 | 104 | 0 | 16.2369 | 26.339 | 2.1949 | Passes 24 months. This is the case SP-14 2.04 asks for |
| same, at the worst trial manhole (unit 2) | 1 | 13300 | 5 | 4 | 3.099 | 104 | 0 | 16.6631 | 25.6797 | 2.14 | Still passes, with little to spare |
| same, with a cover antenna (20 sites allowed) | 1 | 13300 | 5 | 4 | 1.2993 | 104 | 0 | 8.9515 | 46.9373 | 3.9114 | Use the 20 at the worst-signal sites |
| same, in open air with good signal | 1 | 13300 | 5 | 4 | 0.8551 | 104 | 0 | 7.0481 | 58.9895 | 4.9158 | What a brochure could say for outdoor sites |
| same, but Terry's example event setting (1 min samples, upload every 15 min) | 1 | 13300 | 5 | 4 | 2.9995 | 936 | 11232 | 23.3204 | 18.4617 | 1.5385 | FAILS 24 months. The default has to be text only, not a data stream |
| same, but hourly uploads during each event | 1 | 13300 | 5 | 4 | 2.9995 | 338 | 0 | 18.1599 | 23.6048 | 1.9671 | At or just under the line |
| same, with two cells (needs B2) | 2 | 13300 | 5 | 4 | 2.9995 | 104 | 0 | 16.2369 | 51.5466 | 4.2956 | More life than anyone asks for, at \$16 and the loss of Corbin Hale |
| Halloran: 5 min, one upload a day, standard cover | 1 | 13300 | 5 | 1 | 2.9995 | 0 | 0 | 6.3835 | 64.7992 | 5.3999 | Needs 60 to 90 days per study |
| Corbin Hale: 15 min, one upload a day, metal lid | 1 | 13300 | 15 | 1 | 2.9995 | 0 | 0 | 4.8475 | 83.896 | 6.9913 | Signal under a flush-mount lid assumed as bad as a sewer cover |
| North Slough: 5 min, 4 a day, cover-antenna signal, 24 events a year | 1 | 13300 | 5 | 4 | 1.2993 | 48 | 0 | 8.7521 | 47.9637 | 3.997 | Event count and signal are my assumptions. He accepts 12 months |
| 4. How much room there is at Tri-Rivers |   |   |   |   |   |   |   |   |   |   |   |
| Most the unit can use per day and still reach 24 months, mAh | 17.8548 |   |   |   |   |   |   |   |   |   |   |
| Room left, mAh/day | 1.6179 |   |   |   |   |   |   |   |   |   |   |
| Worst average upload that still passes, mAh | 3.3771 |   |   |   |   |   |   |   |   |   |   |
| above the trial average by | 0.1259 |   |   |   |   |   |   |   |   |   |   |
| Five standard-cover manholes on one trunk stand in for about 120. Any site whose uploads average more than that figure needs one of the 20 cover antennas. The modem and antenna carry over from TL-5 (packet section 4), so I used TL-5 modem charge for TL-6. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Accuracy**

| Accuracy: what each combination can hold |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Worst case = straight sum of errors. 1 hPa of air pressure = 0.0335 ft of water. |   |   |   |   |   |   |
| Cell accuracy, share of full scale | 0.0005 | Packet section 4 |   |   |   |   |
| Air die in A3, hPa | 0.5 | Packet section 4 |   |   |   |   |
| Feet of water per hPa | 0.0335 | 100 Pa / (1000 kg/m3 x 9.807) in feet |   |   |   |   |
| Combination | Full scale, ft | Cell error, ft | Air error, ft | Worst case, ft | Root-sum-square, ft | Against the customers' numbers |
| I2 low range with A3 (my set) | 30 | 0.015 | 0.0167 | 0.0317 | 0.0225 | Meets 0.05 (Corbin Hale, Ridgeline, Prairie Union), 0.08 (Goose Creek), 0.10 (Tri-Rivers, Halloran, North Slough) |
| 200 ft range with A3 | 200 | 0.1 | 0.0167 | 0.1167 | 0.1014 | Fails 0.05, 0.08 and 0.10. Fine for Castor (0.5 ft) and Dolan (1 ft) |
| 200 ft range with A2, weather station 2 hPa off (lean) | 200 | 0.1 | 0.0669 | 0.1669 | 0.1203 | Fails 0.10 |
| 30 ft range with A2, weather station 2 hPa off | 30 | 0.015 | 0.0669 | 0.0819 | 0.0686 | Meets 0.10 and (just short of) 0.08; fails 0.05 |
| 30 ft range with A2, weather station 4 hPa off | 30 | 0.015 | 0.1338 | 0.1488 | 0.1347 | Fails everything tighter than Wexley |
| The 2 and 4 hPa weather station figures are my assumption for a station 20 to 30 miles off in settled weather and with a front between. Nobody has measured it. The next table shows how little room there is, whatever the figure. |   |   |   |   |   |   |
| Room left for air pressure error |   |   |   |   |   |   |
| Requirement | Limit, ft | Cell error, ft | Left for air, ft | Left for air, hPa |   |   |
| 0.05 ft on the 30 ft range | 0.05 | 0.015 | 0.035 | 1.046 |   |   |
| 0.08 ft on the 30 ft range | 0.08 | 0.015 | 0.065 | 1.9426 |   |   |
| 0.10 ft on the 30 ft range | 0.1 | 0.015 | 0.085 | 2.5403 |   |   |
| 0.10 ft on the 200 ft range | 0.1 | 0.1 | 0 | 0 |   |   |
| When the head is under water (A3) |   |   |   |   |   |   |
| Case | Air change, hPa | Level error if last air reading is held, ft |   |   |   |   |
| Short surcharge, quiet weather | 1 | 0.0335 |   |   |   |   |
| 4.5 h overflow with a storm passing | 3 | 0.1004 |   |   |   |   |
| 4 days under, as North Slough 2025 | 15 | 0.5019 |   |   |   |   |
| The air patch reads water pressure once the head is under, so the unit must notice and hold its last good air reading. Alarms can run on the held value. The stored record can be corrected afterward in the portal using the CHANGE at a weather station over those hours, which is a far smaller error … |   |   |   |   |   |   |
| Two checks on the packet numbers |   |   |   |   |   |   |
| If 0.05% applies to water plus air (30 + 34 ft), worst case on the low range, ft | 0.0487 | Still just inside 0.05, with nothing to spare. The packet reads as 0.05% of the water range; please confirm |   |   |   |   |
| Water density: error at 26 ft if 85 F water is read as 39 F water, ft | 0.1087 | As large as the whole SP-14 allowance. Firmware should correct for water temperature |   |   |   |   |

**Sheet: Returns recoded**

| TL-5 returns, sorted by what the bench found |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The symptom code is set before the unit is opened. I sorted all 128 by the bench finding instead. |   |   |   |   |   |   |   |
| Cause (mine) |   |   | What fixes it in TL-6 | Returns | Share |   |   |
| Vent tube or desiccant |   |   | A2 or A3: no vent tube | 31 | 0.2422 |   |   |
| Head flooded |   |   | E2: NEMA 6P. Removing the vent tube does nothing for these | 26 | 0.2031 |   |   |
| Cable jacket or gland |   |   | Not addressed by any choice. Worth a better gland | 6 | 0.0469 |   |   |
| Pitted 316L |   |   | F3: titanium option | 15 | 0.1172 |   |   |
| Other drift |   |   |   | 6 | 0.0469 |   |   |
| Flat battery, no fault |   |   | C1 with H2, 4 uploads a day | 14 | 0.1094 |   |   |
| Communications |   |   |   | 13 | 0.1016 |   |   |
| Physical damage |   |   |   | 9 | 0.0703 |   |   |
| Setup |   |   |   | 8 | 0.0625 |   |   |
| Total |   |   |   | 128 |   |   |   |
| Of which coded MOIST |   |   | First three rows | 63 |   |   |   |
| Some RMA numbers appear twice in the log with different serial numbers; I treated each serial as one return. |   |   |   |   |   |   |   |
| RMA | Received | Serial | Account | Application | Code | Bench finding | Cause (mine) |
| RMA-3301 | 2024-02-01 | TL5-232739 | Corbin Hale Environmental | Monitoring well | DRIFT | Out of cal, re-zeroed | Other drift |
| RMA-3304 | 2024-02-05 | TL5-229111 | City of Larkspur | Wet well | COMM | Antenna connector broken | Communications |
| RMA-3307 | 2024-02-06 | TL5-247468 | Landry-Voss stock sale | Irrigation / pond | MOIST | Vent tube moisture. Customer splice in cable | Vent tube or desiccant |
| RMA-3307 | 2024-02-26 | TL5-256767 | City of Larkspur | Wet well | MOIST | Head full of water. Silt line inside lid | Head flooded |
| RMA-3310 | 2024-02-28 | TL5-221860 | Halloran &amp; Pike Engineers | Sewer manhole | BATT | Pack depleted. No fault found, 5 months in service | Flat battery, no fault |
| RMA-3313 | 2024-03-25 | TL5-236003 | Corbin Hale Environmental | Monitoring well | COMM | SIM failure | Communications |
| RMA-3313 | 2024-03-29 | TL5-238785 | Corbin Hale Environmental | Monitoring well | MOIST | Desiccant pack pink, water bead in vent tube at head fitting | Vent tube or desiccant |
| RMA-3316 | 2024-04-15 | TL5-236342 | Landry-Voss stock sale | Irrigation / pond | CONFIG | Wrong offset entered, no fault | Setup |
| RMA-3319 | 2024-04-17 | TL5-223541 | Halloran &amp; Pike Engineers | Sewer manhole | MOIST | Mud inside head. Desiccant still blue | Head flooded |
| RMA-3319 | 2024-04-18 | TL5-216167 | Halloran &amp; Pike Engineers | Sewer manhole | BATT | Pack depleted. No fault found, 5 months in service | Flat battery, no fault |
| RMA-3322 | 2024-05-10 | TL5-257632 | Halloran &amp; Pike Engineers | Sewer manhole | PHYS | Cable cut by contractor | Physical damage |
| RMA-3325 | 2024-05-16 | TL5-251540 | Corbin Hale Environmental | Monitoring well | MOIST | Vent tube kinked and wet at strain relief | Vent tube or desiccant |
| RMA-3325 | 2024-05-20 | TL5-213352 | Corbin Hale Environmental | Monitoring well | MOIST | Vent path blocked by water slug, offset 0.2 ft | Vent tube or desiccant |
| RMA-3328 | 2024-05-22 | TL5-251303 | Corbin Hale Environmental | Monitoring well | MOIST | Moisture in vent, reading walks with temperature. Desiccant not changed in 14 mo | Vent tube or desiccant |
| RMA-3331 | 2024-06-03 | TL5-218510 | Landry-Voss stock sale | Irrigation / pond | MOIST | Condensate in vent capillary. Replaced cable assy | Vent tube or desiccant |
| RMA-3331 | 2024-06-24 | TL5-241200 | Corbin Hale Environmental | Monitoring well | COMM | No fault found, carrier outage | Communications |
| RMA-3334 | 2024-06-27 | TL5-212341 | Landry-Voss stock sale | Irrigation / pond | CONFIG | Wrong offset entered, no fault | Setup |
| RMA-3337 | 2024-07-03 | TL5-245644 | Corbin Hale Environmental | Monitoring well | MOIST | Moisture in vent, reading walks with temperature. Desiccant not changed in 14 mo | Vent tube or desiccant |
| RMA-3337 | 2024-07-08 | TL5-218598 | Ridgeline Waste Services | Leachate | MOIST | Desiccant spent. Dried, recal, returned | Vent tube or desiccant |
| RMA-3340 | 2024-07-15 | TL5-239620 | Halloran &amp; Pike Engineers | Sewer manhole | BATT | Pack depleted. No fault found, 5 months in service | Flat battery, no fault |
| RMA-3343 | 2024-07-17 | TL5-259491 | Halloran &amp; Pike Engineers | Sewer manhole | MOIST | Enclosure flooded through cable gland and lid under head of water. Cell good | Head flooded |
| RMA-3343 | 2024-07-22 | TL5-235426 | Landry-Voss stock sale | Irrigation / pond | CONFIG | Wrong offset entered, no fault | Setup |
| RMA-3346 | 2024-07-25 | TL5-243834 | Halloran &amp; Pike Engineers | Sewer manhole | BATT | Pack depleted. No fault found, 5 months in service | Flat battery, no fault |
| RMA-3349 | 2024-08-06 | TL5-232424 | Landry-Voss stock sale | Irrigation / pond | CONFIG | Wrong offset entered, no fault | Setup |
| RMA-3349 | 2024-08-12 | TL5-253527 | Halloran &amp; Pike Engineers | Sewer manhole | MOIST | Silt and grit inside enclosure, gasket imprint good, vent dry | Head flooded |
| RMA-3352 | 2024-08-12 | TL5-242175 | Halloran &amp; Pike Engineers | Sewer manhole | MOIST | Mud inside head. Desiccant still blue | Head flooded |
| RMA-3355 | 2024-08-21 | TL5-246042 | City of Larkspur | Wet well | MOIST | Head was submerged, board corroded. Cell and cable test good | Head flooded |
| RMA-3355 | 2024-09-06 | TL5-212407 | Landry-Voss stock sale | Irrigation / pond | MOIST | Vent tube wet full length. Cell OK once dried | Vent tube or desiccant |
| RMA-3358 | 2024-09-09 | TL5-243989 | Corbin Hale Environmental | Monitoring well | MOIST | Jacket cut at gland, water tracked to board | Cable jacket or gland |
| RMA-3361 | 2024-09-23 | TL5-248726 | Landry-Voss stock sale | Irrigation / pond | MOIST | Cable jacket chewed, wicked to head | Cable jacket or gland |
| RMA-3361 | 2024-09-23 | TL5-215519 | City of Alder Creek | Storm culvert | BATT | Pack depleted. No fault found, 5 months in service | Flat battery, no fault |
| RMA-3364 | 2024-09-23 | TL5-254663 | Landry-Voss stock sale | Irrigation / pond | CONFIG | Wrong offset entered, no fault | Setup |
| RMA-3367 | 2024-10-02 | TL5-242941 | Halloran &amp; Pike Engineers | Sewer manhole | MOIST | Silt and grit inside enclosure, gasket imprint good, vent dry | Head flooded |
| RMA-3367 | 2024-10-04 | TL5-251974 | Corbin Hale Environmental | Monitoring well | MOIST | Vent path blocked by water slug, offset 0.2 ft | Vent tube or desiccant |
| RMA-3370 | 2024-10-14 | TL5-234691 | Corbin Hale Environmental | Monitoring well | MOIST | Insect nest in vent fitting, wet behind it | Vent tube or desiccant |
| RMA-3373 | 2024-10-18 | TL5-232515 | Corbin Hale Environmental | Monitoring well | COMM | No fault found, carrier outage | Communications |
| RMA-3373 | 2024-10-31 | TL5-225243 | City of Larkspur | Wet well | MOIST | Standing water in head. Lid screws tight. Cell good | Head flooded |
| RMA-3376 | 2024-10-31 | TL5-212176 | Dolan Stone Quarries | Pit sump | DRIFT | Overrange event, zero shift, cell replaced | Other drift |
| RMA-3379 | 2024-10-31 | TL5-235788 | Corbin Hale Environmental | Monitoring well | COMM | SIM failure | Communications |
| RMA-3379 | 2024-11-08 | TL5-222464 | Halloran &amp; Pike Engineers | Sewer manhole | BATT | NFF. Battery flat, 7 months. Modem log full of retries | Flat battery, no fault |
| RMA-3382 | 2024-11-13 | TL5-257050 | City of Larkspur | Wet well | COMM | Modem firmware, reflashed | Communications |
| RMA-3385 | 2024-11-14 | TL5-213507 | Halloran &amp; Pike Engineers | Sewer manhole | PHYS | Cable cut by contractor | Physical damage |
| RMA-3385 | 2024-11-15 | TL5-231488 | Halloran &amp; Pike Engineers | Sewer manhole | MOIST | Water to top of battery pack, gasket seated OK | Head flooded |
| RMA-3388 | 2024-11-18 | TL5-233755 | Halloran &amp; Pike Engineers | Sewer manhole | BATT | NFF. Battery flat, 7 months. Modem log full of retries | Flat battery, no fault |

… (84 more rows in the original file)

**Sheet: Lost quotes recoded**

| Quotes lost 2024 to 2026, sorted by the comment |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The reason code says PRICE eleven times. The comments mostly say something else. |   |   |   |   |   |   |   |
| What was missing |   |   | Units | Quotes | In my set? |   |   |
| Hazardous rating |   |   | 87 | 6 | Yes, D3 |   |   |
| Fits a 2 in. well |   |   | 53 | 3 | Yes, B1 |   |   |
| Call at high level |   |   | 35 | 2 | Yes, H2 |   |   |
| Titanium |   |   | 20 | 2 | Yes, F3 |   |   |
| Goes under water |   |   | 11 | 1 | Yes, E2 |   |   |
| SDI-12 or 4-20 mA |   |   | 40 | 2 | No |   |   |
| Price or budget |   |   | 13 | 2 | No change |   |   |
| Display |   |   | 6 | 4 | No |   |   |
| Drinking water approval |   |   | 6 | 1 | No: not in the packet |   |   |
| Satellite |   |   | 6 | 1 | No: not in the packet |   |   |
| Total |   |   | 277 | 24 |   |   |   |
| Lost for something my set has |   |   | 206 | 14 | 74% of units lost |   |   |
| Coded PRICE / of those, buyer paid more elsewhere |   |   | 146 | 62 | First number is all units coded PRICE, second is units where the comment says the competitor cost more |   |   |
| Quote | Lost | Account | TL-5 units | Reason code | Comment | What was missing (mine) | Competitor cost more? |
| Q-7714 | 2024-02-21 | Halloran &amp; Pike Engineers | 12 | PRICE | Went to rental gear with the Div 1 tag. Ours was cheaper | Hazardous rating | yes |
| Q-7731 | 2024-03-13 | Public Water Dist. 3, Osage Bend Co. | 6 | OTHER | Went ultrasonic. Wouldn't put ours in the tank | Drinking water approval |   |
| Q-7752 | 2024-04-10 | Corbin Hale Environmental | 18 | PRICE | Competitor's one-piece fits down a 2 in. well. Paid 15% more for it | Fits a 2 in. well | yes |
| Q-7766 | 2024-05-02 | Meadow Branch Golf | 2 | FEATURE | Wanted a display | Display |   |
| Q-7790 | 2024-06-12 | Goose Creek Sanitary District | 10 | BUDGET | Previous superintendent. No money | Price or budget |   |
| Q-7803 | 2024-07-17 | City of Pruitt Ford | 14 | FEATURE | No hazardous rating, consultant threw us out | Hazardous rating |   |
| Q-7811 | 2024-08-07 | Hale Bros Farms | 3 | PRICE | Bought a float | Price or budget |   |
| Q-7829 | 2024-09-18 | Black Fork Conservation Trust | 6 | FEATURE | No satellite | Satellite |   |
| Q-7840 | 2024-10-09 | Ridgeline Waste Services | 8 | DELIVERY | Wanted titanium, we quoted 14 weeks special | Titanium |   |
| Q-7855 | 2024-11-06 | Village of East Cordova | 9 | PRICE | Spec was Class I Div 1. We took exception | Hazardous rating |   |
| Q-7869 | 2024-12-11 | Four-State Groundwater Network | 16 | FEATURE | No SDI-12 | SDI-12 or 4-20 mA |   |
| Q-7882 | 2025-01-22 | Tower Grove Nursery | 1 | PRICE | Display, wanted it at \$300 | Display |   |
| Q-7895 | 2025-02-19 | Corbin Hale Environmental | 20 | PRICE | Flush-mounts. Same competitor as last time | Fits a 2 in. well |   |
| Q-7907 | 2025-03-26 | City of Larkspur | 22 | PRICE | They wanted to be called at high level, ours waits for check-in. Other brand was dearer | Call at high level | yes |
| Q-7921 | 2025-04-30 | Tri-County Drainage Dist. 4 | 11 | DELIVERY | Asked for submersible head. Offered a NEMA 4X can on a pole, no | Goes under water |   |
| Q-7938 | 2025-06-04 | Riverview Campground | 1 | FEATURE | Display | Display |   |
| Q-7950 | 2025-07-23 | Halloran &amp; Pike Engineers | 24 | FEATURE | Safety director. No rating | Hazardous rating |   |
| Q-7966 | 2025-08-20 | Vandiver Crop Nutrients | 24 | PRICE | TL-5 plus analog board too much for a wired sensor | SDI-12 or 4-20 mA |   |
| Q-7979 | 2025-09-24 | Geotech consultant, Cape Girardeau | 15 | PRICE | 2 in. wells, head too big, they bought the skinny one | Fits a 2 in. well |   |
| Q-7991 | 2025-10-22 | City of Belle Ridge | 18 | OTHER | Consultant wanted Div 1 in the wet wells | Hazardous rating |   |
| Q-8004 | 2025-12-03 | Moss Landing Marina | 2 | FEATURE | Display | Display |   |
| Q-8017 | 2026-01-14 | Southside Landfill Authority | 12 | PRICE | Their engineer wanted titanium | Titanium |   |
| Q-8026 | 2026-02-11 | Bluff City Levee Board | 13 | FEATURE | High water call-out | Call at high level |   |
| Q-8039 | 2026-03-18 | Village of New Haverhill | 10 | PRICE | Went with rated unit for sewer. \$140 more each than ours | Hazardous rating | yes |

**Sheet: Trial data**

| Tri-Rivers trial, daily readings (as received) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 894 unit-days, 02/04 to 05/31/2026. Last two columns are mine: mounting (Welch email 4/23) and modem charge for the day. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| date | trial\_unit | serial | rsrp\_dbm\_avg | sched\_uploads | connect\_attempts | uploads\_completed | modem\_on\_s | modem\_avg\_ma | batt\_v | head\_temp\_c | level\_max\_ft | mounting | modem mAh/day |
| 2026-02-04 | 1 | TL5-258813 | -117.6 | 4 | 7 | 4 | 270 | 167 | 3.669 | 7.5 | 1.42 | Standard cover | 12.525 |
| 2026-02-04 | 2 | TL5-258816 | -113.5 | 4 | 6 | 4 | 244 | 162 | 3.669 | 7.2 | 2.68 | Standard cover | 10.98 |
| 2026-02-04 | 3 | TL5-258819 | -105.8 | 4 | 5 | 4 | 160 | 134 | 3.67 | 7.3 | 1.87 | Cover antenna | 5.9556 |
| 2026-02-04 | 4 | TL5-258822 | -119 | 4 | 5 | 4 | 208 | 166 | 3.67 | 7.9 | 3.48 | Standard cover | 9.5911 |
| 2026-02-04 | 5 | TL5-258825 | -105.4 | 4 | 5 | 4 | 142 | 135 | 3.67 | 7.7 | 1.4 | Cover antenna | 5.325 |
| 2026-02-04 | 6 | TL5-258828 | -119.7 | 4 | 7 | 4 | 227 | 173 | 3.669 | 8.5 | 2.55 | Standard cover | 10.9086 |
| 2026-02-04 | 7 | TL5-258831 | -116.6 | 4 | 9 | 4 | 326 | 169 | 3.669 | 7.7 | 2.42 | Standard cover | 15.3039 |
| 2026-02-04 | 8 | TL5-258834 | -84.2 | 4 | 4 | 4 | 111 | 112 | 3.67 | 10.9 | 3.75 | Outside on pole | 3.4533 |
| 2026-02-05 | 1 | TL5-258813 | -118.7 | 4 | 7 | 4 | 252 | 168 | 3.668 | 6.6 | 1.35 | Standard cover | 11.76 |
| 2026-02-05 | 2 | TL5-258816 | -119.4 | 4 | 9 | 4 | 358 | 164 | 3.669 | 8.5 | 2.23 | Standard cover | 16.3089 |
| 2026-02-05 | 3 | TL5-258819 | -104 | 4 | 5 | 4 | 162 | 130 | 3.669 | 7.5 | 1.92 | Cover antenna | 5.85 |
| 2026-02-05 | 4 | TL5-258822 | -116.4 | 4 | 8 | 4 | 320 | 164 | 3.669 | 8 | 3.35 | Standard cover | 14.5778 |
| 2026-02-05 | 5 | TL5-258825 | -102.9 | 4 | 4 | 4 | 137 | 138 | 3.67 | 7.7 | 1.34 | Cover antenna | 5.2517 |
| 2026-02-05 | 6 | TL5-258828 | -117.5 | 4 | 6 | 4 | 242 | 182 | 3.669 | 7.3 | 2.55 | Standard cover | 12.2344 |
| 2026-02-05 | 7 | TL5-258831 | -119.9 | 4 | 9 | 4 | 313 | 156 | 3.669 | 7.4 | 2.95 | Standard cover | 13.5633 |
| 2026-02-05 | 8 | TL5-258834 | -89.2 | 4 | 4 | 4 | 116 | 108 | 3.67 | 11 | 3.86 | Outside on pole | 3.48 |
| 2026-02-06 | 1 | TL5-258813 | -121.9 | 4 | 7 | 4 | 250 | 182 | 3.668 | 7.6 | 1.13 | Standard cover | 12.6389 |
| 2026-02-06 | 2 | TL5-258816 | -116.4 | 4 | 5 | 4 | 199 | 172 | 3.668 | 7.2 | 2.28 | Standard cover | 9.5078 |
| 2026-02-06 | 3 | TL5-258819 | -100.3 | 4 | 4 | 4 | 118 | 133 | 3.669 | 8.4 | 1.7 | Cover antenna | 4.3594 |
| 2026-02-06 | 4 | TL5-258822 | -120.1 | 4 | 8 | 4 | 275 | 163 | 3.668 | 7.5 | 2.9 | Standard cover | 12.4514 |
| 2026-02-06 | 5 | TL5-258825 | -105.8 | 4 | 5 | 4 | 150 | 122 | 3.67 | 6.6 | 1.35 | Cover antenna | 5.0833 |
| 2026-02-06 | 6 | TL5-258828 | -115.8 | 4 | 6 | 3 | 192 | 168 | 3.669 | 7.2 | 2.57 | Standard cover | 8.96 |
| 2026-02-06 | 7 | TL5-258831 | -118.1 | 4 | 9 | 4 | 351 | 164 | 3.668 | 6.8 | 2.75 | Standard cover | 15.99 |
| 2026-02-06 | 8 | TL5-258834 | -94 | 4 | 4 | 4 | 114 | 109 | 3.669 | 10.2 | 3.78 | Outside on pole | 3.4517 |
| 2026-02-07 | 1 | TL5-258813 | -116.3 | 4 | 8 | 4 | 312 | 168 | 3.667 | 8.4 | 1.05 | Standard cover | 14.56 |
| 2026-02-07 | 2 | TL5-258816 | -116.6 | 4 | 8 | 3 | 288 | 172 | 3.668 | 7.6 | 2.56 | Standard cover | 13.76 |
| 2026-02-07 | 3 | TL5-258819 | -107 | 4 | 5 | 4 | 167 | 117 | 3.669 | 7.4 | 1.53 | Cover antenna | 5.4275 |
| 2026-02-07 | 4 | TL5-258822 | -118.9 | 4 | 9 | 4 | 364 | 167 | 3.668 | 7.1 | 3.28 | Standard cover | 16.8856 |
| 2026-02-07 | 5 | TL5-258825 | -100 | 4 | 4 | 4 | 130 | 134 | 3.669 | 6.8 | 1.67 | Cover antenna | 4.8389 |
| 2026-02-07 | 6 | TL5-258828 | -119.7 | 4 | 6 | 4 | 217 | 167 | 3.668 | 8.2 | 2.37 | Standard cover | 10.0664 |
| 2026-02-07 | 7 | TL5-258831 | -113.3 | 4 | 7 | 4 | 264 | 182 | 3.668 | 7.1 | 2.57 | Standard cover | 13.3467 |
| 2026-02-07 | 8 | TL5-258834 | -89.3 | 4 | 4 | 4 | 119 | 112 | 3.669 | 11.2 | 3.8 | Outside on pole | 3.7022 |
| 2026-02-08 | 1 | TL5-258813 | -117 | 4 | 8 | 4 | 300 | 161 | 3.666 | 8.2 | 1.48 | Standard cover | 13.4167 |
| 2026-02-08 | 2 | TL5-258816 | -120.3 | 4 | 7 | 4 | 268 | 172 | 3.667 | 8.7 | 2.23 | Standard cover | 12.8044 |
| 2026-02-08 | 3 | TL5-258819 | -108.7 | 4 | 4 | 4 | 117 | 121 | 3.669 | 7.1 | 1.64 | Cover antenna | 3.9325 |
| 2026-02-08 | 4 | TL5-258822 | -116.9 | 4 | 7 | 4 | 256 | 157 | 3.668 | 7.9 | 2.81 | Standard cover | 11.1644 |
| 2026-02-08 | 5 | TL5-258825 | -104.8 | 4 | 5 | 4 | 174 | 136 | 3.669 | 8.2 | 1.77 | Cover antenna | 6.5733 |
| 2026-02-08 | 6 | TL5-258828 | -114.1 | 4 | 6 | 4 | 222 | 166 | 3.667 | 8 | 2.02 | Standard cover | 10.2367 |
| 2026-02-08 | 7 | TL5-258831 | -115.2 | 4 | 6 | 4 | 264 | 166 | 3.667 | 7.7 | 2.66 | Standard cover | 12.1733 |
| 2026-02-08 | 8 | TL5-258834 | -91.6 | 4 | 4 | 4 | 113 | 116 | 3.669 | 10.6 | 3.83 | Outside on pole | 3.6411 |
| 2026-02-09 | 1 | TL5-258813 | -116.2 | 4 | 6 | 4 | 227 | 166 | 3.666 | 7.2 | 0.98 | Standard cover | 10.4672 |
| 2026-02-09 | 2 | TL5-258816 | -119.7 | 4 | 9 | 4 | 340 | 174 | 3.666 | 8.1 | 2.26 | Standard cover | 16.4333 |
| 2026-02-09 | 3 | TL5-258819 | -104 | 4 | 4 | 4 | 143 | 125 | 3.668 | 7.8 | 1.69 | Cover antenna | 4.9653 |
| 2026-02-09 | 4 | TL5-258822 | -111.3 | 4 | 8 | 4 | 298 | 156 | 3.667 | 7.5 | 2.88 | Standard cover | 12.9133 |
| 2026-02-09 | 5 | TL5-258825 | -102.7 | 4 | 4 | 4 | 149 | 126 | 3.669 | 7.9 | 1.77 | Cover antenna | 5.215 |
| 2026-02-09 | 6 | TL5-258828 | -115.3 | 4 | 6 | 4 | 240 | 183 | 3.667 | 6.9 | 2.4 | Standard cover | 12.2 |
| 2026-02-09 | 7 | TL5-258831 | -121.7 | 4 | 10 | 4 | 372 | 163 | 3.666 | 7.7 | 3.05 | Standard cover | 16.8433 |
| 2026-02-09 | 8 | TL5-258834 | -82.8 | 4 | 4 | 4 | 109 | 109 | 3.669 | 11.4 | 3.94 | Outside on pole | 3.3003 |
| 2026-02-10 | 1 | TL5-258813 | -115.1 | 4 | 7 | 4 | 254 | 161 | 3.665 | 8 | 1.49 | Standard cover | 11.3594 |
| 2026-02-10 | 2 | TL5-258816 | -112.9 | 4 | 7 | 4 | 241 | 167 | 3.666 | 7.3 | 2.72 | Standard cover | 11.1797 |
| 2026-02-10 | 3 | TL5-258819 | -98.4 | 4 | 4 | 4 | 127 | 129 | 3.668 | 7.8 | 1.59 | Cover antenna | 4.5508 |
| 2026-02-10 | 4 | TL5-258822 | -116.4 | 4 | 7 | 4 | 229 | 181 | 3.667 | 8 | 3.48 | Standard cover | 11.5136 |
| 2026-02-10 | 5 | TL5-258825 | -104.6 | 4 | 5 | 4 | 161 | 131 | 3.669 | 8.3 | 1.76 | Cover antenna | 5.8586 |
| 2026-02-10 | 6 | TL5-258828 | -117.8 | 4 | 8 | 4 | 307 | 162 | 3.666 | 7.6 | 2.62 | Standard cover | 13.815 |
| 2026-02-10 | 7 | TL5-258831 | -111.1 | 4 | 8 | 4 | 300 | 173 | 3.666 | 8 | 2.68 | Standard cover | 14.4167 |
| 2026-02-10 | 8 | TL5-258834 | -90.2 | 4 | 4 | 4 | 119 | 109 | 3.669 | 12.4 | 3.94 | Outside on pole | 3.6031 |
| 2026-02-11 | 1 | TL5-258813 | -117.6 | 4 | 9 | 4 | 359 | 167 | 3.665 | 6.6 | 1.48 | Standard cover | 16.6536 |

… (837 more rows in the original file)
