# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EN-31\_engineering\_note.docx

[Open the file](inputs/EN-31_engineering_note.docx) · Word document, 38 KB

#### Engineering note EN-31: vascular access model, questions and build window

From: Jin Hall, Lead Systems Engineer  
To: Andrea Hayes, Director of Clinical Informatics  
Cc: Hassan Reynolds  
Date: 8 May 2026  
Goes with: vad_model_v0.3 (.puml source and .png)

##### 1. Where we are

Draft v0.3 is our reading of the three sessions and of policy NUR-VA-210. It compiles and the team could start on it tomorrow. We are not confident that it is what the nurses said. Once a record is created in our framework its class cannot be changed. Any attribute can be changed, and any attribute can be given a history. A value can be stored or worked out when it is read; both are cheap.

##### 2. Questions

**Q1.** Draft v0.3 sorts lines into CentralLine (PICC, Port, Tunneled) and PeripheralLine (Midline), with isCentral fixed by the class. The pharmacy release check and the line-day count both read isCentral. May we go ahead on that basis?

**Q2.** Is "patent" a yes/no on the line? If not, what are the values, and what do they hang on?

**Q3.** "At least every 7 days": is that 168 hours from the time stamp? And the 2-day and 28-day ones?

**Q4.** There are about 41,000 rows with cap_change = Y since January 2023. May we copy the date of the latest one into lastConnectorChange for each open line at go-live?

**Q5.** When radiology exchanges a catheter over a wire, may we keep the row and edit the placement date and number of lumens?

**Q6.** Blood return has Y, N and NA. May we store it as true/false, with NA as false?

**Q7.** When a port needle is taken out, do we set the line to INACTIVE?

**Q8.** Line-days for Mary Day: for each day, count the rows where isCentral is true and status is ACTIVE. Correct?

**Q9.** May we store nextDressingDue on the line and update it whenever a nurse saves a visit?

**Q10.** When two tablets sync out of order, the last one to arrive wins today. Keep it? And does a struck entry get deleted?

**Q11.** Declotting drug: a counter on the line that stops at 2. Correct?

**Q12.** GAUZE+TEG is on the dressing list. Is the interval 7 days or 2?

**Q13.** An order is linked to the line. Is that close enough?

**Q14.** Copy-forward got the most votes. It fills every field from the last visit and the nurse corrects what changed. Any objection to having it in June?

##### 3. The June build

Tables freeze on Friday 12 June 2026. We have 34 points of capacity before then, for everything on this list. The next structural window is October. Items marked "any month" do not touch the tables and can go out in a monthly patch, in which case they use no June capacity. Monthly patches carry up to 8 points each, starting in July. Estimates assume the item is done as described here; tell us if the description is wrong.

| **Item** | **What it is**                                                                                    | **Points** | **Needs** | **Window**      |
|----------|---------------------------------------------------------------------------------------------------|------------|-----------|-----------------|
| A        | Lumen as its own record under the line                                                            | 8          |           | June or October |
| B        | Port access as its own record (needle in, needle out)                                             | 5          | A         | June or October |
| C        | Tip position and external length kept as dated history, with a reference length                   | 5          |           | June or October |
| D        | Assessment results that can say "not assessed"                                                    | 3          |           | June or October |
| E        | Event time kept apart from arrival time; struck entries kept and ignored                          | 5          |           | June or October |
| F        | Link between an exchanged catheter and the one it replaced                                        | 2          |           | June or October |
| G        | Interval table with per-patient order overrides. Without it, policy numbers are constants in code | 5          |           | June or October |
| H        | Connector and disinfecting cap as separate items                                                  | 2          | A         | June or October |
| I        | Occlusion episode, with declotting doses counted against it                                       | 4          | A, D      | June or October |
| J        | Order linked to a lumen                                                                           | 3          | A         | June or October |
| K        | Line-day report                                                                                   | 3          |           | Any month       |
| L        | Copy-forward of the last visit                                                                    | 3          |           | Any month       |
| M        | Supply list that fills itself from tasks due                                                      | 6          |           | Any month       |
| N        | Photo of the site                                                                                 | 5          |           | June or October |
| O        | Text reminder to the family                                                                       | 4          |           | Any month       |

##### 4. Checking

We will load the twelve cases in extract CX-0511 and compare what the build says with what you say it should say, as at 12:00 on Monday 11 May 2026, plus line-days for April 2026. The layout is in expected_results_template.xlsx. Use your own names for the states; we will take them from the model. Where the June build cannot be expected to give the right answer, say so on the row, so that nobody files a bug.

## NUR-VA-210\_Vascular\_Access\_Device\_Care\_Rev6.pdf

