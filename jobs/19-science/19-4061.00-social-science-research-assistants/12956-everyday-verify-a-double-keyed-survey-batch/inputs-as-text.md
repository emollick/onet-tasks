# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DM-07\_keying\_and\_verification.docx

[Open the file](inputs/DM-07_keying_and_verification.docx) · Word document, 38 KB

#### Keying and Verification of Paper Surveys

Procedure DM-07, rev. 3. Effective 04/01/2026. Owner: Marisol Griffin, Data Manager. Study: Kinship Caregiver Study (KCS), Baseline form v2.1.

##### 1. Overview

Every baseline form is keyed twice, by two people working apart. A third person compares the two files, settles each difference against the scanned form, runs the validity checks in the codebook, and releases one verified file per batch. The form is the source. Neither keyed file outranks the other.

##### 2. Keying rules

**2.1** Key what is on the form, even if it looks wrong. The verifier deals with odd answers.

**2.2** Key dates as MM/DD/YYYY and month/year as MM/YYYY, with leading zeros.

**2.3** Question left blank that should have been answered: -9. Question left blank because the form said to skip it: -8.

**2.4** Two answers circled and neither crossed out, or writing that cannot be read: -7.

**2.5** Answer crossed out and another given: key the one that is not crossed out.

**2.6** A range written on a number line ("10-15"): key the midpoint, rounded to the nearest whole number. Halves round up.

**2.7** Income: whole dollars, no \$ sign, comma or cents. If the caregiver marked the figure as yearly, divide by 12 and round to the nearest dollar.

**2.8** If A9 or E1 is left blank but the follow-up is answered, key -9 for the blank and key the follow-up as written. If A9 or E1 is "No" and the follow-up is answered anyway, key both as written.

**2.9** Margin notes and the comment box on page 2 are not keyed.

##### 3. Verification

**3.1** Match the two files on STUDYID. Settle any ID found in only one file against the form label and the transmittal log.

**3.2** Compare all 40 fields. Open the form for every difference and apply section 2. Sometimes neither entry is right.

**3.3** A form keyed only once: read every field against the form.

**3.4** Run checks V1 to V11 on every record, including fields where the two entries agree. Open the form for every flag.

**3.5** Once the form has been looked at:

> **a** Keying mistake: correct it to the form.
>
> **b** Follow-up answered after a "No": the "No" stands and the follow-up becomes -8. No query.
>
> **c** A9 or E1 blank but the follow-up shows the answer was "Yes": set it to 1. No query.
>
> **d** Header field blank on the form: fill it from the transmittal log. No query.
>
> **e** A dated and initialed callback note on the transmittal log overrides the form. No query.
>
> **f** A single answer that cannot be true: set it to -7 and send a query.
>
> **g** Two answers that conflict, where either one could be the mistake: leave both as written and send a query. Do not guess.

##### 4. Verified file

CSV named KCS_Bnn_verified.csv. One row per form, sorted by STUDYID. Same 40 variables in the same order as the entry files, without KEYER and KEYDATE. Keep the date formats in 2.2. Excel will reformat MM/YYYY when it opens a CSV, so bring date columns in as text.

##### 5. Correction log

**5.1** Corrections tab: one row for each field where the two entries differ, or where the verified value differs from what either keyer entered. List the record under its correct Study ID. For a form keyed once, write "not keyed" for the missing entry.

**5.2** Site queries tab: one row per query, worded so the site coordinator can ask the caregiver without seeing the form. A query that changes no value goes on this tab only.

**5.3** Batch summary tab: fill in every line.

##### 6. Keyer error rate

A keying error is a field where the keyed value is not what section 2 calls for, given the form. Each field counts once for each keyer who got it wrong; if a row of answers slipped, every wrong field counts. A wrong Study ID is one error. Changes made under 3.5 b to g are not keying errors. Rate = errors / (forms keyed x 40), as a percent to two decimals. Flag any keyer over 1.00%.

## KCS\_B14\_entry1.csv

[Open the file](inputs/KCS_B14_entry1.csv) · CSV table, 6 KB

