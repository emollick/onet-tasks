# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BREVA-2\_Imaging\_Manual\_v3.0\_Sections\_6-7.docx

[Open the file](output/BREVA-2_Imaging_Manual_v3.0_Sections_6-7.docx) · Word document, 44 KB

Version 3.0, dated 14 May 2026, in use from Monday 18 May 2026. Replaces Sections 6 and 7 of version 2.1. The other sections have not changed. For the imaging analysts, Homer Alvarez and Heather Richards.

Approved by the core lab radiologist: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 6. Core lab quality control

##### 6.1 What has changed

- **PASS and FAIL are gone.** Every scan gets two separate answers: one for volume, one for density.

- **Do not judge the breath from total lung volume (TLV) at Day 45 or Month 6.** The valves are meant to shrink the target lobe, so TLV falls even when the breath is full. Use the opposite lung (6.4).

- **Check every scan within one working day.** Some scanners delete raw data after 7 days.

| **Answer** | **What it covers**                                                                   | **Yes** | **Hold**                                  | **No**        |
|------------|--------------------------------------------------------------------------------------|---------|-------------------------------------------|---------------|
| Volume     | Lobe volumes (primary endpoint)                                                      | Use it  | Can be fixed, and the fix has a last date | Do not use it |
| Density    | LAA-950 at baseline (eligibility); PD15 at baseline and Month 6 (secondary endpoint) | Use it  | Same                                      | Do not use it |

A Month 6 pair counts only if the baseline and the Month 6 scan are both Yes. Day 45 is for valve position. Its volume is listed but is not an endpoint.

##### 6.2 When

| **Step**                                 | **Finish by**                                                                     |
|------------------------------------------|-----------------------------------------------------------------------------------|
| First check (6.3) and breath check (6.4) | The end of the next working day after the scan arrives. Do sites 02 and 05 first. |
| Request to the site (6.5)                | The same day you find the problem. Phone, then email.                             |
| Baseline report (6.6)                    | Two working days after a valid LAA-950, and always before Day 0.                  |
| All other results in the tracker         | Five working days after the scan arrives.                                         |

##### 6.3 First check

Run the segmentation on the right series first (row 2), because rows 3 to 7 use its output. Work down the table. Where several rows apply, the worst answer counts: No, then Hold, then Yes.

[TABLE]

##### 6.4 Breath check

**Baseline.** Divide TLV by the plethysmography TLC on the Subjects tab. 80% or more is a full breath.

**Day 45 and Month 6.** Add up the lobes of the lung on the other side from the target lobe. Compare with the same lung at baseline. Within 10%, up or down, is a full breath. If the target lobe is on the right, use LUL + LLL. If it is on the left, use RUL + RML + RLL.

| **You find**                        | **Record**                | **Next**                                                                                                                                                                                                                                                            |
|-------------------------------------|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Baseline 80% or more                | No change                 | 6.6                                                                                                                                                                                                                                                                 |
| Baseline below 80%                  | Volume No, Density No     | Before Day 0: repeat CT (6.5). After Day 0: no repeat. Write "Baseline shallow, no Month 6 pair".                                                                                                                                                                   |
| Opposite lung within 10%            | No change                 | Finished. **No repeat, whatever TLV does.**                                                                                                                                                                                                                         |
| Opposite lung more than 10% smaller | Volume No, Density No     | Month 6: repeat CT (6.5). Day 45: use the scan for valve position, no repeat.                                                                                                                                                                                       |
| Opposite lung more than 10% larger  | Keep the answers from 6.3 | Look at the baseline. If it is below 80%, the baseline is the problem: no Month 6 pair and no repeat. If it is 80% or more, the other analyst checks both scans for series, side and coverage. If nothing is wrong, write "No pair, lungs do not match". No repeat. |

A trachea that is flat or bowed forward at the back suggests a shallow breath. Write it in the comment, but let the numbers decide.

**Three examples**

| **Scan**               | **TLV** | **Breath check**                                      | **Answer**                                                    |
|------------------------|---------|-------------------------------------------------------|---------------------------------------------------------------|
| 07-007 D45, target LUL | -18.2%  | Right lung 3,785 against 3,724 mL: +1.6%              | Full breath. Volume Yes, Density Yes. No repeat.              |
| 07-003 M6, target LUL  | -22.5%  | Right lung 2,940 against 3,516 mL: -16.4%             | Shallow. Volume No, Density No.                               |
| 07-005 M6, target LUL  | +35.2%  | Right lung +34.1%. Baseline 4,988 mL of 7,220 mL: 69% | Month 6 is good. The baseline is shallow. No pair, no repeat. |

##### 6.5 What to ask the site for

**New reconstruction.** No visit and no radiation, so always try this first. It fixes the wrong kernel and thick slices. It cannot fix breath, coverage, contrast or calibration. Last date = scan date + days kept (6.8). Ask for the thin series in the agreed kernel and confirm it in writing. If that date has passed, ask whether the series is in the site's own image archive. If it is not, or nothing arrives within 10 working days, change Hold to No.

**Repeat CT.** Only if every line below is true. If any line is false there is no repeat: write the reason in the tracker and stop.

1\. The visit and the problem are one of these:  
**Baseline:** shallow or cut off, or LAA-950 cannot be measured and no new reconstruction is possible.  
**Month 6:** Volume is No because of breath or coverage, or Hold and no new reconstruction is possible.  
**Day 45:** the reader cannot see the valves. Never for volume or density.

2\. It can be done in time. **Baseline:** before Day 0 and no more than 60 days before it. **Day 45:** by Day 0 + 59 days. **Month 6:** by Day 0 + 201 days. If the last day is a weekend or holiday, use the working day before. Do not ask for a window deviation.

3\. The baseline is usable (for Month 6).

4\. There has been no repeat at this visit already. The protocol allows one.

5\. The subject has not withdrawn.

6\. The radiologist has signed the request. Protocol 8.4.2 requires it. Fill in the row on the Repeat CT requests tab and get it signed the same day. Then call the site.

**What to tell the site.** "The \[lung bases were cut off / breath was not full enough\], so we cannot measure this scan. The last day for a repeat is \[date\]." If a scan is good, say so and say that no repeat is needed. Do not mention how the lobe volume has changed.

##### 6.6 Baseline report

Day 0 cannot go ahead without this report (protocol 5.2.3). It gives the target lobe LAA-950 to one decimal, "Met" (25.0% or more) or "Not met" (below 25.0%), and the two answers.

1\. Use LAA-950 only from the thin series in the agreed kernel. Sharp kernels read too high: 02-003 was 33.1% on LUNG and 22.1% on STANDARD, which is below the limit.

2\. If you do not have that series, send no figure. Tell the site the same day: "Day 0 is on hold until you have our report."

3\. A shallow breath, contrast, or a scanner that reads air too high can only lower LAA-950. If it is still 25.0% or more, report "Met". If it is below 25.0%, report "Not confirmed, Day 0 on hold" and go to 6.5 or 7.3.

4\. If the baseline needs a repeat CT, wait for the repeat before you send the report.

5\. The analyst who did not measure the scan checks the series number, kernel tag and target lobe, and adds their initials. Then send it.

