# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Claims\_desk\_quick\_sheet\_2026.docx

[Open the file](output/Claims_desk_quick_sheet_2026.docx) · Word document, 39 KB

Claims desk quick sheet, July 2026. Replaces the March 2016 sheet.

1.  **Get the doctor’s report** (pathology or hematology). Ignore the code and words on the claim form. Read to the last line, addendum included. No report, no answer.

2.  **Find the date the specimen was taken,** not the date signed. Use the book for that date: ICD-10 from 10/1/2015, ICD-9 before. New book every October 1.

3.  **Look up the disease** in the index, then read the “Excludes” notes at the code. For an 04- certificate, look up the ICD-O behavior digit for that year instead (free at seer.cancer.gov).

4.  **Find the certificate’s first two digits here:**

| **Certificate** | **Pays in full**                                                                              | **Pays 25%** | **Skin**                                              | **Pays nothing**                                |
|-----------------|-----------------------------------------------------------------------------------------------|--------------|-------------------------------------------------------|-------------------------------------------------|
| **88-** (CN-88) | C00–C96, except C44. Before 10/2015: 140–208 except 173, plus malignant carcinoid 209.0–209.2 | Never        | Nothing (C44, 173)                                    | In situ (D00–D09; 230–234) and every other code |
| **04-** (CN-04) | Digit /3 or /6. **C or D does not matter**                                                    | Digit /2     | \$300, only basal or squamous cell that began in skin | Digit /0 or /1, or no ICD-O code                |
| **16-** (CN-16) | C00–C96, except C44. C4A and C7A count                                                        | D00–D09      | \$500 each time (C44)                                 | Every other code, D10–D49 included              |

5.  **Take off what we already paid.** 04- and 16-: any in situ or skin payment for the same disease. 16-: also any earlier in situ payment to that person. Full benefit pays once per person. **An old “no” never decides a new diagnosis.** Check it was in force and past the first 30 days.

| **The report says (specimen taken 10/1/2015 or later)**                                           | **88-** | **04-** | **16-** |
|---------------------------------------------------------------------------------------------------|---------|---------|---------|
| Polycythemia vera, essential thrombocythemia, primary myelofibrosis, myelodysplastic syndrome     | \$0     | FULL    | \$0     |
| High red cells or platelets from another cause (low oxygen, low iron); MGUS; AL amyloidosis       | \$0     | \$0     | \$0     |
| Acute leukemia, chronic myelomonocytic leukemia (CMML), excess blasts “in transformation”         | FULL    | FULL    | FULL    |
| Waldenstrom; solitary plasmacytoma                                                                | FULL †  | FULL    | FULL    |
| Basal or squamous cell: ordinary skin, skin of the lip, skin around the anus                      | \$0     | \$300   | \$500   |
| Basal or squamous cell: skin of the scrotum, penis or vulva                                       | FULL    | \$300   | FULL    |
| Squamous cell: red part of the lip, or inside the anal canal                                      | FULL    | FULL    | FULL    |
| Merkel cell                                                                                       | Ask     | FULL    | FULL    |
| Sebaceous carcinoma of the skin                                                                   | \$0     | FULL    | \$500   |
| Dermatofibrosarcoma (DFSP) of the skin                                                            | \$0     | Look up | \$500   |
| Melanoma, invasive (includes “lentigo maligna melanoma”)                                          | FULL    | FULL    | FULL    |
| Melanoma in situ, “lentigo maligna”                                                               | \$0 ‡   | 25%     | 25%     |
| DCIS, LCIS, CIN III, PIN III, Bowen’s, adenocarcinoma in situ                                     | \$0     | 25%     | 25%     |
| CIN II; colon polyp or Barrett’s with high-grade dysplasia, no cancer named                       | \$0     | Look up | \$0     |
| Bladder, papillary carcinoma, not invasive (pTa)                                                  | Ask     | 25%     | Ask     |
| Carcinoid / neuroendocrine tumor: called malignant, or it has spread                              | FULL    | FULL    | FULL    |
| Carcinoid / neuroendocrine tumor, grade 1: neither                                                | \$0     | FULL    | \$0     |
| “Borderline,” “low malignant potential,” “atypical,” “uncertain”                                  | \$0     | Look up | \$0     |
| Mycosis fungoides, Kaposi, linitis plastica, Paget’s of the **nipple** (Paget’s of **bone**: \$0) | FULL    | FULL    | FULL    |
| GIST, eosinophilic granuloma, pseudomyxoma, lymphomatoid papulosis or granulomatosis              | FULL    | Look up | FULL    |
| Mastocytosis: aggressive                                                                          | FULL    | FULL    | FULL    |
| Mastocytosis: indolent                                                                            | \$0     | Look up | \$0     |

† Nothing if taken before 10/1/2015. ‡ Full if taken before 10/1/2015. This table is a pointer. If the book disagrees, the book wins.

**Stop and write for a signed addendum** if the report says “versus,” “cannot exclude” or “results to follow,” or describes something without naming it. Write to the doctor who signed it, with the member’s release. Don’t guess, and don’t deny while you wait. **“Ask”** means get a second reading before you decide.

**Every denial letter names** the disease, the form section, the book and its year, and the code or digit. Never “it starts with a D.”

## Lookback\_claims\_review.xlsx

[Open the file](output/Lookback_claims_review.xlsx) · Excel workbook, 35 KB

**Sheet: Claims**

