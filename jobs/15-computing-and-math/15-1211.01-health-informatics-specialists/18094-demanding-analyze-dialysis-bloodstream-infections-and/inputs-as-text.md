# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## award\_terms\_and\_prices.docx

[Open the file](inputs/award_terms_and_prices.docx) · Word document, 37 KB

#### Infection prevention award 2026: terms and price schedule

Confluence Kidney Partners to Meramec Dialysis. Reference CKP-26-014. Draft for board, 3 April 2026.

##### Terms

1.  The award runs from 1 June to 31 December 2026, seven months.

2.  Cash is capped at \$54,000. Unspent cash returns to Confluence.

3.  Confluence also lends its nurse educator for up to 240 hours in the period. Hours cannot be turned into cash, or cash into hours.

4.  Items are bought clinic by clinic for the full seven months. The plan must state the number of catheter patients used to budget end caps.

5.  The present end cap supply for Soulard and Affton ends on 31 May 2026. Any use after that date comes out of this award.

6.  Either party may propose a change to the plan at the September review.

##### Price schedule

| **Item**                                                                                                                       | **Cash**                      | **Educator hours**                                                        |
|--------------------------------------------------------------------------------------------------------------------------------|-------------------------------|---------------------------------------------------------------------------|
| A. CHG end caps. Single use, one per catheter limb, replaced at each treatment. Budget on 13 treatments per patient per month. | \$3.75 per cap                | 20 per clinic starting caps for the first time; none at Soulard or Affton |
| B. Catheter care retraining: classroom, return demonstration, then observed practice on every shift with repeat audits         | None                          | 96 per clinic                                                             |
| C. Cannulation practice program: technique review of every fistula patient, retraining of cannulators, observed practice       | None                          | 72 per clinic                                                             |
| D. Blood culture collection training with practice kits                                                                        | \$600 per clinic              | 24 per clinic                                                             |
| E. Access coordinator: RN time, 8 hours a week for 30 weeks at \$64 an hour, to manage fistula maturation and catheter removal | \$15,360 per clinic           | None                                                                      |
| F. Hospital results connection: one hospital added to the microbiology feed, back-loaded to January 2025                       | \$7,500 per hospital, one-off | None                                                                      |

Contact: Helen Lucas, Director of Quality Programs. Analyst: Elijah Lane.

## clinic\_managers\_notes\_2026Q1.docx

[Open the file](inputs/clinic_managers_notes_2026Q1.docx) · Word document, 37 KB

#### Clinic managers' notes, first quarter 2026

Compiled for Michael Patterson, Director of Nursing, 2 April 2026. Notes are as sent, lightly trimmed.

##### Florissant

Census is steady at just under a hundred. North Lindbergh discharges most new starts to us with a neck catheter and the surgical consult still to be booked. The vascular clinic moved to alternate Thursdays in the autumn. We have a good group running well on their fistulas now; getting old catheters out is booked by whoever on the shift has time to ring. The reverse osmosis unit was serviced in February and water cultures are clean. Two chairs on bay C still need new arms.

##### Overland (Emeka Begay)

Four RNs left between late July and September and we have filled one post. Agency nurses are covering the rest, most on four-week bookings, so there is a new face on the floor every few weeks. Orientation is half a day. Our own audits are holding up well and I have shared them with the team. Treatment start times have slipped by about 15 minutes on second shift.

##### Kirkwood (Hassan West)

We have very few catheters, so infection has not been a big topic here. The buttonhole group is at about twenty patients and they are our happiest, with less pain and fewer infiltrations. Three new PCTs signed off as cannulators in the autumn. Parking lot resurfacing is booked for May. Patient survey response was 41%.

##### Maplewood

Turnover among PCTs has settled. Most are confident drawing cultures now. The lab has rung several times about skin organisms; Dr. Perry reviews each one, and those he calls contamination we mostly leave off the NHSN log. Some of these patients had a week or two of vancomycin before that was sorted out. New scales arrived in January.

##### Soulard (Ashley Hill)

Caps have gone well and the staff keep them at every station. The lab courier has been coming at 1:30 instead of 5:00 since the second week of September, which is too early for most of second shift and all of third. If someone spikes a temperature after that we ring the on-call doctor and they go over to the emergency department for cultures. It has made for some long evenings for families. We would like the late pickup back.

##### Affton

Same courier run as Soulard, so the same arrangement for fevers. Agency use crept up over the winter. Caps are in the main stock room and we have plenty. The third-shift charge nurse post has been vacant since November. Flu and COVID vaccination reached 84% of patients.

##### Granite City

Best year for infections that anyone here can remember, only three positive cultures on our log since January 2025. Nearly all of our admissions go to Tri-Cities Memorial, five minutes away. They send a discharge summary, sometimes a few weeks later. The building lease is up for renewal in October. We have one RN on maternity leave until June.

## data\_notes.txt

[Open the file](inputs/data_notes.txt) · text, 2 KB

```
MERAMEC DIALYSIS - DATA NOTES FOR THE INFECTION REVIEW EXTRACT
Pulled 10 April 2026. Culture, admission and access files run 1 December 2024 to 31 March 2026.
Census and NHSN log run January 2025 to March 2026.
Questions on the extract: informatics@meramecdialysis.org

GENERAL
Clinics open Monday to Saturday. Closed 1 January, Thanksgiving Day and 25 December.
patient_id is the Meramec number (MD-) and stays with the patient if they change clinic.
Visiting patients have TR- numbers and appear only in the census.
Blank date = not happened or still current.

incenter_census_monthly.csv
One line per patient per month with any treatment or visit that month, at the clinic where the
patient was treated. ICHD = in-center hemodialysis, HHD = home hemodialysis, PD = peritoneal
dialysis. first_tx and last_tx are the first and last treatment (or clinic visit) dates in the month.
treatments = treatments given that month. access_used = access used at the first treatment
in the month.

vascular_access_registry.csv
One line per access. Kept by the access nurses. removed_or_abandoned is the date a catheter came
out or a fistula or graft was given up. last_exit_site_care is the latest catheter dressing change.
cannulation_since is the date the present technique started, recorded for buttonhole only.

lab_blood_cultures_incenter.csv
Reference laboratory results for cultures drawn at our clinics. One line per set. Two sets are
drawn each time, two bottles per set. drawn_from: Circuit = hemodialysis bloodline.

hospital_micro_feed.csv
Results received through the regional health information exchange for patients on our roster.
Sends: Forest Park Medical Center, St. Bernadette Hospital, North Lindbergh Regional Hospital,
South Grand Hospital. One line per specimen or blood culture set. Keyed on the hospital's own
record number; see the Hospital MRNs sheet in patient_roster_and_mrns.xlsx.

hospitalization_log.csv
Every inpatient admission our clinics know of, at any hospital. clinic is the clinic at the time.
Primary diagnosis is taken from the discharge summary.

nhsn_events_submitted.csv
Dialysis events our clinics have submitted to NHSN.

nursing_audits_staffing_stock.xlsx
Audits, direct care staffing, and end cap stock counts.
```

## end\_cap\_pilot\_slides.pptx

[Open the file](inputs/end_cap_pilot_slides.pptx) · PowerPoint slides, 36 KB

**Slide 1**

End cap pilot: bloodstream infections down 58%

(chart)

11 infections in the eight months before, 4 in the seven months since  
Average census 148 across the two clinics  
Staff like the caps and patients ask about them  
Proposal: extend to all seven clinics from June 2026

Source: NHSN submission log, positive blood cultures. R. Freeman, Nursing Quality, March 2026

---

**Slide 2**

Submitted positive blood cultures by month, pilot clinics

|   | Jan 25 | Feb 25 | Mar 25 | Apr 25 | May 25 | Jun 25 | Jul 25 | Aug 25 | Sep 25 | Oct 25 | Nov 25 | Dec 25 | Jan 26 | Feb 26 | Mar 26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Soulard | 1 | 0 | 1 | 1 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Affton | 0 | 0 | 1 | 2 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| Both | 1 | 0 | 2 | 3 | 0 | 3 | 0 | 2 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |

Caps in use at both clinics from 2 September 2025.  
Pilot supply agreement runs to 31 May 2026.

## hospital\_micro\_feed.csv

[Open the file](inputs/hospital_micro_feed.csv) · CSV table, 94 KB