6\. If Day 0 has already happened and the result is "Not met" or cannot be confirmed, tell Jeanette the same day. It is a protocol deviation. The subject stays in follow-up.

##### 6.7 Records

- Enter Volume, Density, series number, TLV, target lobe volume, LAA-950, opposite lung change, PD15 of the opposite lung, reason, last date and your initials. Leave LAA-950 and PD15 blank if Density is not Yes. The one exception is a baseline LAA-950 reported as "Met" under 6.6, step 3.

- Every Hold has a last date. Look at all Holds each morning.

- The radiologist reviews every No and Hold once a month.

- **Never total, average or compare lobe volume or density results, and never count responders.** Do not give them to the sponsor, sites or anyone else before database lock (protocol 12.6). You may share counts of scans received, usable and not usable. Send any other request to Jeanette.

##### 6.8 Scanners, kernels and raw data

| **Site**          | **Station**                                                            | **Agreed kernel** | **Thin slice** | **Raw data kept**                 |
|-------------------|------------------------------------------------------------------------|-------------------|----------------|-----------------------------------|
| 01 St. Brendan's  | SBCT02                                                                 | B35f              | 0.75 mm        | 30 days                           |
| 02 Red Cedar      | RCCT1                                                                  | STANDARD          | 0.625 mm       | **7 days**                        |
| 03 Prairie Coteau | PCCT3                                                                  | B35f              | 0.75 mm        | 28 days (scans from 1 March 2026) |
| 04 Superior Shore | SSLC_CT1                                                               | B                 | 0.67 mm        | 21 days                           |
| 05 Iron Trail     | ITCT1. **ITCT2 is not qualified**                                      | STANDARD          | 0.625 mm       | **10 days**                       |
| 06 Coulee Ridge   | CRHCT_A. **Density No since 3 Feb 2026, until a phantom passes (7.3)** | B35f              | 0.75 mm        | 30 days                           |
| 07 Three Rivers   | TRUHCT4                                                                | B35f              | 0.75 mm        | 14 days                           |
| 08 Platte Bend    | PBCT2                                                                  | STANDARD          | 0.625 mm       | 14 days                           |

Raul updates this table on the Sites tab when a site tells us about a change. The Sites tab is the current version.

#### 7. Phantom

**7.1 Monthly scan.** Each qualified scanner images the trial lung phantom every calendar month with the trial protocol and the agreed kernel. Check it by the end of the next working day. Check the kernel tag first, then record the mean HU of all four inserts.

**7.2 Limits.** The phantom passes only if **all four** inserts are inside the limits.

| **Insert**           | **Certified (HU)** | **Pass (HU)** | **Site 06, 5 May 2026** |
|----------------------|--------------------|---------------|-------------------------|
| Water                | 0                  | -4 to 4       | 0.7, inside             |
| Lung-equivalent foam | -856               | -861 to -851  | **-843.9, outside**     |
| Air hole             | -1000              | -1005 to -995 | **-983.7, outside**     |
| Acrylic              | 120                | 115 to 125    | 117.7, inside           |

Site 06 passed the old rule because only water counted. Water can be right while lung and air are wrong.

**7.3 If it fails, or the trachea reads higher than -985 HU (6.3, row 6).** Do this the same day.

1\. Set Density to Hold for every scan on that scanner since the last phantom that passed. Leave Volume alone.

2\. Ask for a second phantom scan within two working days. If it passes and nothing was adjusted in between, set those scans back to Yes.

3\. If it fails again, set those scans to Density No. Do the same for any new scan until a phantom passes. Do not correct HU values by hand, and do not ask for a reconstruction or a repeat CT.

4\. Ask the site for a lung and air calibration by the vendor and another phantom scan. Ask for Month 6 and baseline CTs to wait if their windows allow. When the phantom passes, scans from that day on are Yes.

**7.4 Missing month.** If no phantom has arrived by the 10th, call the site. Density stays Yes if the phantoms before and after both pass and the scanner had no service in between. Otherwise Density is Hold until you know.

**7.5 Service and new scanners.** A new phantom must pass before the next subject is scanned after a tube or detector change, calibration or software upgrade. The site's own water check or an engineer's sign-off does not replace it. A second scanner, even the same model, needs its own phantom and test upload first. If a subject has already been scanned on it, Volume is Yes and Density is Hold. Set Density to Yes if its phantom passes and there was no service in between. If not, set it to No. Tell Jeanette, because it is a protocol deviation.

#### Version history

| **Version** | **Date**                         | **Change**                                                                                                                                                                   |
|-------------|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3.0         | 14 May 2026 (in use 18 May 2026) | Sections 6 and 7 replaced. Separate answers for volume and density. Breath judged on the opposite lung. First check in one working day. Limits for all four phantom inserts. |

## BREVA-2\_scan\_review\_2026-05-14.xlsx

[Open the file](output/BREVA-2_scan_review_2026-05-14.xlsx) · Excel workbook, 53 KB

**Sheet: Scan review**