| Claim no. | Form | Specimen taken | Benefit amount | What the claim form said | What the disease really is | Code it belongs under | Book for that date | ICD-O code (CN-04 only) | ICD-O behavior digit | Where it lands on the form | Should have paid | Did pay | Difference (plus = we owe) | Result | Why, and where I found it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 05-0023 | CN-88 | 2005-03-08 | 3000 | 153.3 colon cancer | Invasive cancer of the sigmoid colon (adenocarcinoma) | 153.3 | ICD-9-CM 2005 (10/04-9/05) | - | - | Cancer: full benefit (Part 2.3) | 3000 | 3000 | 0 | Right | Plain colon cancer, inside 140-208. ICD-9 p.1. |
| 05-0031 | CN-88 | 2005-06-21 | 2000 | 173.0 cancer of lip | Invasive squamous cell cancer of the lower lip, on the vermilion (the red part) | 140.1 | ICD-9-CM 2005 (10/04-9/05) | - | - | Cancer: full benefit (Part 2.3) | 2000 | 0 | 2000 | We owe | Report says vermilion. That is lip (140.1), not skin of lip (173.0), and 140 says so in its Excludes note. The claim form had 173.0. ICD-9 p.1. |
| 05-0034 | CN-88 | 2005-09-13 | 2500 | 173.7 skin cancer, foot and ankle | Kaposi sarcoma of the skin | 176.0 | ICD-9-CM 2005 (10/04-9/05) | - | - | Cancer: full benefit (Part 2.3) | 2500 | 0 | 2500 | We owe | Kaposi has its own code, 176.0, and code 173 sends it there. So the CN-88 skin exclusion (code 173) does not reach it. ICD-9 p.1-2. |
| 06-0021 | CN-88 | 2006-03-14 | 3000 | 238.4 polycythemia vera | Polycythemia vera | 238.4 | ICD-9-CM 2006 (10/05-9/06) | - | - | Not covered: nothing (Part 2.4(c)) | 0 | 0 | 0 | Right | 238.4 sits in the uncertain-behavior block (235-238), which CN-88 leaves out by name. A doctor calling it cancer does not change that form. ICD-9 p.4. |
| 06-0034 | CN-88 | 2006-10-03 | 2500 | 535.40 linitis, stomach | Linitis plastica: stomach cancer spread through the stomach wall (gastric body) | 151.4 | ICD-9-CM 2007 (10/06-9/07) | - | - | Cancer: full benefit (Part 2.3) | 2500 | 0 | 2500 | We owe | Not gastritis. Signet ring cells and "linitis plastica" are stomach cancer. The index gives 151.9; the report names the body of the stomach, so 151.4. Both pay. Code on p.1; index from memory. |
| 08-0019 | CN-88 | 2007-11-06 | 3500 | 173.5 basal cell, groin area | Basal cell cancer of the skin of the scrotum | 187.7 | ICD-9-CM 2008 (10/07-9/08) | - | - | Cancer: full benefit (Part 2.3) | 3500 | 0 | 3500 | We owe | Code 173 excludes skin of the scrotum and sends it to 187.7, which is inside 140-208. The CN-88 skin exclusion covers 173 only. ICD-9 p.1-2. |
| 08-0032 | CN-88 | 2008-01-29 | 4000 | 238.73 MDS | Myelodysplastic syndrome, high grade (RAEB-2) | 238.73 | ICD-9-CM 2008 (10/07-9/08) | - | - | Not covered: nothing (Part 2.4(c)) | 0 | 0 | 0 | Right | RAEB-2 is named under 238.73, uncertain behavior, which CN-88 leaves out. Not the "in transformation" type. ICD-9 p.4. |
| 08-0043 | CN-04 | 2008-06-03 | 5000 | 233.0 LCIS breast | Lobular carcinoma in situ, breast | 233.0 | ICD-9-CM 2008 (10/07-9/08) | 8520/2 (ICD-O-3) | /2 | In situ: 25% (Sec. 1.2, 2.2) | 1250 | 0 | 1250 | We owe | Digit /2 is in situ. CN-04 pays 25% for that. The denial ("in situ, not covered") is the CN-88 rule, and this is a CN-04. ICD-9 p.3; ICD-O from memory. |
| 08-0050 | CN-88 | 2008-09-24 | 4000 | 209.03 carcinoid, small bowel | Malignant carcinoid tumor of the ileum (small bowel), spread to lymph nodes | 152.2 | ICD-9-CM 2008 (10/07-9/08) | - | - | Cancer: full benefit (Part 2.3) | 4000 | 0 | 4000 | We owe | The date decides it. Specimen taken 9/24/2008; the 209 codes began 10/1/2008. Before that, malignant carcinoid of the ileum was 152.2, inside 140-208. The claim form used the signed date (10/2) and 209.03. Code on p.1; start date from memory. |
| 09-0014 | CN-88 | 2009-02-11 | 3000 | 117.9 mycosis fungoides | Mycosis fungoides: a lymphoma of the skin | 202.10 | ICD-9-CM 2009 (10/08-9/09) | - | - | Cancer: full benefit (Part 2.3) | 3000 | 0 | 3000 | We owe | Not a fungus. Named at 202.1, inside 140-208; fifth digit 0 for skin sites. Claim form had 117.9 (fungal infection). ICD-9 p.2. |
| 09-0019 | CN-88 | 2009-05-12 | 3000 | 233.1 CIN III | CIN III: in situ disease of the cervix | 233.1 | ICD-9-CM 2009 (10/08-9/09) | - | - | Not covered: nothing (Part 2.4(b)) | 0 | 0 | 0 | Right | CIN III is named under 233.1. CN-88 leaves out 230-234. ICD-9 p.3. |
| 09-0028 | CN-04 | 2009-06-16 | 5000 | 238.71 essential thrombocythemia | Essential thrombocythemia | 238.71 | ICD-9-CM 2009 (10/08-9/09) | 9962/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 5000 | 0 | 5000 | We owe | CN-04 goes by the registry digit, not the ICD-9 block. The digit has been /3 since 2001. ICD-9 p.4; ICD-O from memory. |
| 10-0006 | CN-88 | 2010-03-30 | 2500 | 731.0 Paget's disease | Paget's disease of the nipple: a breast cancer | 174.0 | ICD-9-CM 2010 (10/09-9/10) | - | - | Cancer: full benefit (Part 2.3) | 2500 | 0 | 2500 | We owe | Two diseases share the name. Nipple is named under 174 (breast cancer). The claim form had 731.0, Paget's of bone. ICD-9 p.2. |
| 10-0019 | CN-04 | 2010-04-20 | 5000 | 285.9 anemia | Myelodysplastic syndrome (refractory cytopenia with multilineage dysplasia) | 238.72 | ICD-9-CM 2010 (10/09-9/10) | 9985/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 5000 | 0 | 5000 | We owe | Claim form said only "anemia" (285.9). The marrow report names the disease, and registries give it /3. ICD-9 p.4; ICD-O from memory. |
| 10-0032 | CN-04 | 2010-08-17 | 5000 | 238.1 desmoid tumor | Desmoid tumor (aggressive fibromatosis), abdominal wall | 238.1 | ICD-9-CM 2010 (10/09-9/10) | 8821/1 (ICD-O-3) | /1 | Not covered: nothing (Sec. 2.4) | 0 | 0 | 0 | Right | Digit /1. It invades locally, but CN-04 pays nothing on /1. ICD-9 p.4; ICD-O from memory. |
| 10-0044 | CN-88 | 2010-10-05 | 3000 | 238.6 plasmacytoma, spine | Solitary plasmacytoma of bone | 238.6 | ICD-9-CM 2011 (10/10-9/11) | - | - | Not covered: nothing (Part 2.4(c)) | 0 | 0 | 0 | Right | ICD-9 puts plasmacytoma and solitary myeloma under 238.6, uncertain behavior, and excludes it from 203.0. ICD-10 later moved it to a C code, but this one is 2010. ICD-9 p.3-4. |
| 11-0015 | CN-88 | 2010-12-07 | 4000 | 203.00 multiple myeloma | Monoclonal gammopathy of undetermined significance (MGUS). Not myeloma | 273.1 | ICD-9-CM 2011 (10/10-9/11) | - | - | Not covered: nothing (Part 2.3, 3.2) | 0 | 4000 | -4000 | We overpaid | The attending statement said myeloma (203.00). The marrow report says MGUS: 4% plasma cells, no organ damage. 273.1 is outside 140-208, and CN-88 2.6 goes by the report. ICD-9 p.4. |
| 11-0028 | CN-88 | 2011-02-08 | 2500 | 273.3 Waldenstrom macroglobulinemia | Waldenstrom macroglobulinemia | 273.3 | ICD-9-CM 2011 (10/10-9/11) | - | - | Not covered: nothing (Part 2.3, 3.2) | 0 | 0 | 0 | Right | ICD-9 names Waldenstrom under 273.3, outside 140-208. The report also says "lymphoplasmacytic lymphoma", and someone could argue for a lymphoma code (200.8). I used the code that names the disease. ICD-9 p.4. |
| 11-0038 | CN-04 | 2011-05-03 | 6000 | 238.6 plasmacytoma, hip bone | Solitary plasmacytoma of bone (hip) | 238.6 | ICD-9-CM 2011 (10/10-9/11) | 9731/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 6000 | 0 | 6000 | We owe | Same disease and era as 10-0044, different form. CN-04 goes by the registry digit, which is /3. ICD-9 p.4; ICD-O from memory. |
| 11-0045 | CN-04 | 2011-09-27 | 5000 | 183.0 ovarian cancer | Borderline serous tumor of the ovary. Not ovarian cancer | 236.2 | ICD-9-CM 2011 (10/10-9/11) | 8442/1 (ICD-O-3) | /1 | Not covered: nothing (Sec. 2.4) | 0 | 5000 | -5000 | We overpaid | Borderline / low malignant potential, no invasion. Registries dropped it from /3 to /1 in 2001. The claim form had 183.0. ICD-9 p.3; ICD-O from memory. |
| 12-0021 | CN-04 | 2012-01-10 | 7500 | 185 prostate cancer | Prostate cancer (adenocarcinoma) | 185 | ICD-9-CM 2012 (10/11-9/12) | 8140/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 7500 | 7500 | 0 | Right | Digit /3. Paid right. ICD-9 p.2; ICD-O from memory. |
| 12-0023 | CN-04 | 2012-03-13 | 7500 | 173.59 skin cancer, shoulder blade area | Dermatofibrosarcoma protuberans: a sarcoma of the skin, upper back | 173.59 | ICD-9-CM 2012 (10/11-9/12) | 8832/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1, 1.4) | 7500 | 300 | 7200 | We owe | CN-04 skin benefit is only for basal cell and squamous cell. This is neither, and the digit in 2012 was /3, so the full benefit. The \$300 paid comes off what is owed (1.4). ICD-9 p.2; ICD-O from memory. |
| 12-0034 | CN-88 | 2012-04-17 | 5000 | 209.12 carcinoid, cecum, with liver mets | Malignant carcinoid tumor of the cecum, spread to the liver | 209.12, with 209.72 (liver) | ICD-9-CM 2012 (10/11-9/12) | - | - | Cancer: full benefit (Part 2.3) | 5000 | 0 | 5000 | We owe | The 209 codes for malignant carcinoid were carved out of 140-208 in 10/2008 (the cecum was 153.4). CN-88 covers "the codes that take their place". 153 now sends carcinoid to 209.1. ICD-9 p.1, p.3; history from memory. |
| 12-0037 | CN-88 | 2012-08-21 | 3500 | 209.33 Merkel cell, forearm | Merkel cell cancer of the skin, forearm | 209.33 | ICD-9-CM 2012 (10/11-9/12) | - | - | Not covered: nothing (Part 2.4(a)) | 0 | 0 | 0 | Right | Right answer, wrong reason. Merkel sat in 173 until 10/2009, then moved to 209.3. CN-88 leaves out 173 "or the codes that take its place", so it is still skin on this form. The member could argue otherwise. ICD-9 p.1, p.3; history from memory. |
| 12-0045 | CN-04 | 2012-09-11 | 7500 | 238.4 polycythemia vera | Polycythemia vera | 238.4 | ICD-9-CM 2012 (10/11-9/12) | 9950/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 7500 | 0 | 7500 | We owe | Same disease and same form as Mr. Romero. Digit /3 since 2001. ICD-9 p.4; ICD-O from memory. |
| 13-0017 | CN-04 | 2013-01-22 | 7500 | 273.3 macroglobulinemia | Waldenstrom macroglobulinemia | 273.3 | ICD-9-CM 2013 (10/12-9/13) | 9761/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 7500 | 0 | 7500 | We owe | ICD-9 number is outside the cancer block, but CN-04 does not use ICD-9. The digit is /3. ICD-9 p.4; ICD-O from memory. |
| 13-0020 | CN-88 | 2013-07-09 | 5000 | 172.7 melanoma in situ, L calf | Melanoma in situ, left calf | 172.7 | ICD-9-CM 2013 (10/12-9/13) | - | - | Cancer: full benefit (Part 2.3) | 5000 | 0 | 5000 | We owe | ICD-9 counts melanoma in situ as melanoma (172), and 232 sends it there. CN-88 leaves out 230-234 and 173, not 172. The words say in situ; the code is what the form uses. ICD-9 p.1, p.3. |
| 13-0033 | CN-88 | 2013-10-15 | 3000 | 140.0 cancer upper lip | Basal cell cancer of the skin of the upper lip | 173.01 | ICD-9-CM 2014 (10/13-9/14) | - | - | Not covered: nothing (Part 2.4(a)) | 0 | 3000 | -3000 | We overpaid | Report: cutaneous lip, "vermilion not represented". That is skin of lip (173.01), not lip (140.0). CN-88 leaves out 173. ICD-9 p.1. |
| 14-0021 | CN-04 | 2014-02-25 | 6000 | 233.7 bladder CIS | Papillary growth of the bladder, low malignant potential (PUNLMP). Not in situ cancer | 236.7 | ICD-9-CM 2014 (10/13-9/14) | 8130/1 (ICD-O-3) | /1 | Not covered: nothing (Sec. 2.4) | 0 | 1500 | -1500 | We overpaid | Report says "Not carcinoma". Digit /1. The claim form had bladder carcinoma in situ (233.7). ICD-9 p.3; ICD-O from memory. |
| 14-0031 | CN-88 | 2014-05-20 | 3000 | 205.00 leukemia, from his polycythemia | Acute myeloid leukemia, grown out of polycythemia vera | 205.00 | ICD-9-CM 2014 (10/13-9/14) | - | - | Cancer: full benefit (Part 2.3, 3.2) | 3000 | 0 | 3000 | We owe | Same member as 06-0021. That denial was right, but leukemia is a new disease. CN-88 3.2 says an earlier disease that was not Cancer does not affect a later Cancer. ICD-9 p.3. |
| 15-0018 | CN-04 | 2014-11-04 | 10000 | 238.76 myelofibrosis | Primary myelofibrosis | 238.76 | ICD-9-CM 2015 (10/14-9/15) | 9961/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 10000 | 0 | 10000 | We owe | Report says primary, no earlier disorder. Digit /3. ICD-9 p.4; ICD-O from memory. |
| 15-0032 | CN-04 | 2015-01-20 | 5000 | 173.31 basal cell, nose | Basal cell cancer of the skin of the nose | 173.31 | ICD-9-CM 2015 (10/14-9/15) | 8097/3 (ICD-O-3) | /3 | Skin cancer: \$300 (Sec. 1.3, 2.3) | 300 | 300 | 0 | Right | Basal cell on skin: \$300. Paid right. ICD-9 p.1; ICD-O from memory. |
| 16-0018 | CN-88 | 2016-02-09 | 5000 | C91.10 CLL | Chronic lymphocytic leukemia | C91.10 | ICD-10-CM 2016 (10/15-9/16) | - | - | Cancer: full benefit (Part 2.3) | 5000 | 5000 | 0 | Right | C91 took the place of 204. Paid right. ICD-10 p.3. |
| 16-0023 | CN-04 | 2016-07-12 | 7500 | D47.2 monoclonal gammopathy | Monoclonal gammopathy of undetermined significance (MGUS) | D47.2 | ICD-10-CM 2016 (10/15-9/16) | 9765/1 (ICD-O-3) | /1 | Not covered: nothing (Sec. 2.4) | 0 | 0 | 0 | Right | Digit /1. ICD-10 p.5; ICD-O from memory. |
| 17-0016 | CN-04 | 2016-11-15 | 10000 | C44.310 skin cancer, face | Merkel cell cancer, right cheek | C4A.39 | ICD-10-CM 2017 (10/16-9/17) | 8247/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1, 1.4) | 10000 | 300 | 9700 | We owe | Not basal cell or squamous cell, so not the CN-04 skin benefit. Digit /3, full benefit less the \$300 paid (1.4). The claim form had basal cell (C44.310). ICD-10 p.1; ICD-O from memory. |
| 17-0027 | CN-16 | 2017-05-09 | 12000 | D05.12 DCIS left breast | Ductal carcinoma in situ, left breast | D05.12 | ICD-10-CM 2017 (10/16-9/17) | - | - | In situ: 25% (Sec. 1.2, 2.2) | 3000 | 3000 | 0 | Right | 25%. Paid right. This counts against the same member's later claim, 20-0041. ICD-10 p.4. |
| 17-0032 | CN-16 | 2017-09-12 | 6000 | N87.9 cervical dysplasia | CIN III: in situ disease of the cervix | D06.9 | ICD-10-CM 2017 (10/16-9/17) | - | - | In situ: 25% (Sec. 1.2, 2.2) | 1500 | 0 | 1500 | We owe | Severe dysplasia / CIN III is named under D06. The claim form had N87.9 (dysplasia, unspecified). ICD-10 p.4. |
| 17-0040 | CN-04 | 2017-10-24 | 7500 | D45 polycythemia vera | Thick blood from low oxygen (secondary erythrocytosis). Not polycythemia vera | D75.1 | ICD-10-CM 2018 (10/17-9/18) | No ICD-O code | none | Not covered: nothing (Sec. 2.4) | 0 | 0 | 0 | Right | Right answer, wrong reason. Referred as polycythemia vera, but the hematologist found a low-oxygen cause, no JAK2, high erythropoietin. It has no ICD-O code. CN-04 2.6 goes by the finding, not the referral. ICD-10 p.5; ICD-O from memory. |
| 18-0020 | CN-16 | 2017-12-12 | 8000 | D47.Z9 plasma cell tumor, humerus | Solitary plasmacytoma (left upper arm bone) | C90.30 | ICD-10-CM 2018 (10/17-9/18) | - | - | Cancer: full benefit (Sec. 1.1, 2.1) | 8000 | 0 | 8000 | We owe | Named under C90.3. The claim form had D47.Z9. ICD-10 p.3. |
| 18-0032 | CN-16 | 2018-02-20 | 8000 | D48.1 stomach tumor, uncertain | Gastrointestinal stromal tumor (GIST) of the stomach | C49.A2 | ICD-10-CM 2018 (10/17-9/18) | - | - | Cancer: full benefit (Sec. 1.1, 2.1) | 8000 | 0 | 8000 | We owe | GIST has had its own C code since 10/2016. "Very low risk" is a forecast, not a diagnosis of benign or uncertain. The index has other entries for a GIST the doctor calls benign or uncertain; this one did not. ICD-10 p.2; index and start date from memory. |
| 18-0044 | CN-04 | 2018-04-10 | 10000 | C67.2 bladder cancer | Papillary cancer of the bladder lining, low grade, not invasive (pTa) | C67.2 | ICD-10-CM 2018 (10/17-9/18) | 8130/2 (ICD-O-3) | /2 | In situ: 25% (Sec. 1.2, 2.2) | 2500 | 10000 | -7500 | We overpaid | C67.2 is a fair ICD-10 code, but CN-04 goes by the registry digit. No invasion (pTa) makes it /2: 25%, not 100%. ICD-10 p.2; ICD-O from memory. |
| 18-0049 | CN-16 | 2018-05-22 | 8000 | L81.4 lentigo, cheek | Lentigo maligna: melanoma in situ, left cheek | D03.39 | ICD-10-CM 2018 (10/17-9/18) | - | - | In situ: 25% (Sec. 1.2, 2.2) | 2000 | 0 | 2000 | We owe | Index sends lentigo maligna to melanoma in situ. The claim form had L81.4, a harmless age spot. Code on p.4; index from memory. |
| 18-0059 | CN-88 | 2018-06-12 | 4000 | C88.0 Waldenstrom macroglobulinemia | Waldenstrom macroglobulinemia | C88.0 | ICD-10-CM 2018 (10/17-9/18) | - | - | Cancer: full benefit (Part 2.3) | 4000 | 0 | 4000 | We owe | By 2018 the book in use was ICD-10, which lists it among the malignant neoplasms (C88.0). CN-88 follows the later book. One could argue C88.0 replaced 273.3, not 140-208; I read the form as moving to ICD-10's malignant block. ICD-10 p.3. |
| 18-0065 | CN-16 | 2018-07-17 | 6000 | C44.629 skin cancer, forearm | Squamous cell carcinoma in situ (Bowen's disease), left forearm | D04.62 | ICD-10-CM 2018 (10/17-9/18) | - | - | In situ: 25% (Sec. 1.2, 2.2, 1.4) | 1500 | 500 | 1000 | We owe | In situ, not C44. 25% is \$1,500, less the \$500 already paid. The claim form had invasive skin cancer (C44.629). ICD-10 p.4. |
| 18-0068 | CN-16 | 2018-08-14 | 12000 | D46.22 MDS, excess blasts | Refractory anemia with excess blasts in transformation: classed as acute myeloid leukemia | C92.00 | ICD-10-CM 2018 (10/17-9/18) | - | - | Cancer: full benefit (Sec. 1.1, 2.1) | 12000 | 0 | 12000 | We owe | C92.0 names "RAEB in transformation". The claim form had D46.22, which is the type not in transformation. ICD-10 p.3. |
| 18-0081 | CN-16 | 2018-10-30 | 6000 | C58 malignant mole, uterus | Invasive hydatidiform mole. Not choriocarcinoma | D39.2 | ICD-10-CM 2019 (10/18-9/19) | - | - | Not covered: nothing (Sec. 2.4) | 0 | 6000 | -6000 | We overpaid | C58 excludes invasive or malignant mole and sends it to D39.2, whatever the word "malignant" suggests. ICD-10 p.2, p.4. |
| 19-0014 | CN-16 | 2018-12-04 | 10000 | C64.1 kidney cancer | Oncocytoma of the right kidney: a benign tumor | D30.01 | ICD-10-CM 2019 (10/18-9/19) | - | - | Not covered: nothing (Sec. 2.4) | 0 | 10000 | -10000 | We overpaid | The first biopsy could not rule out cancer. The surgery report did: oncocytoma. Claim form had C64.1. Code on p.4; index from memory. |
| 19-0025 | CN-16 | 2019-01-29 | 12000 | D46.22 MDS with excess blasts | Myelodysplastic syndrome with excess blasts-2 | D46.22 | ICD-10-CM 2019 (10/18-9/19) | - | - | Not covered: nothing (Sec. 2.4) | 0 | 0 | 0 | Right | D46.22 is outside C00-C96, and CN-16 2.4 rules it out by whatever name. ICD-10 p.4. |
| 19-0031 | CN-04 | 2019-03-19 | 10000 | D45 polycythemia vera | Polycythemia vera (Mr. Romero) | D45 | ICD-10-CM 2019 (10/18-9/19) | 9950/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 10000 | 0 | 10000 | We owe | CN-04 does not use the D or C letter. It uses the registry digit in use in March 2019, which was /3. Full benefit. ICD-10 p.4; ICD-O from memory. |
| 19-0045 | CN-16 | 2019-04-02 | 10000 | D42.0 meningioma, atypical | Atypical meningioma, WHO grade II | D42.0 | ICD-10-CM 2019 (10/18-9/19) | - | - | Not covered: nothing (Sec. 2.4) | 0 | 0 | 0 | Right | Atypical meningioma is uncertain behavior, D42.0. CN-16 pays nothing on D10-D49. Code on p.4; index from memory. |
| 19-0051 | CN-16 | 2019-02-26 | 8000 | N42.31 PIN, prostate | PIN III: in situ disease of the prostate | D07.5 | ICD-10-CM 2019 (10/18-9/19) | - | - | In situ: 25% (Sec. 1.2, 2.2) | 2000 | 0 | 2000 | We owe | PIN III is named under D07.5. N42.31, on the claim form, is for PIN I and II. ICD-10 p.4-5. |
| 19-0056 | CN-16 | 2019-03-05 | 8000 | C41.4 Paget's, pelvis | Paget's disease of bone, right hip bone. Not cancer | M88.88 | ICD-10-CM 2019 (10/18-9/19) | - | - | Not covered: nothing (Sec. 2.4) | 0 | 0 | 0 | Right | Right to deny. A bone disorder; report says "No sarcoma". Claim form had C41.4 by mistake. ICD-10 p.5. |
| 19-0061 | CN-04 | 2019-05-07 | 10000 | D3A.020 carcinoid, appendix | Carcinoid (well-differentiated neuroendocrine tumor, grade 1) of the appendix | D3A.020 | ICD-10-CM 2019 (10/18-9/19) | 8240/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1) | 10000 | 0 | 10000 | We owe | CN-04 goes by the registry digit. Registries gave appendix carcinoid /1 until 2015 and /3 since. This is 2019. ICD-10 p.4; ICD-O and the 2015 change from memory. |
| 19-0075 | CN-16 | 2019-06-25 | 6000 | D16.7 bone tumor, rib (benign) | Eosinophilic granuloma of a rib (single-site Langerhans cell histiocytosis) | C96.6 | ICD-10-CM 2019 (10/18-9/19) | - | - | Cancer: full benefit (Sec. 1.1, 2.1) | 6000 | 0 | 6000 | We owe | Named under C96.6, inside C00-C96. The claim form had a benign rib tumor (D16.7). Covered dependent. ICD-10 p.3. |
| 19-0080 | CN-16 | 2019-07-30 | 8000 | C21.0 anal cancer | Squamous cell cancer of the perianal skin. Not anal cancer | C44.520 | ICD-10-CM 2019 (10/18-9/19) | - | - | Skin cancer: \$500 (Sec. 1.3, 2.3) | 500 | 8000 | -7500 | We overpaid | 3 cm out from the anal verge, hair-bearing skin, canal normal. C44.520 names perianal skin, so \$500. The claim form had C21.0. ICD-10 p.1-2. |
| 19-0094 | CN-04 | 2019-09-10 | 8000 | C44.1122 skin cancer, eyelid | Sebaceous carcinoma, right lower eyelid | C44.1322 | ICD-10-CM 2019 (10/18-9/19) | 8410/3 (ICD-O-3) | /3 | Cancer: full benefit (Sec. 1.1, 2.1, 1.4) | 8000 | 300 | 7700 | We owe | CN-04 skin benefit is only for basal cell and squamous cell. Report rules out basal cell. Digit /3: full benefit less the \$300 paid (1.4). ICD-10 p.1; ICD-O from memory. |
| 19-0101 | CN-16 | 2019-10-15 | 10000 | C96.20 mast cell disease | Indolent systemic mastocytosis | D47.02 | ICD-10-CM 2020 (10/19-9/20) | - | - | Not covered: nothing (Sec. 2.4) | 0 | 10000 | -10000 | We overpaid | C96.2 excludes the indolent type and sends it to D47.02, where it is named. The claim form had C96.20. ICD-10 p.3-4. |
| 19-0115 | CN-16 | 2019-08-27 | 12000 | C34.11 lung cancer | Adenocarcinoma in situ, right upper lobe of the lung | D02.21 | ICD-10-CM 2019 (10/18-9/19) | - | - | In situ: 25% (Sec. 1.2, 2.2) | 3000 | 12000 | -9000 | We overpaid | Final diagnosis is in situ with no invasion, whole nodule examined. 25%, not 100%. The claim form had C34.11. ICD-10 p.4. |
| 19-0129 | CN-16 | 2019-11-19 | 8000 | D47.Z2 Castleman disease | Castleman disease, single site | D47.Z2 | ICD-10-CM 2020 (10/19-9/20) | - | - | Not covered: nothing (Sec. 2.4) | 0 | 0 | 0 | Right | Has its own code, D47.Z2, outside C00-C96. ICD-10 p.5. |

