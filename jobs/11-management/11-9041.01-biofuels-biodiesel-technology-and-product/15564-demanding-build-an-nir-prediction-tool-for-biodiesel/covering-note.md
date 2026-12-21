Hector,

The tool, the results for the 50 samples and the method note are ready. The share of GC I can support is about 45 %, not two-thirds.

**What you need to know first**
- **GC share:** under the PP-014 rule, NIR settles 28 of your last 60 samples. One of those is a failed finished lot that will need a new sample, so I say 45 %. With only 12 runs to judge from, it could be anywhere between 35 and 58 %.
- **What can stop:** GC on R1 can stop, except on coconut. R2 needs GC only when NIR reads between 0.196 and 0.284 (0.191 to 0.289 on strip-first runs). Finished ester stays on GC.
- **Three properties, not four:** NIR does not measure free glycerin. Norcross's model followed methanol, and that link breaks on strip-first runs. Free glycerin is NR throughout.
- **Strip-first lots are failing free glycerin:** all three with GC read 0.039 to 0.058 against the 0.020 limit. Please hold 26-073-FP and 26-078-FP, and check where the finished lots from 26-065, 26-066 and 26-069 went.

**The 50 samples**

| Code | Samples |
|---|---|
| GC | 26 |
| NIR-FAIL | 9 |
| NIR-REPORT | 9 |
| NIR-PASS | 5 |
| RESCAN | 1 |

- **For Theresa:** send the 26 vials marked GC. They are also the first blind check of the tool since the November service, so please send them all.
- **26-072-R2-2:** keep this vial at the plant. Both scans had bubbles and it needs a rescan.
- **26-077-FP:** it fails on methanol, at 0.33 against 0.20. The dryer vacuum pump tripped on that lot.
- **26-076 (coconut):** all five samples go to GC, because that feed is not in the calibration.

**Before you rely on it**
- The November 17 service shifted the analyzer enough to make total glycerin read 0.07 to 0.11 too high. The tool corrects this from your CS-2 scans, so it stops if the file has none.
- Only two runs since the service have GC results to check against.
- I tested the tool on Python 3.11 but not on your analyzer PC. The README gives a first-run check.
- The sequence on the sample log must be right. A strip-first run logged as decant-first could pass a bad batch.

**To raise the share:** titrate acid number once per run. Our bench library suggests that would bring you to about 55 %, but it is untested on the PX-5.

**For Tammy:** 22 of the 46 finished esters in the library are above the D6751 acid number limit of 0.50 mg KOH/g, and PP-014 does not list that limit.

Files are in output/:
- method_note.docx
- results_30nov-04dec_2026.xlsx
- px5_tool/ (start with README.txt)
