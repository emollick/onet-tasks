# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CT-1\_Reclaimed\_Water\_Calcs.xlsx

[Open the file](output/CT-1_Reclaimed_Water_Calcs.xlsx) · Excel workbook, 67 KB

**Sheet: Summary**

| CT-1 reclaimed water makeup: calculation summary |   |   |   |
|---|---|---|---|
| Project HPWL-2510-038, Jacintoport Compounding, LLC. Supports the recommendation letter. Every number below is a live link. |   |   |   |
| Recommended treatment, in order | Dose or time | Units | Why |
| 1. Aerated biofilter (nitrification) | 30 | min empty bed, at peak day | Takes ammonia from 5 to 0.3 at 15 C. Adds no chloride. |
| 2. Alum | 80 | mg/L dry alum | Takes out phosphate and COD. Adds no chloride. 90 mg/L when effluent ortho-P is above 3.7. |
| with anionic polymer | 0.5 | mg/L product | Settling aid, as tested. |
| 3. Settle, then dual-media filter (3 gpm/ft2) |   |   | Keeps the aluminum phosphate floc out of the tower. |
| 4. Sodium hypochlorite | 4 | mg/L as Cl2, 60 min | Free chlorine 0.5 to 1.0 at the tower; about 5 on the worst winter days. |
| Result | Value | Limit | Tab |
| Chloride in tower, worst winter, mg/L | 695 | 750 | Finished water |
| Orthophosphate in tower, worst winter, mg/L as PO4 | 6.8997 | 10 | Finished water |
| Silica in tower, worst winter, mg/L | 129.5 | 150 | Finished water |
| COD in tower, worst winter, mg/L | 115 | 150 | Finished water |
| Ammonia in makeup, worst winter, before bleach, mg/L as N | 0.4 | 0.5 | Finished water |
| Limits met, all three cases | 15 | of 15 | Finished water |
| Bleach alone on the worst winter day: tower chloride, mg/L | 901.818 | 750 | Ammonia, section E |
| Weeks in 2025 when bleach alone would break a limit | 17 | of 53 samples | Ammonia, section F |
| Cost at average makeup | Base doses | Heavier doses | Tab |
| Chemicals, \$/day | 124.327 | 142.351 | Use and cost, sections B and C |
| Chemicals, \$/month | 3781.62 | 4329.85 | Use and cost, sections B and C |
| Chemicals, \$/1,000 gal | 0.3459 | 0.3961 | Use and cost, sections B and C |
| Colors: blue = typed input, black = formula, green = linked from another tab. Gray tabs are source data copied without change. |   |   |   |

**Sheet: Inputs**

| Inputs and design choices |   |   |   |
|---|---|---|---|
| Blue = typed in from a source document or a design choice. Black = formula. Green = pulled from another tab. Change a blue cell and the whole workbook follows. |   |   |   |
| Tower limits, in the tower at 5.0 cycles | Value | Units | Source / basis |
| Cycles of concentration | 5 | - | Tri-Bay TB-JPC-1204, basis of limits |
| Chloride | 750 | mg/L as Cl | Tri-Bay TB-JPC-1204, Table 1 |
| Sulfate, total | 1200 | mg/L as SO4 | Tri-Bay TB-JPC-1204, Table 1 |
| Sulfate reserved for acid feed | 300 | mg/L as SO4 | Tri-Bay TB-JPC-1204, Table 1. Leaves 900 mg/L for what comes in with the makeup |
| Calcium hardness | 900 | mg/L as CaCO3 | Tri-Bay TB-JPC-1204, Table 1 |
| Silica | 150 | mg/L as SiO2 | Tri-Bay TB-JPC-1204, Table 1 |
| Orthophosphate | 10 | mg/L as PO4 | Tri-Bay TB-JPC-1204, Table 1. NOTE: as PO4. Bench and district data are as P |
| Aluminum, dissolved | 1 | mg/L as Al | Tri-Bay TB-JPC-1204, Table 1 |
| Iron, total | 2 | mg/L as Fe | Tri-Bay TB-JPC-1204, Table 1 |
| Manganese, total | 0.5 | mg/L as Mn | Tri-Bay TB-JPC-1204, Table 1 |
| COD | 150 | mg/L | Tri-Bay TB-JPC-1204, Table 1 |
| Conductivity | 6500 | uS/cm | Tri-Bay TB-JPC-1204, Table 1 |
| Makeup limits, at the tower | Value | Units | Source / basis |
| Ammonia nitrogen, max any day | 0.5 | mg/L as N | Tri-Bay TB-JPC-1204, Table 2 |
| Turbidity, max | 2 | NTU | Tri-Bay TB-JPC-1204, Table 2 |
| pH, low | 6 | s.u. | Tri-Bay TB-JPC-1204, Table 2 |
| pH, high | 8.5 | s.u. | Tri-Bay TB-JPC-1204, Table 2 |
| Free chlorine, low | 0.5 | mg/L | Tri-Bay TB-JPC-1204, Table 2 |
| Free chlorine, high | 1 | mg/L | Tri-Bay TB-JPC-1204, Table 2 |
| E. coli, under | 20 | MPN/100 mL | Tri-Bay TB-JPC-1204, Table 2 |
| Recommended doses and contact times | Value | Units | Source / basis |
| Alum, base dose | 80 | mg/L dry alum | JT-4 jar 3. Lowest dose with working margin on phosphate (see Phosphate tab) |
| Alum, high-phosphate dose | 90 | mg/L dry alum | JT-4 jar 4. Use when effluent ortho-P is above the trigger below |
| Trigger for the high dose, effluent ortho-P | 3.7 | mg/L as P | Phosphate tab, section B. 80 mg/L holds the limit to about 3.8 |
| Anionic polymer | 0.5 | mg/L product | JT-4, all jars |
| Sodium hypochlorite, base dose | 4 | mg/L as Cl2 | Chlorine demand test: 0.7 mg/L free after 60 min with ammonia at 0.3 |
| Sodium hypochlorite, worst winter day | 5 | mg/L as Cl2 | Base dose plus the chlorine for an extra 0.1 mg/L ammonia at 9.1:1, rounded up (Ammonia tab, section B) |
| Biofilter empty bed contact time | 30 | min | Column test at 15 C. 20 min fails, 30 min passes |
| Chlorine contact time | 60 | min | Chlorine demand test |
| Design water | Value | Units | Source / basis |
| Ammonia, worst 2025 day | 5.1 | mg/L as N | District weekly data, 1/22/25, hard freeze |
| Ortho-P in the JT-4 water | 3.6 | mg/L as P | JT-4 header note. Equals the winter composite maximum (12/09) |
| Ortho-P, highest composite | 3.9 | mg/L as P | 11/04/25 composite |
| PO4 per P | 3.0665 | mg/mg | Molecular weights |
| Gallons per day per gpm | 1440 | - | Conversion |
| lb per million gal per mg/L | 8.34 | - | Conversion |
| Days per month | 30.4167 | days | Average month |
| Chemical prices and strengths | Value | Units | Source / basis |
| Liquid alum, price | 2.15 | \$/gal | Gulf Crescent 26-0107-J, item 1, freight in, held to 3/31/26, taxes extra |
| Liquid alum, strength | 0.485 | fraction dry alum | Gulf Crescent 26-0107-J, item 1 |
| Liquid alum, weight | 11.1 | lb/gal | Gulf Crescent 26-0107-J, item 1 |
| Ferric chloride, price | 3.35 | \$/gal | Gulf Crescent 26-0107-J, item 2 |
| Ferric chloride, strength | 0.4 | fraction FeCl3 | Gulf Crescent 26-0107-J, item 2 |
| Ferric chloride, weight | 11.8 | lb/gal | Gulf Crescent 26-0107-J, item 2 |
| PACl, price | 4.85 | \$/gal | Gulf Crescent 26-0107-J, item 3. Dosed and sold as product |
| PACl, weight | 10.3 | lb/gal | Gulf Crescent 26-0107-J, item 3 |
| Sodium hypochlorite, price | 2.1 | \$/gal | Gulf Crescent 26-0107-J, item 4 |
| Sodium hypochlorite, available chlorine | 1.04 | lb Cl2/gal | Gulf Crescent 26-0107-J, item 4, strength at loading |
| Anionic polymer GC-934, price | 2.9 | \$/lb | Gulf Crescent 26-0107-J, item 6, 55-gal drum |
| Anionic polymer GC-934, weight | 8.7 | lb/gal | Gulf Crescent 26-0107-J, item 6 |
| Minimum mini-bulk drop | 400 | gal | Gulf Crescent 26-0107-J, notes |

**Sheet: Finished water**

