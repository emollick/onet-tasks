# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-04\_Proposal\_Rev2.docx

[Open the file](inputs/26-04_Proposal_Rev2.docx) · Word document, 104 KB

**On-site acoustic classification of bearing defects for the WD-400 wayside station**

| **Proposer**      | Tariq Diaz, Principal Engineer                                                                                           |
|-------------------|--------------------------------------------------------------------------------------------------------------------------|
| **Team**          | Emma Yang (machine learning), Abebe Hunter (embedded systems), Karen Li (field data), Reggie Wright (field installation) |
| **Customer**      | Seaway Northern Railroad (SNRR)                                                                                          |
| **Revision**      | Rev 2, 27 February 2026, for Gate 1                                                                                      |
| **Period**        | 6 April 2026 to 26 February 2027                                                                                         |
| **Cost estimate** | Sent separately to Finance on form F-12                                                                                  |

#### 1. Purpose

A WD-400 station records the sound of every wheel bearing that passes it. Today the recordings are screened by a threshold on band energy, and anything suspicious is sent to our analysts in Watertown, who listen to it and call the railroad. A result usually reaches the customer the next working day.

SNRR has asked for a result while the train can still be stopped at the next siding. We propose to add an embedded processor to the WD-400 that classifies each bearing at the trackside and sends an alarm to the dispatcher without an analyst in the loop. We would prove it in a 12-week shadow pilot at three SNRR stations: SN-058 Adams, SN-082 Evans Mills and SN-107 Gouverneur.

#### 2. Requirements

These were agreed with SNRR on 3 February 2026. Minh Chavez, Product Management, holds the signed copy.

| **No.** | **Requirement**                                                                                                                                                                                                                                                 |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R1      | Detect at least 95% of bearings with a condemnable defect (cup, cone or roller), as confirmed at teardown. The result is to be demonstrated at 95% confidence, one-sided, counting each physical bearing once. Results are also to be reported by defect class. |
| R2      | No more than 1 false alarm per 50 trains at any station.                                                                                                                                                                                                        |
| R3      | Alarm message at the dispatcher within 90 seconds of the last axle clearing the array, for at least 99% of trains.                                                                                                                                              |
| R4      | Every bearing on every train, up to 800 axles, at 5 to 50 mph.                                                                                                                                                                                                  |
| R5      | Recordings needed for retraining are to reach the Watertown data store within 7 days, over the existing site link.                                                                                                                                              |
| R6      | Year-round operation on existing site power. Solar stations are to keep at least 4 days of battery autonomy with no sun.                                                                                                                                        |
| R7      | Pilot complete and demonstration report delivered to SNRR by 26 February 2027.                                                                                                                                                                                  |

#### 3. Technical approach

##### 3.1 Processing chain

Figure 1 shows the chain. As in the current WD-400 software, the whole train is recorded to local storage first. When the last axle has cleared the array, the front end steers the microphone array to each bearing in turn, and corrects for train speed using the wheel-sensor times. This gives one single-channel clip per bearing covering 6 m of travel, a little over two wheel turns. The clip is cut into 12 overlapping windows, and the classifier scores each window. The scores for one bearing are combined by the alarm logic.

*Figure 1. Processing chain at the station*

(picture)

##### 3.2 Classifier

The classifier is a convolutional front stage followed by six transformer blocks, working on log-mel spectrograms from 0.5 to 20 kHz. It has 22.4 million parameters and needs 12.1 billion multiply-accumulate operations (GMAC) per window. The band stays below the 24 kHz limit of our older WD-300 recordings, so both station models can supply training data.

##### 3.3 Embedded processor and processing time

We have chosen the Larkfield E40 module, rated at 40 TOPS for INT8 arithmetic. One window takes 12.1 GMAC, or 24.2 billion operations, so the module processes it in 24.2 / 40,000 = 0.6 ms. A typical train of 100 cars and 2 locomotives has 412 axles and 824 bearings, or 9,888 windows. The classifier therefore needs about 6 seconds per train, well inside the 90 seconds allowed by R3. Bench tests on a development kit are planned for early March and will be reported separately.

##### 3.4 Prototype results

Prototype bc-net v0.3 was trained on a random 80% of the labelled defect recordings and tested on the other 20%, together with 40,000 recordings of normal bearings.

*Table 1. Prototype results on the test recordings*

|        | **Recordings** | **Alarm** | **No alarm** | **Rate**                |
|--------|----------------|-----------|--------------|-------------------------|
| Defect | 389            | 375       | 14           | 96.4% detected          |
| Normal | 40,000         | 36        | 39,964       | 99.91% correctly passed |

#### 4. Data and evaluation

Our label inventory holds 1,946 recordings of defective bearings, collected since July 2023 from six stations on three railroads. This is the largest such set we know of outside the Class I railroads. We will audit the labels, freeze the dataset, and retrain on a random 80% of the recordings. The remaining 389 recordings are the hold-out set. At 95% detection, 389 recordings give a 95% confidence interval of about plus or minus 2.2 points, which is enough to demonstrate R1.

The acceptance targets for the hold-out evaluation are:

- at least 95% of defect recordings detected, for R1

- at least 99.9% of normal bearings correctly passed, for R2

During the shadow pilot every alarm will be logged but not sent. SNRR has agreed to pull and open each bearing that alarms, so that every pilot alarm is confirmed or refuted at its wheel shop.

#### 5. Communications

All raw audio from the pilot stations will be uploaded to Watertown, so that the network can be retrained on everything the stations hear. A train takes about 2.5 minutes to pass. At 96 kHz and 24 bit the audio rate is 0.288 MB per second, or 43 MB per train. With about 420 trains a month, each station will send about 18 GB per month. This is within the monthly data limit of both LTE stations.

#### 6. Power

Two of the three stations have utility power. SN-107 Gouverneur runs on solar power. The E40 draws about 23 W when running the network. It will stay powered with the network loaded, so that it is ready for each train, and will run for only a few minutes a day. The average added load is below 1 W, so we plan no change to the solar equipment.

#### 7. Work plan