| KEYER | KEYDATE | STUDYID | SITE | DATEC | STAFF | MODE | A1\_DOB | A2\_REL | A3\_ADULTS | A4\_KIDS | A5\_KINKIDS | A6\_CHDOB | A7\_MOVEIN | A8\_EDUC | A9\_WORK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JG | 06/10/2026 | 10231 | 1 | 05/18/2026 | TD | 1 | 04/11/1961 | 1 | 2 | 2 | 1 | 04/13/2019 | 12/2022 | 2 | 1 |
| JG | 06/10/2026 | 10233 | 1 | 05/19/2026 | TD | 2 | 07/31/1969 | 1 | 3 | 1 | 1 | 12/21/2011 | 12/2023 | 3 | 2 |
| JG | 06/10/2026 | 10234 | 1 | 05/19/2026 | TD | 1 | 04/01/1989 | 5 | 2 | 1 | 1 | 11/29/2023 | 11/2024 | 5 | 2 |
| JG | 06/10/2026 | 10236 | 1 | 05/19/2026 | TD | 3 | 08/03/1966 | 1 | 2 | 2 | 2 | 10/19/2017 | 02/2021 | 2 | 2 |
| JG | 06/10/2026 | 10237 | 1 | 05/20/2026 | TD | 1 | 04/25/1962 | 1 | 2 | 2 | 2 | 12/23/2019 | 03/2022 | 6 | 1 |
| JG | 06/10/2026 | 10238 | 1 | 05/21/2026 | TD | 1 | 04/29/1990 | 2 | 1 | 1 | 1 | 04/26/2015 | 05/2016 | 2 | 2 |
| JG | 06/10/2026 | 10239 | 1 | 05/21/2026 | TD | 1 | 10/02/1963 | 1 | 2 | 3 | 3 | 07/19/2017 | 02/2021 | 2 | 1 |
| JG | 06/10/2026 | 10240 | 1 | 05/21/2026 | TD | 2 | 01/03/1956 | 1 | 2 | 1 | 1 | 11/29/2016 | 12/2019 | 5 | 2 |
| JG | 06/10/2026 | 10243 | 1 | 06/01/2026 | TD | 2 | 03/30/1958 | 1 | 2 | 1 | 1 | 08/23/2016 | 10/2019 | 3 | 1 |
| JG | 06/10/2026 | 10241 | 1 | 05/22/2026 | TD | 1 | 12/09/1974 | 1 | 1 | 3 | 3 | 03/31/2012 | 08/2024 | 2 | 1 |
| JG | 06/10/2026 | 10244 | 1 | 06/01/2026 | TD | 1 | 03/31/1961 | 1 | 1 | 1 | 1 | 04/12/2012 | 03/2020 | 2 | 2 |
| JG | 06/10/2026 | 10246 | 1 | 06/01/2026 | TD | 3 | 02/07/1955 | 1 | 1 | 2 | 1 | 12/17/2020 | 05/2024 | 4 | 2 |
| JG | 06/10/2026 | 10245 | 1 | 05/29/2026 | TD | 1 | 05/29/2026 | 1 | 2 | 1 | 1 | 07/24/2023 | 06/2025 | 2 | 1 |
| JG | 06/10/2026 | 10247 | 1 | 06/02/2026 | TD | 1 | 08/11/1966 | 1 | 2 | 2 | 2 | 09/11/2021 | 01/2023 | 2 | 2 |
| JG | 06/10/2026 | 10248 | 1 | 06/02/2026 | TD | 1 | 07/03/1955 | 1 | 1 | 2 | 1 | 09/30/2011 | 10/2022 | 4 | 2 |
| JG | 06/10/2026 | 10250 | 1 | 06/05/2026 | TD | 1 | 02/14/2003 | 3 | 2 | 2 | 2 | 12/04/2011 | 09/2023 | 1 | 2 |
| JG | 06/10/2026 | 20115 | 2 | 05/22/2026 | JR | 3 | 08/22/1968 | 1 | 3 | 3 | 2 | 11/22/2024 | 09/2025 | 3 | 1 |
| JG | 06/10/2026 | 20114 | 2 | 05/12/2026 | JR | 1 | 03/16/1968 | 4 | 1 | 2 | 2 | 08/15/2014 | 06/2024 | 3 | 1 |
| JG | 06/10/2026 | 20116 | 2 | 05/22/2026 | JR | 1 | 01/18/1992 | 2 | 1 | 1 | 1 | 09/14/2018 | 03/2017 | 2 | 2 |
| JG | 06/10/2026 | 20117 | 2 | 05/22/2026 | JR | 3 | 12/06/1956 | 1 | 2 | 3 | 1 | 07/03/2024 | 08/2025 | 5 | 2 |
| JG | 06/10/2026 | 20118 | 2 | 05/28/2026 | JR | 2 | 07/07/1970 | 5 | 3 | 1 | 1 | 04/18/2020 | 12/2025 | 2 | 1 |
| JG | 06/10/2026 | 20119 | 2 | 06/01/2026 | JR | 3 | 09/12/1991 | 5 | 1 | 2 | 2 | 04/13/2024 | 02/2025 | 2 | 2 |
| JG | 06/10/2026 | 20121 | 2 | 06/02/2026 | JR | 1 | 01/22/1954 | 1 | 1 | 2 | 1 | 08/08/2020 | 11/2025 | 6 | 2 |
| JG | 06/11/2026 | 20120 | 2 | 06/02/2026 | JR | 2 | 02/20/1986 | 5 | 1 | 3 | 1 | 08/11/2018 | 02/2023 | 4 | 1 |
| JG | 06/11/2026 | 20122 | 2 | 06/03/2026 | JR | 3 | 01/17/1976 | 1 | 2 | 1 | 1 | 06/03/2014 | 08/2009 | 2 | 2 |
| JG | 06/11/2026 | 20123 | 2 | 06/04/2026 | JR | 1 | 01/08/1961 | 1 | 2 | 2 | 2 | 03/08/2012 | 05/2025 | -9 | 2 |
| JG | 06/11/2026 | 20124 | 2 | 06/05/2026 | JR | 1 | 10/14/1967 | 1 | 2 | 3 | 2 | 11/27/2019 | 10/2022 | 3 | 1 |
| JG | 06/11/2026 | 30062 | 3 | 05/20/2026 | SW | 3 | 04/12/1953 | 1 | 1 | 3 | 2 | 04/05/2013 | 08/2018 | 5 | 1 |
| JG | 06/11/2026 | 30064 | 3 | -9 | SW | 1 | 01/26/1969 | 1 | 3 | 2 | 2 | 03/15/2019 | 09/2021 | 4 | 2 |
| JG | 06/11/2026 | 30063 | 3 | 05/21/2026 | SW | 1 | 01/26/1997 | 3 | 2 | 1 | 1 | 03/10/2021 | 02/2023 | 3 | 2 |
| JG | 06/11/2026 | 30065 | 3 | 05/28/2026 | SW | 3 | 10/26/1969 | 4 | 1 | 3 | 1 | 01/22/2011 | 02/2017 | 5 | 2 |
| JG | 06/11/2026 | 30066 | 3 | 06/01/2026 | SW | 3 | 02/08/1995 | 1 | 2 | 1 | 1 | 10/12/2016 | 01/2023 | 3 | 2 |
| JG | 06/11/2026 | 30067 | 3 | 06/02/2026 | SW | 2 | 12/11/1992 | 2 | 2 | 3 | 3 | 09/29/2024 | 08/2025 | 2 | 2 |
| JG | 06/11/2026 | 40087 | 4 | 05/18/2026 | SS | 2 | 11/21/1964 | 1 | 2 | 2 | 3 | 04/13/2012 | 09/2021 | 3 | 2 |
| JG | 06/11/2026 | 40088 | 4 | 05/20/2026 | SS | 1 | 03/15/1993 | 5 | 2 | 3 | 3 | 11/20/2018 | 09/2024 | 2 | 1 |
| JG | 06/11/2026 | 40089 | 4 | 05/26/2026 | SS | 2 | 07/21/1955 | 1 | 1 | 3 | 2 | 09/25/2016 | 05/2019 | 2 | 1 |
| JG | 06/11/2026 | 40092 | 4 | 05/27/2026 | SS | 1 | 12/30/1987 | 2 | 1 | 1 | 3 | 04/25/2018 | 02/2025 | 4 | 1 |
| JG | 06/11/2026 | 40090 | 4 | 05/26/2026 | SS | 2 | 09/25/1975 | 2 | 1 | 1 | 1 | 10/26/2019 | 01/2023 | 6 | 1 |
| JG | 06/11/2026 | 40093 | 4 | 06/02/2026 | SS | 1 | 02/28/1953 | 1 | 1 | 1 | 1 | 12/03/2016 | 03/2019 | 3 | 2 |
| JG | 06/11/2026 | 40094 | 4 | 06/05/2026 | SS | 1 | 12/14/1981 | 2 | 3 | 1 | 1 | 02/27/2021 | 05/2021 | 3 | 2 |

