# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SRS-2026-11\_Acceptance\_Tests.xlsx

[Open the file](output/SRS-2026-11_Acceptance_Tests.xlsx) · Excel workbook, 139 KB

**Sheet: Read\_me**

| Price Floor offer sheet: acceptance tests |   |
|---|---|
| Goes with SRS-2026-11, Software Requirements Specification, version 1.0, July 22, 2026 |   |
| What is here | 98 system tests (Tests) and 66 single-step cases (Unit\_Cases). Every requirement in the SRS has at least one (Coverage). |
| Sheet | What it holds |
| Tests | Each system test: setup, action, expected result, tolerance, and columns to record the result. Run these against the built system. |
| Unit\_Cases | One calculation or rule at a time. Inputs are written name=value; split on the semicolon. Suitable for automation as they stand. |
| Jul16\_Sheet | The July 16 sheet as it should print, all five regions. Links to Jul16\_Calc. |
| Jul16\_Calc | The July 16 sheet worked step by step in live formulas, one line per strike, with every intermediate value. |
| Jul16\_Inputs | The July 16 input values that Jul16\_Calc uses, picked from the vendor files and GCS tables by the SRS rules. |
| Expected\_Rows | What the job must write to PFC\_OFFER in 16 runs, R01 to R16, 60 rows each. Fixed values. R01 is July 16; the rest are the boundary and failure cases that change the numbers. |
| Runs | How to make the input data for each run, starting from the files supplied on July 16. |
| Wrong\_Builds | Likely mistakes, and which tests show them. Nine of them leave every July 16 floor unchanged. |
| v32\_Compare | July 16 under the new rules against workbook v3.2. |
| Coverage | Requirement IDs against test IDs. |
| Base data | CTSETL\_20260715\_F.csv, TSOFR\_20260715.csv and GCS\_tables\_20260716.xlsx, as supplied. “R01 with …” means that data with only the change named. Data for dates after July 15 reuses the July 15 prices and is for testing only. |
| Empty cell | In Expected\_Rows an empty cell means the field must be null, not zero. |
| Tolerance | “Exact” for anything written to PFC\_OFFER, shown or sent. Intermediate values carry the tolerance given. Times carry the tolerance given. |
| How it was checked | Expected\_Rows was calculated by a separate program, not by the formulas in Jul16\_Calc. The two agree on all 12 premiums and 60 floors (cells below). With the vol load taken off, the same formula gives every standard call in the July 15 file to within 0.01 of the vendor’s settlement. |
| July 16 agreement | Premiums: 12 of 12.   Floors: 60 of 60. |
| Recording results | Fill the yellow columns in Tests and Unit\_Cases. Result takes Pass, Fail or Blocked. |

**Sheet: Tests**

| System tests |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Start data and changes are described in Runs. Message texts (E-01 and so on) and the role grid are in SRS sections 9 and 4.1. |   |   |   |   |   |   |   |   |   |
| Test ID | Test | Requirement IDs | Start from / change | Action | Expected result | Tolerance | Result | Date | Notes |
| July 16 sheet |   |   |   |   |   |   |   |   |   |
| AT-101 | Full sheet, five regions | FR-003, FR-014, FR-015, FR-019, FR-021, CR-001, CR-002, CR-004, CR-005, CR-006, CR-007, CR-009, CR-014, CR-015, CR-016, CR-017 | Files and tables as supplied (R01) | Run for 2026-07-16 | 60 PFC\_OFFER rows equal to Expected\_Rows, run R01. VERSION\_NO 1, SHEET\_STATUS DRAFT, all cells OPEN. | Exact |   |   |   |
| AT-102 | Intermediate values, 12 strikes | CR-003, CR-008, CR-010, CR-011, CR-012, CR-013 | Files and tables as supplied (R01) | Run for 2026-07-16 with step output on | T, sigma, rate, DF, d1, d2, C equal to Jul16\_Calc | 1e-6 |   |   |   |
| AT-103 | Committed bales | FR-012 | Files and tables as supplied (R01) | Run for 2026-07-16 | Z6 30,760 committed, 14,240 left. H7 17,310 and 7,690. K7 7,020 and 2,980. None FULL. | Exact |   |   |   |
| AT-104 | Basis rows used | FR-010 | Files and tables as supplied (R01) | Run for 2026-07-16 | PH Z6 −525, not the void −252. SP Z6 −475, not the July 20 row −490. KS −600, −650, −690. | Exact |   |   |   |
| AT-105 | Warnings on the draft | FR-023, FR-043, CR-007 | Files and tables as supplied (R01) | Open the draft | Two E-04 warnings: K7 73.00 used 19.20 from 72 and 74; K7 77.00 used 19.65 from 76 and 79. No others. K7 78 is blank too but is not on the sheet. | Exact |   |   |   |
| Boundary runs |   |   |   |   |   |   |   |   |   |
| AT-111 | Floor rounds down, not to nearest (R02) | CR-016, CR-001 | R01 with this change. Add BASIS row SP, K7, −559, EFF\_DATE 2026-07-16, A. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R02. SP K7 75.00: raw 60.33, floor 60.30. Rounding to the nearest gives 60.35. | Exact |   |   |   |
| AT-112 | Futures on a whole cent (R03) | CR-005 | R01 with this change. Settlement file: Z6 futures SETTLE 68.37 becomes 69.00. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R03. Z6 strikes stay 69, 71, 73, 75. They do not move to 70. | Exact |   |   |   |
| AT-113 | Blank vols at both ends (R04) | CR-007 | R01 with this change. Settlement file: empty IMPL\_VOL on every K7/K7 call except strikes 7200, 7400, 7500 and 7600. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R04. K7 71.00 uses 19.08 (strike 72). K7 73.00 uses 19.20. K7 77.00 uses 19.52 (strike 76). | Exact |   |   |   |
| AT-114 | A month with no call vols (R05) | CR-007, FR-019, FR-021 | R01 with this change. Settlement file: empty IMPL\_VOL on every K7/K7 call. Leave the puts. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R05. 20 K7 cells NQ. Strike, futures, rate, fee and basis stored; vol, premium and floor null. | Exact |   |   |   |
| AT-115 | A missing basis row (R06) | FR-011, FR-021, FR-043 | R01 with this change. Delete the BASIS row KS, H7. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R06. 4 KS H7 cells NQ. Vol, rate and premium stored; basis and floor null. The other 56 are as R01. E-05 goes to Paul and Julia. | Exact |   |   |   |
| AT-116 | Exactly 100 bales left (R07) | FR-018 | R01 with this change. Add PFC\_CONTRACT row: crop 2026, K7, 2,880 bales, PENDING. Committed becomes 9,900 of 10,000. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R07. K7 OPEN. | Exact |   |   |   |
| AT-117 | 99 bales left (R08) | FR-018, FR-021 | As R07 with 2,881 bales. Committed becomes 9,901. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R08. 20 K7 cells FULL. Every number stored as in R01. | Exact |   |   |   |
| AT-118 | Floor equal to the loan rate (R09) | FR-019 | R01 with this change. Add BASIS row KS, K7, −950, EFF\_DATE 2026-07-16, A. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R09. KS K7 71.00: raw 55.01, floor 55.00, OPEN. | Exact |   |   |   |
| AT-119 | Floor just under the loan rate (R10) | FR-019, FR-021, CR-016 | As R09 with −952. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R10. KS K7 71.00: raw 54.99, floor 54.95 stored, NQ. Rounding to the nearest gives 55.00 and OPEN. | Exact |   |   |   |
| AT-120 | Basis change takes effect on its date (R11) | FR-010, FR-002 | R01 with this change. Both files: every TRADE\_DATE and RATE\_DATE becomes 20260717. Rename to match. | Run for 2026-07-20 | All 60 rows equal to Expected\_Rows, run R11. SP Z6 uses −490 and RP Z6 −515, the July 20 rows. | Exact |   |   |   |
| AT-121 | Rate file one business day old (R12) | FR-006, CR-009, FR-043 | R01 with this change. Remove TSOFR\_20260715.csv. Add TSOFR\_20260714.csv: 1M 32 days 3.7512; 3M 92 days 3.7204; 6M 187 days 3.6633; 12M 365 days 3.5581 (made-up rates). | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R12. Warning E-03. All 60 rates and 30 premiums change. | Exact |   |   |   |
| AT-122 | Exactly 21 days to expiry (R13) | FR-016, CR-009 | R01 with this change. Both files dated 20261022. Remove V6 futures and the U6, V6 and X6 options. Trailer VOLUME 315. | Run for 2026-10-23 | All 60 rows equal to Expected\_Rows, run R13. Z6 OPEN with 21 days. Rate is the 1M rate, 3.6214. | Exact |   |   |   |
| AT-123 | 18 days to expiry, the next sheet (R14) | FR-016, FR-021 | As R13, dated 20261023. Trailer VOLUME 315. | Run for 2026-10-26 | All 60 rows equal to Expected\_Rows, run R14. 20 Z6 cells CLOSED. Their numbers are still stored. | Exact |   |   |   |
| AT-124 | After the December option has expired (R15) | FR-017 | As R13, dated 20261116, with the Z6/Z6 options removed too. Trailer VOLUME 233. PFC\_OPT\_MONTH.EXP\_DATE for Z6 is 2026-11-13. | Run for 2026-11-17 | All 60 rows equal to Expected\_Rows, run R15. 20 Z6 cells CLOSED, not an error. Strike, futures, fee and basis stored; the rest null. | Exact |   |   |   |
| AT-125 | Vol load changed for one day (R16) | FR-028, CR-008 | R01 with this change. Override VOL\_LOAD 2.00 for 2026-07-16 with a reason, then rerun. | Run for 2026-07-16 | All 60 rows equal to Expected\_Rows, run R16. All 60 premiums and floors change. PFC\_PARAM still says 1.50. | Exact |   |   |   |
| AT-126 | Strike not in the file | CR-007 | R01 with the K7/K7 call row for strike 7700 deleted. Trailer VOLUME 449. | Run for 2026-07-16 | Same 60 rows as R01. A missing strike is treated as a blank vol. | Exact |   |   |   |
| AT-127 | Sheet after the December futures are gone too | FR-017, FR-004 | As R15, dated 20261214, with the Z6 futures row removed. Trailer VOLUME 232. H7 and K7 rows kept. | Run for 2026-12-15 | Version is built. Z6 CLOSED with strike and futures null as well. Check S6 does not fail. | Exact |   |   |   |
| AT-128 | Sheet between expiry and the file dropping the options | FR-016, FR-017 | As R14, dated 20261113. Z6/Z6 options still in the file. Trailer VOLUME 315. | Run for 2026-11-16 | Z6 has −3 days. CLOSED. Vol, rate, premium and floor null. No divide-by-zero. | Exact |   |   |   |
| Bad or missing files |   |   |   |   |   |   |   |   |   |
| AT-301 | Settlement file never arrives | FR-005, FR-043 | No CTSETL\_20260715\_F.csv | Run clock 5:30 to 7:31 | 9 tries: 5:30, 5:45, 6:00, 6:15, 6:30, 6:45, 7:00, 7:15, 7:30. No PFC\_OFFER rows. E-01 logged each try. After 7:30, E-02 to Paul, Bryan and Julia. | Exact |   |   |   |
| AT-302 | File arrives late but in time | FR-005 | Put the good file in at 6:10 | Run clock 5:30 to 7:31 | Tries at 5:30, 5:45 and 6:00 fail. The 6:15 try builds R01. No more tries. No E-02. | Exact |   |   |   |
| AT-303 | File good at the last try | FR-005 | Put the good file in at 7:29 | Run clock 5:30 to 7:45 | The 7:30 try builds R01. | Exact |   |   |   |
| AT-304 | File arrives after the last try | FR-005 | Put the good file in at 7:31 | Run clock to 10:00, then press Rerun | No rows. Rerun refused with E-12 (Q-07). | Exact |   |   |   |
| AT-305 | Only the preliminary file is there | FR-003 | CTSETL\_20260715\_P.csv only | Run clock 5:30 to 7:31 | No PFC\_OFFER rows. E-01 logged each try. After 7:30, E-02 to Paul, Bryan and Julia. | Exact |   |   |   |
| AT-306 | Yesterday’s final is there, today’s is not | FR-003 | CTSETL\_20260714\_F.csv only | Run clock 5:30 to 7:31 | No PFC\_OFFER rows. E-01 logged each try. After 7:30, E-02 to Paul, Bryan and Julia. The older file is not opened. | Exact |   |   |   |
| AT-307 | Preliminary rows under a final name (June 9) | FR-004 | R01 with SETL\_TYPE P on one option row | Run | File rejected, check S4. The whole file, not the row. | Exact |   |   |   |
| AT-308 | Wrong trade date inside the file | FR-004 | R01 with TRADE\_DATE 20260714 on every row | Run | File rejected, check S3. | Exact |   |   |   |
| AT-309 | Row count does not match the trailer | FR-004 | R01 with the last option row deleted. Trailer still 450. | Run | File rejected, check S5: 449 rows, trailer says 450. | Exact |   |   |   |
| AT-310 | No trailer (cut-off file) | FR-004 | R01 with the T row deleted | Run | File rejected, check S5. | Exact |   |   |   |
| AT-311 | No futures row for an offered month | FR-004 | R01 with the H7 futures row deleted. Trailer 449. | Run | File rejected, check S6. No sheet at all, not an NQ month. | Exact |   |   |   |
| AT-312 | Empty trailer SETL\_TYPE is not a failure | FR-004 | Files and tables as supplied (R01) | Run | File accepted. Trailer SETL\_TYPE is empty by design (A-02). | Exact |   |   |   |
| AT-313 | Field that will not read | FR-004 | R01 with SETTLE “N/A” on the Z6 futures row | Run | File rejected, check S2. | Exact |   |   |   |
| AT-314 | Zero vol | FR-004 | R01 with IMPL\_VOL 0.00 on the K7/K7 call 7500 | Run | File rejected, check S7. Zero is not treated as blank. | Exact |   |   |   |
| AT-315 | Header in the wrong order | FR-004 | R01 with the SETTLE and CHG columns swapped, header too | Run | File rejected, check S1. | Exact |   |   |   |
| AT-316 | Same option row twice | FR-004 | R01 with the K7/K7 call 7500 row repeated. Trailer 451. | Run | File rejected, check S8. | Exact |   |   |   |
| AT-321 | Newest rate file is 4 business days old | FR-006, FR-005 | R01 with only TSOFR\_20260709.csv | Run clock 5:30 to 7:31 | No PFC\_OFFER rows. E-01 logged each try. After 7:30, E-02 to Paul, Bryan and Julia. | Exact |   |   |   |
| AT-322 | Rate file has three rows | FR-006 | R01 with the 12M row deleted; TSOFR\_20260714.csv as in R12 also present | Run | File fails check R2 and is treated as missing. Result as R12 with warning E-03. | Exact |   |   |   |
| AT-331 | Limit day on an offered month | FR-022, FR-043 | R01 with LIM\_FLAG Y on the H7 futures row | Run | 60 rows as R01 but SHEET\_STATUS HOLD. E-07 to Bryan and Paul. | Exact |   |   |   |
| AT-332 | Limit flag on a month we do not offer | FR-022 | R01 with LIM\_FLAG Y on V6 and N7 futures | Run | DRAFT, not HOLD. | Exact |   |   |   |
| AT-333 | Limit flag on a CLOSED month | FR-022 | R14 with LIM\_FLAG Y on Z6 futures | Run for 2026-10-26 | DRAFT, not HOLD. | Exact |   |   |   |
| AT-341 | Vendor re-sends after the run | FR-007, FR-043 | R01 built. At 7:00 replace the settlement file: Z6 SETTLE 68.47 | Wait for the next check | E-08 to Paul. Version 1 unchanged. No new version. Both copies kept. | Exact |   |   |   |
| AT-342 | Paul reruns on the re-sent file | FR-007, FR-027 | After AT-341 | Approver presses Rerun | Version 2 uses 68.47. Version 1 SUPERSEDED. Version 1’s kept copy still has 68.37. | Exact |   |   |   |
| Settings |   |   |   |   |   |   |   |   |   |
| AT-351 | Same person tries to approve their own change | FR-013 | pspencer enters VOL\_LOAD 1.75 effective 2026-07-17 | pspencer approves | Refused, E-13. APPROVED\_BY stays null. | Exact |   |   |   |
| AT-352 | A second person approves | FR-013, FR-009 | After AT-351 | bhunt approves; run for 2026-07-17 | Row live. VOL\_PCT is vendor vol + 1.75 on July 17. A replay of July 16 still uses 1.50. | Exact |   |   |   |
| AT-353 | Fee missing for a month | FR-043, FR-019 | R01 with APPROVED\_BY null on SVC\_FEE H7 | Run | 20 H7 cells NQ. Vol, rate and premium stored; fee and floor null. E-06 to Paul and Bryan. | Exact |   |   |   |
| AT-354 | General setting missing | FR-043, FR-009 | R01 with no live LOAN\_RATE row | Run clock 5:30 to 7:31 | No rows. E-06 at the first try, E-02 after 7:30. | Exact |   |   |   |
| AT-355 | Next year’s crop by table rows only | FR-008 | Add 2027-crop rows to PFC\_OPT\_MONTH (Z7, H8, K8; FIRST\_SHEET\_DATE 2027-06-01), PFC\_PARAM and BASIS. Make a settlement file with those months. | Run for 2027-06-01 on the same build | 60 rows with CROP\_YR 2027 and months Z7, H8, K8. No 2026 months. No code or config file changed. | Exact |   |   |   |
| AT-356 | A sixth region by table rows only | FR-008 | Add a region to PFC\_REGION, and three BASIS rows | Run for 2026-07-16 | 72 rows. The new region is on the PDF and the portal. | Exact |   |   |   |
| Timetable |   |   |   |   |   |   |   |   |   |

