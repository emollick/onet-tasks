Denise,

The standard, the abbreviation workbook and the request log are done. The first two are version 3.0, effective November 2. Your approval date is blank.

**Why 3.0:** section 2.5 calls for a whole number when something built correctly under the old release would no longer meet the new one. A plain `_dtm` column or a `_mth` table now falls in that group.

**Request log:** all 20 requests are answered.

| Answer | Requests |
|---|---|
| Approved | 13 |
| Approved with change | 3 (CR-061, CR-071, CR-073) |
| Declined | 2 (CR-059 `is_` flags, CR-063 `cust`) |
| Deferred | 1 (CR-069 plain English names, back in January) |
| Already covered | 1 (CR-077 view names) |

On Zachary's 40 parcel words, 23 are approved as asked and 5 got a different form. Another 7 were already on the list, and 5 are declined.

**Parcel names for Lars:** the new Appendix C has all 29 names from the log, with data types for the columns.

**Appendix B:** it now has 48 lines.
- 41 are new, and 24 of those are datetime columns that don't say which clock they are on.
- The two `fact_frt_bill_old` lines came off because the table was dropped in August.
- For the words we spelled two ways, the more common form won: `cnsgn`, `detn`, `tndr` and `srchg`. Nothing is renamed.

**Please look at these before you sign:**
1. **Incentive:** Zachary's note calls it the carriers' word for a discount tier, so I declined it and pointed it to discount. If parcel needs to tell the two apart, that should change.
2. **Package volume snapshot:** it is `fact_pcl_pkg_vol_snap_mthly`. Without `vol`, its key would have the same name as the package table's key. I reworded 8.1 to say how snapshot keys are named, which the design review didn't cover.
3. **Address correction:** Zachary's `adcor` was made up, so it is built from its two words. That meant adding correction (`crctn`), which nobody had asked for by itself.
4. **Vowels:** section 9.5 says to drop them, but about 30 forms already on the list keep one (`alloc`, `dest`). I let Zachary's similar ones stand, such as `consl` and `decl`.
5. **Dates:** I used October 16 as the prepared date and as the decision date on the abbreviation requests. Change them if you want another day.

Files are in /work/output:
- DW_Naming_Standard_v3.0.docx
- DW_Abbreviations_v3.0.xlsx
- Standards_Change_Requests_2026Q3.xlsx
