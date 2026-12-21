FINGER LAKES CAREGIVER PANEL (FLCP)
Analysis file, Waves 1 and 2, release v3
Andre Peterson, Data Manager            October 28, 2026

File       FLCP_W1W2_analysis_v3.csv
Layout     One row per caregiver, comma delimited, names in row 1
Cases      314
Variables  49
Codebook   FLCP_codebook_v3.xlsx

W1 interviews   09/15/2025 to 02/27/2026
W2 interviews   03/13/2026 to 10/02/2026

W2 outcome (w2stat)
  1  Interviewed                          249
  2  Refused                               23
  3  Not located                           20
  4  Died or moved to nursing facility     22
     Total                                314

To confirm the file read in correctly (all 314 cases, before any recoding)
  cg_age     mean 62.67
  behav      mean 7.68
  ads_days   mean 1.23, zero for 129 cases

Notes
- Missing codes are negative numbers in every field except w2date, which is
  blank when there was no W2 interview.
- CES-D-10 and support items are as the respondent answered them. Nothing
  has been reversed or totaled. ADL, behavior and burden are scored.
- Three W2 interviews broke off during the CES-D-10. They stay coded
  w2stat = 1 and the unasked items are -8.
- The file is locked. Do not edit it; make recodes in your own syntax.
