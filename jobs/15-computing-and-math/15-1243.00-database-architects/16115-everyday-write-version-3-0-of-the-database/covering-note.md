Patricia,

Version 3.0 of the database architecture document is ready for Thursday's review, with your approval shown as pending. Sections 1 to 11 keep their old numbers, and TelemetryHist is the new section 12. I added a short list of terms and a table of changes since 2.2 for the auditors.

**For Tamika (section 6.2).** The order is 1,000 GB in all, which includes TelemetryHist at full size for the larger fleet.

| Server | Disk to add |
|---|---|
| GCSQLP01 | 250 GB |
| GCSQLP02 | 750 GB |
| GCSQLP03 | None |

GCSQLP02 needs its disk first, because it passes 80% full around February. It has room for go-live on January 4 without the new disk.

**For Sharon (section 10).** Three of the four old deviations are closed. Ten are open: the FuelCards log file from last time and nine new ones, each with a suggested fix and priority. I would start with these four:
- SafetyMart holds driver violations and medical card dates but isn't encrypted.
- FleetMaint has no log backups, so up to a day of shop work orders could be lost.
- The customer portal's login has full control of its database.
- The link from GCSQLP03 to GCSQLP01 uses a fixed SQL login.

**TelemetryHist.** It will live on GCSQLP02 and load at 4:45 each morning, finishing by 5:05. The response times come from the design and still need testing.

**Questions for Thursday**
1. Should engine readings keep the driver number? The notes ask for full detail, so I kept it, but no report will show it. Dropping it later is easy; getting it back is not.
2. Should legal holds also cover hours-of-service records? The notes don't say so, and those records are still deleted after 7 months.
3. Does Operations need the trailer's location along with its temperatures? I left it out because the notes say temperatures only.

**Before then**
- **Carmen:** there are no legal holds until January 4. Readings for any open claim must be exported before they are 90 days old.
- **Sharon:** please confirm that backups are encrypted. I carried that statement over from 2.2 because the inventory doesn't record it, and the auditors will read it.

The document is `output/DB-ARCH-001_Database_Architecture_v3.0.docx`.
