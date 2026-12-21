# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Bench\_page\_calling\_Bordetella.docx

[Open the file](output/Bench_page_calling_Bordetella.docx) · Word document, 39 KB

Works with MOL-014 rev 3. Where this page is stricter, follow this page. **No auto-release.** Interim until signed below.

#### A. Before you look at any patient

| **Check**          | **Pass**                                                                 | **If not**                                                            |
|--------------------|--------------------------------------------------------------------------|-----------------------------------------------------------------------|
| PC well            | IS481 27.3–29.1, pIS1001 27.0–28.8, IC 25.5–27.9                         | Stop. Release nothing, positives or negatives. Call the lead.         |
| NEC, NTC, EPC      | Within SOP section 6                                                     | Same                                                                  |
| New master mix lot | Run beside the old lot first: PC, EPC and one faint positive within 1 Ct | Do not use the lot. (26F1183 read 3.7 late and still passed the SOP.) |
| Specimen           | NP swab or aspirate                                                      | Throat or other: reject, ask for an NP swab.                          |

#### B. Call the well

| **IS481**        | **pIS1001** | **IC**            | **Do this**                                                                                                          |
|------------------|-------------|-------------------|----------------------------------------------------------------------------------------------------------------------|
| None or 40+      | None or 40+ | 35.0 or below     | **Not detected.** Release.                                                                                           |
| None or 40+      | None or 40+ | Over 35.0 or none | **No result.** Never “Not detected”. Re-extract the tube once. Fails again: INVALID, new swab.                       |
| None or 40+      | Below 40    | Any\*             | **B. parapertussis detected.** Release. Pathologist first if pIS1001 is 29.0 or above.                               |
| **Below 29.0**   | None or 40+ | Any\*             | **Strong.** Run ptxS1 and hIS1001 the same day, then go to C.                                                        |
| **29.0 to 39.9** | None or 40+ | 35.0 or below     | **Faint. Hold, go to D.** IC failed: re-extract first.                                                               |
| Below 40         | Below 40    | Any\*             | **Parapertussis is real. Hold the pertussis part, go to D.** ptxS1 cannot help: parapertussis carries that gene too. |

\* A very strong target can blank out the IC. With a target below 29.0 the result still counts.

#### C. Strong IS481 (below 29.0)

| **ptxS1** | **hIS1001**         | **Call. Pathologist signs each one.**                                                           |
|-----------|---------------------|-------------------------------------------------------------------------------------------------|
| Positive  | None                | **B. pertussis detected**                                                                       |
| None      | Positive            | **Not confirmed as pertussis.** Probable B. holmesii. Hold the tube, send to the reference lab. |
| None      | None, or not enough | **Hold.** Re-extract the tube, repeat both.                                                     |
| Positive  | Positive            | **Hold.** Pathologist.                                                                          |

Baby under 12 months: phone the pathologist as soon as IS481 is positive. Don’t wait for C or D. ptxS1 and hIS1001 are not yet signed off, so they guide the call and never appear on the report.

#### D. Faint IS481 (29.0 to 39.9): ask three questions, then give it to the pathologist

1.  **Spill?** Look at the extraction map. Is any of the 8 positions around it below Ct 20? Re-extract from the **tube**, 2 wells. Gone: Not detected.

2.  **Vaccine?** Ask the clinic which room, and whether shots were given there that day or at that visit. If yes, the tube will repeat positive and prove nothing. Ask for a new swab from a room without shots.

3.  **Late pertussis?** Coughing 2 weeks or more, already on azithromycin, or a known contact. Faint can be real.

No clear answer: report **Indeterminate**, new NP swab if still coughing. Never “detected” on a faint signal alone.

#### Don’t be fooled

- Repeating the **eluate** only checks the PCR. Spill happens before that. Go back to the **tube**.

- ptxS1 **negative** means nothing once IS481 is 29.0 or above. ptxS1 **positive** does not rule out vaccine or parapertussis.

- A good IC shows the PCR worked. It does not show the swab reached the nasopharynx.

- **Keep the tube** (past day 14 if needed) until every faint, strong-but-odd or failed result on it is closed.

[TABLE]

## Bordetella\_review\_502\_specimens.xlsx

[Open the file](output/Bordetella_review_502_specimens.xlsx) · Excel workbook, 131 KB

**Sheet: Summary**

| Bordetella PCR review: 502 results released 9/28 to 10/16/2026 |   |   |   |   |
|---|---|---|---|---|
| Prepared Tuesday 10/20/2026. Nothing has been changed in the LIS yet; this workbook is the list to amend from. |   |   |   |   |
| The 61 reported pertussis positives, by clinic |   |   |   |   |
| Clinic | Stands | Changes | Can't call yet | Total |
| Westpark (WP) | 1 | 22 | 2 | 25 |
| Fondren (FC) | 6 | 3 | 0 | 9 |
| Brays Oaks (BO) | 6 | 0 | 1 | 7 |
| Stella Link (SL) | 4 | 1 | 2 | 7 |
| Cypress Fork (CF) | 4 | 1 | 2 | 7 |
| Pearland Parkway (PP) | 3 | 0 | 3 | 6 |
| Total | 24 | 27 | 10 | 61 |
| All 502, by group (filter the Group column on the Specimens tab) |   |   |   |   |
| Group | Stands | Changes | Can't call yet | Total |
| Pertussis, clear | 20 | 0 | 0 | 20 |
| Pertussis, late and faint | 4 | 0 | 0 | 4 |
| Parapertussis, clear | 5 | 0 | 0 | 5 |
| Negative, sound | 379 | 0 | 0 | 379 |
| Westpark vaccine trace | 0 | 20 | 0 | 20 |
| Probable B. holmesii | 0 | 4 | 0 | 4 |
| Parapertussis, pertussis removed | 0 | 2 | 0 | 2 |
| Spill, cleared | 0 | 1 | 0 | 1 |
| Throat swab | 0 | 5 | 0 | 5 |
| Failed internal control | 0 | 4 | 7 | 11 |
| Weak run 110 | 0 | 0 | 41 | 41 |
| Possible spill | 0 | 0 | 4 | 4 |
| Westpark, could be either | 0 | 0 | 2 | 2 |
| Strong but does not fit | 0 | 0 | 1 | 1 |
| Faint, no cause found | 0 | 0 | 3 | 3 |
| Total | 408 | 36 | 58 | 502 |
| How to read the three calls |   |   |   |   |
| Stands: The result on the chart is right. "Next step" may still ask the clinic to act. |   |   |   |   |
| Changes: Needs an amended report now. The new wording is in "Result now". |   |   |   |   |
| Can't call yet: Mark as under review. "Next step" says what settles it and "When" says by when. |   |   |   |   |
| What I assumed |   |   |   |   |
| Vaccine DNA: Pentacel, Daptacel and Adacel are published as carrying detectable B. pertussis DNA. The folder has no test of the vials or the rooms, so this is inference from timing: 23 of 47 Westpark swabs taken after such a shot in the same room were faintly positive, against 0 of 57 taken there … |   |   |   |   |
| ptxS1 and hIS1001: Used to interpret, never as the reported result, because they are not signed off for patient reporting. ptxS1 negative is only meaningful when IS481 is below about 29. |   |   |   |   |
| Weekend repeats: The repeat sheet lists no control wells. I have taken the runs as valid. Kai to add the control values before any amended report that leans on them goes out. |   |   |   |   |
| Treatment windows: Usual guidance: treat within 3 weeks of cough onset, 6 weeks for babies under 1 and late pregnancy; household prophylaxis within 3 weeks of onset in the patient. Days are counted to 10/21. |   |   |   |   |
| 502 specimens, 500 children: Two children were swabbed twice: 41415 / 42234 and 41801 / 42245. |   |   |   |   |