| Finished water against the Tri-Bay limits |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Three cases. Table 1 limits apply in the tower (makeup x 5). Table 2 limits apply to the makeup itself. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Units | Limit | Untreated, worst, makeup | Untreated, worst, in tower | Typical, makeup | Typical, in tower | Worst winter, makeup | Worst winter, in tower | High phosphate, makeup | High phosphate, in tower | Room left, worst winter | All three pass? | Where the numbers come from |
| Chloride | mg/L as Cl | 750 | 134 | 670 | 126.875 | 634.375 | 139 | 695 | 126.875 | 634.375 | 0.0733 | OK | Effluent + chloride from the bleach (1 mg/L per mg/L Cl2, BP-2). Alum and polymer add none (JT-4). |
| Sulfate, incl. 300 for acid | mg/L as SO4 | 1200 | 63 | 615 | 98.75 | 793.75 | 103 | 815 | 103.75 | 818.75 | 0.3208 | OK | Effluent + 0.5 mg/L SO4 per mg/L alum (JT-4 slope). Tower figure includes 300 mg/L for acid. |
| Calcium hardness | mg/L as CaCO3 | 900 | 118 | 590 | 111 | 555 | 118 | 590 | 111 | 555 | 0.3444 | OK | Effluent value. No removal claimed. |
| Silica | mg/L as SiO2 | 150 | 25.9 | 129.5 | 24.25 | 121.25 | 25.9 | 129.5 | 24.25 | 121.25 | 0.1367 | OK | Effluent value. No removal claimed. |
| Orthophosphate | mg/L as PO4 | 10 | 11.9594 | 59.7971 | 1.3799 | 6.8997 | 1.3799 | 6.8997 | 1.8092 | 9.0462 | 0.31 | OK | JT-4 jar 3, higher duplicate. High-phosphate case: 3.9 mg/L as P with 90 mg/L alum. |
| Aluminum, dissolved | mg/L as Al | 1 | 0.05 | 0.25 | 0.08 | 0.4 | 0.08 | 0.4 | 0.09 | 0.45 | 0.6 | OK | JT-4. Untreated was under 0.05 in all composites; 0.05 shown. |
| Iron, total | mg/L as Fe | 2 | 0.18 | 0.9 | 0.1388 | 0.6937 | 0.18 | 0.9 | 0.1388 | 0.6937 | 0.55 | OK | Effluent value. Not measured after treatment; no removal claimed. |
| Manganese, total | mg/L as Mn | 0.5 | 0.04 | 0.2 | 0.035 | 0.175 | 0.04 | 0.2 | 0.035 | 0.175 | 0.6 | OK | Effluent value. Not measured after treatment; no removal claimed. |
| COD | mg/L | 150 | 38 | 190 | 23 | 115 | 23 | 115 | 23 | 115 | 0.2333 | OK | JT-4, filtered. That water came from the highest-COD composite (38). |
| Conductivity, estimated | uS/cm | 6500 | 992 | 5181.74 | 988.452 | 5164 | 1039.39 | 5418.7 | 992.148 | 5182.48 | 0.1664 | OK | Estimated, not measured after treatment. Tower figure adds the acid allowance. See K33 to K35. |
| Makeup limits, at the tower | Units | Limit | Untreated, worst |   | Typical |   | Worst winter |   | High phosphate |   |   | All three pass? | Where the numbers come from |
| Ammonia, before bleach | mg/L as N | 0.5 | 5.1 |   | 0.1 |   | 0.4 |   | 0.1 |   |   | OK | Typical: 22 C column at 30 min. Worst winter: 15 C column at 30 min, fed 5.1. Bleach then takes it under 0.1 (chlorine demand test). |
| Turbidity | NTU | 2 | 4.8 |   | 0.24 |   | 0.24 |   | 0.21 |   |   | OK | JT-4 jar 3 duplicate, bench dual-media filter (0.22 and 0.24) |
| pH | s.u. | 6.0 to 8.5 | 7.1 |   | 6.45 |   | 6.45 |   | 6.38 |   |   | OK | JT-4, before bleach. Bleach nudges it up slightly. Untreated range 7.1 to 7.4. |
| Free chlorine | mg/L | 0.5 to 1.0 | 0 |   | 0.7 |   | 0.7 |   | 0.7 |   |   | OK | Set point. 4 mg/L gave 0.7 after 60 min. Trim the feed on a free chlorine analyzer. |
| E. coli | MPN/100 mL | 20 | 92 |   | 1 |   | 1 |   | 1 |   |   | OK | Under 1 after 60 min at every bleach dose tested. Feed was 12 MPN. Highest 2025 effluent was 92. |
| Alkalinity (no limit, shown because it decides whether caustic is needed) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Units |   | Worst winter |   |   |   |   |   |   |   |   |   |   |
| Effluent, 12/09 composite | mg/L CaCO3 |   | 132 |   |   |   |   |   |   |   |   |   |   |
| Used by the biofilter (7.14 x ammonia removed) | mg/L CaCO3 |   | 33.558 |   |   |   |   |   |   |   |   |   |   |
| Used by alum (0.5 per mg/L) | mg/L CaCO3 |   | 40 |   |   |   |   |   |   |   |   |   |   |
| Left | mg/L CaCO3 |   | 58.442 |   |   |   |   |   |   |   |   |   |   |
| JT-4 jar 3 measured 60 mg/L left at pH 6.45. Inside the 6.0 to 8.5 limit, so no sodium hydroxide is needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Factors used above |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sulfate per mg/L alum, mg/mg |   |   |   |   |   |   |   |   |   | 0.5 | JT-4 slope, jars 1 to 5. Theory is 0.485. |   |   |
| Conductivity change from 80 mg/L alum, uS/cm |   |   |   |   |   |   |   |   |   | 29.5649 | Sulfate replaces bicarbonate, limiting ionic conductances 80 and 44.5 uS/cm per meq/L |   |   |
| Conductivity per mg/L bleach as Cl2, uS/cm |   |   |   |   |   |   |   |   |   | 3.5656 | Sodium chloride, 126.4 uS/cm per meq/L |   |   |
| Conductivity from acid in the tower, uS/cm |   |   |   |   |   |   |   |   |   | 221.736 | 300 mg/L sulfate replacing bicarbonate |   |   |
| How much worse can the effluent get? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest effluent chloride that still works, mg/L |   |   |   |   |   |   |   |   |   | 145 | Highest seen so far: 134, in the last composite we have. No data before October 28, 2025. |   |   |
| Highest effluent silica that still works, mg/L |   |   |   |   |   |   |   |   |   | 30 | Highest seen so far: 25.9 |   |   |

**Sheet: Phosphate**

| Phosphate: how the alum dose was picked |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Limit is written as PO4. Lab numbers are as P. 1 mg/L as P = 3.07 mg/L as PO4. |   |   |   |   |   |   |   |
| A. The limit, carried back to the makeup |   |   |   |   |   |   |   |
| Limit in tower | 10 | mg/L as PO4 |   |   |   |   |   |
| Limit in makeup at 5 cycles | 2 | mg/L as PO4 |   |   |   |   |   |
| Same limit in lab units | 0.6522 | mg/L as P |   |   |   |   |   |
| B. JT-4 confirmation jars (nitrified water, 15 C, with polymer). These set the dose. |   |   |   |   |   |   |   |
| Jar | Alum, mg/L dry | Ortho-P left, mg/L as P (higher of duplicates) | Makeup, mg/L as PO4 | Tower at 5 cycles, mg/L as PO4 | Check against limit | Room left | Highest effluent ortho-P this dose can hold, mg/L as P |
| 1 | 60 | 0.94 | 2.8825 | 14.4126 | FAIL | -0.4413 | 3.3122 |
| 2 | 70 | 0.65 | 1.9932 | 9.9662 | OK | 0.0034 | 3.6022 |
| 3 | 80 | 0.45 | 1.3799 | 6.8997 | OK | 0.31 | 3.8022 |
| 4 | 90 | 0.29 | 0.8893 | 4.4464 | OK | 0.5554 | 3.9622 |
| 5 | 100 | 0.19 | 0.5826 | 2.9132 | OK | 0.7087 | 4.0622 |
| 70 mg/L lands on the limit with nothing left for error. 80 is the first dose with real margin. Jar 3 uses the duplicate result (0.45), which is the higher of the two. |   |   |   |   |   |   |   |
| Column H assumes each dose removes a fixed amount of phosphorus, so extra P in the effluent stays in the water. That is the cautious reading of the jars. |   |   |   |   |   |   |   |
| C. JT-1 screening jars (untreated 12/02 water, 20 C, no polymer). Not used to set the dose. |   |   |   |   |   |   |   |
| Jar | Alum, mg/L dry | Ortho-P left, mg/L as P | Makeup, mg/L as PO4 | Tower at 5 cycles, mg/L as PO4 | Check against limit |   |   |
| 1 | 0 | 3.2 | 9.8129 | 49.0643 | FAIL |   |   |
| 2 | 20 | 2.44 | 7.4823 | 37.4115 | FAIL |   |   |
| 3 | 40 | 1.35 | 4.1398 | 20.699 | FAIL |   |   |
| 4 | 60 | 0.64 | 1.9626 | 9.8129 | OK |   |   |
| 5 | 80 | 0.26 | 0.7973 | 3.9865 | OK |   |   |
| 6 | 100 | 0.1 | 0.3067 | 1.5333 | OK |   |   |
| 60 mg/L looks good enough here, but the same dose fails in JT-4, where the water had more phosphorus (3.6 against 3.2) and had been through the biofilter. |   |   |   |   |   |   |   |
| Ortho-P share of total P, average of 8 composites | ratio | 0.8822 |   |   |   |   |   |
| Highest share in any one composite | ratio | 0.8974 |   |   |   |   |   |
| D. High-phosphate water |   |   |   |   |   |   |   |
| Case | Effluent ortho-P, mg/L as P | Alum, mg/L dry | Ortho-P left, mg/L as P | Tower at 5 cycles, mg/L as PO4 | Check |   |   |
| Highest 2025 weekly total P, average ortho share | 3.7051 | 80 | 0.5551 | 8.511 | OK |   |   |
| Highest 2025 weekly total P, highest ortho share | 3.7692 | 80 | 0.6192 | 9.4944 | OK |   |   |
| Highest composite (11/04/25), base dose | 3.9 | 80 | 0.75 | 11.4994 | FAIL |   |   |
| Highest composite (11/04/25), high dose | 3.9 | 90 | 0.59 | 9.0462 | OK |   |   |
| 80 mg/L covers every weekly 2025 sample. It would not cover the 11/04/25 composite, which is why the dose steps to 90 when effluent ortho-P goes above 3.7. |   |   |   |   |   |   |   |

