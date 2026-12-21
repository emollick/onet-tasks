# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LANTERN\_DQ\_Rules\_v1.1.xlsx

[Open the file](inputs/LANTERN_DQ_Rules_v1.1.xlsx) · Excel workbook, 13 KB

**Sheet: Read me**

| LANTERN custom data quality rules |   |
|---|---|
| Study | LANTERN, lung cancer screening navigation study (HRLI-2025-01) |
| Version | 1.1, 22 May 2025 |
| Written by | Kavita Moretti |
| Loaded in REDCap by | Jacob Choi, 27 May 2025 |
| How we write them |   |
| True means a problem | The logic describes the discrepancy. When it is true, REDCap lists the record. |
| What we leave out | REDCap's built-in rules A to H already catch blank required fields, values outside the dictionary range, values in hidden fields and wrong calculated values. Jacob runs those every week, so custom rules don't repeat them. |
| Blanks | A custom rule stays quiet when a field it needs is blank, unless the blank is the problem. |
| Rule ID | Study, form, number. The REDCap rule name starts with the ID. |
| Type | Query: the entry is wrong or breaks the protocol, and the site has to fix or explain it. Confirm: possible but unusual, and the site only needs to say yes it's right. |
| Real time | y for Query rules whose fields are all on the form being saved. n for everything else, including all Confirm rules. Those run in Jacob's weekly batch. |
| Events | Put the unique event name in front of any field that isn't in the event being checked. On a repeating form, a field with nothing in front is read from the current entry. |
| Message to site | Short, names the fields to look at, doesn't suggest the answer. |
| Testing | Every rule gets at least one case that should fire and one that shouldn't. Use the dummy records where they cover it (D-nn). Made-up cases are numbered X-nn. |
| Upload file | Same IDs, names, logic and real-time setting as the Rules tab, in REDCap's three-column layout. |

**Sheet: Rules**

| Rule ID | Form(s) | Event(s) | Rule name | What it catches | Source | Type | Logic | Real time | Message to site |
|---|---|---|---|---|---|---|---|---|---|
| LN-CS-01 | Consent | Screening | Screening done before consent | Screening visit date is earlier than the consent date. | Protocol 4.1 | Query | \[icf\_date\] &lt;&gt; "" and \[scr\_date\] &lt;&gt; "" and datediff(\[icf\_date\],\[scr\_date\],"d","ymd",true) &lt; 0 | y | Screening date is before the consent date. Please check both dates against the source. |
| LN-EL-01 | Eligibility; Consent | Screening | Age answer disagrees with age | Inclusion 1 (age 50 to 80) does not match the calculated age, in either direction. | Protocol 3.1 #1 | Query | \[age\] &lt;&gt; "" and ((\[in\_age\] = "1" and (\[age\] &lt; 50 or \[age\] &gt; 80)) or (\[in\_age\] = "0" and \[age\] &gt;= 50 and \[age\] &lt;= 80)) | n | Inclusion 1 does not agree with the age at consent. Please check date of birth, consent date and the answer. |
| LN-EL-02 | Eligibility; Smoking | Screening | Pack-year answer disagrees with history | Inclusion 2 (20 pack-years or more) does not match calculated pack-years, in either direction. | Protocol 3.1 #2 | Query | \[pack\_years\] &lt;&gt; "" and ((\[in\_pack\] = "1" and \[pack\_years\] &lt; 20) or (\[in\_pack\] = "0" and \[pack\_years\] &gt;= 20)) | n | Inclusion 2 does not agree with the smoking history. Please check both. |
| LN-EL-03 | Eligibility | Screening | Eligible with an unmet criterion | Marked eligible although an inclusion is No or an exclusion is Yes. | Protocol 3.3 | Query | \[eligible\] = "1" and (\[in\_age\] = "0" or \[in\_pack\] = "0" or \[in\_quit\] = "0" or \[ex\_cancer\] = "1" or \[ex\_ct12m\] = "1") | y | Participant is marked eligible but at least one criterion is not met. Please review the criteria and the decision. |
| LN-CT-01 | CT result; Eligibility | First CT | CT done, not eligible | First CT has a date but the participant is not marked eligible. | Protocol 3.3 | Query | \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and \[screening\_arm\_1\]\[eligible\] &lt;&gt; "1" | n | A study CT is recorded for a participant who is not marked eligible. Please check the eligibility decision. |
| LN-CT-02 | CT result; Consent | First CT | First CT outside 60 days | First CT is before consent or more than 60 days after it. | Protocol 5.2 | Query | \[screening\_arm\_1\]\[icf\_date\] &lt;&gt; "" and \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and (datediff(\[screening\_arm\_1\]\[icf\_date\],\[ct\_1\_arm\_1\]\[ct\_date\],"d","ymd",true) &lt; 0 or datediff(\[screening\_arm\_1\]\[icf\_date\],\[ct\_1\_arm\_1\]\[ct\_date\],"d","ymd",true) &gt; 60) | n | First CT is outside the 0 to 60 day window from consent. Please confirm the date, or record a deviation. |
| LN-CT-03 | CT result | First CT, Month 12 | Nodule size and category disagree | Lung-RADS 1 is recorded with a nodule measurement. | Protocol 5.3 | Query | \[ct\_lungrads\] = "1" and \[ct\_nodule\_mm\] &lt;&gt; "" and \[ct\_nodule\_mm\] &gt; 0 | y | Lung-RADS category 1 is recorded together with a nodule size. Please check both against the radiology report. |
| LN-CT-04 | CT result | First CT, Month 12 | Large nodule | Largest nodule is over 40 mm. | Dr. Alexander, 12 May 2025 | Confirm | \[ct\_nodule\_mm\] &lt;&gt; "" and \[ct\_nodule\_mm\] &gt; 40 | n | Nodule size is larger than expected. Please confirm the value and that it is in millimeters. |
| LN-FU-01 | CT result | First CT, Month 12 | Month 12 CT outside window | Month 12 CT is not 335 to 395 days after the first CT. | Protocol 5.2 | Query | \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and \[month\_12\_arm\_1\]\[ct\_date\] &lt;&gt; "" and (datediff(\[ct\_1\_arm\_1\]\[ct\_date\],\[month\_12\_arm\_1\]\[ct\_date\],"d","ymd",true) &lt; 335 or datediff(\[ct\_1\_arm\_1\]\[ct\_date\],\[month\_12\_arm\_1\]\[ct\_date\],"d","ymd",true) &gt; 395) | n | Month 12 CT is outside its window. Please confirm the date, or record a deviation. |
| LN-FU-02 | Smoking update | Month 12 | Pack-years went down | Month 12 pack-years are lower than at screening. | B. Fontenot, 14 May 2025 | Query | \[screening\_arm\_1\]\[pack\_years\] &lt;&gt; "" and \[month\_12\_arm\_1\]\[pack\_years\_12\] &lt;&gt; "" and \[month\_12\_arm\_1\]\[pack\_years\_12\] &lt; \[screening\_arm\_1\]\[pack\_years\] | n | Pack-years at Month 12 are lower than at screening. Please check both entries. |
| LN-NC-01 | Navigator contact (repeating) | Logs | Contact before consent | A navigator contact is dated before consent. | Protocol 4.1 | Query | \[nc\_date\] &lt;&gt; "" and \[screening\_arm\_1\]\[icf\_date\] &lt;&gt; "" and datediff(\[screening\_arm\_1\]\[icf\_date\],\[nc\_date\],"d","ymd",true) &lt; 0 | n | This contact is dated before consent. Please check the date. |
| LN-NC-02 | Navigator contact (repeating) | Logs | Long call | Contact lasted more than 90 minutes. | B. Fontenot, 14 May 2025 | Confirm | \[nc\_minutes\] &lt;&gt; "" and \[nc\_minutes\] &gt; 90 | n | Contact time is over 90 minutes. Please confirm. |
| LN-DX-01 | Diagnosis | Logs | Diagnosis before first CT | Lung cancer diagnosis date is earlier than the first CT. | Protocol 6.1 | Query | \[logs\_arm\_1\]\[dx\_date\] &lt;&gt; "" and \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and datediff(\[ct\_1\_arm\_1\]\[ct\_date\],\[logs\_arm\_1\]\[dx\_date\],"d","ymd",true) &lt; 0 | n | Diagnosis date is before the first study CT. Please check both dates. |