… (49 more rows in the original file)

**Sheet: Unit\_Cases**

| Single-step cases |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Inputs and expected values are name=value pairs separated by semicolons. AT-221 to 225 and 231 to 238 use the July 15 vendor values. |   |   |   |   |   |   |   |   |
| Test ID | Requirement IDs | Step or rule | Inputs | Expected | Tolerance | Why this case | Result | Date |
| AT-201 | FR-001, FR-002 | run day | date=2026-07-16 (Thu) | run=yes; settlement\_date=2026-07-15 | Exact | An ordinary day |   |   |
| AT-202 | FR-001, FR-002 | run day | date=2026-07-20 (Mon) | run=yes; settlement\_date=2026-07-17 | Exact | Monday uses Friday |   |   |
| AT-203 | FR-001, FR-002 | run day | date=2026-07-06 (Mon) | run=yes; settlement\_date=2026-07-02 | Exact | July 3 was closed |   |   |
| AT-204 | FR-001 | run day | date=2026-07-03 (Fri) | run=no | Exact | In ICE\_CALENDAR |   |   |
| AT-205 | FR-001 | run day | date=2026-07-18 (Sat) | run=no | Exact | Weekend |   |   |
| AT-206 | FR-001, FR-002 | run day | date=2026-09-08 (Tue) | run=yes; settlement\_date=2026-09-04 | Exact | First live sheet, after Labor Day |   |   |
| AT-207 | FR-001, FR-002 | run day | date=2027-03-29 (Mon) | run=yes; settlement\_date=2027-03-25 | Exact | After Good Friday |   |   |
| AT-211 | CR-004, CR-005 | strikes | F=68.37; steps=0,2,4,6 | K=69.00,71.00,73.00,75.00 | Exact | July 16, Z6 |   |   |
| AT-212 | CR-004, CR-005 | strikes | F=69.00; steps=0,2,4,6 | K=69.00,71.00,73.00,75.00 | Exact | Already whole: no step up |   |   |
| AT-213 | CR-004, CR-005 | strikes | F=69.01; steps=0,2,4,6 | K=70.00,72.00,74.00,76.00 | Exact | Just over |   |   |
| AT-214 | CR-004, CR-005 | strikes | F=68.99; steps=0,2,4,6 | K=69.00,71.00,73.00,75.00 | Exact | Just under |   |   |
| AT-221 | CR-007 | vol | vols=72:19.08,74:19.32; K=73.00 | v=19.2000 | 1e-9 | July 16: K7 73 is blank. Halfway |   |   |
| AT-222 | CR-007 | vol | vols=76:19.52,79:19.91; K=77.00 | v=19.6500 | 1e-9 | July 16: K7 77 is blank, and so is 78. One third of the way |   |   |
| AT-223 | CR-007 | vol | vols=76:19.52,79:19.91; K=78.00 | v=19.7800 | 1e-9 | Two thirds of the way |   |   |
| AT-224 | CR-007 | vol | vols=72:19.08,74:19.32; K=71.00 | v=19.0800 | 1e-9 | Nothing lower: nearest one |   |   |
| AT-225 | CR-007 | vol | vols=75:19.40,76:19.52; K=79.00 | v=19.5200 | 1e-9 | Nothing higher: nearest one |   |   |
| AT-226 | CR-006 | vol | vols=71:19.00,72:19.08; K=71.00 | v=19.0000 | 1e-9 | Not blank: used as sent |   |   |
| AT-227 | CR-007, FR-019 | vol | vols=(none); K=71.00 | v=null; cell=NQ | Exact | No vols at all |   |   |
| AT-228 | CR-008 | vol load | v=19.65; VOL\_LOAD=1.50 | sigma=0.2115; VOL\_PCT=21.1500 | 1e-12 | Points added, then divided by 100 |   |   |
| AT-231 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=120 | r=3.56956522; DF=0.9882413600 | 1e-8 on r, 1e-10 on DF | July 16, Z6 |   |   |
| AT-232 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=211 | r=3.50931657; DF=0.9798460422 | 1e-8 on r, 1e-10 on DF | July 16, H7 |   |   |
| AT-233 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=274 | r=3.47029834; DF=0.9742668587 | 1e-8 on r, 1e-10 on DF | July 16, K7 |   |   |
| AT-234 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=31 | r=3.62140000; DF=0.9968912666 | 1e-8 on r, 1e-10 on DF | On the first tenor |   |   |
| AT-235 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=21 | r=3.62140000; DF=0.9978919698 | 1e-8 on r, 1e-10 on DF | Shorter than the first: use the first |   |   |
| AT-236 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=94 | r=3.58720000; DF=0.9907203409 | 1e-8 on r, 1e-10 on DF | On a tenor |   |   |
| AT-237 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=367 | r=3.41270000; DF=0.9663791097 | 1e-8 on r, 1e-10 on DF | On the last tenor |   |   |
| AT-238 | CR-009, CR-010 | rate and discount factor | rates=31:3.6214,94:3.5872,186:3.5248,367:3.4127; days=400 | r=3.41270000; DF=0.9634664237 | 1e-8 on r, 1e-10 on DF | Longer than the last: use the last |   |   |
| AT-241 | CR-002, CR-003 | time | EXP\_DATE=2026-11-13; sheet\_date=2026-07-16 | days=120; T=0.3287671233 | 1e-10 | 121 if counted from the settlement date |   |   |
| AT-242 | CR-011, CR-012, CR-013, CR-014 | call value and premium | F=70.00; K=70.00; vol\_pct\_with\_load=20.00; r=3.5000; days=365 | d1=0.10000000; d2=-0.10000000; N(d1)=0.53982784; N(d2)=0.46017216; C=5.38481121; P=5.39 | 1e-7; P exact | Futures at the strike, one year |   |   |
| AT-243 | CR-011, CR-012, CR-013, CR-014 | call value and premium | F=68.37; K=75.00; vol\_pct\_with\_load=22.51; r=3.6214; days=21 | d1=-1.68718331; d2=-1.74117647; N(d1)=0.04578405; N(d2)=0.04082633; C=0.06813747; P=0.07 | 1e-7; P exact | Short and far from the strike |   |   |
| AT-244 | CR-011, CR-012, CR-013, CR-014 | call value and premium | F=70.41; K=71.00; vol\_pct\_with\_load=20.50; r=3.4703; days=274 | d1=0.04182719; d2=-0.13578907; N(d1)=0.51668177; N(d2)=0.44599402; C=4.59268241; P=4.60 | 1e-7; P exact | Long and near the strike |   |   |
| AT-251 | CR-014 | premium rounding | C=3.066505 | P=3.07 | Exact | Up, as in the example |   |   |
| AT-252 | CR-014 | premium rounding | C=2.306927 | P=2.31 | Exact | Nearest would give 2.31 too |   |   |
| AT-253 | CR-014 | premium rounding | C=3.343295 | P=3.35 | Exact | Nearest would give 3.34 |   |   |
| AT-254 | CR-014 | premium rounding | C=2.70 | P=2.70 | Exact | Already a whole 0.01: no change |   |   |
| AT-255 | CR-014 | premium rounding | C=0.0001 | P=0.01 | Exact | Never zero |   |   |
| AT-261 | CR-001, CR-015, CR-016 | floor | F=69.52; BASIS\_PTS=-525; P=4.12; SVC\_FEE=1.10 | raw=59.05; floor=59.05 | Exact | Already on 0.05. Binary floating point gives 59.00 |   |   |
| AT-262 | CR-001, CR-015, CR-016 | floor | F=70.41; BASIS\_PTS=-559; P=3.19; SVC\_FEE=1.30 | raw=60.33; floor=60.30 | Exact | Nearest would give 60.35 |   |   |
| AT-263 | CR-001, CR-015, CR-016 | floor | F=70.41; BASIS\_PTS=-558; P=3.19; SVC\_FEE=1.30 | raw=60.34; floor=60.30 | Exact | 0.01 short of the next step: still down |   |   |
| AT-264 | CR-001, CR-015, CR-016 | floor | F=70.41; BASIS\_PTS=-557; P=3.19; SVC\_FEE=1.30 | raw=60.35; floor=60.35 | Exact | Exactly on the next step |   |   |
| AT-265 | CR-001, CR-015, CR-016 | floor | F=70.41; BASIS\_PTS=-952; P=4.60; SVC\_FEE=1.30 | raw=54.99; floor=54.95 | Exact | Nearest would give 55.00, the loan rate |   |   |
| AT-266 | CR-001, CR-015, CR-016 | floor | F=68.37; BASIS\_PTS=125; P=3.07; SVC\_FEE=0.90 | raw=65.65; floor=65.65 | Exact | Basis over futures adds |   |   |
| AT-267 | CR-017 | storage | v=19.65; VOL\_LOAD=1.50; r=3.56956522 | VOL\_PCT=21.1500; RATE\_PCT=3.56957; P and floor priced from the unrounded r | Exact | Stored values are copies, not inputs |   |   |
| AT-271 | FR-016 | cell status | days=21; cap\_less\_committed=5000; floor=58.40; loan=55.00 | status=OPEN | Exact | Exactly 21 days |   |   |
| AT-272 | FR-016 | cell status | days=20; cap\_less\_committed=5000; floor=58.40; loan=55.00 | status=CLOSED | Exact | 20 days |   |   |
| AT-273 | FR-016, FR-017 | cell status | days=-4; cap\_less\_committed=5000; floor=null; loan=55.00 | status=CLOSED | Exact | Expired |   |   |
| AT-274 | FR-018 | cell status | days=120; cap\_less\_committed=100; floor=58.40; loan=55.00 | status=OPEN | Exact | Exactly 100 left |   |   |
| AT-275 | FR-018 | cell status | days=120; cap\_less\_committed=99; floor=58.40; loan=55.00 | status=FULL | Exact | 99 left |   |   |
| AT-276 | FR-018 | cell status | days=120; cap\_less\_committed=-40; floor=58.40; loan=55.00 | status=FULL | Exact | Over the cap |   |   |
| AT-277 | FR-019 | cell status | days=120; cap\_less\_committed=5000; floor=55.00; loan=55.00 | status=OPEN | Exact | Equal to the loan rate |   |   |
| AT-278 | FR-019 | cell status | days=120; cap\_less\_committed=5000; floor=54.95; loan=55.00 | status=NQ | Exact | Below it |   |   |
| AT-279 | FR-019 | cell status | days=120; cap\_less\_committed=5000; floor=null; loan=55.00 | status=NQ | Exact | Cannot be priced |   |   |
| AT-280 | FR-020 | cell status | days=20; cap\_less\_committed=0; floor=null; loan=55.00 | status=CLOSED | Exact | All three apply: CLOSED wins |   |   |
| AT-281 | FR-020 | cell status | days=120; cap\_less\_committed=50; floor=54.00; loan=55.00 | status=FULL | Exact | FULL and NQ: FULL wins |   |   |
| AT-282 | FR-020 | cell status | days=20; cap\_less\_committed=5000; floor=54.00; loan=55.00 | status=CLOSED | Exact | CLOSED and NQ: CLOSED wins |   |   |
| AT-283 | FR-012 | committed bales | Z6 rows: 2026 SIGNED 100; 2026 PENDING 200; 2026 EXPIRED 300; 2026 CANCEL 400; 2025 SIGNED 500 | committed=300 | Exact | Status and crop both count |   |   |
| AT-284 | FR-010 | basis row | sheet\_date=2026-07-16; rows: -500 eff 2026-06-15 A; -525 eff 2026-07-06 A; -252 eff 2026-07-13 V; -540 eff 2026-07-20 A | BASIS\_PTS=-525 | Exact | Skip the void row and the future row |   |   |