**Sheet: Coagulants**

| Alum, ferric chloride and PACl compared |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same test water (12/02 composite, ortho-P 3.2). Tower chloride is worked out for worst winter water: 134 mg/L + what the coagulant adds + what the final bleach adds. |   |   |   |   |   |   |   |   |   |   |
| Coagulant | Dose, mg/L (as tested) | Ortho-P left, mg/L as P | Tower PO4 at 5 cycles, mg/L | Chloride added, mg/L | Tower chloride, worst winter, mg/L | Phosphate check | Chloride check | Both? | \$/1,000 gal | \$/day at avg makeup |
| Alum | 20 | 2.44 | 37.4115 | 0 | 695 | FAIL | OK | FAIL | 0.0666 | 23.9425 |
| Alum | 40 | 1.35 | 20.699 | 0 | 695 | FAIL | OK | FAIL | 0.1332 | 47.885 |
| Alum | 60 | 0.64 | 9.8129 | 0 | 695 | OK | OK | OK | 0.1998 | 71.8275 |
| Alum | 80 | 0.26 | 3.9865 | 0 | 695 | OK | OK | OK | 0.2665 | 95.77 |
| Alum | 100 | 0.1 | 1.5333 | 0 | 695 | OK | OK | OK | 0.3331 | 119.713 |
| Ferric chloride | 20 | 1.52 | 23.3055 | 13 | 760 | FAIL | FAIL | FAIL | 0.1184 | 42.5499 |
| Ferric chloride | 30 | 0.78 | 11.9594 | 19 | 790 | FAIL | FAIL | FAIL | 0.1776 | 63.8248 |
| Ferric chloride | 40 | 0.35 | 5.3664 | 26 | 825 | OK | FAIL | FAIL | 0.2368 | 85.0998 |
| Ferric chloride | 50 | 0.15 | 2.2999 | 32 | 855 | OK | FAIL | FAIL | 0.296 | 106.375 |
| Ferric chloride | 60 | 0.06 | 0.92 | 40 | 895 | OK | FAIL | FAIL | 0.3552 | 127.65 |
| PACl | 60 | 2.12 | 32.5051 | 4 | 715 | FAIL | OK | FAIL | 0.2356 | 84.6879 |
| PACl | 80 | 1.61 | 24.6855 | 5 | 720 | FAIL | OK | FAIL | 0.3142 | 112.917 |
| PACl | 100 | 1.21 | 18.5524 | 6 | 725 | FAIL | OK | FAIL | 0.3927 | 141.147 |
| PACl | 120 | 0.87 | 13.3393 | 8 | 735 | FAIL | OK | FAIL | 0.4713 | 169.376 |
| PACl | 140 | 0.61 | 9.3529 | 9 | 740 | OK | OK | OK | 0.5498 | 197.605 |
| Ferric works on phosphate and costs about the same as alum, but every ferric dose that meets the phosphate limit breaks the chloride limit on winter water. |   |   |   |   |   |   |   |   |   |   |
| In mild weather, with effluent chloride near 117, ferric would pass. It fails when we need it, in winter. |   |   |   |   |   |   |   |   |   |   |
| PACl passes on this page at 140 mg/L, the top of the tested range, and only just, at about twice the cost of alum. This water had ortho-P of 3.2. At the 3.6 in the December 9 water it would need more than 140, which adds cost and chloride. |   |   |   |   |   |   |   |   |   |   |
| The recommended alum dose comes from JT-4 (Phosphate tab), not from this screening table. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Ammonia**

| Ammonia: biofilter contact time, and why bleach does not work in winter |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Limit is 0.5 mg/L as N in the makeup, any day. Not multiplied by cycles. |   |   |   |   |   |   |   |
| A. Nitrification columns, 5.0 mg/L ammonia feed |   |   |   |   |   |   |   |
| Column temperature and contact time | Temp, C | EBCT, min | Ammonia out, mg/L as N | Removal, % | Check against 0.5 |   |   |
| Column at 22 C, 45 min | 22 | 45 | 0.1 | 0.98 | OK |   |   |
| Column at 22 C, 30 min | 22 | 30 | 0.1 | 0.98 | OK |   |   |
| Column at 22 C, 20 min | 22 | 20 | 0.4 | 0.92 | OK |   |   |
| Column at 22 C, 10 min | 22 | 10 | 1.9 | 0.62 | FAIL |   |   |
| Column at 15 C, 45 min | 15 | 45 | 0.2 | 0.96 | OK |   |   |
| Column at 15 C, 30 min | 15 | 30 | 0.3 | 0.94 | OK |   |   |
| Column at 15 C, 20 min | 15 | 20 | 1.3 | 0.74 | FAIL |   |   |
| Column at 15 C, 10 min | 15 | 10 | 3 | 0.4 | FAIL |   |   |
| B. Worst winter day through a 30 min bed |   |   |   |   |   |   |   |
| Worst 2025 ammonia (1/22/25, 15.1 C) | 5.1 | mg/L as N |   |   |   |   |   |
| Ammonia leaving the bed. Cautious: all of the extra over 5.0 passes through | 0.4 | mg/L as N |   |   |   |   |   |
| Bleach needed for that ammonia: base dose + 9.1 x extra ammonia | 4.9091 | mg/L as Cl2 |   |   |   |   |   |
| Bleach dose used for the worst day | 5 | mg/L as Cl2 |   |   |   |   |   |
| C. Bed volume and what 30 min means at other flows |   |   |   |   |   |   |   |
| Highest peak-day makeup, 2025 | 292 | gpm |   |   |   |   |   |
| Bed volume for 30 min at that flow, empty bed | 8760 | gal |   |   |   |   |   |
| Same, cubic feet | 1171.12 | ft3 |   |   |   |   |   |
| Highest winter peak day (Dec to Mar) | 268 | gpm |   |   |   |   |   |
| Contact time on that winter day | 32.6866 | min |   |   |   |   |   |
| Chlorine contact volume, 60 min at highest peak day | 17520 | gal |   |   |   |   |   |
| D. Breakpoint test BP-2, 12/09/25 composite, 4.4 mg/L ammonia. Can bleach do the whole job? |   |   |   |   |   |   |   |
| Chloride basis: measured where run, otherwise 131 + dose | Bleach dose, mg/L as Cl2 | Ammonia left, mg/L as N | Chloride in makeup, mg/L | Tower chloride at 5 cycles, mg/L | Ammonia check | Chloride check | Both? |
| Chloride measured | 0 | 4.4 | 131 | 655 | FAIL | OK | FAIL |
| Chloride estimated | 5 | 4.4 | 136 | 680 | FAIL | OK | FAIL |
| Chloride estimated | 10 | 4.3 | 141 | 705 | FAIL | OK | FAIL |
| Chloride estimated | 15 | 4.3 | 146 | 730 | FAIL | OK | FAIL |
| Chloride estimated | 20 | 4.1 | 151 | 755 | FAIL | FAIL | FAIL |
| Chloride estimated | 25 | 3.4 | 156 | 780 | FAIL | FAIL | FAIL |
| Chloride estimated | 30 | 2.2 | 161 | 805 | FAIL | FAIL | FAIL |
| Chloride measured | 35 | 1.1 | 166 | 830 | FAIL | FAIL | FAIL |
| Chloride measured | 40 | 0.2 | 171 | 855 | OK | FAIL | FAIL |
| Chloride measured | 45 | &lt;0.1 | 176 | 880 | OK | FAIL | FAIL |
| Chloride measured | 50 | &lt;0.1 | 180 | 900 | OK | FAIL | FAIL |
| No dose passes both limits. Where ammonia is fixed, chloride is over. Where chloride is fine, almost all the ammonia is still there. |   |   |   |   |   |   |   |
| E. Bleach alone on the worst winter day |   |   |   |   |   |   |   |
| Chlorine per unit ammonia at breakpoint (BP-1: 10/1.1, BP-2: 40/4.4) | 9.0909 | mg Cl2 / mg N |   |   |   |   |   |
| Bleach dose on 5.1 mg/L ammonia | 46.3636 | mg/L as Cl2 |   |   |   |   |   |
| Highest chloride composite (12/16/25) | 134 | mg/L |   |   |   |   |   |
| Chloride added per mg/L of Cl2 (BP-2, 40 mg/L jar) | 1 | mg/mg |   |   |   |   |   |
| Chloride in makeup | 180.364 | mg/L |   |   |   |   |   |
| Chloride in tower at 5 cycles | 901.818 | mg/L |   |   |   |   |   |
| Cycles the tower would have to drop to | 4.1583 | - |   |   |   |   |   |
| January evaporation and drift | 275023 | gal/day |   |   |   |   |   |
| Blowdown at those cycles, January | 87080.2 | gal/day |   |   |   |   |   |
| Blowdown permit, monthly average | 75000 | gal/day |   |   |   |   |   |
| Bleach used that day at January average makeup | 127.516 | gal/day |   |   |   |   |   |
| Cost of that bleach | 267.783 | \$/day |   |   |   |   |   |
| F. When would bleach alone work? |   |   |   |   |   |   |   |
| Room for added chloride in winter water (limit / 5, less 134) | 16 | mg/L |   |   |   |   |   |
| Most ammonia that much bleach can remove | 1.76 | mg/L as N |   |   |   |   |   |
| 2025 weekly samples above that | 17 | of 53 |   |   |   |   |   |
| Same bleach allowance used on the BP-2 water (chloride 131) | 19 | mg/L as Cl2 |   |   |   |   |   |
| At 20 mg/L of bleach BP-2 still had 4.1 of its 4.4 mg/L ammonia. A partial dose does not give partial removal; most of it has to go in before ammonia drops. |   |   |   |   |   |   |   |
| G. Shorter bed (20 min) with bleach finishing the job |   |   |   |   |   |   |   |
| Ammonia leaving a 20 min bed at 15 C | 1.3 | mg/L as N |   |   |   |   |   |
| Bleach: base dose + 9.1 x extra ammonia | 13.0909 | mg/L as Cl2 |   |   |   |   |   |