**Sheet: Test results**

| Rule ID | Record | Event / entry | Values | Expected | Result | Pass / Fail | Tested by | Date |
|---|---|---|---|---|---|---|---|---|
| LN-CS-01 | D-03 | Screening | icf\_date 2025-03-12; scr\_date 2025-03-10 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-CS-01 | D-01 | Screening | icf\_date 2025-03-04; scr\_date 2025-03-04 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-EL-01 | D-04 | Screening | age 49; in\_age 1 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-EL-01 | X-01 | Screening | age 80; in\_age 0 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-EL-01 | D-02 | Screening | age 50; in\_age 1 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-EL-01 | D-06 | Screening | age 80; in\_age 1 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-EL-02 | D-05 | Screening | pack\_years 18.5; in\_pack 1 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-EL-02 | D-02 | Screening | pack\_years 20; in\_pack 1 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-EL-03 | D-07 | Screening | eligible 1; ex\_ct12m 1 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-EL-03 | D-01 | Screening | eligible 1; all inclusions 1, all exclusions 0 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-CT-01 | X-02 | First CT | ct\_date 2025-04-02; eligible 0 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-CT-01 | D-01 | First CT | ct\_date 2025-03-25; eligible 1 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-CT-02 | D-08 | First CT | icf\_date 2025-03-18; ct\_date 2025-05-19 (62 days) | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-CT-02 | X-03 | First CT | icf\_date 2025-03-18; ct\_date 2025-03-17 (-1 day) | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-CT-02 | D-06 | First CT | icf\_date 2025-03-11; ct\_date 2025-05-10 (60 days) | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-CT-03 | D-05 | First CT | ct\_lungrads 1; ct\_nodule\_mm 7 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-CT-03 | D-02 | First CT | ct\_lungrads 2; ct\_nodule\_mm 4 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-CT-04 | X-04 | First CT | ct\_nodule\_mm 60 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-CT-04 | D-08 | First CT | ct\_nodule\_mm 31 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-FU-01 | X-05 | Month 12 | First CT 2025-03-25; Month 12 CT 2026-04-30 (401 days) | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-FU-01 | X-06 | Month 12 | First CT 2025-03-25; Month 12 CT 2026-02-23 (335 days) | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-FU-02 | X-07 | Month 12 | pack\_years 42; pack\_years\_12 24 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-FU-02 | X-06 | Month 12 | pack\_years 32; pack\_years\_12 32 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-NC-01 | D-03 | Logs, contact 1 | icf\_date 2025-03-12; nc\_date 2025-03-07 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-NC-01 | D-01 | Logs, contact 1 | icf\_date 2025-03-04; nc\_date 2025-03-04 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-NC-02 | D-06 | Logs, contact 2 | nc\_minutes 150 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-NC-02 | D-01 | Logs, contact 1 | nc\_minutes 25 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |
| LN-DX-01 | X-08 | Logs | ct\_date 2025-04-02; dx\_date 2025-03-28 | Fires | Fires | Pass | KM | 2025-05-21 |
| LN-DX-01 | D-08 | Logs | ct\_date 2025-05-19; dx\_date 2025-06-17 | Does not fire | Does not fire | Pass | KM | 2025-05-21 |

**Sheet: Dummy record hits**

| Record | Rule ID | Rule name | Event / entry | Values |
|---|---|---|---|---|
| D-01 | none |   |   |   |
| D-02 | none |   |   |   |
| D-03 | LN-CS-01 | Screening done before consent | Screening | icf\_date 2025-03-12; scr\_date 2025-03-10 |
| D-03 | LN-NC-01 | Contact before consent | Logs, contact 1 | icf\_date 2025-03-12; nc\_date 2025-03-07 |
| D-04 | LN-EL-01 | Age answer disagrees with age | Screening | age 49; in\_age 1 |
| D-05 | LN-CT-03 | Nodule size and category disagree | First CT | ct\_lungrads 1; ct\_nodule\_mm 7 |
| D-05 | LN-EL-02 | Pack-year answer disagrees with history | Screening | pack\_years 18.5; in\_pack 1 |
| D-06 | LN-NC-02 | Long call | Logs, contact 2 | nc\_minutes 150 |
| D-07 | LN-EL-03 | Eligible with an unmet criterion | Screening | eligible 1; ex\_ct12m 1 |
| D-08 | LN-CT-02 | First CT outside 60 days | First CT | icf\_date 2025-03-18; ct\_date 2025-05-19 (62 days) |

**Sheet: Change log**

| Version | Date | By | Change |
|---|---|---|---|
| 1.0 | 2025-05-09 | KM | First version, 11 rules |
| 1.1 | 2025-05-22 | KM | Added LN-CT-04 (Dr. Alexander) and LN-FU-02 (Benjamin). LN-NC-02 limit raised from 60 to 90 minutes (Benjamin). Retested all 13 rules. |