… (more columns in the original file)

## KCS\_B14\_entry2.csv

[Open the file](inputs/KCS_B14_entry2.csv) · CSV table, 6 KB

| KEYER | KEYDATE | STUDYID | SITE | DATEC | STAFF | MODE | A1\_DOB | A2\_REL | A3\_ADULTS | A4\_KIDS | A5\_KINKIDS | A6\_CHDOB | A7\_MOVEIN | A8\_EDUC | A9\_WORK |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EJ | 06/11/2026 | 10231 | 1 | 05/18/2026 | TD | 1 | 11/04/1961 | 1 | 2 | 2 | 1 | 04/13/2019 | 12/2022 | 2 | 1 |
| EJ | 06/11/2026 | 10233 | 1 | 05/19/2026 | TD | 2 | 07/31/1969 | 1 | 2 | 1 | 1 | 12/21/2011 | 12/2023 | 3 | 2 |
| EJ | 06/11/2026 | 10234 | 1 | 05/19/2026 | TD | 1 | 04/01/1989 | 5 | 2 | 1 | 1 | 11/29/2023 | 11/2024 | 5 | 2 |
| EJ | 06/11/2026 | 10236 | 1 | 05/19/2026 | TD | 3 | 08/03/1966 | 1 | 2 | 2 | 2 | 10/19/2017 | 02/2021 | 2 | 2 |
| EJ | 06/11/2026 | 10237 | 1 | 05/20/2026 | TD | 1 | 04/25/1962 | 1 | 2 | 2 | 2 | 12/23/2019 | 03/2022 | 6 | 1 |
| EJ | 06/11/2026 | 10283 | 1 | 05/21/2026 | TD | 1 | 04/29/1990 | 2 | 1 | 1 | 1 | 04/26/2015 | 05/2016 | 2 | 2 |
| EJ | 06/11/2026 | 10239 | 1 | 05/21/2026 | TD | 1 | 10/02/1963 | 2 | 2 | 3 | 3 | 07/19/2017 | 02/2021 | 2 | 1 |
| EJ | 06/11/2026 | 10240 | 1 | 05/21/2026 | TD | 2 | 01/03/1956 | 1 | 2 | 1 | 1 | 11/29/2016 | 12/2019 | 5 | 2 |
| EJ | 06/11/2026 | 10243 | 1 | 06/01/2026 | TD | 2 | 03/30/1958 | 1 | 2 | 1 | 1 | 08/23/2015 | 10/2019 | 3 | 1 |
| EJ | 06/11/2026 | 10241 | 1 | 05/22/2026 | TD | 1 | 12/09/1974 | 1 | 1 | 3 | 3 | 03/31/2012 | 08/2024 | 2 | 1 |
| EJ | 06/11/2026 | 10244 | 1 | 06/01/2026 | TD | 1 | 03/31/1961 | 1 | 1 | 1 | 1 | 04/12/2012 | 03/2020 | 2 | 2 |
| EJ | 06/11/2026 | 10246 | 1 | 06/01/2026 | TD | 3 | 02/07/1955 | 1 | 1 | 2 | 1 | 12/17/2020 | 05/2024 | 4 | 2 |
| EJ | 06/11/2026 | 10245 | 1 | 05/29/2026 | TD | 1 | 05/29/2026 | 1 | 2 | 1 | 1 | 07/24/2023 | 06/2025 | 2 | 1 |
| EJ | 06/11/2026 | 10247 | 1 | 06/02/2026 | TD | 1 | 08/11/1966 | 1 | 2 | 2 | 2 | 09/11/2021 | 01/2023 | 2 | 2 |
| EJ | 06/11/2026 | 10248 | 1 | 06/02/2026 | TD | 1 | 07/03/1955 | 1 | 1 | 2 | 1 | 09/30/2011 | 10/2022 | 4 | 2 |
| EJ | 06/11/2026 | 10250 | 1 | 06/05/2026 | TD | 1 | 02/14/2003 | 3 | 2 | 2 | 2 | 12/04/2011 | 09/2023 | 1 | 2 |
| EJ | 06/11/2026 | 20115 | 2 | 05/22/2026 | JR | 1 | 08/22/1968 | 1 | 3 | 3 | 2 | 11/22/2024 | 09/2025 | 3 | 1 |
| EJ | 06/11/2026 | 20114 | 2 | 05/21/2026 | JR | 1 | 03/16/1968 | 4 | 1 | 2 | 2 | 08/15/2014 | 06/2024 | 3 | 1 |
| EJ | 06/12/2026 | 20116 | 2 | 05/22/2026 | JR | 1 | 01/18/1992 | 2 | 1 | 1 | 1 | 09/14/2018 | 03/2017 | 2 | 2 |
| EJ | 06/12/2026 | 20118 | 2 | 05/28/2026 | JR | 2 | 07/07/1970 | 5 | 3 | 1 | 1 | 04/18/2020 | 12/2025 | 2 | 1 |
| EJ | 06/12/2026 | 20119 | 2 | 06/01/2026 | JR | 3 | 09/12/1991 | 5 | 1 | 2 | 2 | 04/13/2024 | 02/2025 | 2 | 2 |
| EJ | 06/12/2026 | 20121 | 2 | 06/02/2026 | JR | 1 | 01/22/1954 | 1 | 1 | 2 | 1 | 08/08/2020 | 11/2025 | 6 | 2 |
| EJ | 06/12/2026 | 20120 | 2 | 06/02/2026 | JR | 2 | 02/20/1986 | 5 | 1 | 3 | 1 | 08/11/2018 | 02/2023 | 4 | 1 |
| EJ | 06/12/2026 | 20122 | 2 | 06/03/2026 | JR | 3 | 01/17/1976 | 1 | 2 | 1 | 1 | 06/03/2014 | 08/2009 | 2 | 2 |
| EJ | 06/12/2026 | 20123 | 2 | 06/04/2026 | JR | 1 | 01/08/1961 | 1 | 2 | 2 | 2 | 03/08/2012 | 05/2025 | -9 | 2 |
| EJ | 06/12/2026 | 20124 | 2 | 06/05/2026 | JR | 1 | 10/14/1967 | 1 | 2 | 3 | 2 | 11/27/2019 | 01/2022 | 3 | 1 |
| EJ | 06/12/2026 | 30062 | 3 | 05/20/2026 | SW | 3 | 04/12/1953 | 1 | 1 | 3 | 2 | 04/05/2013 | 08/2018 | 5 | 1 |
| EJ | 06/12/2026 | 30064 | 3 | -9 | SW | 1 | 01/26/1969 | 1 | 3 | 2 | 2 | 03/15/2019 | 09/2021 | 4 | 2 |
| EJ | 06/12/2026 | 30063 | 4 | 05/21/2026 | SW | 1 | 01/26/1997 | 3 | 2 | 1 | 1 | 03/10/2021 | 02/2023 | 3 | 2 |
| EJ | 06/12/2026 | 30065 | 3 | 05/28/2026 | SW | 3 | 10/26/1969 | 4 | 1 | 3 | 1 | 01/22/2011 | 02/2017 | 5 | 2 |
| EJ | 06/12/2026 | 30066 | 3 | 06/01/2026 | SW | 3 | 02/08/1995 | 1 | 2 | 1 | 1 | 10/12/2016 | 01/2023 | 3 | 2 |
| EJ | 06/12/2026 | 30067 | 3 | 06/02/2026 | SW | 2 | 12/11/1992 | 2 | 2 | 3 | 3 | 09/29/2024 | 08/2025 | 2 | 2 |
| EJ | 06/12/2026 | 40087 | 4 | 05/18/2026 | SS | 2 | 11/21/1964 | 1 | 2 | 2 | 3 | 04/13/2012 | 09/2021 | 3 | 2 |
| EJ | 06/12/2026 | 40088 | 4 | 05/20/2026 | SS | 1 | 03/15/1993 | 5 | 2 | 3 | 3 | 11/20/2018 | 09/2024 | 3 | 1 |
| EJ | 06/12/2026 | 40089 | 4 | 05/26/2026 | SS | 2 | 07/21/1955 | 1 | 1 | 2 | 2 | 09/25/2016 | 05/2019 | 2 | 1 |
| EJ | 06/12/2026 | 40092 | 4 | 05/27/2026 | SS | 1 | 12/30/1987 | 2 | 1 | 1 | 3 | 04/25/2018 | 02/2025 | 4 | 1 |
| EJ | 06/12/2026 | 40090 | 4 | 05/26/2026 | SS | 2 | 09/25/1975 | 2 | 1 | 1 | 1 | 10/26/2019 | 01/2023 | 6 | 1 |
| EJ | 06/12/2026 | 40093 | 4 | 06/02/2026 | SS | 1 | 02/28/1953 | 1 | 1 | 1 | 1 | 12/03/2016 | 03/2019 | 3 | 2 |
| EJ | 06/12/2026 | 40094 | 4 | 06/05/2026 | SS | 1 | 12/14/1981 | 2 | 3 | 1 | 1 | 02/27/2021 | 05/2021 | 3 | 2 |