… (2 more rows in the original file)

**Sheet: Use and cost**

| Chemical use and cost |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Gulf Crescent 26-0107-J prices, freight in, taxes out. Chemicals only: no power, labor, sludge disposal or equipment. |   |   |   |   |   |   |   |
| A. Flow |   |   |   |   |   |   |   |
| Average makeup, 2025 | 249.596 | gpm |   |   |   |   |   |
| Average makeup, 2025 | 359418 | gal/day |   |   |   |   |   |
| Highest peak day, 2025 | 292 | gpm |   |   |   |   |   |
| B. Average makeup, base doses |   |   |   |   |   |   |   |
| Chemical | Dose, mg/L | Active, lb/day | Product, gal/day | Unit price | \$/day | \$/month | \$/1,000 gal |
| Liquid alum (dose as dry alum) | 80 | 239.804 | 44.5442 | 2.15 | 95.77 | 2913 | 0.2665 |
| Anionic polymer GC-934 (dose as product) | 0.5 | 1.4988 | 0.1723 | 2.9 | 4.3464 | 132.204 | 0.0121 |
| Sodium hypochlorite (dose as Cl2) | 4 | 11.9902 | 11.529 | 2.1 | 24.2109 | 736.416 | 0.0674 |
| Total |   |   |   |   | 124.327 | 3781.62 | 0.3459 |
| C. Average makeup, heavier doses (high-phosphate water and cold-weather bleach together) |   |   |   |   |   |   |   |
| Chemical | Dose, mg/L | Active, lb/day | Product, gal/day | Unit price | \$/day | \$/month | \$/1,000 gal |
| Liquid alum (dose as dry alum) | 90 | 269.779 | 50.1122 | 2.15 | 107.741 | 3277.13 | 0.2998 |
| Anionic polymer GC-934 (dose as product) | 0.5 | 1.4988 | 0.1723 | 2.9 | 4.3464 | 132.204 | 0.0121 |
| Sodium hypochlorite (dose as Cl2) | 5 | 14.9877 | 14.4113 | 2.1 | 30.2637 | 920.52 | 0.0842 |
| Total |   |   |   |   | 142.351 | 4329.85 | 0.3961 |
| D. Month by month at 2025 makeup, base doses |   |   |   |   |   |   |   |
| Month | Makeup, gal | Alum, gal | Polymer, lb | Hypochlorite, gal | Cost |   |   |
| 2025-01-01 | 10632000 | 1317.67 | 44.3354 | 341.042 | 3677.75 |   |   |
| 2025-02-01 | 9675400 | 1199.11 | 40.3464 | 310.357 | 3346.85 |   |   |
| 2025-03-01 | 10983700 | 1361.26 | 45.802 | 352.323 | 3799.41 |   |   |
| 2025-04-01 | 10795400 | 1337.92 | 45.0168 | 346.283 | 3734.27 |   |   |
| 2025-05-01 | 11345100 | 1406.05 | 47.3091 | 363.916 | 3924.42 |   |   |
| 2025-06-01 | 11108900 | 1376.77 | 46.3241 | 356.339 | 3842.71 |   |   |
| 2025-07-01 | 11520900 | 1427.83 | 48.0422 | 369.555 | 3985.23 |   |   |
| 2025-08-01 | 11557200 | 1432.33 | 48.1935 | 370.719 | 3997.79 |   |   |
| 2025-09-01 | 11065900 | 1371.44 | 46.1448 | 354.96 | 3827.84 |   |   |
| 2025-10-01 | 11208800 | 1389.15 | 46.7407 | 359.544 | 3877.27 |   |   |
| 2025-11-01 | 10633700 | 1317.88 | 44.3425 | 341.096 | 3678.34 |   |   |
| 2025-12-01 | 10660500 | 1321.2 | 44.4543 | 341.956 | 3687.61 |   |   |
| Year | 131187500 | 16258.6 | 547.052 | 4208.09 | 45379.5 |   |   |
| E. Storage and feed checks |   |   |   |   |   |   |   |
| Item | Value | Units |   |   |   |   |   |
| Alum: days in one 400 gal drop | 8.9798 | days |   |   |   |   |   |
| Hypochlorite: days in one 400 gal drop | 34.6951 | days |   |   |   |   |   |
| Polymer: days in one 55 gal drum | 319.261 | days |   |   |   |   |   |
| Alum feed, 100 mg/L at peak day | 65.1398 | gal/day |   |   |   |   |   |
| Solids made ahead of the settler, JT-4 jar 3 | 104.914 | lb/day dry |   |   |   |   |   |
| Peak day as share of lowest 2025 district flow | 0.3285 | of 1.28 MGD |   |   |   |   |   |
| Hypochlorite: one drop lasts about five weeks, longer than the two to three weeks the supplier advises in warm weather. Share the tower's bleach tank, or buy smaller lots in summer. |   |   |   |   |   |   |   |
| Doses are applied to the makeup volume. Water lost to filter washing would add to alum and polymer use in proportion (5% washwater = 5% more). |   |   |   |   |   |   |   |

**Sheet: Effluent 2025**