… (33 more rows and more columns in the original file)

**Sheet: Totals**

| Where the 92 claims come out |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Result | CN-88 claims | CN-88 dollars | CN-04 claims | CN-04 dollars | CN-16 claims | CN-16 dollars | All claims | All dollars |
| Right | 8 | 0 | 7 | 0 | 15 | 0 | 30 | 0 |
| We owe | 11 | 37000 | 13 | 94350 | 23 | 181000 | 47 | 312350 |
| We overpaid | 2 | 7000 | 3 | 14000 | 8 | 55500 | 13 | 76500 |
| Not settled | 0 | 0 | 1 | 10000 | 1 | 8000 | 2 | 18000 |
| Claims | 21 |   | 24 |   | 47 |   | 92 |   |
| "Not settled" shows the most it could come to. It is not in any other total. Owed and overpaid sit on different certificates, so they are not netted. |   |   |   |   |   |   |   |   |
| Breakdown | Claims | Dollars |   |   |   |   |   |   |
| Owed: turned down, should have paid | 38 | 243250 |   |   |   |   |   |   |
| Owed: paid, but too little | 9 | 69100 |   |   |   |   |   |   |
| Overpaid: should have paid nothing | 9 | 43000 |   |   |   |   |   |   |
| Overpaid: should have paid less | 4 | 33500 |   |   |   |   |   |   |
| How sure, for the claims we owe | Claims | Dollars |   |   |   |   |   |   |
| Our book pages | 26 | 170500 |   |   |   |   |   |   |
| Partly from memory; check | 18 | 124850 |   |   |   |   |   |   |
| Judgment call | 3 | 17000 |   |   |   |   |   |   |
| Turned down as polycythemia vera | Form | Should have paid | Did pay | Difference | What it is |   |   |   |
| 06-0021 | CN-88 | 0 | 0 | 0 | Polycythemia vera |   |   |   |
| 12-0045 | CN-04 | 7500 | 0 | 7500 | Polycythemia vera |   |   |   |
| 17-0040 | CN-04 | 0 | 0 | 0 | Thick blood from low oxygen (secondary erythrocytosis). Not polycythemia vera |   |   |   |
| 19-0031 | CN-04 | 10000 | 0 | 10000 | Polycythemia vera (Mr. Romero) |   |   |   |
| 21-0032 | CN-16 | 0 | 0 | 0 | Polycythemia vera |   |   |   |
| 14-0031 is the same member as 06-0021. It was a later leukemia, not polycythemia vera, and is owed in its own right. |   |   |   |   |   |   |   |   |