| hospital | hospital\_mrn | visit\_no | visit\_type | ed\_arrival | admit\_time | collected\_time | specimen | set | bottles\_pos | result |
|---|---|---|---|---|---|---|---|---|---|---|
| Forest Park Medical Center | FP1351050 | V49444392 | Inpatient | 2024-12-03 16:51 | 2024-12-03 22:14 | 2024-12-03 17:36 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP1351050 | V49444392 | Inpatient | 2024-12-03 16:51 | 2024-12-03 22:14 | 2024-12-03 17:36 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP4787762 | V26162053 | Inpatient | 2024-12-05 05:31 | 2024-12-05 10:19 | 2024-12-05 06:04 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP4787762 | V26162053 | Inpatient | 2024-12-05 05:31 | 2024-12-05 10:19 | 2024-12-05 06:04 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP4787762 | V26162053 | Inpatient | 2024-12-05 05:31 | 2024-12-05 10:19 | 2024-12-05 06:14 | Urine |   |   | Escherichia coli &gt;100,000 CFU/mL |
| Forest Park Medical Center | FP2893567 | V18062408 | Inpatient | 2024-12-06 01:44 | 2024-12-06 03:53 | 2024-12-06 02:28 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP2893567 | V18062408 | Inpatient | 2024-12-06 01:44 | 2024-12-06 03:53 | 2024-12-06 02:28 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00738327 | V88022163 | Inpatient | 2024-12-19 13:10 | 2024-12-19 15:48 | 2024-12-19 13:41 | Urine |   |   | No growth |
| North Lindbergh Regional Hospital | NL-835995 | V43865175 | Inpatient | 2024-12-18 12:55 | 2024-12-18 16:54 | 2024-12-19 16:51 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-835995 | V43865175 | Inpatient | 2024-12-18 12:55 | 2024-12-18 16:54 | 2024-12-19 16:51 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00738327 | V88022163 | Inpatient | 2024-12-19 13:10 | 2024-12-19 15:48 | 2024-12-20 04:21 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00738327 | V88022163 | Inpatient | 2024-12-19 13:10 | 2024-12-19 15:48 | 2024-12-20 04:21 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00553242 | V59454175 | Inpatient | 2024-12-20 03:42 | 2024-12-20 08:34 | 2024-12-20 04:22 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00553242 | V59454175 | Inpatient | 2024-12-20 03:42 | 2024-12-20 08:34 | 2024-12-20 04:22 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00455482 | V23993058 | Inpatient | 2024-12-23 13:29 | 2024-12-23 14:50 | 2024-12-23 13:51 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00455482 | V23993058 | Inpatient | 2024-12-23 13:29 | 2024-12-23 14:50 | 2024-12-23 13:51 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00455482 | V23993058 | Inpatient | 2024-12-23 13:29 | 2024-12-23 14:50 | 2024-12-24 15:26 | Sputum |   |   | Streptococcus pneumoniae |
| St. Bernadette Hospital | 57055758 | V70543145 | Inpatient | 2024-12-25 04:00 | 2024-12-25 07:40 | 2024-12-25 04:11 | Urine |   |   | Klebsiella pneumoniae &gt;100,000 CFU/mL |
| St. Bernadette Hospital | 57055758 | V70543145 | Inpatient | 2024-12-25 04:00 | 2024-12-25 07:40 | 2024-12-26 15:53 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| St. Bernadette Hospital | 57055758 | V70543145 | Inpatient | 2024-12-25 04:00 | 2024-12-25 07:40 | 2024-12-26 15:53 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP2540841 | V61882467 | Inpatient | 2024-12-27 18:58 | 2024-12-27 21:09 | 2024-12-27 19:27 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP2540841 | V61882467 | Inpatient | 2024-12-27 18:58 | 2024-12-27 21:09 | 2024-12-27 19:27 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| St. Bernadette Hospital | 57967110 | V80981828 | Inpatient | 2024-12-28 08:34 | 2024-12-28 13:05 | 2024-12-29 06:50 | Wound |   |   | Streptococcus agalactiae |
| St. Bernadette Hospital | 57967110 | V80981828 | Inpatient | 2024-12-28 08:34 | 2024-12-28 13:05 | 2024-12-29 15:35 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| St. Bernadette Hospital | 57967110 | V80981828 | Inpatient | 2024-12-28 08:34 | 2024-12-28 13:05 | 2024-12-29 15:35 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-474597 | V28600113 | Inpatient | 2024-12-31 13:32 | 2024-12-31 17:08 | 2024-12-31 13:42 | Urine |   |   | No growth |
| North Lindbergh Regional Hospital | NL-474597 | V28600113 | Inpatient | 2024-12-31 13:32 | 2024-12-31 17:08 | 2024-12-31 14:13 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-474597 | V28600113 | Inpatient | 2024-12-31 13:32 | 2024-12-31 17:08 | 2024-12-31 14:13 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-176731 | V53811058 | Inpatient | 2025-01-01 10:57 | 2025-01-01 14:13 | 2025-01-01 11:16 | Urine |   |   | Escherichia coli &gt;100,000 CFU/mL |
| North Lindbergh Regional Hospital | NL-176731 | V53811058 | Inpatient | 2025-01-01 10:57 | 2025-01-01 14:13 | 2025-01-01 11:18 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-176731 | V53811058 | Inpatient | 2025-01-01 10:57 | 2025-01-01 14:13 | 2025-01-01 11:18 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP4816614 | V13936931 | Inpatient | 2025-01-12 04:28 | 2025-01-12 05:38 | 2025-01-12 05:15 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP4816614 | V13936931 | Inpatient | 2025-01-12 04:28 | 2025-01-12 05:38 | 2025-01-12 05:15 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-354679 | V19651514 | Inpatient | 2025-01-13 14:34 | 2025-01-13 17:23 | 2025-01-13 14:54 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-354679 | V19651514 | Inpatient | 2025-01-13 14:34 | 2025-01-13 17:23 | 2025-01-13 14:54 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00099349 | V21142792 | Inpatient | 2025-01-17 11:42 | 2025-01-17 12:53 | 2025-01-17 12:11 | Urine |   |   | Escherichia coli &gt;100,000 CFU/mL |
| Forest Park Medical Center | FP2672062 | V18499931 | Inpatient | 2025-01-17 15:26 | 2025-01-17 20:54 | 2025-01-17 15:36 | Urine |   |   | No growth |
| Forest Park Medical Center | FP2672062 | V18499931 | Inpatient | 2025-01-17 15:26 | 2025-01-17 20:54 | 2025-01-17 16:02 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP2672062 | V18499931 | Inpatient | 2025-01-17 15:26 | 2025-01-17 20:54 | 2025-01-17 16:02 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-368526 | V64339546 | Inpatient | 2025-01-17 17:27 | 2025-01-17 21:44 | 2025-01-17 17:37 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-368526 | V64339546 | Inpatient | 2025-01-17 17:27 | 2025-01-17 21:44 | 2025-01-17 17:37 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP4190725 | V86359329 | Inpatient | 2025-01-20 16:13 | 2025-01-20 19:37 | 2025-01-20 17:00 | Urine |   |   | Escherichia coli &gt;100,000 CFU/mL |
| South Grand Hospital | 00666202 | V10719518 | Inpatient | 2025-01-21 02:27 | 2025-01-21 07:13 | 2025-01-21 03:02 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00666202 | V10719518 | Inpatient | 2025-01-21 02:27 | 2025-01-21 07:13 | 2025-01-21 03:02 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| St. Bernadette Hospital | 41744382 | V42333310 | Inpatient | 2025-01-20 06:24 | 2025-01-20 08:08 | 2025-01-21 19:44 | Blood | 1 of 2 | 2/2 | Staphylococcus aureus (MSSA) |
| St. Bernadette Hospital | 41744382 | V42333310 | Inpatient | 2025-01-20 06:24 | 2025-01-20 08:08 | 2025-01-21 19:44 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00666202 | V10719518 | Inpatient | 2025-01-21 02:27 | 2025-01-21 07:13 | 2025-01-22 04:57 | Sputum |   |   | Pseudomonas aeruginosa |
| St. Bernadette Hospital | 79807360 | V13289057 | Inpatient | 2025-01-23 04:27 | 2025-01-23 07:24 | 2025-01-23 05:04 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| St. Bernadette Hospital | 79807360 | V13289057 | Inpatient | 2025-01-23 04:27 | 2025-01-23 07:24 | 2025-01-23 05:04 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-603849 | V31673941 | Inpatient | 2025-01-26 08:45 | 2025-01-26 11:56 | 2025-01-26 09:21 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| North Lindbergh Regional Hospital | NL-603849 | V31673941 | Inpatient | 2025-01-26 08:45 | 2025-01-26 11:56 | 2025-01-26 09:21 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00170987 | V94043260 | Inpatient | 2025-01-26 14:20 | 2025-01-26 18:03 | 2025-01-27 15:04 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00170987 | V94043260 | Inpatient | 2025-01-26 14:20 | 2025-01-26 18:03 | 2025-01-27 15:04 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP3088327 | V19509612 | Inpatient | 2025-01-28 02:11 | 2025-01-28 06:19 | 2025-01-28 02:40 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP3088327 | V19509612 | Inpatient | 2025-01-28 02:11 | 2025-01-28 06:19 | 2025-01-28 02:40 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP3088327 | V19509612 | Inpatient | 2025-01-28 02:11 | 2025-01-28 06:19 | 2025-01-29 03:28 | Sputum |   |   | Streptococcus pneumoniae |
| South Grand Hospital | 00433728 | V53238626 | ED only | 2025-01-30 13:26 |   | 2025-01-30 14:03 | Blood | 1 of 2 | 0/2 | No growth 5 days |
| South Grand Hospital | 00433728 | V53238626 | ED only | 2025-01-30 13:26 |   | 2025-01-30 14:03 | Blood | 2 of 2 | 0/2 | No growth 5 days |
| Forest Park Medical Center | FP4320904 | V41986807 | Inpatient | 2025-02-02 17:59 | 2025-02-02 21:15 | 2025-02-02 18:49 | Blood | 1 of 2 | 2/2 | Klebsiella pneumoniae |

… (626 more rows in the original file)

## hospitalization\_log.csv

[Open the file](inputs/hospitalization_log.csv) · CSV table, 83 KB