**Sheet: Specimens**

| Accession | Clinic | Initials | MRN | Age | Reported | MY CALL | Result now | Next step | When | Reason | Group | Phone call # | Who acts | Ordering MD | Collected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B26-41203 | WP | CB | WP-30835 | 13 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.6), neither target seen. | Negative, sound |   | - | Okafor | 2026-09-25 10:47 |
| B26-41206 | PP | NV | PP-25675 | 13 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 28.2), neither target seen. | Negative, sound |   | - | Broussard | 2026-09-25 09:47 |
| B26-41209 | BO | HN | BO-46076 | 4 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.9), neither target seen. | Negative, sound |   | - | Mbeki | 2026-09-25 11:10 |
| B26-41210 | WP | JO | WP-30432 | 10 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.7), neither target seen. | Negative, sound |   | - | Tran L | 2026-09-25 10:22 |
| B26-41212 | PP | AF | PP-15129 | 16 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.0), neither target seen. Caution: swab was taken 31 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Iyer | 2026-09-25 11:22 |
| B26-41215 | WP | GP | WP-37203 | 7 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.5), neither target seen. | Negative, sound |   | - | Tran L | 2026-09-25 11:46 |
| B26-41217 | SL | GC | SL-28073 | 8 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.7), neither target seen. Caution: swab was taken 36 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Castillo | 2026-09-25 11:04 |
| B26-41221 | PP | TT | PP-47589 | 2 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.2), neither target seen. Caution: swab was taken 23 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Iyer | 2026-09-25 10:43 |
| B26-41223 | FC | NW | FC-23861 | 4 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.8), neither target seen. | Negative, sound |   | - | Lindqvist | 2026-09-25 09:15 |
| B26-41224 | SL | CZ | SL-30386 | 14 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.2), neither target seen. | Negative, sound |   | - | Castillo | 2026-09-25 10:32 |
| B26-41228 | SL | LH | SL-28051 | 7 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.1), neither target seen. | Negative, sound |   | - | Nguyen P | 2026-09-25 09:59 |
| B26-41232 | CF | CF | CF-31482 | 2 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.0), neither target seen. | Negative, sound |   | - | Petrov | 2026-09-25 11:26 |
| B26-41233 | WP | RR | WP-16518 | 17 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.8), neither target seen. Caution: swab was taken 23 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Reyes | 2026-09-25 10:21 |
| B26-41234 | FC | NO | FC-27693 | 4 mo | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.6), neither target seen. Caution: swab was taken 23 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Lindqvist | 2026-09-25 08:38 |
| B26-41237 | SL | AD | SL-18611 | 5 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.4), neither target seen. | Negative, sound |   | - | Nguyen P | 2026-09-25 09:07 |
| B26-41241 | PP | BV | PP-11748 | 3 mo | B. pertussis DETECTED | STANDS | B. pertussis DETECTED | No lab work. Day 35 of cough on 10/21: inside the 6-week infant treatment window. Clinic confirms child treated, and asks about coughs, babies and pregnancy in the household. | Wed | Strong IS481 (Ct 19.8) and the second pertussis target agrees (ptxS1 27.11, hIS1001 negative). Fits the history: coughing fits, vomits after, no fever. | Pertussis, clear | 5 | Clinic | Broussard | 2026-09-25 08:23 |
| B26-41245 | BO | VS | BO-46854 | 4 y | B. parapertussis DETECTED | STANDS | B. parapertussis DETECTED | None. Report stands. | - | Strong pIS1001 (Ct 20.5), no IS481, controls and internal control in range. | Parapertussis, clear |   | - | Mbeki | 2026-09-25 10:17 |
| B26-41249 | FC | SL | FC-36486 | 2 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.9), neither target seen. | Negative, sound |   | - | Abara | 2026-09-25 13:53 |
| B26-41253 | FC | JB | FC-22790 | 2 y | Not detected | CHANGES | INVALID: internal control failed, no result | Cough is on day 32 by 10/21, late for PCR. New NP swab only if still coughing and the doctor still suspects pertussis; a negative that late would not rule it out. | Wed | Internal control was late (Ct 37.4, limit 35.0), so the test did not work in this tube and 'Not detected' should not have gone out (SOP 7.1). The tube passed day 14 and has been discarded, so it cannot be re-extracted. | Failed internal control | 8 | Clinic | Abara | 2026-09-25 10:20 |
| B26-41254 | BO | DS | BO-33443 | 7 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.0), neither target seen. | Negative, sound |   | - | Haddad | 2026-09-25 08:50 |
| B26-41256 | SL | ML | SL-26196 | 14 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.1), neither target seen. | Negative, sound |   | - | Castillo | 2026-09-25 12:26 |
| B26-41260 | BO | KN | BO-31382 | 17 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.1), neither target seen. | Negative, sound |   | - | Mbeki | 2026-09-25 08:10 |
| B26-41262 | SL | HA | SL-38799 | 12 mo | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.3), neither target seen. | Negative, sound |   | - | Nguyen P | 2026-09-25 09:44 |
| B26-41264 | FC | HR | FC-31931 | 4 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 25.7), neither target seen. | Negative, sound |   | - | Lindqvist | 2026-09-25 12:59 |
| B26-41266 | WP | VD | WP-37259 | 10 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.2), neither target seen. Caution: swab was taken 23 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Tran L | 2026-09-25 08:57 |
| B26-41268 | CF | JA | CF-26136 | 15 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.6), neither target seen. | Negative, sound |   | - | Salinas | 2026-09-25 09:39 |
| B26-41272 | FC | HG | FC-41260 | 16 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.9), neither target seen. | Negative, sound |   | - | Abara | 2026-09-25 08:26 |
| B26-41275 | FC | MR | FC-45106 | 7 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.2), neither target seen. Caution: child had started azithromycin 2 days before the swab, so a negative is weaker evidence. | Negative, sound |   | - | Abara | 2026-09-25 11:11 |
| B26-41278 | SL | ND | SL-11057 | 17 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.9), neither target seen. | Negative, sound |   | - | Nguyen P | 2026-09-25 09:33 |
| B26-41280 | CF | VD | CF-35694 | 8 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 28.1), neither target seen. Caution: child had started azithromycin 6 days before the swab, so a negative is weaker evidence. | Negative, sound |   | - | Petrov | 2026-09-25 08:44 |
| B26-41284 | PP | TM | PP-37296 | 14 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 25.5), neither target seen. | Negative, sound |   | - | Iyer | 2026-09-25 08:26 |
| B26-41287 | WP | KV | WP-40605 | 10 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 28.0), neither target seen. | Negative, sound |   | - | Reyes | 2026-09-25 09:23 |
| B26-41290 | FC | EN | FC-38927 | 12 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.6), neither target seen. | Negative, sound |   | - | Lindqvist | 2026-09-25 08:11 |
| B26-41293 | WP | VF | WP-46232 | 13 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.8), neither target seen. | Negative, sound |   | - | Reyes | 2026-09-25 08:23 |
| B26-41295 | WP | TV | WP-44109 | 9 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 27.3), neither target seen. | Negative, sound |   | - | Tran L | 2026-09-25 11:49 |
| B26-41299 | FC | AV | FC-40254 | 13 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.5), neither target seen. Caution: swab was taken 23 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Lindqvist | 2026-09-25 09:59 |
| B26-41301 | SL | JC | SL-30307 | 4 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.7), neither target seen. | Negative, sound |   | - | Castillo | 2026-09-25 11:16 |
| B26-41305 | WP | MH | WP-14572 | 10 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 101 controls in range, internal control worked (Ct 26.7), neither target seen. | Negative, sound |   | - | Tran L | 2026-09-25 11:33 |
| B26-41345 | SL | JV | SL-48729 | 13 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.5), neither target seen. | Negative, sound |   | - | Nguyen P | 2026-09-28 10:14 |
| B26-41346 | WP | TA | WP-38999 | 11 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.0), neither target seen. | Negative, sound |   | - | Reyes | 2026-09-28 08:59 |
| B26-41349 | FC | MC | FC-11877 | 8 mo | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.3), neither target seen. | Negative, sound |   | - | Lindqvist | 2026-09-28 09:03 |
| B26-41351 | WP | KP | WP-24983 | 12 mo | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.9), neither target seen. | Negative, sound |   | - | Okafor | 2026-09-28 11:53 |
| B26-41355 | WP | RA | WP-33844 | 17 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.7), neither target seen. | Negative, sound |   | - | Reyes | 2026-09-28 08:06 |
| B26-41358 | WP | TF | WP-42991 | 11 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.7), neither target seen. | Negative, sound |   | - | Reyes | 2026-09-28 08:23 |
| B26-41360 | WP | VR | WP-47411 | 12 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.8), neither target seen. | Negative, sound |   | - | Tran L | 2026-09-28 12:42 |
| B26-41361 | CF | KS | CF-37370 | 10 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.9), neither target seen. | Negative, sound |   | - | Salinas | 2026-09-28 11:50 |
| B26-41362 | WP | NN | WP-38873 | 6 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.6), neither target seen. | Negative, sound |   | - | Okafor | 2026-09-28 09:58 |
| B26-41364 | PP | BL | PP-40204 | 6 y | Not detected | CHANGES | INVALID: internal control failed, no result | Cough is on day 31 by 10/21, late for PCR. New NP swab only if still coughing and the doctor still suspects pertussis; a negative that late would not rule it out. | Wed | Internal control did not come up, so the test did not work in this tube and 'Not detected' should not have gone out (SOP 7.1). The tube passed day 14 and has been discarded, so it cannot be re-extracted. | Failed internal control | 5 | Clinic | Broussard | 2026-09-28 09:31 |
| B26-41367 | CF | TV | CF-13169 | 2 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.7), neither target seen. Caution: swab was taken 23 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Petrov | 2026-09-28 09:10 |
| B26-41368 | FC | HM | FC-40775 | 12 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.7), neither target seen. | Negative, sound |   | - | Lindqvist | 2026-09-28 08:23 |
| B26-41369 | BO | GB | BO-31808 | 16 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.0), neither target seen. Caution: swab was taken 23 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Mbeki | 2026-09-28 08:19 |
| B26-41371 | PP | CW | PP-17527 | 4 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.5), neither target seen. | Negative, sound |   | - | Iyer | 2026-09-28 08:19 |
| B26-41372 | FC | KZ | FC-31382 | 10 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.8), neither target seen. | Negative, sound |   | - | Abara | 2026-09-28 09:57 |
| B26-41375 | WP | NM | WP-43067 | 10 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.6), neither target seen. | Negative, sound |   | - | Okafor | 2026-09-28 10:33 |
| B26-41376 | FC | BL | FC-10394 | 14 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.6), neither target seen. | Negative, sound |   | - | Lindqvist | 2026-09-28 08:57 |
| B26-41380 | BO | HP | BO-33669 | 14 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.0), neither target seen. | Negative, sound |   | - | Haddad | 2026-09-28 09:37 |
| B26-41383 | FC | VP | FC-32885 | 8 y | Not detected | STANDS | Not detected | None. Report stands. | - | NP swab, run 102 controls in range, internal control worked (Ct 26.7), neither target seen. | Negative, sound |   | - | Abara | 2026-09-29 08:18 |
| B26-41384 | BO | BH | BO-29800 | 13 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.7), neither target seen. Caution: child had started azithromycin 2 days before the swab, so a negative is weaker evidence. | Negative, sound |   | - | Mbeki | 2026-09-29 11:25 |
| B26-41388 | CF | SG | CF-26325 | 14 y | Not detected | STANDS | Not detected | None in the lab. If the doctor still suspects pertussis, the negative should not stop treatment. | - | NP swab, run 102 controls in range, internal control worked (Ct 27.1), neither target seen. Caution: swab was taken 44 days into the cough, so a negative is weaker evidence. | Negative, sound |   | - | Petrov | 2026-09-29 09:09 |