| District effluent, 2025 weekly, with checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to J are the district file as received. K to O are calculated. Ortho-P is estimated from total P because the district does not report ortho-P. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample date | Flow, MGD | Temp, C | pH | CBOD5 | TSS | NH3-N, mg/L | Total P, mg/L | E. coli, MPN | Remarks | Ammonia over 0.5? | Est. ortho-P, mg/L as P | Est. tower PO4 at 80 alum | Phosphate check | Bleach alone to remove NH3, mg/L Cl2 |
| 2025-01-02 | 1.31 | 17.2 | 7.2 | 5 | 9 | 4.1 | 3.3 | 3 | holiday, sampled Thursday | 1 | 2.9111 | 6.8997 | OK | 37.2727 |
| 2025-01-08 | 1.38 | 16.6 | 7.2 | 5 | 7 | 4.6 | 3.4 | 10 |   | 1 | 2.9994 | 6.8997 | OK | 41.8182 |
| 2025-01-15 | 1.3 | 15.6 | 7.1 | 5 | 10 | 4.9 | 3.6 | 31 |   | 1 | 3.1758 | 6.8997 | OK | 44.5455 |
| 2025-01-22 | 1.49 | 15.1 | 7.2 | 5 | 8 | 5.1 | 3.8 | 26 | hard freeze 1/21 | 1 | 3.3522 | 6.8997 | OK | 46.3636 |
| 2025-01-29 | 1.32 | 16.1 | 7.4 | 5 | 7 | 4.7 | 3.5 | 12 |   | 1 | 3.0876 | 6.8997 | OK | 42.7273 |
| 2025-02-05 | 1.48 | 17.1 | 7.2 | 5 | 8 | 4.1 | 3.2 | 43 |   | 1 | 2.8229 | 6.8997 | OK | 37.2727 |
| 2025-02-12 | 1.37 | 17.9 | 7.2 | 5 | 7 | 3.6 | 3.8 | 11 |   | 1 | 3.3522 | 6.8997 | OK | 32.7273 |
| 2025-02-19 | 1.34 | 18.4 | 7.4 | 5 | 8 | 3.4 | 3.4 | 22 |   | 1 | 2.9994 | 6.8997 | OK | 30.9091 |
| 2025-02-26 | 1.35 | 18.6 | 7.3 | 4 | 7 | 3.2 | 3.3 | 14 |   | 1 | 2.9111 | 6.8997 | OK | 29.0909 |
| 2025-03-05 | 1.34 | 19.3 | 7.3 | 4 | 8 | 2.9 | 3.3 | 4 |   | 1 | 2.9111 | 6.8997 | OK | 26.3636 |
| 2025-03-12 | 1.33 | 20 | 7.4 | 4 | 5 | 2.5 | 3.4 | 17 |   | 1 | 2.9994 | 6.8997 | OK | 22.7273 |
| 2025-03-19 | 1.37 | 20.4 | 7.2 | 3 | 7 | 2.1 | 3.9 | 11 |   | 1 | 3.4404 | 6.8997 | OK | 19.0909 |
| 2025-03-26 | 1.28 | 21.3 | 7.2 | 2 | 7 | 1.4 | 4 | 3 |   | 1 | 3.5287 | 6.8997 | OK | 12.7273 |
| 2025-04-02 | 1.35 | 22 | 7.2 | 2 | 6 | 0.9 | 3.9 | 5 |   | 1 | 3.4404 | 6.8997 | OK | 8.1818 |
| 2025-04-09 | 1.4 | 22.8 | 7.3 | 3 | 5 | 0.5 | 3.8 | 16 |   | 0 | 3.3522 | 6.8997 | OK | 4.5455 |
| 2025-04-16 | 1.5 | 23.4 | 7.1 | 3 | 7 | 0.4 | 3.7 | 16 |   | 0 | 3.264 | 6.8997 | OK | 3.6364 |
| 2025-04-23 | 1.48 | 23.9 | 7.3 | 3 | 7 | 0.7 | 3.7 | 19 |   | 1 | 3.264 | 6.8997 | OK | 6.3636 |
| 2025-04-30 | 1.28 | 24.5 | 7.3 | 3 | 5 | 0.3 | 3.6 | 21 |   | 0 | 3.1758 | 6.8997 | OK | 2.7273 |
| 2025-05-07 | 1.4 | 25.5 | 7.1 | 2 | 5 | 0.6 | 4.1 | 10 |   | 1 | 3.6169 | 7.1585 | OK | 5.4545 |
| 2025-05-14 | 1.45 | 26 | 7.1 | 3 | 5 | 0.4 | 3.6 | 28 |   | 0 | 3.1758 | 6.8997 | OK | 3.6364 |
| 2025-05-21 | 1.32 | 26.5 | 7.2 | 3 | 6 | 0.6 | 4.1 | 15 |   | 1 | 3.6169 | 7.1585 | OK | 5.4545 |
| 2025-05-28 | 2.21 | 27 | 7.1 | 3 | 6 | 0.4 | 2.7 | 52 | heavy rain | 0 | 2.3818 | 6.8997 | OK | 3.6364 |
| 2025-06-04 | 1.43 | 27.6 | 7.1 | 2 | 4 | 0.6 | 4 | 3 |   | 1 | 3.5287 | 6.8997 | OK | 5.4545 |
| 2025-06-11 | 1.37 | 28.1 | 7.4 | 3 | 5 | 0.3 | 4 | 22 |   | 0 | 3.5287 | 6.8997 | OK | 2.7273 |
| 2025-06-18 | 1.36 | 28.7 | 7.4 | 3 | 6 | 0.6 | 4 | 92 |   | 1 | 3.5287 | 6.8997 | OK | 5.4545 |
| 2025-06-25 | 1.46 | 28.9 | 7.3 | 2 | 4 | 0.3 | 4.2 | 13 |   | 0 | 3.7051 | 8.511 | OK | 2.7273 |
| 2025-07-02 | 1.44 | 29.1 | 7.2 | 3 | 5 | 0.4 | 4.1 | 5 |   | 0 | 3.6169 | 7.1585 | OK | 3.6364 |
| 2025-07-09 | 1.31 | 29.6 | 7.4 | 2 | 6 | 1.6 | 4.1 | 12 | blower 2 down 7/7-7/10 | 1 | 3.6169 | 7.1585 | OK | 14.5455 |
| 2025-07-16 | 1.48 | 29.6 | 7.1 | 2 | 5 | 0.7 | 4 | 12 |   | 1 | 3.5287 | 6.8997 | OK | 6.3636 |
| 2025-07-23 | 1.32 | 29.7 | 7.1 | 3 | 7 | 0.7 | 4.2 | 21 |   | 1 | 3.7051 | 8.511 | OK | 6.3636 |
| 2025-07-30 | 1.38 | 30.2 | 7.4 | 3 | 6 | 0.6 | 4.2 | 3 |   | 1 | 3.7051 | 8.511 | OK | 5.4545 |
| 2025-08-06 | 1.4 | 30.1 | 7.3 | 3 | 6 | 0.7 | 3.9 | 8 |   | 1 | 3.4404 | 6.8997 | OK | 6.3636 |
| 2025-08-13 | 1.42 | 30.1 | 7.3 | 2 | 6 | 0.3 | 4 | 4 |   | 0 | 3.5287 | 6.8997 | OK | 2.7273 |
| 2025-08-20 | 1.33 | 30 | 7.2 | 3 | 5 | 0.6 | 3.9 | 13 |   | 1 | 3.4404 | 6.8997 | OK | 5.4545 |
| 2025-08-27 | 1.4 | 29.9 | 7.4 | 3 | 7 | 0.7 | 3.8 | 17 |   | 1 | 3.3522 | 6.8997 | OK | 6.3636 |
| 2025-09-03 | 1.32 | 29.4 | 7.3 | 3 | 5 | 0.7 | 3.7 | 7 |   | 1 | 3.264 | 6.8997 | OK | 6.3636 |
| 2025-09-10 | 1.44 | 29.2 | 7.2 | 2 | 5 | 0.7 | 4.2 | 6 |   | 1 | 3.7051 | 8.511 | OK | 6.3636 |
| 2025-09-17 | 1.41 | 29.1 | 7.3 | 3 | 7 | 0.4 | 3.7 | 18 |   | 0 | 3.264 | 6.8997 | OK | 3.6364 |
| 2025-09-24 | 1.3 | 28.6 | 7.2 | 2 | 5 | 0.5 | 3.7 | 13 |   | 0 | 3.264 | 6.8997 | OK | 4.5455 |
| 2025-10-01 | 1.49 | 27.8 | 7.2 | 3 | 5 | 0.3 | 3.8 | 15 |   | 0 | 3.3522 | 6.8997 | OK | 2.7273 |
| 2025-10-08 | 1.35 | 27.5 | 7.4 | 2 | 4 | 0.5 | 3.7 | 10 |   | 0 | 3.264 | 6.8997 | OK | 4.5455 |
| 2025-10-15 | 1.36 | 26.8 | 7.2 | 3 | 6 | 0.5 | 3.9 | 6 |   | 0 | 3.4404 | 6.8997 | OK | 4.5455 |
| 2025-10-22 | 1.39 | 26.2 | 7.3 | 3 | 4 | 0.5 | 3.7 | 9 |   | 0 | 3.264 | 6.8997 | OK | 4.5455 |
| 2025-10-29 | 1.45 | 25.7 | 7.3 | 2 | 5 | 0.7 | 4 | 7 | HPWL composite set up 10/28 | 1 | 3.5287 | 6.8997 | OK | 6.3636 |
| 2025-11-05 | 1.37 | 24.5 | 7.3 | 2 | 6 | 0.8 | 4.2 | 31 |   | 1 | 3.7051 | 8.511 | OK | 7.2727 |
| 2025-11-12 | 1.31 | 24 | 7.2 | 3 | 4 | 0.8 | 3.9 | 30 |   | 1 | 3.4404 | 6.8997 | OK | 7.2727 |
| 2025-11-19 | 1.32 | 23.1 | 7.3 | 2 | 5 | 1 | 3.8 | 33 |   | 1 | 3.3522 | 6.8997 | OK | 9.0909 |
| 2025-11-26 | 1.46 | 21.4 | 7.4 | 3 | 4 | 1.5 | 3.7 | 6 |   | 1 | 3.264 | 6.8997 | OK | 13.6364 |
| 2025-12-03 | 1.3 | 18.4 | 7.3 | 4 | 8 | 3.4 | 3.6 | 24 |   | 1 | 3.1758 | 6.8997 | OK | 30.9091 |
| 2025-12-10 | 1.3 | 16.7 | 7.2 | 5 | 7 | 4.5 | 4 | 4 |   | 1 | 3.5287 | 6.8997 | OK | 40.9091 |
| 2025-12-17 | 1.45 | 17.3 | 7.2 | 4 | 7 | 4.2 | 3.9 | 22 |   | 1 | 3.4404 | 6.8997 | OK | 38.1818 |
| 2025-12-24 | 1.34 | 18.5 | 7.3 | 4 | 7 | 3.4 | 3.7 | 3 |   | 1 | 3.264 | 6.8997 | OK | 30.9091 |
| 2025-12-31 | 1.49 | 17.3 | 7.4 | 5 | 7 | 4 | 3.6 | 4 |   | 1 | 3.1758 | 6.8997 | OK | 36.3636 |
| Average | 1.3962 | 23.9302 | 7.2566 | 3.2264 | 6.0943 | 1.6585 | 3.7792 | 16.2642 |   |   | 3.3339 | 7.0712 |   | 15.0772 |
| Minimum | 1.28 | 15.1 | 7.1 | 2 | 4 | 0.3 | 2.7 | 3 |   |   | 2.3818 | 6.8997 |   | 2.7273 |
| Maximum | 2.21 | 30.2 | 7.4 | 5 | 10 | 5.1 | 4.2 | 92 |   |   | 3.7051 | 8.511 |   | 46.3636 |
| Count |   |   |   |   |   |   |   |   |   | 38 |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Notes**