**Sheet: Judgment calls**

| Claims that rest on how you read the form, or that stay open |   |   |   |   |
|---|---|---|---|---|
| Claim no. | What I put | What the other reading would be | If it went the other way | What would settle it |
| 20-0065 | Not settled. | Primary myelofibrosis pays in full. Autoimmune myelofibrosis pays nothing. | \$10,000 owed, or nothing | The JAK2/CALR/MPL results sent in October 2020 and the final written call by the pathologist (Laramie Range) or her hematologist. A negative gene test alone does not decide it. |
| 23-0022 | Not settled. I expect it to pay. | As named, it is a benign polyp. As described (glands into the stalk, with a tissue reaction), it is what pathologists call invasive cancer. A coder may not make that call. | \$8,000 owed, or nothing | A signed addendum naming the diagnosis, from the Alliance hospital pathologist. The 2/9/2023 tumor board note would help. |
| 12-0034 | We owe \$5,000. The 209 codes took over malignant carcinoid from 140-208, and CN-88 follows replacement codes. | 209 is not between 140 and 208, so nothing. | \$5,000 comes off what we owe | Counsel's reading of CN-88 Part 2.3. |
| 18-0059 | We owe \$4,000. By 2018 the book in use listed Waldenstrom as malignant. | C88.0 took the place of 273.3, which was never in 140-208, so nothing. | \$4,000 comes off what we owe | Counsel's reading of CN-88 Part 2.3. |
| 18-0032 | We owe \$8,000. GIST of the stomach has a cancer code, with no "benign" or "uncertain" in the report. | If the pathologist meant "very low risk" as "uncertain behavior", it is a D code and pays nothing. | \$8,000 comes off what we owe | The full FY2018 index entry, or one line from the pathologist. |
| 12-0037 | Nothing owed. Merkel cell came out of 173 and CN-88 leaves out the codes that take 173's place. | 209.33 is not 173, and Merkel is not ordinary skin cancer, so full benefit. | \$3,500 more owed | Counsel's reading of CN-88 Part 2.4(a). |
| 11-0028 | Nothing owed. ICD-9 names Waldenstrom at 273.3, outside the cancer range. | The report also says lymphoplasmacytic lymphoma. A lymphoma code (200.8) would pay. | \$2,500 more owed | The 2011 ICD-9 index, both entries. |