## LANTERN\_DataQualityRules\_upload.csv

[Open the file](inputs/LANTERN_DataQualityRules_upload.csv) · CSV table, 2 KB

| rule\_name | rule\_logic | real\_time\_execution |
|---|---|---|
| LN-CS-01 Screening done before consent | \[icf\_date\] &lt;&gt; "" and \[scr\_date\] &lt;&gt; "" and datediff(\[icf\_date\],\[scr\_date\],"d","ymd",true) &lt; 0 | y |
| LN-EL-01 Age answer disagrees with age | \[age\] &lt;&gt; "" and ((\[in\_age\] = "1" and (\[age\] &lt; 50 or \[age\] &gt; 80)) or (\[in\_age\] = "0" and \[age\] &gt;= 50 and \[age\] &lt;= 80)) | n |
| LN-EL-02 Pack-year answer disagrees with history | \[pack\_years\] &lt;&gt; "" and ((\[in\_pack\] = "1" and \[pack\_years\] &lt; 20) or (\[in\_pack\] = "0" and \[pack\_years\] &gt;= 20)) | n |
| LN-EL-03 Eligible with an unmet criterion | \[eligible\] = "1" and (\[in\_age\] = "0" or \[in\_pack\] = "0" or \[in\_quit\] = "0" or \[ex\_cancer\] = "1" or \[ex\_ct12m\] = "1") | y |
| LN-CT-01 CT done, not eligible | \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and \[screening\_arm\_1\]\[eligible\] &lt;&gt; "1" | n |
| LN-CT-02 First CT outside 60 days | \[screening\_arm\_1\]\[icf\_date\] &lt;&gt; "" and \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and (datediff(\[screening\_arm\_1\]\[icf\_date\],\[ct\_1\_arm\_1\]\[ct\_date\],"d","ymd",true) &lt; 0 or datediff(\[screening\_arm\_1\]\[icf\_date\],\[ct\_1\_arm\_1\]\[ct\_date\],"d","ymd",true) &gt; 60) | n |
| LN-CT-03 Nodule size and category disagree | \[ct\_lungrads\] = "1" and \[ct\_nodule\_mm\] &lt;&gt; "" and \[ct\_nodule\_mm\] &gt; 0 | y |
| LN-CT-04 Large nodule | \[ct\_nodule\_mm\] &lt;&gt; "" and \[ct\_nodule\_mm\] &gt; 40 | n |
| LN-FU-01 Month 12 CT outside window | \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and \[month\_12\_arm\_1\]\[ct\_date\] &lt;&gt; "" and (datediff(\[ct\_1\_arm\_1\]\[ct\_date\],\[month\_12\_arm\_1\]\[ct\_date\],"d","ymd",true) &lt; 335 or datediff(\[ct\_1\_arm\_1\]\[ct\_date\],\[month\_12\_arm\_1\]\[ct\_date\],"d","ymd",true) &gt; 395) | n |
| LN-FU-02 Pack-years went down | \[screening\_arm\_1\]\[pack\_years\] &lt;&gt; "" and \[month\_12\_arm\_1\]\[pack\_years\_12\] &lt;&gt; "" and \[month\_12\_arm\_1\]\[pack\_years\_12\] &lt; \[screening\_arm\_1\]\[pack\_years\] | n |
| LN-NC-01 Contact before consent | \[nc\_date\] &lt;&gt; "" and \[screening\_arm\_1\]\[icf\_date\] &lt;&gt; "" and datediff(\[screening\_arm\_1\]\[icf\_date\],\[nc\_date\],"d","ymd",true) &lt; 0 | n |
| LN-NC-02 Long call | \[nc\_minutes\] &lt;&gt; "" and \[nc\_minutes\] &gt; 90 | n |
| LN-DX-01 Diagnosis before first CT | \[logs\_arm\_1\]\[dx\_date\] &lt;&gt; "" and \[ct\_1\_arm\_1\]\[ct\_date\] &lt;&gt; "" and datediff(\[ct\_1\_arm\_1\]\[ct\_date\],\[logs\_arm\_1\]\[dx\_date\],"d","ymd",true) &lt; 0 | n |

## RE\_RIDGE\_anything\_you\_want\_checked.eml

[Open the file](inputs/RE_RIDGE_anything_you_want_checked.eml) · email, 3 KB

```
From: Benjamin Fontenot <bfontenot@hellgatelung.org>
To: Kathryn Alexander <kalexander@hellgatelung.org>, Heather Austin <haustin@hellgatelung.org>
Cc: Kavita Moretti <kmoretti@hellgatelung.org>
Date: Fri, 09 Oct 2026 15:42:00 -0600
Subject: RE: RIDGE - anything you want checked beyond the protocol?

Agree with all of Kathryn's. Mine:

1. The walk test is the primary endpoint, so the distance has to add up from
   the laps. Allow 1 m either way for rounding. Same for the spirometry
   ratio against FEV1/FVC: allow 0.01, since the printout only gives two
   decimals.

2. Have the site confirm big changes. These are all "more than", in either
   direction:
     - walk distance: 150 m from the baseline value, at Week 8 or Week 26
     - post-bronchodilator FEV1: 0.40 L, screening to Week 8
     - CAT total: 15 points from baseline, at any later visit
     - weight: 10% of the screening weight, at any later visit

3. Stratum has to match the screening mMRC. I got burned by this on the last
   trial.

4. Out-of-window visits stay in the primary analysis but I drop them in the
   sensitivity analysis, so I need every one flagged, including the
   screening-to-baseline gap.

5. Tablet totals are running totals, so Week 8 can't be lower than Week 4.
   And the tablet only allows one session a day, 45 minutes tops, so totals
   above that mean somebody mistyped. Day 0 counts as a day.

Ben


-----Original Message-----
From: Kathryn Alexander
Sent: Friday, October 9, 2026 11:20 AM
To: Heather Austin; Benjamin Fontenot
Cc: Kavita Moretti
Subject: RE: RIDGE - anything you want checked beyond the protocol?

Hi both,

Mostly I want the eligibility answers checked against the actual numbers. On
LANTERN we had people ticked "yes" for things their own data said no to.

For safety: hospitalized exacerbations have to be on the AE form too, and
exacerbation severity has to follow the definition in 7.3. We had coordinators
grading by how sick the person looked.

Fatal events need to hang together: grade, outcome, the reason it was serious,
and the End of Study form.

SAE reporting: we only collect dates, so same day or next calendar day is fine.

Two things I do NOT want queried. Borg lower after the walk than before: it
happens, leave it. And low SpO2 during the walk is expected in this group. The
only one I care about is below 80% with the test not stopped.

Thanks,
Kathryn


-----Original Message-----
From: Heather Austin
Sent: Thursday, October 8, 2026 4:05 PM
To: Kathryn Alexander; Benjamin Fontenot
Cc: Kavita Moretti
Subject: RIDGE - anything you want checked beyond the protocol?

Hi you two,

Kavita's going to write the RIDGE data quality rules next week. The protocol
covers most of it. Is there anything else you want flagged, or any limits you
want us to use? A quick reply is plenty.

Heather
```

