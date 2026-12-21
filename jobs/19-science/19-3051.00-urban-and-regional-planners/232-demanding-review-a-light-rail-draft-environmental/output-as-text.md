# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EHMC\_Crosstown\_DEIS\_Calculations.xlsx

[Open the file](output/EHMC_Crosstown_DEIS_Calculations.xlsx) · Excel workbook, 338 KB

**Sheet: 0 Read me**

| Ellicott Hill Medical Center |   |
|---|---|
| Calculation workbook: comments on the Crosstown Light Rail Project Draft EIS (Docket PRTA-CLR-2026-01) |   |
| Purpose | Shows the working behind each figure of ours in the comment letter and the internal memorandum. Start at sheet 13, which lists every figure and the sheet that produces it. |
| Status | Internal working paper, October 30, 2026. Not an attachment to the letter. Screening calculations by staff; no outside consultant has checked them. |
| Method | Noise and vibration follow PRTA's own Appendix G formulas and adjustments. Sheets 3A and 4A show that they reproduce the published results. Only the inputs are changed: service plan SP-3 for SP-1, Rev. B speed and crossover for Rev. A, measured existing noise for site M-6, and the North Bed Tower … |
| Limits | (1) Overall levels are compared with one-third octave limits; see the note on sheet 4. (2) FTA Frequent Events criteria are entered from professional knowledge because the FTA Manual is not in the file; verify before relying on them. (3) Magnetic fields are not calculated: the DEIS gives no data … |
| Colors | Blue text: transcribed input. Black text: formula or note. Yellow: result carried into the letter or memorandum, or a key test. |
| Release | Inventory entries of release class R are not reproduced here, and neither the calculations nor the letter depend on them. Review sheets 9b and 11 before giving the workbook to anyone outside the Medical Center. |
| Sources | DEIS Volume I (September 2026); App. B Segment 4, Rev. B (June 12, 2026); App. C (July 2026); App. G, Rev. 1 (April 10, 2026); EHMC Program Brief NBT-PB-07 (September 18, 2026); building and equipment inventory rev. 14 (September 2, 2026); NM-1 monitor file; ambulance arrivals log, Q3 2026. |
| Sheet | Content |
| 1 Inputs | Inputs |
| 2 Service plan | Trains per day and per hour under service plan SP-3 |
| 3 Noise | Airborne noise: Appendix G method, checked and re-run |
| 4 Vibration | Ground-borne vibration: Appendix G method, checked and re-run |
| 5 Equipment | Vibration and magnetic limits of sensitive equipment |
| 6 NM-1 | Existing noise from monitor NM-1, Lot F south fence |
| 7 Site M-6 | PRTA site M-6 with the water main repair hours replaced |
| 8 Traffic | Rutledge Street eastbound left turn, and volumes diverted from Kirwan Street |
| 9 EMS | Direction of approach of ambulances, third quarter 2026 |
| 9b EMS log | Ambulance arrivals log, third quarter 2026 |
| 10 Geometry | Distances |
| 11 Closures | Cross-street closures against the tower schedule |
| 12 Run time | Does the recommended layout fit the operating plan? |
| 13 Figure register | Register of our figures |

**Sheet: 1 Inputs**

| 1. Inputs |   |   |   |   |
|---|---|---|---|---|
| Blue = value transcribed from the source named. Every other sheet draws on these cells by name. |   |   |   |   |
| Name | Item | Value | Unit | Source |
| SELref | Reference SEL, rail car at 50 mph and 50 ft | 82 | dBA | App. G, G.4.1 |
| Ncars | Cars per train | 2 | cars | DEIS 2.3.2; App. G, G.1 |
| Kleq | Constant in Leq formula | 35.6 | dB | App. G, G.4.1 |
| VdSP1 | SP-1 trains per hour, both directions, day | 8 | trains/h | App. G, G.4.1 |
| VnSP1 | SP-1 trains per hour, both directions, night | 1.78 | trains/h | App. G, G.4.1 |
| NdirSP1 | SP-1 trains per day, each direction | 68 | trains | App. G, G.1 |
| XOn | Special trackwork, noise adjustment | 6 | dB | App. G, Table G-5 |
| EMBn | Embedded track, noise adjustment | 3 | dB | App. G, Table G-5 |
| XOv100 | Special trackwork, vibration, receptor within 100 ft | 10 | VdB | App. G, Table G-5 |
| XOv200 | Special trackwork, vibration, receptor 100 to 200 ft | 5 | VdB | App. G, Table G-5 |
| MAT | Ballast mat (ballasted track) | -10 | VdB | App. G, Table G-5 |
| SLAB | Floating slab (embedded or tunnel track) | -15 | VdB | App. G, Table G-5 |
| CPLpile | Coupling loss, large masonry building on piles | -10 | VdB | App. G, Table G-5 |
| CPLrow | Coupling loss, 1-2 story masonry (rowhouses) | -7 | VdB | App. G, Table G-5 |
| FLR | Floor-to-floor attenuation, per floor above grade | -2 | VdB | App. G, Table G-5 |
| AMP | Floor resonance amplification, suspended floors | 6 | VdB | App. G, Table G-5 |
| Cat1 | Category 1 vibration criterion (all event classes) | 65 | VdB | App. G, Table G-2; FTA Manual Table 6-3 |
| Cat2occ | Category 2, Occasional Events (applied in App. G) | 75 | VdB | App. G, Table G-2 |
| Cat2freq | Category 2, Frequent Events (more than 70 per day) | 72 | VdB | FTA Manual (2018) Table 6-3. Manual is not in the file; value entered from professional knowledge. Verify. |
| Cat3freq | Category 3, Frequent Events (more than 70 per day) | 75 | VdB | As above. Verify. |
| FreqN | Frequent Events begin above | 70 | events/day | App. G, G.2.2 (Occasional = 30 to 70 per day) |
| Spost | Speed assumed in App. G, Tessier St to Dolan St | 25 | mph | App. G, G.1; DEIS 3.1.1 (posted speed) |
| Sop | Operating speed, Sta. 326+00 to 348+00, Rev. B | 35 | mph | App. B, Sheet B-6; DEIS Table 2-3 |
| SLKthru | Unallocated time, through cycle, each direction | 70 | s | DEIS 2.3.2 |
| SLKshort | Unallocated time, short-turn cycle, per round trip | 120 | s | DEIS 2.3.2 |
| XOcyc | Short-turn cycle added by XO-4 location (c) at 35 mph | 50 | s | App. B, Sheet B-6, note 3(c) |
| TRN | Capital cost of one added trainset | 11.8 | \$ million | DEIS 2.3.2 |
| NTR | Near-track center line to right-of-way line (50 - 7) | 43 | ft | App. B, Sheet B-1, notes 2 and 3 |
| StaRut | Rutledge Street center line | 32900 | ft (sta.) | App. B, Sheet B-6 |
| StaKir | Kirwan Street center line | 34000 | ft (sta.) | App. B, Sheet B-6 |
| StaTes | Tessier Street center line | 31200 | ft (sta.) | App. B, Sheet B-6 |
| Mercer | Mercer Street, distance north of Harlow Avenue | 650 | ft | NBT-PB-07, section 4 |
| DrvKir | New ED driveway on Kirwan St, distance north of Harlow | 260 | ft | NBT-PB-07, section 5 |
| DrvRut | Present ambulance court on Rutledge St, north of stop bar | 210 | ft | App. B, Sheet B-4 |

**Sheet: 2 Service plan**

| 2. Trains per day and per hour under service plan SP-3 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: DEIS Table 2-2 (design year 2045). FTA day is 7:00 a.m. to 10:00 p.m.; the 6:00 - 9:00 a.m. period is split at 7:00. |   |   |   |   |   |   |   |   |
| Period | Hours | Day / night | Through headway (min) | Short-turn headway (min) | Through trains, each direction | Short-turn trains, each direction | Opening-year through headway | Opening-year through trains |
| 5:00 - 6:00 a.m. | 1 | N | 15 | none | 4 | 0 | 15 | 4 |
| 6:00 - 7:00 a.m. | 1 | N | 7.5 | 15 | 8 | 4 | 10 | 6 |
| 7:00 - 9:00 a.m. | 2 | D | 7.5 | 15 | 16 | 8 | 10 | 12 |
| 9:00 a.m. - 3:00 p.m. | 6 | D | 10 | none | 36 | 0 | 10 | 36 |
| 3:00 - 7:00 p.m. | 4 | D | 7.5 | 15 | 32 | 16 | 10 | 24 |
| 7:00 - 10:00 p.m. | 3 | D | 12 | none | 15 | 0 | 12 | 15 |
| 10:00 p.m. - 1:00 a.m. | 3 | N | 15 | none | 12 | 0 | 15 | 12 |
| Total, each direction | 20 |   |   |   | 123 | 28 |   | 109 |
| Results |   |   |   |   |   |   |   |   |
| Through trains per day, each direction | 123 |   |   |   |   |   |   |   |
| Through plus short-turn trains per day, each direction (between the station and XO-4) | 151 |   |   |   |   |   |   |   |
| All trains per day, both directions | 302 |   |   |   |   |   |   |   |
| Day trains per hour, both directions, all trains | 16.4 |   |   |   |   |   |   |   |
| Night trains per hour, both directions, all trains | 6.2222 |   |   |   |   |   |   |   |
| Day trains per hour, both directions, through trains only | 13.2 |   |   |   |   |   |   |   |
| Night trains per hour, both directions, through trains only | 5.3333 |   |   |   |   |   |   |   |
| Peak-hour through trains, both directions | 16 |   |   |   |   |   |   |   |
| Peak-hour trains, both directions, including short turns (at Rutledge Street) | 24 |   |   |   |   |   |   |   |
| Average interval between trains in the peak hour (min), including short turns | 2.5 |   |   |   |   |   |   |   |
| SP-1 trains per day, each direction, as used in App. G | 68 |   |   |   |   |   |   |   |
| Event class on SP-3, each direction, through trains only | Frequent |   |   |   |   |   |   |   |
| Event class in opening year, through trains only, each direction | Frequent |   |   |   |   |   |   |   |
| Each short-turn train passes twice between the station and XO-4 (out and back), counted here once in each direction. Short-turn trains move at 10 mph through the crossover, so including them at line speed is slightly high; sheet 3 tests the result without them. |   |   |   |   |   |   |   |   |
| App. G counts events per direction. On either count SP-3 exceeds 70 per day. |   |   |   |   |   |   |   |   |

**Sheet: 3 Noise**