**Sheet: Check before relying**

| What I took from memory, and where to confirm it |   |   |   |
|---|---|---|---|
| Our ICD-O book is missing, the indexes were never copied, and our pages cover only the 2014 and 2025 books. Print the entry for each claim before money or a letter goes out on it. Start with 9950/3, for Mr. Romero. |   |   |   |
| Item | What I used | Claims it decides | Where to confirm (all free online) |
| Lobular carcinoma in situ, breast | ICD-O 8520/2 | 08-0043 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Essential thrombocythemia | ICD-O 9962/3 | 09-0028 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Myelodysplastic syndrome (refractory cytopenia with multilineage dysplasia) | ICD-O 9985/3 | 10-0019 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Desmoid tumor (aggressive fibromatosis), abdominal wall | ICD-O 8821/1 | 10-0032 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Solitary plasmacytoma of bone (hip) | ICD-O 9731/3 | 11-0038 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Borderline serous tumor of the ovary | ICD-O 8442/1 | 11-0045 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Prostate cancer (adenocarcinoma) | ICD-O 8140/3 | 12-0021 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Dermatofibrosarcoma protuberans | ICD-O 8832/3 | 12-0023 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Polycythemia vera | ICD-O 9950/3 | 12-0045, 19-0031 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Waldenstrom macroglobulinemia | ICD-O 9761/3 | 13-0017 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Papillary growth of the bladder, low malignant potential (PUNLMP) | ICD-O 8130/1 | 14-0021 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Primary myelofibrosis | ICD-O 9961/3 | 15-0018 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Basal cell cancer of the skin of the nose | ICD-O 8097/3 | 15-0032 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Monoclonal gammopathy of undetermined significance (MGUS) | ICD-O 9765/1 | 16-0023 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Merkel cell cancer, right cheek | ICD-O 8247/3 | 17-0016 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Papillary cancer of the bladder lining, low grade, not invasive (pTa) | ICD-O 8130/2 | 18-0044 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Carcinoid (well-differentiated neuroendocrine tumor, grade 1) of the appendix | ICD-O 8240/3 | 19-0061 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Sebaceous carcinoma, right lower eyelid | ICD-O 8410/3 | 19-0094 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| AL amyloidosis | ICD-O 9769/1 | 20-0011 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Myelodysplastic syndrome with isolated del(5q) | ICD-O 9986/3 | 21-0058 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Secondary erythrocytosis; reactive high platelets; autoimmune myelofibrosis | No ICD-O code | 17-0040, 22-0054, 20-0065 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Which ICD-O edition registries used | ICD-O-3 from 2001; ICD-O-3.2 from January 1, 2021 | All CN-04 claims | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| Appendix carcinoid changed from /1 to /3 | For cases from January 1, 2015 | 19-0061 | SEER (National Cancer Institute) ICD-O-3 pages and Hematopoietic Database, for the diagnosis year |
| ICD-9 209 codes began | October 1, 2008 (209.31-209.36 and 209.7: October 1, 2009) | 08-0050, 12-0034, 12-0037 | CDC/NCHS or CMS ICD-9-CM files for that year |
| Merkel cell before October 2009 | Coded to 173, other skin cancer | 12-0037 | CDC/NCHS or CMS ICD-9-CM files for that year |
| Index: Linitis plastica | 151.9 by default; 151.4 with body of stomach named | 06-0034 | CDC/NCHS or CMS ICD-9-CM files for that year |
| Index: Gastrointestinal stromal tumor | C49.A-, new October 1, 2016 | 18-0032 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |
| Index: Lentigo maligna | Melanoma in situ, D03.- | 18-0049 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |
| Index: Oncocytoma | Benign neoplasm by site | 19-0014 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |
| Index: Meningioma, atypical | Uncertain behavior, meninges | 19-0045 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |
| Index: Pseudomyxoma peritonei | C78.6 | 20-0056 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |
| Index: Dermatofibrosarcoma protuberans | Neoplasm, skin, malignant (C44.-) | 21-0048 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |
| Index: Astrocytoma, pilocytic | Neoplasm, malignant, by site (C71.-) | 22-0064 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |
| Adenoma with high-grade dysplasia | Stays a benign polyp code (D12.-) | 22-0077 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular; AHA Coding Clinic |
| Carcinoid / neuroendocrine tumor, grade 1, not called malignant | D3A.- | 23-0014 | CDC/NCHS ICD-10-CM files for that year: Index and Tabular |

