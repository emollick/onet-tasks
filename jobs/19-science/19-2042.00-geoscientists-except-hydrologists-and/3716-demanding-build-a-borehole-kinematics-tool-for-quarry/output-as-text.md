# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bhkin\_1.0.zip

[Open the file](output/bhkin_1.0.zip) · ZIP archive, 140 KB

```
bhkin_1.0/README.md  (8,265 bytes)
bhkin_1.0/acceptance/run_acceptance.py  (9,210 bytes)
bhkin_1.0/acceptance/sensitivity.py  (3,404 bytes)
bhkin_1.0/bhkin/__init__.py  (89 bytes)
bhkin_1.0/bhkin/__main__.py  (1,460 bytes)
bhkin_1.0/bhkin/benchtrack_sector.schema.json  (2,608 bytes)
bhkin_1.0/bhkin/config.py  (9,885 bytes)
bhkin_1.0/bhkin/errors.py  (375 bytes)
bhkin_1.0/bhkin/geometry.py  (4,054 bytes)
bhkin_1.0/bhkin/kinematics.py  (2,886 bytes)
bhkin_1.0/bhkin/outputs.py  (4,840 bytes)
bhkin_1.0/bhkin/pipeline.py  (22,328 bytes)
bhkin_1.0/bhkin/readers.py  (14,761 bytes)
bhkin_1.0/bhkin/schema.py  (3,184 bytes)
bhkin_1.0/bhkin/sets.py  (1,427 bytes)
bhkin_1.0/bhkin/stereonet.py  (6,059 bytes)
bhkin_1.0/bhkin/support.py  (2,252 bytes)
bhkin_1.0/bhkin/survey.py  (3,002 bytes)
bhkin_1.0/plant31/inputs/DM23_televiewer_delivery.xlsx  (32,322 bytes)
bhkin_1.0/plant31/inputs/DM26_caliper.csv  (131,852 bytes)
bhkin_1.0/plant31/inputs/DM26_deviation.csv  (68,773 bytes)
bhkin_1.0/plant31/inputs/DM26_structure_picks.csv  (23,062 bytes)
bhkin_1.0/plant31/inputs/DM_site_model_r7.xlsx  (10,149 bytes)
bhkin_1.0/plant31/plant31.toml  (7,764 bytes)
bhkin_1.0/requirements.txt  (39 bytes)
bhkin_1.0/tests/__init__.py  (0 bytes)
bhkin_1.0/tests/test_run.py  (11,559 bytes)
bhkin_1.0/tests/test_steps.py  (15,282 bytes)
```

## plant31\_results.zip

[Open the file](output/plant31_results.zip) · ZIP archive, 1.2 MB

```
plant31_results/picks_oriented.csv  (101,459 bytes)
plant31_results/run.log  (21,221 bytes)
plant31_results/sector_results.json  (3,324 bytes)
plant31_results/sets.csv  (938 bytes)
plant31_results/stereonet_I.png  (488,649 bytes)
plant31_results/stereonet_II.png  (472,582 bytes)
plant31_results/stereonet_III.png  (428,633 bytes)
```

## release\_note.docx

[Open the file](output/release_note.docx) · Word document, 40 KB

**To:** Rachel Bailey, Geotechnical Services Manager **Ticket:** GA-2291 **Date:** December 12, 2026

**Two of the seven sectors are acceptable at the planned angle: N2 and W1.** N1, E1 and E2 are not. S1 and S2 have no finding, because the holes there cannot measure the joints that matter. S1 is the first blast of the year, so **do not lay it out at 80° on this run.** **Jorge should take the January rig slot, but with the hole turned around from the collar sheet.** Memo DM-23-K1 should not be used: it passed all seven.

#### 1 Plant 31 sectors against planned angle

| **Sector** | **First blast** | **Planned** | **Planar (limit 12%)** | **Wedge (limit 25%)** | **Toppling (limit 20%)** | **Steepest acceptable** | **Status**       |
|------------|-----------------|-------------|------------------------|-----------------------|--------------------------|-------------------------|------------------|
| S1         | Jan 18          | 80°         | none                   | none                  | none                     | none                    | **NOT ASSESSED** |
| N1         | Jan 25          | 80°         | **19.0**               | **28.9**              | 3.9                      | 66°                     | **REDUCE**       |
| E1         | Feb 8           | 80°         | **17.5**               | 18.6                  | 11.1                     | 70°                     | **REDUCE**       |
| E2         | Q2              | 80°         | 5.9                    | 10.7                  | **24.0**                 | none, 55° to 90°        | **REDUCE**       |
| N2         | Q2              | 80°         | 2.5                    | 22.8                  | 5.7                      | 82°                     | **ACCEPT**       |
| W1         | Q2              | 80°         | 3.7                    | 19.1                  | 8.7                      | 89°                     | **ACCEPT**       |
| S2         | Q2              | 75°         | none                   | none                  | none                     | none                    | **NOT ASSESSED** |

- **E2 cannot be fixed by flattening.** Toppling is 22.2% even at 55°. The inspection log agrees: open cracks behind the crest since February, still widening in November. It needs a separate design decision.

- **N1 and E1** also match the log: a 15 t slide on a south-dipping joint at N1 in April, and a slab off a joint dipping toward the pit at E1 in January.

- **N2 is a thin pass.** When I resampled the joints at random, it stayed inside all limits 82% of the time (W1: 99%). If foliation partings were not counted as joints, N2 would fail on wedge at 26.4%.

#### 2 January rig slot: yes