… (9 more rows in the original file)

**Sheet: Jul16\_Sheet**

| July 16, 2026 offer sheet, expected |   |   |   |   |
|---|---|---|---|---|
| Test AT-101 and AT-606. Cents per pound. Settlement July 15, 2026. All 60 cells OPEN. |   |   |   |   |
| DECEMBER 2026 (Z6) |   | Futures | 68.37 |   |
| Upside starts above (strike) | 69 | 71 | 73 | 75 |
| South Plains floor | 59.65 | 60.4 | 61 | 61.45 |
| Rolling Plains floor | 59.4 | 60.15 | 60.75 | 61.2 |
| Panhandle floor | 59.15 | 59.9 | 60.5 | 60.95 |
| Oklahoma floor | 58.9 | 59.65 | 60.25 | 60.7 |
| Kansas floor | 58.4 | 59.15 | 59.75 | 60.2 |
| MARCH 2027 (H7) |   | Futures | 69.52 |   |
| Upside starts above (strike) | 70 | 72 | 74 | 76 |
| South Plains floor | 59.05 | 59.8 | 60.45 | 61 |
| Rolling Plains floor | 58.8 | 59.55 | 60.2 | 60.75 |
| Panhandle floor | 58.55 | 59.3 | 59.95 | 60.5 |
| Oklahoma floor | 58.3 | 59.05 | 59.7 | 60.25 |
| Kansas floor | 57.8 | 58.55 | 59.2 | 59.75 |
| MAY 2027 (K7) |   | Futures | 70.41 |   |
| Upside starts above (strike) | 71 | 73 | 75 | 77 |
| South Plains floor | 58.9 | 59.65 | 60.3 | 60.85 |
| Rolling Plains floor | 58.6 | 59.35 | 60 | 60.55 |
| Panhandle floor | 58.4 | 59.15 | 59.8 | 60.35 |
| Oklahoma floor | 58.1 | 58.85 | 59.5 | 60.05 |
| Kansas floor | 57.6 | 58.35 | 59 | 59.55 |

**Sheet: Jul16\_Calc**

| July 16 worked step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live formulas from Jul16\_Inputs. Column headings give the SRS step. Nothing is rounded except premium (up to 0.01) and floor (down to 0.05). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option month | Strike step | Futures F<br>CR-004 | Strike K<br>CR-005 | Days<br>CR-002 | T, years<br>CR-003 | Strike below with a vol | Its vol, % | Strike above with a vol | Its vol, % | Vol v, %<br>CR-006/007 | Sigma<br>CR-008 | DAYS below | Rate below | DAYS above | Rate above |
| Z6 | 0 | 68.37 | 69 | 120 | 0.3288 | 69 | 20.21 | 69 | 20.21 | 20.21 | 0.2171 | 94 | 3.5872 | 186 | 3.5248 |
| Z6 | 2 | 68.37 | 71 | 120 | 0.3288 | 71 | 20.43 | 71 | 20.43 | 20.43 | 0.2193 | 94 | 3.5872 | 186 | 3.5248 |
| Z6 | 4 | 68.37 | 73 | 120 | 0.3288 | 73 | 20.66 | 73 | 20.66 | 20.66 | 0.2216 | 94 | 3.5872 | 186 | 3.5248 |
| Z6 | 6 | 68.37 | 75 | 120 | 0.3288 | 75 | 21.01 | 75 | 21.01 | 21.01 | 0.2251 | 94 | 3.5872 | 186 | 3.5248 |
| H7 | 0 | 69.52 | 70 | 211 | 0.5781 | 70 | 19.47 | 70 | 19.47 | 19.47 | 0.2097 | 186 | 3.5248 | 367 | 3.4127 |
| H7 | 2 | 69.52 | 72 | 211 | 0.5781 | 72 | 19.7 | 72 | 19.7 | 19.7 | 0.212 | 186 | 3.5248 | 367 | 3.4127 |
| H7 | 4 | 69.52 | 74 | 211 | 0.5781 | 74 | 19.92 | 74 | 19.92 | 19.92 | 0.2142 | 186 | 3.5248 | 367 | 3.4127 |
| H7 | 6 | 69.52 | 76 | 211 | 0.5781 | 76 | 20.15 | 76 | 20.15 | 20.15 | 0.2165 | 186 | 3.5248 | 367 | 3.4127 |
| K7 | 0 | 70.41 | 71 | 274 | 0.7507 | 71 | 19 | 71 | 19 | 19 | 0.205 | 186 | 3.5248 | 367 | 3.4127 |
| K7 | 2 | 70.41 | 73 | 274 | 0.7507 | 72 | 19.08 | 74 | 19.32 | 19.2 | 0.207 | 186 | 3.5248 | 367 | 3.4127 |
| K7 | 4 | 70.41 | 75 | 274 | 0.7507 | 75 | 19.4 | 75 | 19.4 | 19.4 | 0.209 | 186 | 3.5248 | 367 | 3.4127 |
| K7 | 6 | 70.41 | 77 | 274 | 0.7507 | 76 | 19.52 | 79 | 19.91 | 19.65 | 0.2115 | 186 | 3.5248 | 367 | 3.4127 |
| The floor formula works in whole hundredths of a cent (ROUND to an integer, then step down by 5) so that a raw floor already on 0.05, such as 59.05, stays there. See SRS section 7.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Jul16\_Inputs**