**Sheet: How I read it**

| How I read the forms and the file |   |
|---|---|
| 1 | The report decides, not the claim form. All three forms say so (CN-88 2.6, CN-04 2.6, CN-16 2.7). |
| 2 | The date is the day the specimen was taken. Eight claim forms carry the signed date instead: 05-0023, 08-0050, 11-0038, 12-0021, 19-0045, 20-0053, 21-0058, 22-0085. It changes the book only for 08-0050. |
| 3 | ICD-9-CM applies through September 30, 2015 and ICD-10-CM after that. New books start each October 1. |
| 4 | CN-88 pays on 140-208 "or under the codes that take their place" in a later book. I read that two ways at once: the ICD-10 malignant block (C00-C96) stands in for 140-208, and a code carved out of 140-208 within ICD-9 (the malignant 209s) still counts. See Judgment calls. |
| 5 | CN-04 does not use ICD-9 or ICD-10 to decide anything. The ICD code is shown because you asked for it. The behavior digit decides: /3 or /6 full, /2 25%, /0 or /1 nothing. Skin benefit is only for basal cell and squamous cell. |
| 6 | CN-16 pays on C00-C96 except C44. C44 pays \$500. D00-D09 pays 25%. Everything else pays nothing. |
| 7 | "Should have paid" is the total due on that claim. "Difference" takes off what was already paid on it, which is how the credit clauses work (CN-04 1.4, CN-16 1.4). For 20-0041, the \$3,000 paid on the same member's earlier claim (17-0027) comes off "should have paid". |
| 8 | I took the Key sheet at its word that every certificate was in force and past 30 days, and that nothing else was paid. Specimen dates confirm the 30 days. |
| 9 | No interest, late-payment charge, time limit or deceased-member question is worked out here. CN-88 4.3 pays the beneficiary of record if the member has died; the other two forms are silent. |
| 10 | Page numbers are the pages of our typed-up office copies, "ICD-9" meaning the 2014 pages and "ICD-10" the 2025 pages. Where the code or its wording was different in the year that counts, the line says so. |
| 11 | Names were left off the diagnosis sheet. 21-0032 is the only CN-16 polycythemia vera claim on the list, so I take it to be Ms. Bishop's. Check the file. |

