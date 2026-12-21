# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Research\_Goals\_2027.docx

[Open the file](output/Research_Goals_2027.docx) · Word document, 47 KB

Alan Oliver, Research. For approval at leadership staff, Thursday, December 17, 2026.

#### 1. Summary

Research puts company goals 1 to 3 first. We are committing to:

- **Model 820 (goal 1).** By May 14, one almond detector that catches 98.0% of glass and stone and 92.0% of shell fragments, in 30 ms per frame on the 820’s computer. Today it catches 96.5% and 86.9%, and takes 41.2 ms.

- **In-shell walnuts (goal 2).** 90% of mold and insect damage caught on our own test set by August 13, software on both trial machines by August 27, and written results to both growers by December 3.

- **Setup time (goal 3).** Median tuning time on new installs down from 26.25 hours to 12, July through December. This is the commitment we are least sure of. By our estimate, self-calibration alone gets us to about 13.5 hours.

After those come drift alerts for service contracts (goal 5) and a small amount of longer-range work. Pistachio sorting is not in the plan. Section 6 gives the reason.

What we need most from others:

- **Regina:** a purchase order for the second walnut camera by January 15.

- **Robert:** self-calibration used on every new install from July 1, and threshold-setting hours logged separately at the two January installs.

- **Platform Software:** self-calibration in the June release for the 640, out by June 30.

The first half of the year is full. Anything added before July means something else comes out.

#### 2. Close-out of 2026

Objectives closed at 0.9, 0.7 and 0.7. Run numbers (R26-) refer to the benchmark log.

| **KR** | **Key result**                                                             | **Baseline**         | **Target** | **Result**                                 | **Score** |
|--------|----------------------------------------------------------------------------|----------------------|------------|--------------------------------------------|-----------|
| **O1** | **Catch more foreign material in almonds on the 640**                      |                      |            |                                            | **0.9**   |
| 1.1    | Glass and stone detection, pooled                                          | 93.1% (R26-027)      | 97.0%      | 96.7% (R26-047)                            | 0.9       |
| 1.2    | Shell fragment detection                                                   | 79.3% (R26-027)      | 90.0%      | 87.7% (R26-047)                            | 0.8       |
| 1.3    | Detector time per frame, 99th percentile                                   | 52 ms (R26-003)      | 35 ms      | 33.6 ms (R26-047)                          | 1.0       |
| **O2** | **Make new machines quicker to set up**                                    |                      |            |                                            | **0.7**   |
| 2.1    | Median tuning hours, new almond installs, July to December                 | 31.0 h (13 installs) | 20.0 h     | 23.5 h (17 installs)                       | 0.7       |
| 2.2    | New-install sites commissioned with self-calibration                       | 0                    | 6 sites    | 4 sites                                    | 0.7       |
| **O3** | **Be ready to decide on in-shell walnuts**                                 |                      |            |                                            | **0.7**   |
| 3.1    | Walnut test set WAL-T2 frozen, at least 40,000 good nuts and 1,500 defects | None                 | Sept 30    | Sept 4, with 41,208 good and 1,800 defects | 1.0       |
| 3.2    | Go or no-go on SWIR (short-wave infrared) imaging for in-shell walnuts     | None                 | June 30    | Go, Aug 19 (one quarter late)              | 0.7       |
| 3.3    | Invention disclosures filed with counsel                                   | 0                    | 2 filed    | 1 filed                                    | 0.5       |

**O1.** The 1.1 and 1.2 baselines differ from the tracker. The old test set, ALM-T3, shared near-duplicate frames with our training data and read high, so it was retired in July. Following the planning guide, we score from the same January model re-run on the new set, ALM-T4. The old baselines (95.1% and 84.0%) would have given 0.8 and 0.6, but that compares two different tests. Thin, edge-on shell is still the main miss.

**O2.** The four sites with self-calibration had a median of 12.75 hours. The 13 almond sites without it had 25.0. The tool reached Field Service on August 28, and two planned sites slipped to January when the customers moved their dates. Scores use the field log exported December 9. No more almond installs are booked this year.

