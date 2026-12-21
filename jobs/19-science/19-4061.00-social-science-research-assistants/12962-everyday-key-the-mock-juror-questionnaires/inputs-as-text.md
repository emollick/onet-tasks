# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MVF-Q\_codebook\_and\_entry\_rules.docx

[Open the file](inputs/MVF-Q_codebook_and_entry_rules.docx) · Word document, 39 KB

#### Codebook and entry rules: MVF-Q juror questionnaire

Council Oak Trial Research \| Project 26-014, Montgomery v. Arkoma Valley Freight \| J. Bergstrom, rev. June 11, 2026

##### 1. General

- One row per juror who checked in, in juror number order. No rows for no-shows.

- Key what the juror marked. Do not correct it, reverse it, or fill it in from another answer. The code for each choice is the small number printed beside its box, or the number circled.

- If the juror crossed out an answer and gave another, key the final answer. No note needed.

- If the juror answered a question the form told them to skip, key the answer and add a note.

- DATA holds values only: no formulas, colors, comments or blank cells. Leave the column headings as they are; the SPSS import reads them.

##### 2. Missing-data codes (every field, including text)

| **Code** | **Use it when**                                                           |
|----------|---------------------------------------------------------------------------|
| -9       | The juror should have answered and left it blank.                         |
| -8       | Does not apply: blank because the form sent the juror past it.            |
| -7       | Two answers marked where only one is allowed, or the mark cannot be read. |
| -6       | The juror had left before this part was given out.                        |

##### 3. Numbers

- Whole numbers only. No \$ signs, commas or % signs. "40K" is 40000.

- Years: drop fractions; less than one year is 0. "Since \[year\]" is 2026 minus that year. "All my life" is the age in A1.

- Ranges: key the midpoint. "About" or "approximately" a number: key the number.

- B4 and B5: key each amount as written, even if the percents do not make 100 or the total does not match its parts. A blank total is -9; do not add it up.

- ZIP code is text, five digits.

##### 4. Check-all-that-apply (A5)

- Six columns, one per box: 1 = checked, 0 = not checked. If no box at all is checked, key -9 in all six.

##### 5. Written answers (A8, B9, B10)

- Key word for word, with the juror's own spelling, grammar, abbreviations and punctuation. Run separate lines together with one space.

- If the juror printed in all capitals, key ordinary sentence case (keep real abbreviations such as HVAC in capitals).

- A word you cannot read is \[illegible\].

##### 6. NOTES tab

One line per item: juror, variable, what is on the form, what you keyed. Add a line for:

- every -7;

- an answer to a question the form told the juror to skip;

- percents that do not make 100, or a written total that does not match the parts as keyed;

- a number you worked out from words or a range (not plain K, million, \$ or "about");

- anything written in the margin, copied word for word. Margin comments do not go in DATA;

- a juror who left early (one line).

Plain blanks, skips and crossed-out answers do not need a note.

##### 7. BATCH tab

One line per panel. Forms in scan means questionnaires (two sides each), not pages. Part B done means Part B was filled out.

##### 8. Variables