| Assumptions and gaps |   |
|---|---|
| What a checker should know before relying on these numbers. |   |
| # | Note |
| 1 | Tower value = makeup x 5.0 for Table 1 items, as Tri-Bay directs. CT-1 ran at 5.03 cycles in 2025, so actual tower values would be under 1.5% higher. |
| 2 | Minerals (chloride, sulfate, hardness, silica, conductivity), COD and metals are known only for 10/28 to 12/16/2025. The district file has none of these. Nothing before October 28 is covered. Chloride was still rising in the last sample. |
| 3 | Worst winter case stacks the worst value of each parameter, though they did not all happen on one day: ammonia 5.1 (1/22/25), chloride 134 (12/16), silica 25.9 and COD 38 (12/09). |
| 4 | Ammonia 5.1 is a weekly sample. Daily peaks may be higher. The column was fed 5.0, so 5.1 is a small stretch past the test. |
| 5 | The columns were fed a steady 5.0 mg/L. Real effluent sat at 0.3 to 0.9 from April to mid-November (one blower upset reached 1.6), then went from 1.0 to 3.4 in two weeks (11/19 to 12/03/25). The bench did not test whether a hungry bed keeps up. |
| 6 | Ammonia leaving the bed on the worst day is taken as 0.4. The final bleach took 0.3 to under 0.1 in the chlorine demand test; that credit is not taken in the ammonia row. |
| 7 | Chloride was not measured in the chlorine demand test. The 1 mg/L per mg/L figure comes from BP-2. Commercial bleach carries about the same salt. |
| 8 | Bench turbidity and settling results are from small equipment and quiet conditions. The limit is 2 NTU, so there is room. |
| 9 | The quoted polymer (GC-934) is assumed to be the same or equal to the anionic emulsion used in JT-4. The bench package does not give the product name. Confirm with one jar. |
| 10 | No jar was run without polymer on nitrified water, so the polymer's share of the result is not separately proven. |
| 11 | Sodium hydroxide is quoted but not used. pH after alum is about 6.4 to 6.5, inside the limit. |
| 12 | Not tested: lime softening, membranes, carbon. None was in the bench scope. |

**Sheet: Water use 2025**

| CT-1 cooling tower water use, 2025 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Jacintoport Compounding, LLC - Utilities.  Makeup is City of Houston water.  Blowdown to City sewer, industrial permit limit 75,000 gal/day monthly average. |   |   |   |   |   |   |   |   |   |   |
| Evaporation and drift by difference. Process load runs about flat all year. |   |   |   |   |   |   |   |   |   |   |
| Month | Days | Makeup, gal | Blowdown, gal | Evap + drift, gal | Makeup, avg gpm | Blowdown, avg gpm | Blowdown, gal/day | Cycles | Makeup, peak day gpm | Remarks |
| 2025-01-01 | 31 | 10632000 | 2106300 | 8525700 | 238.172 | 47.1841 | 67945.2 | 5.0477 | 259 |   |
| 2025-02-01 | 28 | 9675400 | 1926300 | 7749100 | 239.965 | 47.7753 | 68796.4 | 5.0228 | 262 |   |
| 2025-03-01 | 31 | 10983700 | 2180600 | 8803100 | 246.051 | 48.8486 | 70341.9 | 5.037 | 268 | Basin cleaned 3/15 |
| 2025-04-01 | 30 | 10795400 | 2138500 | 8656900 | 249.893 | 49.5023 | 71283.3 | 5.0481 | 275 |   |
| 2025-05-01 | 31 | 11345100 | 2266800 | 9078300 | 254.147 | 50.7796 | 73122.6 | 5.0049 | 281 |   |
| 2025-06-01 | 30 | 11108900 | 2215300 | 8893600 | 257.151 | 51.2801 | 73843.3 | 5.0146 | 287 | Drift eliminators replaced cell 2 |
| 2025-07-01 | 31 | 11520900 | 2286900 | 9234000 | 258.085 | 51.2298 | 73771 | 5.0378 | 290 |   |
| 2025-08-01 | 31 | 11557200 | 2284100 | 9273100 | 258.898 | 51.1671 | 73680.6 | 5.0598 | 292 |   |
| 2025-09-01 | 30 | 11065900 | 2204700 | 8861200 | 256.155 | 51.0347 | 73490 | 5.0192 | 284 |   |
| 2025-10-01 | 31 | 11208800 | 2237500 | 8971300 | 251.093 | 50.1232 | 72177.4 | 5.0095 | 273 |   |
| 2025-11-01 | 30 | 10633700 | 2124400 | 8509300 | 246.15 | 49.1759 | 70813.3 | 5.0055 | 266 | Acid pump rebuild, 2 days manual feed |
| 2025-12-01 | 31 | 10660500 | 2128900 | 8531600 | 238.81 | 47.6904 | 68674.2 | 5.0075 | 261 |   |
| Year | 365 | 131187500 | 26100300 | 105087200 | 249.596 | 49.6581 | 71507.7 | 5.0263 | 292 |   |

**Sheet: Bench Characterization**