**O3.** The walnut test set was on time. The SWIR decision was late because the loan camera failed in May.

**The misses.** Only 3.3 is under 0.7. We are carrying it over as key result 4.1, because the self-calibration disclosure is half written and the tool goes into general release in June. Shell detection (1.2) continues in objective 1 below, and setup time (2.1 and 2.2) in objective 3.

#### 3. Objectives and key results

All dates are 2027. “Detection” is the share of defects caught while rejecting no more than 1.0% of good almonds, or 2.0% of good in-shell walnuts. It counts only from a run of record: a logged run on a frozen test set. Committed means another department is planning around it and we expect to score 1.0. Stretch means 0.7 would be a good year.

##### Objective 1. Get the almond detector onto the Model 820

Serves company goal 1 (launch the 820) and goal 4 (margin).

| **KR** | **Key result**                         | **Baseline**                           | **Target**            | **How it is measured**                                                                 | **Owner**      | **Due** | **Type**  |
|--------|----------------------------------------|----------------------------------------|-----------------------|----------------------------------------------------------------------------------------|----------------|---------|-----------|
| 1.1    | Larger almond test set, ALM-T5, frozen | 880 glass and stone pieces (ALM-T4)    | At least 1,480 pieces | Count at freeze, no frames shared with training data. Model 6.1 re-run on it by Feb 26 | Aaron Ferguson | Feb 19  | Committed |
| 1.2    | Glass and stone detection, pooled      | 96.5% (849 of 880, model 6.1, R26-048) | 98.0%                 | Run of record on ALM-T5, on the 820’s Orin NX computer                                 | Luz Fields     | May 14  | Committed |
| 1.3    | Shell fragment detection               | 86.9% (1,656 of 1,906, R26-048)        | 92.0%                 | Same run as 1.2                                                                        | Luz Fields     | May 14  | Committed |
| 1.4    | Detector time per frame on the Orin NX | 41.2 ms (R26-048)                      | 30 ms or less         | 99th percentile, all processing included, same run as 1.2                              | Jose Sorensen  | May 14  | Committed |

**Why 30 ms.** A piece takes 80 ms to travel the 400 mm from camera to air nozzles at 5.0 m/s. Image capture takes 28 ms, the valves 18 and the timing reserve 4. That leaves 30.

**How we get there.** One model has to pass all three tests in one run. Today the more accurate model is too slow, and the fast one misses too much: the half-width version tried in November ran in 28.4 ms but caught only 82.0% of shell (a development run). Jose will prune less, train the small model from the full one and move image cropping to the GPU. Luz will use two-frame input and harder training samples for edge-on shell and clear glass lying flat. She fixes the input format by March 19 so Jose’s timing work holds, and has a release candidate by April 30. Staying on the smaller computer is what saves \$1,150 a machine.

**Why a bigger test set.** With 880 pieces, a 98.0% result is uncertain by ±0.9 points. Our rule allows half the gain we claim, or ±0.76. With 1,480 pieces it is ±0.72. Progress on 1.2 and 1.3 counts from the February re-run, and the targets stay put. Shell already passes (±1.2 against ±2.6 allowed).

##### Objective 2. Prove in-shell walnut sorting through one harvest

Serves company goal 2 (enter in-shell walnuts).

| **KR** | **Key result**                                                        | **Baseline**                                                | **Target** | **How it is measured**                                                             | **Owner**          | **Due** | **Type**  |
|--------|-----------------------------------------------------------------------|-------------------------------------------------------------|------------|------------------------------------------------------------------------------------|--------------------|---------|-----------|
| 2.1    | Mold and insect damage detection, pooled                              | 83.0% (954 of 1,150, color and near-infrared only, R26-044) | 90.0%      | Run of record on WAL-T2 with SWIR added, on the 640’s AGX Orin computer            | Aaron Ferguson     | Aug 13  | Committed |
| 2.2    | Trial machines running the 2.1 software with a calibrated SWIR camera | None                                                        | 2 machines | Software release and calibration check logged for each machine                     | Aaron Ferguson     | Aug 27  | Committed |
| 2.3    | Growers holding written trial results                                 | None                                                        | 2 growers  | Reports sent, with detection and false rejects for each machine, Sept 13 to Nov 12 | Bradley Vandenberg | Dec 3   | Committed |