The task list, Gantt chart and staffing are in the workbook 26-04_Schedule_and_Staffing.xlsx. The main dates are below.

| **Milestone**                                     | **Date**         |
|---------------------------------------------------|------------------|
| Project start                                     | 6 April 2026     |
| Dataset frozen                                    | 15 May 2026      |
| Classifier trained and hold-out evaluation passed | 24 July 2026     |
| Production modules received                       | 24 July 2026     |
| Classifier running at speed on E40                | 4 September 2026 |
| All three stations installed                      | 30 October 2026  |
| 12-week shadow pilot complete                     | 22 January 2027  |
| Demonstration report to SNRR                      | 26 February 2027 |

#### 8. Risks identified by the project team

| **Risk**                                                      | **Likelihood** | **Response**                                                |
|---------------------------------------------------------------|----------------|-------------------------------------------------------------|
| The classifier loses accuracy when converted to INT8          | Medium         | Retrain with quantisation in the loop; task 2.2 allows time |
| Few roller defects in the data                                | Medium         | Weight the roller class more heavily in training            |
| Water or dust in the new box                                  | Low            | Use the WD-400 enclosure supplier                           |
| A pilot alarm cannot be confirmed because the car leaves SNRR | Medium         | SNRR will hold home-road cars and notify us about others    |
| Winter weather delays the pilot                               | Low            | All trackside work is finished by the end of October        |

#### 9. Decision requested

We ask the Steering Committee to approve Gate 1 on 24 March 2026 and to release the team and the hardware order as shown in the work plan.

## 26-04\_Schedule\_and\_Staffing.xlsx

[Open the file](inputs/26-04_Schedule_and_Staffing.xlsx) · Excel workbook, 12 KB

**Sheet: Task list**

| Project 26-04  On-site acoustic bearing classification  \|  Task list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev 2, 27 Feb 2026. Prepared by T. Diaz. Durations in working weeks, Monday start, Friday finish. |   |   |   |   |   |   |   |
| ID | Task | Owner | Weeks | Predecessors | Start | Finish | Notes |
| 1.1 | Label audit and dataset freeze | K. Li | 6 |   | 2026-04-06 | 2026-05-15 |   |
| 1.2 | Port front end (beamforming, speed correction) to E40 | A. Hunter | 8 |   | 2026-04-06 | 2026-05-29 | Uses the E40 development kit already in the lab |
| 2.1 | Classifier training and hold-out evaluation | E. Yang | 10 | 1.1 | 2026-05-18 | 2026-07-24 |   |
| 2.2 | INT8 conversion and on-device optimisation | A. Hunter / E. Yang | 6 | 1.2, 2.1 | 2026-07-27 | 2026-09-04 |   |
| 3.1 | Order and receive 4 production E40 modules (3 sites + 1 spare) | T. Diaz | 8 | 1.2 | 2026-06-01 | 2026-07-24 | Order released once the front end is proven on the module. 8 weeks allowed, as for the last E-series order (2024). |
| 3.2 | Kit assembly and lab burn-in | A. Hunter | 5 | 2.2, 3.1 | 2026-09-07 | 2026-10-09 | 4 kits |
| 3.3 | Trackside installation at SN-058, SN-082, SN-107 | R. Wright | 3 | 3.2 | 2026-10-12 | 2026-10-30 | 1 week per site, one crew |
| 4.1 | Shadow pilot (alarms logged, not sent to dispatcher) | T. Diaz | 12 | 3.3 | 2026-11-02 | 2027-01-22 |   |
| 4.2 | Teardown confirmation of pilot alarms | K. Li | 4 | 4.1 | 2027-01-25 | 2027-02-19 | Bearings pulled and opened by the SNRR wheel shop |
| 4.3 | Demonstration report to SNRR | T. Diaz | 1 | 4.2 | 2027-02-22 | 2027-02-26 | Requirement R7: 26 Feb 2027 |

**Sheet: Gantt**

| Project 26-04  Gantt (weeks starting Monday) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ID | Task | 2026-04-06 | 2026-04-13 | 2026-04-20 | 2026-04-27 | 2026-05-04 | 2026-05-11 | 2026-05-18 | 2026-05-25 | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 |
| 1.1 | Label audit and dataset freeze |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.2 | Port front end (beamforming, speed correction) to E40 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.1 | Classifier training and hold-out evaluation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.2 | INT8 conversion and on-device optimisation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.1 | Order and receive 4 production E40 modules (3 sites + 1 spare) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.2 | Kit assembly and lab burn-in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.3 | Trackside installation at SN-058, SN-082, SN-107 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.1 | Shadow pilot (alarms logged, not sent to dispatcher) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.2 | Teardown confirmation of pilot alarms |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.3 | Demonstration report to SNRR |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Effort by task**

| Planned effort, share of full time while the task is running |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A task at 100% for 10 weeks is 10 person-weeks. |   |   |   |   |   |   |   |
| ID | Task | Weeks | T. Diaz | E. Yang | A. Hunter | K. Li | R. Wright |
| 1.1 | Label audit and dataset freeze | 6 | 0.05 | 0.1 | 0 | 0.5 | 0 |
| 1.2 | Port front end (beamforming, speed correction) to E40 | 8 | 0.1 | 0 | 0.75 | 0 | 0 |
| 2.1 | Classifier training and hold-out evaluation | 10 | 0.05 | 1 | 0 | 0.1 | 0 |
| 2.2 | INT8 conversion and on-device optimisation | 6 | 0.05 | 0.5 | 0.75 | 0 | 0 |
| 3.1 | Order and receive 4 production E40 modules (3 sites + 1 spare) | 8 | 0.05 | 0 | 0 | 0 | 0 |
| 3.2 | Kit assembly and lab burn-in | 5 | 0.1 | 0.1 | 0.75 | 0 | 0.1 |
| 3.3 | Trackside installation at SN-058, SN-082, SN-107 | 3 | 0.2 | 0 | 0.25 | 0 | 1 |
| 4.1 | Shadow pilot (alarms logged, not sent to dispatcher) | 12 | 0.2 | 0.2 | 0.2 | 0.2 | 0.05 |
| 4.2 | Teardown confirmation of pilot alarms | 4 | 0.15 | 0.1 | 0 | 0.5 | 0 |
| 4.3 | Demonstration report to SNRR | 1 | 0.6 | 0.2 | 0.1 | 0.2 | 0 |

