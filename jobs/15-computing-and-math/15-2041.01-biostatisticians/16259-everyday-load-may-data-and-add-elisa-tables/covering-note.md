Dear Cheryl,

The May load (L2026-05) is complete and the database is at version 1.4, with the ELISA batch loaded. The three files are ready for Willie's freeze. One pattern in the ELISA repeats needs Bradley's explanation before anyone uses those results.

**Please ask Bradley about the ELISA repeats.** Six samples were repeated because their duplicates disagreed by more than 20%. In all six, the repeat mean matches the first mean to within 0.05 ng/mL (for example, M001137-A2 LTF is 55.19 both times). Independent repeats would not normally agree that closely. I loaded the values as received. DM-04 has no check for this, so it is not in the query list.

| L2026-05 | Added | Updated | Held |
|---|---|---|---|
| Participants | 14 | 11 | 0 |
| Visits | 50 | 4 | 1 |
| Specimens | 46 | 0 | 2 |
| Aliquots | 230 | see load notes | 10 |
| HMA results | 50 | see load notes | 4 |
| ELISA results | 163 (326 replicate readings) | 0 | 0 |

**Load**
- **April queries:** Six are closed. M001511, its aliquots and its HMA result are released to PG-0053. Q-202604-07 (PG-0056, no specimen) has had no answer and goes out again.
- **New queries:** There are eight. The 17 held rows wait on three of them: CR-0047's week 6 visit date, M001556 logged as SB-0008, and HMA sample M001655-A1.
- **PG-0048:** REDCap changed the birth date from 2026-01-13 to 2026-01-23. The week 2 and week 6 visits are now inside their windows.

**ELISA tables**
- **Reported results:** Lactoferrin has 76 and secretory IgA has 75. M001272-A2 has no reportable IgA result, as Bradley noted.
- **Later assays:** I tested made-up osteopontin results and a 19-oligosaccharide panel on a scratch copy. Both fit without changing the tables.
- **Plate labels:** Each must be unique across batches, so Bradley should continue from LTF-04 and IGA-04 rather than restart.

**Please confirm**
1. What maximum and soft ranges should apply to lactoferrin and IgA? None are given, so only a minimum of 0 is set and no ELISA value was range-checked. The dictionary has a new Analytes sheet for them.
2. Is June 4 right as the load date? I used it for the load, the new queries and the closures, with T. Novak as loader.
3. Is it acceptable to count the replicate table in readings in `load_log`? I logged 350 readings from 175 source rows, so the count matches the table. DM-04 counts source rows.

The query workbook has one sheet per recipient, so Willie can send each without showing one site another site's participants.

Files are in output/:
- pmg_study.db
- PMG_data_dictionary_v1.4.xlsx
- PMG_queries_2026-05.xlsx