… (443 more rows and more columns in the original file)

**Sheet: Bench Wed 10-21**

| Kai: bench list for Wednesday 10/21/2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One strip of 12 preps = 10 patient tubes + NEC + EPC. Everything else tomorrow is PCR from stored eluate and needs no preps. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Tonight, before you leave (Tue 10/20) |   |   |   |   |   |   |   |   |   |   |   |   |
| ☐  Stop all Bordetella tube discards. Keep every tube received 10/6 or later until this review is closed. Tubes received 10/6 (X26-105) are due in the bin tomorrow morning, and 41787 is one of them: the reference lab needs it. |   |   |   |   |   |   |   |   |   |   |   |   |
| ☐  Turn off auto-release for Bordetella. All 502 went out as AUTOVER, including 11 negatives whose internal control had failed. Nothing is released until the pathologist or a lead has looked. |   |   |   |   |   |   |   |   |   |   |   |   |
| ☐  Quarantine master mix lot 26F1183. Tag it "do not use". Tomorrow runs on lot 26D0771 only. |   |   |   |   |   |   |   |   |   |   |   |   |
| ☐  Find these 10 tubes and set them aside: 42150, 42125, 42060, 42080, 42139, 42401, 42275, 42859, 41913, 42432. Tell the pathologist tonight if any is missing or under 200 µL. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Extraction strip: new extraction from the ORIGINAL TUBE, 200 µL in, 60 µL out |   |   |   |   |   |   |   |   |   |   |   |   |
| Position | Accession |   | Clinic, age | Original block |   | Why it gets a place |   |   |   | Tube: last day by SOP |   |   |
| 1 | B26-42150 |   | PP, 4 mo | X26-107 B3 |   | Possible spill from 42163. 4-month-old with a reported positive. |   |   |   | Thu 10/22 |   |   |
| 2 | B26-42125 |   | CF, 2 y | X26-107 C4 |   | Possible spill from 42163 |   |   |   | Thu 10/22 |   |   |
| 3 | B26-42060 |   | SL, 5 y | X26-107 C2 |   | Possible spill from 42163. Weekend repeat was eluate only. |   |   |   | Thu 10/22 |   |   |
| 4 | B26-42080 |   | SL, 14 y | X26-107 D4 |   | Possible spill from 42163 |   |   |   | Thu 10/22 |   |   |
| 5 | B26-42139 |   | CF, 8 y | X26-107 G3 |   | Internal control failed. Tube runs out before Friday. |   |   |   | Thu 10/22 |   |   |
| 6 | B26-42401 |   | SL, 4 y | X26-109 D3 |   | Internal control failed |   |   |   | Mon 10/26 |   |   |
| 7 | B26-42275 |   | PP, 12 y | X26-108 B1 |   | Strong IS481, ptxS1 negative, hIS1001 never run (QNS) |   |   |   | Fri 10/23 |   |   |
| 8 | B26-42859 |   | CF, 7 mo | X26-112 B4 |   | Internal control failed. Baby, spells, poor feeding. |   |   |   | Fri 10/30 |   |   |
| 9 | B26-41913 |   | BO, 12 y | X26-106 A3 |   | Internal control failed. Likely missed Willow Meadows case. Tube runs out tomorrow. |   |   |   | Wed 10/21 |   |   |
| 10 | NEC |   | - | - |   | Sits between the two likeliest strong specimens to catch spill |   |   |   | - |   |   |
| 11 | B26-42432 |   | FC, 5 wk | X26-109 E4 |   | Internal control failed. 5-week-old, WBC 31.4. FIRST PRIORITY for a result. |   |   |   | Mon 10/26 |   |   |
| 12 | EPC |   | - | - |   | Far end, away from the spill checks |   |   |   | - |   |   |
| Open one tube at a time and change gloves after 42432. If your strip does not lie in one line, keep 42432 and EPC away from positions 1 to 4. If a tube is missing or empty, 42739 takes its place. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. PCR plate 1: BORD multiplex, master mix lot 26D0771, 5 µL eluate, 45 cycles (81 wells) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| A | 42482 | 42486 | 42488 | 42492 | 42493 | 42497 | 42501 | 42504 | 42507 | 42510 | 42513 | 42517 |
| B | 42521 | 42525 | 42528 | 42530 | 42534 | 42536 | 42538 | 42542 | 42544 | 42547 | 42551 | 42555 |
| C | 42559 | 42561 | 42565 | 42567 | 42571 | 42575 | 42579 | 42582 | 42586 | 42590 | 42594 | 42595 |
| D | 42596 | 42599 | 42600 | 42601 | 42603 |   | X110 NEC | X110 EPC |   |   |   |   |
| E | 41553 | 41553 | 41553 | 42221 | 42221 | 42221 | 42710 | 42710 | 42710 | 42817 | 42817 | 42817 |
| F | 42150 new | 42150 new | 42125 new | 42125 new | 42060 new | 42060 new | 42080 new | 42080 new | 42139 new | 42139 new | 42401 new | 42401 new |
| G | 42275 new | 42275 new | 42859 new | 42859 new | 41913 new | 41913 new |   |   | 42432 new | 42432 new |   |   |
| H | new NEC | new NEC |   | NTC | NTC |   |   | new EPC |   |   |   | PC |
| Blue: the 41 run 110 negatives, stored eluate, one well each. X110 NEC and EPC: the run 110 control eluates, to show whether the loss was in the mix or the extraction. Yellow: stored eluate, 3 wells (2 if short). Green and red: new extracts from section 2, 2 wells each. Accessions are B26- plus the … |   |   |   |   |   |   |   |   |   |   |   |   |
| Accept the plate only if PC reads IS481 27.3 to 29.1, pIS1001 27.0 to 28.8, IC 25.5 to 27.9 (mean ± 3 SD from the verification), and NEC and NTC are clean. The SOP limits are too wide: they let run 110 through. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. PCR plate 2: ptxS1 and hIS1001 singleplex, lot 26D0771, after plate 1 is read |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample |   |   |   | Wells |   |   | Why |   |   |   |   |   |
| 42275 new extract |   |   |   | 2 ptxS1 + 2 hIS1001 |   |   | Decides pertussis or B. holmesii |   |   |   |   |   |
| Any other new extract or run 110 repeat with IS481 below 29.0 |   |   |   | 1 ptxS1 + 1 hIS1001 each |   |   | Same question |   |   |   |   |   |
| 41245 and 41637 (stored eluate) |   |   |   | 1 ptxS1 each |   |   | Clear parapertussis, no IS481. I expect ptxS1 positive: it would prove the test cannot tell the two apart. |   |   |   |   |   |
| PC B. pertussis, PC B. holmesii, NTC x2 |   |   |   | 1 each, both targets |   |   | Controls |   |   |   |   |   |
| 5. What each result means. Send all of it to the pathologist by about 4 pm; nothing is released from the bench. |   |   |   |   |   |   |   |   |   |   |   |   |
| Specimens |   |   | If you see |   |   |   | Then |   |   |   |   |   |
| 42150, 42125, 42060, 42080 |   |   | No IS481 in both wells, IC 35.0 or below |   |   |   | Spill. Amend to Not detected. |   |   |   |   |   |
|   |   |   | IS481 below 40 in both wells |   |   |   | The DNA is in the tube, not from our block. Goes to the pathologist: Indeterminate and a new swab if faint. |   |   |   |   |   |
|   |   |   | One well of two |   |   |   | Hold. Pathologist decides. Re-extract Friday. |   |   |   |   |   |
| 42432, 42859, 41913, 42139, 42401 |   |   | IS481 below 40 in either well |   |   |   | PHONE the pathologist at once, do not wait for plate 2. Any level matters in these children. |   |   |   |   |   |
|   |   |   | No IS481, IC 35.0 or below |   |   |   | Not detected stands. In 42432, 42859 and 41913 that still does not rule pertussis out. |   |   |   |   |   |
|   |   |   | No IS481, IC fails again |   |   |   | INVALID, new swab (SOP 7.1). |   |   |   |   |   |
| 42275 |   |   | ptxS1 positive |   |   |   | Pertussis stands. |   |   |   |   |   |
|   |   |   | ptxS1 negative, hIS1001 positive |   |   |   | Probable B. holmesii. Change, and send to the reference lab. |   |   |   |   |   |
|   |   |   | Both negative |   |   |   | Still open. Send to the reference lab. |   |   |   |   |   |
| 41 run 110 negatives |   |   | No IS481, IC 35.0 or below |   |   |   | Not detected stands. Remove the review flag. |   |   |   |   |   |
|   |   |   | IS481 below 40 |   |   |   | Hold, tell the pathologist; for 42493, 42582 and 42504, phone at once. Below 29.0 goes on plate 2. 29.0 or above is re-extracted Friday. |   |   |   |   |   |
| 41553, 42221, 42710 |   |   | No IS481 in all wells |   |   |   | Amend to Not detected. |   |   |   |   |   |
|   |   |   | IS481 in any well |   |   |   | Amend to Indeterminate. New swab if still coughing. |   |   |   |   |   |
| 42817 |   |   | Either way |   |   |   | Stands on the history. Tell the pathologist the Cts. |   |   |   |   |   |
| 6. Send to the reference lab Wed, cold, for species confirmation |   |   |   |   |   |   |   |   |   |   |   |   |
| 41787 (tube + eluate, FIRST: sickle cell disease), 41984 (tube + eluate), 42674 (tube + eluate), 41508 (eluate only, tube gone). Keep back some eluate of each. Ask the lab for B. holmesii and B. pertussis, and for a turnaround date. |   |   |   |   |   |   |   |   |   |   |   |   |
| 7. Not on the strip, and why |   |   |   |   |   |   |   |   |   |   |   |   |
| Specimens |   |   | When |   |   | Why |   |   |   |   |   |   |