## RIDGE\_DATA\_2026-10-09\_1417.csv

[Open the file](inputs/RIDGE_DATA_2026-10-09_1417.csv) · CSV table, 25 KB

| record\_id | redcap\_event\_name | redcap\_repeat\_instrument | redcap\_repeat\_instance | site | icf\_date | icf\_version | icf\_copy | scr\_date | dob | age\_consent | sex | ethnicity | race\_\_\_1 | race\_\_\_2 | race\_\_\_3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | screening\_arm\_1 |   |   | 1 | 2026-01-14 | 2 | 1 | 2026-01-14 | 1958-06-03 | 67 | 1 | 2 | 0 | 0 | 0 |
| T-01 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-01 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-01 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-01 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-01 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-01 | logs\_arm\_1 | adverse\_event | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| T-02 | screening\_arm\_1 |   |   | 2 | 2026-01-20 | 2 | 1 | 2026-01-21 | 1951-11-17 | 74 | 2 | 2 | 0 | 0 | 0 |
| T-02 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-02 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-02 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-02 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-02 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-02 | logs\_arm\_1 | exacerbation | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| T-03 | screening\_arm\_1 |   |   | 3 | 2026-01-28 | 2 | 1 | 2026-01-28 | 1986-04-19 | 39 | 1 | 2 | 1 | 0 | 0 |
| T-03 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-03 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-03 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-03 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-03 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-04 | screening\_arm\_1 |   |   | 4 | 2026-01-29 | 2 | 1 | 2026-01-29 | 1962-09-30 | 63 | 2 | 2 | 0 | 0 | 0 |
| T-04 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-04 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-04 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-04 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-04 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-05 | screening\_arm\_1 |   |   | 1 | 2026-02-03 | 2 | 1 | 2026-02-03 | 1965-01-08 | 61 | 1 | 1 | 0 | 0 | 0 |
| T-05 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-05 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-05 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-05 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-05 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-06 | screening\_arm\_1 |   |   | 2 | 2026-02-04 | 2 | 1 | 2026-02-04 | 1955-03-26 | 70 | 1 | 2 | 0 | 0 | 0 |
| T-06 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-06 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-06 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-06 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-06 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-06 | logs\_arm\_1 | adverse\_event | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| T-06 | logs\_arm\_1 | adverse\_event | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| T-07 | screening\_arm\_1 |   |   | 3 | 2026-01-15 | 2 | 1 | 2026-01-15 | 1986-01-15 | 40 | 2 | 2 | 0 | 1 | 0 |
| T-07 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-07 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-07 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-07 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-07 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-07 | logs\_arm\_1 | adverse\_event | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| T-08 | screening\_arm\_1 |   |   | 4 | 2026-02-10 | 2 | 1 | 2026-02-10 | 1970-07-21 | 55 | 1 | 9 | 0 | 0 | 0 |
| T-08 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-09 | screening\_arm\_1 |   |   | 1 | 2026-02-11 | 2 | 1 | 2026-02-11 | 1960-12-02 | 65 | 2 | 2 | 1 | 0 | 0 |
| T-09 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-09 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-09 | week\_8\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-09 | week\_26\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-09 | logs\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-09 | logs\_arm\_1 | adverse\_event | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| T-10 | screening\_arm\_1 |   |   | 2 | 2026-02-18 | 2 | 1 | 2026-02-17 | 1957-05-14 | 68 | 1 | 2 | 0 | 0 | 0 |
| T-10 | baseline\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| T-10 | week\_4\_arm\_1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (34 more rows and more columns in the original file)

## RIDGE\_DataDictionary\_2026-10-08.csv

[Open the file](inputs/RIDGE_DataDictionary_2026-10-08.csv) · CSV table, 15 KB