| log\_no | patient\_id | clinic | hospital | admitted | discharged | primary\_dx | dx\_text |
|---|---|---|---|---|---|---|---|
| H07201 | MD-22400 | Overland | Forest Park Medical Center | 2024-12-02 | 2024-12-04 | I21.4 | NSTEMI |
| H07202 | MD-23232 | Overland | Forest Park Medical Center | 2024-12-03 | 2024-12-08 | K92.2 | GI hemorrhage, unspecified |
| H07203 | MD-34235 | Overland | Forest Park Medical Center | 2024-12-03 | 2024-12-04 | E87.5 | Hyperkalemia |
| H07204 | MD-35354 | Granite City | Tri-Cities Memorial Hospital | 2024-12-04 | 2024-12-08 | I50.33 | Acute on chronic diastolic heart failure |
| H07205 | MD-17820 | Florissant | Forest Park Medical Center | 2024-12-05 | 2024-12-06 | E87.70 | Fluid overload, unspecified |
| H07206 | MD-24915 | Maplewood | Forest Park Medical Center | 2024-12-06 | 2024-12-13 | E87.70 | Fluid overload, unspecified |
| H07207 | MD-33611 | Maplewood | Forest Park Medical Center | 2024-12-08 | 2024-12-11 | E87.70 | Fluid overload, unspecified |
| H07208 | MD-33983 | Kirkwood | St. Bernadette Hospital | 2024-12-08 | 2024-12-15 | R55 | Syncope and collapse |
| H07209 | MD-13964 | Granite City | Tri-Cities Memorial Hospital | 2024-12-09 | 2024-12-13 | E87.5 | Hyperkalemia |
| H07210 | MD-38510 | Maplewood | South Grand Hospital | 2024-12-09 | 2024-12-20 | E87.70 | Fluid overload, unspecified |
| H07211 | MD-13285 | Kirkwood | Forest Park Medical Center | 2024-12-10 | 2024-12-17 | K92.2 | GI hemorrhage, unspecified |
| H07212 | MD-33614 | Maplewood | St. Bernadette Hospital | 2024-12-10 | 2024-12-23 | I50.33 | Acute on chronic diastolic heart failure |
| H07213 | MD-16908 | Florissant | Forest Park Medical Center | 2024-12-13 | 2024-12-15 | E87.5 | Hyperkalemia |
| H07214 | MD-39297 | Maplewood | St. Bernadette Hospital | 2024-12-13 | 2024-12-18 | E87.70 | Fluid overload, unspecified |
| H07215 | MD-39609 | Soulard | Forest Park Medical Center | 2024-12-15 | 2024-12-24 | I21.4 | NSTEMI |
| H07216 | MD-32261 | Maplewood | Forest Park Medical Center | 2024-12-16 | 2024-12-22 | L03.115 | Cellulitis of right lower limb |
| H07217 | MD-23655 | Overland | North Lindbergh Regional Hospital | 2024-12-18 | 2024-12-31 | I16.0 | Hypertensive urgency |
| H07218 | MD-24942 | Affton | South Grand Hospital | 2024-12-18 | 2024-12-19 | J18.9 | Pneumonia, unspecified organism |
| H07219 | MD-34482 | Granite City | Tri-Cities Memorial Hospital | 2024-12-18 | 2024-12-21 | I16.0 | Hypertensive urgency |
| H07220 | MD-38495 | Maplewood | South Grand Hospital | 2024-12-19 | 2024-12-28 | N39.0 | Urinary tract infection |
| H07221 | MD-37045 | Affton | South Grand Hospital | 2024-12-20 | 2024-12-24 | J18.9 | Pneumonia, unspecified organism |
| H07222 | MD-24417 | Maplewood | St. Bernadette Hospital | 2024-12-22 | 2024-12-23 | I16.0 | Hypertensive urgency |
| H07223 | MD-24625 | Soulard | South Grand Hospital | 2024-12-23 | 2024-12-25 | J18.9 | Pneumonia, unspecified organism |
| H07224 | MD-12049 | Florissant | North Lindbergh Regional Hospital | 2024-12-24 | 2024-12-25 | E11.621 | Type 2 DM with foot ulcer |
| H07225 | MD-34363 | Overland | St. Bernadette Hospital | 2024-12-24 | 2024-12-29 | E11.621 | Type 2 DM with foot ulcer |
| H07226 | MD-36068 | Kirkwood | St. Bernadette Hospital | 2024-12-25 | 2024-12-27 | A41.9 | Sepsis, unspecified organism |
| H07227 | MD-14419 | Soulard | South Grand Hospital | 2024-12-26 | 2024-12-28 | R55 | Syncope and collapse |
| H07228 | MD-11518 | Kirkwood | Forest Park Medical Center | 2024-12-27 | 2025-01-05 | J18.9 | Pneumonia, unspecified organism |
| H07229 | MD-23905 | Florissant | North Lindbergh Regional Hospital | 2024-12-28 | 2024-12-29 | I21.4 | NSTEMI |
| H07230 | MD-33256 | Overland | St. Bernadette Hospital | 2024-12-28 | 2025-01-11 | E11.621 | Type 2 DM with foot ulcer |
| H07231 | MD-34308 | Maplewood | St. Bernadette Hospital | 2024-12-29 | 2024-12-31 | I16.0 | Hypertensive urgency |
| H07232 | MD-11087 | Granite City | Tri-Cities Memorial Hospital | 2024-12-31 | 2025-01-02 | E87.5 | Hyperkalemia |
| H07233 | MD-24159 | Soulard | South Grand Hospital | 2024-12-31 | 2025-01-01 | R55 | Syncope and collapse |
| H07234 | MD-37147 | Florissant | North Lindbergh Regional Hospital | 2024-12-31 | 2025-01-03 | N39.0 | Urinary tract infection |
| H07235 | MD-38691 | Overland | Forest Park Medical Center | 2024-12-31 | 2025-01-03 | I50.33 | Acute on chronic diastolic heart failure |
| H07236 | MD-25176 | Granite City | Tri-Cities Memorial Hospital | 2025-01-01 | 2025-01-04 | I21.4 | NSTEMI |
| H07237 | MD-36036 | Overland | North Lindbergh Regional Hospital | 2025-01-01 | 2025-01-03 | N39.0 | Urinary tract infection |
| H07238 | MD-33611 | Maplewood | Forest Park Medical Center | 2025-01-02 | 2025-01-07 | I16.0 | Hypertensive urgency |
| H07239 | MD-10084 | Soulard | South Grand Hospital | 2025-01-03 | 2025-01-05 | D62 | Acute posthemorrhagic anemia |
| H07240 | MD-31711 | Kirkwood | St. Bernadette Hospital | 2025-01-03 | 2025-01-05 | T82.868A | Thrombosis due to vascular prosthetic devices |
| H07241 | MD-16083 | Granite City | Tri-Cities Memorial Hospital | 2025-01-05 | 2025-01-19 | E87.70 | Fluid overload, unspecified |
| H07242 | MD-19301 | Overland | Forest Park Medical Center | 2025-01-05 | 2025-01-09 | I21.4 | NSTEMI |
| H07243 | MD-27305 | Kirkwood | Forest Park Medical Center | 2025-01-07 | 2025-01-12 | I16.0 | Hypertensive urgency |
| H07244 | MD-32112 | Florissant | Forest Park Medical Center | 2025-01-07 | 2025-01-10 | I50.33 | Acute on chronic diastolic heart failure |
| H07245 | MD-14419 | Soulard | South Grand Hospital | 2025-01-09 | 2025-01-14 | R55 | Syncope and collapse |
| H07246 | MD-24213 | Maplewood | South Grand Hospital | 2025-01-12 | 2025-01-17 | E87.70 | Fluid overload, unspecified |
| H07247 | MD-28515 | Florissant | North Lindbergh Regional Hospital | 2025-01-12 | 2025-01-16 | T82.868A | Thrombosis due to vascular prosthetic devices |
| H07248 | MD-33601 | Affton | Forest Park Medical Center | 2025-01-12 | 2025-01-17 | I63.9 | Cerebral infarction, unspecified |
| H07249 | MD-11572 | Soulard | South Grand Hospital | 2025-01-13 | 2025-01-16 | E87.70 | Fluid overload, unspecified |
| H07250 | MD-38342 | Granite City | Tri-Cities Memorial Hospital | 2025-01-13 | 2025-01-21 | N25.81 | Secondary hyperparathyroidism of renal origin |
| H07251 | MD-39062 | Florissant | North Lindbergh Regional Hospital | 2025-01-13 | 2025-01-17 | T82.868A | Thrombosis due to vascular prosthetic devices |
| H07252 | MD-25024 | Affton | South Grand Hospital | 2025-01-15 | 2025-01-26 | E87.5 | Hyperkalemia |
| H07253 | MD-21857 | Kirkwood | St. Bernadette Hospital | 2025-01-16 | 2025-01-17 | E87.70 | Fluid overload, unspecified |
| H07254 | MD-10710 | Maplewood | St. Bernadette Hospital | 2025-01-17 | 2025-01-27 | E11.621 | Type 2 DM with foot ulcer |
| H07255 | MD-13750 | Florissant | Forest Park Medical Center | 2025-01-17 | 2025-01-23 | I16.0 | Hypertensive urgency |
| H07256 | MD-21179 | Affton | South Grand Hospital | 2025-01-17 | 2025-01-21 | E87.5 | Hyperkalemia |
| H07257 | MD-22447 | Maplewood | Forest Park Medical Center | 2025-01-17 | 2025-01-19 | S72.001A | Fracture of neck of right femur |
| H07258 | MD-29280 | Florissant | North Lindbergh Regional Hospital | 2025-01-17 | 2025-01-21 | N25.81 | Secondary hyperparathyroidism of renal origin |
| H07259 | MD-29549 | Granite City | Tri-Cities Memorial Hospital | 2025-01-17 | 2025-01-18 | E87.70 | Fluid overload, unspecified |

… (696 more rows in the original file)

## incenter\_census\_monthly.csv

[Open the file](inputs/incenter_census_monthly.csv) · CSV table, 669 KB

| month | clinic | patient\_id | status | modality | schedule | treatments | first\_tx | last\_tx | access\_used |
|---|---|---|---|---|---|---|---|---|---|
| 2025-01 | Affton | MD-10255 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-10468 | Permanent | ICHD | MWF | 11 | 2025-01-03 | 2025-01-29 | AVF |
| 2025-01 | Affton | MD-10535 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | CVC |
| 2025-01 | Affton | MD-11496 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-11543 | Permanent | ICHD | TTS | 12 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-12783 | Permanent | ICHD | MWF | 3 | 2025-01-03 | 2025-01-08 | AVF |
| 2025-01 | Affton | MD-13029 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | CVC |
| 2025-01 | Affton | MD-13118 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-14005 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-14179 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-14271 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-14341 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVG |
| 2025-01 | Affton | MD-15090 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVG |
| 2025-01 | Affton | MD-15228 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-15531 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-16570 | Permanent | ICHD | MWF | 6 | 2025-01-20 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-17352 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVG |
| 2025-01 | Affton | MD-18403 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-18787 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-18879 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVG |
| 2025-01 | Affton | MD-18894 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-18965 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-19179 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-19468 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-20086 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-29 | CVC |
| 2025-01 | Affton | MD-20163 | Permanent | ICHD | TTS | 11 | 2025-01-02 | 2025-01-28 | AVF |
| 2025-01 | Affton | MD-20602 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-20618 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-21179 | Permanent | ICHD | MWF | 11 | 2025-01-03 | 2025-01-31 | AVG |
| 2025-01 | Affton | MD-21499 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-21921 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-22321 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-22477 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-23293 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-23540 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVG |
| 2025-01 | Affton | MD-23669 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-24225 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-24325 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-24492 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-24500 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVG |
| 2025-01 | Affton | MD-24821 | Permanent | ICHD | MWF | 11 | 2025-01-03 | 2025-01-31 | CVC |
| 2025-01 | Affton | MD-24942 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-24968 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-25024 | Permanent | ICHD | MWF | 8 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-26315 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-26927 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | CVC |
| 2025-01 | Affton | MD-27306 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-28800 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-29057 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-29159 | Permanent | ICHD | MWF | 13 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-29594 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-29918 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | CVC |
| 2025-01 | Affton | MD-30160 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-30657 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-33030 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-31 | AVF |
| 2025-01 | Affton | MD-33066 | Permanent | ICHD | MWF | 12 | 2025-01-03 | 2025-01-29 | CVC |
| 2025-01 | Affton | MD-33141 | Permanent | ICHD | TTS | 13 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-33601 | Permanent | ICHD | TTS | 11 | 2025-01-02 | 2025-01-30 | AVF |
| 2025-01 | Affton | MD-33829 | Permanent | ICHD | TTS | 11 | 2025-01-02 | 2025-01-25 | AVF |

… (9,024 more rows in the original file)

## lab\_blood\_cultures\_incenter.csv

[Open the file](inputs/lab_blood_cultures_incenter.csv) · CSV table, 112 KB