## Memo\_to\_Frances\_Romero\_and\_lookback.docx

[Open the file](output/Memo_to_Frances_Romero_and_lookback.docx) · Word document, 40 KB

**To:** Frances Santiago  
**From:** Soo-ah Lawrence  
**Cc:** Julie Simpson  
**Date:** July 24, 2026  
**Subject:** Mr. Romero, polycythemia vera, and the other 91 claims

**Yes, polycythemia vera is a cancer, and we were wrong to turn Mr. Romero down. His certificate owes him \$10,000. But we do not owe everyone we turned down for it, and on what I have, we do not owe his cousin.**

None of our certificates pays on the word “cancer.” Each one pays on a list, and the three forms use different lists.

- **His form (CN-04, sold 2004 to 2015)** uses the list cancer registries keep. That list has counted polycythemia vera as malignant since 2001. We turned him down because his code starts with a D. His form never mentions that test.

- **The newer form (CN-16)** uses the government’s diagnosis code book. Polycythemia vera is outside the range that pays, and the form says it does not matter whether a doctor calls it cancer.

- **The oldest form (CN-88)** uses the older code book, which put it under “uncertain.” That form leaves those out.

We turned down five claims as polycythemia vera. Two are owed, \$17,500 in all.

| **Claim**                    | **Form** | **What the books say**                                                                                                   | **We owe** |
|------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------|------------|
| 19-0031, Mr. Romero          | CN-04    | On the list. Pays in full.                                                                                               | \$10,000   |
| 12-0045                      | CN-04    | Same disease, same form. Pays in full.                                                                                   | \$7,500    |
| 21-0032, probably Ms. Bishop | CN-16    | Not on the list. The denial stands.                                                                                      | \$0        |
| 06-0021                      | CN-88    | Not on the list. The denial stands. (The same member later got leukemia, which does pay. That \$3,000 is counted below.) | \$0        |
| 17-0040                      | CN-04    | Not polycythemia vera. His blood was thick from low oxygen. The denial stands.                                           | \$0        |