Mold under the shell hardly shows in color or near-infrared images. A November development run with SWIR caught 88.5% on the third of the test set we had captured. That says 90% is in reach, but it is not a baseline. The SWIR model took 40.7 ms per frame, inside the 52 ms the 640 ran with at the start of 2026. Aaron will capture the rest of the set, train the model on it and calibrate both trial machines. He is on leave from August 30 to November 19, so 2.1 is due two weeks before the software date. Bradley works alongside him from August 16, then runs the trials. The test set is large enough (±1.7 points against ±3.5 allowed). The purchase that goal 2 also calls for is Regina’s to land. Our part is the evidence.

##### Objective 3. Halve setup time, and warn before performance slips

Serves company goal 3 (setup time) and goal 5 (service contracts).

| **KR** | **Key result**                                                                                                  | **Baseline**                                    | **Target**                      | **How it is measured**                                                                | **Owner**          | **Due** | **Type**  |
|--------|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------------|---------------------------------|---------------------------------------------------------------------------------------|--------------------|---------|-----------|
| 3.1    | Median tuning hours, all new installs, every commodity                                                          | 26.25 h (28 installs, July to Dec 2026)         | 12.0 h or less                  | Field Service log, new installs commissioned July 1 to Dec 31                         | Bradley Vandenberg | Dec 31  | Committed |
| 3.2    | Commodities a field tech can self-calibrate without Research: almonds, shelled walnuts, pistachios, dried fruit | 0 of 4 (almond trial version only)              | 4 of 4, with almonds by June 30 | In released software, and checked by a field tech on a machine running that product   | Bradley Vandenberg | Sept 30 | Committed |
| 3.3    | Median tuning hours where self-calibration and automatic thresholds are both used                               | 12.75 h (self-calibration only, 4 almond sites) | 9.5 h or less                   | Field Service log, at least 5 new installs. First version to Field Service by Sept 30 | Alan Oliver        | Dec 31  | Committed |
| 3.4    | Customer machines sending drift alerts to Field Service                                                         | None                                            | 10 machines                     | Machines live, with each alert logged as real or false                                | Jose Sorensen      | Nov 30  | Stretch   |

**Self-calibration is not enough for goal 3.** Suppose 2027 installs match the second half of 2026 in mix and dates, and every commodity does as well as the first four almond sites once it is covered. The median is then about 13.5 hours. Walnut, pistachio and dried fruit installs before September 30 still get no help. To reach 12, automatic thresholds have to save about three more hours per site from October 1. In that tool the machine picks about 100 images it is unsure of in the first hour, the tech labels them, and it sets its own reject thresholds. The new scientist starting April 5 does most of the work.

**We will know early.** The log does not show how long thresholds take. If Robert’s techs record it at the two January installs, the first-quarter review can say whether 12 hours is realistic. The estimate rests on four sites, so it will move. We mark 3.1 Committed because Robert’s goal rests on it. If January shows 12 is out of reach, we will reset it with him and Lawrence then, not in December. We have not counted the two in-shell trial machines as new installs. Robert should confirm that.

**Drift alerts** watch each machine’s scores for lamp aging and dirty windows. Customers have told us they would pay for that kind of warning.

##### Objective 4. Protect the work and prepare for later crops

The group’s own objective.