| accession | patient\_id | draw\_clinic | collected | time | set | drawn\_from | bottles | bottles\_positive | result | status | reported |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q243372806-1 | MD-26637 | Florissant | 2024-12-02 | 15:16 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-07 |
| Q243372806-2 | MD-26637 | Florissant | 2024-12-02 | 15:16 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-07 |
| Q243374323-1 | MD-27262 | Kirkwood | 2024-12-02 | 17:22 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-07 |
| Q243374323-2 | MD-27262 | Kirkwood | 2024-12-02 | 17:22 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-07 |
| Q243391265-1 | MD-23686 | Florissant | 2024-12-04 | 18:44 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-09 |
| Q243391265-2 | MD-23686 | Florissant | 2024-12-04 | 18:44 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-09 |
| Q243395216-1 | MD-15121 | Maplewood | 2024-12-04 | 19:47 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-09 |
| Q243395216-2 | MD-15121 | Maplewood | 2024-12-04 | 19:47 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-09 |
| Q243394726-1 | MD-30034 | Soulard | 2024-12-04 | 16:59 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-09 |
| Q243394726-2 | MD-30034 | Soulard | 2024-12-04 | 16:59 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-09 |
| Q243405272-1 | MD-27478 | Granite City | 2024-12-05 | 14:01 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-10 |
| Q243405272-2 | MD-27478 | Granite City | 2024-12-05 | 14:01 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-10 |
| Q243412402-1 | MD-34512 | Affton | 2024-12-06 | 19:29 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-11 |
| Q243412402-2 | MD-34512 | Affton | 2024-12-06 | 19:29 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-11 |
| Q243412827-1 | MD-39062 | Florissant | 2024-12-06 | 18:15 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-11 |
| Q243412827-2 | MD-39062 | Florissant | 2024-12-06 | 18:15 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-11 |
| Q243447126-1 | MD-38984 | Affton | 2024-12-09 | 16:03 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243447126-2 | MD-38984 | Affton | 2024-12-09 | 16:03 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243448601-1 | MD-38984 | Affton | 2024-12-09 | 08:07 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243448601-2 | MD-38984 | Affton | 2024-12-09 | 08:07 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243447880-1 | MD-35354 | Granite City | 2024-12-09 | 11:30 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243447880-2 | MD-35354 | Granite City | 2024-12-09 | 11:30 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243442751-1 | MD-23242 | Maplewood | 2024-12-09 | 19:15 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243442751-2 | MD-23242 | Maplewood | 2024-12-09 | 19:15 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243445869-1 | MD-15179 | Soulard | 2024-12-09 | 12:34 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243445869-2 | MD-15179 | Soulard | 2024-12-09 | 12:34 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-14 |
| Q243468368-1 | MD-18879 | Affton | 2024-12-11 | 07:36 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-16 |
| Q243468368-2 | MD-18879 | Affton | 2024-12-11 | 07:36 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-16 |
| Q243478848-1 | MD-26772 | Kirkwood | 2024-12-12 | 09:00 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-17 |
| Q243478848-2 | MD-26772 | Kirkwood | 2024-12-12 | 09:00 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-17 |
| Q243481170-1 | MD-27809 | Overland | 2024-12-13 | 17:13 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-18 |
| Q243481170-2 | MD-27809 | Overland | 2024-12-13 | 17:13 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-18 |
| Q243496916-1 | MD-21536 | Florissant | 2024-12-14 | 12:17 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-19 |
| Q243496916-2 | MD-21536 | Florissant | 2024-12-14 | 12:17 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-19 |
| Q243513062-1 | MD-32183 | Kirkwood | 2024-12-16 | 08:58 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-21 |
| Q243513062-2 | MD-32183 | Kirkwood | 2024-12-16 | 08:58 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-21 |
| Q243525217-1 | MD-10710 | Maplewood | 2024-12-17 | 19:49 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-22 |
| Q243525217-2 | MD-10710 | Maplewood | 2024-12-17 | 19:49 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-22 |
| Q243532079-1 | MD-15179 | Soulard | 2024-12-18 | 12:10 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-23 |
| Q243532079-2 | MD-15179 | Soulard | 2024-12-18 | 12:10 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-23 |
| Q243541385-1 | MD-16908 | Florissant | 2024-12-19 | 18:51 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-24 |
| Q243541385-2 | MD-16908 | Florissant | 2024-12-19 | 18:51 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-24 |
| Q243552584-1 | MD-11526 | Florissant | 2024-12-20 | 07:08 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-25 |
| Q243552584-2 | MD-11526 | Florissant | 2024-12-20 | 07:08 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-25 |
| Q243559449-1 | MD-37428 | Overland | 2024-12-20 | 15:39 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-25 |
| Q243559449-2 | MD-37428 | Overland | 2024-12-20 | 15:39 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2024-12-25 |
| Q243562530-1 | MD-26674 | Florissant | 2024-12-21 | 13:08 | 1 of 2 | Circuit | 2 | 2 | Staphylococcus aureus (MSSA) | Final | 2024-12-25 |
| Q243562530-2 | MD-26674 | Florissant | 2024-12-21 | 13:08 | 2 of 2 | Circuit | 2 | 2 | Staphylococcus aureus (MSSA) | Final | 2024-12-23 |
| Q243561285-1 | MD-37183 | Soulard | 2024-12-21 | 08:00 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-26 |
| Q243561285-2 | MD-37183 | Soulard | 2024-12-21 | 08:00 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-26 |
| Q243585542-1 | MD-36068 | Kirkwood | 2024-12-23 | 19:00 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-28 |
| Q243585542-2 | MD-36068 | Kirkwood | 2024-12-23 | 19:00 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-28 |
| Q243584247-1 | MD-38239 | Maplewood | 2024-12-23 | 09:49 | 1 of 2 | Circuit | 2 | 2 | Enterococcus faecalis | Final | 2024-12-27 |
| Q243584247-2 | MD-38239 | Maplewood | 2024-12-23 | 09:49 | 2 of 2 | Circuit | 2 | 2 | Enterococcus faecalis | Final | 2024-12-26 |
| Q243585287-1 | MD-29964 | Overland | 2024-12-23 | 09:10 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-28 |
| Q243585287-2 | MD-29964 | Overland | 2024-12-23 | 09:10 | 2 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2024-12-28 |
| Q243629521-1 | MD-14767 | Overland | 2024-12-27 | 19:10 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2025-01-01 |
| Q243629521-2 | MD-14767 | Overland | 2024-12-27 | 19:10 | 2 of 2 | Peripheral | 2 | 0 | No growth 5 days | Final | 2025-01-01 |
| Q243622505-1 | MD-18206 | Soulard | 2024-12-27 | 10:20 | 1 of 2 | Circuit | 2 | 0 | No growth 5 days | Final | 2025-01-01 |

… (1,043 more rows in the original file)

## nhsn\_events\_submitted.csv

[Open the file](inputs/nhsn_events_submitted.csv) · CSV table, 7 KB