| Variable / Field Name | Form Name | Section Header | Field Type | Field Label | Choices, Calculations, OR Slider Labels | Field Note | Text Validation Type OR Show Slider Number | Text Validation Min | Text Validation Max | Identifier? | Branching Logic (Show field only if...) | Required Field? | Custom Alignment | Question Number (surveys only) | Matrix Group Name |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| record\_id | consent\_screening |   | text | Participant ID |   | Site number, dash, three digits (e.g. 02-014). Dev records use T-nn. |   |   |   |   |   |   |   |   |   |
| site | consent\_screening |   | dropdown | Site | 1, Missoula \| 2, Hamilton \| 3, Polson \| 4, Dillon |   |   |   |   |   |   | y |   |   |   |
| icf\_date | consent\_screening | Consent | text | Date consent signed |   |   | date\_ymd | 2026-01-01 | today |   |   | y |   |   |   |
| icf\_version | consent\_screening |   | dropdown | Consent form version signed | 1, v1.0 (21 Jul 2026) \| 2, v2.0 (14 Sep 2026) |   |   |   |   |   |   | y |   |   |   |
| icf\_copy | consent\_screening |   | yesno | Signed copy given to participant? |   |   |   |   |   |   |   | y |   |   |   |
| scr\_date | consent\_screening | Screening visit | text | Date of screening visit |   | Date the screening procedures were done | date\_ymd | 2026-01-01 | today |   |   | y |   |   |   |
| dob | consent\_screening | Demographics | text | Date of birth |   |   | date\_ymd | 1926-01-01 | 1996-12-31 | y |   | y |   |   |   |
| age\_consent | consent\_screening |   | calc | Age at consent (years) | rounddown(datediff(\[dob\],\[icf\_date\],"y"),0) |   |   |   |   |   |   |   |   |   |   |
| sex | consent\_screening |   | radio | Sex at birth | 1, Female \| 2, Male |   |   |   |   |   |   | y |   |   |   |
| ethnicity | consent\_screening |   | radio | Ethnicity | 1, Hispanic or Latino \| 2, Not Hispanic or Latino \| 9, Not reported |   |   |   |   |   |   | y |   |   |   |
| race | consent\_screening |   | checkbox | Race (check all that apply) | 1, American Indian or Alaska Native \| 2, Asian \| 3, Black or African American \| 4, Native Hawaiian or Pacific Islander \| 5, White \| 9, Not reported |   |   |   |   |   |   | y |   |   |   |
| home\_conn | consent\_screening |   | radio | Home connection for the tablet | 1, Broadband \| 2, Cellular data \| 0, None |   |   |   |   |   |   | y |   |   |   |
| copd\_dx\_year | medical\_history | COPD | text | Year COPD first diagnosed |   |   | integer | 1960 | 2026 |   |   | y |   |   |   |
| exac\_12m\_n | medical\_history |   | text | Treated exacerbations in the 12 months before consent (number) |   |   | integer | 0 | 12 |   |   | y |   |   |   |
| exac\_last\_date | medical\_history |   | text | Date the most recent treated exacerbation ended |   | Last day of steroids/antibiotics, or discharge date if admitted | date\_ymd |   | today |   | \[exac\_12m\_n\] &gt; 0 | y |   |   |   |
| smk\_status | medical\_history | Smoking | radio | Smoking status | 0, Never \| 1, Former \| 2, Current |   |   |   |   |   |   | y |   |   |   |
| smk\_cigs\_day | medical\_history |   | text | Average cigarettes per day while smoking |   |   | integer | 1 | 80 |   | \[smk\_status\] = '1' or \[smk\_status\] = '2' | y |   |   |   |
| smk\_years | medical\_history |   | text | Total years smoked |   |   | integer | 1 | 75 |   | \[smk\_status\] = '1' or \[smk\_status\] = '2' | y |   |   |   |
| pack\_years | medical\_history |   | calc | Pack-years | round((\[smk\_cigs\_day\]/20)\*\[smk\_years\],1) |   |   |   |   |   | \[smk\_status\] = '1' or \[smk\_status\] = '2' |   |   |   |   |
| pr\_ever | medical\_history | Other history | yesno | Ever attended pulmonary rehabilitation? |   |   |   |   |   |   |   | y |   |   |   |
| pr\_last\_date | medical\_history |   | text | Date of last pulmonary rehabilitation session |   |   | date\_ymd |   | today |   | \[pr\_ever\] = '1' | y |   |   |   |
| mi\_ever | medical\_history |   | yesno | Ever had a myocardial infarction or unstable angina? |   |   |   |   |   |   |   | y |   |   |   |
| mi\_last\_date | medical\_history |   | text | Date of most recent MI or unstable angina |   |   | date\_ymd |   | today |   | \[mi\_ever\] = '1' | y |   |   |   |
| o2\_home | medical\_history |   | yesno | Prescribed home oxygen? |   |   |   |   |   |   |   | y |   |   |   |
| vs\_ht\_cm | vital\_signs |   | text | Height (cm) |   | Screening only | number | 130 | 210 |   | \[event-name\] = 'screening\_arm\_1' | y |   |   |   |
| vs\_wt\_kg | vital\_signs |   | text | Weight (kg) |   |   | number | 35 | 200 |   |   | y |   |   |   |
| vs\_bmi | vital\_signs |   | calc | BMI (kg/m2) | round(\[vs\_wt\_kg\]/((\[screening\_arm\_1\]\[vs\_ht\_cm\]/100)^2),1) |   |   |   |   |   |   |   |   |   |   |
| vs\_sbp | vital\_signs |   | text | Systolic BP, seated (mmHg) |   |   | integer | 70 | 220 |   |   | y |   |   |   |
| vs\_dbp | vital\_signs |   | text | Diastolic BP, seated (mmHg) |   |   | integer | 35 | 140 |   |   | y |   |   |   |
| vs\_hr | vital\_signs |   | text | Resting heart rate (beats/min) |   |   | integer | 40 | 140 |   |   | y |   |   |   |
| vs\_spo2 | vital\_signs |   | text | Resting SpO2 (%) |   | On usual oxygen, if prescribed | integer | 75 | 100 |   |   | y |   |   |   |
| vs\_o2\_lpm | vital\_signs |   | text | Oxygen flow during reading (L/min) |   | 0 if on room air | number | 0 | 8 |   |   | y |   |   |   |
| sp\_done | spirometry |   | yesno | Spirometry done? |   |   |   |   |   |   |   | y |   |   |   |
| sp\_nd\_reason | spirometry |   | text | If not done, why? |   |   |   |   |   |   | \[sp\_done\] = '0' | y |   |   |   |
| sp\_pre\_fev1 | spirometry | Before bronchodilator | text | Pre-bronchodilator FEV1 (L) |   |   | number\_2dp | 0.30 | 5.00 |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_pre\_fvc | spirometry |   | text | Pre-bronchodilator FVC (L) |   |   | number\_2dp | 0.60 | 7.00 |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_alb\_dt | spirometry | After bronchodilator | text | Albuterol given (date and time) |   | 400 mcg by spacer | datetime\_ymd |   |   |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_post\_dt | spirometry |   | text | First post-bronchodilator blow (date and time) |   |   | datetime\_ymd |   |   |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_post\_fev1 | spirometry |   | text | Post-bronchodilator FEV1 (L) |   |   | number\_2dp | 0.30 | 5.00 |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_post\_fvc | spirometry |   | text | Post-bronchodilator FVC (L) |   |   | number\_2dp | 0.60 | 7.00 |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_post\_ratio | spirometry |   | text | Post-bronchodilator FEV1/FVC, from printout |   | Two decimals, e.g. 0.54 | number\_2dp | 0.20 | 1.00 |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_post\_fev1pp | spirometry |   | text | Post-bronchodilator FEV1, % predicted, from printout |   |   | integer | 10 | 130 |   | \[sp\_done\] = '1' | y |   |   |   |
| sp\_grade | spirometry |   | radio | Post-bronchodilator session quality grade (FEV1) | 1, A \| 2, B \| 3, C \| 4, D \| 5, E \| 6, F |   |   |   |   |   | \[sp\_done\] = '1' | y |   |   |   |
| mmrc\_grade | mmrc |   | radio | mMRC dyspnea grade | 0, 0 - Breathless only with strenuous exercise \| 1, 1 - Short of breath hurrying or walking up a slight hill \| 2, 2 - Slower than people my age, or stop for breath on the level \| 3, 3 - Stop for breath after about 100 yards on the level \| 4, 4 - Too breathless to leave the house, or breathless … |   |   |   |   |   |   | y |   |   |   |
| ie\_in1 | eligibility | Inclusion (all must be Yes) | yesno | Inclusion 1. Age 40 or older at consent |   |   |   |   |   |   |   | y |   |   |   |
| ie\_in2 | eligibility |   | yesno | Inclusion 2. Post-bronchodilator FEV1/FVC below 0.70 at screening |   |   |   |   |   |   |   | y |   |   |   |
| ie\_in3 | eligibility |   | yesno | Inclusion 3. Post-bronchodilator FEV1 30% to less than 80% of predicted at screening |   |   |   |   |   |   |   | y |   |   |   |
| ie\_in4 | eligibility |   | yesno | Inclusion 4. mMRC dyspnea grade 1 or higher at screening |   |   |   |   |   |   |   | y |   |   |   |
| ie\_in5 | eligibility |   | yesno | Inclusion 5. Smoking history of 10 pack-years or more |   |   |   |   |   |   |   | y |   |   |   |
| ie\_in6 | eligibility |   | yesno | Inclusion 6. Home broadband or cellular data connection adequate for the tablet |   |   |   |   |   |   |   | y |   |   |   |
| ie\_ex1 | eligibility | Exclusion (all must be No) | yesno | Exclusion 1. COPD exacerbation treated with steroids, antibiotics or admission that ended within 28 days before consent |   |   |   |   |   |   |   | y |   |   |   |
| ie\_ex2 | eligibility |   | yesno | Exclusion 2. Pulmonary rehabilitation within 365 days before consent |   |   |   |   |   |   |   | y |   |   |   |
| ie\_ex3 | eligibility |   | yesno | Exclusion 3. Resting SpO2 below 88% at screening on usual oxygen |   |   |   |   |   |   |   | y |   |   |   |
| ie\_ex4 | eligibility |   | yesno | Exclusion 4. Myocardial infarction or unstable angina within 90 days before consent |   |   |   |   |   |   |   | y |   |   |   |
| ie\_ex5 | eligibility |   | yesno | Exclusion 5. Screening systolic BP above 180, diastolic BP above 100 or resting heart rate above 120 |   |   |   |   |   |   |   | y |   |   |   |
| ie\_ex6 | eligibility |   | yesno | Exclusion 6. Unable to walk without another person's help, or other condition making exercise unsafe (investigator judgment) |   |   |   |   |   |   |   | y |   |   |   |
| ie\_eligible | eligibility | Decision | yesno | Is the participant eligible? |   |   |   |   |   |   |   | y |   |   |   |
| ie\_by | eligibility |   | text | Investigator initials |   |   |   |   |   |   |   | y |   |   |   |
| ie\_date | eligibility |   | text | Date of eligibility decision |   |   | date\_ymd |   | today |   |   | y |   |   |   |

