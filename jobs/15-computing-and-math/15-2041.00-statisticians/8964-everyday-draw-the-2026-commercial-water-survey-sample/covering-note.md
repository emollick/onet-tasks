Malia,

The sample file, design workbook and sampling statement are ready. We issue 1,398 of the 5,283 sites in the frame, 102 under the contract limit of 1,500. The counts agree across all three files, and the weights add back to the frame in all 28 strata.

**Expected margins at 95 percent confidence**

| Sector | Frame | Issued | Expected margin |
|---|---|---|---|
| Food service | 1,426 | 377 | ±9.9% |
| Hospitals and residential care | 107 | 107 | ±6.4% |
| Industrial | 474 | 168 | ±9.9% |
| Schools, worship and public institutions | 322 | 144 | ±9.6% |
| Lodging | 414 | 179 | ±9.6% |
| **Laundries and vehicle wash** | **95** | **95** | **±11.5%** |
| Office, retail and other commercial | 2,445 | 328 | ±9.9% |
| All sectors | 5,283 | 1,398 | ±4.3% |

**For Ronald**
- **Laundries and vehicle wash will miss 10 percent.** The statement says so in its opening paragraph and again in section 4.
- **More sample cannot fix it.** Every site in that sector is already issued. If 24 of its 42 class 3 sites respond, rather than the 21 we expect, the margin drops to just under 10 percent. That makes those sites the best place for extra follow-up.
- **The statement needs his signature and the date.** I left both blank.

**For your review**
- **Industrial class 3 (IND-3) is issued in full.** It needed 107 sites and has 97, so I recalculated classes 1 and 2 as section 5 requires. Its sites carry CERT_FLAG Y and will get eight call attempts. In all, 372 sites are flagged Y.
- **Sort ties:** the specification gives no rule for sites with the same district, ZIP and annual use. I broke those ties by PREM_ID.
- **Laundries and hospitals margins:** I rounded expected completes down, as section 5 does for any class issued in full. Without rounding, laundries would be ±11.2%, still a miss.
- **Gaps in the contact data:** 75 issued sites have no phone on file, and 20 of those have no contact name either. Language was blank for 232, sent as E per Gulfstream's layout.

**Rerunning the draw:** the seed, software version, 14 random starts and steps are on the Allocation sheet, blocks D and E. The last column of the Frame sheet repeats the selection by formula. I also rebuilt the frame and draw separately from the raw extract and got the same 1,398 sites.

I checked the sample file against every field rule and load check in Gulfstream's layout. It has no account numbers, premise numbers or water use. The workbook has all three, so it should stay internal.

Files are in output/:
- GFR_26-118_SAMPLE_v1.xlsx
- RS-2026-014_design_workbook.xlsx
- RS-2026-014_sampling_statement.docx