… (more columns in the original file)

## KCS\_B14\_scans.pdf

[Open the file](inputs/KCS_B14_scans.pdf) · PDF, 1.4 MB

80 drawn or scanned pages (1,426 KB).

## KCS\_B14\_transmittal.xlsx

[Open the file](inputs/KCS_B14_transmittal.xlsx) · Excel workbook, 8 KB

**Sheet: Batch 14**

| KCS Baseline - Batch Transmittal Log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Batch 14   \|   40 forms, 2 pages each   \|   Received at Peoria research office 06/08/2026   \|   Scanned 06/09/2026 in the order listed |   |   |   |   |   |   |   |
| Seq | PDF pages | Study ID | Site | Date completed | Mode | Staff | Site note |
| 1 | 1-2 | 10231 | Peoria | 2026-05-18 | In person | TD |   |
| 2 | 3-4 | 10233 | Peoria | 2026-05-19 | Phone | TD |   |
| 3 | 5-6 | 10234 | Peoria | 2026-05-19 | In person | TD |   |
| 4 | 7-8 | 10236 | Peoria | 2026-05-19 | Mail | TD |   |
| 5 | 9-10 | 10237 | Peoria | 2026-05-20 | In person | TD |   |
| 6 | 11-12 | 10238 | Peoria | 2026-05-21 | In person | TD | Spanish cover letter requested for follow-up |
| 7 | 13-14 | 10239 | Peoria | 2026-05-21 | In person | TD |   |
| 8 | 15-16 | 10240 | Peoria | 2026-05-21 | Phone | TD |   |
| 9 | 17-18 | 10243 | Peoria | 2026-06-01 | Phone | TD |   |
| 10 | 19-20 | 10241 | Peoria | 2026-05-22 | In person | TD |   |
| 11 | 21-22 | 10244 | Peoria | 2026-06-01 | In person | TD |   |
| 12 | 23-24 | 10246 | Peoria | 2026-06-01 | Mail | TD | Reminder letter sent 5/22 |
| 13 | 25-26 | 10245 | Peoria | 2026-05-29 | In person | TD |   |
| 14 | 27-28 | 10247 | Peoria | 2026-06-02 | In person | TD |   |
| 15 | 29-30 | 10248 | Peoria | 2026-06-02 | In person | TD |   |
| 16 | 31-32 | 10250 | Peoria | 2026-06-05 | In person | TD |   |
| 17 | 33-34 | 20115 | Bloomington | 2026-05-22 | Mail | JR |   |
| 18 | 35-36 | 20114 | Bloomington | 2026-05-21 | In person | JR |   |
| 19 | 37-38 | 20116 | Bloomington | 2026-05-22 | In person | JR |   |
| 20 | 39-40 | 20117 | Bloomington | 2026-05-22 | Mail | JR | Page 1 got damp, readable |
| 21 | 41-42 | 20118 | Bloomington | 2026-05-28 | Phone | JR |   |
| 22 | 43-44 | 20119 | Bloomington | 2026-06-01 | Mail | JR | Reminder letter sent 5/20 |
| 23 | 45-46 | 20121 | Bloomington | 2026-06-02 | In person | JR |   |
| 24 | 47-48 | 20120 | Bloomington | 2026-06-02 | Phone | JR |   |
| 25 | 49-50 | 20122 | Bloomington | 2026-06-03 | Mail | JR |   |
| 26 | 51-52 | 20123 | Bloomington | 2026-06-04 | In person | JR |   |
| 27 | 53-54 | 20124 | Bloomington | 2026-06-05 | In person | JR |   |
| 28 | 55-56 | 30062 | Galesburg | 2026-05-20 | Mail | SW |   |
| 29 | 57-58 | 30064 | Galesburg | 2026-05-28 | In person | SW |   |
| 30 | 59-60 | 30063 | Galesburg | 2026-05-21 | In person | SW |   |
| 31 | 61-62 | 30065 | Galesburg | 2026-05-28 | Mail | SW |   |
| 32 | 63-64 | 30066 | Galesburg | 2026-06-01 | Mail | SW |   |
| 33 | 65-66 | 30067 | Galesburg | 2026-06-02 | Phone | SW | Done over two calls |
| 34 | 67-68 | 40087 | Moline | 2026-05-18 | Phone | SS |   |
| 35 | 69-70 | 40088 | Moline | 2026-05-20 | In person | SS |   |
| 36 | 71-72 | 40089 | Moline | 2026-05-26 | Phone | SS | Prefers phone for follow-up |
| 37 | 73-74 | 40092 | Moline | 2026-05-27 | In person | SS | SS 6/3/26: caregiver called back. A4 should be 4. She had counted only her own child. |
| 38 | 75-76 | 40090 | Moline | 2026-05-26 | Phone | SS |   |
| 39 | 77-78 | 40093 | Moline | 2026-06-02 | In person | SS |   |
| 40 | 79-80 | 40094 | Moline | 2026-06-05 | In person | SS |   |

