# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JONES\_S\_LAO40.dcm

[Open the file](inputs/JONES_S_LAO40.dcm) · DCM file, 194 KB

DCM file (194 KB).

## MMN-P-07\_MUGA\_LAO\_manual\_processing\_rev4.docx

[Open the file](inputs/MMN-P-07_MUGA_LAO_manual_processing_rev4.docx) · Word document, 39 KB

#### Gated Blood Pool (MUGA): LAO Processing, Manual Method

Use when the processing workstation is not available. Any tool that can draw ROIs on raw frames and report pixel count and total counts is fine (ImageJ plus a spreadsheet is what we normally use). Acquisition is in MMN-P-06.

##### 1. Before you draw

- Match patient, MRN, accession and view on the image header to the study log.

- Play the cine. Check septal separation, labeling and gating. Each frame should have at least 200,000 counts.

- If more than 10% of beats were rejected, print the percentage on the result page as an arrhythmia note.

- The last few frames run low on counts when the R-R interval varies. Correct every frame: factor = (mean whole-field counts of frames 1 to 20) / (whole-field counts of that frame). Apply the factor to all ROI counts from that frame.

##### 2. LV regions

- Draw on smoothed frames (9-point spatial, 1-2-1 temporal). Take counts from the unsmoothed frames.

- End diastole (ED) is frame 1. End systole (ES) is the frame with the lowest net LV counts.

- Draw a separate LV region on every frame. One fixed ED region for the whole cycle reads the EF low and is not acceptable.

- Edge is about 50% of the way from background to peak LV counts. An automatic edge is fine as a start. Look at each one and fix it by hand at the septum and the valve plane. Leave out the left atrium, aorta and RV.

##### 3. Background region

- Draw on the ES frame. Crescent 2 to 3 pixels wide, lateral to the LV, about 2 to 5 o'clock, starting about 3 pixels outside the ED edge.

- Keep it off the spleen, the stomach and any vessel. Shorten the crescent if you have to.

- Use one background value per pass: counts per pixel in the region, averaged over the 24 corrected frames.

##### 4. Calculations

- Net LV counts (frame) = corrected LV counts - (background per pixel x LV pixels in that frame).

- LVEF % = (net ED - net ES) / net ED x 100.

- For rates, fit the net LV curve with a Fourier series, 4 harmonics. From the fit: peak ejection rate (PER) and peak filling rate (PFR, early filling) in EDV/s, with net ED counts as EDV; time to end systole (TES) from the R wave in ms; time to peak filling (TPFR) from end systole in ms.

- Phase and amplitude images: first harmonic, pixel by pixel, smoothed frames. Blank the phase image where amplitude is under about 20% of maximum.

##### 5. Second pass

Process each study twice. Start again from scratch for pass 2, LV and background both. If the two LVEFs are within 5 points, report the mean. If not, do a third pass and report the mean of the closest two, and say so on the page. PER, PFR, TES and TPFR are also means of the passes used.

##### 6. Reference values and trend

| Measure | Reference                       | Report as     |
|---------|---------------------------------|---------------|
| LVEF    | 50% or higher                   | whole number  |
| PER     | 2.5 EDV/s or higher             | one decimal   |
| PFR     | 2.5 EDV/s or higher             | one decimal   |
| TES     | no reference range, report only | nearest 10 ms |
| TPFR    | 180 ms or less                  | nearest 10 ms |

- Trend against earlier MUGAs only. Baseline is the first MUGA in our history file. List other modalities as history, do not calculate a change from them.

- SIGNIFICANT DROP: LVEF down 10 points or more from baseline AND now below 50%. Put the words in a box at the top of the page and put that study first in the packet. The reading physician calls the ordering office.

- All other studies follow in accession order.

##### 7. Result page (one page per patient, PDF)

- Header: patient name, DOB, MRN, accession, study date, ordering provider, indication.

- Technique line: net activity, labeling method, view angle, heart rate, rhythm, R-R window, beats accepted and rejected.

- ED and ES images with the LV regions and the background region showing. Phase and amplitude images.

- LV volume curve, all 24 frames, as % of ED, with the Fourier fit. ED and ES marked.

- LVEF (mean and each pass), PER, PFR, TES, TPFR, with reference values.

- Earlier LVEFs with dates, and the change from baseline and from the last study.

- Tech comments on quality only. Leave wall motion and the impression blank for the reading physician, with a signature line.

- Processed by, and date.

##### 8. Processing record (Excel)

One workbook per clinic day, one sheet per patient. By frame: time, whole-field counts, correction factor, and for each pass LV pixels, LV counts, background per pixel, net counts and % of ED. Formulas stay live from the ROI readings through to LVEF. First sheet is a summary of all patients.

## PHILLIPS\_J\_LAO50.dcm

[Open the file](inputs/PHILLIPS_J_LAO50.dcm) · DCM file, 194 KB

DCM file (194 KB).

## TIDWELL\_J\_LAO45.dcm

[Open the file](inputs/TIDWELL_J_LAO45.dcm) · DCM file, 194 KB

DCM file (194 KB).

## WEBER\_M\_LAO45.dcm

[Open the file](inputs/WEBER_M_LAO45.dcm) · DCM file, 194 KB

DCM file (194 KB).

## coach1\_study\_log\_2026-12-10.xlsx

[Open the file](inputs/coach1_study_log_2026-12-10.xlsx) · Excel workbook, 7 KB

**Sheet: 12-10-2026**

