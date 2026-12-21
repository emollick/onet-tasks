Malia,

The sample file, design workbook and sampling statement are done. The frame is 5,283 sites and we issue 1,398, which is 102 under the contract limit of 1,500. The counts agree across all three files, and the weights add back to the frame in all 28 strata.

**One sector misses 10 percent.** Laundries and vehicle wash is expected at ±11.5 percent. All 95 of its sites are already issued, so the unused 102 cannot help; only better response can. If 24 of its 42 class 3 sites complete, rather than the 21 expected at the 2021 rate, it comes just inside 10 percent. The statement says this in its opening paragraph and again under Table 3.

| Sector | Frame | Issued | Expected margin |
|---|---|---|---|
| Lodging | 414 | 179 | ±9.6% |
| Food service | 1,426 | 377 | ±9.9% |
| Office, retail and other commercial | 2,445 | 328 | ±9.9% |
| Industrial, wholesale and warehousing | 474 | 168 | ±9.9% |
| Schools, worship and public institutions | 322 | 144 | ±9.6% |
| Hospitals and residential care | 107 | 107 | ±6.4% |
| **Laundries and vehicle wash** | **95** | **95** | **±11.5%** |
| All sectors | 5,283 | 1,398 | ±4.3% |

These margins assume 2021 variability and response, and every class 4 site responding. Four sectors have almost no slack, so a small drop in response would push them over 10 percent.

**Points to check**
- **IND-3 is issued in full.** It needed 107 sites and has 97, so I issued all of them and recalculated IND-1 and IND-2. Gulfstream's layout makes those sites CERT_FLAG Y, with eight call attempts. In all, 372 sites are flagged Y.
- **Changes of hands.** Step 6 removes 202 sites with no current water account opened by June 30, 2025. At least 16 have a closed account at the same premise, so they look like existing premises with a new customer. I followed the specification as written.
- **Missing contacts.** In the sample file, 79 sites have no phone and 279 have no contact name. The layout allows blanks.
- **My choices where the specification is silent.** Ties in the draw order are broken by PREM_ID. Within a stratum and ZIP, SAMPLE_IDs follow site name, so they reveal nothing about water use.

**Rerunning the draw.** The seed, software versions, random starts and a short Python script are on the Allocation sheet. I ran that script from the finished workbook and it returned the same 1,398 sites. The Frame sheet also repeats the selection with worksheet formulas.

The workbook holds premise and account numbers, so it should stay internal. The statement is two pages, with Ronald's signature and date lines left blank.

Files are in output/:
- GFR_26-118_SAMPLE_v1.xlsx
- BRWSA_CII2026_design_workbook.xlsx
- BRWSA_CII2026_sampling_statement.docx