**Sheet: Staff availability**

| Availability to Project 26-04, share of full time |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: Engineering resource plan, issued by J. Cooper's office, 2 Mar 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Name | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | Other commitments |
| T. Diaz | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | Remainder on WD-400 product support |
| E. Yang | 0.4 | 0.4 | 0.4 | 0.4 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | 0.8 | Committed to Project 25-11 (hot-wheel drift model) at 60% through 31 Jul 2026; 20% afterwards |
| A. Hunter | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 25% on WD-400 firmware maintenance |
| K. Li | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 50% on field data services |
| R. Wright | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | 1 | 1 | 0.2 | 0.2 | 0.2 | Field crew reserved for 26-04 in Oct and Nov |

## Bearing\_Label\_Inventory\_2026-02-28.xlsx

[Open the file](inputs/Bearing_Label_Inventory_2026-02-28.xlsx) · Excel workbook, 116 KB

**Sheet: Field notes**

| Bearing defect label inventory |   |
|---|---|
| Export of 28 Feb 2026. Maintained by K. Li, Field Data Services. |   |
| Field | Meaning |
| rec\_id | One recording: one bearing on one train pass |
| rec\_date | Date of the train pass |
| station\_id | Station that made the recording |
| station\_model | WD-300 records at 48 kHz, WD-400 at 96 kHz |
| car, axle\_pos, side | Car reporting mark and number, axle 1 to 4 from the B end, left or right |
| bearing\_id | One physical bearing. The same bearing is usually recorded on several passes before it is pulled. |
| label\_class | Defect class given when the recording was labelled: CUP (outer race), CONE (inner race), ROLLER |
| label\_source | LISTENER: labelled by ear and spectrogram only. TEARDOWN: the bearing was later opened in a shop. |
| teardown\_date | Date the bearing was opened |
| teardown\_result | Finding at teardown. CUP, CONE or ROLLER: condemnable defect of that class. NDF: no condemnable defect found. Blank: not opened. |
| shop\_report | Shop report number |

**Sheet: Recordings**

| rec\_id | rec\_date | station\_id | station\_model | car | axle\_pos | side | bearing\_id | label\_class | label\_source | teardown\_date | teardown\_result | shop\_report |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R10001 | 2023-07-08 | WR-039 | WD-300 | SLTQ 32147 | 4 | R | B0001 | CUP | TEARDOWN | 2023-08-14 | CUP | SR-23-100 |
| R10002 | 2023-07-23 | WR-014 | WD-300 | WRRC 61752 | 4 | R | B0002 | CUP | TEARDOWN | 2023-09-08 | CUP | SR-23-101 |
| R10003 | 2023-07-25 | WR-039 | WD-300 | GVHQ 81809 | 4 | R | B0003 | CONE | LISTENER |   |   |   |
| R10004 | 2023-07-26 | WR-039 | WD-300 | WRRC 35599 | 4 | L | B0004 | ROLLER | LISTENER |   |   |   |
| R10005 | 2023-07-27 | WR-039 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10006 | 2023-07-29 | WR-014 | WD-300 | WRRC 35599 | 4 | L | B0004 | ROLLER | LISTENER |   |   |   |
| R10007 | 2023-07-30 | WR-014 | WD-300 | WRRC 35599 | 4 | L | B0004 | ROLLER | LISTENER |   |   |   |
| R10008 | 2023-07-30 | WR-039 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10009 | 2023-07-30 | WR-014 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10010 | 2023-08-01 | WR-014 | WD-300 | GVHQ 81809 | 4 | R | B0003 | CONE | LISTENER |   |   |   |
| R10011 | 2023-08-01 | WR-014 | WD-300 | GVHQ 81809 | 4 | R | B0003 | CONE | LISTENER |   |   |   |
| R10012 | 2023-08-04 | WR-014 | WD-300 | WRRC 35599 | 4 | L | B0004 | ROLLER | LISTENER |   |   |   |
| R10013 | 2023-08-04 | WR-014 | WD-300 | WRRC 35599 | 4 | L | B0004 | ROLLER | LISTENER |   |   |   |
| R10014 | 2023-08-06 | WR-039 | WD-300 | GVHQ 81809 | 4 | R | B0003 | CONE | LISTENER |   |   |   |
| R10015 | 2023-08-06 | WR-014 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10016 | 2023-08-07 | WR-014 | WD-300 | WRRC 35599 | 4 | L | B0004 | ROLLER | LISTENER |   |   |   |
| R10017 | 2023-08-07 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10018 | 2023-08-08 | WR-039 | WD-300 | WRRC 35599 | 4 | L | B0004 | ROLLER | LISTENER |   |   |   |
| R10019 | 2023-08-09 | WR-014 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10020 | 2023-08-09 | WR-039 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10021 | 2023-08-12 | WR-039 | WD-300 | GVHQ 81809 | 4 | R | B0003 | CONE | LISTENER |   |   |   |
| R10022 | 2023-08-13 | WR-014 | WD-300 | GVHQ 81809 | 4 | R | B0003 | CONE | LISTENER |   |   |   |
| R10023 | 2023-08-13 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10024 | 2023-08-13 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10025 | 2023-08-17 | WR-039 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10026 | 2023-08-17 | WR-039 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10027 | 2023-08-17 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10028 | 2023-08-17 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10029 | 2023-08-18 | WR-039 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10030 | 2023-08-18 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10031 | 2023-08-18 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10032 | 2023-08-21 | WR-014 | WD-300 | NCHQ 25307 | 2 | R | B0008 | CONE | TEARDOWN | 2023-10-11 | CONE | SR-23-103 |
| R10033 | 2023-08-23 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10034 | 2023-08-23 | WR-039 | WD-300 | NCHQ 25307 | 2 | R | B0008 | CONE | TEARDOWN | 2023-10-11 | CONE | SR-23-103 |
| R10035 | 2023-08-23 | WR-014 | WD-300 | NCHQ 25307 | 2 | R | B0008 | CONE | TEARDOWN | 2023-10-11 | CONE | SR-23-103 |
| R10036 | 2023-08-25 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10037 | 2023-08-25 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10038 | 2023-08-25 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10039 | 2023-08-26 | WR-039 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10040 | 2023-08-28 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10041 | 2023-08-28 | WR-039 | WD-300 | NCHQ 40247 | 2 | R | B0009 | CONE | LISTENER |   |   |   |
| R10042 | 2023-08-29 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10043 | 2023-08-29 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10044 | 2023-08-29 | WR-039 | WD-300 | SNRR 45306 | 3 | R | B0010 | ROLLER | TEARDOWN | 2023-09-22 | ROLLER | SR-23-102 |
| R10045 | 2023-08-30 | WR-014 | WD-300 | SNRR 45306 | 3 | R | B0010 | ROLLER | TEARDOWN | 2023-09-22 | ROLLER | SR-23-102 |
| R10046 | 2023-08-31 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10047 | 2023-08-31 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10048 | 2023-09-01 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10049 | 2023-09-03 | WR-014 | WD-300 | SLTQ 57127 | 2 | R | B0005 | CUP | TEARDOWN | 2023-12-01 | CUP | SR-23-112 |
| R10050 | 2023-09-03 | OV-212 | WD-300 | FDLQ 71428 | 1 | L | B0006 | CONE | TEARDOWN | 2023-12-12 | NDF | SR-23-113 |
| R10051 | 2023-09-03 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10052 | 2023-09-03 | WR-039 | WD-300 | FDLQ 45180 | 2 | R | B0011 | ROLLER | TEARDOWN | 2023-11-19 | ROLLER | SR-23-108 |
| R10053 | 2023-09-03 | OV-212 | WD-300 | SNRR 79852 | 4 | R | B0012 | CUP | TEARDOWN | 2023-10-19 | CUP | SR-23-105 |
| R10054 | 2023-09-04 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10055 | 2023-09-04 | WR-039 | WD-300 | FDLQ 45180 | 2 | R | B0011 | ROLLER | TEARDOWN | 2023-11-19 | ROLLER | SR-23-108 |
| R10056 | 2023-09-05 | WR-014 | WD-300 | NCHQ 40247 | 2 | R | B0009 | CONE | LISTENER |   |   |   |
| R10057 | 2023-09-07 | OV-212 | WD-300 | OVRR 43215 | 1 | L | B0007 | CONE | LISTENER |   |   |   |
| R10058 | 2023-09-07 | WR-014 | WD-300 | NCHQ 40247 | 2 | R | B0009 | CONE | LISTENER |   |   |   |
| R10059 | 2023-09-08 | OV-212 | WD-300 | SNRR 79852 | 4 | R | B0012 | CUP | TEARDOWN | 2023-10-19 | CUP | SR-23-105 |

