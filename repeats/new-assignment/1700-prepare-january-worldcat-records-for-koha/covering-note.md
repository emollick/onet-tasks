Good morning Frances,

The load file for Jin and the needs-cataloging list for Layla are ready. Together they account for all 36 titles and 48 barcodes.

| | Titles | Barcodes |
|---|---|---|
| Load file | 30 | 41 |
| Needs-cataloging list | 6 | 7 |

Jin should see 30 records and 41 items when he stages the file. I checked every record against Samir's list, and confirmed the file reads back cleanly, but I have not test-loaded it in Koha.

**Reserves**
- Jose's med-surg book is in the load, all three copies (two Main, one Grove City).
- **Dosage calculations** (Rourke, 9th ed.) is the one Reserve title that can't load. It's for Prof. Pruitt's NURS 2300, one copy at each branch. The only record was a level M vendor stub, so it's at the top of Layla's list. Prof. Pruitt may want a heads-up, with classes starting the 20th.

**The other five on Layla's list**
- **Nursing informatics** (Raghavan): only the e-book record came back. It points to a print record, OCLC 1480873749, that wasn't in your file. If you can pull that one today and it checks out, it might still make Wednesday's load.
- **Operating room nursing** (Duquette): the record matches our copy, but it has no NLM number and its LC number is in class R. It only needs a number from Layla.
- **Evidence-based practice** (Tolliver): we have the 5th edition, and only 4th edition records came back.
- **Infusion therapy** (Keller): the only record is cataloged in German.
- **Caps and lamps** (Tilden, alumni gift): nothing was found, and there is no ISBN.

**Changes and choices to know about**
- **Nursing leadership** (Boateng): the CIP record said 2025, but Samir's note says © 2026. I changed the year to 2026 in the 264, 008 and 050, and the call number is WY 105 B63 2026.
- I finished three other CIP records from Samir's list: Pediatric nursing care, Wound/ostomy, and Laboratory and diagnostic tests.
- **Critical care** is one record with two items, ending in v.1 and v.2.

Files are in output/:
- load_2026-01-14.mrc
- needs_cataloging_2026-01-14.xlsx
