Julie,

The change log, release notes and Vernon's note are ready. **Please get the note to Vernon today.** It recommends holding Wednesday's export. Four errors were still live at Friday's dump, and they affect patient reports:

| Error | Should be | Reports affected |
|---|---|---|
| HbA2 flag limit is 3.8, raised for the bad column and never put back | 3.5 | 6 went out with no flag |
| Hb O-Arab comment says it isn't expected to cause disease, even with Hb S | Sickling comment (C07) | Up to 2 |
| Hb E protein name "corrected" to Glu26Lys | Glu27Lys | 4 |
| IVS1-5 class changed to b0; Vernon approved positions 1 and 2 only | b+, unless he decides otherwise | 7 |

**What differs from your note**
- **Six new, nothing dropped:** it was 11 added and 5 deleted. Five of the new variants took the deleted ids, so comparing ids hides it. One deleted record, Codon 15 (TGG>TGA), was not a duplicate.
- **Vernon as approver:** I named him only where there is written approval. Seven of the 27 changes have none, and two more went beyond what he approved. Others had conditions with no record they were met.
- **Formatting only:** Bay Colony matches on the exact protein name. With the new brackets, none of its names will match, and it gets no warning.

**Before anything goes out**
- The release notes describe the September 11 file, errors included. If Vernon holds the export for fixes, it needs a new dump, and the log and notes need revising.
- The notes name all four recipients and give you as the contact. Change that if someone else should take questions this week.

**Not in the folder, and recorded in the log**
- Who changed the Hb O-Arab comment, and when. The audit trail has been off since August 11.
- Tickets DB-206, 207, 208, 210 and 225.
- Reports from before 2026.
- The HBA2 reference sequence. I checked the HBB names and positions against your reference, but not HBA2.

**My calls to check**
- I classed the accent changes as Major because Blackstone looks variants up by name. Last quarter's log treated similar changes as Minor.
- The problem owners in the log are my suggestions.

I changed nothing in the database. Applying the log's 856 record lines to the 2026.2 variant table reproduces the 2026.3 one, apart from the automatic update stamps.

Files are in output/:
- GlobinDB_2026.3_change_log.xlsx
- GlobinDB_2026.3_release_notes.docx
- GlobinDB_2026.3_note_to_V_Moore.docx
