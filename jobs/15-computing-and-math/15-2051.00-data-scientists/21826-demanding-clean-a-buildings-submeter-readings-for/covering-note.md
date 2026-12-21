Cynthia,

All four items are done: the hourly file, the tenant workbook, the script and the two-page note for Keith. Each month adds up to the utility meter, and all 39 of Peter's readings off the meters match the corrected record within 0.6 kWh.

| Lease year | kWh |
|---|---|
| Tenants | 1,278,393.83 |
| Owner | 176,567.20 |
| Unaccounted for (2.1%) | 30,914.82 |
| **Utility meter** | **1,485,875.85** |

**Corrections that moved the most**
- **Tessaly and Osei Brandt:** Gateway 2 had their meters' names crossed until June 23. That moves 60,205 kWh from Tessaly to Osei Brandt.
- **Northlight:** its meter also counts Quillfeather's suite, so 74,759 kWh comes off Northlight.
- **Sable:** our current schedule shows the new meter's multiplier, 80. The old meter needs 40, which takes 35,971 kWh off Sable.
- **Lumen:** one of three phases went unregistered from December 3 to February 19. I added 16,071 kWh, shown as Estimated.
- **Sable again:** the meter was dead from February 5 to 26. I added 5,056 kWh, shown as Estimated.
- **Gateway 2 clock:** it ran four hours slow from May 14 to June 23. Yearly kWh does not change, but On-Peak and Building Peak Hour figures do for all seven meters on it.

The weakest figure is Sable's 592 kWh for February 10 and 11, when the utility was also estimating its own meter. The note gives the likely error and the effect of each other choice.

**Before this goes to Keith**
1. **Deadline:** Rider E-5 puts the one allowed correction inside the same 60 days as the statement. Both run out October 30, so a correction is only possible if the statements go out early.
2. **Other tenants' data:** the files show every tenant's hourly use, and Frances Murray represents only some of them. Keith should decide what she may see.
3. **Earlier years:** the crossed names were already there on September 1, 2025, and I can't tell when it began. Past Tessaly and Osei Brandt statements may be wrong. Northlight's are worth checking too. I kept this point out of Keith's note, which says only that the start date is unknown.
4. **Suite 910 air conditioner:** I assumed it runs off Quillfeather's panel. Peter should confirm, because otherwise Northlight is paying for it.

In the hourly file, "as recorded" takes the export literally. Stray zeros and meter rollovers therefore show as very large plus and minus values, each explained in the status column or on the workbook's Definitions sheet.

Files are in output/:
- hourly_clean.csv
- tenant_month.xlsx
- build_usage.py
- cleaning_note.docx