| event\_no | clinic | patient\_id | event\_date | event\_type | access\_type | suspected\_source | submitted |
|---|---|---|---|---|---|---|---|
| 58120 | Soulard | MD-28172 | 2025-01-15 | Positive blood culture | CVC | Contamination | 2025-02-14 |
| 58127 | Kirkwood | MD-28714 | 2025-01-17 | Positive blood culture | CVC | Vascular access | 2025-02-12 |
| 58134 | Florissant | MD-14024 | 2025-01-28 | Positive blood culture | AVF | Vascular access | 2025-03-11 |
| 58141 | Maplewood | MD-22164 | 2025-01-30 | Positive blood culture | CVC | Vascular access | 2025-03-12 |
| 58148 | Maplewood | MD-20305 | 2025-02-01 | Positive blood culture | CVC | A source other than the vascular access | 2025-03-08 |
| 58155 | Overland | MD-37813 | 2025-02-12 | Pus, redness, or increased swelling | CVC |   | 2025-03-22 |
| 58162 | Granite City | MD-15894 | 2025-02-17 | Positive blood culture | AVF | Uncertain | 2025-03-10 |
| 58169 | Maplewood | MD-15121 | 2025-02-21 | Positive blood culture | AVF | Contamination | 2025-03-09 |
| 58176 | Kirkwood | MD-17385 | 2025-02-28 | Positive blood culture | AVF | Vascular access | 2025-04-22 |
| 58183 | Soulard | MD-14227 | 2025-03-08 | Positive blood culture | CVC | Vascular access | 2025-04-24 |
| 58190 | Florissant | MD-21717 | 2025-03-12 | Positive blood culture | CVC | Uncertain | 2025-04-24 |
| 58197 | Maplewood | MD-17379 | 2025-03-25 | IV antimicrobial start | AVG |   | 2025-04-15 |
| 58204 | Affton | MD-25024 | 2025-03-31 | Positive blood culture | AVF | Uncertain | 2025-05-09 |
| 58211 | Soulard | MD-36698 | 2025-04-04 | Positive blood culture | CVC | Uncertain | 2025-05-13 |
| 58218 | Maplewood | MD-29378 | 2025-04-09 | Positive blood culture | AVF | Contamination | 2025-05-14 |
| 58225 | Affton | MD-37275 | 2025-04-11 | Positive blood culture | CVC | Vascular access | 2025-05-07 |
| 58232 | Florissant | MD-28515 | 2025-04-11 | Positive blood culture | CVC | Vascular access | 2025-05-24 |
| 58239 | Florissant | MD-21717 | 2025-04-11 | Positive blood culture | CVC | Vascular access | 2025-05-23 |
| 58246 | Kirkwood | MD-17385 | 2025-04-11 | Positive blood culture | AVF | Vascular access | 2025-05-11 |
| 58253 | Affton | MD-35563 | 2025-04-18 | Positive blood culture | CVC | Vascular access | 2025-05-12 |
| 58260 | Kirkwood | MD-19112 | 2025-04-19 | Pus, redness, or increased swelling | AVF |   | 2025-05-16 |
| 58267 | Overland | MD-27769 | 2025-04-23 | Positive blood culture | CVC | Vascular access | 2025-05-16 |
| 58274 | Kirkwood | MD-20233 | 2025-04-29 | Positive blood culture | AVF | Uncertain | 2025-05-23 |
| 58281 | Kirkwood | MD-38899 | 2025-05-05 | Positive blood culture | AVF | Vascular access | 2025-06-14 |
| 58288 | Kirkwood | MD-17385 | 2025-05-09 | Pus, redness, or increased swelling | AVF |   | 2025-06-08 |
| 58295 | Kirkwood | MD-30786 | 2025-05-11 | IV antimicrobial start | AVF |   | 2025-06-14 |
| 58302 | Overland | MD-37813 | 2025-05-14 | Positive blood culture | CVC | Uncertain | 2025-06-10 |
| 58309 | Granite City | MD-27887 | 2025-05-16 | Positive blood culture | CVC | Vascular access | 2025-06-15 |
| 58316 | Overland | MD-14767 | 2025-05-19 | Positive blood culture | CVC | Vascular access | 2025-06-19 |
| 58323 | Florissant | MD-14468 | 2025-05-31 | Positive blood culture | CVC | Vascular access | 2025-07-18 |
| 58330 | Affton | MD-26927 | 2025-06-07 | Positive blood culture | CVC | Vascular access | 2025-07-08 |
| 58337 | Overland | MD-14767 | 2025-06-16 | Positive blood culture | CVC | Uncertain | 2025-07-13 |
| 58344 | Affton | MD-37275 | 2025-06-20 | Pus, redness, or increased swelling | CVC |   | 2025-07-14 |
| 58351 | Florissant | MD-16792 | 2025-06-25 | Positive blood culture | CVC | Vascular access | 2025-07-12 |
| 58358 | Florissant | MD-34339 | 2025-06-25 | Positive blood culture | AVF | Vascular access | 2025-07-10 |
| 58365 | Soulard | MD-31084 | 2025-06-25 | Positive blood culture | CVC | A source other than the vascular access | 2025-07-20 |
| 58372 | Soulard | MD-28904 | 2025-06-28 | Positive blood culture | CVC | Vascular access | 2025-07-10 |
| 58379 | Maplewood | MD-10710 | 2025-07-08 | Positive blood culture | CVC | Vascular access | 2025-08-10 |
| 58386 | Granite City | MD-29549 | 2025-07-09 | Positive blood culture | CVC | Vascular access | 2025-08-19 |
| 58393 | Kirkwood | MD-29299 | 2025-08-02 | Positive blood culture | AVF | Vascular access | 2025-09-14 |
| 58400 | Soulard | MD-39609 | 2025-08-04 | Positive blood culture | AVG | Uncertain | 2025-09-07 |
| 58407 | Affton | MD-33569 | 2025-08-09 | Positive blood culture | CVC | Vascular access | 2025-09-10 |
| 58414 | Kirkwood | MD-21257 | 2025-08-26 | Positive blood culture | AVF | Uncertain | 2025-09-18 |
| 58421 | Florissant | MD-32486 | 2025-09-05 | Positive blood culture | CVC | Vascular access | 2025-10-21 |
| 58428 | Florissant | MD-29122 | 2025-09-10 | Positive blood culture | AVF | Uncertain | 2025-10-09 |
| 58435 | Florissant | MD-38297 | 2025-09-12 | Positive blood culture | CVC | Contamination | 2025-10-23 |
| 58442 | Florissant | MD-37147 | 2025-09-18 | Positive blood culture | CVC | A source other than the vascular access | 2025-10-10 |
| 58449 | Florissant | MD-32486 | 2025-09-19 | Positive blood culture | CVC | Uncertain | 2025-10-21 |
| 58456 | Granite City | MD-11809 | 2025-09-20 | IV antimicrobial start | AVF |   | 2025-10-21 |
| 58463 | Florissant | MD-33572 | 2025-09-24 | Positive blood culture | CVC | Vascular access | 2025-10-17 |
| 58470 | Soulard | MD-31708 | 2025-09-25 | Positive blood culture | CVC | Vascular access | 2025-10-24 |
| 58477 | Overland | MD-34412 | 2025-10-03 | Positive blood culture | CVC | Vascular access | 2025-11-18 |
| 58484 | Overland | MD-15330 | 2025-10-08 | Positive blood culture | CVC | Uncertain | 2025-11-20 |
| 58491 | Kirkwood | MD-32910 | 2025-10-23 | Positive blood culture | CVC | Vascular access | 2025-11-14 |
| 58498 | Overland | MD-39744 | 2025-10-31 | Positive blood culture | CVC | Contamination | 2025-12-19 |
| 58505 | Kirkwood | MD-28808 | 2025-11-04 | IV antimicrobial start | AVF |   | 2025-12-22 |
| 58512 | Florissant | MD-39561 | 2025-11-07 | Positive blood culture | CVC | Vascular access | 2025-12-21 |
| 58519 | Overland | MD-37784 | 2025-11-10 | Positive blood culture | CVC | A source other than the vascular access | 2025-12-24 |
| 58526 | Affton | MD-13029 | 2025-11-11 | Positive blood culture | CVC | Vascular access | 2025-12-16 |

… (16 more rows in the original file)

## nursing\_audits\_staffing\_stock.xlsx

[Open the file](inputs/nursing_audits_staffing_stock.xlsx) · Excel workbook, 15 KB

**Sheet: Catheter care audit**

| Catheter connection / disconnection audit, form CC-4 |   |   |   |   |   |
|---|---|---|---|---|---|
| One line per audit round. "All steps met" means every step on the form was seen and done. |   |   |   |   |   |
| month | clinic | observer | observed | all\_steps\_met | remarks |
| 2025-01 | Florissant | Charge RN, own clinic | 24 | 24 |   |
| 2025-01 | Overland | Charge RN, own clinic | 27 | 27 |   |
| 2025-01 | Kirkwood | Charge RN, own clinic | 11 | 11 |   |
| 2025-01 | Maplewood | Charge RN, own clinic | 19 | 19 |   |
| 2025-01 | Soulard | Charge RN, own clinic | 24 | 23 |   |
| 2025-01 | Affton | Charge RN, own clinic | 29 | 28 |   |
| 2025-01 | Granite City | Charge RN, own clinic | 27 | 27 |   |
| 2025-02 | Florissant | Charge RN, own clinic | 24 | 23 |   |
| 2025-02 | Overland | Charge RN, own clinic | 27 | 27 |   |
| 2025-02 | Kirkwood | Charge RN, own clinic | 16 | 16 |   |
| 2025-02 | Maplewood | Charge RN, own clinic | 24 | 23 |   |
| 2025-02 | Soulard | Charge RN, own clinic | 21 | 21 |   |
| 2025-02 | Affton | Charge RN, own clinic | 28 | 28 |   |
| 2025-02 | Granite City | Charge RN, own clinic | 27 | 27 |   |
| 2025-03 | Florissant | Charge RN, own clinic | 29 | 28 |   |
| 2025-03 | Florissant | P. Williamson, infection prevention | 40 | 35 |   |
| 2025-03 | Overland | Charge RN, own clinic | 30 | 30 |   |
| 2025-03 | Overland | P. Williamson, infection prevention | 38 | 32 |   |
| 2025-03 | Kirkwood | Charge RN, own clinic | 12 | 12 |   |
| 2025-03 | Kirkwood | P. Williamson, infection prevention | 24 | 21 |   |
| 2025-03 | Maplewood | Charge RN, own clinic | 22 | 21 |   |
| 2025-03 | Soulard | Charge RN, own clinic | 24 | 24 |   |
| 2025-03 | Affton | Charge RN, own clinic | 32 | 31 |   |
| 2025-03 | Granite City | Charge RN, own clinic | 25 | 24 |   |
| 2025-04 | Florissant | Charge RN, own clinic | 21 | 20 |   |
| 2025-04 | Overland | Charge RN, own clinic | 18 | 18 |   |
| 2025-04 | Kirkwood | Charge RN, own clinic | 11 | 9 |   |
| 2025-04 | Maplewood | Charge RN, own clinic | 29 | 29 |   |
| 2025-04 | Maplewood | P. Williamson, infection prevention | 36 | 31 |   |
| 2025-04 | Soulard | Charge RN, own clinic | 30 | 30 |   |
| 2025-04 | Soulard | P. Williamson, infection prevention | 40 | 35 |   |
| 2025-04 | Affton | Charge RN, own clinic | 32 | 30 |   |
| 2025-04 | Affton | P. Williamson, infection prevention | 37 | 32 |   |
| 2025-04 | Granite City | Charge RN, own clinic | 26 | 25 |   |
| 2025-05 | Florissant | Charge RN, own clinic | 18 | 18 |   |
| 2025-05 | Overland | Charge RN, own clinic | 20 | 20 |   |
| 2025-05 | Kirkwood | Charge RN, own clinic | 16 | 16 |   |
| 2025-05 | Maplewood | Charge RN, own clinic | 32 | 32 |   |
| 2025-05 | Soulard | Charge RN, own clinic | 19 | 19 |   |
| 2025-05 | Affton | Charge RN, own clinic | 27 | 27 |   |
| 2025-05 | Granite City | Charge RN, own clinic | 23 | 23 |   |
| 2025-06 | Florissant | Charge RN, own clinic | 24 | 24 |   |
| 2025-06 | Overland | Charge RN, own clinic | 30 | 28 |   |
| 2025-06 | Kirkwood | Charge RN, own clinic | 15 | 15 |   |
| 2025-06 | Maplewood | Charge RN, own clinic | 22 | 21 |   |
| 2025-06 | Soulard | Charge RN, own clinic | 31 | 30 |   |
| 2025-06 | Affton | Charge RN, own clinic | 23 | 21 |   |
| 2025-06 | Granite City | Charge RN, own clinic | 25 | 23 |   |
| 2025-07 | Florissant | Charge RN, own clinic | 20 | 19 |   |
| 2025-07 | Overland | Charge RN, own clinic | 29 | 28 |   |
| 2025-07 | Kirkwood | Charge RN, own clinic | 15 | 15 |   |
| 2025-07 | Maplewood | Charge RN, own clinic | 24 | 24 |   |
| 2025-07 | Soulard | Charge RN, own clinic | 19 | 19 |   |
| 2025-07 | Affton | Charge RN, own clinic | 20 | 18 |   |
| 2025-08 | Florissant | Charge RN, own clinic | 20 | 18 |   |
| 2025-08 | Overland | Charge RN, own clinic | 32 | 31 |   |
| 2025-08 | Kirkwood | Charge RN, own clinic | 16 | 16 |   |

… (64 more rows in the original file)

**Sheet: Cannulation audit**