**Sheet: Sites**

| Site code | Site | Coordinator | Initials | Email |
|---|---|---|---|---|
| 1 | Peoria | Terrence Dominguez | TD | tdominguez@lindgrenfamily.org |
| 2 | Bloomington | Jose Romero | JR | jromero@lindgrenfamily.org |
| 3 | Galesburg | Sanjay Whitfield | SW | swhitfield@lindgrenfamily.org |
| 4 | Moline | Scott Soto | SS | ssoto@lindgrenfamily.org |

## KCS\_codebook\_v2.1.xlsx

[Open the file](inputs/KCS_codebook_v2.1.xlsx) · Excel workbook, 10 KB

**Sheet: Variables**

| KCS Baseline codebook v2.1 - matches form rev. 03/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # | Variable | Form item | Description | Valid values | Value labels / format | Missing codes allowed |
| 1 | STUDYID | Label | Study ID (first digit = site) | 5-digit number |   |   |
| 2 | SITE | Header | Study site | 1-4 | 1 = Peoria; 2 = Bloomington; 3 = Galesburg; 4 = Moline | -7, -9 |
| 3 | DATEC | Header | Date survey completed | MM/DD/YYYY |   | -7, -9 |
| 4 | STAFF | Header | Site staff initials | Text, 2 | TD, JR, SW, SS | -7, -9 |
| 5 | MODE | Header | How completed | 1-3 | 1 = In person; 2 = Phone; 3 = Mail | -7, -9 |
| 6 | A1\_DOB | A1 | Caregiver date of birth | MM/DD/YYYY |   | -7, -9 |
| 7 | A2\_REL | A2 | Relationship to focal child | 1-5 | 1 = Grandparent; 2 = Aunt/uncle; 3 = Brother/sister; 4 = Other relative; 5 = Close family friend | -7, -9 |
| 8 | A3\_ADULTS | A3 | Adults 18+ in home, incl. caregiver | 1-12 |   | -7, -9 |
| 9 | A4\_KIDS | A4 | Children under 18 in home | 1-12 |   | -7, -9 |
| 10 | A5\_KINKIDS | A5 | Of those, kin children being raised | 1-12 |   | -7, -9 |
| 11 | A6\_CHDOB | A6 | Focal child date of birth | MM/DD/YYYY |   | -7, -9 |
| 12 | A7\_MOVEIN | A7 | Month/year child came to live with caregiver | MM/YYYY |   | -7, -9 |
| 13 | A8\_EDUC | A8 | Highest schooling finished | 1-6 | 1 = Less than HS; 2 = HS/GED; 3 = Some college; 4 = Associate; 5 = Bachelor's; 6 = Graduate | -7, -9 |
| 14 | A9\_WORK | A9 | Works for pay now (gate for A10) | 1-2 | 1 = Yes; 2 = No | -7, -9 |
| 15 | A10\_HRS | A10 | Usual hours worked per week | 1-80 | Whole hours | -7, -8, -9 |
| 16 | A11\_INC | A11 | Household income per month before taxes | 0-15000 | Whole dollars | -7, -9 |
| 17 | B1A\_TANF | B1a | TANF child-only grant | 1-2 | 1 = Yes; 2 = No | -7, -9 |
| 18 | B1B\_SNAP | B1b | SNAP / Link | 1-2 | 1 = Yes; 2 = No | -7, -9 |
| 19 | B1C\_MEDIC | B1c | Medicaid / All Kids for child | 1-2 | 1 = Yes; 2 = No | -7, -9 |
| 20 | B1D\_FCPAY | B1d | Monthly foster care payment | 1-2 | 1 = Yes; 2 = No | -7, -9 |
| 21 | B1E\_WIC | B1e | WIC | 1-2 | 1 = Yes; 2 = No | -7, -9 |
| 22 | B2\_LEGAL | B2 | Legal arrangement | 1-5 | 1 = DCFS placement; 2 = Legal guardian; 3 = Adopted/adopting; 4 = Informal; 5 = Not sure | -7, -9 |
| 23 | C1 | C1 | K6: nervous | 0-4 | 0 = None of the time; 1 = A little; 2 = Some; 3 = Most; 4 = All of the time | -7, -9 |
| 24 | C2 | C2 | K6: hopeless | 0-4 | 0 = None of the time; 1 = A little; 2 = Some; 3 = Most; 4 = All of the time | -7, -9 |
| 25 | C3 | C3 | K6: restless or fidgety | 0-4 | 0 = None of the time; 1 = A little; 2 = Some; 3 = Most; 4 = All of the time | -7, -9 |
| 26 | C4 | C4 | K6: so depressed nothing could cheer you up | 0-4 | 0 = None of the time; 1 = A little; 2 = Some; 3 = Most; 4 = All of the time | -7, -9 |
| 27 | C5 | C5 | K6: everything was an effort | 0-4 | 0 = None of the time; 1 = A little; 2 = Some; 3 = Most; 4 = All of the time | -7, -9 |
| 28 | C6 | C6 | K6: worthless | 0-4 | 0 = None of the time; 1 = A little; 2 = Some; 3 = Most; 4 = All of the time | -7, -9 |
| 29 | D1 | D1 | Support: someone to call in an emergency | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 30 | D2 | D2 | Support: gets a break | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 31 | D3 | D3 | Support: knows where to get school help | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 32 | D4 | D4 | Support: can get child to medical appts | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 33 | D5 | D5 | Support: family supports decision | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 34 | D6 | D6 | Support: understands legal choices | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 35 | D7 | D7 | Support: caseworker returns calls | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 36 | D8 | D8 | Support: can talk with other kin caregivers | 1-5 | 1 = Strongly disagree; 2 = Disagree; 3 = Neither; 4 = Agree; 5 = Strongly agree | -7, -9 |
| 37 | E1\_GROUP | E1 | Went to support group, past 3 months (gate for E2, E3) | 1-2 | 1 = Yes; 2 = No | -7, -9 |
| 38 | E2\_TIMES | E2 | Times attended | 1-40 | Whole number | -7, -8, -9 |
| 39 | E3\_HELPFUL | E3 | How helpful the group was | 1-5 | 1 = Not at all; 2 = A little; 3 = Somewhat; 4 = Very; 5 = Extremely | -7, -8, -9 |
| 40 | E4\_HEALTH | E4 | Self-rated health | 1-5 | 1 = Excellent; 2 = Very good; 3 = Good; 4 = Fair; 5 = Poor | -7, -9 |