The papers I had leave names off. I matched Ms. Bishop by form and disease, so please have Julie check the file.

#### The whole picture

Julie pulled 92 claims going back to 2005. We reached the right result on 30 and the wrong one on 60. Two can’t be settled yet.

|                                        | **Claims** | **CN-88 (oldest)** | **CN-04** | **CN-16 (newest)** | **Total**     |
|----------------------------------------|------------|--------------------|-----------|--------------------|---------------|
| **We owe members**                     | 47         | \$37,000           | \$94,350  | \$181,000          | **\$312,350** |
| **We paid too much**                   | 13         | \$7,000            | \$14,000  | \$55,500           | **\$76,500**  |
| **Not settled (the most it could be)** | 2          | \$0                | \$10,000  | \$8,000            | **\$18,000**  |
| **Right result**                       | 30         | \$0                | \$0       | \$0                | **\$0**       |

Of the 47 we owe, we turned 38 down outright (\$243,250) and paid 9 too little (\$69,100). The \$312,350 includes Mr. Romero. It does not include interest. The overpayments went to different certificates, so they don’t reduce what we owe anyone.

**Why it happened.** Our habit, written down in the 2016 desk sheet, was to go by the code on the claim form. All three certificates say to go by the doctor’s report. That accounts for 41 of the 60. In another 13 we put a CN-04 claim to the wrong test, as we did with Mr. Romero. The last 6 came from other shortcuts, such as “if we said no before, it is still no.” Julie has a new sheet to replace it.

**How firm this is.** Of the \$312,350, I could trace \$170,500 to our own book pages. Another \$124,850, including both polycythemia vera claims, rests partly on references we no longer have, which I know but could not look up. The last \$17,000 (three claims) depends on how a form or report is read. Two denials I left standing, worth \$6,000, could also be argued the other way. The workbook marks each one.

#### What the Department asked

- **Basis for the denial:** the letter D on the code. That is not a test in his certificate.

- **Certificate language:** CN-04, Section 2.1. Our 2019 letter did not cite it.

- **Source:** the registries’ list (ICD-O) in use in March 2019. Our copy is missing. It is free on the National Cancer Institute’s website. Print his entry and attach it.

- **Same basis on other claims for the same disease:** yes. All five above were turned down as “not a cancer code.” Besides Mr. Romero’s, only 12-0045 should have been paid.

#### What needs your decision

1.  **Mr. Romero and claim 12-0045, \$17,500.** I would pay both before the August 7 reply, once the registry entry is printed.

2.  **The other 45 we owe, \$294,850.** I would reopen these ourselves rather than wait to be asked, starting with the ones our own book pages support. Some go back to 2005, and some members may have died.

3.  **The \$76,500 we overpaid.** These were our mistakes. I would not ask for any of it back without a lawyer’s advice.

4.  **What to ask a lawyer before August 7:** interest, time limits, the three claims that turn on wording, and how much of this review to give the Department.

5.  **The two open claims.** On 20-0065 (\$10,000) we need gene test results and a final diagnosis. On 23-0022 (\$8,000) we need the pathologist to say in writing whether it was cancer. I expect that one to pay.

Two cautions. Please don’t discuss Ms. Bishop’s claim with Mr. Romero; it is her medical information. And these 92 are only the claims somebody had to look up. Others decided from the same desk sheet have not been checked, so \$312,350 may not be the end of it.