| Fistula and graft cannulation audit, form CN-2 (rev. 2021) |   |   |   |   |
|---|---|---|---|---|
| Steps on form: hand hygiene, new site at least 1/4 in. from last, skin antisepsis and dry time, needle angle, taping. |   |   |   |   |
| quarter | clinic | observer | observed | all\_steps\_met |
| 2025-Q1 | Florissant | Charge RN, own clinic | 33 | 32 |
| 2025-Q1 | Overland | Charge RN, own clinic | 36 | 34 |
| 2025-Q1 | Kirkwood | Charge RN, own clinic | 29 | 29 |
| 2025-Q1 | Maplewood | Charge RN, own clinic | 20 | 20 |
| 2025-Q1 | Soulard | Charge RN, own clinic | 29 | 29 |
| 2025-Q1 | Affton | Charge RN, own clinic | 21 | 21 |
| 2025-Q1 | Granite City | Charge RN, own clinic | 33 | 32 |
| 2025-Q2 | Florissant | Charge RN, own clinic | 31 | 29 |
| 2025-Q2 | Overland | Charge RN, own clinic | 29 | 29 |
| 2025-Q2 | Kirkwood | Charge RN, own clinic | 23 | 22 |
| 2025-Q2 | Maplewood | Charge RN, own clinic | 32 | 32 |
| 2025-Q2 | Soulard | Charge RN, own clinic | 28 | 27 |
| 2025-Q2 | Affton | Charge RN, own clinic | 30 | 30 |
| 2025-Q2 | Granite City | Charge RN, own clinic | 24 | 23 |
| 2025-Q3 | Florissant | Charge RN, own clinic | 32 | 31 |
| 2025-Q3 | Overland | Charge RN, own clinic | 25 | 24 |
| 2025-Q3 | Kirkwood | Charge RN, own clinic | 28 | 28 |
| 2025-Q3 | Maplewood | Charge RN, own clinic | 28 | 27 |
| 2025-Q3 | Soulard | Charge RN, own clinic | 32 | 32 |
| 2025-Q3 | Affton | Charge RN, own clinic | 35 | 33 |
| 2025-Q3 | Granite City | Charge RN, own clinic | 35 | 35 |
| 2025-Q4 | Florissant | Charge RN, own clinic | 22 | 20 |
| 2025-Q4 | Overland | Charge RN, own clinic | 27 | 26 |
| 2025-Q4 | Kirkwood | Charge RN, own clinic | 36 | 36 |
| 2025-Q4 | Maplewood | Charge RN, own clinic | 23 | 22 |
| 2025-Q4 | Soulard | Charge RN, own clinic | 35 | 35 |
| 2025-Q4 | Affton | Charge RN, own clinic | 30 | 30 |
| 2025-Q4 | Granite City | Charge RN, own clinic | 28 | 28 |
| 2026-Q1 | Florissant | Charge RN, own clinic | 30 | 29 |
| 2026-Q1 | Overland | Charge RN, own clinic | 28 | 28 |
| 2026-Q1 | Kirkwood | Charge RN, own clinic | 24 | 22 |
| 2026-Q1 | Maplewood | Charge RN, own clinic | 21 | 20 |
| 2026-Q1 | Soulard | Charge RN, own clinic | 21 | 21 |
| 2026-Q1 | Affton | Charge RN, own clinic | 30 | 28 |
| 2026-Q1 | Granite City | Charge RN, own clinic | 27 | 25 |

**Sheet: Staffing**

| Direct care staffing by clinic |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FTE at month end. Agency share is agency RN and PCT hours as a percentage of all direct care hours. |   |   |   |   |   |   |
| month | clinic | rn\_fte\_budget | rn\_fte\_filled | pct\_fte\_budget | pct\_fte\_filled | agency\_hours\_pct |
| 2025-01 | Florissant | 9 | 8 | 16 | 16 | 5 |
| 2025-01 | Overland | 7 | 7 | 13 | 13 | 3.2 |
| 2025-01 | Kirkwood | 8 | 7 | 15 | 15 | 4.2 |
| 2025-01 | Maplewood | 6 | 6 | 12 | 12 | 5.1 |
| 2025-01 | Soulard | 7 | 6 | 12 | 11 | 4.2 |
| 2025-01 | Affton | 6 | 6 | 11 | 10 | 4.7 |
| 2025-01 | Granite City | 5 | 5 | 10 | 9 | 3.3 |
| 2025-02 | Florissant | 9 | 8 | 16 | 15 | 2.5 |
| 2025-02 | Overland | 7 | 7 | 13 | 12 | 3.3 |
| 2025-02 | Kirkwood | 8 | 8 | 15 | 14 | 2.5 |
| 2025-02 | Maplewood | 6 | 6 | 12 | 11 | 4.9 |
| 2025-02 | Soulard | 7 | 7 | 12 | 12 | 2.6 |
| 2025-02 | Affton | 6 | 6 | 11 | 11 | 7.2 |
| 2025-02 | Granite City | 5 | 4 | 10 | 10 | 3.7 |
| 2025-03 | Florissant | 9 | 9 | 16 | 16 | 4.6 |
| 2025-03 | Overland | 7 | 7 | 13 | 13 | 3.9 |
| 2025-03 | Kirkwood | 8 | 8 | 15 | 14 | 4.1 |
| 2025-03 | Maplewood | 6 | 6 | 12 | 12 | 5.8 |
| 2025-03 | Soulard | 7 | 6 | 12 | 12 | 5.5 |
| 2025-03 | Affton | 6 | 6 | 11 | 11 | 7.1 |
| 2025-03 | Granite City | 5 | 5 | 10 | 10 | 5.4 |
| 2025-04 | Florissant | 9 | 8 | 16 | 16 | 3.2 |
| 2025-04 | Overland | 7 | 7 | 13 | 13 | 6.5 |
| 2025-04 | Kirkwood | 8 | 8 | 15 | 15 | 2.2 |
| 2025-04 | Maplewood | 6 | 4 | 12 | 11 | 18.1 |
| 2025-04 | Soulard | 7 | 7 | 12 | 12 | 3.3 |
| 2025-04 | Affton | 6 | 6 | 11 | 11 | 7.2 |
| 2025-04 | Granite City | 5 | 5 | 10 | 9 | 6.3 |
| 2025-05 | Florissant | 9 | 9 | 16 | 16 | 2.6 |
| 2025-05 | Overland | 7 | 7 | 13 | 12 | 6 |
| 2025-05 | Kirkwood | 8 | 8 | 15 | 14 | 4.6 |
| 2025-05 | Maplewood | 6 | 4 | 12 | 12 | 17.4 |
| 2025-05 | Soulard | 7 | 6 | 12 | 11 | 4.6 |
| 2025-05 | Affton | 6 | 5 | 11 | 11 | 4.4 |
| 2025-05 | Granite City | 5 | 4 | 10 | 10 | 6.4 |
| 2025-06 | Florissant | 9 | 8 | 16 | 16 | 4.5 |
| 2025-06 | Overland | 7 | 7 | 13 | 13 | 3.7 |
| 2025-06 | Kirkwood | 8 | 8 | 15 | 14 | 1 |
| 2025-06 | Maplewood | 6 | 4 | 12 | 12 | 23.9 |
| 2025-06 | Soulard | 7 | 7 | 12 | 12 | 2.3 |
| 2025-06 | Affton | 6 | 6 | 11 | 10 | 5.7 |
| 2025-06 | Granite City | 5 | 5 | 10 | 10 | 3.4 |
| 2025-07 | Florissant | 9 | 9 | 16 | 15 | 4.9 |
| 2025-07 | Overland | 7 | 7 | 13 | 13 | 6.4 |
| 2025-07 | Kirkwood | 8 | 7 | 15 | 15 | 4.6 |
| 2025-07 | Maplewood | 6 | 4 | 12 | 11 | 18.7 |
| 2025-07 | Soulard | 7 | 7 | 12 | 11 | 3 |
| 2025-07 | Affton | 6 | 6 | 11 | 10 | 7.2 |
| 2025-07 | Granite City | 5 | 5 | 10 | 10 | 3.3 |
| 2025-08 | Florissant | 9 | 9 | 16 | 15 | 4.7 |
| 2025-08 | Overland | 7 | 4 | 13 | 12 | 29.3 |
| 2025-08 | Kirkwood | 8 | 7 | 15 | 14 | 2.3 |
| 2025-08 | Maplewood | 6 | 4 | 12 | 12 | 17.3 |
| 2025-08 | Soulard | 7 | 7 | 12 | 11 | 3.3 |
| 2025-08 | Affton | 6 | 6 | 11 | 10 | 5.2 |
| 2025-08 | Granite City | 5 | 5 | 10 | 10 | 4 |
| 2025-09 | Florissant | 9 | 9 | 16 | 16 | 2.8 |

… (48 more rows in the original file)

**Sheet: End cap stock**

| CHG end cap pilot: stock by month, Soulard and Affton |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts are single caps, from the stock-room count on the last working day. Pilot began 2 September 2025. |   |   |   |   |   |   |
| month | clinic | opening | received | transferred | closing | remarks |
| 2025-09 | Affton | 0 | 800 |   | 606 |   |
| 2025-10 | Affton | 606 | 400 |   | 803 |   |
| 2025-11 | Affton | 803 | 400 |   | 1022 |   |
| 2025-12 | Affton | 1022 | 0 | -300 | 542 | To Soulard |
| 2026-01 | Affton | 542 | 400 |   | 743 |   |
| 2026-02 | Affton | 743 | 400 |   | 952 |   |
| 2026-03 | Affton | 952 | 0 |   | 789 |   |
| 2025-09 | Soulard | 0 | 800 |   | 376 |   |
| 2025-10 | Soulard | 376 | 400 |   | 326 |   |
| 2025-11 | Soulard | 326 | 400 |   | 352 |   |
| 2025-12 | Soulard | 352 | 400 | 300 | 618 | From Affton |
| 2026-01 | Soulard | 618 | 400 |   | 555 |   |
| 2026-02 | Soulard | 555 | 400 |   | 573 |   |
| 2026-03 | Soulard | 573 | 400 |   | 575 |   |

## patient\_roster\_and\_mrns.xlsx

[Open the file](inputs/patient_roster_and_mrns.xlsx) · Excel workbook, 43 KB

**Sheet: Roster**