**Sheet: Missing codes**

| Code | Meaning | Used when |
|---|---|---|
| -7 | Unusable | Two answers circled, not readable, or an answer that cannot be true |
| -8 | Skipped correctly | Form told the caregiver to skip the question (A10, E2, E3 only) |
| -9 | Left blank | Question should have been answered and was not |

**Sheet: Validity checks**

| Check | Fields | Rule |
|---|---|---|
| V1 | STUDYID, SITE, STAFF | ID is on the batch transmittal, appears once, and its first digit equals SITE. STAFF is the initials for that site. |
| V2 | DATEC, MODE | Both agree with the batch transmittal. |
| V3 | A1\_DOB, DATEC | Caregiver is 18 to 95 on DATEC. |
| V4 | A6\_CHDOB, DATEC | Child is under 18 on DATEC and already born. |
| V5 | A6\_CHDOB, A7\_MOVEIN, DATEC | Move-in month is not before the child's birth month and not after DATEC. |
| V6 | A4\_KIDS, A5\_KINKIDS | A5 is at least 1 and not more than A4. |
| V7 | A9\_WORK, A10\_HRS | If A9 = 1, A10 is 1-80. If A9 = 2, A10 is -8. |
| V8 | A11\_INC | 0 to 15000. |
| V9 | A2\_REL, A1\_DOB, A6\_CHDOB | If A2 = 1 (grandparent), caregiver is at least 30 years older than the child. |
| V10 | E1\_GROUP, E2\_TIMES, E3\_HELPFUL | If E1 = 1, E2 is 1-40 and E3 is 1-5. If E1 = 2, E2 and E3 are -8. If E1 is -9, E2 and E3 are -9 too. |
| V11 | All coded fields | Value is in the valid range on the Variables tab or is an allowed missing code. -7 and -9 pass every check once the form has been looked at. |