| Source water characterization |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24-hr flow-weighted composites except pH, temperature, total chlorine and E. coli (grab at pickup). Composites set up by Sean Morales, Wallisville Road UD. |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | Units | 2025-10-28 | 2025-11-04 | 2025-11-11 | 2025-11-18 | 2025-11-25 | 2025-12-02 | 2025-12-09 | 2025-12-16 | Avg | Min | Max |
| Temperature, at sampling | C | 25.6 | 24.9 | 23.8 | 23.2 | 21.8 | 18.4 | 16.9 | 17.3 | 21.4875 | 16.9 | 25.6 |
| pH, at sampling | s.u. | 7.3 | 7.3 | 7.2 | 7.3 | 7.2 | 7.2 | 7.2 | 7.1 | 7.225 | 7.1 | 7.3 |
| Alkalinity, total | mg/L as CaCO3 | 124 | 126 | 128 | 127 | 129 | 134 | 132 | 136 | 129.5 | 124 | 136 |
| Calcium hardness | mg/L as CaCO3 | 104 | 108 | 106 | 112 | 109 | 115 | 118 | 116 | 111 | 104 | 118 |
| Magnesium hardness | mg/L as CaCO3 | 34 | 35 | 34 | 37 | 36 | 38 | 39 | 38 | 36.375 | 34 | 39 |
| Conductivity | uS/cm | 902 | 915 | 921 | 930 | 944 | 968 | 985 | 992 | 944.625 | 902 | 992 |
| TDS | mg/L | 548 | 556 | 560 | 566 | 574 | 590 | 602 | 604 | 575 | 548 | 604 |
| Chloride | mg/L as Cl | 116 | 118 | 117 | 117 | 122 | 128 | 131 | 134 | 122.875 | 116 | 134 |
| Sulfate | mg/L as SO4 | 54 | 57 | 55 | 58 | 60 | 61 | 63 | 62 | 58.75 | 54 | 63 |
| Silica, reactive | mg/L as SiO2 | 22.8 | 23.5 | 23.1 | 24.2 | 24 | 25.4 | 25.9 | 25.1 | 24.25 | 22.8 | 25.9 |
| Phosphorus, total | mg/L as P | 4.1 | 4.4 | 3.9 | 3.8 | 3.6 | 3.6 | 4.1 | 3.9 | 3.925 | 3.6 | 4.4 |
| Orthophosphate, dissolved | mg/L as P | 3.6 | 3.9 | 3.4 | 3.3 | 3.2 | 3.2 | 3.6 | 3.5 | 3.4625 | 3.2 | 3.9 |
| Ammonia nitrogen | mg/L as N | 0.6 | 0.7 | 0.9 | 1.1 | 1.4 | 3.3 | 4.4 | 4.1 | 2.0625 | 0.6 | 4.4 |
| Nitrate nitrogen | mg/L as N | 17.8 | 18.1 | 17.2 | 17 | 16.1 | 13.9 | 12.6 | 13.1 | 15.725 | 12.6 | 18.1 |
| TSS | mg/L | 5 | 6 | 5 | 7 | 6 | 8 | 9 | 8 | 6.75 | 5 | 9 |
| Turbidity | NTU | 2.8 | 3.1 | 2.9 | 3.4 | 3.3 | 4.2 | 4.8 | 4.4 | 3.6125 | 2.8 | 4.8 |
| COD, total | mg/L | 31 | 33 | 32 | 33 | 32 | 36 | 38 | 37 | 34 | 31 | 38 |
| TOC | mg/L | 7.9 | 8.4 | 8.1 | 8.3 | 8.2 | 9 | 9.4 | 9.2 | 8.5625 | 7.9 | 9.4 |
| CBOD5 | mg/L | 2 | 3 | 2 | 3 | 3 | 4 | 5 | 4 | 3.25 | 2 | 5 |
| Iron, total | mg/L | 0.11 | 0.12 | 0.1 | 0.14 | 0.13 | 0.16 | 0.18 | 0.17 | 0.1388 | 0.1 | 0.18 |
| Manganese, total | mg/L | 0.03 | 0.03 | 0.03 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 | 0.035 | 0.03 | 0.04 |
| Copper, total | mg/L | &lt;0.010 | &lt;0.010 | &lt;0.010 | &lt;0.010 | &lt;0.010 | &lt;0.010 | 0.011 | &lt;0.010 | - | - | - |
| Aluminum, dissolved | mg/L | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | &lt;0.05 | - | - | - |
| Total chlorine, at sampling | mg/L | &lt;0.1 | &lt;0.1 | &lt;0.1 | &lt;0.1 | &lt;0.1 | &lt;0.1 | &lt;0.1 | &lt;0.1 | - | - | - |
| E. coli (grab) | MPN/100 mL | 6 | 11 | 4 | 9 | 15 | 22 | 31 | 18 | 14.5 | 4 | 31 |

**Sheet: Bench JT-1 Alum**

| JT-1  Alum screening |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Water: 12/02/25 composite, 2 L square jars, 20 C. 1 min at 250 rpm, 20 min at 30 rpm, 30 min settle. Filtered = Whatman 40. Jar 1 is the undosed control (mixed, settled). |   |   |   |   |   |   |   |   |   |   |
| Run 12/03/25, J. Gibson.  Dose as dry alum, Al2(SO4)3.14H2O. |   |   |   |   |   |   |   |   |   |   |
| Jar | Alum dose, mg/L dry | Dose, mg/L as Al | Final pH | Alkalinity, mg/L as CaCO3 | Ortho-P, filtered, mg/L as P | Settled turbidity, NTU | Filtered turbidity, NTU | COD, filtered, mg/L | Chloride, mg/L | Dissolved Al, mg/L |
| 1 | 0 | 0 | 7.2 | 134 | 3.2 | 3.6 | 1.9 | 36 | 128 | &lt;0.05 |
| 2 | 20 | 1.8 | 7.07 | 124 | 2.44 | 3.9 | 0.38 | 32 | 128 | 0.06 |
| 3 | 40 | 3.6 | 6.91 | 114 | 1.35 | 2.8 | 0.31 | 29 | 128 | 0.06 |
| 4 | 60 | 5.4 | 6.77 | 104 | 0.64 | 1.9 | 0.24 | 28 | 128 | 0.07 |
| 5 | 80 | 7.3 | 6.65 | 94 | 0.26 | 1.5 | 0.23 | 27 | 128 | 0.08 |
| 6 | 100 | 9.1 | 6.54 | 84 | 0.1 | 1.4 | 0.26 | 26 | 128 | 0.09 |
| Floc small and slow at 20; good dense floc from 60 up. 80 settled out in about 10 min. |   |   |   |   |   |   |   |   |   |   |

… (7 more sheets in the original file: Bench JT-2 Ferric, Bench JT-3 PACl, Bench Breakpoint, Bench Nitrification, Bench JT-4, Bench Chlorine demand, Bench Methods)

## CT-1\_Reclaimed\_Water\_Recommendation.docx

[Open the file](output/CT-1_Reclaimed_Water_Recommendation.docx) · Word document, 160 KB

**Harrisburg Process Water Laboratory, LLC**

Houston, Texas

January 12, 2026

Adaeze Phillips, Utilities Manager

Jacintoport Compounding, LLC

Houston, Texas

**Re: Treating Wallisville Road Utility District effluent for CT-1 makeup (project HPWL-2510-038)**

Dear Adaeze:

#### The answer

Yes. The district’s effluent can replace city water on CT-1 all year at 5 cycles, with four treatment steps in this order:

1.  **Aerated biofilter**, 30 minutes of contact time, to remove ammonia.

2.  **Alum at 80 mg/L with 0.5 mg/L of polymer**, to remove phosphate and organics.

3.  **Settling, then a sand-type filter**, to take out the solids.

4.  **Bleach at about 4 mg/L**, 60 minutes of contact time, to disinfect and finish the last of the ammonia.

On the worst winter water we have data for, the finished water meets every limit Richard Murphy set. Chemicals will cost about **\$124 a day, or \$3,800 a month**, at your average makeup of 250 gpm.

**Bleach cannot do the ammonia job by itself in winter.** It leaves salt behind, and on the worst day of 2025 that would have put tower chloride at about 900 mg/L against a limit of 750.

**One condition.** Nothing in this treatment removes chloride, and chloride has the least room of any limit: 695 in the tower against 750. Our samples run only from late October to mid-December, and the last one was the highest. The plan works as long as effluent chloride stays at or below 145 mg/L. The highest so far is 134. Please ask the district on Thursday for its chloride history.

#### The treatment steps

(picture: Flow diagram: district effluent, aerated biofilter, alum and polymer, settling and filter, bleach, CT-1 makeup)

The order matters. The biofilter goes first because its bacteria need the alkalinity and phosphorus that alum takes out. The alum step and filter then catch the solids the biofilter sheds. Bleach goes last because chlorine would kill the bacteria.

Table 1. What each step does

| **Step**                             | **Dose or time**                                                                                           | **What it does**                                                                                                                              |
|--------------------------------------|------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Aerated biofilter                | 30 min empty-bed contact time at peak-day flow (292 gpm)                                                   | Bacteria on the media turn ammonia into nitrate. Took 5.0 mg/L down to 0.3 at 15 C, about as cold as the effluent got in 2025.                |
| 2\. Alum and anionic polymer         | 80 mg/L as dry alum; 0.5 mg/L polymer. Alum goes to 90 when effluent orthophosphate is above 3.7 mg/L as P | Binds phosphate into solids that settle. With the biofilter ahead of it, brought COD from 38 to 23 mg/L. The polymer helps the solids settle. |
| 3\. Settling, then dual-media filter | Filter tested at 3 gpm/ft²                                                                                 | Keeps the phosphate solids out of the tower, where they could dissolve again. Finished water was about 0.2 NTU.                               |
| 4\. Bleach (sodium hypochlorite)     | About 4 mg/L as chlorine, up to 5 on the coldest days; 60 min                                              | Leaves 0.7 mg/L free chlorine. Takes E. coli below 1 and ammonia below 0.1.                                                                   |

#### Stephen’s question: why not just use bleach for the ammonia?

Bleach does destroy ammonia. The problem is the salt. It takes about 9 pounds of chlorine to destroy 1 pound of ammonia, and every pound of chlorine leaves about a pound of chloride in the water. The tower then concentrates that five times, and chloride attacks the stainless plates in your extruder exchangers.

Figure 1. Bleach alone fixes the ammonia but breaks the chloride limit

(picture: Bar chart of tower chloride at 5 cycles: bleach alone 902 and 855, recommended 695, untreated 670, limit 750)