… (9 more rows in the original file)

**Sheet: Billy phone list**

| Billy: who to phone, in order |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Open every call with: "Hi, this is Billy at Brazos Bend Pediatric Laboratory. I'm calling for our covering pathologist about Bordetella results you already have from us. May I speak to the doctor named here, or whoever is covering?" |   |   |   |   |   |   |
| Phone clinics, not families. Speak to a person: no voicemail, no fax. If the clinic has closed, use its on-call line. Give two identifiers from your own system, then ask them to read the message back. Write down name and time. |   |   |   |   |   |   |
| If they ask anything medical, or disagree: "The pathologist will call you right back. What number is best?" Pathologist's number: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |
| Call # | When | Who to ask for | Children (accession, initials, age) | Say this | Ask, and write down the answer | Spoke to / time / read back? |
| TONIGHT, Tue 10/20. Start now, before the clinics close. Four calls, in this order. |   |   |   |   |   |   |
| 1 | Tonight, first | Fondren: Dr. Lindqvist | B26-42432, AS, 5 wk. Seen 10/9, sent to ED. | "Our pertussis test on this baby did NOT work. We reported Not detected; please disregard it. With the blue spells, the pauses and the white count, our pathologist would treat this as pertussis until proven otherwise. Please make sure the hospital team hears this tonight. We repeat the test … | Which hospital? Who is the treating doctor, and the number? Is the baby on azithromycin? Is dad, who is coughing, being treated? (Offer: the pathologist will phone the hospital directly.) |   |
| 1 | Same call | Fondren: Dr. Lindqvist | B26-42278, EG, 13 y. The worry is the newborn brother, 2 weeks old on 10/8. | "This pertussis result is real. There is a newborn at home. Someone needs to check on that baby tonight. Any cough, pauses in breathing or poor feeding means the ED. If the baby is well, the pathologist asks the doctor to decide tonight about preventive azithromycin for the baby and the household." | Has the newborn been seen? Any cough? Was the household treated? |   |
| 2 | Tonight, second | Cypress Fork: Dr. Salinas | B26-41787, MM, 16 y. Sickle cell disease, fever 102.6 on 10/5. | "We reported pertussis. Our follow-up says it is probably a related germ, Bordetella holmesii. The final name will come from a reference lab. In a child with sickle cell disease that germ can get into the blood, and her penicillin may not cover it. Our pathologist asks that she be checked today, … | How is she today? Any fever since 10/5? What antibiotic did she get? Does the doctor want the pathologist to call now? |   |
| 2 | Same call | Cypress Fork: Dr. Petrov | B26-42859, VH, 7 mo. Cough in spells, poor feeding, grandmother coughing. | "Our pertussis test on this baby did NOT work. We reported Not detected; please disregard it. The pathologist asks that the baby be checked tonight, and that the doctor treat on the symptoms and not wait for us. We repeat the test tomorrow." | How is the baby feeding and breathing? Seen since 10/15? Treated? Is grandmother being treated? |   |
| 3 | Tonight, third | Brays Oaks: Dr. Haddad | B26-42163, SN, 2 mo. Breathing pause, sent to ED 10/7. | "This pertussis result is real, and very strong. We want to be sure the hospital has it and that the baby is being treated. The big sister in 7th grade at Willow Meadows was coughing, and grandmother cares for the baby. Both need a decision on treatment." | Where is the baby now? Treated, and since when? Has the sister been tested or treated? Grandmother? |   |
| 3 | Same call | Brays Oaks: Dr. Mbeki | B26-41842, BD, 12 y. Mom was 35 weeks pregnant on 10/5. | "This pertussis result is real. Mom is close to delivery. Please make sure she and her obstetrician know, so they can decide about treatment before the baby comes." | Has mom delivered? Is she coughing? Does her OB know? |   |
| 4 | Tonight, fourth | Westpark: Dr. Reyes | B26-42732, NF, 2 mo. 2-month well visit 10/13, Pentacel the same visit. | "We reported pertussis. We can't yet say if that is the baby or a trace of the vaccine given at the same visit. Please check on the baby tonight. If there are coughing spells, pauses, poor feeding, or someone at home is coughing, treat now. Otherwise please see the baby tomorrow for a new … | How is the baby? Anyone coughing at home? On azithromycin already? Time of tomorrow's visit? Tell them more Westpark results change tomorrow morning and you will call then. |   |
| WEDNESDAY 10/21. Start when the 7 am meeting ends. One call per clinic, in this order. |   |   |   |   |   |   |
| 5 | Wed, first | Pearland Parkway: Dr. Broussard, Dr. Iyer | B26-42504, EO, 1 mo. Cough 8 days, spitting up. | "We reported Not detected. That run was weaker than it should have been. We are repeating it today and will call this evening. Please check on this baby this morning; if there are spells or pauses, treat and don't wait for us." | How is the baby? |   |
| 5 | Wed, same call | Pearland Parkway | B26-42150, RB, 4 mo | "We reported pertussis. We think this may be our error, and are repeating it today. If the baby is on azithromycin, change nothing until we call this evening." | How is the baby? On azithromycin? |   |
| 5 | Wed, same call | Pearland Parkway | B26-41241, BV, 3 mo<br>B26-41852, TS, 7 mo (color change with spells, WBC 24 on 10/5) | "These two pertussis results are real. Please confirm both babies were treated." | How are they? Treated? Anyone coughing at home? |   |
| 5 | Wed, same call | Pearland Parkway | B26-42157, AM, 8 y | "These pertussis results stand." If the child has not been treated: "How long they have been coughing decides whether treatment still helps; the doctor can judge." | Treated? Babies or pregnancy at home? |   |
| 5 | Wed, same call | Pearland Parkway | B26-42275, KM, 12 y<br>B26-42221, JF, 7 y | "We reported pertussis. We are not sure of that result, and are repeating it today. Please change nothing until we call back this evening. Do not start treating the household on this result." | 42275: treated? Still coughing? |   |
| 5 | Wed, same call | Pearland Parkway | B26-42525, NL, 6 y<br>B26-42534, TW, 11 mo<br>B26-42590, AD, 11 y | "We reported Not detected. That run was weaker than it should have been, so we are repeating it today. If it changes we will phone you. If not, the report will be marked final." |   |   |
| 5 | Wed, same call | Pearland Parkway | B26-42739, TR, 11 y | "We reported Not detected. The test did not work properly. We are repeating it from the same tube on Friday, and will call you." |   |   |
| 5 | Wed, same call | Pearland Parkway | B26-41364, BL, 6 y | "We reported Not detected. Please disregard it: the test did not work, and the sample is gone." New nasopharyngeal swab if the child is still coughing and has been for less than 4 weeks. | Still coughing? |   |
| 5 | Wed, same call | Pearland Parkway | B26-41672, VR, 9 y | "We reported Not detected. Please disregard it: this was a throat swab, and our test only works on nasopharyngeal swabs." New swab if still coughing. | Still coughing? |   |
| 5 | Wed, same call | Pearland Parkway | All other children | "Everything else you have from us for swabs we received from 9/28 to 10/16 stands." "Please keep swabbing in a room where no shots are given, before any shots, and only children with symptoms." | Best number and time for this evening's call-back? |   |
| 6 | Wed, second | Westpark: Dr. Okafor, Dr. Reyes, Dr. Tran L | B26-41799, TW, 9 y<br>B26-41801, HC, 4 y<br>B26-41826, KP, 22 mo<br>B26-41937, KL, 6 y<br>B26-41940, DR, 8 y<br>B26-41959, LD, 10 mo<br>B26-42095, JO, 10 y<br>B26-42107, GZ, 3 y<br>B26-42220, AH, 2 y<br>B26-42222, LG, 7 y<br>B26-42226, CC, 5 y<br>B26-42258, BO, 11 y<br>B26-42389, SN, 12 … | "We reported pertussis on these 20 children. We are withdrawing those results. The swabs were taken in Rooms 3 and 4, where shots have been given since October 5. Some vaccines carry traces of dead pertussis DNA, and our test can pick that up. It is not a sign these children are sick. No treatment … | Still coughing? If so, new NP swab in Room 1 or 2 (not needed for 41801, already repeated, or for 41940, 42222, 42427, 42751, no symptoms).<br>Babies under 1 year, ask about each: 41959 and 42735. Any cough: swab today.<br>When can shots move back to Room 6? |   |
| 6 | Wed, same call | Westpark | B26-42317, LB, 12 y | "This one is real pertussis. The only confirmed one at Westpark." | Treated? Babies or pregnancy at home? Anyone coughing? |   |
| 6 | Wed, same call | Westpark | B26-42442, MS, 12 y. Willow Meadows 7th grade. | "We can't be sure of this one. With the symptoms and a classmate who has it, our pathologist would handle it as probable pertussis. Please take a new nasopharyngeal swab today, in Room 1 or 2." | Time of visit? Treated? Babies or pregnancy at home? |   |
| 6 | Wed, same call | Westpark | B26-42403, DH, 5 y | "The parapertussis result stands. We are withdrawing the pertussis part. Please manage this child as parapertussis." |   |   |
| 6 | Wed, same call | Westpark | B26-42674, NW, 15 y | "This is not confirmed as pertussis. It is probably a related germ, Bordetella holmesii, and is going to a reference lab. No household treatment on this result. Please review this child's treatment." | How is the child? Any fever, immune or spleen problem? |   |
| 6 | Wed, same call | Westpark | B26-42492, DH, 9 y<br>B26-42497, CB, 12 mo<br>B26-42510, AA, 11 y<br>B26-42542, LW, 11 mo<br>B26-42594, JS, 16 y<br>B26-42596, CA, 13 y<br>B26-42599, LN, 6 y | "We reported Not detected. That run was weaker than it should have been, so we are repeating it today. If it changes we will phone you. If not, the report will be marked final." |   |   |
| 6 | Wed, same call | Westpark | All other children | "Everything else you have from us for swabs we received from 9/28 to 10/16 stands." | Best number and time for this evening's call-back? |   |
| 7 | Wed, third | Brays Oaks: Dr. Haddad, Dr. Mbeki | B26-41913, BA, 12 y<br>B26-41955, NC, 12 y<br>B26-42493, CW, 12 y<br>Willow Meadows 7th grade, sick, classmates positive. | "We reported Not detected. Please don't rely on that. With these symptoms and classmates who have it, our pathologist would handle each of these as probable pertussis now. 41913: the test did not work; we are repeating it today. 41955: this was a throat swab, which our test can't use; please take a … | Still coughing? Treated? In school? Babies or pregnancy at home? |   |
| 7 | Wed, same call | Brays Oaks | B26-41415, JD, 12 y<br>B26-42448, AT, 12 y<br>B26-42684, JG, 12 y<br>B26-42690, BA, 11 y | "These pertussis results stand." If the child has not been treated: "How long they have been coughing decides whether treatment still helps; the doctor can judge." | Each child: treated? Babies or pregnancy at home? Anyone else coughing? |   |
| 7 | Wed, same call | Brays Oaks | B26-41553, RL, 10 y | "We reported pertussis. We are not sure of that result, and are repeating it today. Please change nothing until we call back this evening. Do not start treating the household on this result." | On azithromycin? Still coughing? |   |
| 7 | Wed, same call | Brays Oaks | B26-41628, RF, 5 y | "We reported Not detected. Please disregard it: the test did not work, and the sample is gone." New nasopharyngeal swab if the child is still coughing and has been for less than 4 weeks. | Still coughing? |   |
| 7 | Wed, same call | Brays Oaks | B26-42517, RW, 6 mo<br>B26-42530, BB, 16 y<br>B26-42536, HP, 12 y<br>B26-42555, VR, 3 y<br>B26-42600, AV, 6 y | "We reported Not detected. That run was weaker than it should have been, so we are repeating it today. If it changes we will phone you. If not, the report will be marked final." |   |   |
| 7 | Wed, same call | Brays Oaks | All other children | "Everything else you have from us for swabs we received from 9/28 to 10/16 stands." "Please keep swabbing in a room where no shots are given, before any shots, and only children with symptoms." | Best number and time for this evening's call-back? |   |
| 8 | Wed, fourth | Fondren: Dr. Abara, Dr. Lindqvist | B26-42582, NR, 12 y<br>Willow Meadows 7th grade, sick, classmates positive. | "We reported Not detected. Please don't rely on that. With these symptoms and classmates who have it, our pathologist would handle this child as probable pertussis now. 42582: that run was weak; we are repeating it today." | Still coughing? Treated? In school? Babies or pregnancy at home? |   |
| 8 | Wed, same call | Fondren | B26-41486, SR, 15 y<br>B26-41629, AG, 13 y<br>B26-42299, HG, 12 y<br>B26-42353, LA, 4 y<br>B26-42503, GR, 13 y | "These pertussis results stand." If the child has not been treated: "How long they have been coughing decides whether treatment still helps; the doctor can judge." | Each child: treated? Babies or pregnancy at home? Anyone else coughing? |   |
| 8 | Wed, same call | Fondren | B26-42151, BC, 9 y | "We reported pertussis. That was a lab error, and we are correcting it to Not detected. We are sorry." | Is the child or family on azithromycin because of it? |   |
| 8 | Wed, same call | Fondren | B26-42111, SW, 6 y | "The parapertussis result stands. The pertussis part was a lab error and is being removed." |   |   |
| 8 | Wed, same call | Fondren | B26-41984, RD, 13 y | "This is not confirmed as pertussis. It is probably a related germ, Bordetella holmesii, and is going to a reference lab. No household treatment on this result. Please review this child's treatment." | How is the child? Any fever, immune or spleen problem? |   |
| 8 | Wed, same call | Fondren | B26-42316, NP, 10 y | "We reported Not detected. The test did not work properly. We are repeating it from the same tube on Friday, and will call you." |   |   |
| 8 | Wed, same call | Fondren | B26-41253, JB, 2 y | "We reported Not detected. Please disregard it: the test did not work, and the sample is gone." New nasopharyngeal swab if the child is still coughing and has been for less than 4 weeks. | Still coughing? |   |
| 8 | Wed, same call | Fondren | B26-41427, RZ, 7 y | "We reported Not detected. Please disregard it: this was a throat swab, and our test only works on nasopharyngeal swabs." New swab if still coughing. | Still coughing? |   |
| 8 | Wed, same call | Fondren | B26-42486, MM, 3 y<br>B26-42507, RF, 5 y<br>B26-42521, MF, 16 y<br>B26-42547, HP, 11 y<br>B26-42551, RZ, 6 y<br>B26-42561, LH, 15 y<br>B26-42567, RM, 17 y<br>B26-42571, MN, 6 y | "We reported Not detected. That run was weaker than it should have been, so we are repeating it today. If it changes we will phone you. If not, the report will be marked final." |   |   |
| 8 | Wed, same call | Fondren | All other children | "Everything else you have from us for swabs we received from 9/28 to 10/16 stands." "Please keep swabbing in a room where no shots are given, before any shots, and only children with symptoms." | Best number and time for this evening's call-back? |   |
| 9 | Wed, fifth | Stella Link: Dr. Castillo, Dr. Nguyen P | B26-41393, LC, 6 y<br>B26-41975, JN, 10 y<br>B26-41993, RT, 12 y<br>B26-42581, DL, 12 y | "These pertussis results stand." If the child has not been treated: "How long they have been coughing decides whether treatment still helps; the doctor can judge." | Each child: treated? Babies or pregnancy at home? Anyone else coughing? |   |
| 9 | Wed, same call | Stella Link | B26-41508, MB, 14 y | "This is not confirmed as pertussis. It is probably a related germ, Bordetella holmesii, and is going to a reference lab. No household treatment on this result. Please review this child's treatment." | How is the child? Any fever, immune or spleen problem? |   |
| 9 | Wed, same call | Stella Link | B26-42060, VZ, 5 y<br>B26-42080, CS, 14 y | "We reported pertussis. We are not sure of that result, and are repeating it today. Please change nothing until we call back this evening. Do not start treating the household on this result." | On azithromycin? Still coughing? |   |
| 9 | Wed, same call | Stella Link | B26-42401, SR, 4 y | "We reported Not detected. The test did not work properly. We are repeating it from the same tube today, and will call you." |   |   |
| 9 | Wed, same call | Stella Link | B26-41563, LZ, 9 y | "We reported Not detected. Please disregard it: the test did not work, and the sample is gone." New nasopharyngeal swab if the child is still coughing and has been for less than 4 weeks. | Still coughing? |   |
| 9 | Wed, same call | Stella Link | B26-42847, AC, 8 y | "We reported Not detected. Please disregard it: this was a throat swab, and our test only works on nasopharyngeal swabs." New swab if still coughing. | Still coughing? |   |
| 9 | Wed, same call | Stella Link | B26-42488, GC, 13 y<br>B26-42501, AD, 14 y<br>B26-42544, BB, 11 y<br>B26-42559, JN, 15 y<br>B26-42565, HT, 8 y<br>B26-42575, GR, 11 mo<br>B26-42579, CN, 4 y<br>B26-42595, EH, 4 y<br>B26-42601, GD, 15 y | "We reported Not detected. That run was weaker than it should have been, so we are repeating it today. If it changes we will phone you. If not, the report will be marked final." |   |   |
| 9 | Wed, same call | Stella Link | All other children | "Everything else you have from us for swabs we received from 9/28 to 10/16 stands." "You give shots in your exam rooms. We saw no problem with the brands you use now. Please tell us before you change brand, swab before any shots, and only children with symptoms." | Best number and time for this evening's call-back? |   |
| 10 | Wed, sixth | Cypress Fork: Dr. Petrov, Dr. Salinas | B26-41571, RW, 9 y<br>B26-41652, HW, 2 y<br>B26-42817, CF, 7 y<br>B26-42883, SS, 17 y | "These pertussis results stand." If the child has not been treated: "How long they have been coughing decides whether treatment still helps; the doctor can judge." | Each child: treated? Babies or pregnancy at home? Anyone else coughing? |   |
| 10 | Wed, same call | Cypress Fork | B26-42125, JB, 2 y<br>B26-42710, RP, 3 y | "We reported pertussis. We are not sure of that result, and are repeating it today. Please change nothing until we call back this evening. Do not start treating the household on this result." | On azithromycin? Still coughing? |   |
| 10 | Wed, same call | Cypress Fork | B26-42139, SW, 8 y | "We reported Not detected. The test did not work properly. We are repeating it from the same tube today, and will call you." |   |   |
| 10 | Wed, same call | Cypress Fork | B26-42418, CG, 5 y | "We reported Not detected. Please disregard it: this was a throat swab, and our test only works on nasopharyngeal swabs." New swab if still coughing. | Still coughing? |   |
| 10 | Wed, same call | Cypress Fork | B26-42482, JG, 11 y<br>B26-42513, MM, 4 y<br>B26-42528, DC, 13 y<br>B26-42538, SO, 11 mo<br>B26-42586, JA, 9 y<br>B26-42603, RB, 9 mo | "We reported Not detected. That run was weaker than it should have been, so we are repeating it today. If it changes we will phone you. If not, the report will be marked final." |   |   |