| July 16 inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Picked from the July 15 vendor files and the July 16 GCS extract by the rules in SRS section 5. Typed values are blue. |   |   |   |   |   |   |
| Sheet date | 2026-07-16 |   |   |   |   |   |
| Settlement date | 2026-07-15 |   |   |   |   |   |
| Option month | Futures settle, c/lb | Option expiry | Service fee, c/lb | Bale cap | Committed, SIGNED + PENDING | Bales left |
| Z6 | 68.37 | 2026-11-13 | 0.9 | 45000 | 30760 | 14240 |
| H7 | 69.52 | 2027-02-12 | 1.1 | 25000 | 17310 | 7690 |
| K7 | 70.41 | 2027-04-16 | 1.3 | 10000 | 7020 | 2980 |
| Setting | Value | Unit |   |   |   |   |
| VOL\_LOAD | 1.5 | vol points |   |   |   |   |
| LOAN\_RATE | 55 | c/lb |   |   |   |   |
| STOP\_DAYS | 21 | days |   |   |   |   |
| MIN\_BALES | 100 | bales |   |   |   |   |
| PREM\_ROUND | 0.01 | c/lb, up |   |   |   |   |
| FLOOR\_ROUND | 0.05 | c/lb, down |   |   |   |   |
| Rate tenor | DAYS | RATE\_PCT |   |   |   |   |
| 1M | 31 | 3.6214 |   |   |   |   |
| 3M | 94 | 3.5872 |   |   |   |   |
| 6M | 186 | 3.5248 |   |   |   |   |
| 12M | 367 | 3.4127 |   |   |   |   |
| Basis, points | Z6 | H7 | K7 | EFF\_DATE of the row used |   |   |
| South Plains | -475 | -525 | -560 | 2026-07-06 |   |   |
| Rolling Plains | -500 | -550 | -590 | 2026-06-15 |   |   |
| Panhandle | -525 | -575 | -610 | 2026-07-06 |   |   |
| Oklahoma | -550 | -600 | -640 | 2026-06-15 |   |   |
| Kansas | -600 | -650 | -690 | 2026-07-15 |   |   |
| Standard options only (OPT\_MONTH = CONTRACT). Orange: vendor sent the strike with no vol. Grey: strike not in the file. |   |   |   |   |   |   |
| Strike, c/lb | Z6 call vol, % | H7 call vol, % | K7 call vol, % |   |   |   |
| 52 | 20.57 |   |   |   |   |   |
| 53 | 20.4 |   |   |   |   |   |
| 54 | 20.31 | 19.15 |   |   |   |   |
| 55 | 20.15 | 19.06 |   |   |   |   |
| 56 | 20.08 | 19.09 |   |   |   |   |
| 57 | 19.97 | 19.02 |   |   |   |   |
| 58 | 19.92 | 19.06 | 18.33 |   |   |   |
| 59 | 19.88 | 18.98 | 18.37 |   |   |   |
| 60 | 19.87 | 18.98 | 18.4 |   |   |   |
| 61 | 19.82 | 19 | 18.35 |   |   |   |
| 62 | 19.77 | 19 | 18.38 |   |   |   |
| 63 | 19.85 | 19 | 18.51 |   |   |   |
| 64 | 19.81 | 19.1 | 18.48 |   |   |   |
| 65 | 19.85 | 19.12 | 18.55 |   |   |   |
| 66 | 19.88 | 19.11 | 18.6 |   |   |   |
| 67 | 20.01 | 19.15 | 18.69 |   |   |   |
| 68 | 20.13 | 19.22 | 18.74 |   |   |   |
| 69 | 20.21 | 19.37 | 18.79 |   |   |   |
| 70 | 20.29 | 19.47 | 18.83 |   |   |   |
| 71 | 20.43 | 19.51 | 19 |   |   |   |
| 72 | 20.53 | 19.7 | 19.08 |   |   |   |
| 73 | 20.66 | 19.83 |   |   |   |   |
| 74 | 20.79 | 19.92 | 19.32 |   |   |   |
| 75 | 21.01 | 20.03 | 19.4 |   |   |   |
| 76 | 21.2 | 20.15 | 19.52 |   |   |   |
| 77 | 21.43 | 20.3 |   |   |   |   |
| 78 | 21.64 | 20.55 |   |   |   |   |
| 79 | 21.92 | 20.66 | 19.91 |   |   |   |
| 80 | 22.11 | 20.87 | 20.18 |   |   |   |
| 81 | 22.45 | 21.04 | 20.31 |   |   |   |
| 82 | 22.71 | 21.34 | 20.43 |   |   |   |
| 83 | 22.99 | 21.54 | 20.63 |   |   |   |

… (9 more rows in the original file)

**Sheet: Expected\_Rows**

| Expected PFC\_OFFER rows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fixed values for comparison. Filter on Run. Empty = null. Columns B to Q are PFC\_OFFER fields; R to T help to trace a difference. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | SHEET\_DATE | VERSION\_NO | SHEET\_STATUS | SETTLE\_DATE | CROP\_YR | REGION\_CD | OPT\_MONTH | STRIKE\_CTS | FUTURES\_CTS | VOL\_PCT | RATE\_PCT | PREMIUM\_CTS | FEE\_CTS | BASIS\_PTS | FLOOR\_CTS |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | Z6 | 69 | 68.37 | 21.71 | 3.5696 | 3.07 | 0.9 | -475 | 59.65 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | Z6 | 71 | 68.37 | 21.93 | 3.5696 | 2.31 | 0.9 | -475 | 60.4 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | Z6 | 73 | 68.37 | 22.16 | 3.5696 | 1.72 | 0.9 | -475 | 61 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | Z6 | 75 | 68.37 | 22.51 | 3.5696 | 1.27 | 0.9 | -475 | 61.45 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | H7 | 70 | 69.52 | 20.97 | 3.5093 | 4.12 | 1.1 | -525 | 59.05 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | H7 | 72 | 69.52 | 21.2 | 3.5093 | 3.35 | 1.1 | -525 | 59.8 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | H7 | 74 | 69.52 | 21.42 | 3.5093 | 2.7 | 1.1 | -525 | 60.45 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | H7 | 76 | 69.52 | 21.65 | 3.5093 | 2.17 | 1.1 | -525 | 61 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | K7 | 71 | 70.41 | 20.5 | 3.4703 | 4.6 | 1.3 | -560 | 58.9 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | K7 | 73 | 70.41 | 20.7 | 3.4703 | 3.84 | 1.3 | -560 | 59.65 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | K7 | 75 | 70.41 | 20.9 | 3.4703 | 3.19 | 1.3 | -560 | 60.3 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | SP | K7 | 77 | 70.41 | 21.15 | 3.4703 | 2.65 | 1.3 | -560 | 60.85 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | Z6 | 69 | 68.37 | 21.71 | 3.5696 | 3.07 | 0.9 | -500 | 59.4 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | Z6 | 71 | 68.37 | 21.93 | 3.5696 | 2.31 | 0.9 | -500 | 60.15 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | Z6 | 73 | 68.37 | 22.16 | 3.5696 | 1.72 | 0.9 | -500 | 60.75 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | Z6 | 75 | 68.37 | 22.51 | 3.5696 | 1.27 | 0.9 | -500 | 61.2 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | H7 | 70 | 69.52 | 20.97 | 3.5093 | 4.12 | 1.1 | -550 | 58.8 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | H7 | 72 | 69.52 | 21.2 | 3.5093 | 3.35 | 1.1 | -550 | 59.55 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | H7 | 74 | 69.52 | 21.42 | 3.5093 | 2.7 | 1.1 | -550 | 60.2 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | H7 | 76 | 69.52 | 21.65 | 3.5093 | 2.17 | 1.1 | -550 | 60.75 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | K7 | 71 | 70.41 | 20.5 | 3.4703 | 4.6 | 1.3 | -590 | 58.6 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | K7 | 73 | 70.41 | 20.7 | 3.4703 | 3.84 | 1.3 | -590 | 59.35 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | K7 | 75 | 70.41 | 20.9 | 3.4703 | 3.19 | 1.3 | -590 | 60 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | RP | K7 | 77 | 70.41 | 21.15 | 3.4703 | 2.65 | 1.3 | -590 | 60.55 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | Z6 | 69 | 68.37 | 21.71 | 3.5696 | 3.07 | 0.9 | -525 | 59.15 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | Z6 | 71 | 68.37 | 21.93 | 3.5696 | 2.31 | 0.9 | -525 | 59.9 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | Z6 | 73 | 68.37 | 22.16 | 3.5696 | 1.72 | 0.9 | -525 | 60.5 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | Z6 | 75 | 68.37 | 22.51 | 3.5696 | 1.27 | 0.9 | -525 | 60.95 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | H7 | 70 | 69.52 | 20.97 | 3.5093 | 4.12 | 1.1 | -575 | 58.55 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | H7 | 72 | 69.52 | 21.2 | 3.5093 | 3.35 | 1.1 | -575 | 59.3 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | H7 | 74 | 69.52 | 21.42 | 3.5093 | 2.7 | 1.1 | -575 | 59.95 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | H7 | 76 | 69.52 | 21.65 | 3.5093 | 2.17 | 1.1 | -575 | 60.5 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | K7 | 71 | 70.41 | 20.5 | 3.4703 | 4.6 | 1.3 | -610 | 58.4 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | K7 | 73 | 70.41 | 20.7 | 3.4703 | 3.84 | 1.3 | -610 | 59.15 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | K7 | 75 | 70.41 | 20.9 | 3.4703 | 3.19 | 1.3 | -610 | 59.8 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | PH | K7 | 77 | 70.41 | 21.15 | 3.4703 | 2.65 | 1.3 | -610 | 60.35 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | Z6 | 69 | 68.37 | 21.71 | 3.5696 | 3.07 | 0.9 | -550 | 58.9 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | Z6 | 71 | 68.37 | 21.93 | 3.5696 | 2.31 | 0.9 | -550 | 59.65 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | Z6 | 73 | 68.37 | 22.16 | 3.5696 | 1.72 | 0.9 | -550 | 60.25 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | Z6 | 75 | 68.37 | 22.51 | 3.5696 | 1.27 | 0.9 | -550 | 60.7 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | H7 | 70 | 69.52 | 20.97 | 3.5093 | 4.12 | 1.1 | -600 | 58.3 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | H7 | 72 | 69.52 | 21.2 | 3.5093 | 3.35 | 1.1 | -600 | 59.05 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | H7 | 74 | 69.52 | 21.42 | 3.5093 | 2.7 | 1.1 | -600 | 59.7 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | H7 | 76 | 69.52 | 21.65 | 3.5093 | 2.17 | 1.1 | -600 | 60.25 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | K7 | 71 | 70.41 | 20.5 | 3.4703 | 4.6 | 1.3 | -640 | 58.1 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | K7 | 73 | 70.41 | 20.7 | 3.4703 | 3.84 | 1.3 | -640 | 58.85 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | K7 | 75 | 70.41 | 20.9 | 3.4703 | 3.19 | 1.3 | -640 | 59.5 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | OK | K7 | 77 | 70.41 | 21.15 | 3.4703 | 2.65 | 1.3 | -640 | 60.05 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | Z6 | 69 | 68.37 | 21.71 | 3.5696 | 3.07 | 0.9 | -600 | 58.4 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | Z6 | 71 | 68.37 | 21.93 | 3.5696 | 2.31 | 0.9 | -600 | 59.15 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | Z6 | 73 | 68.37 | 22.16 | 3.5696 | 1.72 | 0.9 | -600 | 59.75 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | Z6 | 75 | 68.37 | 22.51 | 3.5696 | 1.27 | 0.9 | -600 | 60.2 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | H7 | 70 | 69.52 | 20.97 | 3.5093 | 4.12 | 1.1 | -650 | 57.8 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | H7 | 72 | 69.52 | 21.2 | 3.5093 | 3.35 | 1.1 | -650 | 58.55 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | H7 | 74 | 69.52 | 21.42 | 3.5093 | 2.7 | 1.1 | -650 | 59.2 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | H7 | 76 | 69.52 | 21.65 | 3.5093 | 2.17 | 1.1 | -650 | 59.75 |
| R01 | 2026-07-16 | 1 | DRAFT | 2026-07-15 | 2026 | KS | K7 | 71 | 70.41 | 20.5 | 3.4703 | 4.6 | 1.3 | -690 | 57.6 |

… (903 more rows and more columns in the original file)

**Sheet: Runs**