… (1,887 more rows in the original file)

## E40\_Bench\_Results\_TR-26-017.xlsx

[Open the file](inputs/E40_Bench_Results_TR-26-017.xlsx) · Excel workbook, 11 KB

**Sheet: Summary**

| Larkfield E40 bench test with the 26-04 prototype network |   |
|---|---|
| Test record TR-26-017. A. Hunter, 4 to 6 March 2026, Watertown lab. |   |
| Unit under test | Larkfield E40 development kit, serial LE40-D-0332, 8 GB RAM, rated 40 TOPS (INT8) |
| Network | Prototype classifier bc-net v0.3, 12.1 GMAC per window, 22.4 M parameters. Same input window as in the 26-04 proposal. |
| Input | Recorded windows replayed from SSD. Twelve windows make up one bearing. |
| Throughput runs | Each run follows a 45 min soak at the stated chamber temperature with the module at full load, so the figures are sustained. 60,000 windows per run. |
| Front end | Beamforming and speed correction run on the CPU, one bearing at a time, before the windows go to the network. The two stages were run one after the other, as in the WD-400 software today. |
| Temperature | 55 °C is the enclosure design temperature for the WD-400. At 55 °C the module reduces its clock to stay inside its junction limit. |
| Accuracy | INT8 output matched FP16 output on 99.8% of 10,000 replayed windows. |
| Memory | Peak RAM in use 3.1 GB at batch 32 (network, runtime and buffers). |
| Alarm message | Building and sending the alarm message takes 4 s on a WD-400. Field average from 2025, not measured here. |
| Supply | Larkfield quote LE-20418, 3 Mar 2026: industrial-temperature E40 module, qty 4, lead time 20 weeks after receipt of order. The development kit is the commercial-temperature version and is not for field use. |

**Sheet: Throughput**