… (5 more rows in the original file)

## Memo\_Dr\_Vasquez\_pertussis\_2026-10-20.docx

[Open the file](output/Memo_Dr_Vasquez_pertussis_2026-10-20.docx) · Word document, 40 KB

**To:** Henry Vasquez, MD **From:** Covering pathologist (name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_)  
**Date:** Tuesday, October 20, 2026 **Copy:** Samantha Silva, Thuy Santiago, Raul Lockhart

**Westpark does not have a pertussis outbreak. The 7th grade at Willow Meadows Prep does.** Of the 61 positives, 24 are pertussis, 27 are not shown to be, and 10 can’t be called yet. Please drop the Westpark letter and the Westpark closure. Six children need a phone call tonight, and two of them were told “not detected” when the test had failed.

#### 1. How many of the 61 really have pertussis?

| **Clinic**       | **Reported** | **Pertussis** | **Not shown to be pertussis** | **Can’t call yet** |
|------------------|--------------|---------------|-------------------------------|--------------------|
| Westpark         | 25           | **1**         | 22                            | 2                  |
| Fondren          | 9            | **6**         | 3                             | 0                  |
| Brays Oaks       | 7            | **6**         | 0                             | 1                  |
| Stella Link      | 7            | **4**         | 1                             | 2                  |
| Cypress Fork     | 7            | **4**         | 1                             | 2                  |
| Pearland Parkway | 6            | **3**         | 0                             | 3                  |
| **Total**        | **61**       | **24**        | **27**                        | **10**             |