| **KR** | **Key result**                                                                     | **Baseline**                  | **Target**       | **How it is measured**                                                                                 | **Owner**   | **Due** | **Type**  |
|--------|------------------------------------------------------------------------------------|-------------------------------|------------------|--------------------------------------------------------------------------------------------------------|-------------|---------|-----------|
| 4.1    | Self-calibration disclosure filed with counsel (carried over)                      | Half written                  | Filed            | Filing date                                                                                            | Alan Oliver | Feb 26  | Committed |
| 4.2    | Glare normalization paper submitted                                                | Not submitted                 | Submitted        | Submission date, after counsel clears it                                                               | Alan Oliver | Nov 19  | Stretch   |
| 4.3    | Gain in mold and insect detection from a model pretrained on unlabeled belt images | None (comparison not run yet) | 5 points or more | Two runs of record on WAL-T2, with and without pretraining, each using half the walnut training labels | Luz Fields  | Dec 17  | Stretch   |

Self-calibration has been at customer sites since September 14, so counsel should confirm the patent deadline when we file. Key result 4.3 tests whether three years of stored belt images can cut the labeling each new crop needs. Five points is a gain this test set is large enough to prove.

#### 4. Fit with company goals

| **Company goal**             | **Lead**                  | **What Research does**                                                                                         |
|------------------------------|---------------------------|----------------------------------------------------------------------------------------------------------------|
| 1\. Launch the Model 820     | Regina Castro             | Objective 1.                                                                                                   |
| 2\. Enter in-shell walnuts   | Regina Castro             | Objective 2.                                                                                                   |
| 3\. Halve setup time         | Robert Garrett            | Objective 3, key results 3.1 to 3.3.                                                                           |
| 4\. Gross margin to 44%      | Regina Castro, Operations | Key result 1.4 only, which keeps the 820 on the smaller computer. Nothing else in the plan is aimed at margin. |
| 5\. Service contracts to 50% | Robert Garrett            | Key result 3.4 only, as a ten-machine pilot. It will not move the 2027 contract figure much by itself.         |

#### 5. Capacity

All figures are person-weeks. Goals may use up to 80% of what is available. The rest goes to product support and small experiments, including fixes from the 820 pilots.

|                                   | **Q1**   | **Q2**   | **Q3**   | **Q4**   | **Year**  |
|-----------------------------------|----------|----------|----------|----------|-----------|
| **Available**                     | **43.9** | **51.1** | **57.7** | **49.8** | **202.5** |
| **80% limit**                     | **35.1** | **40.9** | **46.2** | **39.8** | **162.0** |
| Almond detector for the 820 (I-1) | 13       | 12       | –        | –        | 25        |
| Fit on the Orin NX (I-2)          | 10       | 8        | –        | –        | 18        |
| Larger almond test set (I-3)      | 5        | –        | –        | –        | 5         |
| SWIR for in-shell walnuts (I-4)   | 6        | 14       | 8        | –        | 28        |
| Walnut harvest trials (I-7)       | –        | –        | 4        | 6        | 10        |
| Self-calibration (I-5)            | –        | 6        | 10       | 6        | 22        |
| Automatic thresholds (I-6)        | –        | –        | 8        | 8        | 16        |
| Drift alerts (I-8)                | –        | –        | 6        | 8        | 14        |
| Disclosures and paper (I-12)      | 1        | –        | 2        | 2        | 5         |
| Pretraining, small version (I-10) | –        | –        | 4        | 8        | 12        |
| **Planned**                       | **35**   | **40**   | **42**   | **38**   | **155**   |
| **Left under the limit**          | **0.1**  | **0.9**  | **4.2**  | **1.8**  | **7.0**   |

The twelve proposals add up to 217 person-weeks against a limit of 162. Estimates are the authors’ own. We also moved work around to fit people, not just totals. Aaron takes the almond test set from Luz, whose two first-quarter projects need 18 weeks against the 12 she has. Luz and the new scientist help Bradley in the third quarter, when his two projects need 14 weeks against 11. The intern helps Aaron finish the walnut work before his leave.

The freeze on May 14 is only halfway through the second quarter, so 820 work gets first call on everyone until then. Most walnut training and self-calibration packaging falls between May 14 and June 30.

#### 6. Not doing this year