| How to make the data for each run |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Start from the files supplied on July 16. Change only what is listed. “K7/K7 call” means REC\_TYPE O, CONTRACT K7, OPT\_MONTH K7, PUT\_CALL C. |   |   |   |   |   |   |   |   |   |
| Run | Test ID | What it tests | Sheet date | Change to the July 16 data | What to look at | OPEN | CLOSED | FULL | NQ |
| R01 | AT-101 | The July 16 sheet | 2026-07-16 | None. The files and tables as supplied. | Everything. 60 OPEN. | 60 | 0 | 0 | 0 |
| R02 | AT-111 | Floor rounds down, not to nearest | 2026-07-16 | Add BASIS row SP, K7, −559, EFF\_DATE 2026-07-16, A. | SP K7 75.00: raw 60.33, floor 60.30. Rounding to the nearest gives 60.35. | 60 | 0 | 0 | 0 |
| R03 | AT-112 | Futures on a whole cent | 2026-07-16 | Settlement file: Z6 futures SETTLE 68.37 becomes 69.00. | Z6 strikes stay 69, 71, 73, 75. They do not move to 70. | 60 | 0 | 0 | 0 |
| R04 | AT-113 | Blank vols at both ends | 2026-07-16 | Settlement file: empty IMPL\_VOL on every K7/K7 call except strikes 7200, 7400, 7500 and 7600. | K7 71.00 uses 19.08 (strike 72). K7 73.00 uses 19.20. K7 77.00 uses 19.52 (strike 76). | 60 | 0 | 0 | 0 |
| R05 | AT-114 | A month with no call vols | 2026-07-16 | Settlement file: empty IMPL\_VOL on every K7/K7 call. Leave the puts. | 20 K7 cells NQ. Strike, futures, rate, fee and basis stored; vol, premium and floor null. | 40 | 0 | 0 | 20 |
| R06 | AT-115 | A missing basis row | 2026-07-16 | Delete the BASIS row KS, H7. | 4 KS H7 cells NQ. Vol, rate and premium stored; basis and floor null. The other 56 are as R01. | 56 | 0 | 0 | 4 |
| R07 | AT-116 | Exactly 100 bales left | 2026-07-16 | Add PFC\_CONTRACT row: crop 2026, K7, 2,880 bales, PENDING. Committed becomes 9,900 of 10,000. | K7 OPEN. | 60 | 0 | 0 | 0 |
| R08 | AT-117 | 99 bales left | 2026-07-16 | As R07 with 2,881 bales. Committed becomes 9,901. | 20 K7 cells FULL. Every number stored as in R01. | 40 | 0 | 20 | 0 |
| R09 | AT-118 | Floor equal to the loan rate | 2026-07-16 | Add BASIS row KS, K7, −950, EFF\_DATE 2026-07-16, A. | KS K7 71.00: raw 55.01, floor 55.00, OPEN. | 60 | 0 | 0 | 0 |
| R10 | AT-119 | Floor just under the loan rate | 2026-07-16 | As R09 with −952. | KS K7 71.00: raw 54.99, floor 54.95 stored, NQ. Rounding to the nearest gives 55.00 and OPEN. | 59 | 0 | 0 | 1 |
| R11 | AT-120 | Basis change takes effect on its date | 2026-07-20 | Both files: every TRADE\_DATE and RATE\_DATE becomes 20260717. Rename to match. | SP Z6 uses −490 and RP Z6 −515, the July 20 rows. | 60 | 0 | 0 | 0 |
| R12 | AT-121 | Rate file one business day old | 2026-07-16 | Remove TSOFR\_20260715.csv. Add TSOFR\_20260714.csv: 1M 32 days 3.7512; 3M 92 days 3.7204; 6M 187 days 3.6633; 12M 365 days 3.5581 (made-up rates). | Warning E-03. All 60 rates and 30 premiums change. | 60 | 0 | 0 | 0 |
| R13 | AT-122 | Exactly 21 days to expiry | 2026-10-23 | Both files dated 20261022. Remove V6 futures and the U6, V6 and X6 options. Trailer VOLUME 315. | Z6 OPEN with 21 days. Rate is the 1M rate, 3.6214. | 60 | 0 | 0 | 0 |
| R14 | AT-123 | 18 days to expiry, the next sheet | 2026-10-26 | As R13, dated 20261023. Trailer VOLUME 315. | 20 Z6 cells CLOSED. Their numbers are still stored. | 40 | 20 | 0 | 0 |
| R15 | AT-124 | After the December option has expired | 2026-11-17 | As R13, dated 20261116, with the Z6/Z6 options removed too. Trailer VOLUME 233. PFC\_OPT\_MONTH.EXP\_DATE for Z6 is 2026-11-13. | 20 Z6 cells CLOSED, not an error. Strike, futures, fee and basis stored; the rest null. | 40 | 20 | 0 | 0 |
| R16 | AT-125 | Vol load changed for one day | 2026-07-16 | Override VOL\_LOAD 2.00 for 2026-07-16 with a reason, then rerun. | All 60 premiums and floors change. PFC\_PARAM still says 1.50. | 60 | 0 | 0 | 0 |

**Sheet: Wrong\_Builds**

| Which tests show which mistake |   |   |   |   |   |
|---|---|---|---|---|---|
| Each mistake was run through all 16 runs. Counts are cells, out of 60, that differ from the right answer on the July 16 sheet. |   |   |   |   |   |
| Mistake | July 16: floors wrong | July 16: premiums wrong | July 16: statuses wrong | Seen in a July 16 floor? | Also shown by |
| Floor rounded to the nearest 0.05, as v3.2 does | 0 | 0 | 0 | No | AT-262, 263, 265; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-119 (R10) and 6 more runs |
| Floor rounded down in binary floating point | 10 | 0 | 0 | Yes | AT-261; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 10 more runs |
| v3.2 discount factor, EXP(-rate x days/365) | 0 | 0 | 0 | No | AT-102, AT-231 to 238; AT-120 (R11), AT-122 (R13) |
| v3.2 typed rate, 3.55 for every month | 0 | 15 | 0 | No | AT-231 to 238; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-115 (R06) and 6 more runs |
| v3.2 typed vols on K7 73, 77 and 78 | 5 | 10 | 0 | Yes | AT-221, 222; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Blank vol filled from the nearest strike instead of a straight line | 5 | 10 | 0 | Yes | AT-221 to 223; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-115 (R06) and 10 more runs |
| Serial options not filtered out | 40 | 40 | 0 | Yes | AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Put vols used instead of call vols | 5 | 40 | 0 | Yes | AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Vol load left off | 60 | 60 | 0 | Yes | AT-228; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Days counted from the settlement date, not the sheet date | 30 | 50 | 0 | Yes | AT-241; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Time to expiry over 360, not 365 | 60 | 60 | 0 | Yes | AT-241; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Time to expiry in trading days over 252 | 60 | 60 | 0 | Yes | AT-241; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Premium rounded to the nearest 0.01, not up | 0 | 35 | 0 | No | AT-253; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 11 more runs |
| Void basis rows not skipped | 4 | 0 | 0 | Yes | AT-284; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 10 more runs |
| Basis rows used before their effective date | 8 | 0 | 0 | Yes | AT-284; AT-111 (R02), AT-112 (R03), AT-113 (R04), AT-114 (R05) and 7 more runs |
| First strike is the next whole cent above, even when futures are on a whole cent | 0 | 0 | 0 | No | AT-212; AT-112 (R03) |
| Month closed at exactly 21 days | 0 | 0 | 0 | No | AT-271; AT-122 (R13) |
| Month full with exactly 100 bales left | 0 | 0 | 0 | No | AT-274; AT-116 (R07) |
| NQ when the floor equals the loan rate | 0 | 0 | 0 | No | AT-277; AT-118 (R09) |
| Expired and cancelled contracts counted as committed | 0 | 0 | 0 | No | AT-103, AT-283; AT-116 (R07) |

**Sheet: v32\_Compare**

| July 16: new rules against workbook v3.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v3.2 values are as saved in PFC\_Offer\_Sheet\_v3.2.xlsx. Kansas is not in v3.2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option month | Strike | Vol v3.2, % | Vol new, % | Rate v3.2, % | Rate new, % | DF v3.2 | DF new | Premium v3.2 | Premium new | Change | South Plains v3.2 | South Plains new | Change | Rolling Plains v3.2 | Rolling Plains new |
| Z6 | 69 | 20.21 | 20.21 | 3.55 | 3.5696 | 0.9884 | 0.9882 | 3.07 | 3.07 | 0 | 59.65 | 59.65 | 0 | 59.4 | 59.4 |
| Z6 | 71 | 20.43 | 20.43 | 3.55 | 3.5696 | 0.9884 | 0.9882 | 2.31 | 2.31 | 0 | 60.4 | 60.4 | 0 | 60.15 | 60.15 |
| Z6 | 73 | 20.66 | 20.66 | 3.55 | 3.5696 | 0.9884 | 0.9882 | 1.72 | 1.72 | 0 | 61 | 61 | 0 | 60.75 | 60.75 |
| Z6 | 75 | 21.01 | 21.01 | 3.55 | 3.5696 | 0.9884 | 0.9882 | 1.27 | 1.27 | 0 | 61.45 | 61.45 | 0 | 61.2 | 61.2 |
| H7 | 70 | 19.47 | 19.47 | 3.55 | 3.5093 | 0.9797 | 0.9798 | 4.12 | 4.12 | 0 | 59.05 | 59.05 | 0 | 58.8 | 58.8 |
| H7 | 72 | 19.7 | 19.7 | 3.55 | 3.5093 | 0.9797 | 0.9798 | 3.35 | 3.35 | 0 | 59.8 | 59.8 | 0 | 59.55 | 59.55 |
| H7 | 74 | 19.92 | 19.92 | 3.55 | 3.5093 | 0.9797 | 0.9798 | 2.7 | 2.7 | 0 | 60.45 | 60.45 | 0 | 60.2 | 60.2 |
| H7 | 76 | 20.15 | 20.15 | 3.55 | 3.5093 | 0.9797 | 0.9798 | 2.17 | 2.17 | 0 | 61 | 61 | 0 | 60.75 | 60.75 |
| K7 | 71 | 19 | 19 | 3.55 | 3.4703 | 0.9737 | 0.9743 | 4.6 | 4.6 | 0 | 58.9 | 58.9 | 0 | 58.6 | 58.6 |
| K7 | 73 | 19.25 | 19.2 | 3.55 | 3.4703 | 0.9737 | 0.9743 | 3.85 | 3.84 | -0.01 | 59.65 | 59.65 | 0 | 59.35 | 59.35 |
| K7 | 75 | 19.4 | 19.4 | 3.55 | 3.4703 | 0.9737 | 0.9743 | 3.18 | 3.19 | 0.01 | 60.35 | 60.3 | -0.05 | 60.05 | 60 |
| K7 | 77 | 19.75 | 19.65 | 3.55 | 3.4703 | 0.9737 | 0.9743 | 2.67 | 2.65 | -0.02 | 60.85 | 60.85 | 0 | 60.55 | 60.55 |
| 44 of the 48 floors are the same. The four May 75.00 floors are 0.05 lower. No floor moves by more than 0.10. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| May 75.00: v3.2 had a raw South Plains floor of 60.33 and printed 60.35. The new premium is 3.19, raw 60.32, and the floor rounds down to 60.30. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| May 73.00 and 77.00: vols come from the straight-line rule (19.20, 19.65) in place of typed values (19.25, 19.75). Premiums fall 0.01 and 0.02. Floors do not change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Coverage**