| 3. Airborne noise: Appendix G method, checked and re-run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ldn = 10 log\[(15/24)10^(Ld/10) + (9/24)10^((Ln+10)/10)\] - 15 log(D/50) + adjustments; Leq = SEL + 10 log N + 20 log(S/50) + 10 log V - 35.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3A. Check that the method reproduces Appendix G (service plan SP-1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rec. | Receptor | Dist. (ft) | Speed (mph) | Adj. (dB) | Day Leq at 50 ft | Night Leq at 50 ft | Ldn (dBA) | App. G Table G-6 | Difference |   |   |   |   |   |
| 1-1 | Gwynns Run Court houses | 88 | 35 | 0 | 55.3432 | 48.8165 | 53.3021 | 53.3 | 0.0021 |   |   |   |   |   |
| 1-4 | 3200 block Harlow Ave (XO-1) | 68 | 35 | 6 | 55.3432 | 48.8165 | 60.9817 | 61 | -0.0183 |   |   |   |   |   |
| 2-4 | 2400 block Harlow Ave (XO-2) | 46 | 35 | 6 | 55.3432 | 48.8165 | 63.528 | 63.5 | 0.028 |   |   |   |   |   |
| 4-2 | EHMC West Pavilion | 80 | 25 | 0 | 52.4206 | 45.8939 | 51.0005 | 51 | 0.0005 |   |   |   |   |   |
| 4-4 | EHMC Women &amp; Infants Pavilion | 60 | 25 | 0 | 52.4206 | 45.8939 | 52.8746 | 52.9 | -0.0254 |   |   |   |   |   |
| 4-9 | Kirwan Row (XO-4, Rev. A) | 110 | 25 | 6 | 52.4206 | 45.8939 | 54.9259 | 54.9 | 0.0259 |   |   |   |   |   |
| 4-10 | Dolan St rowhouses | 72 | 25 | 0 | 52.4206 | 45.8939 | 51.6868 | 51.7 | -0.0132 |   |   |   |   |   |
| All within 0.1 dB of the published values (rounding). The cases below use the same method with SP-3, Rev. B and the tower. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3B. Check of FTA thresholds against Table G-1 (regression of FTA Manual Figure 4-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Existing exposure (dBA) | Moderate | Severe |   | G-1 moderate | G-1 severe |   |   |   |   |   |   |   |   |
|   | 58 | 56.7258 | 62.4316 |   | 56.7 | 62.4 |   |   |   |   |   |   |   |   |
|   | 60 | 57.7919 | 63.3962 |   | 57.8 | 63.4 |   |   |   |   |   |   |   |   |
|   | 62 | 58.9432 | 64.4522 |   | 58.9 | 64.5 |   |   |   |   |   |   |   |   |
|   | 64 | 60.1776 | 65.5946 |   | 60.2 | 65.6 |   |   |   |   |   |   |   |   |
|   | 66 | 61.4932 | 66.8184 |   | 61.5 | 66.8 |   |   |   |   |   |   |   |   |
| 3C. Updated results, service plan SP-3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Receptor and layout | Dist. (ft) | Speed (mph) | Adj. (dB) | Day Leq at 50 ft | Night Leq at 50 ft | Ldn (dBA) | Existing (dBA) | Moderate from | Severe from | Margin over moderate | Margin over severe | Through trains only, Ldn | Result |
| N1 | North Bed Tower: Rev. B as drawn (XO-4 opposite, 35 mph) | 55 | 35 | 6 | 58.4607 | 54.2517 | 66.9526 | 60 | 57.7919 | 63.3962 | 9.1607 | 3.5564 | 66.2016 | Severe impact |
| N2 | North Bed Tower: 25 mph, XO-4 still opposite | 55 | 25 | 6 | 55.5381 | 51.3292 | 64.03 | 60 | 57.7919 | 63.3962 | 6.2381 | 0.6338 | 63.279 | Severe impact |
| N3 | North Bed Tower: 25 mph, XO-4 moved | 55 | 25 | 0 | 55.5381 | 51.3292 | 58.03 | 60 | 57.7919 | 63.3962 | 0.2381 | -5.3662 | 57.279 | Moderate impact |
| N4 | North Bed Tower: as N3 with embedded (paved) track | 55 | 25 | 3 | 55.5381 | 51.3292 | 61.03 | 60 | 57.7919 | 63.3962 | 3.2381 | -2.3662 | 60.279 | Moderate impact |
| N5 | Women &amp; Infants Pavilion: Rev. B (35 mph from Sta. 326+00) | 60 | 35 | 0 | 58.4607 | 54.2517 | 60.3858 | 60 | 57.7919 | 63.3962 | 2.5939 | -3.0104 | 59.6347 | Moderate impact |
| N6 | Women &amp; Infants Pavilion: 25 mph | 60 | 25 | 0 | 55.5381 | 51.3292 | 57.4632 | 60 | 57.7919 | 63.3962 | -0.3287 | -5.933 | 56.7122 | No impact |
| N7 | Women &amp; Infants Pavilion: 25 mph, embedded (paved) track | 60 | 25 | 3 | 55.5381 | 51.3292 | 60.4632 | 60 | 57.7919 | 63.3962 | 2.6713 | -2.933 | 59.7122 | Moderate impact |
| N8 | Women &amp; Infants Pavilion: XO-4 at location (a), 25 mph | 60 | 25 | 6 | 55.5381 | 51.3292 | 63.4632 | 60 | 57.7919 | 63.3962 | 5.6713 | 0.067 | 62.7122 | Severe impact |
| N9 | Kirwan Row: Rev. B (no crossover, 35 mph) | 110 | 35 | 0 | 58.4607 | 54.2517 | 56.4372 | 62 | 58.9432 | 64.4522 | -2.506 | -8.015 | 55.6861 | No impact |
| N10 | Kirwan Row: XO-4 at location (c), 35 mph, standard frogs | 110 | 35 | 6 | 58.4607 | 54.2517 | 62.4372 | 62 | 58.9432 | 64.4522 | 3.494 | -2.015 | 61.6861 | Moderate impact |
| N11 | Kirwan Row: XO-4 at location (c), 25 mph, standard frogs | 110 | 25 | 6 | 55.5381 | 51.3292 | 59.5146 | 62 | 58.9432 | 64.4522 | 0.5714 | -4.9376 | 58.7635 | Moderate impact |
| N12 | Kirwan Row: XO-4 at location (c), 25 mph, frogs with no added noise | 110 | 25 | 0 | 55.5381 | 51.3292 | 53.5146 | 62 | 58.9432 | 64.4522 | -5.4286 | -10.9376 | 52.7635 | No impact |
| N13 | North Bed Tower, Rev. B, tested at the higher existing level (M-6 repaired) | 55 | 35 | 6 | 58.4607 | 54.2517 | 66.9526 | 65 | 60.8253 | 66.1966 | 6.1273 | 0.756 | 66.2016 | Severe impact |
| N14 | Women &amp; Infants, Rev. B, tested at the higher existing level (M-6 repaired) | 60 | 35 | 0 | 58.4607 | 54.2517 | 60.3858 | 65 | 60.8253 | 66.1966 | -0.4395 | -5.8108 | 59.6347 | No impact |
| Existing level 60 dBA is from our monitor NM-1 (sheet 6); 62 dBA at Kirwan Row is App. G site M-8. Sheet 7 explains the M-6 repair used in N13 and N14. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N1 and N13: severe at either existing level. Without the short-turn trains it is still severe at 60 dBA and sits on the severe threshold at 65 dBA. N5 and N14: the Women &amp; Infants result depends on the existing level: moderate at 60 dBA, just below the moderate threshold at the M-6 estimate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| App. G gives the trackwork adjustment for receptors within 200 ft. XO-4 at (b) is more than 200 ft from the Women &amp; Infants Pavilion, so none is applied in N5 to N7. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| N12 and N9: frogs that add no noise are assumed to behave as plain track. App. G does not give a value for low-impact frogs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| None of these cases includes crossing bells, train horns or buildings' interior levels. App. G does not address them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4 Vibration**

| 4. Ground-borne vibration: Appendix G method, checked and re-run |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lv = 85.88 - 1.06 log D - 2.32 (log D)^2 - 0.87 (log D)^3 + 20 log(S/50) + adjustments. Overall level, VdB re 1 micro-inch/s. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4A. Check that the method reproduces Table G-7 (column L is the published value) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Receptor and layout | Dist. (ft) | Speed (mph) | Base at 50 mph | Speed adj. | Coupling | Floor + ampl. | Trackwork | Trackform | Predicted (VdB) | Table G-7 | Difference | Result / check |
| 2-4 | 2400 block Harlow Ave (XO-2) | 46 | 35 | 73.7037 | -3.098 | -7 | 4 | 10 | 0 | 77.6057 | 77.6 | 0.0057 | Reproduced |
| 4-2 | EHMC West Pavilion | 80 | 25 | 69.4638 | -6.0206 | -10 | 4 | 0 | 0 | 57.4432 | 57.4 | 0.0432 | Reproduced |
| 4-4 | EHMC Women &amp; Infants Pavilion | 60 | 25 | 71.7684 | -6.0206 | -10 | 4 | 0 | 0 | 59.7478 | 59.7 | 0.0478 | Reproduced |
| 4-5 | EHMC Brandt Research Building | 60 | 25 | 71.7684 | -6.0206 | -10 | 0 | 0 | 0 | 55.7478 | 55.7 | 0.0478 | Reproduced |
| 4-7 | EHMC Imaging Pavilion | 85 | 25 | 68.9494 | -6.0206 | -10 | 0 | 0 | 0 | 52.9288 | 52.9 | 0.0288 | Reproduced |
| 4-9 | Kirwan Row (XO-4, Rev. A) | 110 | 25 | 66.6469 | -6.0206 | -7 | 4 | 5 | 0 | 62.6263 | 62.6 | 0.0263 | Reproduced |
| 4B. Brandt Research Building, basement instrument floor |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Receptor and layout | Dist. (ft) | Speed (mph) | Base at 50 mph | Speed adj. | Coupling | Floor + ampl. | Trackwork | Trackform | Predicted (VdB) | Criterion | Difference | Result / check |
| V1 | Rev. B as drawn: XO-4 opposite, 35 mph, ballasted | 60 | 35 | 71.7684 | -3.098 | -10 | 0 | 10 | 0 | 68.6704 | 41.7306 | 26.9398 | Not shown to meet 3.1 um/s; exceeds Category 1 (65) |
| V2 | XO-4 moved to (c), 35 mph, ballasted | 60 | 35 | 71.7684 | -3.098 | -10 | 0 | 0 | 0 | 58.6704 | 41.7306 | 16.9398 | Not shown to meet 3.1 um/s |
| V3 | XO-4 moved to (c), 25 mph, ballasted | 60 | 25 | 71.7684 | -6.0206 | -10 | 0 | 0 | 0 | 55.7478 | 41.7306 | 14.0173 | Not shown to meet 3.1 um/s |
| V4 | XO-4 moved to (c), 25 mph, ballast mat | 60 | 25 | 71.7684 | -6.0206 | -10 | 0 | 0 | -10 | 45.7478 | 41.7306 | 4.0173 | Not shown to meet 3.1 um/s |
| V5 | XO-4 moved to (c), 25 mph, floating slab: RECOMMENDED | 60 | 25 | 71.7684 | -6.0206 | -10 | 0 | 0 | -15 | 40.7478 | 41.7306 | -0.9827 | Below 3.1 um/s limit overall |
| V6 | XO-4 left at (b), 35 mph, floating slab | 60 | 35 | 71.7684 | -3.098 | -10 | 0 | 10 | -15 | 53.6704 | 41.7306 | 11.9398 | Not shown to meet 3.1 um/s |
| V7 | XO-4 left at (b), 25 mph, floating slab | 60 | 25 | 71.7684 | -6.0206 | -10 | 0 | 10 | -15 | 50.7478 | 41.7306 | 9.0173 | Not shown to meet 3.1 um/s |
| V8 | V5 without the 10 VdB pile coupling credit (sensitivity) | 60 | 25 | 71.7684 | -6.0206 | 0 | 0 | 0 | -15 | 50.7478 | 41.7306 | 9.0173 | Not shown to meet 3.1 um/s |
| V9 | V1 without the 10 VdB pile coupling credit (sensitivity) | 60 | 35 | 71.7684 | -3.098 | 0 | 0 | 10 | 0 | 78.6704 | 65 | 13.6704 | Exceeds Category 1 (65) |
| V10 | Alternative 3 tunnel as published, 25 mph (Table G-8) | 62 | 25 |   |   |   |   |   |   | 52.5 | 41.7306 | 10.7694 | Not shown to meet 3.1 um/s |
| 4C. Other receptors, Frequent Events criteria |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Receptor and layout | Dist. (ft) | Speed (mph) | Base at 50 mph | Speed adj. | Coupling | Floor + ampl. | Trackwork | Trackform | Predicted (VdB) | Criterion | Difference | Result / check |
| V11 | North Bed Tower, level 2 patient rooms: Rev. B as drawn | 55 | 35 | 72.4222 | -3.098 | -10 | 4 | 10 | 0 | 73.3242 | 72 | 1.3242 | Impact |
| V12 | North Bed Tower: XO-4 moved, 25 mph, floating slab | 55 | 25 | 72.4222 | -6.0206 | -10 | 4 | 0 | -15 | 45.4016 | 72 | -26.5984 | No impact |
| V13 | Women &amp; Infants Pavilion: Rev. B as drawn | 60 | 35 | 71.7684 | -3.098 | -10 | 4 | 0 | 0 | 62.6704 | 72 | -9.3296 | No impact |
| V14 | Imaging Pavilion, ground-floor magnets: Rev. B as drawn | 85 | 35 | 68.9494 | -3.098 | -10 | 0 | 0 | 0 | 55.8514 | 65.8827 | -10.0313 | No impact |
| V15 | Kirwan Row: XO-4 at (c), 35 mph, standard frogs | 110 | 35 | 66.6469 | -3.098 | -7 | 4 | 5 | 0 | 65.5488 | 72 | -6.4512 | No impact |
| V16 | Kirwan Row: XO-4 at (c), 25 mph, standard frogs | 110 | 25 | 66.6469 | -6.0206 | -7 | 4 | 5 | 0 | 62.6263 | 72 | -9.3737 | No impact |
| V17 | Women &amp; Infants Pavilion: XO-4 at (a), 25 mph | 60 | 25 | 71.7684 | -6.0206 | -10 | 4 | 10 | 0 | 69.7478 | 72 | -2.2522 | No impact |
| 4D. Construction: vibratory roller at the Brandt Research Building |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Item (source) | Value | Unit |   |   |   |   |   |   |   |   |   |   |
|   | Source level at 25 ft (Table G-9) | 94 | VdB |   |   |   |   |   |   |   |   |   |   |
|   | Distance, excavation edge to building (Table G-10) | 48 | ft |   |   |   |   |   |   |   |   |   |   |
|   | Level outside building: Lv(25) - 30 log(D/25), as in G.6 | 85.501 | VdB |   |   |   |   |   |   |   |   |   |   |
|   | Less pile coupling credit (Table G-5) | 75.501 | VdB |   |   |   |   |   |   |   |   |   |   |
| Instrument limits apply to each one-third octave band; these are overall levels. An overall level at or below the limit means every band is at or below it. An overall level above the limit does not prove that any band exceeds it; a Detailed Assessment is needed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V5 leaves about 1 VdB, before existing background is added. Our March 2023 survey found 2.9 of the 3.1 um/s allowance already used by day at 12.5 Hz in one position. V5 is a screening result, not a demonstration. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V8, V9: the instrument floor is a slab on grade isolated from the piled frame (building inventory, rev. 14). The 10 VdB credit that App. G gives for a piled building may not apply to it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Distances are horizontal and to the facade, as in App. G. Basement depth and the instruments' distance behind the facade are ignored, which is conservative. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 5 Equipment**

| 5. Vibration and magnetic limits of sensitive equipment |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: building and sensitive equipment inventory, rev. 14 (2 September 2026). Release class A entries only. Rooms, asset numbers and values are left out. |   |   |   |   |   |   |   |   |   |
| Micrometre-to-micro-inch conversion: 1 micro-inch/s = | 0.0254 | um/s |   |   |   |   |   |   |   |
| Equipment | Building | Floor | Limit (um/s rms, one-third octave) | Limit (VdB) | Predicted, Rev. B (V1 / V14), overall | Predicted, recommended layout, overall | AC magnetic limit (mG p-p) | DC drift limit (mG p-p) | Remark |
| Cryo transmission electron microscope, 300 kV | Brandt Research | Basement | 3.1 | 41.7306 | 68.6704 | 40.7478 | 0.3 | 0.5 | Daytime background 2.9 um/s at 12.5 Hz (March 2023) |
| Aberration-corrected scanning transmission electron microscope | Brandt Research | Basement | 3.1 | 41.7306 | 68.6704 | 40.7478 | 0.2 | 0.5 | No active isolation |
| Cryo transmission electron microscope, 200 kV | Brandt Research | Basement | 6.3 | 47.8901 | 68.6704 | 40.7478 | 0.3 | 1 |   |
| Transmission electron microscope, 120 kV | Brandt Research | Basement | 6.3 | 47.8901 | 68.6704 | 40.7478 | 1 | 1 |   |
| Focused ion beam / scanning electron microscope | Brandt Research | Basement | 6.3 | 47.8901 | 68.6704 | 40.7478 | 1 | 2 |   |
| Atomic force microscopes (2) | Brandt Research | Basement | 6.3 | 47.8901 | 68.6704 | 40.7478 | -- | -- | Active isolation tables |
| Field-emission scanning electron microscope | Brandt Research | Basement | 12.5 | 53.8415 | 68.6704 | 40.7478 | 2 | 2 |   |
| NMR spectrometer, 600 MHz | Brandt Research | Level 4 | 25 | 59.8621 | 68.6704 | 40.7478 | 2 | 1 |   |
| NMR spectrometer, 800 MHz | Brandt Research | Level 4 | 25 | 59.8621 | 68.6704 | 40.7478 | 2 | 0.7 | Vendor requires re-survey if rail is added within 100 m |
| MRI 3.0 T, clinical (2) | Imaging Pavilion | Ground | 50 | 65.8827 | 55.8514 | 37.9288 | -- | 5 | Vendor requires site evaluation for DC traction within 100 m |
| MRI 3.0 T, research | Imaging Pavilion | Ground | 50 | 65.8827 | 55.8514 | 37.9288 | -- | 3 | 26 ft behind the Harlow facade |
| MRI 1.5 T | Imaging Pavilion | Ground | 100 | 71.9033 | 55.8514 | 37.9288 | -- | 10 |   |
| Background at the 300 kV position (2.9 um/s), in VdB | 2.9 | um/s |   | 41.1513 |   |   |   |   |   |
| Number of entries with limit at or below 6.3 um/s | 6 |   |   |   |   |   |   |   |   |
| 3.1 um/s is the value of the VC-E curve. Only two instruments carry that limit; the rest range from 6.3 to 100 um/s. |   |   |   |   |   |   |   |   |   |
| Level 4 NMR: three floors at -2 VdB and +6 VdB amplification (App. G, Table G-5) cancel. Imaging Pavilion magnets are 300 ft or more from XO-4 at location (b), so no trackwork adjustment applies. |   |   |   |   |   |   |   |   |   |

**Sheet: 6 NM-1**

| 6. Existing noise from monitor NM-1, Lot F south fence |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Hourly LAeq, 31 August to 27 September 2026, as supplied by Environmental Health &amp; Safety. Monitor is 55 ft from the planned near track, on the line of the tower facade. |   |   |   |   |   |   |   |   |   |
| Date | Day | Hour | LAeq,1h | Flag | Night (+10) | 10^(L/10) | Before site work, unflagged | Result | Ldn (dBA) |
| 2026-08-31 | Mon | 0 | 51.3 |   | 10 | 1,348,962.88 | 1 | All four weeks (the 64 dBA reported to us) | 63.9864 |
| 2026-08-31 | Mon | 1 | 51 |   | 10 | 1,258,925.41 | 1 | 31 Aug - 13 Sep, before site work, generator and helicopter hours removed: USED | 59.7029 |
| 2026-08-31 | Mon | 2 | 49.7 |   | 10 | 933254 | 1 | 31 Aug - 13 Sep, nothing removed | 59.8526 |
| 2026-08-31 | Mon | 3 | 50 |   | 10 | 1000000 | 1 | As used, working weekdays only (no weekend, no 7 September holiday) | 59.7999 |
| 2026-08-31 | Mon | 4 | 50.4 |   | 10 | 1,096,478.20 | 1 | 14 - 27 Sep, after site work began, weekdays | 67.2501 |
| 2026-08-31 | Mon | 5 | 52.1 |   | 10 | 1,621,810.10 | 1 | Hours used in the adopted figure | 332 |
| 2026-08-31 | Mon | 6 | 54.2 |   | 10 | 2,630,267.99 | 1 |   |   |
| 2026-08-31 | Mon | 7 | 56.5 |   | 0 | 446684 | 1 |   |   |
| 2026-08-31 | Mon | 8 | 58.7 |   | 0 | 741310 | 1 | Site mobilization and paving demolition began 14 September (station log), so |   |
| 2026-08-31 | Mon | 9 | 57.4 |   | 0 | 549541 | 1 | the later record measures our own construction, not the existing condition. |   |
| 2026-08-31 | Mon | 10 | 57.4 |   | 0 | 549541 | 1 | Rain hours (12 Sep, flag R) are retained; they do not change the rounded result. |   |
| 2026-08-31 | Mon | 11 | 57.8 |   | 0 | 602560 | 1 | The monitor was set up for permit CN-26-0418, not for this purpose. It is a Class 1 |   |
| 2026-08-31 | Mon | 12 | 59 |   | 0 | 794328 | 1 | meter, calibrated 11 August 2026, free field, 5 ft above grade. |   |
| 2026-08-31 | Mon | 13 | 58.2 |   | 0 | 660693 | 1 | The station log puts the Women &amp; Infants facade 290 ft west, in the same distance |   |
| 2026-08-31 | Mon | 14 | 57.8 |   | 0 | 602560 | 1 | class from the roadway. It is nearer the Rutledge signal, so may be louder. |   |
| 2026-08-31 | Mon | 15 | 56.9 |   | 0 | 489779 | 1 |   |   |
| 2026-08-31 | Mon | 16 | 58 |   | 0 | 630957 | 1 |   |   |
| 2026-08-31 | Mon | 17 | 58.7 |   | 0 | 741310 | 1 |   |   |
| 2026-08-31 | Mon | 18 | 57.7 |   | 0 | 588844 | 1 |   |   |
| 2026-08-31 | Mon | 19 | 56.7 |   | 0 | 467735 | 1 |   |   |
| 2026-08-31 | Mon | 20 | 55.7 |   | 0 | 371535 | 1 |   |   |
| 2026-08-31 | Mon | 21 | 55.6 |   | 0 | 363078 | 1 |   |   |
| 2026-08-31 | Mon | 22 | 53.5 |   | 10 | 2,238,721.14 | 1 |   |   |
| 2026-08-31 | Mon | 23 | 52.6 |   | 10 | 1,819,700.86 | 1 |   |   |
| 2026-09-01 | Tue | 0 | 51.6 |   | 10 | 1,445,439.77 | 1 |   |   |
| 2026-09-01 | Tue | 1 | 51.4 |   | 10 | 1,380,384.26 | 1 |   |   |
| 2026-09-01 | Tue | 2 | 50 |   | 10 | 1000000 | 1 |   |   |
| 2026-09-01 | Tue | 3 | 49.5 |   | 10 | 891251 | 1 |   |   |
| 2026-09-01 | Tue | 4 | 49.2 |   | 10 | 831764 | 1 |   |   |
| 2026-09-01 | Tue | 5 | 53.4 |   | 10 | 2,187,761.62 | 1 |   |   |
| 2026-09-01 | Tue | 6 | 53.8 |   | 10 | 2,398,832.92 | 1 |   |   |
| 2026-09-01 | Tue | 7 | 57.8 |   | 0 | 602560 | 1 |   |   |
| 2026-09-01 | Tue | 8 | 59.2 |   | 0 | 831764 | 1 |   |   |
| 2026-09-01 | Tue | 9 | 58.6 |   | 0 | 724436 | 1 |   |   |
| 2026-09-01 | Tue | 10 | 57.5 |   | 0 | 562341 | 1 |   |   |
| 2026-09-01 | Tue | 11 | 57.3 |   | 0 | 537032 | 1 |   |   |
| 2026-09-01 | Tue | 12 | 57.6 |   | 0 | 575440 | 1 |   |   |
| 2026-09-01 | Tue | 13 | 58.2 |   | 0 | 660693 | 1 |   |   |
| 2026-09-01 | Tue | 14 | 58.3 |   | 0 | 676083 | 1 |   |   |
| 2026-09-01 | Tue | 15 | 58 |   | 0 | 630957 | 1 |   |   |
| 2026-09-01 | Tue | 16 | 59.7 |   | 0 | 933254 | 1 |   |   |
| 2026-09-01 | Tue | 17 | 58.7 |   | 0 | 741310 | 1 |   |   |
| 2026-09-01 | Tue | 18 | 56.8 |   | 0 | 478630 | 1 |   |   |
| 2026-09-01 | Tue | 19 | 56.2 |   | 0 | 416869 | 1 |   |   |
| 2026-09-01 | Tue | 20 | 56.9 |   | 0 | 489779 | 1 |   |   |
| 2026-09-01 | Tue | 21 | 55.6 |   | 0 | 363078 | 1 |   |   |
| 2026-09-01 | Tue | 22 | 53.7 |   | 10 | 2,344,228.82 | 1 |   |   |
| 2026-09-01 | Tue | 23 | 52 |   | 10 | 1,584,893.19 | 1 |   |   |
| 2026-09-02 | Wed | 0 | 51.3 |   | 10 | 1,348,962.88 | 1 |   |   |
| 2026-09-02 | Wed | 1 | 50.5 |   | 10 | 1,122,018.45 | 1 |   |   |
| 2026-09-02 | Wed | 2 | 50.2 |   | 10 | 1,047,128.55 | 1 |   |   |
| 2026-09-02 | Wed | 3 | 50.5 |   | 10 | 1,122,018.45 | 1 |   |   |
| 2026-09-02 | Wed | 4 | 50.9 |   | 10 | 1,230,268.77 | 1 |   |   |
| 2026-09-02 | Wed | 5 | 51.3 |   | 10 | 1,348,962.88 | 1 |   |   |
| 2026-09-02 | Wed | 6 | 54.7 |   | 10 | 2,951,209.23 | 1 |   |   |
| 2026-09-02 | Wed | 7 | 58.5 |   | 0 | 707946 | 1 |   |   |
| 2026-09-02 | Wed | 8 | 58.2 |   | 0 | 660693 | 1 |   |   |

… (615 more rows in the original file)

**Sheet: 7 Site M-6**

| 7. PRTA site M-6 with the water main repair hours replaced |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| App. G Table G-3 records a City water main repair, 21:00 to 04:30, with a pavement breaker and vacuum truck, on the night used for the existing level of 71 dBA. |   |   |   |   |   |   |
| Hour | M-6 LAeq (Table G-4) | Repair under way | NM-1 LAeq, same hour (sheet 6, adopted hours) | M-6 minus NM-1 | M-6 as repaired | Night (+10) |
| 0 | 66.6 | yes | 51.6298 | 14.9702 | 56.5576 | 10 |
| 1 | 66.1 | yes | 50.7426 | 15.3574 | 55.6703 | 10 |
| 2 | 65.8 | yes | 49.944 | 15.856 | 54.8717 | 10 |
| 3 | 64.9 | yes | 49.724 | 15.176 | 54.6517 | 10 |
| 4 | 60.7 | yes | 50.659 | 10.041 | 55.5868 | 10 |
| 5 | 56.6 | no | 52.3137 | 4.2863 | 56.6 | 10 |
| 6 | 58.1 | no | 53.7514 | 4.3486 | 58.1 | 10 |
| 7 | 62.3 | no | 57.0361 | 5.2639 | 62.3 | 0 |
| 8 | 63.6 | no | 58.2593 | 5.3407 | 63.6 | 0 |
| 9 | 62.9 | no | 57.4977 | 5.4023 | 62.9 | 0 |
| 10 | 62.4 | no | 57.2291 | 5.1709 | 62.4 | 0 |
| 11 | 62.2 | no | 57.2918 | 4.9082 | 62.2 | 0 |
| 12 | 62.6 | no | 57.7998 | 4.8002 | 62.6 | 0 |
| 13 | 62.5 | no | 57.8448 | 4.6552 | 62.5 | 0 |
| 14 | 62.8 | no | 57.9905 | 4.8095 | 62.8 | 0 |
| 15 | 63.3 | no | 57.9994 | 5.3006 | 63.3 | 0 |
| 16 | 63.9 | no | 58.7937 | 5.1063 | 63.9 | 0 |
| 17 | 63.7 | no | 58.3015 | 5.3985 | 63.7 | 0 |
| 18 | 62.7 | no | 57.48 | 5.22 | 62.7 | 0 |
| 19 | 61.5 | no | 56.9037 | 4.5963 | 61.5 | 0 |
| 20 | 60.4 | no | 56.1636 | 4.2364 | 60.4 | 0 |
| 21 | 64.6 | yes | 55.2343 | 9.3657 | 60.1621 | 0 |
| 22 | 66.3 | yes | 53.5234 | 12.7766 | 58.4512 | 10 |
| 23 | 66.9 | yes | 52.5469 | 14.3531 | 57.4747 | 10 |
|   | Ldn as published | 70.9519 |   |   |   |   |
| Offset | 4.9277 | mean difference in the 16 unaffected hours |   |   |   |   |
|   | Ldn with repair hours replaced | 64.563 |   |   |   |   |
| An estimate, not a measurement: it carries NM-1's night pattern to M-6 at the difference seen in unaffected hours, and the two records are eight months apart. Its purpose is to test how far the noise findings depend on the existing level. |   |   |   |   |   |   |

**Sheet: 8 Traffic**

| 8. Rutledge Street eastbound left turn, and volumes diverted from Kirwan Street |   |   |   |
|---|---|---|---|
| Source: App. C tabs C-1, C-3, C-4, C-5. Delay recomputed with the HCM control delay equation, T = 0.25 h, k = 0.5, I = 1. |   |   |   |
| Item | AM peak | PM peak | Source or note |
| 8A. As published, Build 2045 (Alternative 2), int. 303 EBL |   |   |   |
| Volume (vph) | 232 | 198 | C-3, C-4 |
| v/c | 1.13 | 1.04 | C-3, C-4 |
| Control delay (s) | 155.2 | 128.3 | C-3, C-4 (LOS F both) |
| 95th percentile queue (ft) | 397 | 249 | C-3, C-4; flagged \~ and # |
| Turn bay storage (ft) | 225 | 225 | C-3; Sheet B-4 |
| Queue beyond the bay (ft) | 172 | 24 |   |
| Cycle (s) | 120 | 120 | C-1 |
| Intersection delay as a whole (s) | 41.9 | 38.5 | C-2 (LOS D) |
| Implied capacity (vph) | 205.31 | 190.385 | volume / (v/c) |
| Saturation flow assumed (vph) | 1770 | 1770 | Our assumption; fits published delay |
| Implied effective green / cycle | 0.116 | 0.1076 |   |
| Delay recomputed (s) | 155.185 | 129.671 | Within 1.5 s of published; difference is rounding of v/c |
| 8B. Where the volume comes from |   |   |   |
| No-Build volume, same movement (vph) | 148 | 134 | C-3, C-4 |
| Left turns diverted from Kirwan Street (vph) | 84 | 64 | C-5 |
| Sum (vph) | 232 | 198 | Agrees with row 6 |
| 8C. Same green time, Kirwan Street left turn kept |   |   |   |
| v/c | 0.7209 | 0.7038 |   |
| Delay (s) | 70.7531 | 71.2904 | LOS E: still slow, but under capacity |
| Queue, approx. (ft) | 148 | 136.913 | Scaled from the WBL row at the same cycle (about 1 ft per vph). Inside the 225 ft bay |
| 8D. Tower trips that Appendix C leaves out |   |   |   |
| Net new trips in | 132 | 62 | NBT-PB-07 section 6 (TIS-24-052) |
| Net new trips out | 54 | 139 | as above |
| Total | 186 | 201 |   |
| Share assigned to Kirwan Street | 0.65 | 0.65 | as above |
| Inbound trips on Kirwan Street | 85.8 | 40.3 |   |
| Share of present inbound Kirwan traffic that arrives by the eastbound left | 0.4516 | 0.4354 | No-Build EBL / (EBL + WBR + NBT), int. 304. Our assumption for the tower |
| Added eastbound lefts (vph) | 38.7484 | 17.5456 |   |
| Rutledge EBL v/c if these are also diverted | 1.3187 | 1.1322 | Sensitivity only; not stated in the letter |
| 8E. Diverted volumes not carried through |   |   |   |
| Int. 306 (Rutledge / Mercer) NBT + NBR, No-Build | 400 | 376 | C-3. Vehicles turning left at Rutledge to reach Kirwan must pass here |
| Int. 306 NBT + NBR, Build | 400 | 376 | Unchanged, although 84 (AM) vehicles are sent north on Rutledge |
| Int. 303 WBT, Build (= No-Build x 0.94) | 501 | 627 | C-3, C-4 |
| Southbound Kirwan traffic sent west through int. 303 (SBL + SBT) | 76 | 105 | C-5. Not added to the 303 WBT volume |

**Sheet: 9 EMS**

| 9. Direction of approach of ambulances, third quarter 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts from sheet 9b. Cancelled and diverted runs and repeated records are removed. |   |   |   |   |   |   |
| Approach | Arrived, unique | Share | Priority 1 | Share | Weekdays 07:30-08:30 | Share |
| From the west on Harlow | 2054 | 0.3821 | 421 | 0.3693 | 49 | 0.3684 |
| From the east on Harlow | 1523 | 0.2833 | 336 | 0.2947 | 39 | 0.2932 |
| From the south on Rutledge | 952 | 0.1771 | 206 | 0.1807 | 24 | 0.1805 |
| From the north on Rutledge | 792 | 0.1473 | 163 | 0.143 | 20 | 0.1504 |
| Not recorded | 55 | 0.0102 | 14 | 0.0123 | 1 | 0.0075 |
| Total | 5376 | 1 | 1140 | 1 | 133 | 1 |
| Records in the log | 5681 |   |   |   |   |   |
| Repeated records removed | 17 |   |   |   |   |   |
| Cancelled or diverted | 288 |   |   |   |   |   |
| Arrivals per day (92 days) | 58.4348 |   |   |   |   |   |
| West on Harlow plus south on Rutledge | 0.5592 |   |   |   |   |   |
| The share from the west is stable: it stays between 37 and 39 percent in each month and for Priority 1 runs. |   |   |   |   |   |   |
| The weekday peak-hour sample is small (133 arrivals in the quarter) and is shown only as a check. |   |   |   |   |   |   |

**Sheet: 9b EMS log**

| 9b. Ambulance arrivals log, third quarter 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| As supplied by the dispatch desk. Unit numbers omitted. Column G marks the first record of each run as 1 and repeats as 0. |   |   |   |   |   |   |
| Run | Arrival time | Service | Priority | Approach | Disposition | First record |
| 26-418200 | 2026-07-01 00:20 | PRIVATE | 2 | W-HARLOW | CANCELLED | 1 |
| 26-418201 | 2026-07-01 00:35 | BCFD | 1 | E-HARLOW | ARRIVED | 1 |
| 26-418202 | 2026-07-01 00:53 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418203 | 2026-07-01 02:06 | PRIVATE | 3 | E-HARLOW | ARRIVED | 1 |
| 26-418204 | 2026-07-01 02:13 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418205 | 2026-07-01 02:44 | BCFD | 2 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418206 | 2026-07-01 03:25 | BCFD | 1 | E-HARLOW | ARRIVED | 1 |
| 26-418207 | 2026-07-01 03:51 | COUNTY | 3 | W-HARLOW | ARRIVED | 1 |
| 26-418208 | 2026-07-01 04:16 | BCFD | 2 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418209 | 2026-07-01 06:48 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418210 | 2026-07-01 06:56 | BCFD | 1 | W-HARLOW | ARRIVED | 1 |
| 26-418211 | 2026-07-01 06:58 | PRIVATE | 3 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418212 | 2026-07-01 07:05 | BCFD | 2 | E-HARLOW | ARRIVED | 1 |
| 26-418213 | 2026-07-01 07:31 | BCFD | 1 | W-HARLOW | ARRIVED | 1 |
| 26-418214 | 2026-07-01 07:42 | COUNTY | 2 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418215 | 2026-07-01 07:56 | BCFD | 1 | E-HARLOW | ARRIVED | 1 |
| 26-418216 | 2026-07-01 08:25 | BCFD | 1 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418217 | 2026-07-01 08:33 | BCFD | 3 | W-HARLOW | ARRIVED | 1 |
| 26-418218 | 2026-07-01 08:42 | BCFD | 2 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418219 | 2026-07-01 08:49 | BCFD | 3 | E-HARLOW | ARRIVED | 1 |
| 26-418220 | 2026-07-01 09:07 | BCFD | 2 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418221 | 2026-07-01 09:52 | BCFD | 3 | E-HARLOW | ARRIVED | 1 |
| 26-418222 | 2026-07-01 10:11 | BCFD | 1 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418223 | 2026-07-01 10:24 | BCFD | 1 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418224 | 2026-07-01 10:28 | BCFD | 1 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418225 | 2026-07-01 10:49 | PRIVATE | 3 | W-HARLOW | ARRIVED | 1 |
| 26-418226 | 2026-07-01 11:13 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418227 | 2026-07-01 11:13 | BCFD | 2 | E-HARLOW | ARRIVED | 1 |
| 26-418228 | 2026-07-01 11:36 | INTERFACILITY | 3 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418229 | 2026-07-01 11:41 | BCFD | 3 | W-HARLOW | ARRIVED | 1 |
| 26-418230 | 2026-07-01 12:00 | BCFD | 3 | W-HARLOW | ARRIVED | 1 |
| 26-418231 | 2026-07-01 12:19 | INTERFACILITY | 1 | W-HARLOW | ARRIVED | 1 |
| 26-418232 | 2026-07-01 12:51 | PRIVATE | 3 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418233 | 2026-07-01 13:22 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418234 | 2026-07-01 13:43 | BCFD | 3 | W-HARLOW | ARRIVED | 1 |
| 26-418235 | 2026-07-01 13:55 | PRIVATE | 3 | E-HARLOW | ARRIVED | 1 |
| 26-418236 | 2026-07-01 14:05 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418237 | 2026-07-01 14:06 | BCFD | 1 | E-HARLOW | ARRIVED | 1 |
| 26-418238 | 2026-07-01 14:27 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418239 | 2026-07-01 14:46 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418240 | 2026-07-01 14:55 | BCFD | 3 | E-HARLOW | ARRIVED | 1 |
| 26-418241 | 2026-07-01 14:56 | PRIVATE | 2 | E-HARLOW | ARRIVED | 1 |
| 26-418242 | 2026-07-01 15:20 | INTERFACILITY | 1 | W-HARLOW | ARRIVED | 1 |
| 26-418243 | 2026-07-01 15:26 | BCFD | 2 | E-HARLOW | ARRIVED | 1 |
| 26-418244 | 2026-07-01 15:35 | BCFD | 1 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418245 | 2026-07-01 16:02 | COUNTY | 1 | W-HARLOW | ARRIVED | 1 |
| 26-418246 | 2026-07-01 16:17 | INTERFACILITY | 2 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418247 | 2026-07-01 16:27 | BCFD | 3 | E-HARLOW | ARRIVED | 1 |
| 26-418248 | 2026-07-01 16:41 | BCFD | 1 | E-HARLOW | ARRIVED | 1 |
| 26-418249 | 2026-07-01 17:01 | BCFD | 2 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418250 | 2026-07-01 17:06 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418251 | 2026-07-01 17:11 | INTERFACILITY | 3 | S-RUTLEDGE | ARRIVED | 1 |
| 26-418252 | 2026-07-01 17:16 | BCFD | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418253 | 2026-07-01 17:25 | PRIVATE | 2 | W-HARLOW | ARRIVED | 1 |
| 26-418254 | 2026-07-01 17:28 | BCFD | 1 | E-HARLOW | ARRIVED | 1 |
| 26-418255 | 2026-07-01 17:35 | PRIVATE | 3 | N-RUTLEDGE | ARRIVED | 1 |
| 26-418256 | 2026-07-01 18:02 | INTERFACILITY | 2 | W-HARLOW | ARRIVED | 1 |

… (5,624 more rows in the original file)

**Sheet: 10 Geometry**

| 10. Distances |   |   |   |   |
|---|---|---|---|---|
| Setbacks are field-measured, March 2025 (inventory rev. 14). Near track is 43 ft from the right-of-way line. |   |   |   |   |
| Building | Setback from R/W (ft) | Near track to R/W (ft) | Near track to facade (ft) | Check |
| West Pavilion | 37 | 43 | 80 | App. G and Sheet B-3: 80 ft |
| Women &amp; Infants Pavilion | 17 | 43 | 60 | App. G and Sheet B-4: 60 ft |
| Merrick Chapel | 48 | 43 | 91 | App. G: 91 ft |
| School of Nursing | 140 | 43 | 183 | App. G: 183 ft |
| Brandt Research Building | 17 | 43 | 60 | App. G and Sheet B-4: 60 ft |
| Imaging Pavilion | 42 | 43 | 85 | App. G and Sheet B-4: 85 ft |
| House Staff Residence | 230 | 43 | 273 | App. G: 273 ft |
| North Bed Tower, Harlow facade | 12 | 43 | 55 | Not in App. G. NM-1 stands on this line: 55 ft |
| Stationing | From (ft) | To (ft) | Length / gap (ft) | Source |
| Tower facade: starts 150 ft east of Rutledge center line, 400 ft long | 33050 | 33450 | 400 | NBT-PB-07 section 1: Sta. 330+50 to 334+50 |
| XO-4, Rev. B, location (b) | 33160 | 33340 | 180 | Sheet B-6. Lies wholly within the tower frontage |
| Is XO-4 (b) within the tower frontage? | Yes |   |   |   |
| Women &amp; Infants Pavilion, east end, to XO-4 (b) | 32760 | 33160 | 400 | Table G-6; over 200 ft |
| XO-4 (b) to Imaging Pavilion, west end | 33340 | 33640 | 300 | Table G-6; over 200 ft |
| Imaging Pavilion, east end, to the PRTA-optioned lot | 33860 | 34250 | 390 | Lot scaled from Sheet B-5 |
| The same, in meters |   |   | 118.872 | Over the 100 m in the vendor guide |
| Ballasted reach, Rutledge crossing to Kirwan St | 32940 | 34000 | 1060 | Sheet B-2 |
| Ballasted reach, station platforms to Rutledge crossing | 32340 | 32860 | 520 | Sheet B-2 |
| 100 m in feet |   |   | 328.084 |   |
| Imaging: near track to far wall (building depth scaled, 129 ft) | 85 | 129 | 214 | Sheet B-4; footprints not field verified. Under 328 ft |
| Brandt Research: near track to far wall (depth scaled, 139 ft) | 60 | 139 | 199 | as above |
| Research MRI to near track (85 + 26 ft) | 85 | 26 | 111 | Inventory rev. 14 |
| Ambulance route from Rutledge / Harlow to the new Kirwan St driveway | Feet | Miles |   | Note |
| Direct: east on Harlow, left at Kirwan | 1360 | 0.2576 |   | Needs the present signal and full movements |
| With the median closed: Rutledge, Mercer, Kirwan | 2140 | 0.4053 |   | Two more signals (ints. 306 and 307) |
| Added distance | 780 | 0.1477 |   |   |
| DEIS detour during the Rutledge St closure, from Rutledge / Harlow | Feet | Miles |   | Note |
| Kirwan, Mercer, then south on Rutledge to the ambulance court | 3290 | 0.6231 |   |   |
| Less the direct approach | 3080 | 0.5833 |   | DEIS 3.11.2 says about 0.6 mile: confirms the route depends on Kirwan between Harlow and Mercer |
| TPSS-5 taking | Value | Unit |   | Source |
| Length along Harlow (Sta. 337+00 to 337+60) | 60 | ft |   | Sheet B-6 |
| Depth, right-of-way line to building face | 42 | ft |   | Inventory: Imaging Pavilion setback; Sheet B-4 |
| Area | 0.0579 | acre |   | Sheets B-4 and B-6 state 0.06 acre. The parcel fills the whole setback |
| Table 3-3 right-of-way total with Segment 4 corrected | 4.16 | acre |   | Table 3-3 states 4.1 acres and none in Segment 4 |

… (3 more sheets in the original file: 11 Closures, 12 Run time, 13 Figure register)

## EHMC\_Crosstown\_DEIS\_Comment\_Letter.docx

[Open the file](output/EHMC_Crosstown_DEIS_Comment_Letter.docx) · Word document, 176 KB

**ELLICOTT HILL MEDICAL CENTER**

Office of the President \| 1300 Harlow Avenue, Baltimore, Maryland

November \_\_\_, 2026

*By e-mail to environmental@patapscotransit.org, subject line “PRTA-CLR-2026-01”*

Pedro McDonald, PE

Project Director

Patapsco Regional Transit Authority

400 Canning Street, Baltimore, MD 21202

**Re: Crosstown Light Rail Project, Draft Environmental Impact Statement (September 2026)  
Docket PRTA-CLR-2026-01: Comments of Ellicott Hill Medical Center**

Dear Mr. McDonald:

Ellicott Hill Medical Center submits these comments on the Draft Environmental Impact Statement (DEIS) as the operator of the hospital, emergency department, and research and outpatient buildings on both sides of Harlow Avenue in Segment 4.

**The Medical Center supports the Project and Alternative 2, Harlow Avenue Surface.** A station here would benefit our patients, employees, students and neighbors, and 22 percent of our employees already commute by transit. Our Board has asked us to seek commitments on three matters: that ambulances can reach the emergency department at all hours during construction and operation, that clinical and research work is not impaired, and that construction is coordinated with our North Bed Tower. Each request below serves one of these aims and can be met within Alternative 2.

Most of our comments have one cause. The DEIS describes our campus as recorded in June 2023, before the City approved the tower. Its noise and vibration study describes the Project as drawn in November 2025. The tower is now under construction, and the emergency department will move to Kirwan Street in August 2029. The current plans close the median at that street and place a track crossover between the tower and our electron microscopes.

Our principal requests are these:

> 1\. Keep the traffic signal and left turns at Kirwan Street, the future emergency entrance (Comment 2).
>
> 2\. Exchange the dates of the Kirwan Street and Rutledge Street closures (Comment 5).
>
> 3\. Move crossover XO-4 back to its earlier location, with protection for the houses of Kirwan Row; run trains at the posted 25 mph; and build floating slab track between Rutledge and Kirwan Streets (Comment 7).
>
> 4\. Correct the noise and vibration analysis, and add an analysis of magnetic fields, before the combined decision document is issued (Comments 6, 8 and 9).
>
> 5\. List these measures as commitments in Table 5-1 (Comment 12).

Figures described as ours are screening calculations by our staff. For noise and vibration we used the formulas and adjustments of Appendix G with the Project’s current inputs. They show where further analysis is needed and do not replace it.

(picture: Schematic plan of Harlow Avenue from the Medical Center Station to Dolan Street showing the North Bed Tower, the future emergency entrance on Kirwan Street, the three candidate crossover locations and substation TPSS-5.)

**Figure 1.** Harlow Avenue frontage, stations 319+00 to 352+00. Schematic, drawn from Appendix B Sheets B-3 to B-6 and the tower construction documents. Locations (a), (b) and (c) are those considered for XO-4 in Sheet B-6, note 3.

##### Comment 1. Include the North Bed Tower and the relocated emergency department

*Refers to: Sections 2.2, 3.2, 3.3.1 and 3.12 (Table 3-10); Appendix B, Sheet B-4; Appendix C, tab C-1; Appendix G, Section G.1*

We described the tower in our scoping letter of March 22, 2024. PRTA replied on May 8, 2024 (comment SC-0137) that it would include the tower in the future land use for the No-Build and Build Alternatives, and would treat the relocated emergency entrance as the future condition. The DEIS does neither. Its land use file was frozen on June 30, 2023. Section 3.2 describes Lot F as parking that “could support future development.” Section 3.12 reports no committed projects in the Medical Center district. Section 3.3.1 finds the median closure at Kirwan Street acceptable “because the emergency department has no entrance there.”

The facts are as follows. The City approved the development plan (DP-23-118) on January 18, 2024, accepted the traffic study (TIS-24-052) on March 6, 2025, and issued the foundation and structure permit (BP-26-07714) on July 30, 2026. Site work began on September 14, 2026. The tower will hold 240 inpatient beds, and patient rooms will face Harlow Avenue on levels 2 to 8. Its facade runs from Sta. 330+50 to 334+50, 55 feet from the near track. The emergency department is scheduled to move on August 15, 2029. Ambulances will then enter from Kirwan Street, 260 feet north of Harlow Avenue, and the Rutledge Street ambulance court will close permanently. That is about three years before revenue service.

**Requested**

> \(a\) Include the tower and the relocated emergency department in the No-Build and Build conditions for traffic, emergency access, noise, vibration, construction and reasonably foreseeable projects.
>
> \(b\) Correct the statements quoted above, and Sheet B-4.
>
> \(c\) Reconsider the finding of no adverse effect on emergency services (Table ES-1 and Section 3.3.1) on the corrected basis.

##### Comment 2. Keep the signal and left turns at Kirwan Street

*Refers to: Sections 2.3.4, 3.1.3 and 3.3.1; Appendix B, Sheets B-4 and B-5; Appendix C, tabs C-1 and C-5*

Alternative 2 would remove the signal at Kirwan Street, close the median and allow right turns only. From August 2029 this will be the emergency entrance.

We reviewed 5,376 ambulance arrivals from July to September 2026, about 58 a day. Thirty-eight percent came from the west on Harlow Avenue. Those ambulances would be unable to turn left at Kirwan Street. They would have to turn left at Rutledge Street, a movement that Appendix C shows failing (Comment 4), and then use Mercer and Kirwan Streets to reach the entrance. The route is about 780 feet longer and passes two more signals.

Section 2.3.4 says that the openings to be closed are at “unsignalized and low-volume cross streets.” Kirwan Street has a signal, and Appendix C shows it operating at LOS B in both peak hours in the No-Build condition. The tower traffic study accepted by the City assumed that signal and full turning movements. The Medical Center will fit the signal with emergency vehicle pre-emption at its own expense.

**Requested**

> \(a\) Keep the signal, the median opening and all turning movements at Kirwan Street, with a paved track crossing.
>
> \(b\) Provide that emergency vehicle pre-emption at Kirwan and Rutledge Streets takes precedence over train priority.
>
> \(c\) Evaluate emergency access for the present entrance and for the Kirwan Street entrance, including walk-in patients and departing ambulances.

##### Comment 3. Make the trackway usable by ambulances, or do not rely on it

*Refers to: Section 3.3.1; Appendix B, Sheets B-2 and B-6; Appendix G, Table G-5*

Section 3.3.1 relies on ambulances using the trackway between Gorman and Kirwan Streets to improve emergency travel times. We would welcome that. The plans do not allow it. Between crossings, Sheet B-2 shows open ballast with a continuous 8-inch barrier curb and states “Roadway vehicles not accommodated.” PRTA’s own standard details TF-3 and TF-4 are paved and accept vehicles where a mountable curb is used.

**Requested**

> \(a\) Commit to paved track with mountable curbs where ambulances are to use it: detail TF-4 from Rutledge Street to Kirwan Street (see Comment 7), and TF-3 or TF-4 on the 520 feet of ballast between the station and the Rutledge Street crossing.
>
> \(b\) Agree the operating rules with the Fire Department and the Medical Center before revenue service.
>
> \(c\) Include in the noise analysis the 3 dB that Table G-5 adds for embedded track.
>
> \(d\) If paved track will not be provided, withdraw the statement and assess emergency access without it.

##### Comment 4. Report and correct the failing left turn at Rutledge Street

*Refers to: Sections 3.1.3, 3.1.4, 3.1.7 and 3.3.1; Table 3-2; Appendix C, tabs C-1 and C-3 to C-5*

The text reports LOS D at Rutledge Street for the intersection as a whole. Appendix C shows the eastbound left turn, which ambulances from the west now use, at LOS F in both peak hours. In the morning its volume-to-capacity ratio is 1.13 and its delay is 155 seconds. The queue is 397 feet in a 225-foot bay, so about 172 feet would stand in the through lane. In the afternoon the ratio is 1.04 and the delay 128 seconds. The text mentions none of this.

The cause is the closure at Kirwan Street, which moves 84 morning and 64 afternoon left turns to Rutledge Street (tab C-5). Without them, and with the same green time, we calculate ratios of about 0.72 and 0.70. We therefore ask PRTA to remove the cause (Comment 2) before considering a longer bay.

The forecasts also omit three things: the tower’s net new trips (186 in the morning peak hour and 201 in the afternoon, 65 percent of them assigned to Kirwan Street); the onward travel of diverted vehicles through Rutledge and Mercer Streets, where the northbound volumes do not change; and the short-turn trains. With short turns, 24 trains would cross Rutledge Street in the peak hour, one every 2.5 minutes. Section 3.1.7 assumes 16, one about every four minutes.

**Requested**

> \(a\) Report results by movement for Rutledge and Kirwan Streets in Sections 3.1.4 and 3.3.1.
>
> \(b\) Repeat the analysis with the Kirwan Street signal kept, the tower’s trips added, diverted trips carried through, and all 24 trains.
>
> \(c\) Commit to mitigation for any movement used by ambulances that still operates at LOS F or overflows its bay.

##### Comment 5. Exchange the Kirwan Street and Rutledge Street closures

*Refers to: Section 3.11.2; Tables 3-8 and 3-9*

The planned closures fall on each street while the emergency department is there:

| **Closure in Table 3-9**               | **Condition at that time**                                                                                                                           | **Effect**                                                                                            |
|----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Rutledge Street, Feb 5 to Apr 13, 2029 | Emergency department on Rutledge Street. Kirwan Street closed to through traffic from Harlow to Mercer until June 30, 2029 (City permit SO-26-2290). | The only signed detour, by way of Kirwan and Mercer Streets, is closed for the whole period.          |
| Kirwan Street, Sep 10 to Nov 2, 2029   | Emergency department on Kirwan Street since August 15, 2029.                                                                                         | The new entrance cannot be reached from Harlow Avenue at Kirwan Street in its first weeks of service. |

Section 3.11.2 states that the order of crossings was set by crew availability and is not constrained by track installation. Exchanging them would resolve both conflicts. The Kirwan Street crossing could be built while that street is already closed under our permit. PRTA needs 120 feet of each approach. The southern 150 feet of the permit area is required for the tower only until December 2026, and all tower deliveries enter from Mercer Street. We will work with PRTA and the City to make that area available under agreed limits. The Rutledge Street crossing could then follow the move of the emergency department.

A ten-week Rutledge Street closure beginning on September 10, 2029, PRTA’s present Kirwan Street date, would end in mid-November 2029. That is within the Segment 4 roadway and track period, which runs to April 2030.

**Requested**

> \(a\) Build the Kirwan Street crossing and its signal during the present permit closure, for example from February 5, 2029, and complete it before June 30, 2029. Keep Rutledge Street fully open during that work.
>
> \(b\) Do not close Rutledge Street until the Medical Center confirms in writing that the emergency department is operating from Kirwan Street.
>
> \(c\) Provide a signed ambulance route from every approach during each closure. Eighteen percent of ambulances arrive from the south on Rutledge Street and cross Harlow Avenue.
>
> \(d\) Adopt, with the Fire Department and the Medical Center, a plan for ambulances to pass stopped traffic while Harlow Avenue has one lane in each direction.
>
> \(e\) Convene the staging working group that PRTA proposed in its letter of May 8, 2024.

##### Comment 6. Repeat the vibration analysis with current inputs and correct classifications

*Refers to: Sections 3.5.2 and 3.5.3; Table 3-6; Appendix B, Sheets B-4 and B-6; Appendix G, Sections G.1 to G.5 and Table G-7*

Appendix G predicts no vibration impact in Segment 4. Its inputs do not match the Project described in the DEIS:

| **Input**                      | **Appendix G (April 2026)**                                  | **DEIS and Revision B plans (June 2026)**                                                   |
|--------------------------------|--------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Crossover XO-4                 | Sta. 344+10 to 345+90; none within 200 feet of our buildings | Sta. 331+60 to 333+40; 60 feet from the Brandt Research Building and 55 feet from the tower |
| Train speed                    | 25 mph                                                       | 35 mph from Sta. 326+00 to 348+00                                                           |
| Weekday trains, each direction | 68 (Service Plan SP-1)                                       | 123 through trains; 151 with short turns, west of XO-4 (our count from Table 2-2)           |
| North Bed Tower                | Not included                                                 | 240 beds, 55 feet from the near track                                                       |

With more than 70 trains a day in each direction, the FTA Frequent Events criteria apply. For Category 2 the limit is then 72 VdB, not 75. Appendix G also places the Brandt Research Building and the Imaging Pavilion in Category 3, with classrooms. Table G-2 reserves Category 1 for buildings where vibration would interfere with interior operations. Both buildings contain instruments of that kind (Table 1).

With current inputs, the method of Appendix G gives 68.7 VdB at the Brandt Research Building, against 55.7 in the DEIS and a Category 1 criterion of 65. It gives 73.3 VdB at level 2 of the tower, against a criterion of 72. On PRTA’s own method, both are impacts.

The most sensitive instruments need a stricter test than Category 1. Their limits apply to each one-third octave band, and the strictest, 3.1 micrometers per second, equals 41.7 VdB. An overall level cannot show whether a band limit is met, so a Detailed Assessment is needed. Two local facts matter to it. Our survey of March 2023 recorded a daytime background of 2.9 micrometers per second at the most sensitive position, which leaves little margin. The microscope floor is a slab on grade isolated from the building’s piled frame, so the 10 VdB reduction that Appendix G takes for a piled building may not apply.

**Table 1. Principal sensitive instruments and their limits**

| **Instrument**                                                 | **Building** | **Vibration limit (µm/s rms, one-third octave)** | **DC field drift limit (mG p-p)** | **AC field limit (mG p-p)** |
|----------------------------------------------------------------|--------------|--------------------------------------------------|-----------------------------------|-----------------------------|
| Cryo transmission electron microscope, 300 kV                  | Brandt       | 3.1                                              | 0.5                               | 0.3                         |
| Aberration-corrected scanning transmission electron microscope | Brandt       | 3.1                                              | 0.5                               | 0.2                         |
| Cryo transmission electron microscope, 200 kV                  | Brandt       | 6.3                                              | 1                                 | 0.3                         |
| Transmission electron microscope, 120 kV                       | Brandt       | 6.3                                              | 1                                 | 1                           |
| Focused ion beam / scanning electron microscope                | Brandt       | 6.3                                              | 2                                 | 1                           |
| Atomic force microscopes                                       | Brandt       | 6.3                                              | –                                 | –                           |
| Field-emission scanning electron microscope                    | Brandt       | 12.5                                             | 2                                 | 2                           |
| NMR spectrometers, 600 and 800 MHz                             | Brandt       | 25                                               | 1 and 0.7                         | 2                           |
| MRI, 3.0 T, clinical (2)                                       | Imaging      | 50                                               | 5                                 | –                           |
| MRI, 3.0 T, research                                           | Imaging      | 50                                               | 3                                 | –                           |
| MRI, 1.5 T                                                     | Imaging      | 100                                              | 10                                | –                           |

**Requested**

> \(a\) Classify the Brandt Research Building and the Imaging Pavilion as Category 1, and assess each instrument against its own limit in Table 1.
>
> \(b\) Repeat Appendix G with the Revision B track layout and speeds, Service Plan SP-3, Frequent Events criteria, and the tower as a receptor.
>
> \(c\) Complete a Detailed Assessment at these buildings, including measured transmission from ground to instrument floor, before the combined decision document and not in final design.

##### Comment 7. Adopt a layout that resolves the vibration conflict and serves ambulances

*Refers to: Section 2.3.2; Tables 2-3 and 5-1 (NV-3); Appendix B, Sheets B-2 and B-6; Appendix G, Table G-5*

Sheet B-6 lists three locations for XO-4. All three meet track geometry, and the choice was made on signal block layout and cycle time. Noise and vibration are not mentioned. Table 2 shows what Appendix G’s adjustments imply at the Brandt Research Building.

**Table 2. Overall vibration at the Brandt Research Building (our calculation; strictest instrument limit 41.7 VdB)**

| **Layout**                                         | **Level (VdB)** |
|----------------------------------------------------|-----------------|
| As drawn: XO-4 at (b), 35 mph, ballasted track     | 68.7            |
| As drawn, with floating slab only                  | 53.7            |
| XO-4 at (c), 35 mph, ballasted track               | 58.7            |
| XO-4 at (c), 25 mph, ballasted track               | 55.7            |
| XO-4 at (c), 25 mph, ballast mat                   | 45.7            |
| **XO-4 at (c), 25 mph, floating slab (requested)** | **40.7**        |

Only the three measures together approach the strictest limit. The ballast mat that measure NV-3 would consider falls short, and it leaves open ballast that ambulances cannot use. Embedded floating slab (detail TF-4) is already a PRTA detail, in use on the Lombard Yard connector. It is paved, so it would serve both purposes.

**Location of XO-4.** We ask for location (c), where the Revision A plans placed it. Location (a) is opposite the Women & Infants Pavilion, 60 feet from maternity and newborn intensive care, where we calculate about 63 dBA, at the threshold of severe noise impact. Location (c) is 110 feet from the houses of Kirwan Row, and the burden should not simply be passed to our neighbors. With standard frogs at 25 mph we calculate 59.5 dBA there, slightly above the moderate impact threshold of 58.9, and 62.6 VdB, below the vibration criterion of 72. We therefore ask that the relocated crossover use low-impact frogs, and that PRTA show that it would cause no impact at Kirwan Row.

**Operations.** Twenty-five mph is the posted speed and the speed assumed in Appendix G. Holding it from Sta. 326+00 to 348+00 would add about 17 seconds in each direction to a through cycle that has about 70 seconds unallocated. Moving XO-4 adds about 50 seconds to the short-turn cycle (Sheet B-6). With the speed limit the total is about 84 of the 120 seconds unallocated. On these figures no trainset would be added. The run-time model should confirm this with the Kirwan Street signal in place.

**Requested**

> \(a\) Relocate XO-4 to Sta. 344+10 to 345+90, with low-impact frogs and no noise or vibration impact at Kirwan Row.
>
> \(b\) Limit trains to 25 mph from Sta. 326+00 to 348+00.
>
> \(c\) Build embedded floating slab track (TF-4) from the Rutledge Street crossing through Kirwan Street, about 1,060 feet. Confirm its limits in the Detailed Assessment.
>
> \(d\) Replace NV-3 with a commitment that train vibration will not cause the limits in Table 1 to be exceeded, verified by measurement before revenue service.

##### Comment 8. Correct the existing noise level and assess the tower

*Refers to: Sections 3.5.1 and 3.5.2; Table 3-6; Appendix G, Tables G-1, G-3, G-4 and G-6*

Appendix G uses an existing level of 71 dBA Ldn at site M-6 for the Women & Infants Pavilion. Table G-3 records that a City water main repair was under way in Rutledge Street that night, from 21:00 to 04:30, with a pavement breaker and a vacuum truck. Table G-4 shows the hours from 22:00 to 03:00 louder than any hour of the day.

Our Class 1 monitor stands on the line of the tower’s Harlow Avenue facade. It recorded 60 dBA Ldn from August 31 to September 13, 2026, before our site work began. If the repair hours at M-6 are replaced using our monitor’s night-time pattern, we estimate about 65 dBA there. The existing level is thus between 60 and 65 dBA. Because FTA’s thresholds fall with the existing level, the DEIS understates the potential for impact.

**Table 3. Project noise with Revision B plans and Service Plan SP-3 (Ldn, dBA; our calculation)**

| **Receptor**             | **DEIS**     | **Calculated** | **Moderate / severe from, existing 60** | **Moderate / severe from, existing 65** | **Result**                                |
|--------------------------|--------------|----------------|-----------------------------------------|-----------------------------------------|-------------------------------------------|
| North Bed Tower          | Not assessed | 67.0           | 57.8 / 63.4                             | 60.8 / 66.2                             | Severe at either level                    |
| Women & Infants Pavilion | 52.9         | 60.4           | 57.8 / 63.4                             | 60.8 / 66.2                             | Moderate at 60; just below moderate at 65 |

The layout in Comment 7 would lower the tower’s level to about 61 dBA, including 3 dB for paved track. That is still a moderate impact. With paved track, the Women & Infants Pavilion would remain at about 60 dBA. Our requests therefore reduce the effect but do not remove it, and mitigation should be considered.

Timing matters. The tower’s exterior wall is designed to OITC 30 for the present street and will be released for fabrication on January 29, 2027, before the combined decision document is expected. Until then its rating can be raised without a change of dimension.

**Requested**

> \(a\) Replace the M-6 level with one measured on representative nights. We will provide the hourly record from our monitor.
>
> \(b\) Assess the tower as a Category 2 receptor and reassess the Women & Infants Pavilion, with the current service plan, speeds and crossover, paved track, and any crossing bells or train horns.
>
> \(c\) Identify mitigation for each impact that remains, including treatment of the tower’s exterior wall as a project measure.
>
> \(d\) Give us corrected noise levels at the tower facade by December 18, 2026, so that the exterior wall can take account of them.

##### Comment 9. Assess magnetic fields at sensitive instruments

*Refers to: Sections 2.3.3, 3.5 and 3.10; Appendix B, Sheets B-4 and B-6*

The line would use 750-volt direct current. Neither Volume I nor Appendices B, C and G assess its magnetic fields. Section 3.10 considers stray current only as a cause of corrosion.

Both the Brandt Research Building and the Imaging Pavilion lie wholly within 100 meters of the near track. The vendor guide for our clinical 3.0-tesla MRI units requires a site evaluation for direct-current traction or moving ferrous mass within that distance. The vendor of our 800 MHz spectrometer requires a new survey if rail is added within it. Field limits range from 0.5 to 10 milligauss for DC drift and from 0.2 to 2 milligauss for AC (Table 1). The research MRI unit is about 111 feet from the near track, and substation TPSS-5 would stand in front of the same building. We have not estimated the fields, because the DEIS does not give the traction currents or feeder arrangement.

**Requested**

> \(a\) Assess DC fields, DC drift and AC fields at the instruments in Table 1 under peak traction current, including trains, overhead wire, rails, stray current and TPSS-5.
>
> \(b\) Conduct a baseline survey in both buildings with our staff.
>
> \(c\) Commit to design measures that keep fields from the Project within the limits in Table 1, verified by test before revenue service.

##### Comment 10. Correct the property record and move TPSS-5

*Refers to: Section 3.2 and Table 3-3; Table ES-1; Appendix B, Sheets B-4, B-5 and B-6*

Table 3-3 states that Segment 4 requires no right-of-way, and lists no site for TPSS-5. Sheets B-4 and B-6 show TPSS-5 at Sta. 337+00 to 337+60, with a partial taking of 0.06 acre. The parcel fills the space between the right-of-way line and the Imaging Pavilion. Sheet B-5 shows a surface lot under option to PRTA on the north side, from about Sta. 342+50 to 346+20. It is about 390 feet (119 meters) from the Imaging Pavilion.

**Requested**

> \(a\) Correct Table 3-3 and the related totals to show the taking in Segment 4.
>
> \(b\) Evaluate the optioned lot, and move TPSS-5 away from the Imaging Pavilion. Assess and mitigate noise and visual effects on Kirwan Row, which is eligible for the National Register.
>
> \(c\) Treat nothing in this letter as consent to an acquisition or to entry on Medical Center property.

##### Comment 11. Assess construction vibration and noise at patient care and research buildings

*Refers to: Section 3.11.3; Tables ES-1 and 3-8; Table 5-1 (H-2, CN-2); Appendix G, Section G.6*

The DEIS tests construction vibration only for building damage. From Tables G-9 and G-10 we calculate that a vibratory roller would produce about 85.5 VdB outside the Brandt Research Building, 48 feet away. That is far above the limits in Table 1, even after any reduction within the building. Table ES-1 gives 22 months of construction in Segment 4. Table 3-8 shows work from April 2028 to February 2031, which is 35 months.

**Requested**

> \(a\) Assess construction vibration at the instruments in Table 1, and construction noise at the inpatient buildings and the tower.
>
> \(b\) Set vibration limits at instrument floors, with continuous monitoring, non-vibratory compaction near the two buildings, and working windows agreed in advance.
>
> \(c\) Agree night work in front of inpatient buildings with us beforehand.
>
> \(d\) Give the Medical Center 60 days of notice of closures and high-vibration work, in place of the 14 days in CN-2, and one contact available at all hours.
>
> \(e\) State the duration of work in Segment 4 consistently.

##### Comment 12. Record the measures as commitments, and share the revised analysis

*Refers to: Section ES.6; Chapter 5 and Table 5-1; Section 6.2*

For our campus, Table 5-1 promises only to coordinate on emergency access (C-1) and to consider ballast mats (NV-3). Chapter 5 states that final commitments will become conditions of FTA funding. We ask that the following be added:

| **No.** | **Measure**                                                                                                                          | **Responsible**  | **Timing**                                               |
|---------|--------------------------------------------------------------------------------------------------------------------------------------|------------------|----------------------------------------------------------|
| EH-1    | Signal, full turning movements and paved crossing at Kirwan Street; emergency pre-emption takes precedence over trains               | PRTA, City       | With the crossing, before the emergency department moves |
| EH-2    | Paved trackway with mountable curbs for ambulances, Gorman to Kirwan Street, with agreed operating rules                             | PRTA, Fire Dept. | Before revenue service                                   |
| EH-3    | Kirwan Street crossing built during the present permit closure; Rutledge Street closed only after the emergency department has moved | PRTA, contractor | Construction                                             |
| EH-4    | XO-4 at Sta. 344+10 to 345+90 with low-impact frogs and no impact at Kirwan Row; 25 mph from Sta. 326+00 to 348+00                   | PRTA             | Final design; operation                                  |
| EH-5    | Floating slab track, Rutledge Street through Kirwan Street; vibration within the limits in Table 1, verified by measurement          | PRTA             | Final design; before revenue service                     |
| EH-6    | Magnetic fields within the limits in Table 1, verified by test                                                                       | PRTA             | Final design; before revenue service                     |
| EH-7    | Noise mitigation at the North Bed Tower and the Women & Infants Pavilion                                                             | PRTA             | Before revenue service                                   |
| EH-8    | TPSS-5 away from the Imaging Pavilion, with mitigation at Kirwan Row                                                                 | PRTA             | Final design                                             |
| EH-9    | Construction vibration limits, monitoring and 60 days of notice                                                                      | PRTA, contractor | Construction                                             |

Because FTA intends to combine the Final EIS and the Record of Decision, we would have no later opportunity to correct an error.

**Requested**

> \(a\) Add the measures above to Table 5-1.
>
> \(b\) Give us the revised traffic, noise, vibration and magnetic field reports in draft, with at least 45 days to respond, before the combined document is issued.
>
> \(c\) Meet with us within 30 days of the close of comments to agree the survey program and the information needed from each side.

This letter will be public. Any further detail about our buildings or equipment can be provided only under a signed confidentiality agreement.

The Medical Center wants this Project to succeed, and we are ready to help PRTA resolve these matters. Please direct questions to Kathryn Price, Vice President, Facilities, Planning & Real Estate, at kprice@ellicotthillmed.org.

Sincerely,

Charlotte Anderson

President and Chief Executive Officer

Ellicott Hill Medical Center

cc: Federal Transit Administration, Region 3 Office, 1835 Market Street, Philadelphia, PA 19103  
Jonathan Lopez, AICP, Environmental Manager, PRTA

## EHMC\_Crosstown\_DEIS\_Internal\_Memo.docx

[Open the file](output/EHMC_Crosstown_DEIS_Internal_Memo.docx) · Word document, 42 KB

**ELLICOTT HILL MEDICAL CENTER** \| INTERNAL MEMORANDUM \| Confidential, not for release

**To:** Charlotte Anderson, President and Chief Executive Officer; Kathryn Price, Vice President, Facilities, Planning & Real Estate

**From:** Senior Campus Planner, Campus Planning & Real Estate

**Date:** October 30, 2026

**Subject:** Crosstown Light Rail Draft EIS: findings, reliance, and decisions needed before filing

**Recommendation.** File the attached letter by e-mail by Friday, November 6. PRTA must receive it by 11:59 p.m. on Monday, November 9, and no extension is planned. The letter supports the Project and Alternative 2, and stays within what Resolution 2025-31 lets Ms. Anderson say on her own authority. The DEIS finds no adverse effect on us because it leaves out the North Bed Tower and the move of the emergency department (ED), and because its noise and vibration study predates the current plans. Section 3 lists what must be settled first.

#### 1. Principal findings

| **Finding**                                                                                                                                                                                                                                         | **How far we may rely on it**                                                                                                                                                                    | **Resolution we ask for (letter comment)**                                                                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| **1. The new ED would lose its left turn.** The plans close the median and remove the signal at Kirwan Street. 38% of our ambulances come from the west on Harlow. They would be sent to the Rutledge left turn, which fails (LOS F) in both peaks. | **Firm.** Plans and Appendix C say so. Arrivals are from our third-quarter log. Our estimate that the Rutledge turn recovers (volume-to-capacity 0.72 in place of 1.13) uses PRTA’s own volumes. | Keep the Kirwan signal and all turns, with pre-emption over trains (1, 2, 4).                                                            |
| **2. Both street closures fall on the ED.** The Rutledge closure (Feb 5 to Apr 13, 2029) detours ambulances onto Kirwan, which our tower permit closes until June 30, 2029. Kirwan then closes weeks after the ED moves there.                      | **Firm.** Dates come from DEIS Table 3-9, our permit and Program Brief Issue 7. The DEIS says the order is not fixed by track work.                                                              | Exchange the two. Build Kirwan while it is already closed; close Rutledge only after the ED has moved (5).                               |
| **3. Ambulances cannot use the trackway as drawn.** The DEIS says they can. The plans show open ballast behind an 8-inch curb.                                                                                                                      | **Firm.** Sheet B-2 states it.                                                                                                                                                                   | Paved track with mountable curbs, or withdraw the claim (3).                                                                             |
| **4. Vibration at Brandt is understated.** The plans put a crossover opposite Brandt and the tower, at 35 mph, with 123 to 151 trains a day each way. The study assumed no crossover there, 25 mph and 68 trains.                                   | **The mismatch is firm. The levels are screening only.** With PRTA’s method we get 68.7 VdB at Brandt; its general limit for such buildings is 65. Our strictest instrument limit equals 41.7.   | Return the crossover to its earlier site; hold 25 mph; build floating slab track from Rutledge to Kirwan. Screening result: 40.7 (6, 7). |
| **5. Noise at the tower is unassessed, and existing noise is overstated.** PRTA’s 71 dBA was measured beside a night-time water main repair. We have 60.                                                                                            | **Good for the tower:** 67 dBA is a severe impact whether existing noise is 60 or 65. **Uncertain for Women & Infants:** moderate at 60, none at 65.                                             | Re-measure; assess the tower; mitigate. Give us corrected levels by December 18 (8).                                                     |
| **6. Substation TPSS-5 would stand in front of Imaging,** on a 0.06-acre taking that the text omits. Magnetic fields are not assessed at all.                                                                                                       | **Firm** on the omissions and on our vendors’ 100 m survey requirements. **Unknown** whether the fields would cause harm.                                                                        | Assess fields; move TPSS-5 to the lot PRTA has under option (9, 10).                                                                     |
| **7. Construction vibration is tested only for building damage,** not for instruments. Work here lasts 35 months, not the 22 in the summary.                                                                                                        | **Firm** on the omission and the dates. We have no measured figure for effect on instruments.                                                                                                    | Limits and monitoring at instrument floors; 60 days of notice; all measures listed as commitments (11, 12).                              |

#### 2. Where our case is weak

> • **The vibration remedy is not proven.** It clears the strictest limit by about 1 VdB, before background. Background already takes 2.9 of the 3.1 µm/s allowed by day. If the isolated microscope slab does not earn the 10 VdB credit PRTA gives, the result is 50.7 and the limit is missed. The letter therefore asks for a tested performance limit, not only a layout.
>
> • **Our requests have a cost to others and to us.** The earlier crossover site is opposite Kirwan Row. With standard frogs it would cause a slight noise impact there (59.5 dBA against 58.9), so under paragraph 5 of the Resolution we ask for low-impact frogs. Paved track adds 3 dB: the tower would be at about 61 dBA and Women & Infants at about 60, both still moderate impacts if existing noise is 60.
>
> • **PRTA’s schedule absorbs the changes, but not by much.** The speed limit uses 17 of about 70 spare seconds each way. With the crossover move, short-turn trains use 84 of 120, leaving 36 for two passes through the Kirwan signal. If that fails, PRTA will cite \$11.8 million for another trainset. The DEIS gives no price for floating slab.
>
> • **One source needs checking.** The FTA manual is not in our file. I entered its limit of 72 VdB for more than 70 trains a day from professional knowledge. Please have it confirmed before signature. Our tower piling (to April 2027) also shakes the same street, and PRTA may say so.

#### 3. Decisions needed on our side

| **Decision**                                                                                                                                                                                                                                                                                                                                                                             | **Who**                              | **By**              |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|---------------------|
| **Authority.** No Executive Committee vote is needed for this letter. One is needed to ask for a supplemental DEIS, prefer the tunnel or oppose the Project. The next regular meeting is November 18, after the deadline. A special meeting needs five business days of notice: notice today allows November 6. I do not recommend it; the letter obtains corrected analysis without it. | Ms. Anderson                         | Oct 30              |
| **Kirwan Street.** Confirm that PRTA may use the southern 150 feet from 2027. The brief says it is needed only for crane erection, until December 2026. Check that crane removal and the City permit allow it. Comment 5 depends on this.                                                                                                                                                | Mr. Gonzalez                         | Before signature    |
| **Disclosure.** The letter puts these of our facts on the public record: tower dates and facade rating, ambulance totals by direction, instrument types and limits, and the 2.9 µm/s background. It leaves out the four weeks of float in the ED move.                                                                                                                                   | Mr. Harvey                           | Before signature    |
| **Facts to confirm.** (a) That PRTA never asked us for equipment data, as it promised in May 2024; the letter does not allege this. (b) That we hold title to the TPSS-5 strip.                                                                                                                                                                                                          | Ms. Weber; Real Estate               | Before signature    |
| **Tower exterior wall.** Decide whether to raise the OITC 30 rating before release on January 29, 2027. PRTA’s final document is due in the second quarter of 2027, too late to wait for. I recommend pricing a higher rating now and deciding by mid-January. After release, a change costs money and time.                                                                             | Ms. Price, Mr. Gonzalez              | Mid-January 2027    |
| **TPSS-5 land.** Decide whether we would convey the strip on any terms. The letter reserves our position.                                                                                                                                                                                                                                                                                | Ms. Anderson, Ms. Price              | Before we meet PRTA |
| **Confidentiality agreement and surveys.** The docket is public and PRTA cannot redact. Sign an agreement before giving anything further. Engage a vibration and magnetic field consultant for a baseline at Brandt and Imaging, outside piling hours, and add a noise monitor at Women & Infants.                                                                                       | Mr. Harvey, Ms. Price, Ms. Papadakis | Start in November   |

#### 4. Departmental requests not carried forward

| **Request**                                                                 | **What the letter does instead, and why**                                                                                                                                                                                           |
|-----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Research:** ask for the tunnel                                            | Not asked. It would prefer another alternative, which needs the Executive Committee. It also would not solve the problem: PRTA’s own tunnel figure for Brandt is 52.5 VdB, against our 41.7, and it brings 41 months of excavation. |
| **Research:** apply VC-E to every instrument                                | Each instrument’s own limit is used. Only two need VC-E (3.1 µm/s); the others range from 6.3 to 100. A blanket claim would be easy to rebut.                                                                                       |
| **Research:** ballast mats                                                  | Floating slab is asked for instead. Mats reach only 45.7 VdB and leave open ballast, which ambulances cannot use.                                                                                                                   |
| **Research:** list what is at stake, room by room                           | The letter lists instrument types and limits cleared for release (class A), without rooms or values. Class R items are security-restricted under SP-14, so the letter and workbook omit them and the Annex.                         |
| **Emergency Services:** lead with a longer Rutledge bay and more green time | The failing turn is reported, but the request is to keep Kirwan open, which removes the cause. The ED leaves Rutledge in 2029, three years before trains run. The log shows 38% from the west on Harlow, not more than half.        |
| **Emergency Services:** do nothing to put trackway use at risk              | Raised nonetheless. The plans do not provide it, so there is nothing yet to protect. The letter asks PRTA to make it real.                                                                                                          |
| **Construction:** keep PRTA off Kirwan until we open                        | Not asked. The June 30, 2029 date is protected. Keeping PRTA off would push its closure to when the ED is on Kirwan.                                                                                                                |
| **Environmental Health:** 64 dBA average at NM-1                            | The monitor is used, but not that figure. It includes our own site work from September 14. The two weeks before give 60.                                                                                                            |