| Sustained network throughput |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Run | Start | Chamber °C | Precision | Batch size | Repeat | Windows | Elapsed s | Windows per s | Module power W | Clock reduced |
| T01 | 2026-03-04 08:40 | 25 | FP16 | 1 | 1 | 60000 | 979.7 | 61.2 | 20.1 | No |
| T02 | 2026-03-04 09:47 | 25 | FP16 | 1 | 2 | 60000 | 987.6 | 60.8 | 20.1 | No |
| T03 | 2026-03-04 10:54 | 25 | FP16 | 8 | 1 | 60000 | 642.6 | 93.4 | 25.1 | No |
| T04 | 2026-03-04 11:56 | 25 | FP16 | 8 | 2 | 60000 | 647.8 | 92.6 | 25 | No |
| T05 | 2026-03-04 12:58 | 25 | FP16 | 16 | 1 | 60000 | 606.7 | 98.9 | 25 | No |
| T06 | 2026-03-04 13:59 | 25 | FP16 | 16 | 2 | 60000 | 611.6 | 98.1 | 25 | No |
| T07 | 2026-03-04 15:00 | 25 | FP16 | 32 | 1 | 60000 | 596.4 | 100.6 | 25.1 | No |
| T08 | 2026-03-04 16:01 | 25 | FP16 | 32 | 2 | 60000 | 601.2 | 99.8 | 25.3 | No |
| T09 | 2026-03-04 17:02 | 25 | INT8 | 1 | 1 | 60000 | 506.4 | 118.5 | 18.6 | No |
| T10 | 2026-03-04 18:01 | 25 | INT8 | 1 | 2 | 60000 | 510.5 | 117.5 | 18.6 | No |
| T11 | 2026-03-04 19:01 | 25 | INT8 | 8 | 1 | 60000 | 279.3 | 214.8 | 23.5 | No |
| T12 | 2026-03-04 19:57 | 25 | INT8 | 8 | 2 | 60000 | 281.5 | 213.1 | 23.5 | No |
| T13 | 2026-03-04 20:52 | 25 | INT8 | 16 | 1 | 60000 | 258.7 | 231.9 | 23.4 | No |
| T14 | 2026-03-04 21:48 | 25 | INT8 | 16 | 2 | 60000 | 260.8 | 230.1 | 23.3 | No |
| T15 | 2026-03-04 22:43 | 25 | INT8 | 32 | 1 | 60000 | 250.7 | 239.3 | 23.4 | No |
| T16 | 2026-03-04 23:38 | 25 | INT8 | 32 | 2 | 60000 | 252.7 | 237.4 | 23.5 | No |
| T17 | 2026-03-05 00:33 | 40 | FP16 | 1 | 1 | 60000 | 1053.4 | 57 | 19.7 | No |
| T18 | 2026-03-05 01:42 | 40 | FP16 | 1 | 2 | 60000 | 1061.9 | 56.5 | 19.8 | No |
| T19 | 2026-03-05 02:51 | 40 | FP16 | 8 | 1 | 60000 | 691 | 86.8 | 24.6 | No |
| T20 | 2026-03-05 03:53 | 40 | FP16 | 8 | 2 | 60000 | 696.5 | 86.1 | 24.7 | No |
| T21 | 2026-03-05 04:56 | 40 | FP16 | 16 | 1 | 60000 | 652.4 | 92 | 24.6 | No |
| T22 | 2026-03-05 05:58 | 40 | FP16 | 16 | 2 | 60000 | 657.6 | 91.2 | 24.8 | No |
| T23 | 2026-03-05 07:00 | 40 | FP16 | 32 | 1 | 60000 | 641.3 | 93.6 | 24.7 | No |
| T24 | 2026-03-05 08:01 | 40 | FP16 | 32 | 2 | 60000 | 646.5 | 92.8 | 24.9 | No |
| T25 | 2026-03-05 09:03 | 40 | INT8 | 1 | 1 | 60000 | 544.6 | 110.2 | 18.6 | No |
| T26 | 2026-03-05 10:03 | 40 | INT8 | 1 | 2 | 60000 | 548.9 | 109.3 | 18.5 | No |
| T27 | 2026-03-05 11:03 | 40 | INT8 | 8 | 1 | 60000 | 300.3 | 199.8 | 22.8 | No |
| T28 | 2026-03-05 11:59 | 40 | INT8 | 8 | 2 | 60000 | 302.7 | 198.2 | 23.1 | No |
| T29 | 2026-03-05 12:55 | 40 | INT8 | 16 | 1 | 60000 | 278.2 | 215.7 | 23.2 | No |
| T30 | 2026-03-05 13:51 | 40 | INT8 | 16 | 2 | 60000 | 280.4 | 214 | 23.2 | No |
| T31 | 2026-03-05 14:47 | 40 | INT8 | 32 | 1 | 60000 | 269.5 | 222.6 | 22.9 | No |
| T32 | 2026-03-05 15:42 | 40 | INT8 | 32 | 2 | 60000 | 271.7 | 220.8 | 23.1 | No |
| T33 | 2026-03-05 16:38 | 55 | FP16 | 1 | 1 | 60000 | 1476.3 | 40.6 | 16.7 | Yes |
| T34 | 2026-03-05 17:53 | 55 | FP16 | 1 | 2 | 60000 | 1488.2 | 40.3 | 16.7 | Yes |
| T35 | 2026-03-05 19:09 | 55 | FP16 | 8 | 1 | 60000 | 968.4 | 62 | 21.2 | Yes |
| T36 | 2026-03-05 20:16 | 55 | FP16 | 8 | 2 | 60000 | 976.1 | 61.5 | 21 | Yes |
| T37 | 2026-03-05 21:23 | 55 | FP16 | 16 | 1 | 60000 | 914.3 | 65.6 | 21.1 | Yes |
| T38 | 2026-03-05 22:30 | 55 | FP16 | 16 | 2 | 60000 | 921.6 | 65.1 | 21.2 | Yes |
| T39 | 2026-03-05 23:36 | 55 | FP16 | 32 | 1 | 60000 | 898.8 | 66.8 | 21 | Yes |
| T40 | 2026-03-06 00:42 | 55 | FP16 | 32 | 2 | 60000 | 906 | 66.2 | 21.1 | Yes |
| T41 | 2026-03-06 01:48 | 55 | INT8 | 1 | 1 | 60000 | 763.2 | 78.6 | 15.7 | Yes |
| T42 | 2026-03-06 02:52 | 55 | INT8 | 1 | 2 | 60000 | 769.3 | 78 | 15.7 | Yes |
| T43 | 2026-03-06 03:56 | 55 | INT8 | 8 | 1 | 60000 | 420.8 | 142.6 | 19.5 | Yes |
| T44 | 2026-03-06 04:54 | 55 | INT8 | 8 | 2 | 60000 | 424.2 | 141.4 | 19.7 | Yes |
| T45 | 2026-03-06 05:52 | 55 | INT8 | 16 | 1 | 60000 | 389.9 | 153.9 | 19.9 | Yes |
| T46 | 2026-03-06 06:49 | 55 | INT8 | 16 | 2 | 60000 | 393 | 152.7 | 19.4 | Yes |
| T47 | 2026-03-06 07:47 | 55 | INT8 | 32 | 1 | 60000 | 377.8 | 158.8 | 19.8 | Yes |
| T48 | 2026-03-06 08:44 | 55 | INT8 | 32 | 2 | 60000 | 380.8 | 157.6 | 19.7 | Yes |