[Open the file](inputs/NUR-VA-210_Vascular_Access_Device_Care_Rev6.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
NUR-VA-210 Rev. 6   Effective 1 September 2025
Page 1
Alemany Home Infusion   Nursing Policy and Procedure
Vascular Access Device Care in the Home
Policy number
NUR-VA-210
Revision
6 (replaces Rev. 5, 12 February 2024)
Owner
Deborah Papadakis, RN, Director of Nursing
Reviewed with
Mary Day, RN, Infection Prevention and Quality; Aaron Garrett, PharmD, Pharmacist in
Charge
Applies to
All registered nurses who care for vascular access devices on City, Peninsula and
Peds/Onc teams
1. Purpose
1.1   To keep vascular access devices working and free of infection in patients who receive infusion
therapy at home, and to see that the next nurse can tell what has been done.
2. Scope and authority
2.1   Covers PICCs, midlines, tunneled catheters, implanted ports and short peripheral catheters.
Dialysis catheters are not used or flushed by our nurses without a nephrology order.
Subcutaneous infusion sets are covered in NUR-SC-115.
2.2   Administration sets and filters are covered in NUR-IV-140 and on the family care sheet.
2.3   Where this policy is silent, nurses follow the current Infusion Therapy Standards of Practice
(Infusion Nurses Society). The Director of Nursing decides any question of interpretation.
3. General care
3.1   Hand hygiene, non-touch technique and a 10 mL or larger syringe barrel for assessing any device.
3.2   Scrub the needleless connector for 5 to 15 seconds with alcohol or chlorhexidine and let it dry
before each entry. A fresh disinfecting cap is placed on every connector after each use.
3.3   Families may flush, connect and disconnect after return demonstration. Dressings, needleless
connectors and port needles are changed by a nurse.
4. Site care and dressings
4.1   Look at and palpate the site at every visit through the intact dressing.
4.2   Change the dressing at the interval in Table 1.
4.3   Change the dressing at once, whatever the date, if it is damp, loosened or soiled, or if drainage,
redness or tenderness needs a closer look.
4.4   Clean with chlorhexidine in alcohol. Use povidone-iodine if the patient is sensitive to chlorhexidine.
4.5   A chlorhexidine-impregnated disc may be used under a transparent dressing for central devices in
patients over 2 months of age. It is changed with the dressing.
5. Needleless connectors
5.1   Every lumen in place has a needleless connector, whether or not the lumen is in use. Change at
the interval in Table 1.

--- page 2 of 4 ---
NUR-VA-210 Rev. 6   Effective 1 September 2025
Page 2
Alemany Home Infusion   Nursing Policy and Procedure
5.2   Also change a connector whenever it is removed for any reason, when blood or residue can be
seen in it, before drawing a blood culture, and when contamination is suspected.
Table 1. Intervals
What
Interval
Starts from
Transparent dressing
At least every 7 days
Date last changed
Gauze dressing
At least every 2 days
Date last changed
Needleless connector
At least every 7 days
Date last changed, each connector
Port needle, while accessed
At least every 7 days
Date inserted
Port, not accessed: flush and lock
Every 28 days
Date last flushed and locked, or
date needle removed
External length, PICC and midline
Each dressing change
-
Arm circumference, PICC and midline
At placement or start of service,
then if there is swelling or pain
-
6. Flushing, locking and assessing the lumen
6.1   At every nurse visit, flush each lumen and check for blood return, unless a continuous infusion is
running that may not be interrupted. Record what was found for each lumen.
6.2   Flush with at least 10 mL of preservative-free sodium chloride 0.9%, pulsatile, before and after
each infusion and 20 mL after blood.
6.3   Lock with heparin 10 units/mL, 3 mL. Accessed ports at de-access and unaccessed ports: heparin
100 units/mL, 5 mL. Valved catheters are locked with sodium chloride only.
6.4   Confirm that the lumen is patent before each dose or bag of a vesicant.
7. Implanted ports
7.1   Access with a non-coring needle of the shortest length that reaches the back of the port. Confirm
placement before use.
7.2   An accessed port has a dressing over the needle. Table 1 applies.
7.3   When therapy stops for more than 7 days, flush, lock and remove the needle.
8. Catheter measurements
8.1   Measure the external length from the skin to the start of the hub, in centimetres to the nearest half.
8.2   Compare the external length with the length recorded at placement. A change of more than 2 cm
is reported to the provider the same day.
8.3   Never advance a catheter that has come out.
8.4   An increase in arm circumference of 3 cm or more with swelling or pain is reported to the provider
the same day.

--- page 3 of 4 ---
NUR-VA-210 Rev. 6   Effective 1 September 2025
Page 3
Alemany Home Infusion   Nursing Policy and Procedure
9. Lumen that will not flush or give blood
9.1   Rule out outside causes first: clamps, kinks, position, the connector, a tight dressing or suture.
9.2   With a provider order, give alteplase 2 mg in 2 mL into the affected lumen. Check at 30 minutes
and at 120 minutes. It may be repeated once. If there is no result after the second dose, call the
provider.
9.3   Do not force a flush. Do not leave an occluded lumen untreated because another lumen works.
10. Provider orders
10.1   A provider order for one patient that calls for care more often than Table 1 replaces the interval in
Table 1 for that patient from the date of the order.
10.2   An order that calls for care less often than Table 1 does not take effect until the Director of
Nursing has approved it in writing. Until then Table 1 applies.
11. Therapy and the device
11.1   Therapies marked C on the pharmacy therapy list need central venous access. The pharmacist
and the nurse each confirm this before the first dose.
11.2   Parenteral nutrition is given through a lumen used for nothing else.
12. Care given elsewhere
12.1   When a hospital, clinic or imaging centre changes a dressing, connector or needle, record who
did it and the date, if known.
12.2   If the date of the last dressing, connector or needle change cannot be established, that care is
due at once.
12.3   Time in hospital does not extend any interval in Table 1.
13. Removal and exchange
13.1   Midlines and PICCs may be removed by a trained nurse on a provider order. Record length and
condition of the tip. Tunneled catheters and ports are removed at a facility.
13.2   After an exchange at a facility, obtain the placement report for the catheter now in place,
including the tip position.
14. Documentation
14.1   Chart on the day of care. Record the time the care was given, not the time of charting.
14.2   An entry made in error is struck with a reason, time and initials. It stays readable.

--- page 4 of 4 ---
NUR-VA-210 Rev. 6   Effective 1 September 2025
Page 4
Alemany Home Infusion   Nursing Policy and Procedure
15. Infection surveillance
15.1   The bloodstream infection rate is infections per 1,000 central line-days, by calendar month.
Central line-days follow the definitions and counting conventions of the National Healthcare
Safety Network (NHSN), with these three house rules for patients at home.
15.2   House rule A. The count is taken at the close of each day (23:59) for patients who are on service
and not in hospital at that time.
15.3   House rule B. A line counts from the start of service, not from placement.
15.4   House rule C. An implanted port counts whether or not it is accessed.
References
Infusion Nurses Society. Infusion Therapy Standards of Practice, 9th edition. 2024.
Centers for Disease Control and Prevention. NHSN Patient Safety Component Manual, Chapter 4, Bloodstream
Infection Event.
NUR-IV-140 Administration Sets and Filters. NUR-SC-115 Subcutaneous Infusion.
Rev.
Date
Change
6
1 Sep 2025
Port flush interval set at 28 days. House rule C added. Section 12 rewritten.
5
12 Feb 2024
Connector interval aligned to dressing change.
4
9 Jan 2022
Alteplase second dose added.
Approved: D. Papadakis, RN, 22 August 2025
```

## case\_extract\_CX-0511.xlsx

[Open the file](inputs/case_extract_CX-0511.xlsx) · Excel workbook, 20 KB

**Sheet: About**

| Case extract CX-0511 for the vascular access model |   |
|---|---|
| Run by Hassan Reynolds, Monday 11 May 2026, 12:00. De-identified: names, MRNs and addresses removed, dates kept. |   |
| Cases | Twelve patients picked by the field nurses on 29 April because the current screen gets them wrong or makes them type around it, plus one or two plain ones. |
| Lines | Placement details from the referral packet. "Out" is the date the line was recorded as removed by us. |
| Orders | All pharmacy (RX) and nursing (NS) orders for these patients that are active, plus recently completed. Status as at 12:00 on 11 May. |
| Visit\_log | One row per visit per line from the current charting table, in the order the server received them. C10 starts 31 March; earlier rows are archived. |
| Visit\_log columns |   |
| charted\_by | LB Latoya Barnes (Peninsula), GH Gabriel Hanson (City), KP Kelly Padilla (Peds/Onc) |
| event\_at / entered\_at | When the visit happened / when the row reached the server. Pacific time. |
| blood\_return, flush\_ok | Y, N or NA. One value for the whole line. |
| ext\_cm, arm\_cm | External length of catheter and mid-upper-arm circumference, in centimetres. |
| note | Free text exactly as typed. |

**Sheet: Cases**

| case | start\_of\_service | team | status | time in hospital | summary |
|---|---|---|---|---|---|
| C01 | 2026-04-07 | Peninsula | On service |   | Osteomyelitis L foot, home IV antibiotic |
| C02 | 2026-03-17 | City | On service |   | Endocarditis, home IV antibiotic |
| C03 | 2026-02-24 | Peninsula | On service |   | Lymphoma, infusional chemo by ambulatory pump between clinic cycles |
| C04 | 2026-03-25 | Peds/Onc | On service |   | Short bowel, age 19, home parenteral nutrition nightly |
| C05 | 2026-04-03 | City | On service |   | Enterocutaneous fistula with abdominal abscess |
| C06 | 2026-04-09 | Peninsula | On service |   | Crohn disease, home parenteral nutrition nightly |
| C07 | 2026-03-12 | Peds/Onc | On service |   | Neuroblastoma, age 11, chemo at clinic, home hydration |
| C08 | 2026-03-12 | Peninsula | On service |   | High-output ileostomy, home parenteral nutrition nightly |
| C09 | 2026-04-10 | City | On service |   | Septic knee; port from earlier cancer care |
| C10 | 2026-02-03 | City | On service | In hospital 4/18/2026 19:40 to 4/23/2026 11:00; in hospital 5/8/2026 14:15 to 5/10/2026 12:00 | Advanced heart failure, continuous milrinone |
| C11 | 2026-04-16 | Peninsula | On service |   | Cellulitis, home IV antibiotic |
| C12 | 2026-04-20 | City | On service |   | ESBL pyelonephritis, home IV antibiotic |

**Sheet: Lines**

| line\_ref | case | line\_type (pick list) | lumens | placed | placed\_at | vein / site | tip at placement | ext\_cm at placement | out |
|---|---|---|---|---|---|---|---|---|---|
| LN-4471 | C01 | PICC SL | 1 | 2026-04-06 | Sutro Heights Medical Center | L basilic | Cavoatrial junction (ECG) | 1 |   |
| LN-4398 | C02 | PICC DL | 2 | 2026-03-16 | Sutro Heights Medical Center | R basilic | Lower SVC (CXR) | 2 |   |
| LN-4312 | C03 | PICC DL | 2 | 2026-02-23 | Mission Creek Imaging | R brachial | Cavoatrial junction (fluoro) | 0 |   |
| LN-4420 | C04 | PICC SL | 1 | 2026-03-24 | Mission Creek Imaging | L basilic | Cavoatrial junction (fluoro) | 1 |   |
| LN-4459 | C05 | PICC DL | 2 | 2026-04-02 | Sutro Heights Medical Center | R basilic | Lower SVC (CXR) | 2 |   |
| LN-4477 | C06 | PICC SL | 1 | 2026-04-08 | Sutro Heights Medical Center | L brachial | Cavoatrial junction (ECG) | 0 |   |
| LN-4377 | C07 | DBL PORT | 2 | 2026-01-20 | Sutro Heights Medical Center | L chest | Cavoatrial junction (fluoro) |   |   |
| LN-4379 | C08 | PICC DL | 2 | 2026-03-11 | Mission Creek Imaging | R basilic | Cavoatrial junction (fluoro) | 0.5 |   |
| LN-4480 | C09 | PICC SL | 1 | 2026-04-09 | Sutro Heights Medical Center | L basilic | Lower SVC (CXR) | 1 | 2026-05-05 |
| LN-4481 | C09 | PORT | 1 | 2023-06-14 | Not in referral | R chest | SVC, per 2023 op note |   |   |
| LN-4266 | C10 | HICKMAN | 2 | 2026-01-29 | Sutro Heights Medical Center | R IJ, exit R chest | Cavoatrial junction (fluoro) |   |   |
| LN-4498 | C11 | MIDLINE | 1 | 2026-04-15 | Sutro Heights Medical Center | R basilic | Axillary vein, below shoulder | 0 |   |
| LN-4507 | C12 | PICC SL | 1 | 2026-04-18 | Sutro Heights Medical Center | R basilic | Cavoatrial junction (ECG) | 1.5 |   |

**Sheet: Orders**

| order\_no | case | therapy\_code | order | ordered through | start | status 5/11 12:00 | remark | DON approval |
|---|---|---|---|---|---|---|---|---|
| RX-20817 | C01 | CTX2 | Ceftriaxone 2 g IV daily | PICC | 2026-04-07 | Active |   |   |
| RX-20655 | C02 | DAP | Daptomycin 500 mg IV daily | PICC, red | 2026-03-17 | Active |   |   |
| RX-20960 | C03 | DOXCI | Doxorubicin 96-hour continuous infusion by ambulatory pump, start 18:00 11 May | PICC, red | 2026-05-11 | Active |   |   |
| RX-20961 | C03 | NS1 | Sodium chloride 0.9% 1 L IV daily x 5 days | PICC, purple | 2026-05-11 | Active |   |   |
| RX-20702 | C04 | PNC | PN 3-in-1 central formula, 2 L over 12 h nightly | PICC | 2026-03-25 | Active |   |   |
| RX-20790 | C05 | CFZ | Cefazolin 2 g IV every 8 h | PICC, red | 2026-04-03 | Active |   |   |
| RX-20791 | C05 | PNC | PN 3-in-1 central formula, 1.8 L over 12 h nightly | PICC, purple | 2026-05-11 | Active | Auto-renewed 5/8/2026 from order of 4/3/2026 |   |
| RX-20826 | C06 | PNC | PN 3-in-1 central formula, 2.2 L over 12 h nightly | PICC | 2026-04-09 | Active |   |   |
| RX-20948 | C07 | NS1 | Sodium chloride 0.9% 1 L IV daily | Port, medial | 2026-05-06 | Active |   |   |
| RX-20640 | C08 | PNC | PN 3-in-1 central formula, 2.4 L over 12 h nightly | PICC | 2026-03-12 | Active | Continued 5/8/2026 after exchange |   |
| RX-20833 | C09 | CTX2 | Ceftriaxone 2 g IV daily | PICC | 2026-04-10 | Completed 5/5/2026 |   |   |
| NS-1177 | C09 | - | Nursing order: flush port every 12 weeks (oncology office, 4/10/2026) | Port | 2026-04-10 | Received |   | none on file |
| RX-20511 | C10 | MIL | Milrinone continuous infusion, weight-based | Hickman, red | 2026-02-03 | Active | Resumed 5/10/2026 |   |
| RX-20861 | C11 | CTX2 | Ceftriaxone 2 g IV daily | Midline | 2026-04-16 | Active |   |   |
| NS-1192 | C11 | - | Nursing order: change dressing every 3 days, silicone film (provider office, 4/28/2026) | Midline | 2026-04-28 | Received |   |   |
| RX-20889 | C12 | ERT | Ertapenem 1 g IV daily | PICC | 2026-04-20 | Active |   |   |

**Sheet: Visit\_log**

| entry\_id | case | event\_at | entered\_at | charted\_by | visit | line\_type | drsg\_changed | drsg\_type | cap\_change | blood\_return | flush\_ok | ext\_cm | arm\_cm | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 88120 | C03 | 2026-02-24 09:15 | 2026-02-24 10:04 | LB | SOC | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | SOC. Both lumens brisk. Drsg, caps x2. |
| 88125 | C03 | 2026-03-03 09:20 | 2026-03-03 09:45 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both good. Drsg, caps x2. |
| 88130 | C03 | 2026-03-10 09:10 | 2026-03-10 09:42 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both flush. Red slow to give blood but did. Drsg, caps x2. |
| 88132 | C03 | 2026-03-12 08:40 | 2026-03-12 09:19 | LB | PRN | PICC DL | N |   | Y | Y | Y | 0 | 27 | PRN for red. Red flushes, no return. Cathflo 2 mg red, 2 h, nothing. 2nd Cathflo 2 mg red, 2 h, brisk return. New cap red. Purple fine. |
| 88137 | C08 | 2026-03-12 10:40 | 2026-03-12 11:30 | LB | SOC | PICC DL | Y | TEGADERM | Y | Y | Y | 0.5 | 28 | SOC. Both brisk. Drsg, caps x2. |
| 88142 | C07 | 2026-03-12 12:00 | 2026-03-12 12:39 | KP | SOC | DBL PORT | Y | GAUZE+TEG | Y | Y | Y |   |   | SOC. Accessed both sides 20g 3/4. 2x2 under wings both, sites visible, Tegaderm. Brisk x2. New caps x2. |
| 88144 | C03 | 2026-03-17 09:20 | 2026-03-17 10:06 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both brisk. Drsg, caps x2. |
| 88149 | C02 | 2026-03-17 13:10 | 2026-03-17 13:34 | GH | SOC | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 31 | SOC. Tegaderm, claves x2, caps. Both lumens brisk. |
| 88154 | C08 | 2026-03-19 10:30 | 2026-03-19 10:56 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0.5 | 28 | Both brisk. Drsg, caps x2. |
| 88156 | C07 | 2026-03-19 12:10 | 2026-03-19 12:56 | KP | Routine | DBL PORT | Y | GAUZE+TEG | Y | Y | Y |   |   | Needles changed both sides. Same drsg. Brisk x2. New caps x2. |
| 88161 | C03 | 2026-03-24 09:05 | 2026-03-24 09:27 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both brisk. Drsg, caps x2. |
| 88166 | C02 | 2026-03-24 13:00 | 2026-03-24 13:31 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 31 | Drsg, claves x2, caps. Both good. |
| 88168 | C04 | 2026-03-25 15:00 | 2026-03-25 15:47 | KP | SOC | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 27 | SOC. TPN teaching #1. Brisk return. Tegaderm, cap. |
| 88173 | C08 | 2026-03-26 10:45 | 2026-03-26 11:18 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0.5 | 28 | Both brisk. Drsg, caps x2. |
| 88178 | C07 | 2026-03-26 12:00 | 2026-03-26 12:22 | KP | Routine | DBL PORT | Y | GAUZE+TEG | Y | Y | Y |   |   | Needles changed both sides. Brisk x2. New caps x2. |
| 88180 | C10 | 2026-03-31 08:30 | 2026-03-31 09:01 | GH | Routine | HICKMAN | Y | TEGADERM | Y | Y | Y |   |   | Milrinone running on red, N/A there. White brisk. Drsg, claves both at bag change, caps. |
| 88185 | C03 | 2026-03-31 09:30 | 2026-03-31 09:59 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both brisk. Drsg, caps x2. Chemo cycle 2 finished at clinic. |
| 88190 | C02 | 2026-03-31 12:40 | 2026-03-31 13:18 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 31 | Drsg, claves x2, caps.  Pt out of saline, reordered. |
| 88192 | C04 | 2026-04-01 15:10 | 2026-04-01 15:33 | KP | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 27 | Doing own hookups well. Brisk return. Cap. |
| 88197 | C08 | 2026-04-02 10:30 | 2026-04-02 11:10 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0.5 | 28 | Both brisk. Drsg, caps x2. |
| 88202 | C07 | 2026-04-02 12:15 | 2026-04-02 12:44 | KP | Routine | DBL PORT | Y | GAUZE+TEG | Y | Y | Y |   |   | Needles changed both sides. Brisk x2. New caps x2. |
| 88204 | C05 | 2026-04-03 11:00 | 2026-04-03 11:34 | GH | SOC | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 30 | SOC. Drsg, claves x2, caps. Both brisk. |
| 88209 | C10 | 2026-04-07 08:35 | 2026-04-07 09:13 | GH | Routine | HICKMAN | Y | TEGADERM | Y | Y | Y |   |   | Red N/A, running. White brisk. Drsg, claves x2, caps. |
| 88214 | C03 | 2026-04-07 09:15 | 2026-04-07 09:51 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both brisk. Drsg, caps x2. |
| 88216 | C01 | 2026-04-07 10:20 | 2026-04-07 10:40 | LB | SOC | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 29 | SOC visit. Teach done w daughter. Tegaderm, biopatch. Cap changed. |
| 88221 | C05 | 2026-04-07 11:10 | 2026-04-07 11:51 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 30 | Moved to Tues schedule. Drsg, claves x2, caps. Both brisk. |
| 88226 | C02 | 2026-04-07 13:15 | 2026-04-07 14:00 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 31 | Drsg, claves x2, caps. Both lumens brisk. |
| 88228 | C04 | 2026-04-08 15:00 | 2026-04-08 15:30 | KP | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 1.5 | 27 | Ext 1.5. Brisk return. Cap. |
| 88233 | C08 | 2026-04-09 10:30 | 2026-04-09 11:17 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0.5 | 28 | Both brisk. Drsg, caps x2. |
| 88238 | C07 | 2026-04-09 11:50 | 2026-04-09 12:26 | KP | Routine | PORT DEACC | N |   | N | Y | Y |   |   | Cycle done. Deaccessed both. Flushed + locked medial and lateral, brisk x2. Bandaids. Pt on break from chemo. |
| 88240 | C06 | 2026-04-09 14:00 | 2026-04-09 14:21 | LB | SOC | PICC SL | Y | TEGADERM | Y | Y | Y | 0 | 33 | SOC. Brisk return. Drsg, cap. |
| 88245 | C09 | 2026-04-10 09:30 | 2026-04-10 09:57 | GH | SOC | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 32 | SOC. PICC: drsg, clave, cap. Brisk. Port R chest not accessed, onc clinic flushed it 4/3 per referral. |
| 88250 | C10 | 2026-04-14 08:30 | 2026-04-14 09:15 | GH | Routine | HICKMAN | Y | TEGADERM | Y | Y | Y |   |   | Red N/A, running. White brisk. Drsg, claves x2, caps. Wt up 2 kg, called HF clinic. |
| 88252 | C03 | 2026-04-14 09:15 | 2026-04-14 09:58 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both brisk. Drsg, caps x2. Wt 61.2 |
| 88257 | C01 | 2026-04-14 10:05 | 2026-04-14 10:32 | LB | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 29 | Brisk return, flushes easy. Cap changed w drsg. |
| 88262 | C05 | 2026-04-14 11:05 | 2026-04-14 11:53 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 8 | 30 | Pt snagged tubing on door Sun. 8 cm out, was 2. Both lumens brisk. Redressed, claves x2, caps. Called provider, TPN held tonight, CXR ordered. |
| 88264 | C02 | 2026-04-14 13:05 | 2026-04-14 13:26 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 31 | Drsg, claves x2, caps. Dog in house, pls call ahead. |
| 88269 | C04 | 2026-04-15 14:45 | 2026-04-15 15:22 | KP | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 2 | 27 | Ext 2. Site clean. Brisk return. Cap. Labs drawn. |
| 88274 | C05 | 2026-04-16 09:00 | 2026-04-16 09:24 | GH | Phone | PICC DL | N |   | N | NA | NA |   |   | Phone. CXR 4/15 Mission Creek Imaging: tip R axillary vein. Provider order read back: leave in, cefazolin ok through it, no TPN. Do not push back in. |
| 88276 | C08 | 2026-04-16 10:35 | 2026-04-16 10:58 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0.5 | 28 | Both brisk. Drsg, caps x2. Wt stable. |
| 88281 | C11 | 2026-04-16 13:30 | 2026-04-16 14:19 | LB | SOC | MIDLINE | Y | TEGADERM | Y | Y | Y | 0 | 30 | SOC. Brisk return. Drsg, cap. |
| 88286 | C06 | 2026-04-16 14:10 | 2026-04-16 14:38 | LB | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 0 | 33 | Brisk return. Drsg, cap. |
| 88288 | C09 | 2026-04-17 09:40 | 2026-04-17 10:14 | GH | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 32 | PICC: drsg, clave, cap. Brisk. |
| 88293 | C12 | 2026-04-20 16:00 | 2026-04-20 16:36 | GH | SOC | PICC SL | Y | TEGADERM | Y | Y | Y | 1.5 | 34 | SOC. Brisk return. Drsg, clave, cap. |
| 88298 | C06 | 2026-04-20 17:30 | 2026-04-20 18:05 | LB | PRN | PICC SL | Y | TEGADERM | Y | Y | Y | 3 | 33 | PRN, drsg peeled in shower and line slid. 3 cm out, was 0. Redressed, cap. Told pt no TPN tonight. Provider called. |
| 88300 | C03 | 2026-04-21 09:10 | 2026-04-21 10:00 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both brisk. Drsg, caps x2. |
| 88305 | C05 | 2026-04-21 11:15 | 2026-04-21 11:46 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 8 | 30 | 8 out, no change. Drsg, claves x2, caps. Both brisk. |
| 88310 | C01 | 2026-04-21 11:30 | 2026-04-21 12:04 | LB | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 29 | No c/o. Site clean. Cap changed. |
| 88312 | C02 | 2026-04-21 14:20 | 2026-04-21 14:48 | GH | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 2 | 31 | Drsg, claves x2, caps. Purple a little stiff, return ok. |
| 88317 | C06 | 2026-04-21 16:45 | 2026-04-21 17:27 | LB | Phone | PICC SL | N |   | N | NA | NA |   |   | Phone. CXR today Mission Creek Imaging: tip lower SVC. Provider: ok for TPN and everything else, 3 cm is the new reference. |
| 88322 | C04 | 2026-04-22 15:05 | 2026-04-22 15:49 | KP | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 3 | 27 | Ext 3, was 2. Securement changed. Brisk return. Cap. |
| 88324 | C08 | 2026-04-23 10:30 | 2026-04-23 11:00 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0.5 | 28 | Purple stiff, return ok. Drsg, caps x2. |
| 88329 | C11 | 2026-04-23 13:20 | 2026-04-23 13:45 | LB | Routine | MIDLINE | Y | TEGADERM | Y | Y | Y | 0 | 30 | Brisk return. Drsg, cap. Skin red under edges. |
| 88334 | C06 | 2026-04-23 14:00 | 2026-04-23 14:49 | LB | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 3 | 33 | 3 out. Brisk return. Drsg, cap. |
| 88336 | C10 | 2026-04-23 15:00 | 2026-04-23 15:21 | GH | Resume | HICKMAN | Y | TEGADERM | Y | Y | Y |   |   | Home from hosp 11 am. Checked both during bag change, red brisk, white brisk. Drsg, claves x2, caps. |
| 88341 | C09 | 2026-04-24 09:35 | 2026-04-24 10:16 | GH | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 1 | 32 | PICC: drsg, clave, cap. Brisk. Port site looks fine. |
| 88346 | C12 | 2026-04-27 16:10 | 2026-04-27 16:53 | GH | Routine | PICC SL | Y | TEGADERM | Y | Y | Y | 1.5 | 34 | Brisk return. Drsg, clave, cap. |
| 88348 | C10 | 2026-04-28 08:30 | 2026-04-28 08:58 | GH | Routine | HICKMAN | Y | TEGADERM | Y | Y | Y |   |   | Red N/A, running. White brisk. Drsg, claves x2, caps. |
| 88353 | C03 | 2026-04-28 09:25 | 2026-04-28 09:51 | LB | Routine | PICC DL | Y | TEGADERM | Y | Y | Y | 0 | 27 | Both brisk. Drsg, caps x2. |

… (28 more rows in the original file)

## expected\_results\_template.xlsx

[Open the file](inputs/expected_results_template.xlsx) · Excel workbook, 6 KB

**Sheet: Read me**

- Expected results for the vascular access model
- Hassan Reynolds, 8 May 2026. Goes with EN-31 section 4.
- As at 12:00 on Monday 11 May 2026. Line-days are for the calendar month of April 2026.
- One row per lumen that the patient has at that moment. Add rows as needed.
- Dates as m/d/yyyy. If something was due before 11 May give the date it was due. If it is due at once and no date applies write NOW. If it does not apply to this line write NONE.
- "May it run" is about this order through this lumen at that moment: YES, or STOP AND CALL, with the reason.
- Line-days: once per patient.

**Sheet: Expected**

| case | line\_ref | device | device state | lumen | lumen state | declot doses left in this episode | dressing due | connector due | port needle due | unaccessed port flush due | order on this lumen | may it run? | reason | April line-days (patient) | June build will get this right? (if no, which column) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C04 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C05 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C08 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C09 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C10 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C11 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C12 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## line\_type\_pick\_list.csv

[Open the file](inputs/line_type_pick_list.csv) · CSV table, 1 KB

| code | label\_on\_tablet | line\_records\_since\_2023 | last\_used |
|---|---|---|---|
| PICC SL | PICC single | 612 | 2026-05-11 |
| PICC DL | PICC double | 538 | 2026-05-11 |
| PICC TL | PICC triple | 41 | 2026-04-02 |
| PICC GROSH SL | Groshong PICC single | 37 | 2026-03-19 |
| PICC POWER | Power PICC | 204 | 2026-05-07 |
| PICC-REPLACED | PICC replaced | 58 | 2026-05-08 |
| MIDLINE | Midline | 331 | 2026-05-09 |
| MIDLINE-EX PICC | Midline, ex PICC | 17 | 2026-02-26 |
| PORT | Port | 290 | 2026-05-01 |
| PORT ACC | Port accessed | 644 | 2026-05-06 |
| PORT DEACC | Port deaccessed | 583 | 2026-04-30 |
| DBL PORT | Double port | 22 | 2026-04-02 |
| MEDIPORT | Mediport | 71 | 2025-11-14 |
| TIVAD | TIVAD | 9 | 2024-08-30 |
| HICKMAN | Hickman | 88 | 2026-05-10 |
| BROVIAC | Broviac | 46 | 2026-04-28 |
| GROSHONG | Groshong | 19 | 2025-12-09 |
| HOHN | Hohn | 6 | 2024-03-12 |
| PERMCATH | Permcath | 11 | 2025-10-21 |
| CVC NOS | Central line, other | 63 | 2026-04-17 |
| PIV | Peripheral IV | 127 | 2026-05-09 |
| EXT DWELL | Extended dwell | 34 | 2026-04-24 |
| SUBQ | Subcut | 96 | 2026-05-10 |
| CLOTTED | Clotted | 28 | 2026-03-31 |
| LINE OUT | Line removed | 702 | 2026-05-09 |
| OTHER | Other, see note | 149 | 2026-05-06 |

## pharmacy\_therapy\_list.csv

[Open the file](inputs/pharmacy_therapy_list.csv) · CSV table, 1 KB

| code | therapy | how\_given | access (C central, A any) | vesicant (V) | mOsm\_per\_L | remark |
|---|---|---|---|---|---|---|
| CFZ | Cefazolin | IV intermittent | A |   |   |   |
| CTX2 | Ceftriaxone | IV intermittent | A |   |   |   |
| CFP | Cefepime | IV intermittent | A |   |   |   |
| ERT | Ertapenem | IV intermittent | A |   |   | Saline only, no dextrose |
| MER | Meropenem | IV intermittent | A |   |   | Short stability, mix at home |
| DAP | Daptomycin | IV intermittent | A |   |   | Not with dextrose |
| PTZ | Piperacillin-tazobactam | IV intermittent or continuous | A |   |   |   |
| GCV | Ganciclovir | IV intermittent | C | V |   | Hazardous drug handling |
| PNC | Parenteral nutrition, central formula | IV cyclic | C |   | 1310 | Own lumen. 1.2 micron filter |
| PNP | Parenteral nutrition, peripheral formula | IV cyclic | A |   | 790 | Short term only |
| MIL | Milrinone | IV continuous | C |   |   | Do not interrupt. Backup pump in home |
| DOB | Dobutamine | IV continuous | C | V |   | Do not interrupt. Backup pump in home |
| DOXCI | Doxorubicin, infusional | IV continuous, 96 h | C | V |   | Hazardous drug handling. Spill kit |
| VCRCI | Vincristine, infusional | IV continuous, 96 h | C | V |   | Hazardous drug handling. Spill kit |
| FU46 | Fluorouracil | IV continuous, 46 h | C |   |   | Hazardous drug handling. Spill kit |
| NS1 | Sodium chloride 0.9% | IV intermittent | A |   | 308 |   |
| LR1 | Lactated Ringer | IV intermittent | A |   | 273 |   |
| IGIV | Immune globulin IV 10% | IV intermittent | A |   |   | Own tubing |
| DFO | Deferoxamine | Subcut continuous | - |   |   | Not IV at home |
| SCIG | Immune globulin, subcut | Subcut | - |   |   |   |

## vad\_model\_v0.3.png

[Open the file](inputs/vad_model_v0.3.png) · picture, 174 KB

Picture, 1535 x 1027 pixels (174 KB).

## vad\_model\_v0.3.puml

[Open the file](inputs/vad_model_v0.3.puml) · PUML file, 1 KB

```
@startuml vad_model_v0.3
' Alemany Home Infusion - vascular access - DRAFT v0.3 - J. Hall / H. Reynolds - 7 May 2026
skinparam classAttributeIconSize 0
class Patient {
  patientId : UUID
  serviceStart : Date
  serviceStatus : {ON_SERVICE, DISCHARGED}
}
abstract class Line {
  lineId : UUID
  placedDate : Date
  site : String
  numberOfLumens : Integer
  status : {ACTIVE, INACTIVE}
  patent : Boolean
  bloodReturn : Boolean
  externalLengthCm : Decimal
  lastDressingChange : DateTime
  dressingType : {TRANSPARENT, GAUZE, GAUZE_TEG}
  nextDressingDue : DateTime
  lastCapChange : DateTime
  declotDoses : Integer {max 2}
}
abstract class CentralLine { 
  isCentral : Boolean = true 
}
abstract class PeripheralLine { 
  isCentral : Boolean = false 
}
class PICC
class Port { 
  needleGauge : String
  lastNeedleChange : DateTime
}
class Tunneled
class Midline
class Visit {
  visitId : UUID
  savedAt : DateTime
  note : Text
}
class Nurse { 
  initials : String
  team : String 
}
class Order {
  orderNo : String
  therapyCode : String
  status : {ACTIVE, STOPPED}
}
Line <|-- CentralLine
Line <|-- PeripheralLine
CentralLine <|-- PICC
CentralLine <|-- Port
CentralLine <|-- Tunneled
PeripheralLine <|-- Midline
Patient "1" o-- "0..*" Line
Patient "1" -- "0..*" Visit
Visit "0..*" -- "1" Nurse
Visit "0..*" -- "1" Line : updates
Line "1" -- "0..*" Order
@enduml
```

## working\_sessions\_transcript\_2026-04.docx

[Open the file](inputs/working_sessions_transcript_2026-04.docx) · Word document, 45 KB

#### Vascular access working sessions: transcript

Alemany Home Infusion. Three sessions, 15, 22 and 29 April 2026. Machine transcript, names and obvious mishearings corrected by Hassan Reynolds on 1 May. Small talk and breaks cut, so the clock jumps in places.

##### Session 1. What we call things

*Wednesday 15 April 2026, 3:30 to 4:35 pm, training room. Present: Deborah Papadakis (Director of Nursing), Latoya Barnes (Peninsula team), Gabriel Hanson (City team), Kelly Padilla (Peds/Onc team), Jin Hall (lead systems engineer), Hassan Reynolds (systems analyst).*

\[00:00:41\] **Jin Hall:** We are recording so Hassan does not have to type. The plan is simple. You talk about the lines the way you talk about them in the car, and we try to turn that into something the tablets can hold. Please stop us when we get it wrong.

\[00:01:10\] **Deborah Papadakis:** You will be stopped.

\[00:01:22\] **Jin Hall:** Start with an easy one. What is a line?

\[00:01:30\] **Latoya Barnes:** Depends who's talking. If I call the office and say the line's out, I mean the catheter is out of the patient. If I say the line's clotted, I almost never mean the whole catheter. I mean the purple side won't go and the red side is fine.

\[00:01:58\] **Gabriel Hanson:** And if I say change the line, I could mean the tubing.

\[00:02:04\] **Jin Hall:** So three things.

\[00:02:07\] **Gabriel Hanson:** At least three. The tubing we don't want in this. The families change the tubing every night and it's on their own sheet at home.

\[00:02:20\] **Deborah Papadakis:** Agreed. Tubing stays out of this build. It's taught, it's checked at the visit, it's on the family's sheet.

\[00:02:31\] **Hassan Reynolds:** The purple side. Is that a brand thing?

\[00:02:36\] **Kelly Padilla:** It's the lumen. Two tubes in one catheter. They come out of one hole in the arm and split into two tails. Usually red and purple on a PICC, red and white on a Hickman, but don't build anything on the colours. They change by maker. I had a double where both tails were purple and I put a piece of tape on one.

\[00:03:02\] **Jin Hall:** We have number of lumens. It's a number on the line.

\[00:03:08\] **Latoya Barnes:** A number doesn't help me. I have one box that says blood return, yes or no, and two tails. If red's good and purple isn't, what do I click?

\[00:03:20\] **Hassan Reynolds:** What do you click?

\[00:03:22\] **Latoya Barnes:** Yes. And then I type it. Then the next nurse doesn't read what I typed.

\[00:03:31\] **Gabriel Hanson:** I click yes if I can run the drug.

\[00:03:40\] **Jin Hall:** And the dressing? Per tail?

\[00:03:44\] **Kelly Padilla:** No. One hole in the skin, one dressing. It covers where it goes in.

\[00:03:52\] **Jin Hall:** What else is per tail?

\[00:03:55\] **Latoya Barnes:** The connector on the end. Whether it flushes. Whether it bleeds back. What's running in it. If I've put Cathflo in it. Everything past the split.

\[00:04:15\] **Hassan Reynolds:** What's Cathflo?

\[00:04:17\] **Latoya Barnes:** Alteplase. Declotter. Goes in the one lumen that's misbehaving, sits there, you draw it back.

\[00:04:40\] **Jin Hall:** Let me ask about caps, because there's a column called cap change and about forty thousand rows in it.

\[00:04:48\] **Gabriel Hanson:** That one's easy. When I tick cap change I'm saying I put fresh green ones on.

\[00:04:55\] **Latoya Barnes:** Green ones what?

\[00:04:57\] **Gabriel Hanson:** The green alcohol caps. The little twist-on ones that sit over the end.

\[00:05:03\] **Latoya Barnes:** No. Cap change is the clave.

\[00:05:08\] **Gabriel Hanson:** If I change the clave I write clave. Everybody on City writes clave. We're trained that way, it goes back to Yolanda's time.

\[00:05:20\] **Latoya Barnes:** On Peninsula cap is the clave, full stop. We don't chart the green ones at all. Why would you, you throw one away every time you touch it.

\[00:05:33\] **Kelly Padilla:** Peds/Onc is the same as Latoya. Cap is the clave.

\[00:05:40\] **Jin Hall:** I'm sorry. A clave is what?

\[00:05:43\] **Kelly Padilla:** The needleless connector. Clear plastic piece with the blue valve, screws onto the end of the lumen, syringe locks onto it. It stays on for a week. The green cap sits on top of it and has alcohol in it and gets thrown out each time.

\[00:06:05\] **Jin Hall:** OK. So one column, two things, and which thing depends on who was holding the tablet.

\[00:06:13\] **Deborah Papadakis:** I did not know that until just now, and I'm not happy about it.

\[00:06:20\] **Hassan Reynolds:** Is the team stored on the row?

\[00:06:24\] **Jin Hall:** The nurse is. Team we can get from HR for any date.

\[00:06:40\] **Jin Hall:** Let's do ports.

\[00:06:44\] **Kelly Padilla:** Ports are mine. A port is under the skin. There's nothing sticking out. When I want to use it I put a needle through the skin into it, and now it's accessed, and the needle has a dressing over it and a tail with a cap. When we're finished I take the needle out, and there's no dressing, no cap, no nothing. A bandaid for the afternoon.

\[00:07:15\] **Jin Hall:** And the line is then inactive.

\[00:07:18\] **Kelly Padilla:** No! The port's still there. It's in there for years. It needs a flush and lock or it clots, and that gets missed, because somebody made the record inactive when the needle came out and it fell off the list.

\[00:07:38\] **Hassan Reynolds:** That's what the PORT DEACC line type is for, I thought.

\[00:07:43\] **Kelly Padilla:** That's what we made up because there was nowhere else to say it. Same port. Monday it's PORT ACC, Thursday it's PORT DEACC. I have a kid with nine lines on the screen and he's got one port.

\[00:08:05\] **Jin Hall:** Right now, what the tablet does when you change the line type is end the old row and start a new one.

\[00:08:13\] **Kelly Padilla:** Well, there you go.

\[00:08:20\] **Kelly Padilla:** And then double ports. Think of two houses that share a wall. There's a medial side and a lateral side and you can put a needle in one and not the other. Right now I've got one coming back after a chemo break and I'll likely only use the one side.

\[00:08:42\] **Jin Hall:** One port, two lumens, same as the PICC.

\[00:08:46\] **Kelly Padilla:** Same as the PICC except each one has its own needle, or doesn't.

\[00:09:05\] **Hassan Reynolds:** What does access mean, then? I have it written down four ways. "Accessed the port." "Accessed the line." "Patient has poor access." "Vascular access."

\[00:09:18\] **Latoya Barnes:** Accessed the port is the needle. Accessed the line just means I hooked something up to it. Poor access means bad veins. Vascular access is the department.

\[00:09:36\] **Jin Hall:** And DC? I count discharge, discontinue and one that I think is a removal.

\[00:09:44\] **Gabriel Hanson:** All of those. DC'd the vanc, DC'd the PICC, DC'd the patient. You can tell from the sentence.

\[00:09:52\] **Jin Hall:** The database can't tell from the sentence.

\[00:09:56\] **Deborah Papadakis:** The drug being finished does not take the line out. The line being out does not take the patient off service. I've had both assumptions made.

\[00:10:15\] **Hassan Reynolds:** Last one from me. There are twenty-six line types on the pick list. Who uses all of those?

\[00:10:22\] **Latoya Barnes:** Nobody. People pick what's close. Hickman, Broviac, Groshong, half of those are what's printed on the thing.

\[00:10:33\] **Gabriel Hanson:** I use MIDLINE-EX PICC. I asked for that one. That's when the PICC has slid back so far that we're only allowed to use it like a midline.

\[00:10:46\] **Jin Hall:** So it turns into a midline.

\[00:10:49\] **Gabriel Hanson:** We treat it like one.

\[00:10:55\] **Latoya Barnes:** I've picked CLOTTED. I'm not proud of it. I wanted the next nurse to see it.

\[00:11:08\] **Deborah Papadakis:** This is why we're doing this.

\[00:11:20\] **Jin Hall:** Something you should know on our side. In the tool we build with, when you create a record you choose its class, and that's permanent. A row made as a PICC can't later become something else. You'd have to end it and create another one, which is what you're seeing with the ports.

\[00:11:45\] **Kelly Padilla:** So don't make it depend on something that changes.

\[00:11:50\] **Jin Hall:** I have PICC, port and tunneled under CentralLine and midline under PeripheralLine. Those don't change.

\[00:12:01\] **Latoya Barnes:** Sounds tidy.

\[00:12:04\] **Deborah Papadakis:** Let Andrea's people look at it before anybody says yes.

##### Session 2. What happens over time

*Wednesday 22 April 2026, 3:30 to 4:50 pm, training room. Present: as session 1, without Kelly Padilla for the first twenty minutes (late from a visit in Daly City).*

\[00:00:30\] **Jin Hall:** Today is clocks. When is something due?

\[00:00:36\] **Deborah Papadakis:** It's in policy 210. Everything that has a number is in there.

\[00:00:42\] **Jin Hall:** I've read it. "At least every 7 days." I've coded that as 168 hours from the time stamp. So if Latoya changes a dressing on Tuesday at ten, it goes red the next Tuesday at 10:01.

\[00:00:58\] **Latoya Barnes:** Then I'm going to be red every day of my life.

\[00:01:03\] **Gabriel Hanson:** It's Tuesday to Tuesday. Nobody thinks in hours. If I was there at ten last week and I get there at four this week, I'm not late.

\[00:01:14\] **Deborah Papadakis:** Correct. Day 7 is the due day, and you have all of it. Wednesday is late. Same thing for the ones that are every two days. Same for the port flush. Count dates.

\[00:01:30\] **Jin Hall:** And if you do it early?

\[00:01:33\] **Latoya Barnes:** Then it starts again from the day I did it. If it got wet on Friday and I changed it on Friday, my next one is the Friday after. I'm not going back on Tuesday because the old schedule says so.

\[00:01:50\] **Hassan Reynolds:** And that moves everything? Dressing, connector, needle?

\[00:01:55\] **Latoya Barnes:** Only what I changed. I usually do the lot together so I don't have to think. But if I only did the dressing, then only the dressing moved.

\[00:02:10\] **Gabriel Hanson:** If I took the clave off one lumen to put Cathflo in, that one gets a new clave and the other one doesn't.

\[00:02:25\] **Hassan Reynolds:** Types of dressing. I have transparent and gauze.

\[00:02:30\] **Deborah Papadakis:** Those are the two rows in policy.

\[00:02:34\] **Gabriel Hanson:** If it's oozing I put a gauze on the site and a Tegaderm over it. As far as I'm concerned that's a Tegaderm. It's got a Tegaderm on it.

\[00:02:46\] **Latoya Barnes:** I'd call it a gauze.

\[00:02:49\] **Gabriel Hanson:** The box on the tablet says GAUZE+TEG. So everyone's happy.

\[00:02:54\] **Jin Hall:** The box doesn't know how many days to use.

\[00:02:58\] **Deborah Papadakis:** Write that down as a question.

\[00:03:20\] **Jin Hall:** Blood return has yes, no and N/A. I want to make it a tick box. N/A goes to no.

\[00:03:29\] **Gabriel Hanson:** Please don't. My heart failure man has milrinone running day and night on the red side. I'm not stopping it to see whether it bleeds back. I put N/A because I didn't look. If that turns into a no, somebody's going to call the cardiologist.

\[00:03:48\] **Jin Hall:** Then can it just keep the last yes?

\[00:03:52\] **Gabriel Hanson:** I didn't look. Say I didn't look. You can tell me when somebody last did.

\[00:04:10\] **Jin Hall:** Then there's patent. One word, true or false. Is it patent?

\[00:04:16\] **Gabriel Hanson:** If it flushes like butter, it's patent.

\[00:04:20\] **Latoya Barnes:** And if it doesn't give blood?

\[00:04:22\] **Gabriel Hanson:** Half of them don't give blood. Turn his head, raise the arm. If it flushes, I give the drug.

\[00:04:31\] **Latoya Barnes:** Not my drugs you don't.

\[00:04:35\] **Deborah Papadakis:** Let's not have this argument on the recording.

\[00:04:41\] **Jin Hall:** I do need an answer at some point.

\[00:05:02\] **Latoya Barnes:** There's more than two, anyway. There's good. There's flushes but won't give. There's stiff, where you can do it but you're working. And there's nothing in, nothing out.

\[00:05:20\] **Jin Hall:** And what do you do with each?

\[00:05:24\] **Latoya Barnes:** Check for a kink, change position, take the clave off in case it's the clave. Then call for a Cathflo order. Two milligrams in that lumen. Half an hour, then up to two hours. If it doesn't work you can do it once more. If that doesn't work you call and they go to radiology.

\[00:05:50\] **Jin Hall:** So maximum two on a line.

\[00:05:53\] **Latoya Barnes:** Two on that lumen for that clot. If it opens up and clots again in two months, it's a new problem.

\[00:06:10\] **Hassan Reynolds:** How do we know it's a new clot?

\[00:06:13\] **Latoya Barnes:** Because in between somebody wrote that it worked.

\[00:06:35\] **Jin Hall:** Measurements. The length that's outside.

\[00:06:40\] **Gabriel Hanson:** I do it every dressing change. PICCs and midlines. Paper tape measure.

\[00:06:47\] **Jin Hall:** What do you compare it to?

\[00:06:50\] **Gabriel Hanson:** Last week's. That's what's on the screen.

\[00:06:54\] **Deborah Papadakis:** It should be the number from the day it was placed.

\[00:06:58\] **Gabriel Hanson:** That's in the referral packet. That's a PDF. Nobody's opening that in someone's kitchen.

\[00:07:08\] **Jin Hall:** We overwrite the number each visit, by the way. We only keep the latest on the line.

\[00:07:15\] **Latoya Barnes:** And the notes.

\[00:07:17\] **Jin Hall:** And whatever is in the notes.

\[00:07:40\] **Hassan Reynolds:** You said radiology. What happens there?

\[00:07:44\] **Latoya Barnes:** They might check it, they might pull it. Or they swap it. Put a wire down the old one, slide it off, slide a new one on over the wire. Same hole. Patient comes home and says "they fixed it".

\[00:08:00\] **Jin Hall:** Then I keep the row and edit the date.

\[00:08:04\] **Latoya Barnes:** It might not even be the same kind. They go in with a double and come out with a single.

\[00:08:11\] **Gabriel Hanson:** I pick PICC-REPLACED for that.

*\[Kelly Padilla joins\]*

\[00:20:40\] **Jin Hall:** Kelly, we did dressings. Anything on ports?

\[00:20:46\] **Kelly Padilla:** The needle has its own seven days. I change the needle and the dressing and the cap together. And I fold a two-by-two under the wings so the needle doesn't rock. You can still see where it goes in, it's just a cushion.

\[00:21:05\] **Hassan Reynolds:** That's GAUZE+TEG on the list.

\[00:21:08\] **Kelly Padilla:** That's what I pick, yes.

\[00:21:30\] **Kelly Padilla:** When it's not accessed it's a flush and lock once a month.

\[00:21:36\] **Deborah Papadakis:** Twenty-eight days. Not "a month".

\[00:21:41\] **Kelly Padilla:** The oncologists have started writing every twelve weeks.

\[00:21:46\] **Deborah Papadakis:** I've seen them. Policy tells you what to do with those until I've signed one, and I haven't signed one.

\[00:22:10\] **Jin Hall:** The tablets. Latoya, you're in the hills, you have no signal half the time.

\[00:22:17\] **Latoya Barnes:** I finish the note in the car and it goes when it goes. Sometimes that's the next day.

\[00:22:24\] **Gabriel Hanson:** Mine sat for a week in January. It went up after the newer visit did.

\[00:22:30\] **Jin Hall:** Right now the last one to arrive is the truth.

\[00:22:35\] **Gabriel Hanson:** That can't be right.

\[00:22:38\] **Jin Hall:** It's how it is. It was the easy way.

\[00:22:50\] **Hassan Reynolds:** And mistakes? You charted on the wrong person?

\[00:22:54\] **Latoya Barnes:** You strike it and say why. You never make it disappear. It's a legal record. But nobody should be counting days from it.

\[00:23:15\] **Deborah Papadakis:** Hospital. Patients go in and come back. In the hospital it isn't our care. They may change the dressing, they may not, and the paperwork doesn't say.

\[00:23:30\] **Jin Hall:** So we freeze the clocks?

\[00:23:33\] **Deborah Papadakis:** The skin doesn't know he's in the hospital. Nothing freezes. Look at what policy says about care you can't date.

\[00:23:52\] **Jin Hall:** And families? Do they count?

\[00:23:56\] **Kelly Padilla:** Families flush every day, hook up and unhook. We don't want each of those in the record. Dressings, claves and needles are done by a nurse. If a clinic does one, we write who and when, if we know.

\[00:24:25\] **Jin Hall:** I'd like to store a next due date on the line.

\[00:24:30\] **Latoya Barnes:** As long as it's right.

\[00:24:33\] **Hassan Reynolds:** It's how the visit schedule finds them.

\[00:24:40\] **Deborah Papadakis:** I'd want to know what it was worked out from. Somebody will ask.

##### Session 3. Who else uses it, and what comes first

*Wednesday 29 April 2026, 3:30 to 5:00 pm, training room. Present: Deborah Papadakis, Latoya Barnes, Gabriel Hanson, Kelly Padilla, Mary Day (infection prevention and quality nurse), Aaron Garrett (pharmacist in charge), Jin Hall, Hassan Reynolds, and nine further field nurses for the last half hour.*

\[00:00:35\] **Mary Day:** I need line-days. I divide bloodstream infections by line-days, times a thousand. I do it by hand from a list of open lines on the first of every month, and then I fight with it.

\[00:00:52\] **Jin Hall:** We can count those. Add up the active central lines for each day.

\[00:00:58\] **Mary Day:** Central only. Midlines aren't in the count. We follow NHSN and the three house rules in policy, because NHSN is written for hospitals and our patients are at home.

\[00:01:12\] **Jin Hall:** I have an isCentral on the class. I'll use that.

\[00:01:16\] **Mary Day:** The port people always ask me, so for the record: here a port counts whether there's a needle in it or not. That's one of the three.

\[00:01:27\] **Kelly Padilla:** I do always ask her.

\[00:01:35\] **Hassan Reynolds:** How far off is the count by hand?

\[00:01:39\] **Mary Day:** I don't know. That's the problem. My February rate doubled because the count dropped when somebody tidied up the line types.

\[00:02:05\] **Aaron Garrett:** My turn? When we release a PN bag the pharmacy system asks yours one question. Is the line central, yes or no. If it's yes, it goes out.

\[00:02:18\] **Jin Hall:** Same flag.

\[00:02:20\] **Aaron Garrett:** Where does it get the answer?

\[00:02:22\] **Jin Hall:** From the line type.

\[00:02:25\] **Aaron Garrett:** So from whatever was chosen on day one.

\[00:02:29\] **Jin Hall:** Yes. One flag, set once, and you and Mary both read it.

\[00:02:37\] **Aaron Garrett:** The codes on my therapy list are C or A. C has to go through a central line. A can go through any of them. And there's a V for the vesicants, the ones that kill tissue if they leak.

\[00:02:55\] **Jin Hall:** And your order says which line.

\[00:02:58\] **Aaron Garrett:** It says which line and it's supposed to say which lumen, as free text. "PICC, red." With a double, one of my drugs may be on one side and something else on the other, and they don't always get along in the same tube.

\[00:03:20\] **Jin Hall:** On the tablet the order belongs to the line.

\[00:03:24\] **Latoya Barnes:** So if purple's blocked it tells you the line's blocked and you can't give the red drug either.

\[00:03:31\] **Gabriel Hanson:** Or it tells you nothing.

\[00:03:50\] **Aaron Garrett:** One thing to watch on our side. Orders renew themselves. If nobody stops one it comes back around.

\[00:04:15\] **Jin Hall:** What happens when the tablet thinks a drug shouldn't go?

\[00:04:20\] **Deborah Papadakis:** It tells the nurse to stop and call. It doesn't cancel anything, and it doesn't change the order. I don't want the tablet practicing medicine. Nurse stops, nurse calls, somebody with a licence decides.

\[00:04:40\] **Aaron Garrett:** And it should say why.


… (the rest is in the original file)