| patient\_id | dob | sex | modality | current\_clinic | start\_date | end\_date | end\_reason |
|---|---|---|---|---|---|---|---|
| MD-10003 | 1952-08-09 | M | ICHD | Maplewood | 2018-01-04 | 2025-10-04 | Deceased |
| MD-10009 | 1952-04-19 | F | ICHD | Maplewood | 2023-12-17 |   |   |
| MD-10072 | 1955-08-12 | M | ICHD | Maplewood | 2024-10-21 |   |   |
| MD-10083 | 1968-08-18 | F | HHD | Kirkwood | 2022-03-07 |   |   |
| MD-10084 | 1972-06-11 | F | ICHD | Soulard | 2020-10-23 |   |   |
| MD-10097 | 1945-05-23 | F | ICHD | Overland | 2023-10-26 |   |   |
| MD-10121 | 1962-10-27 | M | ICHD | Overland | 2025-01-15 |   |   |
| MD-10146 | 1972-02-18 | F | ICHD | Granite City | 2021-09-27 |   |   |
| MD-10147 | 1968-02-08 | F | ICHD | Florissant | 2025-11-17 |   |   |
| MD-10155 | 1940-03-14 | F | ICHD | Kirkwood | 2023-01-27 | 2025-04-21 | Hospice |
| MD-10167 | 1984-12-10 | F | ICHD | Maplewood | 2023-09-15 |   |   |
| MD-10185 | 1940-01-12 | F | PD | Florissant | 2021-08-22 |   |   |
| MD-10202 | 1944-03-20 | M | ICHD | Overland | 2022-08-16 |   |   |
| MD-10218 | 1961-04-25 | F | ICHD | Florissant | 2023-10-03 | 2024-12-10 | Transplant |
| MD-10226 | 1990-08-25 | F | PD | Florissant | 2023-11-16 |   |   |
| MD-10245 | 1963-03-27 | M | ICHD | Soulard | 2024-02-07 |   |   |
| MD-10248 | 1951-03-26 | M | ICHD | Kirkwood | 2021-12-04 |   |   |
| MD-10255 | 1960-01-18 | F | ICHD | Affton | 2017-07-17 |   |   |
| MD-10290 | 1975-02-19 | F | ICHD | Maplewood | 2023-05-01 |   |   |
| MD-10292 | 1971-03-13 | M | ICHD | Florissant | 2024-07-22 |   |   |
| MD-10345 | 1968-07-22 | F | ICHD | Overland | 2023-06-14 | 2026-01-14 | Moved out of area |
| MD-10356 | 1949-10-07 | F | ICHD | Maplewood | 2021-12-18 |   |   |
| MD-10373 | 1955-10-13 | M | ICHD | Granite City | 2021-01-01 |   |   |
| MD-10398 | 1989-03-25 | F | ICHD | Florissant | 2022-04-10 |   |   |
| MD-10418 | 1966-07-10 | F | ICHD | Overland | 2025-07-04 |   |   |
| MD-10468 | 1954-08-05 | M | ICHD | Affton | 2023-12-10 |   |   |
| MD-10493 | 1953-10-04 | F | ICHD | Affton | 2025-07-12 |   |   |
| MD-10535 | 1963-08-18 | F | ICHD | Affton | 2024-07-07 |   |   |
| MD-10605 | 1990-06-10 | F | ICHD | Florissant | 2022-08-23 |   |   |
| MD-10655 | 1981-03-14 | M | ICHD | Maplewood | 2024-10-11 | 2026-03-24 | Moved out of area |
| MD-10662 | 1944-09-14 | M | ICHD | Kirkwood | 2019-07-31 |   |   |
| MD-10669 | 1990-04-13 | M | ICHD | Florissant | 2020-07-19 |   |   |
| MD-10685 | 1989-08-25 | M | ICHD | Granite City | 2023-03-01 |   |   |
| MD-10694 | 1989-06-10 | F | ICHD | Granite City | 2025-12-14 |   |   |
| MD-10710 | 1965-09-24 | M | ICHD | Maplewood | 2024-03-05 |   |   |
| MD-10747 | 1943-05-07 | M | ICHD | Overland | 2023-02-06 |   |   |
| MD-10772 | 1990-02-05 | M | ICHD | Overland | 2019-01-01 | 2025-06-19 | Deceased |
| MD-10850 | 1983-06-01 | F | ICHD | Kirkwood | 2018-09-04 |   |   |
| MD-10943 | 1943-01-19 | F | ICHD | Soulard | 2019-04-11 |   |   |
| MD-11087 | 1982-10-12 | M | ICHD | Granite City | 2021-04-08 |   |   |
| MD-11124 | 1972-11-17 | M | ICHD | Florissant | 2025-11-21 |   |   |
| MD-11210 | 1941-06-15 | F | ICHD | Overland | 2022-04-03 |   |   |
| MD-11314 | 1945-05-05 | M | ICHD | Soulard | 2024-10-16 |   |   |
| MD-11329 | 1986-01-02 | M | ICHD | Overland | 2017-06-29 | 2024-12-30 | Transplant |
| MD-11366 | 1981-05-28 | M | ICHD | Florissant | 2021-02-02 |   |   |
| MD-11413 | 1982-09-24 | F | ICHD | Granite City | 2026-01-20 |   |   |
| MD-11440 | 1954-05-21 | M | ICHD | Granite City | 2019-12-27 |   |   |
| MD-11442 | 1959-01-05 | F | ICHD | Granite City | 2022-07-02 |   |   |
| MD-11452 | 1965-03-05 | M | ICHD | Granite City | 2019-01-16 |   |   |
| MD-11466 | 1949-03-09 | F | ICHD | Granite City | 2024-08-06 |   |   |
| MD-11477 | 1941-08-08 | F | ICHD | Florissant | 2017-01-29 | 2025-10-11 | Changed provider |
| MD-11496 | 1992-07-09 | F | ICHD | Affton | 2022-05-04 | 2025-07-23 | Deceased |
| MD-11518 | 1984-03-27 | F | ICHD | Kirkwood | 2023-10-01 | 2025-02-13 | Deceased |
| MD-11526 | 1982-04-05 | M | ICHD | Florissant | 2023-04-02 |   |   |
| MD-11543 | 1972-06-11 | F | ICHD | Affton | 2022-06-30 |   |   |
| MD-11572 | 1966-04-04 | F | ICHD | Soulard | 2024-03-11 |   |   |
| MD-11598 | 1980-02-25 | F | HHD | Kirkwood | 2021-06-03 |   |   |
| MD-11743 | 1953-07-02 | F | ICHD | Florissant | 2017-08-31 |   |   |
| MD-11809 | 1977-04-09 | M | ICHD | Granite City | 2024-05-27 |   |   |

… (646 more rows in the original file)

**Sheet: Hospital MRNs**

| patient\_id | hospital | mrn | verified |
|---|---|---|---|
| MD-10003 | St. Bernadette Hospital | 75095535 | 2026-03-10 |
| MD-10084 | North Lindbergh Regional Hospital | NL-408535 | 2026-03-04 |
| MD-10147 | Forest Park Medical Center | FP3885138 | 2026-03-05 |
| MD-10167 | South Grand Hospital | 142362 | 2026-03-05 |
| MD-10185 | North Lindbergh Regional Hospital | NL-734232 | 2026-03-05 |
| MD-10218 | South Grand Hospital | 177139 | 2026-03-05 |
| MD-10245 | Forest Park Medical Center | FP4056008 | 2026-03-06 |
| MD-10255 | St. Bernadette Hospital | 26169161 | 2026-03-05 |
| MD-10345 | St. Bernadette Hospital | 45425785 | 2026-03-05 |
| MD-10373 | St. Bernadette Hospital | 68474032 | 2026-03-10 |
| MD-10398 | North Lindbergh Regional Hospital | NL-568948 | 2026-03-10 |
| MD-10418 | North Lindbergh Regional Hospital | NL-625025 | 2026-03-04 |
| MD-10468 | South Grand Hospital | 438982 | 2026-03-10 |
| MD-10493 | St. Bernadette Hospital | 44876033 | 2026-03-09 |
| MD-10535 | St. Bernadette Hospital | 59914226 | 2026-03-09 |
| MD-10850 | Forest Park Medical Center | FP4427523 | 2026-03-09 |
| MD-11124 | Forest Park Medical Center | FP2402331 | 2026-03-04 |
| MD-11442 | South Grand Hospital | 204472 | 2026-03-06 |
| MD-11466 | St. Bernadette Hospital | 53128582 | 2026-03-06 |
| MD-11518 | Forest Park Medical Center | FP2540841 | 2026-03-09 |
| MD-11518 | St. Bernadette Hospital | 54066481 | 2026-03-05 |
| MD-11572 | South Grand Hospital | 272127 | 2026-03-05 |
| MD-11598 | St. Bernadette Hospital | 40590250 | 2026-03-06 |
| MD-11743 | North Lindbergh Regional Hospital | NL-603849 | 2026-03-09 |
| MD-11743 | St. Bernadette Hospital | 64288376 | 2026-03-04 |
| MD-11875 | Forest Park Medical Center | FP2147291 | 2026-03-10 |
| MD-11875 | St. Bernadette Hospital | 34642136 | 2026-03-04 |
| MD-12044 | South Grand Hospital | 467928 | 2026-03-05 |
| MD-12198 | South Grand Hospital | 770545 | 2026-03-04 |
| MD-12646 | St. Bernadette Hospital | 75340770 | 2026-03-10 |
| MD-12696 | Forest Park Medical Center | FP1305219 | 2026-03-05 |
| MD-12713 | North Lindbergh Regional Hospital | NL-511301 | 2026-03-05 |
| MD-12952 | Forest Park Medical Center | FP2510463 | 2026-03-04 |
| MD-13033 | Forest Park Medical Center | FP3501318 | 2026-03-05 |
| MD-13118 | South Grand Hospital | 980601 | 2026-03-09 |
| MD-13176 | Forest Park Medical Center | FP1481085 | 2026-03-04 |
| MD-13668 | South Grand Hospital | 549176 | 2026-03-04 |
| MD-13928 | Forest Park Medical Center | FP1939948 | 2026-03-06 |
| MD-13928 | St. Bernadette Hospital | 66017508 | 2026-03-05 |
| MD-14024 | North Lindbergh Regional Hospital | NL-587626 | 2026-03-05 |
| MD-14179 | North Lindbergh Regional Hospital | NL-375492 | 2026-03-09 |
| MD-14179 | South Grand Hospital | 356497 | 2026-03-10 |
| MD-14227 | Forest Park Medical Center | FP1189283 | 2026-03-05 |
| MD-14341 | South Grand Hospital | 678242 | 2026-03-09 |
| MD-14419 | South Grand Hospital | 474509 | 2026-03-10 |
| MD-14430 | Forest Park Medical Center | FP3246724 | 2026-03-05 |
| MD-14465 | Forest Park Medical Center | FP3192217 | 2026-03-06 |
| MD-14468 | North Lindbergh Regional Hospital | NL-102183 | 2026-03-06 |
| MD-14703 | North Lindbergh Regional Hospital | NL-653610 | 2026-03-10 |
| MD-14767 | North Lindbergh Regional Hospital | NL-107056 | 2026-03-04 |
| MD-14781 | North Lindbergh Regional Hospital | NL-186910 | 2026-03-05 |
| MD-14946 | St. Bernadette Hospital | 44175465 | 2026-03-09 |
| MD-15039 | South Grand Hospital | 343679 | 2026-03-05 |
| MD-15039 | St. Bernadette Hospital | 62296559 | 2026-03-10 |
| MD-15121 | North Lindbergh Regional Hospital | NL-574576 | 2026-03-05 |
| MD-15151 | North Lindbergh Regional Hospital | NL-882530 | 2026-03-09 |
| MD-15320 | Forest Park Medical Center | FP4495183 | 2026-03-10 |
| MD-15330 | North Lindbergh Regional Hospital | NL-629660 | 2026-03-06 |
| MD-15340 | St. Bernadette Hospital | 53273483 | 2026-03-05 |

