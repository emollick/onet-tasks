Lars, version 3.7 and the description script are both finished and ready for Noah's review on Thursday. I had no SQL Server here, so **the script has not been run**. Please have it run once against a test copy before Monday the 26th.

**Dictionary**
- It now has 22 terms, 16 tables, 158 elements and 53 codes. Every entry from 3.6 is still there, in the same order.
- The log continues from CHG-0207 to CHG-0306, 100 rows. I replayed it against 3.6, and it accounts for every difference in the sheets. Types and nullability match the January 15 extract.
- `BinNo`, `FaxNo` and lot status OLD are Retired. `IsOrganic` is Deprecated until R2026.07.
- Layla's 33 entries move to Abebe, with one log row per sheet.
- Approved by is blank until Noah signs off.

**Script**
- It covers 42 columns: 21 with no description and 21 with an old one. Eight of the 42 are your backlog, where 3.6 was already right.
- The other 112 columns already match and are not listed.
- It compares each description with the live database first, so a second run changes nothing.

**Assumptions to confirm**
- **`IsCreditHold`:** the steward is Lauren Padilla, because it sits in the Sales area. Accounting sets the value, and the council named no one.
- **`ReleasedDtm`:** I described it as Mountain time. Jin's script says so only for `PlacedDtm`.
- **Crop year columns:** Derivation Rule is blank on all three. The release shows a one-time recalculation, not how new rows are set.

**Questions**
1. For Noah: should "Contract year" stay as a synonym for Crop year? The council said the signing date makes no difference, but it did not remove the synonym, so I left it.
2. For Jin: what moves an Available lot to Awaiting test once its retest date passes? The release did this once, and I found nothing in it that repeats. Without a regular job, some lots will stop matching the new definition of Available.

**For the report writers:** `IsOnTime` is 0 for orders that have not shipped as well as for late ones. Late-order counts need to filter on `ShipDate`.

Files are in output/:
- SEEDOPS_Data_Dictionary_v3.7.xlsx
- SEEDOPS_descriptions_v3.7.sql