… (69 more rows and more columns in the original file)

## RIDGE\_Events\_2026-10-08.csv

[Open the file](inputs/RIDGE_Events_2026-10-08.csv) · CSV table, 1 KB

| event\_name | arm\_num | day\_offset | offset\_min | offset\_max | unique\_event\_name | custom\_event\_label |
|---|---|---|---|---|---|---|
| Screening | 1 | -21 | 0 | 20 | screening\_arm\_1 |   |
| Baseline | 1 | 0 | 0 | 0 | baseline\_arm\_1 | \[vis\_date\] |
| Week 4 | 1 | 28 | 5 | 5 | week\_4\_arm\_1 | \[vis\_date\] |
| Week 8 | 1 | 56 | 7 | 7 | week\_8\_arm\_1 | \[vis\_date\] |
| Week 26 | 1 | 182 | 14 | 14 | week\_26\_arm\_1 | \[vis\_date\] |
| Logs | 1 | 999 | 0 | 0 | logs\_arm\_1 |   |

## RIDGE\_InstrumentDesignations\_2026-10-08.csv

[Open the file](inputs/RIDGE_InstrumentDesignations_2026-10-08.csv) · CSV table, 1 KB

| arm\_num | unique\_event\_name | form |
|---|---|---|
| 1 | screening\_arm\_1 | consent\_screening |
| 1 | screening\_arm\_1 | medical\_history |
| 1 | screening\_arm\_1 | vital\_signs |
| 1 | screening\_arm\_1 | spirometry |
| 1 | screening\_arm\_1 | mmrc |
| 1 | screening\_arm\_1 | eligibility |
| 1 | baseline\_arm\_1 | visit |
| 1 | baseline\_arm\_1 | vital\_signs |
| 1 | baseline\_arm\_1 | six\_minute\_walk |
| 1 | baseline\_arm\_1 | cat |
| 1 | baseline\_arm\_1 | randomization |
| 1 | week\_4\_arm\_1 | visit |
| 1 | week\_4\_arm\_1 | cat |
| 1 | week\_4\_arm\_1 | home\_sessions |
| 1 | week\_8\_arm\_1 | visit |
| 1 | week\_8\_arm\_1 | vital\_signs |
| 1 | week\_8\_arm\_1 | spirometry |
| 1 | week\_8\_arm\_1 | mmrc |
| 1 | week\_8\_arm\_1 | six\_minute\_walk |
| 1 | week\_8\_arm\_1 | cat |
| 1 | week\_8\_arm\_1 | home\_sessions |
| 1 | week\_26\_arm\_1 | visit |
| 1 | week\_26\_arm\_1 | vital\_signs |
| 1 | week\_26\_arm\_1 | mmrc |
| 1 | week\_26\_arm\_1 | six\_minute\_walk |
| 1 | week\_26\_arm\_1 | cat |
| 1 | logs\_arm\_1 | exacerbation |
| 1 | logs\_arm\_1 | adverse\_event |
| 1 | logs\_arm\_1 | end\_of\_study |

## RIDGE\_Protocol\_v2.0\_2026-09-14.pdf

[Open the file](inputs/RIDGE_Protocol_v2.0_2026-09-14.pdf) · PDF, 180 KB