| BREVA-2 scan review, 14 May 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per scan. Lobar volume is the primary endpoint. Density is the Month 6 secondary endpoint (PD15) and the baseline emphysema score (LAA-950). Yes = use it. No = do not use it. Hold = can still be fixed. Action numbers match the Actions sheet. Internal to Nokomis: do not send to sites or the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subject | Visit | Scan date | Tracker status 11 May | Decision | Lobar volume | Density | Baseline eligibility (score 25.0% or more) | Usable for valve position (Day 45) | Month 6 volume pair | Month 6 density pair | Reason | Next step | Action no. | Who | Last date |
| 01-001 | BL | 2025-06-05 | PASS | Volume and density | Yes | Yes | Met (34.4%) |   |   |   | Full breath: 87% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-001 | D45 | 2025-07-28 | FAIL | Volume and density | Yes | Yes |   | Yes |   |   | The old total lung volume rule failed this scan. Full breath: opposite lung +1.4% against baseline. Agreed kernel, lungs complete. | None for the site. No repeat needed. |   |   |   |
| 01-001 | M6 | 2025-12-26 | FAIL | Volume and density | Yes | Yes |   |   | Yes | Yes | The old total lung volume rule failed this scan. Full breath: opposite lung -0.9% against baseline. Agreed kernel, lungs complete. | None for the site. No repeat needed. |   |   |   |
| 01-002 | BL | 2025-06-24 | PASS | Eligibility only | No | No | Met (28.5%) |   |   |   | Shallow breath: 71% of plethysmography TLC (needs 80%). Day 0 has passed, so it cannot be repeated. A shallow breath can only lower the emphysema score, so eligibility stands. | None |   |   |   |
| 01-002 | D45 | 2025-08-21 | PASS | Good scan, no usable baseline | Yes | Yes |   | Yes |   |   | Full breath. The baseline was shallow (71% of TLC), so change from baseline cannot be measured. | None |   |   |   |
| 01-002 | M6 | 2026-01-02 | PASS | Good scan, no usable baseline | Yes | Yes |   |   | No | No | Full breath. The baseline was shallow (71% of TLC), so change from baseline cannot be measured. | None |   |   |   |
| 01-003 | BL | 2025-07-14 | PASS | Volume and density | Yes | Yes | Met (40.7%) |   |   |   | Full breath: 91% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-003 | D45 | 2025-09-09 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +0.4% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 01-003 | M6 | 2026-01-26 | FAIL | Cannot be used | No | No |   |   | No | No | Only 5 mm slices were sent. Lobe borders are not reliable (confidence 0.58). Full breath: opposite lung -2.4% against baseline. | Ask the site for a thin series from its own archive. Window closed 15 Feb, so no repeat. | 26 | Homer | 2026-06-12 |
| 01-004 | BL | 2025-08-08 | PASS | Volume and density | Yes | Yes | Met (35.3%) |   |   |   | Full breath: 89% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-004 | D45 | 2025-10-06 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +2.2% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 01-004 | M6 | 2026-02-19 | PASS | Volume and density | Yes | Yes |   |   | Yes | Yes | Full breath: opposite lung +0.2% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 01-005 | BL | 2025-09-02 | PASS | Volume and density | Yes | Yes | Met (51.4%) |   |   |   | Full breath: 88% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-005 | D45 | 2025-11-11 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung -2.2% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 01-005 | M6 | 2026-03-27 | PASS | Volume and density | Yes | Yes |   |   | Yes | Yes | Full breath: opposite lung -1.8% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 01-006 | BL | 2025-09-24 | PASS | Volume and density | Yes | Yes | Met (42.6%) |   |   |   | Full breath: 88% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-006 | D45 | 2025-12-17 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung -1.0% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 01-006 | M6 | 2026-04-27 | PENDING | On hold: new reconstruction needed | Hold | Hold |   |   | If re-sent | If re-sent | Only 5 mm slices were sent. Lobe borders are not reliable (confidence 0.58). Full breath: opposite lung -2.9% against baseline. | Re-reconstruct from raw data: 0.75 mm, B35f. | 21 | Homer | 2026-05-27 |
| 01-007 | BL | 2025-11-18 | PASS | Volume and density | Yes | Yes | Met (52.9%) |   |   |   | Full breath: 85% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-007 | D45 | 2026-01-19 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +1.0% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 01-008 | BL | 2026-01-07 | PASS | Volume and density | Yes | Yes | Met (42.5%) |   |   |   | Full breath: 93% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-008 | D45 | 2026-03-02 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Tracker used series 2 (B60f). Series 3 (B35f) is in the same study and is the right one. Full breath: opposite lung +0.9% against baseline. Agreed kernel, lungs complete. | Raul: change to the series and values on the Values sheet. | 13 | Raul | 2026-05-18 |
| 01-009 | BL | 2026-03-02 | PASS | Volume and density | Yes | Yes | Met (54.1%) |   |   |   | Full breath: 87% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 01-009 | D45 | 2026-04-27 | FAIL | Valve position only | No | No |   | Yes |   |   | Shallow breath: opposite lung is 18.0% smaller than at baseline (limit 10%). | Cancel the open repeat request. | 5 | Homer | 2026-05-15 |
| 01-010 | BL | 2026-04-14 | PASS | Volume and density | Yes | Yes | Met (42.6%) |   |   |   | Full breath: 88% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-001 | BL | 2025-06-04 | PASS | Volume and density | Yes | Yes | Met (39.8%) |   |   |   | Full breath: 90% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-001 | D45 | 2025-08-06 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung -1.3% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 02-001 | M6 | 2025-12-29 | PASS | Volume and density | Yes | Yes |   |   | Yes | Yes | Full breath: opposite lung -1.3% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 02-002 | BL | 2025-07-01 | PASS | Volume and density | Yes | Yes | Met (50.4%) |   |   |   | Full breath: 86% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-002 | D45 | 2025-09-02 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +3.3% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 02-002 | M6 | 2026-01-13 | FAIL | Cannot be used | No | No |   |   | No | No | Shallow breath: opposite lung is 15.6% smaller than at baseline (limit 10%). Window closed 8 Feb. | None. The pair is lost. |   |   |   |
| 02-003 | BL | 2025-07-28 | PASS | Volume and density | Yes | Yes | Not met (22.1%) |   |   |   | Tracker used series 2 (LUNG). Series 3 (STANDARD) is in the same study and is the right one. Full breath: 90% of TLC. Agreed kernel, lungs complete. Emphysema score on the right series is 22.1%, not 33.1%: below the 25.0% limit. | Use series 3. Report the eligibility deviation and correct the baseline report. | 14 | Jeanette | No fixed limit |
| 02-003 | D45 | 2025-09-30 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +2.2% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 02-003 | M6 | 2026-02-09 | PASS | Volume and density | Yes | Yes |   |   | Yes | Yes | Full breath: opposite lung -1.2% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 02-004 | BL | 2025-08-18 | PASS | Volume and density | Yes | Yes | Met (52.5%) |   |   |   | Full breath: 89% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-004 | D45 | 2025-11-04 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung -1.2% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 02-004 | M6 | 2026-03-19 | FAIL | Volume only | Yes | No |   |   | Yes | No | Only the sharp kernel (LUNG) was sent, not STANDARD. Volume is the same with either; density is not. Full breath: opposite lung +1.9% against baseline. Raw data went on 26 Mar. | Ask the site for a STANDARD series from its own archive. | 26 | Homer | 2026-06-12 |
| 02-005 | BL | 2025-09-26 | PASS | Volume and density | Yes | Yes | Met (34.4%) |   |   |   | Full breath: 89% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-005 | D45 | 2025-12-01 | FAIL | Volume and density | Yes | Yes |   | Yes |   |   | The old total lung volume rule failed this scan. Full breath: opposite lung -0.1% against baseline. Agreed kernel, lungs complete. | None for the site. No repeat needed. |   |   |   |
| 02-005 | M6 | 2026-04-08 | FAIL | Volume and density | Yes | Yes |   |   | Yes | Yes | The old total lung volume rule failed this scan. Full breath: opposite lung -0.7% against baseline. Agreed kernel, lungs complete. | Cancel the repeat booked for 19 May. | 10 | Homer | 2026-05-18 |
| 02-006 | BL | 2025-10-07 | PASS | Volume and density | Yes | Yes | Met (50.7%) |   |   |   | Full breath: 87% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-006 | D45 | 2025-12-24 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +2.1% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 02-006 | M6 | 2026-05-08 | PENDING | Volume; density on hold | Yes | Hold |   |   | Yes | If re-sent | Only the sharp kernel (LUNG) was sent, not STANDARD. Volume is the same with either; density is not. Full breath: opposite lung +1.1% against baseline. | Re-reconstruct from raw data: 0.625 mm, STANDARD. | 3 | Homer | 2026-05-15 |
| 02-007 | BL | 2025-11-10 | PASS | Volume and density | Yes | Yes | Met (40.7%) |   |   |   | Full breath: 91% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-007 | D45 | 2026-01-26 | FAIL | Volume only | Yes | No |   | Yes |   |   | Only the sharp kernel (LUNG) was sent, not STANDARD. Volume is the same with either; density is not. Full breath: opposite lung +2.8% against baseline. | None for the site. No repeat needed. |   |   |   |
| 02-008 | BL | 2026-01-26 | PASS | Volume and density | Yes | Yes | Met (41.6%) |   |   |   | Full breath: 91% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 02-008 | D45 | 2026-03-25 | FAIL | Valve position only | No | No |   | Yes |   |   | Lung apices cut off. The target lobe is an upper lobe. | None |   |   |   |
| 02-009 | BL | 2026-04-21 | FAIL | Volume only | Yes | No | Not confirmed |   |   |   | Only the sharp kernel (LUNG) was sent, not STANDARD. Volume is the same with either; density is not. Full breath: 87% of TLC. The 30.6% score comes from LUNG and cannot be used. The trend in scans with both kernels puts it nearer 19%. Raw data went on 28 Apr. | Report the eligibility deviation. Ask the site for a STANDARD series from its own archive. | 14 | Jeanette | No fixed limit |
| 03-001 | BL | 2025-06-09 | PASS | Volume and density | Yes | Yes | Met (36.9%) |   |   |   | Full breath: 89% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 03-001 | D45 | 2025-08-18 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +1.6% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 03-001 | M6 | 2025-12-22 | PASS | Volume and density | Yes | Yes |   |   | Yes | Yes | Full breath: opposite lung -1.0% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 03-002 | BL | 2025-07-14 | PASS | Volume and density | Yes | Yes | Met (49.5%) |   |   |   | Full breath: 90% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 03-002 | D45 | 2025-09-24 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung -0.8% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 03-002 | M6 | 2026-02-02 | PASS | Volume only | Yes | No |   |   | Yes | No | Header shows iterative reconstruction (I31f), although the series is named B35f. Density is not comparable; volume is. Full breath: opposite lung -1.2% against baseline. Raw data went on 16 Feb. | Ask the site for a B35f series from its own archive. | 26 | Homer | 2026-06-12 |
| 03-003 | BL | 2025-08-04 | PASS | Volume and density | Yes | Yes | Met (33.5%) |   |   |   | Full breath: 86% of TLC. Agreed kernel, lungs complete. | None |   |   |   |
| 03-003 | D45 | 2025-10-27 | PASS | Volume and density | Yes | Yes |   | Yes |   |   | Full breath: opposite lung +1.8% against baseline. Agreed kernel, lungs complete. | None |   |   |   |
| 03-003 | M6 | 2026-02-27 | FAIL | Volume and density | Yes | Yes |   |   | Yes | Yes | Tracker used series 2 (B60f). Series 3 (B35f) is in the same study and is the right one. Full breath: opposite lung -1.0% against baseline. Agreed kernel, lungs complete. | Raul: change to the series and values on the Values sheet. | 13 | Raul | 2026-05-18 |