**Sheet: Front end**

| Front-end CPU time per bearing (beamforming and speed correction) |   |   |   |
|---|---|---|---|
| Chamber °C | Bearings | Mean ms per bearing | 95th percentile ms |
| 25 | 4000 | 17.9 | 19.6 |
| 40 | 4000 | 18 | 19.7 |
| 55 | 4000 | 18.1 | 20.2 |

**Sheet: Power states**

| Module power by state, 25 °C, measured at the 12 V input |   |   |
|---|---|---|
| State | Power W | Notes |
| Running network, INT8 batch 32 | 23.4 | See Throughput sheet |
| Running front end only | 12.6 |   |
| Idle, network loaded | 9.1 | Module on and waiting for a train |
| Suspended to RAM | 1.1 | Resume to first inference 3 s |
| Off | 0 | Cold boot to first inference 48 s |

## Pilot\_Site\_Data\_Sheets.pdf

[Open the file](inputs/Pilot_Site_Data_Sheets.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
Black River Wayside Systems, Inc.  |  Field Engineering  |  Pilot site data, issue 4, 20 January 2026
Page 1
Site data sheet SN-058
Adams, NY. Milepost 58.3, Jefferson County. Seaway Northern Railroad (SNRR), Salmon River Subdivision.
Station
In service
11 June 2024
Track
Single, 50 mph
Station
WD-400, 2 sides, 8 microphones per side (16 channels), 96 kHz, 24 bit
Wheel sensors
Pair at each end of the array. Time and speed for each axle are available as soon as that
axle leaves the array.
Local storage
256 GB SSD, about 60 GB used by the operating system and WD-400 software
Enclosure
Vented, unconditioned. Design internal temperature 55 °C. Recorded peak, summer 2025:
51 °C
Power
Supply
Utility AC, 120 V, 20 A, with 4 h battery backup
Average load, WD-400 as installed
39 W
Spare capacity
More than 500 W
Communications
Link
Fiber, 50 Mbps up
Monthly data limit
None
Data used by WD-400 today
6 GB per month
Site work
SNRR permits digging and trackside installation from 12 April to 13 November only. Outside those dates the site may
be visited for inspection and for swapping plug-in parts at the existing enclosure, but no cable, mast or bracket work is
allowed.
The 26-04 kit needs trackside installation at this site: a new bracket and box on the enclosure mast and cable to the
array junction box.

--- page 2 of 4 ---
Black River Wayside Systems, Inc.  |  Field Engineering  |  Pilot site data, issue 4, 20 January 2026
Page 2
Site data sheet SN-082
Evans Mills, NY. Milepost 82.1, Jefferson County. Seaway Northern Railroad (SNRR), Salmon River Subdivision.
Station
In service
25 June 2024
Track
Single, 50 mph
Station
WD-400, 2 sides, 8 microphones per side (16 channels), 96 kHz, 24 bit
Wheel sensors
Pair at each end of the array. Time and speed for each axle are available as soon as that
axle leaves the array.
Local storage
256 GB SSD, about 60 GB used by the operating system and WD-400 software
Enclosure
Vented, unconditioned. Design internal temperature 55 °C. Recorded peak, summer 2025:
52 °C
Power
Supply
Utility AC, 120 V, 15 A, with 4 h battery backup
Average load, WD-400 as installed
39 W
Spare capacity
More than 400 W
Communications
Link
LTE. Sustained upload measured 14 Jan 2026: 6.2 Mbps
Monthly data limit
100 GB. Speed drops to 128 kbps for the rest of the month once the limit is
reached.
Data used by WD-400 today
6 GB per month
Site work
SNRR permits digging and trackside installation from 12 April to 13 November only. Outside those dates the site may
be visited for inspection and for swapping plug-in parts at the existing enclosure, but no cable, mast or bracket work is
allowed.
The 26-04 kit needs trackside installation at this site: a new bracket and box on the enclosure mast and cable to the
array junction box.

--- page 3 of 4 ---
Black River Wayside Systems, Inc.  |  Field Engineering  |  Pilot site data, issue 4, 20 January 2026
Page 3
Site data sheet SN-107
Gouverneur, NY. Milepost 107.4, St. Lawrence County. Seaway Northern Railroad (SNRR), Salmon River
Subdivision.
Station
In service
9 July 2024
Track
Single, 50 mph
Station
WD-400, 2 sides, 8 microphones per side (16 channels), 96 kHz, 24 bit
Wheel sensors
Pair at each end of the array. Time and speed for each axle are available as soon as that
axle leaves the array.
Local storage
256 GB SSD, about 60 GB used by the operating system and WD-400 software
Enclosure
Vented, unconditioned. Design internal temperature 55 °C. Recorded peak, summer 2025:
55 °C
Power
Supply
Solar with battery. No utility service within 1.2 miles.
Solar array
800 W rated (4 × 200 W), fixed at 60° tilt
System efficiency, panel to load
0.68, including wiring, charge controller, battery and average snow cover
Battery
4 × 12.8 V 100 Ah LiFePO4 (5.12 kWh). Usable to 80% depth of discharge:
4.1 kWh.
Average load, WD-400 as installed
39 W, around the clock
Room for more panels
Mast is at its rated wind load. More panels would need a second mast.
Design sun hours per day on the plane of the array, by month
Jan
Feb
Mar
Apr
May
Jun
Jul
Aug
Sep
Oct
Nov
Dec
2.6
3.5
4.3
4.5
4.9
5.1
5.3
5.0
4.5
3.3
2.1
1.9
Communications
Link
LTE. Sustained upload measured 15 Jan 2026: 2.1 Mbps
Monthly data limit
50 GB. Speed drops to 128 kbps for the rest of the month once the limit is
reached.
Data used by WD-400 today
6 GB per month
Site work
SNRR permits digging and trackside installation from 12 April to 13 November only. Outside those dates the site may
be visited for inspection and for swapping plug-in parts at the existing enclosure, but no cable, mast or bracket work is
allowed.
The 26-04 kit needs trackside installation at this site: a new bracket and box on the enclosure mast and cable to the
array junction box.

--- page 4 of 4 ---
Black River Wayside Systems, Inc.  |  Field Engineering  |  Pilot site data, issue 4, 20 January 2026
Page 4
Train log field notes
For SNRR_Train_Log_2025Q4.csv, exported from the three stations on 5 January 2026. One row per train per
station, 1 October to 31 December 2025.
Field
Meaning
site_id
SN-058, SN-082 or SN-107
date, time_first_axle
Local time at which the first axle reached the array
direction
N or S by timetable
train_symbol
SNRR train symbol
train_type
MAN manifest, UNIT unit train, IM intermodal, LOC local. TEST is the four-axle
calibration cart pushed across the array by our own crew, and is not a train.
axles
All axles including locomotives. Every axle has two bearings.
length_ft
Train length over couplers
speed_avg_mph
Average speed across the array
air_temp_F
Outside air temperature at the station
```

## RD-11\_Gate1\_Feasibility\_Review\_Form.docx

[Open the file](inputs/RD-11_Gate1_Feasibility_Review_Form.docx) · Word document, 38 KB

*For the R&D Steering Committee. The finished review normally runs to 4 to 6 pages. Delete the grey guidance text before issue.*

#### 1. Project

| **Project no. and title**      |     |
|--------------------------------|-----|
| **Proposal revision and date** |     |
| **Proposer**                   |     |
| **Reviewer**                   |     |
| **Review date**                |     |
| **Documents reviewed**         |     |

#### 2. Recommendation

*State one of the four recommendations and the main reasons, in no more than 200 words. Committee members may read only this section.*

| **Recommendation**      | **Use when**                                                                                                                                       |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Proceed                 | The project can meet its requirements as planned.                                                                                                  |
| Proceed with conditions | The project can meet its requirements once the listed conditions are met. The conditions can be closed by the project team without another review. |
| Revise and resubmit     | The aim looks achievable, but the plan needs changes that the committee should see before it commits the team.                                     |
| Do not proceed          | The project cannot meet its requirements, and no workable change has been found.                                                                   |

#### 3. Ratings

*Green: feasible as proposed. Amber: not feasible as proposed, but a workable change has been identified. Red: not feasible as proposed, and no workable change has been identified.*

| **Area**              | **Requirement** | **Rating** | **Reason in one sentence** |
|-----------------------|-----------------|------------|----------------------------|
| Processing on site    |                 |            |                            |
| Data and evaluation   |                 |            |                            |
| Communications        |                 |            |                            |
| Power and site        |                 |            |                            |
| Schedule and staffing |                 |            |                            |

#### 4. Findings

*One entry for each finding, in order of importance. Give figures and say where they come from. Repeat the block as needed. Record here also the main claims that were checked and found sound.*

| **Finding no. and title**  |     |
|----------------------------|-----|
| **What the proposal says** |     |
| **What the review found**  |     |
| **Effect on the project**  |     |
| **Change needed**          |     |

#### 5. Changes or conditions

| **No.** | **Change or condition** | **Owner** | **Needed by** | **Closes finding** |
|---------|-------------------------|-----------|---------------|--------------------|
|         |                         |           |               |                    |
|         |                         |           |               |                    |
|         |                         |           |               |                    |

#### 6. Assumptions and remaining uncertainty

*List what the reviewer assumed, and what is still unknown after the review.*

#### 7. Reviewer

| **Name** |     |
|----------|-----|
| **Date** |     |

## SNRR\_Train\_Log\_2025Q4.csv

[Open the file](inputs/SNRR_Train_Log_2025Q4.csv) · CSV table, 207 KB

| site\_id | date | time\_first\_axle | direction | train\_symbol | train\_type | axles | length\_ft | speed\_avg\_mph | air\_temp\_F |
|---|---|---|---|---|---|---|---|---|---|
| SN-058 | 2025-10-01 | 02:09:47 | N | M620 | MAN | 396 | 6529 | 37.1 | 50 |
| SN-058 | 2025-10-01 | 02:53:04 | N | Q502 | IM | 228 | 4978 | 45.3 | 60 |
| SN-058 | 2025-10-01 | 03:49:24 | S | M621 | MAN | 508 | 7406 | 39.3 | 42 |
| SN-058 | 2025-10-01 | 05:15:12 | N | M624 | MAN | 544 | 8553 | 45.2 | 47 |
| SN-058 | 2025-10-01 | 07:22:31 | N | U710 | UNIT | 428 | 5724 | 32.8 | 38 |
| SN-058 | 2025-10-01 | 08:35:57 | N | L231 | LOC | 170 | 2512 | 28.4 | 52 |
| SN-058 | 2025-10-01 | 10:06:50 | N | CAL | TEST | 4 | 22 | 12.9 | 48 |
| SN-058 | 2025-10-01 | 13:46:58 | S | Q503 | IM | 462 | 10094 | 45.2 | 61 |
| SN-058 | 2025-10-01 | 15:20:12 | N | M626 | MAN | 424 | 6512 | 43.6 | 65 |
| SN-058 | 2025-10-01 | 16:05:50 | S | L231 | LOC | 62 | 882 | 20.3 | 68 |
| SN-058 | 2025-10-01 | 17:37:02 | N | Q506 | IM | 312 | 6869 | 38.9 | 75 |
| SN-058 | 2025-10-01 | 18:57:49 | S | U711 | UNIT | 434 | 5714 | 23.6 | 67 |
| SN-058 | 2025-10-01 | 21:34:05 | N | M630 | MAN | 394 | 5845 | 40.6 | 65 |
| SN-058 | 2025-10-01 | 22:28:00 | S | M627 | MAN | 636 | 9771 | 44.9 | 57 |
| SN-058 | 2025-10-02 | 00:05:20 | S | X901 | MAN | 544 | 8467 | 26.3 | 40 |
| SN-058 | 2025-10-02 | 00:33:07 | N | M620 | MAN | 454 | 7002 | 35.0 | 37 |
| SN-058 | 2025-10-02 | 03:22:39 | N | Q502 | IM | 282 | 6120 | 45.2 | 49 |
| SN-058 | 2025-10-02 | 04:54:19 | N | M624 | MAN | 382 | 5767 | 33.9 | 47 |
| SN-058 | 2025-10-02 | 05:03:25 | S | M621 | MAN | 400 | 6079 | 38.2 | 46 |
| SN-058 | 2025-10-02 | 06:31:15 | N | U710 | UNIT | 452 | 6007 | 34.3 | 46 |
| SN-058 | 2025-10-02 | 08:07:17 | N | L231 | LOC | 44 | 611 | 21.4 | 49 |
| SN-058 | 2025-10-02 | 12:12:03 | S | M625 | MAN | 492 | 7394 | 39.9 | 60 |
| SN-058 | 2025-10-02 | 12:39:53 | N | X905 | MAN | 410 | 6250 | 15.8 | 60 |
| SN-058 | 2025-10-02 | 13:20:51 | N | M626 | MAN | 476 | 7053 | 34.6 | 62 |
| SN-058 | 2025-10-02 | 13:36:59 | S | Q503 | IM | 402 | 8720 | 42.0 | 71 |
| SN-058 | 2025-10-02 | 17:43:24 | S | U711 | UNIT | 418 | 5697 | 34.9 | 58 |
| SN-058 | 2025-10-02 | 18:30:33 | N | Q506 | IM | 498 | 10864 | 50.0 | 48 |
| SN-058 | 2025-10-02 | 23:08:40 | N | M630 | MAN | 558 | 8397 | 44.7 | 45 |
| SN-058 | 2025-10-03 | 01:53:59 | N | M620 | MAN | 476 | 7183 | 38.3 | 51 |
| SN-058 | 2025-10-03 | 02:16:15 | N | Q502 | IM | 246 | 5268 | 40.5 | 47 |
| SN-058 | 2025-10-03 | 04:58:05 | N | M624 | MAN | 300 | 4433 | 33.9 | 52 |
| SN-058 | 2025-10-03 | 05:29:01 | S | M621 | MAN | 552 | 8704 | 38.3 | 44 |
| SN-058 | 2025-10-03 | 06:55:48 | N | U710 | UNIT | 538 | 7428 | 34.8 | 55 |
| SN-058 | 2025-10-03 | 11:58:44 | S | M625 | MAN | 414 | 6109 | 46.2 | 66 |
| SN-058 | 2025-10-03 | 12:13:50 | S | Q503 | IM | 240 | 5201 | 46.9 | 59 |
| SN-058 | 2025-10-03 | 13:46:36 | N | M626 | MAN | 464 | 6800 | 33.1 | 54 |
| SN-058 | 2025-10-03 | 16:01:28 | S | L231 | LOC | 76 | 1127 | 14.7 | 52 |
| SN-058 | 2025-10-03 | 18:14:12 | N | Q506 | IM | 348 | 7614 | 42.7 | 51 |
| SN-058 | 2025-10-03 | 19:35:22 | N | U714 | UNIT | 428 | 5629 | 35.6 | 52 |
| SN-058 | 2025-10-03 | 22:24:21 | N | M630 | MAN | 496 | 7909 | 37.8 | 56 |
| SN-058 | 2025-10-03 | 23:48:34 | N | M620 | MAN | 680 | 10450 | 31.4 | 40 |
| SN-058 | 2025-10-04 | 00:12:58 | S | M627 | MAN | 466 | 7276 | 28.7 | 56 |
| SN-058 | 2025-10-04 | 03:02:48 | N | Q502 | IM | 486 | 10752 | 48.7 | 40 |
| SN-058 | 2025-10-04 | 04:48:25 | S | M621 | MAN | 416 | 6142 | 42.5 | 48 |
| SN-058 | 2025-10-04 | 05:45:45 | N | M624 | MAN | 262 | 4006 | 33.3 | 52 |
| SN-058 | 2025-10-04 | 06:20:31 | N | U710 | UNIT | 532 | 7293 | 31.8 | 51 |
| SN-058 | 2025-10-04 | 08:31:36 | N | L231 | LOC | 50 | 731 | 21.7 | 53 |
| SN-058 | 2025-10-04 | 11:20:26 | S | M625 | MAN | 494 | 7286 | 37.6 | 65 |
| SN-058 | 2025-10-04 | 12:35:24 | S | Q503 | IM | 426 | 9327 | 48.0 | 49 |
| SN-058 | 2025-10-04 | 15:10:26 | N | M626 | MAN | 268 | 3925 | 40.3 | 71 |
| SN-058 | 2025-10-04 | 15:51:18 | S | L231 | LOC | 82 | 1183 | 24.6 | 64 |
| SN-058 | 2025-10-04 | 18:16:58 | N | Q506 | IM | 330 | 6984 | 37.6 | 59 |
| SN-058 | 2025-10-04 | 18:29:24 | S | X902 | UNIT | 428 | 5793 | 25.2 | 52 |
| SN-058 | 2025-10-04 | 18:53:25 | S | U711 | UNIT | 532 | 7144 | 30.5 | 52 |
| SN-058 | 2025-10-04 | 22:40:56 | N | M630 | MAN | 380 | 5707 | 37.7 | 48 |
| SN-058 | 2025-10-04 | 23:35:49 | S | M627 | MAN | 274 | 4236 | 19.0 | 56 |
| SN-058 | 2025-10-05 | 01:00:22 | N | M620 | MAN | 260 | 3939 | 47.3 | 51 |
| SN-058 | 2025-10-05 | 02:01:15 | N | Q502 | IM | 360 | 7905 | 50.0 | 47 |
| SN-058 | 2025-10-05 | 05:13:32 | S | M621 | MAN | 406 | 6105 | 42.5 | 40 |

… (3,792 more rows in the original file)
