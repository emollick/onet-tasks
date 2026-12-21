# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NB1407\_101-004\_BL\_LAO.dcm

[Open the file](inputs/NB1407_101-004_BL_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_101-004\_W12\_LAO.dcm

[Open the file](inputs/NB1407_101-004_W12_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_101-004\_W24\_LAO.dcm

[Open the file](inputs/NB1407_101-004_W24_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_101-011\_BL\_LAO.dcm

[Open the file](inputs/NB1407_101-011_BL_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_101-011\_W24\_LAO.dcm

[Open the file](inputs/NB1407_101-011_W24_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_102-003\_BL\_LAO.dcm

[Open the file](inputs/NB1407_102-003_BL_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_102-003\_W24\_LAO.dcm

[Open the file](inputs/NB1407_102-003_W24_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_102-009\_BL\_LAO.dcm

[Open the file](inputs/NB1407_102-009_BL_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_102-009\_W24\_LAO.dcm

[Open the file](inputs/NB1407_102-009_W24_LAO.dcm) · DCM file, 194 KB

DCM file (194 KB).

## NB1407\_imaging\_charter\_v2.1.docx

[Open the file](inputs/NB1407_imaging_charter_v2.1.docx) · Word document, 40 KB

**Imaging Charter**

Independent review of gated blood pool studies, protocol NB-1407

| **Sponsor**                    | North Branch Oncology Research Cooperative (NBORC), Chicago, IL |
|--------------------------------|-----------------------------------------------------------------|
| **Principal investigator**     | Roy Willis, MD                                                  |
| **Medical monitor**            | Rachel Henderson, MD                                            |
| **Trials coordinator**         | Brittany Novak                                                  |
| **Core lab**                   | Kinzie Nuclear Core Lab, LLC, Chicago, IL                       |
| **Core lab medical director**  | Nadia OBrien, MD                                                |
| **Core lab lead technologist** | Olga Vandenberg, CNMT                                           |

#### 1. Purpose

NB-1407 follows left ventricular function in adults receiving anthracycline-containing treatment for breast cancer or lymphoma. Local sites acquire and report resting gated blood pool studies at baseline, week 12 (lymphoma arm only) and week 24. The core lab reprocesses the site images, without using the site result, whenever the sponsor asks for an independent measurement. Where core lab and site differ, the core lab result is used for the study endpoint.

#### 2. Who does what

- Sites acquire images, report them locally for clinical care, and export the LAO series.

- The core lab technologist checks, grades and processes each study and prepares the report package.

- The core lab medical director over-reads the package and signs it. Until then results are marked preliminary.

- The principal investigator and medical monitor decide on treatment. The core lab does not give treatment advice.

#### 3. Image transfer

Sites export the gated LAO series as one DICOM file per visit: 24 frames, 64 x 64 matrix, 16-bit unsigned, uncompressed (Explicit VR Little Endian). The first frame is the first interval after the gating trigger. Pixel data are raw counts with no smoothing, uniformity or decay correction beyond the camera's own. Names are replaced by participant numbers. Files are named study_participant_visit_view.

#### 4. Processing

##### 4.1 Left ventricular regions

Draw separate end-diastolic (ED) and end-systolic (ES) regions on the LV blood pool, with the septum, the valve plane and the free wall as borders. Light spatial and temporal smoothing is allowed for drawing. Counts are taken from the raw frames.

##### 4.2 Background region

Use a crescent 3 to 4 pixels wide, starting 2 to 4 pixels outside the ED free wall border. The usual position is inferolateral, between 4 and 5 o'clock. Background is taken at end-systole and expressed as counts per pixel.

A participant has one background position. Use the same clock position at every visit, so that a change in LVEF cannot come from a change in where background was sampled.

##### 4.3 LVEF

LVEF (%) = 100 x (net ED counts - net ES counts) / net ED counts, where net counts are gross counts minus background per pixel times the number of pixels in that region. Report whole numbers.

##### 4.4 Two passes

Process each study twice. Redraw all regions for the second pass without reference to the first. The reported LVEF is the mean of the two. If they differ by more than 5 points, do a third pass and report the median.

##### 4.5 Peak filling rate

Build a background-corrected LV time-activity curve whose ED and ES regions match those used for LVEF. Fit it with a Fourier series of four harmonics. Peak filling rate (PFR) is the greatest positive slope in the rapid filling phase, divided by ED counts, in end-diastolic volumes per second (EDV/s). Give one decimal place. PFR is exploratory and has no part in the event definition.

#### 5. Study grading

The core lab technologist gives each study one grade, from the images and the acquisition data.

| **Grade**                    | **Meaning**                                                                                                           | **LVEF used for endpoint**             |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| **Evaluable**                | Suitable for measurement under section 4.                                                                             | Yes                                    |
| **Evaluable with deviation** | A problem was present, but processing can deal with it. State the problem and what was done.                          | Yes                                    |
| **Not evaluable**            | No processing can give an LVEF that may be compared with baseline. State the reason and what would be needed instead. | No. Any value is for information only. |

Departures from section 4 are allowed where a study needs them. Each is recorded with the reason.

#### 6. Cardiac event

A cardiac event is met at a post-baseline visit when either of these is true, using core lab LVEF from evaluable studies:

- LVEF has fallen by 10 points or more from baseline, to a value below 50%; or

- LVEF has fallen by 16 points or more from baseline, to any value.

A visit graded Not evaluable can neither meet nor rule out an event.

#### 7. Report package

- Workbook: for every visit, the ED and ES frames, region sizes, gross counts, background per pixel, LVEF for each pass, reported LVEF, change from baseline, PFR, grade and event status. Frame-by-frame LV curves are included.

- PDF report: summary for the investigator, then one processing page per study showing the ED and ES frames with all regions, the LV curve, the results and technical notes.

A finding that bears on participant safety goes to the medical monitor within one business day and does not wait for the full package.

#### 8. Version history

| **Version** | **Date**          | **Change**                                                              |
|-------------|-------------------|-------------------------------------------------------------------------|
| **1.0**     | 3 March 2025      | First issue.                                                            |
| **2.0**     | 18 June 2025      | Lymphoma arm and week 12 visit added. PFR added as exploratory measure. |
| **2.1**     | 12 September 2025 | Section 4.2: one background position per participant.                   |

## NB1407\_site\_MUGA\_reports.pdf

[Open the file](inputs/NB1407_site_MUGA_reports.pdf) · PDF, 2.0 MB

```
--- page 1 of 9 ---
Des Plaines River Cardiac Imaging
Nuclear Cardiology  |  Des Plaines, IL  |  Site 101
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
101-004
24 / 64 x 64
Visit
Heart rate
Baseline
78 bpm
Exam date
ED frame
10/23/2025
1
Accession
ES frame
DPR-2510-117
10
Activity
Bkg ROI
24.6 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
73 %
ED ROI (px)
117
ES ROI (px)
53
Gross ED counts
11,805
Gross ES counts
4,738
Bkg counts/px
71.7
Net ED counts
3,412
Net ES counts
936
Impression
Normal LV systolic function at rest. LVEF 73%.
Processed: B. Schmidt, CNMT     Read: A. Lucas, MD     Green: LV region   Blue: background region
Page 1 of 9

--- page 2 of 9 ---
Des Plaines River Cardiac Imaging
Nuclear Cardiology  |  Des Plaines, IL  |  Site 101
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
101-004
24 / 64 x 64
Visit
Heart rate
Week 12
81 bpm
Exam date
ED frame
01/15/2026
1
Accession
ES frame
DPR-2601-154
10
Activity
Bkg ROI
25.1 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
49 %
ED ROI (px)
127
ES ROI (px)
97
Gross ED counts
15,484
Gross ES counts
9,797
Bkg counts/px
58.2
Net ED counts
8,089
Net ES counts
4,149
Impression
LVEF 49%, fallen from 73% at baseline. RV and LV size as before. Suggest early repeat.
Processed: B. Schmidt, CNMT     Read: A. Lucas, MD     Green: LV region   Blue: background region
Page 2 of 9

--- page 3 of 9 ---
Des Plaines River Cardiac Imaging
Nuclear Cardiology  |  Des Plaines, IL  |  Site 101
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
101-004
24 / 64 x 64
Visit
Heart rate
Week 24
74 bpm
Exam date
ED frame
04/09/2026
1
Accession
ES frame
DPR-2604-191
10
Activity
Bkg ROI
24.8 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
56 %
ED ROI (px)
118
ES ROI (px)
81
Gross ED counts
12,244
Gross ES counts
6,944
Bkg counts/px
53.4
Net ED counts
5,938
Net ES counts
2,616
Impression
LVEF 56%. Improved on week 12 but remains well below baseline of 73%.
Processed: B. Schmidt, CNMT     Read: A. Lucas, MD     Green: LV region   Blue: background region
Page 3 of 9

--- page 4 of 9 ---
Des Plaines River Cardiac Imaging
Nuclear Cardiology  |  Des Plaines, IL  |  Site 101
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
101-011
24 / 64 x 64
Visit
Heart rate
Baseline
70 bpm
Exam date
ED frame
10/27/2025
1
Accession
ES frame
DPR-2510-228
10
Activity
Bkg ROI
25.3 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
61 %
ED ROI (px)
112
ES ROI (px)
56
Gross ED counts
11,508
Gross ES counts
5,108
Bkg counts/px
50.1
Net ED counts
5,895
Net ES counts
2,301
Impression
Normal resting LV function. LVEF 61%.
Processed: B. Schmidt, CNMT     Read: A. Lucas, MD     Green: LV region   Blue: background region
Page 4 of 9

--- page 5 of 9 ---
Des Plaines River Cardiac Imaging
Nuclear Cardiology  |  Des Plaines, IL  |  Site 101
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
101-011
24 / 64 x 64
Visit
Heart rate
Week 24
68 bpm
Exam date
ED frame
04/13/2026
1
Accession
ES frame
DPR-2604-265
5
Activity
Bkg ROI
24.9 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
44 %
ED ROI (px)
87
ES ROI (px)
58
Gross ED counts
8,580
Gross ES counts
5,224
Bkg counts/px
46.1
Net ED counts
4,572
Net ES counts
2,552
Impression
Mildly reduced LV systolic function. LVEF 44%, baseline 61%. Correlate clinically.
Processed: B. Schmidt, CNMT     Read: A. Lucas, MD     Green: LV region   Blue: background region
Page 5 of 9

--- page 6 of 9 ---
Beverly Heart & Vascular Imaging
Nuclear Medicine Section  |  Chicago, IL  |  Site 102
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
102-003
24 / 64 x 64
Visit
Heart rate
Baseline
69 bpm
Exam date
ED frame
10/30/2025
1
Accession
ES frame
BHV253765
10
Activity
Bkg ROI
22.7 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
62 %
ED ROI (px)
104
ES ROI (px)
57
Gross ED counts
12,128
Gross ES counts
5,588
Bkg counts/px
54.6
Net ED counts
6,450
Net ES counts
2,476
Impression
Normal study. LVEF 62%.
Processed: Y. Wells, CNMT     Read: C. Ortiz, MD     Green: LV region   Blue: background region
Page 6 of 9

--- page 7 of 9 ---
Beverly Heart & Vascular Imaging
Nuclear Medicine Section  |  Chicago, IL  |  Site 102
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
102-003
24 / 64 x 64
Visit
Heart rate
Week 24
104 bpm
Exam date
ED frame
04/16/2026
1
Accession
ES frame
BHV264076
12
Activity
Bkg ROI
22.5 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
46 %
ED ROI (px)
96
ES ROI (px)
67
Gross ED counts
9,259
Gross ES counts
5,649
Bkg counts/px
43.2
Net ED counts
5,112
Net ES counts
2,755
Impression
Reduced LVEF 46%, baseline 62%. No regional abnormality seen.
Processed: Y. Wells, CNMT     Read: C. Ortiz, MD     Green: LV region   Blue: background region
Page 7 of 9

--- page 8 of 9 ---
Beverly Heart & Vascular Imaging
Nuclear Medicine Section  |  Chicago, IL  |  Site 102
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
102-009
24 / 64 x 64
Visit
Heart rate
Baseline
72 bpm
Exam date
ED frame
10/28/2025
1
Accession
ES frame
BHV254387
10
Activity
Bkg ROI
22.3 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
63 %
ED ROI (px)
95
ES ROI (px)
50
Gross ED counts
10,543
Gross ES counts
4,698
Bkg counts/px
52.4
Net ED counts
5,569
Net ES counts
2,080
Impression
Normal LV size and function. LVEF 63%.
Processed: Y. Wells, CNMT     Read: C. Ortiz, MD     Green: LV region   Blue: background region
Page 8 of 9

--- page 9 of 9 ---
Beverly Heart & Vascular Imaging
Nuclear Medicine Section  |  Chicago, IL  |  Site 102
GATED BLOOD POOL VENTRICULOGRAM (MUGA), REST
Study
View processed
NB-1407
LAO 45
Participant
Frames / matrix
102-009
24 / 64 x 64
Visit
Heart rate
Week 24
84 bpm
Exam date
ED frame
04/14/2026
1
Accession
ES frame
BHV264698
11
Activity
Bkg ROI
23.0 mCi Tc-99m RBC
Auto, inferolateral
LV RESULTS
LVEF
60 %
ED ROI (px)
111
ES ROI (px)
72
Gross ED counts
10,075
Gross ES counts
5,986
Bkg counts/px
70.8
Net ED counts
2,216
Net ES counts
888
Impression
LVEF 60%, no significant change from baseline of 63%.
Processed: Y. Wells, CNMT     Read: C. Ortiz, MD     Green: LV region   Blue: background region
Page 9 of 9
```

## NB1407\_site\_acquisition\_log.xlsx

[Open the file](inputs/NB1407_site_acquisition_log.xlsx) · Excel workbook, 39 KB

**Sheet: Acquisition log**

| NB-1407 cardiac substudy: MUGA acquisition log, as entered by site technologists |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extract 04/17/2026. Entries are the sites' own words. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Participant | Visit | Exam date | Start time | Site | Tech | Age | Wt (kg) | RBC labelling | Tc-99m (mCi) | IV route | View (LAO deg) | Collimator | Zoom | Pixel (mm) | HR at set-up |
| 101-004 | Baseline | 2025-10-23 | 09:14 | 101 | B. Schmidt | 61 | 88.4 | In vitro kit | 24.6 | R antecubital | 45 | LEHR | 1.95 | 4 | 78 |
| 101-004 | Week 12 | 2026-01-15 | 10:48 | 101 | B. Schmidt | 61 | 86.9 | In vitro kit | 25.1 | L hand | 45 | LEHR | 1.95 | 4 | 81 |
| 101-004 | Week 24 | 2026-04-09 | 09:26 | 101 | B. Schmidt | 61 | 87.5 | In vitro kit | 24.8 | R antecubital | 45 | LEHR | 1.95 | 4 | 74 |
| 101-011 | Baseline | 2025-10-27 | 11:19 | 101 | B. Schmidt | 54 | 71.2 | In vitro kit | 25.3 | L antecubital | 45 | LEHR | 1.95 | 4 | 70 |
| 101-011 | Week 24 | 2026-04-13 | 08:53 | 101 | B. Schmidt | 54 | 72.6 | In vitro kit | 24.9 | R antecubital | 45 | LEHR | 1.95 | 4 | 68 |
| 102-003 | Baseline | 2025-10-30 | 08:25 | 102 | Y. Wells | 58 | 66 | In vitro kit | 22.7 | R antecubital | 45 | LEHR | 1.86 | 4.2 | 69 |
| 102-003 | Week 24 | 2026-04-16 | 10:11 | 102 | Y. Wells | 58 | 66.8 | In vitro kit | 22.5 | L antecubital | 45 | LEHR | 1.86 | 4.2 | 104 |
| 102-009 | Baseline | 2025-10-28 | 13:31 | 102 | Y. Wells | 49 | 79.5 | In vitro kit | 22.3 | R antecubital | 45 | LEHR | 1.86 | 4.2 | 72 |
| 102-009 | Week 24 | 2026-04-14 | 14:18 | 102 | Y. Wells | 50 | 81.3 | In vivo, PYP then Tc-99m | 23 | Chest port | 45 | LEHR | 1.86 | 4.2 | 84 |

… (more columns in the original file)

**Sheet: Participants**

| Participants in this request |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Participant | Sex | Diagnosis | Treatment to date | Cardiac history / rhythm at entry | Other history | Treatment status at 04/17/2026 | Next treatment date |
| 101-004 | M | Follicular lymphoma, grade 3A, stage III | R-CHOP x6, 10/28/2025 to 02/10/2026 (doxorubicin 300 mg/m2 total) | Hypertension, treated. Sinus rhythm. | Entry CT 10/14/2025: nodes above and below diaphragm, spleen 21 cm. End-of-treatment CT 03/12/2026: complete response, spleen 14 cm. | Maintenance rituximab on hold pending cardiac review | 2026-05-05 |
| 101-011 | F | HER2+ breast cancer, left, stage IIB | AC x4 from 11/03/2025, then trastuzumab + paclitaxel from 01/26/2026 | None. Sinus rhythm. | Left mastectomy 09/2025 | Trastuzumab due 04/20/2026 on hold pending cardiac review | 2026-04-20 |
| 102-003 | F | HER2+ breast cancer, right, stage IIA | AC x4 from 11/04/2025, then trastuzumab + paclitaxel from 02/03/2026 | None. Sinus rhythm. | Hypothyroid, on levothyroxine | Continuing | 2026-04-28 |
| 102-009 | F | HER2+ breast cancer, left, stage IIIA | AC x4 from 11/05/2025, then trastuzumab + paclitaxel from 01/28/2026 | None. Sinus rhythm. | Port placed 10/31/2025 | Continuing | 2026-04-22 |

**Sheet: Site LVEF listing**

| Site-reported LVEF (from site reports) |   |   |   |   |   |
|---|---|---|---|---|---|
| Participant | Visit | Exam date | Site LVEF (%) | Change from site baseline | Event by site numbers |
| 101-004 | Baseline | 2025-10-23 | 73 |   |   |
| 101-004 | Week 12 | 2026-01-15 | 49 | -24 | Yes |
| 101-004 | Week 24 | 2026-04-09 | 56 | -17 | Yes |
| 101-011 | Baseline | 2025-10-27 | 61 |   |   |
| 101-011 | Week 24 | 2026-04-13 | 44 | -17 | Yes |
| 102-003 | Baseline | 2025-10-30 | 62 |   |   |
| 102-003 | Week 24 | 2026-04-16 | 46 | -16 | Yes |
| 102-009 | Baseline | 2025-10-28 | 63 |   |   |
| 102-009 | Week 24 | 2026-04-14 | 60 | -3 | No |