… (105 more rows in the original file)

**Sheet: Actions**

| Actions in the order they need doing |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Sorted by the last date each action can be done. "Do by" is the working target. Homer: filter Who to your name, then work through calls 1 to 8 on Friday 15 May; site 05 and site 02 come first because their raw data run out that day. |   |   |   |   |   |   |   |
| No. | Who | Call or recipient | Do by | Last date | Scans | What to do | If it is missed |
| 1 | Core lab radiologist | Before Homer starts calling | 2026-05-15 | 2026-05-15 | 04-006 M6, 08-003 M6, 08-006 BL | Sign the three repeat CT requests. Protocol 8.4.2 says the request must come from the radiologist. Sign manual version 3.0 at the same time. | Homer cannot book the three repeats. |
| 2 | Homer | Call 1: site 05, Arjun Stallworth | 2026-05-15 | 2026-05-15 | 05-007 BL | Ask for the 5 May scan (ITCT1) to be reconstructed again from raw data: 0.625 mm, STANDARD. Only LUNG was sent. Raw data are deleted after Friday 15 May.<br>Also say: Day 0 on Thursday 21 May is on hold until our baseline report arrives. We do not yet know whether this subject meets the 25.0% … | The baseline CT has to be repeated before Day 0 and Day 0 has to move. |
| 3 | Homer | Call 2: site 02, Red Cedar | 2026-05-15 | 2026-05-15 | 02-006 M6 | Ask for the 8 May scan to be reconstructed again from raw data: 0.625 mm, STANDARD. Only LUNG was sent. Raw data are deleted after Friday 15 May. | Volume still counts. The density pair is lost. |
| 4 | Homer | Call 3: site 07, Kelly Ramirez | 2026-05-15 | 2026-05-15 | 07-005 M6, 07-007 D45 | Cancel both visits on Monday 18 May and ask Kelly to withdraw the deviation for 07-007.<br>Read to 07-007: "Your April scan was good and we can use it. Our checking rule was wrong, not your breath-hold. You do not need to come back. We are sorry for the trouble."<br>Read to 07-005: "Your April scan … | Two subjects travel for a CT they do not need. |
| 5 | Homer | Call 4: site 01, St. Brendan's | 2026-05-15 | 2026-05-15 | 01-009 D45 | Cancel the repeat request. The site is looking for a slot this week. The breath was shallow, but Day 45 is for valve position, which does not need a full breath. Volume at Day 45 is not an endpoint. | The subject gets a CT that changes nothing. |
| 6 | Homer | Call 1: site 05, Arjun Stallworth | 2026-05-15 | 2026-05-15 | 05-004 M6 | Cancel the repeat request. He withdrew on 6 May. Nobody should contact him about a scan. | A withdrawn subject is contacted. |
| 7 | Homer | Call 6: site 04, Superior Shore | 2026-05-15 | 2026-05-15 | 04-004 M6 | Cancel the repeat request. The 27 March scan is good. The site can stop trying to reach the subject. | The subject is called back for nothing. |
| 8 | Homer | Call 8: site 06, Opal Fontenot | 2026-05-15 | 2026-05-15 | 06-004 M6 | Cancel the repeat request and ask the site to withdraw the window deviation. The 30 March scan is good for volume. A repeat would not recover density. | The subject is called back for nothing. |
| 9 | Homer | Call 1: site 05, Arjun Stallworth | 2026-05-15 | 2026-05-15 | All site 05 subjects | BREVA-2 subjects go on ITCT1 only, from today. ITCT2 has never been qualified for the trial. | More scans with density on hold. |
| 10 | Homer | Call 2: site 02, Red Cedar | 2026-05-15 | 2026-05-18 | 02-005 M6 | Cancel the visit on Tuesday 19 May and ask the site to withdraw the deviation. The 8 April scan is good. | The subject travels for a CT that is not needed. |
| 11 | Homer | Call 7: site 03, Jacqueline Harrison | 2026-05-15 | 2026-05-18 | 03-008 D45 | Ask for the 20 April scan to be reconstructed again from raw data: 0.75 mm, B35f, filtered back projection (it was sent as iterative I31f). PCCT3 now keeps raw data 28 days, so the last day is 18 May. Low priority: Day 45 density is not an endpoint. Ask once, do not chase. | Nothing in the endpoints is lost. |
| 12 | Homer | On each Friday call | 2026-05-15 | 2026-05-18 | Sites 01, 02, 03, 04, 05, 07, 08 | Ask the CT lead to open the trial protocol on the console and confirm it sends the thin series in the agreed kernel. Site 01: two of its last four Month 6 scans came as 5 mm only. Sites 02, 04, 05, 07, 08: scans came with the sharp kernel only. Site 03: confirm the restored protocol is the one all … | The next Month 6 scans go wrong in the same way. |
| 13 | Raul | Tracker | 2026-05-18 | 2026-05-18 | All 162 scans | Replace PASS/FAIL with the Volume and Density columns from the Scan review sheet. Enter the corrected series and values (yellow rows on the Values sheet). Close seven of the eight open requests and add two new ones. On the Sites tab: PCCT3 keeps raw data 28 days from 1 March 2026; add ITCT2 as not … | Version 3.0 starts with an out-of-date tracker. |
| 14 | Jeanette | Notice to Tamarack | 2026-05-18 | No fixed limit | 02-003, 02-009; 07-002, 08-004; 05-003, 05-005, 05-006 | Tell the sponsor about these deviations, separately from the memo. Eligibility: 02-003 does not meet the 25.0% limit (22.1%) and 02-009 cannot be confirmed; both have had Day 0 and stay in follow-up. Contrast was given for 07-002 M6 and 08-004 D45. Three scans were done on an unqualified scanner … | Deviations stay unreported. |
| 15 | Heather | Baseline report to site 05 | 2026-05-18 | 2026-05-20 | 05-007 BL | Measure the new STANDARD series and send the baseline report. Do not send the 29.3% LUNG figure. Be ready for a "not met" result: sharp kernels read high in this range. The trend across the 49 scans we have in both kernels puts 29.3% on LUNG at about 17% on STANDARD. | Day 0 on 21 May cannot go ahead. It can move: the 5 May baseline is valid for 60 days, to 4 July. |
| 16 | Jeanette | Memo to Keoni Lucas | 2026-05-15 | 2026-05-20 |   | Send the memo once the radiologist has signed it. His board meets on Thursday 21 May. Do not attach this workbook. | He goes to his board with the old failure count. |
| 17 | Homer | Call 6: site 04, Superior Shore | 2026-05-15 | 2026-05-22 | 04-006 M6 | Book the repeat CT. The site can do any weekday, so ask for Monday 18 or Tuesday 19 May. The window closes on Monday 25 May, which is Memorial Day. Coach the breath-hold with the Section 4 script and send 0.67 mm, kernel B, on the day of the scan. (The 24 April raw data run out on 15 May but are … | The Month 6 pair is lost. |
| 18 | Homer | Call 5: site 08, Platte Bend | 2026-05-15 | 2026-05-22 | 08-003 M6 | Book a repeat CT (new request). The lung bases were cut off and the target lobe is the left lower lobe. The window closes on Saturday 23 May. Scan from above the apices to below both lung bases and send the images the same day. | The Month 6 pair is lost. |
| 19 | Homer | Call 5: site 08, Platte Bend | 2026-05-15 | 2026-05-27 | 08-006 BL | Book a repeat baseline CT (new request), by Friday 22 May if possible. The breath was shallow: 69% of plethysmography TLC. A baseline can only be repeated before Day 0, which is Thursday 28 May. Day 0 waits for our report. If the scan is on 27 May, warn Heather so she can report the same day. | No usable Month 6 pair for this subject, whatever happens later. |
| 20 | Heather | Repeat scans | 2026-05-22 | 2026-05-27 | 04-006 M6, 08-003 M6, 08-006 BL | Check each repeat on the day it arrives. Send the 08-006 baseline report before Day 0 on 28 May. | Too late to fix a problem with the repeat. |
| 21 | Homer | Call 4: site 01, St. Brendan's | 2026-05-15 | 2026-05-27 | 01-006 M6 | Ask for the 27 April scan to be reconstructed again from raw data: 0.75 mm, B35f. Only 5 mm slices were sent. Raw data are deleted after Wednesday 27 May. | The Month 6 pair is lost. |
| 22 | Heather | Corrected baseline reports | 2026-05-22 | No fixed limit | 02-003, 07-001, 08-001 (BL) | Send corrected emphysema scores: 02-003 is 22.1% (not 33.1%), 07-001 is 32.6% (not 40.1%), 08-001 is 50.6% (not 49.8%). The first figures came from the wrong series. | Sites keep the wrong figures. |
| 23 | Homer | Call 6: site 04, Superior Shore; Call 5: site 08, Platte Bend | 2026-05-15 | 2026-05-29 | SSLC\_CT1, PBCT2 | The May phantom scans have not arrived. Ask for them now, so they cover the repeat CTs at both sites. | Density for May scans goes on hold. |
| 24 | Homer | Call 8: site 06, Opal Fontenot | 2026-05-15 | 2026-06-12 | CRHCT\_A | Ask for a lung and air calibration and a new phantom scan by Friday 29 May. Since the tube change on 3 February, foam reads about 13 HU too high and air about 16 HU too high. Water is right, which is why nobody noticed. Ask the site to hold the Month 6 CT for 06-006 (window 12 May to 23 June) until … | Density is lost for 06-006. The scan must be done by 12 June to be in the DSMB data cut. |
| 25 | Homer | Call 1: site 05, Arjun Stallworth | 2026-05-15 | 2026-06-12 | ITCT2 (05-003 M6, 05-005 D45, 05-006 D45) | Ask for a trial phantom scan on ITCT2 by Friday 22 May and the date of any service since March. If it passes and there was no service, density for these three scans can be released. | Density for 05-003 M6 stays out of the 12 June data cut. |
| 26 | Homer | Calls 1, 2, 4, 6, 7 | 2026-05-15 | 2026-06-12 | 01-003 M6; 02-009 BL; 02-004 M6; 03-002 M6; 04-003 M6; 05-002 BL | Raw data are gone for these six. Ask each site to look in its own image archive for a thin series in the agreed kernel from the same day (26 Jan, 21 Apr, 19 Mar, 2 Feb and 2 Mar 2026; 28 Jul 2025). 01-003 matters most because it would restore a volume pair. Answer wanted by Friday 22 May. Do not … | The decisions on the Scan review sheet stand. |
| 27 | Raul | Halvorsen Biostatistics, through Jeanette | 2026-05-29 | 2026-06-12 | All | Send the statistician the updated list of usable scans and the version 3.0 rules before the data cut, because the definition of a usable scan has changed. Update it when the repeats are in. | The data cut uses the old PASS/FAIL status. |
| 28 | Homer | Calls 3, 5 and 6 | 2026-05-15 | No fixed limit | 07-002 M6, 08-004 D45, 04-002 BL | Sites 07 and 08: ask why contrast was given, and remind them the trial CT is non-contrast. At site 07 it was not in the header. Site 04: ask for written confirmation that 04-002 had no contrast at baseline and for the header entry to be corrected. | Our decision does not depend on the answer. |
| 29 | Jeanette | Imaging manual, Sections 2 and 5 | 2026-05-29 | No fixed limit | All sites | Sections 2 and 5 are outside this update but still allow a week to upload and normal deletion of raw data. Ask sites to upload on the day of the scan and to keep raw data until we confirm the scan. | Site 02 can still delete raw data before we see the scan. |

**Sheet: Repeat requests**

| Repeat CT requests |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Decisions on the eight open requests, the two new requests and the five already closed. A repeat must fall inside the visit window (protocol 8.4.2), so a window deviation is not an option. |   |   |   |   |   |   |   |
| Request | Subject | Visit | Status 11 May | Decision | Reason | Action no. | Last date |
| RR-06 | 06-004 | M6 | Open | Cancel | Breath was full (opposite lung +0.7%). Good for volume. Window closed 14 April. | 8 | 2026-05-15 |
| RR-07 | 04-004 | M6 | Open | Cancel | Breath was full (opposite lung +0.3%). Good for volume and density. Window closed 19 April. | 7 | 2026-05-15 |
| RR-08 | 02-005 | M6 | Open | Cancel | Breath was full (opposite lung -0.7%). Good for volume and density. Window closed 3 May. Visit booked Tue 19 May must be cancelled. | 10 | 2026-05-18 |
| RR-09 | 07-007 | D45 | Open | Cancel | Breath was full (opposite lung +1.6%). Good for volume and density. Window closed 24 April. Visit booked Mon 18 May must be cancelled. | 4 | 2026-05-15 |
| RR-10 | 07-005 | M6 | Open | Cancel | The Month 6 scan is good. The baseline was the shallow one (69% of TLC) and it cannot be repeated after Day 0, so a new Month 6 CT fixes nothing. Visit booked Mon 18 May must be cancelled. | 4 | 2026-05-15 |
| RR-11 | 01-009 | D45 | Open | Cancel | Breath was shallow (opposite lung -18.0%), but Day 45 is for valve position and its volume is not an endpoint. A repeat is not justified. | 5 | 2026-05-15 |
| RR-12 | 05-004 | M6 | Open | Cancel | Breath was shallow (opposite lung -16.9%), but he withdrew from further tests on 6 May. The pair is lost. | 6 | 2026-05-15 |
| RR-13 | 04-006 | M6 | Open | Go ahead | Breath was shallow (opposite lung -16.4%). Baseline is good and the window is open until Mon 25 May (Memorial Day). Scan by Fri 22 May with kernel B. | 17 | 2026-05-22 |
| New A | 08-003 | M6 | New | Request | Lung bases cut off and the target lobe is a lower lobe. Baseline is good. Window closes Sat 23 May. Scan by Fri 22 May. | 18 | 2026-05-22 |
| New B | 08-006 | BL | New | Request | Shallow baseline (69% of TLC). Can be repeated only before Day 0 on 28 May. Scan by Fri 22 May if possible. | 19 | 2026-05-27 |
| RR-01 | 06-002 | D45 | Closed | Stay closed | The scan is good for volume and density (opposite lung +2.6%). Change FAIL. | 13 | 2026-05-18 |
| RR-02 | 01-001 | M6 | Closed | Stay closed | The scan is good for volume and density (opposite lung -0.9%). Change FAIL. | 13 | 2026-05-18 |
| RR-03 | 03-006 | D45 | Closed | Stay closed | Breath was shallow (opposite lung -19.6%). Use for valve position only. | 13 | 2026-05-18 |
| RR-04 | 02-002 | M6 | Closed | Stay closed | Breath was shallow (opposite lung -15.6%). The pair is lost. | 13 | 2026-05-18 |
| RR-05 | 07-003 | M6 | Closed | Stay closed | Breath was shallow (opposite lung -16.4%). The pair is lost. | 13 | 2026-05-18 |

**Sheet: Values**

| Values for the tracker |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the segmentation output and scan headers of 11 May. Yellow = the series has changed or the scan had not been started. Where "Density values valid?" is No or Hold, do not report LAA-950 or PD15. The target lobe volume is for the tracker only: do not total, average or compare it (protocol 12.6). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Subject | Visit | Target lobe | Tracker series | Series to use | Kernel (header tag) | Slice (mm) | TLV (mL) | Target lobe volume (mL) | Target lobe LAA-950 (%) | Opposite lung PD15 (HU) | Density values valid? | Opposite lung volume (mL) | Opposite lung change from baseline (%) | Baseline TLV as % of TLC | Trachea mean (HU) |
| 01-001 | BL | RUL | 2 | 2 | B35f | 0.75 | 5826 | 1351 | 34.4 | -945 | Yes | 2663 |   | 87.2 | -990.1 |
| 01-001 | D45 | RUL | 2 | 2 | B35f | 0.75 | 4926 | 215 | 0 | -945 | Yes | 2700 | 1.4 |   | -990.4 |
| 01-001 | M6 | RUL | 2 | 2 | B35f | 0.75 | 4794 | 170 | 0 | -943 | Yes | 2639 | -0.9 |   | -995.5 |
| 01-002 | BL | LUL | 2 | 2 | B35f | 0.75 | 5025 | 1448 | 28.5 | -941 | No | 2475 |   | 70.9 | -989.3 |
| 01-002 | D45 | LUL | 2 | 2 | B35f | 0.75 | 4831 | 252 | 0 | -957 | Yes | 3007 | 21.5 |   | -990.6 |
| 01-002 | M6 | LUL | 2 | 2 | B35f | 0.75 | 4905 | 254 | 0 | -959 | Yes | 3046 | 23.1 |   | -993.5 |
| 01-003 | BL | LLL | 2 | 2 | B35f | 0.75 | 6120 | 1642 | 40.7 | -954 | Yes | 3062 |   | 90.7 | -995 |
| 01-003 | D45 | LLL | 2 | 2 | B35f | 0.75 | 5839 | 1162 | 41.2 | -955 | Yes | 3075 | 0.4 |   | -994.2 |
| 01-003 | M6 | LLL | 2 | 2 | B35f | 5 | 5670 | 1311 | 37.9 | -949 | No | 2988 | -2.4 |   | -993.7 |
| 01-004 | BL | RUL | 2 | 2 | B35f | 0.75 | 5573 | 1281 | 35.3 | -953 | Yes | 2552 |   | 88.6 | -994 |
| 01-004 | D45 | RUL | 2 | 2 | B35f | 0.75 | 5712 | 1330 | 37.3 | -956 | Yes | 2609 | 2.2 |   | -990.9 |
| 01-004 | M6 | RUL | 2 | 2 | B35f | 0.75 | 5601 | 1300 | 35 | -954 | Yes | 2557 | 0.2 |   | -995.1 |
| 01-005 | BL | LUL | 2 | 2 | B35f | 0.75 | 5785 | 1717 | 51.4 | -965 | Yes | 2789 |   | 88.3 | -993.9 |
| 01-005 | D45 | LUL | 2 | 2 | B35f | 0.75 | 5268 | 1090 | 50.7 | -963 | Yes | 2729 | -2.2 |   | -995.5 |
| 01-005 | M6 | LUL | 2 | 2 | B35f | 0.75 | 5278 | 1080 | 50.6 | -964 | Yes | 2740 | -1.8 |   | -992.1 |
| 01-006 | BL | RUL | 2 | 2 | B35f | 0.75 | 7486 | 1725 | 42.6 | -959 | Yes | 3434 |   | 88.2 | -990.7 |
| 01-006 | D45 | RUL | 2 | 2 | B35f | 0.75 | 7083 | 1226 | 43.7 | -958 | Yes | 3399 | -1 |   | -994.3 |
| 01-006 | M6 | RUL | not started | 2 | B35f | 5 | 6944 | 1369 | 41.3 | -954 | Hold | 3336 | -2.9 |   | -991.5 |
| 01-007 | BL | LUL | 2 | 2 | B35f | 0.75 | 6322 | 1850 | 52.9 | -961 | Yes | 3151 |   | 85.3 | -995 |
| 01-007 | D45 | LUL | 2 | 2 | B35f | 0.75 | 6367 | 1853 | 52 | -961 | Yes | 3184 | 1 |   | -993.3 |
| 01-008 | BL | LLL | 2 | 2 | B35f | 0.75 | 7867 | 2130 | 42.5 | -960 | Yes | 3872 |   | 92.6 | -995 |
| 01-008 | D45 | LLL | 2 | 3 | B35f | 0.75 | 7499 | 1457 | 42 | -960 | Yes | 3906 | 0.9 |   | -993.8 |
| 01-009 | BL | RUL | 2 | 2 | B35f | 0.75 | 6418 | 1410 | 54.1 | -961 | Yes | 2934 |   | 86.6 | -989.6 |
| 01-009 | D45 | RUL | 2 | 2 | B35f | 0.75 | 5299 | 1184 | 43.2 | -942 | No | 2406 | -18 |   | -992 |
| 01-010 | BL | LUL | 2 | 2 | B35f | 0.75 | 6085 | 1714 | 42.6 | -954 | Yes | 3026 |   | 88.3 | -990.2 |
| 02-001 | BL | LUL | 2 | 2 | STANDARD | 0.625 | 5154 | 1450 | 39.8 | -956 | Yes | 2613 |   | 90.3 | -991.7 |
| 02-001 | D45 | LUL | 2 | 2 | STANDARD | 0.625 | 4817 | 1025 | 41 | -955 | Yes | 2580 | -1.3 |   | -992.2 |
| 02-001 | M6 | LUL | 2 | 2 | STANDARD | 0.625 | 4814 | 1004 | 38.6 | -954 | Yes | 2580 | -1.3 |   | -990.1 |
| 02-002 | BL | RUL | 2 | 2 | STANDARD | 0.625 | 6653 | 1495 | 50.4 | -963 | Yes | 3110 |   | 86.2 | -991.2 |
| 02-002 | D45 | RUL | 2 | 2 | STANDARD | 0.625 | 6838 | 1521 | 51.6 | -966 | Yes | 3214 | 3.3 |   | -993.8 |
| 02-002 | M6 | RUL | 2 | 2 | STANDARD | 0.625 | 5584 | 1248 | 40.6 | -949 | No | 2624 | -15.6 |   | -989.2 |
| 02-003 | BL | LUL | 2 | 3 | STANDARD | 0.625 | 6674 | 1948 | 22.1 | -939 | Yes | 3293 |   | 89.9 | -991.4 |
| 02-003 | D45 | LUL | 2 | 2 | STANDARD | 0.625 | 6319 | 1262 | 24 | -940 | Yes | 3366 | 2.2 |   | -991.6 |
| 02-003 | M6 | LUL | 2 | 2 | STANDARD | 0.625 | 6128 | 1217 | 21.1 | -937 | Yes | 3255 | -1.2 |   | -990.4 |
| 02-004 | BL | RUL | 2 | 2 | STANDARD | 0.625 | 6755 | 1540 | 52.5 | -962 | Yes | 3086 |   | 88.5 | -991.6 |
| 02-004 | D45 | RUL | 2 | 2 | STANDARD | 0.625 | 6289 | 964 | 51.8 | -962 | Yes | 3049 | -1.2 |   | -993.3 |
| 02-004 | M6 | RUL | 2 | 2 | LUNG | 0.625 | 6469 | 965 | 52 | -992 | No | 3144 | 1.9 |   | -990.6 |
| 02-005 | BL | LUL | 2 | 2 | STANDARD | 0.625 | 5562 | 1634 | 34.4 | -956 | Yes | 2704 |   | 88.8 | -990.6 |
| 02-005 | D45 | LUL | 2 | 2 | STANDARD | 0.625 | 4471 | 362 | 0 | -955 | Yes | 2701 | -0.1 |   | -990.5 |
| 02-005 | M6 | LUL | 2 | 2 | STANDARD | 0.625 | 4406 | 301 | 0 | -955 | Yes | 2685 | -0.7 |   | -993.5 |
| 02-006 | BL | LLL | 2 | 2 | STANDARD | 0.625 | 5267 | 1422 | 50.7 | -961 | Yes | 2586 |   | 87.5 | -990.5 |
| 02-006 | D45 | LLL | 2 | 2 | STANDARD | 0.625 | 5063 | 990 | 50.4 | -962 | Yes | 2641 | 2.1 |   | -994.6 |
| 02-006 | M6 | LLL | not started | 2 | LUNG | 0.625 | 5012 | 967 | 50.4 | -990 | Hold | 2614 | 1.1 |   | -993.9 |
| 02-007 | BL | RUL | 2 | 2 | STANDARD | 0.625 | 5681 | 1230 | 40.7 | -956 | Yes | 2617 |   | 90.9 | -993.3 |
| 02-007 | D45 | RUL | 2 | 2 | LUNG | 0.625 | 5829 | 1259 | 45.4 | -987 | No | 2691 | 2.8 |   | -993.1 |
| 02-008 | BL | LUL | 2 | 2 | STANDARD | 0.625 | 6827 | 2019 | 41.6 | -966 | Yes | 3308 |   | 90.8 | -991.2 |
| 02-008 | D45 | LUL | 2 | 2 | STANDARD | 0.625 | 5985 | 1232 | 42.7 | -965 | No | 3086 | -6.7 |   | -991.4 |
| 02-009 | BL | RUL | 2 | 2 | LUNG | 0.625 | 7016 | 1565 | 30.6 | -955 | No | 3254 |   | 86.6 | -994.5 |
| 03-001 | BL | LUL | 2 | 2 | B35f | 0.75 | 5852 | 1681 | 36.9 | -958 | Yes | 2909 |   | 89.5 | -989.2 |
| 03-001 | D45 | LUL | 2 | 2 | B35f | 0.75 | 5986 | 1744 | 37 | -957 | Yes | 2956 | 1.6 |   | -991.5 |
| 03-001 | M6 | LUL | 2 | 2 | B35f | 0.75 | 5820 | 1689 | 35.9 | -955 | Yes | 2881 | -1 |   | -991.2 |
| 03-002 | BL | LUL | 2 | 2 | B35f | 0.75 | 6402 | 1804 | 49.5 | -963 | Yes | 3173 |   | 90.4 | -992.5 |
| 03-002 | D45 | LUL | 2 | 2 | B35f | 0.75 | 5995 | 1223 | 49.1 | -963 | Yes | 3149 | -0.8 |   | -992.2 |
| 03-002 | M6 | LUL | 2 | 2 | I31f\\3 | 0.75 | 5939 | 1182 | 47.7 | -959 | No | 3136 | -1.2 |   | -989.8 |
| 03-003 | BL | RUL | 2 | 2 | B35f | 0.75 | 6087 | 1415 | 33.5 | -941 | Yes | 2818 |   | 86.1 | -992.4 |
| 03-003 | D45 | RUL | 2 | 2 | B35f | 0.75 | 5863 | 937 | 34.3 | -941 | Yes | 2870 | 1.8 |   | -989.9 |
| 03-003 | M6 | RUL | 2 | 3 | B35f | 0.75 | 5692 | 878 | 33 | -940 | Yes | 2790 | -1 |   | -990.7 |

… (105 more rows and more columns in the original file)

**Sheet: Counts and limits**

| Counts and limits |   |   |   |
|---|---|---|---|
| Month 6 pairs (baseline plus Month 6) | Volume | Density | Subjects |
| Month 6 scans received | 40 | 40 |   |
| Usable now | 31 | 21 |   |
| Can still be rescued | 3 | 5 | Volume: 01-006, 04-006, 08-003. Density: 01-006, 02-006, 04-006, 05-003, 08-003. |
| Lost | 6 | 14 | Volume: 01-002, 01-003, 02-002, 05-004, 07-003, 07-005. |
| Lost, % of received | 0.15 | 0.35 | If all rescues work |
| Lost plus not rescued, % of received | 0.225 | 0.475 | If no rescue works |
| All scans | Number |   |   |
| Scans reviewed | 162 |   |   |
| Marked FAIL on 11 May | 41 |   |   |
| of those, usable for volume | 32 |   |   |
| Marked PASS on 11 May | 115 |   |   |
| of those, not usable for volume | 3 |   |   |
| of those, usable for volume but not density (No or Hold) | 12 |   |   |
| Limits used (manual version 3.0) | Limit |   | What the 162 scans show |
| Baseline breath: TLV as % of plethysmography TLC | 80% or more |   | Full breaths 85 to 93%. Shallow 69 to 71% (four scans). |
| Day 45 and Month 6 breath: opposite lung volume against baseline | within 10% |   | Full breaths -2.9 to +4.3%. Shallow -15.3 to -19.6%. No scan falls near the limit except 08-003 M6 (-10.8%), where the bases are cut off. |
| Contrast: aorta mean | above 80 HU |   | No contrast 32 to 47 HU. Contrast 187 and 231 HU. |
| Calibration: trachea mean | -985 HU or lower |   | Normal -989 to -996 HU. Site 06 since 3 February: -976 to -980 HU. |
| Kernel: trachea SD | 15 to 25 HU |   | Agreed kernel 17 to 21. Sharp 50 to 60. Iterative or 5 mm 9 to 11. |
| Lobe border confidence | 0.80 or more |   | Thin slices 0.88 to 0.97. 5 mm slices 0.58. |
| Effect of kernel, 57 scans measured both ways |   |   | Target lobe volume differs by no more than 0.7%. PD15 is 26 to 30 HU lower with the sharp kernel. |

## Memo\_Keoni\_Lucas\_2026-05-14.docx

[Open the file](output/Memo_Keoni_Lucas_2026-05-14.docx) · Word document, 39 KB

**Nokomis Imaging Core, LLC**

Memo

**To** Keoni Lucas, Director, Clinical Programs, Tamarack Pulmonary, Inc.

**From** Core lab radiologist, Nokomis Imaging Core

**Copy** Jeanette Hudson, Operations

**Date** 14 May 2026

**Subject** BREVA-2: failed CTs and 6-month pairs (your email of 11 May)

**Please do not bring the failed subjects back for another CT.** Most of the failed scans can be used. The main fault was in our checking rule, not in the scans, and we have replaced it. Of the 41 scans we failed, 32 can be used to measure lobe volume.

#### 1. How many 6-month pairs you have

A pair is a usable first CT plus a usable 6-month CT. We had received 40 6-month CTs by 11 May. For lobe volume, the primary endpoint:

|                          | **Pairs** | **Share of 40** |
|--------------------------|-----------|-----------------|
| **Usable now**           | 31        | 77.5%           |
| **Can still be rescued** | 3         | 7.5%            |
| **Lost**                 | 6         | 15.0%           |

**You are at your 15% limit with no room to spare.** If all three rescues work, the loss is 15.0%. If none works, it is 22.5%.

- **Rescue:** one scan needs its images rebuilt from data still stored on the scanner, by 27 May. Two subjects need a repeat CT by 22 May.

- **Lost:** three subjects took too shallow a breath at 6 months and can no longer be rescanned. Two took too shallow a breath at their first CT, which cannot be repeated after Day 0. One scan was sent in slices too thick to measure.

- **Still to come:** one subject who has not reached 6 months also had a shallow first CT and will not give a usable pair.

The secondary endpoint, lung density, is harder hit because it depends on exact scanner settings. Of the same 40 pairs, 21 are usable now, 5 can still be rescued and 14 are lost.

#### 2. What went wrong, and what changes

- **The wrong test for a full breath.** We failed a scan if the lungs as a whole measured more than 10% smaller or larger than at the first CT. But the valves are meant to shrink one lobe, so the lungs can measure smaller after a perfect breath. From Monday 18 May we judge the breath on the lung on the other side from the target lobe. We also now check the breath at the first CT, which we did not do before. Three first CTs we had passed were too shallow.

- **One mark for two questions.** Some image settings spoil density but do not affect lobe volume. We were rejecting those scans for both. Each scan now gets a separate answer for each.

- **We checked too late.** We took two weeks on average. One site's scanner deletes its stored data after a week, and others after 10 to 30 days, so problems that could have been fixed became permanent. We now check every scan by the end of the next working day.

- **Scanner checks were too narrow.** One site's scanner has read air and lung wrongly since a part was replaced in February, and our monthly test did not catch it. This affects density, not volume. The test is now stricter and we are asking the site to recalibrate.

Please do not read the failure count as a sign of how well the treatment is working.

#### 3. Responder rate

I cannot give you this, by arm or overall. Protocol section 12.6 says responder results go only from the independent statistician, Halvorsen Biostatistics, to the Data and Safety Monitoring Board until the database is locked. The sponsor and the core lab may not receive or circulate them. We have not calculated a rate. We also decided which scans to use without considering how much the target lobe had changed. The counts in this memo may be shared with your board.

#### 4. What we need from you

- **Please do not ask sites for extra CTs.** The protocol allows one repeat per visit, inside the visit window, and only at our request. For most failed subjects the window has closed or the scan is already good. We are cancelling seven of the eight repeats now open.

- **Please cover three CTs:** the two 6-month repeats above, and one repeat first CT for a subject whose Day 0 is 28 May. We are arranging all three with the sites.

- **Please let Halvorsen know** that the definition of a usable scan has changed. We will send them the new rules and the updated list before the 12 June data cut.

- **Expect a separate notice from Jeanette** about protocol deviations we found. It includes two subjects who have passed Day 0: one whose emphysema score was below the entry limit, and one whose score we cannot confirm.

We will send you updated counts by Friday 29 May, once the three rescues are settled.

Core lab radiologist: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