| **Proposal**                                     | **Decision**                                       | **Reason**                                                                                                                                                                                                                                                                                                                                                                |
|--------------------------------------------------|----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pistachio open and closed shell (I-9)            | Left out                                           | The company goals rule out a second crop program alongside in-shell walnuts. It also does not fit: with drift alerts in the plan, its 24 person-weeks put us over the limit in both the third and fourth quarters. And it starts from nothing. We have no frozen pistachio test set, and our almond model caught only 52% of shell on a trial pistachio set in September. |
| Learned ejector timing (I-11)                    | Left out                                           | A good idea that no customer or department has asked for. It needs 10 person-weeks in the first half, when we have 1. Worth another look for 2028.                                                                                                                                                                                                                        |
| Self-supervised pretraining, full version (I-10) | Cut from 30 person-weeks to 12, moved to Q3 and Q4 | The full version would take 8 person-weeks in the second quarter, when 820 and walnut work needs them. The small version covers one model, almonds and walnuts only.                                                                                                                                                                                                      |

**For Robert’s two pistachio customers:** new pistachio installs get self-calibration by September 30, which should cut setup time on the current color sorting. It does not add open and closed shell sorting. If Robert writes up what each customer needs, the volume and the price by October 29, we will weigh it for 2028.

If the second half runs short, pretraining goes first and drift alerts second. The other proposals are in the plan at the authors’ full estimates.

#### 7. Dependencies and risks

| **What we need**                                                                                                                                       | **From**                                  | **By**      |
|--------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|-------------|
| Purchase order for the second SWIR camera. Delivery is quoted at 14 weeks, so January 15 means April 23. January 29 is the last workable date (May 7). | Regina Castro                             | Jan 15      |
| Threshold-setting hours logged separately at the two January self-calibration installs                                                                 | Robert Garrett                            | Jan 31      |
| About 600 new glass and stone pieces labeled, with an option on 400 more                                                                               | Outside labeling service, booked by Aaron | Feb 12      |
| Self-calibration included in the June release for the 640                                                                                              | Platform Software                         | June 30     |
| Bradley back full time from the 820 mechanical team                                                                                                    | Regina Castro                             | July 1      |
| Self-calibration used on every new install. Since August 28 it was used on 4 of 10 almond installs.                                                    | Robert Garrett                            | From July 1 |
| Both 640 trial machines available for camera fitting and calibration                                                                                   | Operations                                | July 19     |
| Ten machines chosen for the drift alert pilot                                                                                                          | Robert Garrett                            | Sept 15     |

The risks, most serious first:

| **What could go wrong**                                                                                                     | **How we would know**                           | **What we would do**                                                                                                                                                                      |
|-----------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The 820 detector is accurate or fast by May 14, but not both                                                                | Joint test on the Orin NX, April 16             | Tell Regina that week. The fallback we would propose is slower pilots: at today’s 41.2 ms the belt can run at about 4.4 m/s, not 5.0. A bigger computer would give up the \$1,150 saving. |
| First-half work overruns. We have 1 person-week to spare.                                                                   | Monthly count against the table in section 5    | Ask Regina to end Bradley’s loan early. Ending it March 31 would add about 5 person-weeks to the second-quarter limit.                                                                    |
| Automatic thresholds save less than three hours a site                                                                      | January installs, then the third-quarter median | Say so at the first-quarter review, and agree with Robert what figure is realistic.                                                                                                       |
| Self-calibration does not carry over to the 820, whose installs from September count in goal 3. It has only run on the 640. | Test on a pilot 820 in June                     | Fix it before the August 6 freeze, ahead of the other commodities.                                                                                                                        |
| The second SWIR camera is late, or fails as the loan camera did                                                             | Vendor date, checked monthly                    | Finish the test set and training on the camera we own. If no second camera is in hand by July 19, tell Regina that one trial machine is at risk.                                          |
| Model 6.1 scores higher on ALM-T5 than its 96.5% today. The gain to prove shrinks, and 1,480 pieces become too few.         | February 26 re-run                              | Use the option on 400 more pieces. That covers a score of up to about 96.7%. Above that we would need still more before May 14.                                                           |