| Requirements against tests |   |   |   |   |
|---|---|---|---|---|
| Every M requirement has at least one test. Wording is shortened; the SRS governs. |   |   |   |   |
| Requirement ID | Priority | Requirement | Tests | Test IDs |
| FR-001 | M | The job shall start at 5:30 am Central on every trading day and on no other day. | 8 | AT-201 to 207, AT-401 |
| FR-002 | M | The settlement date shall be the latest trading day before the sheet date. | 6 | AT-120, AT-201 to 203, AT-206, 207 |
| FR-003 | M | The job shall price only from CTSETL\_yyyymmdd\_F.csv for the settlement date. It shall never use a preliminary (\_P) file or a file for an earlier trade date. | 3 | AT-101, AT-305, 306 |
| FR-004 | M | The job shall run checks S1 to S8 (section 5.2) before it prices anything. If any check fails it shall reject the whole file. | 11 | AT-127, AT-307 to 316 |
| FR-005 | M | If the settlement file is missing or rejected, the job shall try again every 15 minutes. The first try is 5:30 am, the ninth and last is 7:30 am. If the last try … | 5 | AT-301 to 304, AT-321 |
| FR-006 | M | The job shall use TSOFR\_yyyymmdd.csv for the settlement date. If that file is missing or fails a check in section 5.3, the job shall use the newest good rate file … | 8 | AT-121, AT-291 to 295, AT-321, 322 |
| FR-007 | M | Once a version exists for the day, the job shall look at the two input files every 15 minutes until 1:15 pm. If either has been re-sent, it shall send alert E-08 … | 2 | AT-341, 342 |
| FR-008 | M | The crop, option months, regions, fees, caps, strike steps and all other settings shall be read from tables. Adding next year’s crop shall need new rows only, no … | 2 | AT-355, 356 |
| FR-009 | M | For each setting the job shall use the PFC\_PARAM row for the crop with the latest EFF\_DATE on or before the sheet date and APPROVED\_BY filled. A row for the month … | 4 | AT-287, 288, AT-352, AT-354 |
| FR-010 | M | For each region and month the job shall use the BASIS row with ROW\_STATUS A and the latest EFF\_DATE on or before the sheet date. | 4 | AT-104, AT-120, AT-284, 285 |
| FR-011 | M | If a region and month has no usable basis row, its cells shall be NQ, alert E-05 shall go out, and the rest of the sheet shall be built. | 3 | AT-115, AT-286, AT-508 |
| FR-012 | M | Committed bales for a month shall be the sum of BALES on PFC\_CONTRACT rows for the crop and month, all regions, with CONTRACT\_STATUS SIGNED or PENDING. EXPIRED and … | 2 | AT-103, AT-283 |
| FR-013 | M | A change to PFC\_PARAM shall be entered by one person and approved by a different person. The software shall refuse approval by the person who entered it. The row is … | 2 | AT-351, 352 |
| FR-014 | M | Each run shall write one PFC\_OFFER row for each region, month and strike step, under a new VERSION\_NO that starts at 1 each sheet date. For the 2026 crop that is 5 … | 3 | AT-101, AT-505, AT-707 |
| FR-015 | M | Each cell shall be priced by CR-001 to CR-017 in section 7, in that order. | 1 | AT-101 |
| FR-016 | M | A month shall be CLOSED when days to option expiry (CR-002) are fewer than STOP\_DAYS (21). At exactly 21 days the month is still offered. | 6 | AT-122, 123, AT-128, AT-271 to 273 |
| FR-017 | M | After a month’s options expire and leave the vendor file, the month shall stay on the sheet as CLOSED. Missing option and futures rows for it are not an error. The … | 4 | AT-124, AT-127, 128, AT-273 |
| FR-018 | M | A month shall be FULL when BALE\_CAP less committed bales is under MIN\_BALES (100). Exactly 100 left is still offered. | 5 | AT-116, 117, AT-274 to 276 |
| FR-019 | M | A cell shall be NQ when its floor is below LOAN\_RATE (55.00) or it cannot be priced. A floor equal to the loan rate is OPEN. | 9 | AT-101, AT-114, AT-118, 119, AT-227, AT-277 to 279, AT-353 |
| FR-020 | M | The tests shall run in the order CLOSED, FULL, NQ. The first that applies is the status. If none applies the cell is OPEN. | 3 | AT-280 to 282 |
| FR-021 | M | When the status is CLOSED, FULL or NQ, the job shall still store every number it could calculate (section 8.2). | 6 | AT-101, AT-114, 115, AT-117, AT-119, AT-123 |
| FR-022 | M | If LIM\_FLAG is Y on the futures row of any month that is not CLOSED, the version shall be written with SHEET\_STATUS HOLD, not DRAFT, and alert E-07 sent. | 3 | AT-331 to 333 |
| FR-023 | M | The draft screen shall show each cell’s status, floor, premium, vol, rate, basis and fee, the change from yesterday’s floor, and every warning on the version … | 2 | AT-105, AT-610 |
| FR-024 | M | Change from yesterday shall be this floor less the floor in the same region, month and strike position on the last sheet published before today. The screen shall … | 2 | AT-611, 612 |
| FR-025 | M | An Approver shall be able to approve a DRAFT and to reject a DRAFT, HOLD or APPROVED version. Approval shall fill APPROVED\_BY and APPROVED\_TS. | 2 | AT-501, 502 |
| FR-026 | M | A HOLD shall be released only by Bryan Hunt. Release turns it into a DRAFT, which still needs approval. Nobody can approve a HOLD. | 2 | AT-503, 504 |
| FR-027 | M | An Approver shall be able to rerun. A rerun reads the files and tables again and makes a new version. Before publication the new version replaces the old one, which … | 2 | AT-342, AT-505 |
| FR-028 | M | An Approver shall be able to change the vol load, or the basis for one region and month, for that sheet date only. A typed reason is required. The change takes … | 4 | AT-125, AT-506 to 508 |
| FR-029 | M | No screen, import or role shall let anyone type or change a premium or a floor. | 1 | AT-509 |
| FR-030 | M | An APPROVED version shall be published at 8:15 am. A version approved after 8:15 shall be published on approval. PUBLISHED\_TS is filled then. | 2 | AT-402, 403 |
| FR-031 | M | At publication the job shall read committed bales again and reapply FR-016 to FR-020 using the approved numbers. If a month’s status changes, the new status is … | 2 | AT-407, 408 |
| FR-032 | M | If nothing has been published and nothing approved by 10:00 am, there shall be no sheet that day. An approval stamped 10:00:00 still counts. Open versions become … | 2 | AT-404, 405 |
| FR-033 | M | A PUBLISHED sheet shall become EXPIRED at 1:15 pm. So shall a correction that is still waiting for approval. | 2 | AT-406, AT-514 |
| FR-034 | M | An Approver or Contracts user shall be able to suspend a PUBLISHED sheet. They shall pick CORRECTION or MARKET and type a reason. | 1 | AT-510 |
| FR-035 | M | To correct a published sheet: suspend it (CORRECTION), rerun, approve. The new version is published on approval and the old one becomes SUPERSEDED. A rerun while a … | 3 | AT-511, 512, AT-514 |
| FR-036 | M | After a MARKET suspension the software shall refuse any rerun or approval for that sheet date. No price shall ever come from live or intraday futures. | 1 | AT-513 |
| FR-037 | M | Each role shall be able to do what section 4 lists for it and nothing else. A refused action shows message E-13 and is logged. | 1 | AT-601 |
| FR-038 | M | Role membership shall be held as data, so that a person can be added to or taken out of a role without a code change. The HOLD release right is held separately from … | 1 | AT-602 |
| FR-039 | M | Viewers and the grower portal shall read a published view (section 8.3), never PFC\_OFFER. The view shall not contain premium, vol, rate, fee or basis. | 2 | AT-603, 604 |
| FR-040 | M | Where a cell is not OPEN, the view, portal and PDF shall show the status word and shall not show or return the stored floor. | 2 | AT-605, AT-607 |
| FR-041 | M | At publication the job shall make a one-page PDF in the layout of section 8.4, with Kansas, and keep it with the version. | 2 | AT-606, 607 |
| FR-042 | M | The PDF shall be emailed at publication to offersheet@yhcotton.coop. No text message or phone step is built in this release (P1). | 1 | AT-608 |
| FR-043 | M | Each condition in section 9 shall produce the action, recipients and message given there. | 12 | AT-105, AT-115, AT-121, AT-301, AT-331, AT-341, AT-353, 354, AT-404, AT-407, AT-609, AT-707 |
| FR-044 | M | For every version the job shall keep an unaltered copy of both input files, and of every table row and setting it used, as they were at the time of the run. | 1 | AT-701 |
| FR-045 | M | Every run, approval, rejection, release, override, rerun, suspension, publication, settings change and refused action shall be logged with the user, the Central … | 4 | AT-501, AT-504, AT-506, AT-702 |
| FR-046 | M | Audit and Approver users shall be able to replay any past version from its kept copies. A replay shall give the same numbers and statuses, and shall write nothing … | 1 | AT-701 |
| FR-047 | S | A parallel-run setting shall keep the portal and the offersheet list switched off. PDFs go to a test address until the setting is changed for go-live. | 1 | AT-710 |
| FR-048 | S | For each parallel-run day the software shall list every floor beside the workbook’s floor, loaded from the workbook, and flag any difference of more than 0.10. | 2 | AT-711, 712 |
| CR-001 | M | Number types. Hold every price as an exact decimal: settlement, strike, basis, premium (after CR-014), fee, floor. Use 64-bit floating point only inside CR-003 and … | 8 | AT-101, AT-111, AT-261 to 266 |
| CR-002 | M | days = EXP\_DATE − sheet date, in calendar days. Count from the sheet date, not the settlement date. If the month has no option rows in the file, use the EXP\_DATE … | 2 | AT-101, AT-241 |
| CR-003 | M | T = days / 365 | 2 | AT-102, AT-241 |
| CR-004 | M | F = SETTLE on the futures (F) row where CONTRACT = the option month | 5 | AT-101, AT-211 to 214 |
| CR-005 | M | First strike: K1 = F rounded up to a whole cent. If F is already whole, K1 = F. The four strikes are K1 + STRIKE\_STEP1 to STRIKE\_STEP4 (0, 2, 4, 6). | 6 | AT-101, AT-112, AT-211 to 214 |
| CR-006 | M | v = IMPL\_VOL on the option (O) row where CONTRACT = OPT\_MONTH = the month, PUT\_CALL = C and STRIKE = K x 100 | 2 | AT-101, AT-226 |
| CR-007 | M | If that vol is blank, or the strike is not in the file: take the nearest lower strike KL and nearest higher strike KH that have a vol, and v = vL + (vH − vL) x (K − … | 11 | AT-101, AT-105, AT-113, 114, AT-126, AT-221 to 225, AT-227 |
| CR-008 | M | σ = (v + VOL\_LOAD) / 100 | 3 | AT-102, AT-125, AT-228 |
| CR-009 | M | r = rate for days, straight line on the DAYS column of the rate file: rL + (rH − rL) x (days − DL) / (DH − DL). If days is below the first DAYS use the first rate; … | 11 | AT-101, AT-121, 122, AT-231 to 238 |

… (17 more rows in the original file)

## SRS-2026-11\_Price\_Floor\_Offer\_Sheet.docx

[Open the file](output/SRS-2026-11_Price_Floor_Offer_Sheet.docx) · Word document, 67 KB

**Software Requirements Specification**

| Project name     | Price Floor offer sheet          |
|------------------|----------------------------------|
| Document no.     | SRS-2026-11                      |
| Version / date   | 1.0, for sign-off. July 22, 2026 |
| Business owner   | Bryan Hunt, risk                 |
| Author           | Luz Yang, risk analytics         |
| Development lead | Peter Bradley, IT                |

This document is written to be built from on its own. The tests are in SRS-2026-11_Acceptance_Tests.xlsx.

Where workbook v3.2 and the July 14 session notes differ, this document follows the notes. Points the notes leave open are in section 12, each with an owner, a date and what to build until it is answered.

#### 1. Purpose and scope

Each morning the cotton market is open, the software prices the Price Floor Contract and builds one offer sheet. The sheet gives a floor price for every region, option month and strike. The options desk checks and approves it. The software then puts it on the grower portal and emails it as a PDF by 8:15 am Central. Field representatives, gin offices and growers use those prices until 1:15 pm.

**In this release**

- The morning offer sheet for the Price Floor Contract, 2026 crop.

- Regions: South Plains, Rolling Plains, Panhandle, Oklahoma and, new this year, Kansas.

- Option months: December 2026, March 2027, May 2027.

- Four strikes a month: 5 regions x 3 months x 4 strikes = 60 prices.

- Draft, approval, publication, suspension and correction, with records for audit.

- Adding next year’s crop, months, fees and caps in tables, with no code change.

**Not in this release**

- Live or intraday prices.

- Hedge tickets for the desk.

- Working out what a grower is owed at pricing.

- Any other contract type.

#### 2. Background

Paul Spencer builds the sheet by hand in Excel from about 6:45 each morning. He pastes the vendor’s prices and vols, types the interest rate, the basis and any missing vols, and prints the Offer tab. Between June 1 and July 14 the sheet went out late or was reissued three times, and on July 9 there was none. The causes were a preliminary vendor file (June 9), a typing error in a basis (June 16) Paul being out (July 1) and nobody being in to run it (July 9).

The pricing formula stays. What changes:

| **Item**             | **Workbook v3.2 today**                                                                                 | **This release**                                                    |
|----------------------|---------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| **Missing vols**     | Typed by hand                                                                                           | Straight line between the nearest strikes that have a vol           |
| **Interest rate**    | One typed rate, 3.55 on July 16, for all months                                                         | Term SOFR from the vendor file, straight line to the days to expiry |
| **Discount factor**  | EXP(−rate x days / 365)                                                                                 | 1 / (1 + rate x days / 360)                                         |
| **Floor rounding**   | Nearest 0.05                                                                                            | Down to 0.05                                                        |
| **Basis**            | Typed in cents from an email                                                                            | BASIS table, in points                                              |
| **Kansas**           | Not on the sheet                                                                                        | Fifth region                                                        |
| **CLOSED, FULL, NQ** | No check in the workbook. Months are taken off by hand                                                  | Checked by rule when the draft is built and at publication          |
| **Same as before**   | First strike and the 2, 4, 6 steps; vol load; Black-76; time over 365; premium up to 0.01; service fees | No change                                                           |

On July 16 the new rules give the same floor as v3.2 in 44 of the 48 cells they share. The four May 75.00 floors are 0.05 lower. There v3.2 worked out 60.33 for South Plains and printed 60.35.

#### 3. Terms

The contract in one line: the grower gets a guaranteed floor price, plus any amount by which futures later settle above the strike. The cooperative covers that upside with a call option. The cost of the option, the premium, comes out of the floor.

| **Term**                      | **Meaning**                                                                                                                                                                                                                                                                                                                                |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Basis**                     | The difference between the cash price in a region and the futures price. Quoted in points, usually negative. −475 points means 4.75 cents under futures.                                                                                                                                                                                   |
| **Black-76**                  | The standard formula for the price of an option on a futures contract. Inputs: futures price, strike, time, volatility and interest rate. Section 7 gives it in full. The listed options are American, meaning they can be used before expiry. Model approval MR-2025-07 accepts the European formula, which ignores that, for this sheet. |
| **Business day**              | Same as trading day in this document.                                                                                                                                                                                                                                                                                                      |
| **Call option**               | The right, not the duty, to buy futures at the strike. It gains value as futures rise. It is what pays the grower the upside.                                                                                                                                                                                                              |
| **Cell**                      | One region, option month and strike on the sheet. One row in PFC_OFFER.                                                                                                                                                                                                                                                                    |
| **cents/lb**                  | Cents per pound, the unit of every price on the sheet. 68.37 means 68.37 cents, not dollars.                                                                                                                                                                                                                                               |
| **Committed bales**           | Bales on 2026-crop contracts that are SIGNED or PENDING.                                                                                                                                                                                                                                                                                   |
| **Crop year**                 | The year the cotton is harvested. This release covers the 2026 crop.                                                                                                                                                                                                                                                                       |
| **Discount factor**           | What one cent paid at expiry is worth today.                                                                                                                                                                                                                                                                                               |
| **Expiry**                    | Last trading day of the option. EXP_DATE in the vendor file. It falls before the month in the option’s name: the December 2026 option expires November 13, 2026.                                                                                                                                                                           |
| **Floor, floor price**        | The minimum price the grower is guaranteed, after the premium and the service fee.                                                                                                                                                                                                                                                         |
| **Futures**                   | A contract to buy or sell cotton at a set future month, traded on ICE. Contract: ICE Cotton No. 2.                                                                                                                                                                                                                                         |
| **GCS**                       | Grower Contract System, where the basis, contract, settings and offer tables sit.                                                                                                                                                                                                                                                          |
| **Implied volatility, “vol”** | How much the market expects the futures price to move, as a percent a year. A higher vol makes the option cost more. The vendor works it out for each strike.                                                                                                                                                                              |
| **Limit day**                 | A day when futures stopped at the most the exchange lets them move. The settlement may not be a true price.                                                                                                                                                                                                                                |
| **Loan rate**                 | The government’s base loan rate, 55.00 cents/lb for 2026 upland cotton. The cooperative will not offer a floor below it.                                                                                                                                                                                                                   |
| **NQ**                        | No quote. The cell is not offered today.                                                                                                                                                                                                                                                                                                   |
| **Option month**              | The futures month the contract is tied to. Z6 = December 2026, H7 = March 2027, K7 = May 2027. The letter is the month, the digit the last digit of the year.                                                                                                                                                                              |
| **Point**                     | One hundredth of a cent. 100 points = 1 cent/lb. Not the same as a vol point.                                                                                                                                                                                                                                                              |
| **Premium**                   | The price of the call option, in cents/lb. It comes out of the grower’s floor.                                                                                                                                                                                                                                                             |
| **Serial option**             | An option that expires in a month without its own futures, such as X6 (November) on Z6 futures. It is in the file and is never used.                                                                                                                                                                                                       |
| **Service fee**               | The cooperative’s charge, in cents/lb, set by month.                                                                                                                                                                                                                                                                                       |
| **Settlement**                | The official price the exchange sets at the close. The preliminary one comes out first. The final one is the one we use.                                                                                                                                                                                                                   |
| **Sheet date**                | The day the offer sheet is for.                                                                                                                                                                                                                                                                                                            |
| **Settlement date**           | The trading day before the sheet date. Its prices go into the sheet.                                                                                                                                                                                                                                                                       |
| **Standard option**           | The option named for the same month as its futures. OPT_MONTH equals CONTRACT.                                                                                                                                                                                                                                                             |
| **Strike**                    | The futures price above which the grower is paid more than the floor.                                                                                                                                                                                                                                                                      |
| **Tenor**                     | The length of a Term SOFR rate: 1, 3, 6 or 12 months.                                                                                                                                                                                                                                                                                      |
| **Term SOFR**                 | The interest rate used to discount. Published daily for the four tenors.                                                                                                                                                                                                                                                                   |
| **Trading day**               | A weekday that is not in ICE_CALENDAR.                                                                                                                                                                                                                                                                                                     |
| **Vol load**                  | A safety margin added to the vendor’s vol, 1.50 vol points today. A vol point is one percentage point: 20.21 becomes 21.71.                                                                                                                                                                                                                |

#### 4. Users and permissions

| **Role**         | **Who**                                    | **Can**                                                                                                                                  | **Cannot**                                                                            |
|------------------|--------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| **Approver**     | Paul Spencer, Bryan Hunt                   | Approve, reject, suspend, rerun. Change the vol load or a basis for that day only, with a typed reason. Enter or approve settings (A-14) | Approve their own settings change. Type over a premium or floor. Paul: release a HOLD |
| **HOLD release** | Bryan Hunt only                            | Release a HOLD, which turns it into a DRAFT                                                                                              | Pass the right on. A new Approver does not get it                                     |
| **Contracts**    | Julia Kelley and her two assistants (Q-09) | View drafts. Suspend a published sheet. Keep the BASIS table in GCS, as today                                                            | Approve, reject, rerun or change inputs on the sheet                                  |
| **Viewer**       | Field reps, gin offices, grower portal     | See published sheets: strikes, floors, status                                                                                            | See drafts, premium, vol, rate, fee or basis                                          |
| **Audit**        | Anthony Rojas                              | Read everything. Replay a past sheet, which writes nothing                                                                               | Change anything                                                                       |

##### 4.1 What each role can do

Test AT-601 runs this grid. The job itself runs under a service account, which is the only account that writes prices.

| **\#** | **Action**                                          | **Paul** | **Bryan** | **Contracts** | **Viewer** | **Audit** |
|--------|-----------------------------------------------------|----------|-----------|---------------|------------|-----------|
| **1**  | See drafts and warnings                             | Yes      | Yes       | Yes           | No         | Yes       |
| **2**  | Approve a DRAFT                                     | Yes      | Yes       | No            | No         | No        |
| **3**  | Reject a version                                    | Yes      | Yes       | No            | No         | No        |
| **4**  | Rerun                                               | Yes      | Yes       | No            | No         | No        |
| **5**  | Change vol load or basis for the day                | Yes      | Yes       | No            | No         | No        |
| **6**  | Release a HOLD                                      | No       | Yes       | No            | No         | No        |
| **7**  | Suspend a published sheet                           | Yes      | Yes       | Yes           | No         | No        |
| **8**  | Enter a PFC_PARAM change, or approve someone else’s | Yes      | Yes       | No            | No         | No        |
| **9**  | See a published sheet                               | Yes      | Yes       | Yes           | Yes        | Yes       |
| **10** | Read the action log, kept files and settings        | Yes      | Yes       | No            | No         | Yes       |
| **11** | Replay a past version                               | Yes      | Yes       | No            | No         | Yes       |
| **12** | Type over a premium or a floor                      | No       | No        | No            | No         | No        |

#### 5. Data inputs

Two vendor files and four GCS tables go in. Brazos Market Data delivers the files by SFTP to the inbound folder: comma-separated, one header row, no quotes. An empty field means “not available”. It never means zero.

##### 5.1 Units

The same kind of number arrives in different units. Convert on reading.

| **Field**                    | **Example as sent** | **Means**                   | **Convert**                               |
|------------------------------|---------------------|-----------------------------|-------------------------------------------|
| **STRIKE (vendor)**          | 6900                | 69.00 cents/lb              | Divide by 100                             |
| **SETTLE (vendor)**          | 68.37               | 68.37 cents/lb              | None                                      |
| **IMPL_VOL (vendor)**        | 20.21               | 20.21 percent a year        | Add VOL_LOAD, then divide by 100          |
| **RATE_PCT (vendor)**        | 3.5872              | 3.5872 percent a year       | Divide by 100 in CR-010                   |
| **BASIS_PTS (GCS)**          | −475                | 4.75 cents/lb under futures | Divide by 100                             |
| **VOL_LOAD (GCS)**           | 1.50                | 1.50 vol points             | Add to IMPL_VOL while both are in percent |
| **SVC_FEE, LOAN_RATE (GCS)** | 0.90, 55.00         | cents/lb                    | None                                      |

##### 5.2 Settlement file: CTSETL_yyyymmdd_F.csv

**When.** The final file arrives about 6:00 pm on the trade date. The date in the name is the trade date. The July 16 sheet uses CTSETL_20260715_F.csv. The \_P file is preliminary and is never used.

**Which rows.** For each option month take (a) the F row where CONTRACT is the month, and (b) the O rows where CONTRACT and OPT_MONTH are both the month and PUT_CALL is C. Skip the rest. Serial options such as X6 sit on Z6 futures and have the same strikes, so a lookup on CONTRACT and STRIKE alone finds the wrong vol. Do not rely on row order.

| **Field**      | **Type**  | **Units**      | **Use**                                                                                     | **Check** |
|----------------|-----------|----------------|---------------------------------------------------------------------------------------------|-----------|
| **REC_TYPE**   | char 1    |                | F futures, O option, T trailer                                                              | S2        |
| **TRADE_DATE** | yyyymmdd  | date           | Must be the settlement date                                                                 | S3        |
| **PROD**       | char 2    |                | CT, cotton                                                                                  | S2        |
| **CONTRACT**   | char 2    | month code     | Futures month. On O rows, the futures under the option                                      | S6        |
| **OPT_MONTH**  | char 2    | month code     | O rows. Use the row only if it equals CONTRACT                                              |           |
| **PUT_CALL**   | char 1    |                | O rows. Use C only                                                                          |           |
| **STRIKE**     | integer   | 1/100 cent/lb  | O rows. Match to the strike x 100                                                           | S2, S8    |
| **SETTLE**     | decimal 2 | cents/lb       | F rows: the futures price F. O rows: not used. The vendor’s option price is not our premium | S2, S6    |
| **CHG**        | decimal 2 | cents/lb       | Not used                                                                                    |           |
| **IMPL_VOL**   | decimal 2 | percent a year | O rows. Empty when nobody holds that strike. Then use CR-007                                | S7        |
| **VOLUME**     | integer   | rows           | T row: how many F and O rows the file has. Not used elsewhere                               | S5        |
| **OPEN_INT**   | integer   | contracts      | Not used                                                                                    |           |
| **EXP_DATE**   | yyyymmdd  | date           | O rows. Last trading day of the option. Keep it in PFC_OPT_MONTH each run                   | S8        |
| **SETL_TYPE**  | char 1    |                | F final, P preliminary. Empty on the T row                                                  | S4        |
| **LIM_FLAG**   | char 1    |                | F rows. Y = settled at the daily limit (FR-022)                                             | S2        |

**Checks.** Run all of them before pricing. One failure rejects the whole file (FR-004), and the next try is 15 minutes later (FR-005).

| **Check** | **Rule**                                                                                                                     |
|-----------|------------------------------------------------------------------------------------------------------------------------------|
| **S1**    | The file is there, with the exact name, and its header row matches the vendor’s 15 fields in order.                          |
| **S2**    | Every row has 15 fields. Dates, codes and numbers that the job uses can be read as their type.                               |
| **S3**    | TRADE_DATE on every row, trailer included, is the settlement date.                                                           |
| **S4**    | SETL_TYPE is F on every F and O row. Check the rows, not just the file name.                                                 |
| **S5**    | There is one T row and it is last. Its VOLUME equals the number of F and O rows. On July 15 that is 450.                     |
| **S6**    | There is exactly one F row, with SETTLE above zero, for every option month that is not CLOSED.                               |
| **S7**    | IMPL_VOL on a call the job uses is empty or above zero.                                                                      |
| **S8**    | No standard call appears twice for the same month and strike, and all of a month’s standard options carry the same EXP_DATE. |

S1, S2, S7 and S8 come from the vendor’s layout. S3 to S6 are the checks named in the session.

##### 5.3 Rate file: TSOFR_yyyymmdd.csv

**When.** About 7:00 am on the rate date, so the file for the settlement date is a day old when the job runs. Take the file dated the settlement date. If it is missing or bad, go back one business day at a time, three at most (FR-006). This is likely when the settlement date was a bank holiday but cotton traded.

| **Field**                | **Type**  | **Units**      | **Use**                                              | **Check** |
|--------------------------|-----------|----------------|------------------------------------------------------|-----------|
| **RATE_DATE**            | yyyymmdd  | date           | Must equal the date in the file name                 | R1        |
| **TENOR**                | char 3    |                | 1M, 3M, 6M, 12M                                      | R2        |
| **START_DATE, END_DATE** | yyyymmdd  | date           | Not used                                             |           |
| **DAYS**                 | integer   | calendar days  | The x-axis for CR-009                                | R2        |
| **RATE_PCT**             | decimal 4 | percent a year | The rate for that tenor. Simple interest, actual/360 | R3        |

| **Check** | **Rule**                                                                |
|-----------|-------------------------------------------------------------------------|
| **R1**    | RATE_DATE on every row equals the date in the file name.                |
| **R2**    | There are four rows, one for each tenor, and DAYS rises from 1M to 12M. |
| **R3**    | RATE_PCT is a number on every row.                                      |

##### 5.4 BASIS (GCS)

Julia Kelley keeps this table. Read it at each run. For each region and month take the row with ROW_STATUS A and the latest EFF_DATE on or before the sheet date. Two traps in the July 16 extract: Panhandle Z6 has a newer row, −252, that is void, and South Plains Z6 has a row, −490, that starts July 20. The right values are −525 and −475.

| **Field**      | **Type**    | **Units**  | **Use**                                    | **Check**                              |
|----------------|-------------|------------|--------------------------------------------|----------------------------------------|
| **REGION_CD**  | char(2)     |            | SP, RP, PH, OK, KS                         |                                        |
| **OPT_MONTH**  | char(2)     | month code | Match to the month                         |                                        |
| **BASIS_PTS**  | int         | points     | CR-015. 100 points = 1 cent/lb             |                                        |
| **EFF_DATE**   | date        | date       | First sheet date the row applies to        | One row only on the latest date (A-01) |
| **ROW_STATUS** | char(1)     |            | A active. Skip V, void                     |                                        |
| **ENTERED_BY** | varchar(20) |            | Kept with the version, not used in pricing |                                        |

**If there is no usable row:** the cells for that region and month are NQ, alert E-05 goes out, and the rest of the sheet is built (FR-011).

##### 5.5 PFC_CONTRACT (GCS)

Read at each run and again at publication. Add up BALES by OPT_MONTH over all regions, where CROP_YR is the crop and CONTRACT_STATUS is SIGNED or PENDING. The cap is for the month, not the region. On July 16 this gives 30,760 for Z6, 17,310 for H7 and 7,020 for K7.

| **Field**           | **Type**   | **Units**  | **Use**                                                | **Check**       |
|---------------------|------------|------------|--------------------------------------------------------|-----------------|
| **CROP_YR**         | int        | year       | 2026 for this crop. The table also holds 2025          |                 |
| **OPT_MONTH**       | char(2)    | month code | Group by                                               |                 |
| **BALES**           | int        | bales      | Sum                                                    | Zero or more    |
| **CONTRACT_STATUS** | varchar(8) |            | Count SIGNED and PENDING. Leave out EXPIRED and CANCEL | One of the four |

If the table cannot be read, the try has failed and FR-005 applies. A month with no contracts has zero committed.

##### 5.6 PFC_PARAM (GCS)

Take the row for the setting, crop and month with the latest EFF_DATE on or before the sheet date and APPROVED_BY filled (FR-009). OPT_MONTH null means all months.

| **PARAM_CD**          | **By month** | **July 16 value**               | **Unit**              | **Used in** |
|-----------------------|--------------|---------------------------------|-----------------------|-------------|
| **VOL_LOAD**          | No           | 1.50                            | vol points            | CR-008      |
| **SVC_FEE**           | Yes          | Z6 0.90, H7 1.10, K7 1.30       | cents/lb              | CR-015      |
| **BALE_CAP**          | Yes          | Z6 45,000, H7 25,000, K7 10,000 | bales                 | FR-018      |
| **MIN_BALES**         | No           | 100                             | bales                 | FR-018      |
| **STOP_DAYS**         | No           | 21                              | calendar days         | FR-016      |
| **LOAN_RATE**         | No           | 55.00                           | cents/lb              | FR-019      |
| **STRIKE_STEP1 to 4** | No           | 0, 2, 4, 6                      | cents/lb              | CR-005      |
| **PREM_ROUND**        | No           | 0.01                            | cents/lb, always up   | CR-014      |
| **FLOOR_ROUND**       | No           | 0.05                            | cents/lb, always down | CR-016      |

**If a setting has no live row:** for SVC_FEE or BALE_CAP, that month is NQ. For any other, no draft is built. Both send E-06 (A-06).

##### 5.7 ICE_CALENDAR (GCS)

CLOSED_DATE (date) lists weekdays the cotton market is closed. A trading day is a Monday to Friday that is not in the table. It drives FR-001, FR-002 and the business-day count in FR-006. The extract runs to July 5, 2027. Later dates must be loaded before then, or the job will run on a holiday.

#### 6. Functional requirements

Priority: M must, S should. “Shall” is binding. Sources: “Notes 5” is section 5 of the July 14 session notes; GCS is the July 16 table extract; “A-” and “Q-” items are in section 12; “Author” marks a point added here that was not raised in the session.

##### 6.1 Morning run and files

| **ID**     | **Requirement**                                                                                                                                                                                                                                                                                                              | **Priority** | **Source**               |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|--------------------------|
| **FR-001** | The job shall start at 5:30 am Central on every trading day and on no other day.                                                                                                                                                                                                                                             | M            | Notes 8                  |
| **FR-002** | The settlement date shall be the latest trading day before the sheet date.                                                                                                                                                                                                                                                   | M            | Notes 2                  |
| **FR-003** | The job shall price only from CTSETL_yyyymmdd_F.csv for the settlement date. It shall never use a preliminary (\_P) file or a file for an earlier trade date.                                                                                                                                                                | M            | Notes 2, 9               |
| **FR-004** | The job shall run checks S1 to S8 (section 5.2) before it prices anything. If any check fails it shall reject the whole file.                                                                                                                                                                                                | M            | Notes 9; vendor layout 2 |
| **FR-005** | If the settlement file is missing or rejected, the job shall try again every 15 minutes. The first try is 5:30 am, the ninth and last is 7:30 am. If the last try fails, the job shall write nothing to PFC_OFFER and send alert E-02.                                                                                       | M            | Notes 8, 9               |
| **FR-006** | The job shall use TSOFR_yyyymmdd.csv for the settlement date. If that file is missing or fails a check in section 5.3, the job shall use the newest good rate file dated no more than 3 business days before the settlement date and put warning E-03 on the draft. If there is none, the try has failed and FR-005 applies. | M            | Notes 4, 9               |
| **FR-007** | Once a version exists for the day, the job shall look at the two input files every 15 minutes until 1:15 pm. If either has been re-sent, it shall send alert E-08 and change nothing.                                                                                                                                        | M            | Notes 9; A-04            |

##### 6.2 Tables and settings

| **ID**     | **Requirement**                                                                                                                                                                                                | **Priority** | **Source**         |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|--------------------|
| **FR-008** | The crop, option months, regions, fees, caps, strike steps and all other settings shall be read from tables. Adding next year’s crop shall need new rows only, no code change.                                 | M            | Notes 1            |
| **FR-009** | For each setting the job shall use the PFC_PARAM row for the crop with the latest EFF_DATE on or before the sheet date and APPROVED_BY filled. A row for the month is used ahead of a row with OPT_MONTH null. | M            | Notes 6; GCS; A-06 |
| **FR-010** | For each region and month the job shall use the BASIS row with ROW_STATUS A and the latest EFF_DATE on or before the sheet date.                                                                               | M            | Notes 6            |
| **FR-011** | If a region and month has no usable basis row, its cells shall be NQ, alert E-05 shall go out, and the rest of the sheet shall be built.                                                                       | M            | Notes 6            |
| **FR-012** | Committed bales for a month shall be the sum of BALES on PFC_CONTRACT rows for the crop and month, all regions, with CONTRACT_STATUS SIGNED or PENDING. EXPIRED and CANCEL do not count.                       | M            | Notes 7            |
| **FR-013** | A change to PFC_PARAM shall be entered by one person and approved by a different person. The software shall refuse approval by the person who entered it. The row is not live until approved.                  | M            | Notes 6; GCS       |

##### 6.3 Building the draft

| **ID**     | **Requirement**                                                                                                                                                                                                                                       | **Priority** | **Source**                |

… (the rest is in the original file)