Domain III, which holds S1 and S2, has only two holes and both are vertical. The old cut at S1 shows near-vertical joints parallel to the crest, 15 to 20 ft apart. One 30 t block came off them in August and left a back wall at about 80°, the same as the planned face. A vertical hole runs almost along those joints: ours caught three. The bare arithmetic gives S1 5.9% planar and would pass it. By my estimate it would be near 21% if those joints are as common as the cut shows and dip a little flatter than the face.

**The hole as staked is the wrong one.** Pointing at 005°, it leans the same way as the joints and crosses them at about 15°, the lowest angle the method can correct for. It also runs out toward the pit. Turned around, it crosses them at 40°, should meet about 11 instead of 4, and goes into the rock behind the S1 wall. **What to drill:**

| **Item**  | **DM-26-06, revised**                                                                                                                                                          |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Collar    | Existing stake: N 1,109,547.4, E 1,501,514.0, elevation 1,130.3 ft                                                                                                             |
| Direction | **185° grid, 60° below horizontal** (collar sheet says 005°, 65°). That is 184.1° true, 190.5° on a magnetic compass. Set it from survey stakes, not a compass beside the rig. |
| Length    | 300 ft, HQ. Ends about 150 ft south of the stake and 260 ft down.                                                                                                              |
| Logging   | Televiewer, deviation and caliper over the full hole, all runs zeroed at ground level                                                                                          |

Before January 5, Virginia should correct the collar sheet and confirm there is room to swing the rig and that we may drill 150 ft south of the stake.

**The hole will probably not be ready for S1 as scheduled.** Foothills took 15 days from last logging to report in October. At that pace the result comes about January 22, after the shot holes (week of January 11) and the blast (January 18). Either get the structure picks in two or three days, or move S1. The hole makes S1 and S2 assessable; it does not promise 80°.

#### 3 Acceptance tests

| **Test**               | **Result** | **What happened**                                                                                                                    |
|------------------------|------------|--------------------------------------------------------------------------------------------------------------------------------------|
| T1 Full run            | **PASS**   | All ten holes, 1,098 picks, 489 used. All outputs written; the BenchTrack file is valid against the schema. Runs in seconds.         |
| T2 Match the 2023 memo | **FAIL**   | 19 of 21 values differ by more than 0.5 points. The two that match are W1 planar and E1 toppling. I did not adjust the tool to pass. |
| T3 Step tests          | **PASS**   | 53 automated tests, checked against hand calculations or a second method.                                                            |
| T4 Configuration       | **PASS**   | A sector angle, a limit and a hole were each changed in the configuration. Results changed; the code did not.                        |

**T2 cannot pass while the tool meets section 3 of FS-114.** When I treat the 2023 data the way kin23.py did, BHKIN’s kinematic code matches all 21 memo values to the printed decimal. So the calculations agree, and the difference is in how the data were prepared.

#### 4 Why the results differ from memo DM-23-K1

Each column adds one change to the one before. Values are percent at 80°. The FS-114 apparent-dip rule for planar changed none of them.

|             | **Memo** | **Declination applied once, grid north** | **Fabric and healed joints out** | **Hole tilt corrected** | **Sampling bias weighted** | **2026 holes added** |
|-------------|----------|------------------------------------------|----------------------------------|-------------------------|----------------------------|----------------------|
| N1 planar   | 11.0     | 13.0                                     | 21.4                             | 22.9                    | 31.6                       | **19.0**             |
| E1 planar   | 5.0      | 5.9                                      | 11.4                             | 11.4                    | 20.2                       | **17.5**             |
| E2 toppling | 1.0      | 2.0                                      | 4.5                              | 4.5                     | 8.1                        | **24.0**             |

- The contractor had already applied the 6.3° declination. The script applied it again, and never converted to the mine grid (0.9°).

- The script counted foliation, welded contacts and healed joints: 257 of its 456 picks. That diluted every percentage.

- It gave no extra weight to steep joints, which vertical holes mostly miss. The angled 2026 holes then found them at E2.

#### 5 What you can and cannot rely on

- **Rely on the five findings in Domains I and II.** No status changes with ±1.2° of compass error or with the other data-handling choices I tested, except N2 as noted above. On resampling, E1 failed 95% of the time and E2 85%. Treat the steepest angles as good to a few degrees: N1 ranged from 62° to 66°. Foliation direction agrees between holes to within 6°, which checks the orientation work on real rock.

- **S1 and S2: no number exists.** The BenchTrack record is blank on purpose. The figures marked UNSUPPORTED in run.log are not a finding.

- **“Not assessed” follows a rule I set,** since FS-114 does not give one. A stricter rule would also leave N1 and N2 unassessed. The README explains it; please confirm it or give me another.

- **The dike spoils the compass.** Recorded hole direction was wrong by up to 30° in DM-26-03 and 24° in DM-26-04. I bridged those stretches from good readings. Without that, E1 would have shown 75° instead of 70°.

- **DM-26-02 was logged twice over 41 ft.** I moved run 2 up 2.1 ft, per Lisa Schultz, and removed 13 repeated picks. All 13 pairs match.

- **These are screening percentages.** They are the share of logged joints that could move, not a chance of failure. Joint length, water and blast damage are not in them. Keep mapping faces as they open.

#### 6 Decisions I need from you

- Whether to sign with T2 failed. I recommend replacing it with the check in section 3, and withdrawing memo DM-23-K1.

- Whether S1 waits for the hole, and who decides the E2 design. N1 and E1 need new layouts at 66° and 70° or flatter.