| Monview Mobile Nuclear, LLC - Coach 1 Daily Study Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Thursday 12/10/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Chartiers Creek Hematology Oncology, Bridgeville PA (lot, coach pad 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tech | G. Herrera CNMT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Camera | Single head LFOV, LEHR, 64x64, zoom 2.0, Tc-99m 140 keV +/-10% |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Daily QC | Co-57 flood 06:55 - integral 3.1%, differential 2.2%, pass. Dose cal constancy Cs-137 pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Protocol | Gated blood pool, rest. Modified in vivo RBC label: cold PYP IV, then Tc-99m pertechnetate incubated with patient blood in shielded syringe 10 min. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accession | Patient | MRN | DOB | Sex | Ht cm | Wt kg | Ordered by | Indication | Cold PYP time | Assay mCi | Assay time | Residual mCi | Net mCi | Inj time | Inj site |
| MN26-1210-01 | Tidwell, Janet | MMN-04417 | 1971-03-22 | F | 163 | 71.2 | O. Hansen CRNP | R breast CA, HER2+. Trastuzumab/pertuzumab, 9 mo. Next infusion 12/15. | 07:48 | 25.4 | 08:11 | 0.9 | 24.5 | 08:14 | R AC |
| MN26-1210-02 | Jones, Silvia | MMN-04502 | 1983-09-07 | F | 170 | 64 | O. Hansen CRNP | L breast CA. AC x4 complete, on weekly paclitaxel. | 08:44 | 24.1 | 09:06 | 0.6 | 23.5 | 09:09 | R AC |
| MN26-1210-03 | Weber, Marvin | MMN-04688 | 1958-06-14 | M | 180 | 113.4 | O. Hansen CRNP | DLBCL. Baseline before R-CHOP, starts 12/17. Echo windows poor. | 09:42 | 28.6 | 10:05 | 1.1 | 27.5 | 10:08 | L AC |
| MN26-1210-04 | Phillips, Jonathan | MMN-03975 | 1949-02-28 | M | 175 | 82.6 | O. Hansen CRNP | CLL on ibrutinib. Hx ant MI 2014, known low EF. Routine recheck. | 12:19 | 25 | 12:42 | 0.8 | 24.2 | 12:45 | R forearm |
| ANT and LLAT (16 fr) also done on all four and pushed to PACS for Dr. Woods. LAO raw exported for processing, see manifest. GH 15:45 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## export\_manifest.txt

[Open the file](inputs/export_manifest.txt) · text, 1 KB

```
COACH1 ACQUISITION STATION - DICOM EXPORT
Export run : 12/10/2026 15:42   Operator: GH
Format     : DICOM NM, Explicit VR Little Endian, uncompressed
Image      : 64 x 64 x 24 frames, 16-bit unsigned, low byte first, 4.42 mm pixel
Image block: last 196608 bytes of each file (frame 1 first, row by row from top left)
Frame 1 starts at the R wave. Patient right is on image left.
Counts are raw. No smoothing, no uniform time correction applied on export.

File                      Patient ID  Accession      View      HR  RR ms   ms/fr   Acc   Rej  Total kct
-------------------------------------------------------------------------------------------------------
TIDWELL_J_LAO45.dcm       MMN-04417   MN26-1210-01   LAO 45    74    811   33.78   724    16       6205
JONES_S_LAO40.dcm         MMN-04502   MN26-1210-02   LAO 40    68    882   36.76   672     8       6407
WEBER_M_LAO45.dcm         MMN-04688   MN26-1210-03   LAO 45    81    741   30.86   939    33       6339
PHILLIPS_J_LAO50.dcm      MMN-03975   MN26-1210-04   LAO 50    71    845   35.21   743   109       6072

4 files. ANT and LLAT views not in this export (sent direct to PACS).
```

## prior\_LVEF\_history.csv

[Open the file](inputs/prior_LVEF_history.csv) · CSV table, 1 KB

| MRN | Patient | Study Date | Accession | Study | Where | LVEF % | PFR EDV/s | Processing | Comment |
|---|---|---|---|---|---|---|---|---|---|
| MMN-03975 | PHILLIPS, JONATHAN | 12/11/2025 | MN25-1211-03 | MUGA rest | Monview | 40 | 1.5 | workstation | Baseline. PVCs. Anteroseptal/apical hypokinesis per Dr. Woods |
| MMN-03975 | PHILLIPS, JONATHAN | 06/11/2026 | MN26-0611-05 | MUGA rest | Monview | 38 | 1.4 | workstation | No sig change |
| MMN-04417 | TIDWELL, JANET | 03/12/2026 | MN26-0312-02 | MUGA rest | Monview | 64 | 3.0 | workstation | Baseline, pre trastuzumab |
| MMN-04417 | TIDWELL, JANET | 06/11/2026 | MN26-0611-01 | MUGA rest | Monview | 62 | 2.9 | workstation |   |
| MMN-04417 | TIDWELL, JANET | 09/10/2026 | MN26-0910-02 | MUGA rest | Monview | 58 | 2.6 | workstation | 6 mo. Within 10 of baseline |
| MMN-04502 | JONES, SILVIA | 07/16/2026 | MN26-0716-04 | MUGA rest | Monview | 65 | 3.3 | workstation | Baseline, pre AC |
| MMN-04502 | JONES, SILVIA | 10/15/2026 | MN26-1015-01 | MUGA rest | Monview | 64 | 3.2 | manual | Passes 63 / 65 |
| MMN-04688 | WEBER, MARVIN | 07/22/2026 |   | Echo (TTE) | outside, per referral | 55-60 (visual) |   | n/a | Technically limited. No prior MUGA |