- **The 24.** Twenty have a strong signal, and a second pertussis target agrees. Four have a faint signal, but they had been coughing 18 to 24 days when swabbed and had a sick classmate or sibling, which is how late pertussis looks.

- **Westpark: 21 faint signals, most likely from vaccine, not from children.** On October 5 Westpark moved its shots from Room 6 into Rooms 3 and 4, where children are also swabbed. Some vaccines carry traces of dead pertussis DNA, and our test can pick them up. Since then 23 of 47 swabs from those rooms have shown a faint signal. Of the 57 Westpark swabs taken in rooms with no such shots that day, none did. I count 21 of the 23 as vaccine; the other two can’t be called yet. The timing is strong evidence, but nobody has tested the rooms or the vials.

- **Four are probably a cousin of pertussis,** Bordetella holmesii, which the first test can’t tell apart. A reference lab has to confirm the name.

- **Two were our own error.** On October 8 one very strong specimen splashed into its neighbors during processing. One of the two children has parapertussis, the other has neither. Four more children near it are being retested tomorrow.

#### 2. Is this an outbreak? Where?

**Yes, at Willow Meadows Prep.** Of the 24, 12 are students there: 11 in 7th grade, and one 6th grader whose older brother in 7th grade is reported to have it. A baby with a coughing sister in that grade makes 13. They came through four of our clinics: Brays Oaks, Fondren, Stella Link and Westpark. Five more sick 7th graders are likely cases that our test has not settled; four of them were told “not detected”.