```
--- page 1 of 7 ---
RIDGE  |  Protocol HRLI-2026-02  |  Version 2.0, 14 September 2026
CLINICAL STUDY PROTOCOL
RIDGE: Rural In-home Delivery of Guided Exercise for 
COPD
A randomized, parallel-group trial of tablet-guided home exercise compared with usual care in 
adults with moderate to severe COPD in western Montana
Protocol number
HRLI-2026-02
Version and date
2.0, 14 September 2026 (replaces 1.0, 21 July 2026)
Sponsor
Hellgate Rural Lung Institute (HRLI), Missoula, Montana
Principal investigator
Kathryn Alexander, MD
Statistician
Benjamin Fontenot, PhD
Study coordinator
Denise Spencer, RRT
Data management
Heather Austin, Director of Data and Operations
Funding
Sapphire Range Health Foundation, rural care grants program
Changes from version 1.0
Section
Version 1.0
Version 2.0
3.2, 5.1
Home broadband required
Broadband or cellular data accepted
6.1
Week 4 call window ±3 days
Week 4 call window ±5 days
5.4
One baseline walk test
Two baseline walk tests; longer distance is used
7.2
SAE report within 2 calendar days
SAE report within 1 calendar day
Hellgate Rural Lung Institute. Confidential.     Page 1 of 7

--- page 2 of 7 ---
RIDGE  |  Protocol HRLI-2026-02  |  Version 2.0, 14 September 2026
Synopsis
Design
Randomized 1:1, two parallel arms, open label, walk-test assessor blinded where 
staffing allows
Population
Adults 40 or older with COPD, post-bronchodilator FEV1 30% to less than 80% of 
predicted, short of breath on exertion (mMRC 1 or higher)
Sites
1 Missoula (HRLI clinic), 2 Hamilton (Bitterroot River Family Medicine), 3 Polson 
(Mission Valley Chest Clinic), 4 Dillon (Beaverhead Basin Clinic)
Sample size
112 randomized (56 per arm)
Guided home exercise
Tablet-led walking and strength sessions, 3 prescribed per week for 8 weeks
Usual care
Usual clinic care and the printed activity booklet
Primary endpoint
Change in six-minute walk distance from baseline to Week 8
Time on study
About 29 weeks: screening up to 21 days, 8-week program, follow-up to Week 26
First visit planned
Monday, 2 November 2026
1. Background
Pulmonary rehabilitation improves exercise capacity, breathlessness and quality of life in COPD, and few 
people who would benefit ever start it. In western Montana distance is a large part of the reason. Many 
participants in our clinics live more than an hour from the nearest program and winter roads make a three-
times-weekly schedule unworkable.
Home programs guided over a tablet have been safe in earlier studies, with gains in walking distance close 
to those of center-based programs when people complete most sessions. Most of those studies recruited in 
cities. RIDGE asks whether the approach works for rural participants, including those whose only 
connection is a cellular signal.
2. Objectives and endpoints
Objective
Endpoint
Primary: effect on exercise capacity
Change in six-minute walk distance (6MWD) from baseline to Week 8
Secondary: durability
Change in 6MWD from baseline to Week 26
Secondary: symptoms
Change in COPD Assessment Test (CAT) total at Weeks 4, 8 and 26; 
change in mMRC grade from screening to Weeks 8 and 26
Secondary: lung function
Change in post-bronchodilator FEV1 from screening to Week 8
Secondary: exacerbations
Number of exacerbations, by severity, from randomization to Week 26
Process: use of the program
Sessions and minutes completed, from the tablet report
Safety
Adverse and serious adverse events from consent to end of study
3. Study population
Up to 160 people will be screened to randomize 112. A person may be screened once.
3.1 Consent
Written consent is signed before any study procedure is done. Screening procedures may be done on the 
day of consent or on a later day.
Hellgate Rural Lung Institute. Confidential.     Page 2 of 7

--- page 3 of 7 ---
RIDGE  |  Protocol HRLI-2026-02  |  Version 2.0, 14 September 2026
3.2 Inclusion criteria
All of the following must be met:
1.
Age 40 years or older on the date of consent.
2.
COPD confirmed by a post-bronchodilator FEV1/FVC below 0.70 at screening, using the ratio on 
the spirometer printout.
3.
Post-bronchodilator FEV1 of at least 30% and less than 80% of predicted at screening.
4.
mMRC dyspnea grade 1 or higher at screening.
5.
Smoking history of 10 pack-years or more.
6.
Home broadband or cellular data connection adequate for the study tablet.
3.3 Exclusion criteria
None of the following may be present:
1.
COPD exacerbation treated with systemic steroids, antibiotics or hospital admission that ended 28 
days or less before consent.
2.
Any pulmonary rehabilitation session 365 days or less before consent.
3.
Resting SpO2 below 88% at screening, measured on usual oxygen if prescribed.
4.
Myocardial infarction or unstable angina 90 days or less before consent.
5.
At screening, systolic blood pressure above 180 mmHg, diastolic blood pressure above 100 mmHg, 
or resting heart rate above 120 beats per minute.
6.
Unable to walk without another person's help, or any other condition that makes exercise unsafe in 
the investigator's judgment.
3.4 Eligibility decision and screen failures
The investigator records an answer for every criterion and signs the decision. Only participants who meet 
every inclusion criterion and no exclusion criterion are eligible. No eligibility waivers are given. A person 
who is not eligible is a screen failure: the End of Study form is completed with that reason and the person 
is not randomized.
4. Design and randomization
Eligible participants return for the baseline visit 1 to 21 days after the screening visit. Randomization takes 
place at the baseline visit, after both baseline walk tests have been completed, so the randomization date 
and the baseline visit date are the same. The randomization date is Day 0 and all later visits are timed from 
it.
Participants are assigned 1:1 from a computer-generated list with permuted blocks, stratified by site and 
by mMRC grade at screening (grade 1; grades 2 to 4). The stratum is taken from the screening mMRC 
form.
4.1 Guided home exercise
Participants receive a tablet at the baseline visit, and the first session may be done that day. Three sessions 
a week are prescribed for 8 weeks, 24 in all. Each session is 20 to 45 minutes of paced walking and 
strength work led by a recorded therapist. The tablet unlocks one session per calendar day and closes the 
session at 45 minutes. Extra sessions are allowed within that limit. The tablet reports sessions and minutes 
Hellgate Rural Lung Institute. Confidential.     Page 3 of 7

--- page 4 of 7 ---
RIDGE  |  Protocol HRLI-2026-02  |  Version 2.0, 14 September 2026
as running totals since randomization; staff copy the totals to the Home Sessions form at Week 4 and 
Week 8. The tablet is returned at Week 8.
4.2 Usual care
Participants continue the care arranged by their own clinician and receive the HRLI activity booklet. They 
have no tablet, and the Home Sessions form does not apply. Any participant may start center-based 
rehabilitation after Week 8.
5. Assessments
5.1 Screening history
Demographics, home connection, COPD history, treated exacerbations in the past 12 months with the date 
the most recent one ended, smoking history, earlier pulmonary rehabilitation, cardiac history and home 
oxygen are collected by interview and checked against the clinic record. Pack-years are cigarettes per day 
divided by 20, times years smoked.
5.2 Vital signs
Blood pressure, heart rate and SpO2 are taken seated after 5 minutes of rest. Weight is measured in indoor 
clothing without shoes. Height is measured at screening only.
5.3 Spirometry
Spirometry follows the ATS/ERS technical standard. FEV1 and FVC are recorded before and after 400 
mcg of albuterol given by spacer. The first post-bronchodilator blow is made 15 to 30 minutes after the 
albuterol. Values are copied from the spirometer printout, including the post-bronchodilator FEV1/FVC 
ratio (two decimals) and FEV1 as a percentage of predicted.
5.4 Six-minute walk test
The test follows the ATS statement on a 30 m course. One lap is down and back, 60 m. Total distance is 
the number of full laps times 60 plus the meters walked in the final partial lap. Staff record SpO2 at rest 
just before the start, the lowest SpO2 during the walk, and Borg dyspnea before and after.
Two tests are done at baseline to allow for learning. The second starts no sooner than 40 minutes after the 
start of the first. The longer of the two distances is the baseline value. One test is done at Week 8 and one 
at Week 26.
The assessor ends the test if SpO2 falls below 80%, or for chest pain, intolerable breathlessness, leg cramp 
or unsteadiness. The distance reached is recorded and the form is marked as ended early. A test ended 
early still counts as completed for the purpose of section 4.
5.5 Questionnaires
The mMRC dyspnea scale has grades 0 to 4. The CAT has eight items scored 0 to 5, for a total of 0 to 40. 
At Week 4 the CAT is read aloud over the phone.
Hellgate Rural Lung Institute. Confidential.     Page 4 of 7

--- page 5 of 7 ---
RIDGE  |  Protocol HRLI-2026-02  |  Version 2.0, 14 September 2026
6. Schedule
6.1 Visit windows
Visit
Target day
Window
Earliest to latest
Screening
Day -21 to -1
none
1 to 21 days before the baseline visit
Baseline
Day 0
none
Day of randomization
Week 4 call
Day 28
±5 days
Day 23 to Day 33
Week 8
Day 56
±7 days
Day 49 to Day 63
Week 26
Day 182
±14 days
Day 168 to Day 196
A visit outside its window is still done and its data are kept. It is recorded as a protocol deviation.
6.2 Schedule of assessments
Assessment
Screening
Baseline
Week 4 
(phone)
Week 8
Week 26
Any time
Consent, demographics
X
Medical and smoking history
X
Visit form
X
X
X
X
Vital signs
X
X
X
X
Spirometry
X
X
mMRC
X
X
X
Eligibility
X
Six-minute walk
X (2 tests)
X
X
CAT
X
X
X
X
Randomization
X
Home sessions (exercise arm)
X
X
Exacerbations
X
Adverse events
X
End of study
X
6.3 Missed visits
If a visit cannot be done inside or near its window it is marked Missed on the Visit form with the reason, 
and no other form is completed for that visit. Later visits go ahead as scheduled.
6.4 Withdrawal
Participants may withdraw at any time. No visits take place after the end-of-study date.
6.5 Loss to follow-up
A participant is lost to follow-up after three unanswered calls on different days and one unanswered letter.
6.6 End of study
One End of Study form is completed for every person who signs consent. A participant has completed the 
study if the Week 26 visit was done. The end-of-study date is:

completed: the date of the Week 26 visit

withdrew consent: the date consent was withdrawn
Hellgate Rural Lung Institute. Confidential.     Page 5 of 7

--- page 6 of 7 ---
RIDGE  |  Protocol HRLI-2026-02  |  Version 2.0, 14 September 2026

lost to follow-up: the date the participant was declared lost

death: the date of death

investigator decision: the date of the decision

screen failure: the date of the eligibility decision
7. Safety and exacerbations
7.1 Adverse events
Adverse events are recorded from the signing of consent to the end-of-study date. A condition that began 
before consent is medical history unless it worsens. Each event is graded 1 to 5 using CTCAE; grade 5 is 
death related to the event. For a fatal event the end date is the date of death. An event marked ongoing has 
the outcome Not recovered or Unknown.
7.2 Serious adverse events
An event is serious if it results in death, is life-threatening, requires or prolongs a hospital admission, 
causes lasting disability, or is another important medical event in the investigator's judgment. At least one 
of these reasons is recorded for every serious event. The site reports it to the HRLI safety desk within 1 
calendar day of becoming aware of it.
7.3 Exacerbations
Exacerbations are recorded from randomization to the end-of-study date. Those before randomization 
belong in the medical history. Severity is:
Severity
Definition
Mild
Managed with extra short-acting bronchodilator only
Moderate
Systemic steroids, antibiotics or both, with no emergency department visit or admission
Severe
Emergency department visit or hospital admission, whatever the drug treatment
An exacerbation is not also recorded as an adverse event unless it leads to admission. An exacerbation 
with a hospital admission is a serious adverse event. It is entered on both forms, and the entry number 
from the Adverse Event form is written on the Exacerbation form.
8. Data management
Data are entered in REDCap, hosted by HRLI. Sites enter visit data within 5 working days. Field ranges 
and required fields are set in the data dictionary. Custom data quality rules check agreement between 
fields, forms and visits; they are tested before the first participant is enrolled and again after any change to 
the database. Open discrepancies are reviewed weekly. Discrepancies are resolved by the site and every 
change is kept in the audit trail.
9. Statistical considerations
With a standard deviation of 60 m for change in 6MWD, 47 participants per arm give 80% power at a 
two-sided 5% level to detect a difference of 35 m. Allowing for 15% without a Week 8 walk test, 56 per 
arm will be randomized.
The primary analysis is by intention to treat. Change in 6MWD at Week 8 is compared between arms with 
a linear mixed model adjusted for baseline 6MWD, site and mMRC stratum. Visits outside their window 
Hellgate Rural Lung Institute. Confidential.     Page 6 of 7

--- page 7 of 7 ---
RIDGE  |  Protocol HRLI-2026-02  |  Version 2.0, 14 September 2026
stay in the primary analysis and are removed in a sensitivity analysis. Exacerbation counts are compared 
by negative binomial regression.
10. Ethics and oversight
The study follows Good Clinical Practice and the Common Rule. The protocol, consent form and 
participant materials are approved by the reviewing institutional review board before use. The trial is 
registered before the first participant is enrolled. An independent safety monitor, a pulmonologist not 
involved in the study, reviews serious events within 7 days and all safety data every 6 months.
Abbreviations
6MWD
Six-minute walk distance
ATS / ERS
American Thoracic Society / European Respiratory Society
CAT
COPD Assessment Test
COPD
Chronic obstructive pulmonary disease
CTCAE
Common Terminology Criteria for Adverse Events
FEV1
Forced expiratory volume in one second
FVC
Forced vital capacity
mMRC
Modified Medical Research Council dyspnea scale
SAE
Serious adverse event
SpO2
Oxygen saturation by pulse oximetry
Hellgate Rural Lung Institute. Confidential.     Page 7 of 7
```