## KCS\_correction\_log\_template.xlsx

[Open the file](inputs/KCS_correction_log_template.xlsx) · Excel workbook, 10 KB

**Sheet: Corrections**

| KCS Baseline - Correction Log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Batch: |   | Verified by: |   |   | Date: |   |   |   |   |   |
| No. | Study ID | PDF page | Variable | First entry | Second entry | What the form shows | Verified value | Reason code | Check or SOP rule | Comment |

**Sheet: Site queries**

| Query no. | Study ID | Site coordinator | Variable(s) | What the form shows | Value in verified file | Question for the site | Site reply | Date closed |
|---|---|---|---|---|---|---|---|---|

**Sheet: Batch summary**

| Batch summary |   |   |
|---|---|---|
| Item | First entry (JG) | Second entry (EJ) |
| Forms keyed |   |   |
| Fields keyed (forms x 40) |   |   |
| Keying errors |   |   |
| Error rate, % |   |   |
| Over 1.00%? (Y/N) |   |   |
| Item | Count |   |
| Forms on transmittal |   |   |
| Records in verified file |   |   |
| Fields where the two entries differed (forms keyed twice) |   |   |
| Fields changed from first entry to verified file |   |   |
| Open site queries |   |   |

**Sheet: Reason codes**

| Code | Reason |
|---|---|
| 1 | First-entry keying error |
| 2 | Second-entry keying error |
| 3 | Both entries wrong |
| 4 | Problem in the answer on the form, handled under SOP 3.5 |
| 5 | Filled or changed from the transmittal log |