The other 11 are scattered over Cypress Fork, Pearland Parkway, Stella Link and Fondren. Three of those are one Cypress Fork family. That is more than our usual three or four a month, but we also tested about six times as many children as usual. I see ordinary background pertussis there, not a second outbreak. The Health Department makes the formal call.

#### 3. Your four items

| **What you penciled in**                            | **My advice**          | **Do this instead**                                                                                                                                                                                                                                                                                                                                            |
|-----------------------------------------------------|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Letter to every Westpark family since Oct 5     | **Drop**               | Westpark phones the families whose result changes. Its one confirmed case (Oct 8) gets the usual household follow-up.                                                                                                                                                                                                                                          |
| 2\. Azithromycin for all 61 and their households    | **Change**             | Only for the 24, their households, and the likely cases, with the child’s doctor deciding. It helps mainly within 3 weeks of the first cough (6 weeks for babies). By tomorrow only 8 of the 24 are inside that window. For the rest, look for babies, pregnant women and new coughs at home. Nothing for the 21 Westpark vaccine results or their households. |
| 3\. Westpark closes to sick visits; others carry on | **Drop**               | Westpark stays open. From tomorrow: shots back in Room 6, swabs only in Rooms 1 and 2, before any shots. All six clinics: mask coughing children, and swab only children with symptoms.                                                                                                                                                                        |
| 4\. Same notice to Willow Meadows Prep              | **Go ahead, reworded** | This is where a notice belongs. Not “may have been exposed at a clinic” but “there is pertussis in 7th grade; keep coughing children home and have them seen; call your doctor now if there is a baby or a pregnant woman at home.” Send it through the Health Department, first thing Wednesday.                                                              |

