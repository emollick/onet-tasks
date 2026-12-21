Rosa, Wayne,

I've built the storage database, the load scripts, the section 3 workbook and a three-page design note. On today's records and the amended agreement, HPVS owes Norvane a credit of **$4,730.15** for April to June.

| Invoice | Invoiced | Charge now | Difference |
|---|---|---|---|
| April, INV-260418 | $19,639.00 | $19,264.00 | -$375.00 |
| May, INV-260533 | $30,592.25 | $26,783.45 | -$3,808.80 |
| June, INV-260641 | $23,109.40 | $22,563.05 | -$546.35 |
| **Total** | **$73,340.65** | **$68,610.50** | **-$4,730.15** |

- **What caused it:** Amendment 3 accounts for $2,986.80 of the credit, all in May. Late yard and hold corrections account for $2,263.05.
- **Our billing error:** our billing run closed each day at midnight UTC instead of midnight in Baltimore. Correcting that adds $519.70 to the charge. With days closed at UTC midnight, the database reproduces all 754 invoice lines to the cent.
- **Three units not in the figures:** they were scanned on arrival under wrong VINs, so they were never invoiced. Once HPVS corrects them, the charge rises by $907.00 and the credit falls to $3,823.15.
- **April hold history:** hold changes were not logged before 18 May, so $243.50 of April's cut-off figure (F3) rests on inferred hold states. Today's charge does not depend on this.

Questions for you:
1. **Rosa:** should the carriers get the whole file? Anyone who opens it sees your rates, invoices and dealer credit-hold remarks. I recommend giving them an export of unit status only. Please decide before Monday the 27th.
2. **Wayne:** can you wait for the VIN corrections before taking the memos? I suggest accruing the $4,730.15 now, so that each invoice needs only one memo.
3. **Wayne:** who in Finance will hold the master copy? The shared file should be read-only, because two people writing to it over a network drive can damage it.

I also included the July extract, with only Norvane's rows, so your team can rebuild the database and practice the monthly load. The commands are in section 6 of the note.

Minh

Files are in output/:
- norvane_storage.db
- norvane_storage_figures_2026Q2.xlsx
- norvane_storage_design_note.docx
- load/
- extract_2026-07-14/
