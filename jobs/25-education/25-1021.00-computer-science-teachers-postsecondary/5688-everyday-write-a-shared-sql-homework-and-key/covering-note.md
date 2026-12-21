The HW3 handout, the instructor key and the key's SQL file are done. The SQL file runs top to bottom on `clinic_fall2026.db` with no errors. Every row count and result table, and what each common mistake returns, came from running the query on that database.

| # | Points | Question | Rows |
|---|---|---|---|
| 1 | 8 | Potassium tests ordered and resulted | 1 |
| 2 | 12 | Chronic conditions recorded for 15 or more different patients | 5 |
| 3 | 12 | Winter sick visits per family medicine provider, zeros kept | 13 |
| 4 | 14 | No-show rate by clinic, January–June 2026, Anthony Perez's definition | 6 |
| 5 | 14 | Diabetes patients with no A1C ever ordered, written two ways | 5 |
| 6 | 15 | A1C results more than 0.5 above the patient's own average | 9 |
| 7 | 15 | Debugging: joining to diagnoses inflates visits and minutes | 4 |
| 8 | 10 | Written: why a `NOT IN` list comes back empty | – |

- **Blueprint and rules:** The slots and points are unchanged. Only the no-show rate carries over from last fall. All eight tables are used.
- **Dates from the syllabus:** HW3 is released Monday, September 28 and due Friday, October 9 for all three sections. Late work closes Sunday, October 11. The key is marked not for release before Monday, October 12.
- **Section 90:** Problems 1–4 need nothing past Week 5, and the handout says so. Problems 5–8 use subqueries, which that section gets on September 30.

Please check these choices of mine:
- **Part points:** The blueprint left these open. I split Problem 5 as 7 and 7, and Problem 7 as 6 for the explanation and 9 for the fix.
- **Problem 3:** It covers only providers hired before 2026, so the two new Ashland hires aren't listed with zeros for a winter they didn't work.
- **Problem 5:** Any two of `NOT EXISTS`, `NOT IN` and `LEFT JOIN` with `IS NULL` earn full credit. `EXCEPT` is Week 7, so the handout rules it out.
- **Problems 7 and 8:** The handout prints the symptom, as HW2 Problem 6 did: 363 visits against a true 213, and an empty list. It doesn't give the cause.

I checked the page layout in LibreOffice, not Word, so page breaks may shift a little. The author field in both documents is blank.

Files are in output/:
- HW3_Fall2026.docx
- HW3_Fall2026_Key.docx
- HW3_Fall2026_Key.sql