… (387 more rows in the original file)

## vascular\_access\_registry.csv

[Open the file](inputs/vascular_access_registry.csv) · CSV table, 78 KB

| access\_id | patient\_id | access\_type | side | site | placed | first\_used | cannulation | cannulation\_since | removed\_or\_abandoned | reason\_ended | last\_exit\_site\_care |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VA-41372 | MD-10003 | AVG | R | upper arm | 2021-03-04 | 2021-03-30 |   |   |   |   |   |
| VA-42185 | MD-10009 | Tunneled CVC | R | internal jugular | 2023-11-24 | 2023-11-25 |   |   | 2025-01-14 | Permanent access working | 2025-01-11 |
| VA-42413 | MD-10009 | AVF | L | upper arm basilic transposed | 2024-06-18 | 2024-09-29 | rope-ladder |   |   |   |   |
| VA-42707 | MD-10072 | Tunneled CVC | R | internal jugular | 2024-11-21 | 2024-11-22 |   |   |   |   | 2026-03-29 |
| VA-41978 | MD-10083 | AVF | R | forearm radiocephalic | 2023-03-14 | 2023-06-09 | rope-ladder |   |   |   |   |
| VA-41816 | MD-10084 | AVF | R | forearm radiocephalic | 2022-08-22 | 2022-12-30 | rope-ladder |   |   |   |   |
| VA-41870 | MD-10097 | AVF | R | upper arm basilic transposed | 2022-11-08 | 2023-01-27 | rope-ladder |   |   |   |   |
| VA-42071 | MD-10121 | AVF | R | upper arm brachiocephalic | 2023-07-13 | 2023-10-25 | rope-ladder |   | 2026-02-05 | Thrombosed, not salvageable |   |
| VA-43526 | MD-10121 | Tunneled CVC | L | internal jugular | 2026-02-05 | 2026-02-06 |   |   |   |   | 2026-03-30 |
| VA-41516 | MD-10146 | AVF | R | upper arm brachiocephalic | 2021-07-17 | 2021-09-21 | rope-ladder |   |   |   |   |
| VA-41930 | MD-10147 | AVG | L | upper arm | 2023-01-17 | 2023-02-07 |   |   |   |   |   |
| VA-42836 | MD-10155 | Tunneled CVC | R | femoral | 2024-11-27 | 2024-11-28 |   |   |   |   | 2025-04-19 |
| VA-42500 | MD-10167 | AVF | R | upper arm brachiocephalic | 2024-10-09 | 2025-02-12 | rope-ladder |   | 2025-05-15 | Thrombosed, not salvageable |   |
| VA-42824 | MD-10167 | Tunneled CVC | R | internal jugular | 2024-11-26 | 2024-11-27 |   |   | 2025-03-18 | Permanent access working | 2025-03-18 |
| VA-43004 | MD-10167 | AVF | L | forearm radiocephalic | 2025-03-24 | 2025-07-25 | rope-ladder |   | 2026-02-05 | Ligated - steal |   |
| VA-43076 | MD-10167 | Tunneled CVC | R | internal jugular | 2025-05-15 | 2025-05-16 |   |   | 2025-08-18 | Permanent access working | 2025-08-15 |
| VA-43523 | MD-10167 | Tunneled CVC | R | internal jugular | 2026-02-05 | 2026-02-06 |   |   |   |   | 2026-03-27 |
| VA-41879 | MD-10202 | AVF | L | upper arm basilic transposed | 2022-11-22 | 2023-02-23 | rope-ladder |   |   |   |   |
| VA-42563 | MD-10218 | Tunneled CVC | R | internal jugular | 2024-11-13 | 2024-11-14 |   |   |   |   | 2024-12-06 |
| VA-42749 | MD-10245 | Tunneled CVC | R | internal jugular | 2024-11-23 | 2024-11-24 |   |   |   |   | 2026-03-25 |
| VA-43499 | MD-10245 | AVF | L | upper arm brachiocephalic | 2026-01-25 |   |   |   |   |   |   |
| VA-42164 | MD-10248 | AVF | L | upper arm basilic transposed | 2023-10-23 | 2024-02-06 | buttonhole | 2024-09-01 |   |   |   |
| VA-42074 | MD-10255 | AVF | L | upper arm basilic transposed | 2023-07-18 | 2023-10-12 | rope-ladder |   |   |   |   |
| VA-42779 | MD-10290 | Tunneled CVC | R | femoral | 2024-11-24 | 2024-11-25 |   |   |   |   | 2026-03-29 |
| VA-41954 | MD-10292 | AVG | R | upper arm | 2023-02-09 | 2023-02-28 |   |   |   |   |   |
| VA-42539 | MD-10345 | Tunneled CVC | L | internal jugular | 2024-11-12 | 2024-11-13 |   |   | 2025-10-11 | Permanent access working | 2025-10-09 |
| VA-43253 | MD-10345 | AVG | R | forearm loop | 2025-09-05 | 2025-09-25 |   |   |   |   |   |
| VA-41273 | MD-10356 | AVF | L | upper arm brachiocephalic | 2020-11-19 | 2021-02-25 | rope-ladder |   |   |   |   |
| VA-41153 | MD-10373 | AVF | L | upper arm basilic transposed | 2020-05-09 | 2020-08-24 | rope-ladder |   |   |   |   |
| VA-41669 | MD-10398 | AVF | L | upper arm brachiocephalic | 2022-01-28 | 2022-03-29 | rope-ladder |   |   |   |   |
| VA-43136 | MD-10418 | Tunneled CVC | L | internal jugular | 2025-06-20 | 2025-06-21 |   |   |   |   | 2026-03-25 |
| VA-43400 | MD-10418 | AVF | L | forearm radiocephalic | 2025-11-29 |   |   |   |   |   |   |
| VA-41138 | MD-10468 | AVF | L | upper arm basilic transposed | 2020-04-19 | 2020-07-28 | rope-ladder |   |   |   |   |
| VA-43145 | MD-10493 | Non-tunneled CVC | R | femoral | 2025-06-23 | 2025-06-24 |   |   | 2025-07-16 | Replaced with tunneled | 2025-07-14 |
| VA-43184 | MD-10493 | Tunneled CVC | R | internal jugular | 2025-07-16 | 2025-07-16 |   |   | 2026-03-19 | Permanent access working | 2026-03-19 |
| VA-43382 | MD-10493 | AVF | R | upper arm basilic transposed | 2025-11-16 | 2026-02-24 | rope-ladder |   |   |   |   |
| VA-42656 | MD-10535 | Tunneled CVC | R | internal jugular | 2024-11-18 | 2024-11-19 |   |   | 2025-05-07 | Permanent access working | 2025-05-06 |
| VA-42965 | MD-10535 | AVF | R | upper arm basilic transposed | 2025-02-10 | 2025-04-22 | rope-ladder |   |   |   |   |
| VA-42344 | MD-10605 | AVF | L | upper arm brachiocephalic | 2024-04-20 | 2024-07-04 | rope-ladder |   |   |   |   |
| VA-42521 | MD-10655 | Tunneled CVC | L | internal jugular | 2024-11-11 | 2024-11-12 |   |   |   |   | 2026-03-23 |
| VA-41630 | MD-10662 | AVF | L | upper arm brachiocephalic | 2021-12-08 | 2022-02-25 | rope-ladder |   |   |   |   |
| VA-41579 | MD-10669 | AVG | L | upper arm | 2021-09-28 | 2021-10-28 |   |   | 2025-08-12 | Ligated - steal |   |
| VA-43238 | MD-10669 | Tunneled CVC | R | internal jugular | 2025-08-12 | 2025-08-13 |   |   |   |   | 2026-03-25 |
| VA-42188 | MD-10685 | Tunneled CVC | R | internal jugular | 2023-11-25 | 2023-11-26 |   |   | 2024-12-31 | Permanent access working | 2024-12-29 |
| VA-42425 | MD-10685 | AVF | L | forearm radiocephalic | 2024-06-27 | 2024-10-25 | rope-ladder |   |   |   |   |
| VA-43427 | MD-10694 | Non-tunneled CVC | R | internal jugular | 2025-12-11 | 2025-12-12 |   |   | 2025-12-18 | Replaced with tunneled | 2025-12-16 |
| VA-43442 | MD-10694 | Tunneled CVC | R | internal jugular | 2025-12-18 | 2025-12-18 |   |   |   |   | 2026-03-29 |
| VA-42578 | MD-10710 | Tunneled CVC | R | internal jugular | 2024-11-14 | 2024-11-15 |   |   | 2025-10-16 | Permanent access working | 2025-10-16 |
| VA-43067 | MD-10710 | AVF | L | upper arm basilic transposed | 2025-05-10 | 2025-09-12 | rope-ladder |   |   |   |   |
| VA-42725 | MD-10747 | Tunneled CVC | R | internal jugular | 2024-11-22 | 2024-11-23 |   |   | 2025-09-30 | Permanent access working | 2025-09-27 |
| VA-43061 | MD-10747 | AVF | L | upper arm basilic transposed | 2025-05-04 | 2025-08-30 | rope-ladder |   |   |   |   |
| VA-41081 | MD-10772 | AVF | R | upper arm brachiocephalic | 2020-01-29 | 2020-04-27 | rope-ladder |   |   |   |   |
| VA-41042 | MD-10850 | AVF | L | upper arm brachiocephalic | 2019-12-05 | 2020-02-13 | rope-ladder |   |   |   |   |
| VA-41036 | MD-10943 | AVF | R | upper arm brachiocephalic | 2019-12-01 | 2020-03-22 | rope-ladder |   |   |   |   |
| VA-41255 | MD-11087 | AVG | R | thigh | 2020-10-29 | 2020-11-22 |   |   | 2026-01-14 | Ligated - steal |   |
| VA-43493 | MD-11087 | Tunneled CVC | L | internal jugular | 2026-01-14 | 2026-01-15 |   |   |   |   | 2026-03-25 |
| VA-43358 | MD-11124 | Tunneled CVC | R | internal jugular | 2025-11-05 | 2025-11-06 |   |   |   |   | 2026-03-30 |
| VA-41729 | MD-11210 | AVF | R | forearm radiocephalic | 2022-04-26 | 2022-09-03 | rope-ladder |   |   |   |   |
| VA-42494 | MD-11314 | AVF | L | upper arm brachiocephalic | 2024-10-05 | 2025-01-24 | rope-ladder |   |   |   |   |

… (811 more rows in the original file)