- **A full dose breaks the chloride limit.** The December 9 water had 4.4 mg/L of ammonia. It took 40 mg/L of bleach to get under 0.5, and that meant 855 mg/L chloride in the tower. The worst 2025 day, January 22 at 5.1 mg/L, would need about 46 mg/L of bleach. That is about \$270 of bleach for the day, and the phosphate would still be there.

- **A smaller dose does almost nothing.** Chloride leaves room for about 19 mg/L of bleach on the December 9 water. At 20 mg/L, 4.1 of the 4.4 mg/L of ammonia was still there.

- **More blowdown is not a way out.** Holding chloride at 750 that day means dropping to about 4.2 cycles. January blowdown would be about 87,000 gallons a day against your permit of 75,000. High ammonia lasts for months in winter, not days.

- **The feed you have is in the wrong place.** Richard’s ammonia limit applies to the makeup before it reaches the tower, because ammonia cracks the brass tubes in the aftercoolers.

In mild weather, bleach alone could handle the ammonia. But 17 of the district’s 53 weekly samples in 2025 had too much for it, all from December through mid-March. The biofilter adds no chloride, so it does the heavy work and bleach finishes.

#### Finished water against Richard’s limits

Table 2. Finished water at 5 cycles

| **Parameter**                      | **Limit**  | **Effluent untreated, worst** | **Finished, typical** | **Finished, worst winter** | **Room left, worst winter** |
|------------------------------------|------------|-------------------------------|-----------------------|----------------------------|-----------------------------|
| **In the tower (makeup x 5)**      |            |                               |                       |                            |                             |
| Chloride, mg/L                     | 750        | 670                           | 634                   | 695                        | 7%                          |
| Sulfate, mg/L (incl. 300 for acid) | 1,200      | 615                           | 794                   | 815                        | 32%                         |
| Calcium hardness, mg/L as CaCO3    | 900        | 590                           | 555                   | 590                        | 34%                         |
| Silica, mg/L                       | 150        | 130                           | 121                   | 130                        | 14%                         |
| Orthophosphate, mg/L as PO4        | 10         | **59.8**                      | 6.9                   | 6.9                        | 31%                         |
| Dissolved aluminum, mg/L           | 1.0        | under 0.3                     | 0.4                   | 0.4                        | 60%                         |
| Iron, mg/L                         | 2.0        | 0.9                           | 0.7                   | 0.9                        | 55%                         |
| Manganese, mg/L                    | 0.5        | 0.2                           | 0.2                   | 0.2                        | 60%                         |
| COD, mg/L                          | 150        | **190**                       | 115                   | 115                        | 23%                         |
| Conductivity, µS/cm (estimated)    | 6,500      | 5,200                         | 5,200                 | 5,400                      | 17%                         |
| **In the makeup, at the tower**    |            |                               |                       |                            |                             |
| Ammonia, mg/L as N, before bleach  | 0.5        | **5.1**                       | 0.1                   | 0.4                        | 20%                         |
| Turbidity, NTU                     | 2          | **4.8**                       | 0.2                   | 0.2                        | 88%                         |
| pH                                 | 6.0 to 8.5 | 7.1 to 7.4                    | 6.5                   | 6.5                        | in range                    |
| Free chlorine, mg/L                | 0.5 to 1.0 | **none**                      | 0.7                   | 0.7                        | in range                    |
| E. coli, MPN/100 mL                | under 20   | **92**                        | under 1               | under 1                    | over 90%                    |

Bold means over the limit. Worst winter stacks the worst ammonia (January 22), chloride, silica and COD from different days onto one. “Typical” uses average minerals and mild-weather ammonia removal. Iron, manganese and conductivity were not measured after treatment, so iron and manganese are shown with no credit for removal.

**High phosphate, outside winter.** The November 4 sample had the most phosphate, 3.9 mg/L as P. At 80 mg/L of alum the tower would reach about 11.5 against the limit of 10. At 90 it would be about 9.0, so the alum pump should step up when phosphate does. On the district’s 2025 weekly numbers, 80 was enough every week.

#### Why these doses, and not the others we tested

**Contact time.** At 15 C, 30 minutes left 0.3 mg/L of ammonia and 20 minutes left 1.3, over the limit of 0.5. Going to 45 minutes only gets to 0.2. Thirty minutes at your peak-day flow is a bed of about 8,800 gallons. That much needs to stay in service while another section is being washed.

**Alum dose.** Richard’s phosphate limit is written as PO4 and our lab reports phosphorus as P, which is about a third of the number. His 10 mg/L in the tower is 0.65 mg/L as P in the makeup. In the confirmation jars on cold, biofiltered water, 60 mg/L of alum missed that, 70 landed right on it, and 80 left 31% room. An earlier screening jar made 60 look good enough, but that water had less phosphorus.

**Alum over ferric chloride or PACl.** Ferric costs a little less but adds chloride. PACl adds less chloride but takes far more product.

Table 3. Coagulants on the same test water (December 2 sample)

| **Coagulant and dose**   | **Tower phosphate, limit 10** | **Tower chloride, worst winter, limit 750** | **Cost per day** | **Result**                                                                                                    |
|--------------------------|-------------------------------|---------------------------------------------|------------------|---------------------------------------------------------------------------------------------------------------|
| **Alum, 80 mg/L**        | 4.0                           | 695                                         | \$96             | **Passes both.** Adds no chloride.                                                                            |
| Ferric chloride, 40 mg/L | 5.4                           | 825                                         | \$85             | Fails chloride in winter, as does every higher dose. Would pass in mild months.                               |
| PACl, 140 mg/L           | 9.4                           | 740                                         | \$198            | Barely passes, at twice the cost. The 3.6 mg/L phosphorus in December 9 water would need more than we tested. |

**No caustic.** Maria quoted sodium hydroxide, but you do not need it. Treated water comes out near pH 6.5, inside Richard’s range.

#### Chemical use and cost

Table 4. At average makeup, 250 gpm (359,000 gallons a day)

| **Chemical**               | **Dose**         | **Use per day** | **Price**  | **Cost per day** | **Cost per month** |
|----------------------------|------------------|-----------------|------------|------------------|--------------------|
| Liquid alum, 48.5%         | 80 mg/L dry      | 44.5 gal        | \$2.15/gal | \$95.77          | \$2,913            |
| Anionic polymer GC-934     | 0.5 mg/L product | 1.5 lb          | \$2.90/lb  | \$4.35           | \$132              |
| Sodium hypochlorite, 12.5% | 4 mg/L as Cl2    | 11.5 gal        | \$2.10/gal | \$24.21          | \$736              |
| **Total**                  |                  |                 |            | **\$124.33**     | **\$3,782**        |

That is about 35 cents per 1,000 gallons. A month at the heavier doses (90 alum, 5 bleach) would be about \$4,300. Prices are from Gulf Crescent quote 26-0107-J, freight in, taxes out, good through March 31. Power, labor, sludge disposal and equipment are not included. At the 400-gallon minimum, a bleach delivery lasts about five weeks, and Gulf Crescent advises two to three in warm weather, so plan to share the tower’s bleach tank. We assumed GC-934 matches the polymer in our jars; one more jar will confirm it.

#### What could change this

- **The gap in the chloride and silica data.** We have nothing from before October 28, 2025. Effluent silica also has a ceiling, 30 mg/L, and the highest so far is 25.9.

- **How the biofilter handles the fall.** The bench beds got a steady 5 mg/L of ammonia. The real effluent sat under 1 for nearly all of April to mid-November, then went from 1.0 to 3.4 in two weeks. Bacteria that have gone hungry may not catch up that fast. I recommend a short bench run of that jump before equipment is sized, and starting the bed in warm weather.

- **Ammonia peaks between weekly samples.** On the worst day the bed leaves about 0.4 before bleach, so there is little slack. An online ammonia analyzer on the finished water should switch CT-1 to city water before 0.5 is reached.

#### What to ask the district on Thursday

- Will they share chloride and silica results for the past year, and sample both weekly from now through March?

- Can they commit 250 gpm on average and 292 gpm on a peak day, plus filter washwater? The peak is about a third of the lowest flow in their 2025 weekly data.

- Can we tie in after dechlorination, where we sampled, and will they call us if chlorine gets through or a blower goes down? Chlorine would kill the biofilter.

- Will they take back the filter washwater and alum sludge, about 105 pounds a day of dry solids? Your blowdown already averages 71,500 gallons a day against the 75,000 permit.

- Who will hold the state authorization for reclaimed water (TCEQ, 30 TAC Chapter 210)? I have not reviewed the permitting.

The enclosed workbook has every calculation, with live formulas, for Richard to check.

Sincerely,

Hiroshi Turner, P.E.

Project Engineer, Harrisburg Process Water Laboratory, LLC

Enclosure: CT-1_Reclaimed_Water_Calcs.xlsx