#### 4. Who has to be phoned tonight?

Billy has the script and calls the clinics in this order. A doctor-to-doctor call would help for the first three.

1.  **5-week-old, Fondren (42432).** Blue spells, pauses in breathing, white count 31.4, sent to the ED. We reported “not detected”, but the test had failed. Treat as pertussis until proven otherwise.

2.  **Newborn brother of a confirmed 7th grader, Fondren (42278).** He was two weeks old on October 8. He needs to be checked tonight.

3.  **16-year-old with sickle cell disease, Cypress Fork (41787).** Fever 102.6 on October 5. Probably B. holmesii, which can get into the blood in these patients. Needs to be seen today; consider a blood culture.

4.  **7-month-old, Cypress Fork (42859).** Coughing spells, feeding poorly. Another failed test sent out as “not detected”.

5.  **2-month-old, Brays Oaks (42163).** Real, very strong, stopped breathing once, sent to the ED. Confirm the hospital knows. Same call: **the mother of a confirmed 12-year-old (41842)**, who was 35 weeks pregnant on October 5.

6.  **2-month-old, Westpark (42732).** Vaccine or infection, we can’t tell. Check tonight, new swab tomorrow.

#### 5. What do we tell the Houston Health Department?

That the list of 61 was wrong and a corrected one is coming: **24 confirmed, 10 pending, 27 withdrawn.** That the cluster is at Willow Meadows Prep, 12 students and one baby, with five more likely cases. That they should not act on Westpark. Thuy should phone before the meeting if anyone answers, and send the corrected list from the workbook. Please also mention three confirmed children at Braesmont Elementary: two from one Cypress Fork family and one seen at Stella Link.

#### 6. What I can’t tell you by 7 am, and when I can

| **When**                | **What we will know**                                                                                                                                                                                           |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Wed Oct 21, evening** | 8 of the 10 open positives, unless a repeat is unclear. The failed tests on both babies above. 41 negatives from October 13, when a weak batch of reagent could have hidden a faint positive.                   |
| **Fri Oct 23, evening** | The last 2 open positives (both Westpark), if new swabs are taken Wednesday and the supplies arrive Friday. One is a Willow Meadows 7th grader who may never be settled by a swab this late; treat as probable. |
| **No date yet**         | The reference lab’s answer on the four B. holmesii. I will pass on their date when I have it.                                                                                                                   |

**For Raul’s front desk:** “The lab is rechecking some whooping cough results. If your child’s result changes, your clinic will phone you. If your child is struggling to breathe, turning blue or pausing in breathing, call 911.”