| **Variable** | **Item**                                                   | **Values**                                                                                                                           |
|--------------|------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| JUROR        | Juror number on the label                                  | 101-112, 201-212, 301-312                                                                                                            |
| PANEL        | Panel on the label                                         | 1, 2, 3                                                                                                                              |
| A1           | Age                                                        | years                                                                                                                                |
| A2           | Gender                                                     | 1 Male, 2 Female, 3 Another gender                                                                                                   |
| A3           | Home ZIP code                                              | text                                                                                                                                 |
| A4           | Time lived in Tulsa County                                 | years                                                                                                                                |
| A5_1 to A5_6 | Race or ethnic background                                  | 1 / 0 for each: \_1 White, \_2 Black or African American, \_3 American Indian, \_4 Hispanic or Latino, \_5 Asian, \_6 Other          |
| A6           | Highest schooling                                          | 1 Less than high school, 2 High school or GED, 3 Some college or trade school, 4 Associate, 5 Bachelor's, 6 Graduate or professional |
| A7           | Work situation                                             | 1 Full time, 2 Part time, 3 Self-employed, 4 Retired, 5 Not working, 6 Other                                                         |
| A8           | Job or last job                                            | text                                                                                                                                 |
| A9           | Ever held a CDL                                            | 1 Yes, 2 No                                                                                                                          |
| A9A          | Years held CDL                                             | years; -8 if skipped (A9 = 2)                                                                                                        |
| A10          | Self or family in a large-truck crash                      | 1 Yes, 2 No                                                                                                                          |
| A10A         | Anyone hurt                                                | 1 Yes, 2 No; -8 if skipped (A10 = 2)                                                                                                 |
| A11          | Ever served on a jury                                      | 1 Yes, 2 No                                                                                                                          |
| A11A         | Kind of case                                               | 1 Civil, 2 Criminal, 3 Not sure; -8 if skipped (A11 = 2)                                                                             |
| A12A to A12F | Six attitude statements                                    | 1 Strongly disagree to 5 Strongly agree, as circled                                                                                  |
| B1           | Side favored                                               | 1 Strongly favor Montgomery to 7 Strongly favor Arkoma                                                                               |
| B2           | Carlson negligent                                          | 1 Yes, 2 No (No skips to B7)                                                                                                         |
| B3           | Montgomery negligent                                       | 1 Yes, 2 No; -8 if skipped (B2 = 2)                                                                                                  |
| B4A, B4B     | Percent of fault: Carlson / Arkoma, Montgomery             | 0-100; -8 if skipped (B2 = 2)                                                                                                        |
| B5A to B5D   | Damages: medical, lost earnings, pain and suffering, total | whole dollars; -8 if skipped (B2 = 2)                                                                                                |
| B6           | Punitive damages                                           | 1 Yes, 2 No, 3 Not sure; -8 if skipped (B2 = 2)                                                                                      |
| B7           | Sure of answers                                            | 1 Not at all to 5 Completely                                                                                                         |
| B8A to B8D   | Believability: Montgomery, Carlson, Cooper, Stallworth     | 1 Not at all to 5 Very, 6 No opinion                                                                                                 |
| B9           | Most important reason                                      | text                                                                                                                                 |
| B10          | Would still like to know                                   | text                                                                                                                                 |

## MVF-Q\_entry\_template.xlsx

[Open the file](inputs/MVF-Q_entry_template.xlsx) · Excel workbook, 7 KB

**Sheet: DATA**

| JUROR | PANEL | A1 | A2 | A3 | A4 | A5\_1 | A5\_2 | A5\_3 | A5\_4 | A5\_5 | A5\_6 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: NOTES**

| JUROR | VARIABLE | ON THE FORM | KEYED AS |
|---|---|---|---|

**Sheet: BATCH**

| PANEL | RECRUITED | CHECKED IN | FORMS IN SCAN | ROWS KEYED | PART B DONE | DATE KEYED | KEYED BY |
|---|---|---|---|---|---|---|---|
| 1 | 12 |   |   |   |   |   |   |
| 2 | 12 |   |   |   |   |   |   |
| 3 | 12 |   |   |   |   |   |   |
| Total | 36 |   |   |   |   |   |   |

## MVF\_Panel1\_questionnaires.pdf

[Open the file](inputs/MVF_Panel1_questionnaires.pdf) · PDF, 591 KB

22 drawn or scanned pages (591 KB).

## MVF\_Panel2\_questionnaires.pdf

[Open the file](inputs/MVF_Panel2_questionnaires.pdf) · PDF, 584 KB

22 drawn or scanned pages (584 KB).

## MVF\_Panel3\_questionnaires.pdf

[Open the file](inputs/MVF_Panel3_questionnaires.pdf) · PDF, 594 KB

22 drawn or scanned pages (594 KB).
