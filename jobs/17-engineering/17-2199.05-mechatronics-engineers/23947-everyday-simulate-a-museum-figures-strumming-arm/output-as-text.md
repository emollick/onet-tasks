# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DCM-2611\_strumming\_arm\_animation.mp4

[Open the file](output/DCM-2611_strumming_arm_animation.mp4) · film, 1.6 MB

Film file (1,601 KB).

## DCM-2611\_strumming\_arm\_model.xlsx

[Open the file](output/DCM-2611_strumming_arm_model.xlsx) · Excel workbook, 3.7 MB

**Sheet: Summary**

| Strumming arm, seated guitarist figure: Stage 2 simulation results |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Agreement DCM-2611, Porter Bayou Music &amp; Heritage Museum. March 18, 2026. Calculated results; nothing has been built or tested yet. |   |   |   |   |   |   |   |   |   |
| Recommended arrangement |   |   |   |   |   |   |   |   |   |
| Crank hole |   | H2  (25 mm radius) |   | With these settings the arm meets all ten Schedule B requirements in simulation, for every song. |   |   |   |   |   |
| Pushrod length, pin center to pin center |   | 259.5 mm |   |   |   |   |   |   |   |
| Gearmotor |   | Tarrow TD45-26 |   |   |   |   |   |   |   |
| Drive voltage for each song |   |   |   |   |   |   |   |   |   |
| Cue | Song | Drive voltage, V | Strokes per minute wanted | Strokes per minute obtained | Tempo error | Crank speed variation | First full stroke, s |   |   |
| 1 | Sunup at the Gin | 12.9 | 76 | 75.9216 | -0.001 | 0.0651 | 1.2085 |   |   |
| 2 | High Water Come Calling | 10.6 | 62 | 62.2838 | 0.0046 | 0.0775 | 1.3823 |   |   |
| 3 | Miss Odessa's Kitchen | 16.3 | 96 | 96.0631 | 0.0007 | 0.0551 | 1.0414 |   |   |
| 4 | Number Nine Highway Shuffle | 11.2 | 66 | 65.8429 | -0.0024 | 0.0736 | 1.3301 |   |   |
| 5 | Long Row Home | 14.3 | 84 | 84.2173 | 0.0026 | 0.0601 | 1.1301 |   |   |
| 6 | Porter Bayou Breakdown | 20 | 118 | 117.966 | -0.0003 | 0.0498 | 0.924 |   |   |
| Measured against Schedule B |   |   |   |   |   |   |   |   |   |
| No. | Requirement | Limit |   | Arm, worst case |   | Finding | Worst song |   |   |
| B2.1 | Top of stroke, forearm below horizontal | 16° within 1° |   | 15.8° |   | Meets | Same for all | top | 15.8356 |
| B2.2 | Bottom of stroke, forearm below horizontal | 42° within 1° |   | 42.1° |   | Meets | Same for all | bottom | 42.1097 |
| B2.3 | Pick beyond nearest outer string | at least 20 mm |   | 41 mm top, 29 mm bottom |   | Meets | Same for all | clear | 29.4864 |
| B2.4 | Angle between pushrod and forearm | 50° to 130° |   | 76° to 105° |   | Meets | Same for all | amin | 76.2243 |
| B2.5 | Smoothness: crank speed from its average | within 10% |   | 7.7% |   | Meets | High Water Come Calling | amax | 104.78 |
| B2.6 | Tempo: average strokes per minute | within 1% |   | 0.5% |   | Meets | High Water Come Calling | var | 0.0775 |
| B2.7 | First full stroke complete after start signal | within 2.0 s |   | 1.38 s |   | Meets | High Water Come Calling | tempo | 0.0046 |
| B2.8 | Pushrod force, push or pull, start included | at most 60 N |   | 37 N push, 3 N pull |   | Meets | Porter Bayou Breakdown | t1 | 1.3823 |
| B2.9 | Gearmotor torque: RMS over a turn, and peak | RMS 2.0, peak 6.0 N·m |   | RMS 0.37, peak 0.70 N·m |   | Meets | Porter Bayou Breakdown | force | 37.0903 |
| B2.10 | Drive voltage | at most 22 V |   | 20.0 V |   | Meets | Porter Bayou Breakdown | rms | 0.3716 |
|   |   |   |   |   |   |   |   | pk | 0.6961 |
| Why this arrangement (as issued) |   |   |   |   |   |   |   | V | 20 |
| Crank hole: only H2 gives the 26° swing. H1 swings the arm about 21° and H3 about 31°, and no pushrod setting corrects that (see Checks). |   |   |   |   |   |   |   | songs | 6 |
| Gearmotor: the smaller TD37-24 is strong enough but not smooth enough. The weight of the arm slows it going up and hurries it coming down by 12% to 19%, depending on the song, against the 10% allowed. It fails B2.5 on all six songs, so the larger TD45-26 is needed. |   |   |   |   |   |   |   | run | 6 |
|   |   |   |   |   |   |   |   | clr top | 41.2619 |
| What the Board should know (as issued) |   |   |   |   |   |   |   | clr bot | 29.4864 |
| The arm will hold tempo but will not stay on the beat. Schedule B allows 1% on tempo, and the drive has no speed feedback. Even with the gearmotor exactly as its data sheet, "High Water Come Calling" ends about one full stroke ahead of the recording, so for part of the song the hand moves against … |   |   |   |   |   |   |   |   |   |
| The voltages rest on data-sheet values. Individual gearmotors differ, so each voltage should be trimmed against a stopwatch when the arm is installed. |   |   |   |   |   |   |   |   |   |

**Sheet: Try it**

| Try it: one song, any arrangement |   |   |   |
|---|---|---|---|
| Change any yellow cell and press Enter. The results and charts follow. Nothing here alters the Summary or the Songs sheet. |   |   |   |
| Settings |   |   |   |
| Setting | Value | Allowed |   |
| Arm strokes per minute | 96 | 40 to 140 |   |
| Crank hole | H2 | H1, H2 or H3 |   |
| Pushrod length, pin to pin, mm | 259.5 | 245 to 275, steps of 0.5 |   |
| Gearmotor | TD45-26 | TD37-24 or TD45-26 |   |
| Your own voltage, V |   | Leave blank to use the voltage below |   |
| Drive voltage for this tempo, V | 16.3 | In use |   |
| Voltage in use, V | 16.3 | 96.1 strokes per minute |   |
| Measured against Schedule B |   |   |   |
| Requirement | Result | Limit |   |
| B2.1  Top of stroke, ° below horizontal | 15.8356 | 16° ± 1° | Meets |
| B2.2  Bottom of stroke, ° below horizontal | 42.1097 | 42° ± 1° | Meets |
| B2.3  Pick beyond outer string, top, mm | 41.2619 | at least 20 | Meets |
| B2.3  Pick beyond outer string, bottom, mm | 29.4864 | at least 20 | Meets |
| B2.4  Pushrod to forearm angle, least, ° | 76.2243 | at least 50 | Meets |
| B2.4  Pushrod to forearm angle, greatest, ° | 104.78 | at most 130 | Meets |
| B2.5  Crank speed variation | 0.0551 | at most 10% | Meets |
| B2.6  Strokes per minute | 96.0631 | 96 within 1% | Meets |
| B2.7  First full stroke complete, s | 1.0414 | at most 2.0 | Meets |
| B2.8  Largest push on rod, N | 30.6507 | at most 60 | Meets |
| B2.8  Largest pull on rod, N | 0 | at most 60 | Meets |
| B2.9  RMS torque over a turn, N·m | 0.3519 | at most 2.00 | Meets |
| B2.9  Peak torque, N·m | 0.6621 | at most 6.0 | Meets |
| B2.10  Voltage in use, V | 16.3 | at most 22 | Meets |
| Linkage picture |   |   |   |
| Crank turned from bottom of stroke, ° | 90 | 0 to 360. Moves the linkage in the picture |   |

(5 charts on this sheet)

**Sheet: Songs**

| Songs: drive voltage for each cue |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type a song and its arm strokes per minute in the yellow cells and press Enter. The voltage to set on the show controller appears beside it. Two rows are spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Arrangement fitted to the figure |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Crank hole | H2 | Change these only if the figure itself is changed. To experiment, use the sheet "Try it". |   |   |   |   |   |   |   |   |   |   |   |
|   | Pushrod length, pin to pin, mm | 259.5 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Gearmotor | TD45-26 |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Cue list |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cue | Song | Arm strokes per minute | Length, min:sec | Drive voltage, V | Strokes per minute at that voltage | Tempo error | Crank speed variation | First full stroke complete, s | RMS torque, N·m | Peak torque, N·m | Largest push on rod, N | Largest pull on rod, N | Strokes ahead (+) or behind (−) by end | Schedule B (arm as arranged above) |
| 1 | Sunup at the Gin | 76 | 00:02 | 12.9 | 75.9216 | -0.001 | 0.0651 | 1.2085 | 0.3433 | 0.6314 | 25.8936 | 0 | -0.2195 | Meets all |
| 2 | High Water Come Calling | 62 | 00:03 | 10.6 | 62.2838 | 0.0046 | 0.0775 | 1.3823 | 0.341 | 0.6111 | 23.3186 | 0 | 0.9981 | Meets all |
| 3 | Miss Odessa's Kitchen | 96 | 00:02 | 16.3 | 96.0631 | 0.0007 | 0.0551 | 1.0414 | 0.3519 | 0.6621 | 30.6507 | 0 | 0.1494 | Meets all |
| 4 | Number Nine Highway Shuffle | 66 | 00:02 | 11.2 | 65.8429 | -0.0024 | 0.0736 | 1.3301 | 0.3414 | 0.6163 | 23.9418 | 0 | -0.4635 | Meets all |
| 5 | Long Row Home | 84 | 00:03 | 14.3 | 84.2173 | 0.0026 | 0.0601 | 1.1301 | 0.3459 | 0.644 | 27.7087 | 0 | 0.6664 | Meets all |
| 6 | Porter Bayou Breakdown | 118 | 00:01 | 20 | 117.966 | -0.0003 | 0.0498 | 0.924 | 0.3716 | 0.6961 | 37.0903 | 3.3693 | -0.0665 | Meets all |
| 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One stroke is down and up. If only some beats are strummed, enter the strokes, not the beats: 132 beats per minute strummed on beats 2 and 4 is 66. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Song length is optional. Type 2 min 48 s as 0:02:48. It is used only for the column "ahead or behind". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "First full stroke complete" counts from the start signal. Start the arm that much before the first beat you want it to finish on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Data**

| Data used by the model |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are inputs. Change them only when a part is changed or re-measured; every other sheet follows. |   |   |   |   |   |
| Forearm parts (Ms. Matthews, AM-07, 3 March 2026) |   |   |   |   |   |
| Part | Mass, g | Center of mass from elbow, mm | Inertia about own center, kg·mm² | Moment, g·mm | Inertia about elbow, kg·mm² |
| F01 Elbow hub with two flanged bearings | 118 | 0 | 32 | 0 | 32 |
| F02 Forearm tube | 92 | 125 | 423 | 11500 | 1860.5 |
| F03 Pushrod bracket | 46 | 110 | 11 | 5060 | 567.6 |
| F04 Forearm fairing and skin | 214 | 138 | 790 | 29532 | 4865.42 |
| F05 Shirt sleeve, rolled cuff | 146 | 122 | 610 | 17812 | 2783.06 |
| F06 Wristwatch | 54 | 236 | 14 | 12744 | 3021.58 |
| F07 Wrist plate and screws | 62 | 248 | 16 | 15376 | 3829.25 |
| F08 Right hand | 458 | 306 | 880 | 140148 | 43765.3 |
| F09 Thumb pick and clip | 9 | 330 | 1 | 2970 | 981.1 |
| Whole forearm | 1199 | 196.115 |   | 235142 | 61705.8 |
| Linkage (drawing DCM-2611-SK1 rev B) |   |   |   |   |   |
| Elbow to pushrod pin, mm | 110 | Drawing |   |   |   |
| Elbow to pick tip, mm | 338 | Drawing |   |   |   |
| Crank shaft from elbow, across, mm | -30 | Drawing. Left of the elbow is negative |   |   |   |
| Crank shaft from elbow, up, mm | -280 | Drawing. Below the elbow is negative |   |   |   |
| Pushrod mass, g | 74 | Drawing parts list. Half is carried at each pin |   |   |   |
| Crank disc inertia, kg·m² | 0.0001 | Drawing note 5. Disc is balanced |   |   |   |
| Drag torque at elbow, N·m | 0.18 | AM-07 bench check. Same at all angles, opposes motion |   |   |   |
| String 6 (upper outer) passes through, x mm | 296 | Drawing |   |   |   |
| String 6 (upper outer) passes through, y mm | -138 | Drawing |   |   |   |
| String slope, degrees up to the right | 8 | Drawing |   |   |   |
| String pitch, mm | 10.4 | Drawing. Taken square to the strings |   |   |   |
| Number of strings | 6 | Drawing |   |   |   |
| Voltage rise time at start, s | 0.8 | Schedule B3 |   |   |   |
| Voltage step of show controller, V | 0.1 | Schedule B3 |   |   |   |
| Gravity, m/s² | 9.8066 | Standard |   |   |   |
| Crank holes |   |   |   |   |   |
| Hole | Radius, mm |   |   |   |   |
| H1 | 20 |   |   |   |   |
| H2 | 25 |   |   |   |   |
| H3 | 30 |   |   |   |   |
| Gearmotors (Tarrow data sheet TD-G4) |   |   |   |   |   |
| At the output shaft, 24 V, 20 °C | TD37-24 | TD45-26 |   |   |   |
| Gear ratio | 24 | 26 |   |   |   |
| No-load speed, rpm | 151 | 142 |   |   |   |
| Rated torque, N·m | 0.9 | 2 |   |   |   |
| Permitted peak torque, N·m | 2.7 | 6 |   |   |   |
| Stall torque, N·m | 6.8 | 14.5 |   |   |   |
| Rotor and gearhead inertia at motor shaft, kg·m² | 0 | 0 |   |   |   |
| Inertia seen at output shaft, kg·m² | 0.0022 | 0.008 |   |   |   |
| Stall torque per volt, N·m/V | 0.2833 | 0.6042 |   |   |   |
| Torque lost per rad/s of speed, N·m·s | 0.43 | 0.9751 |   |   |   |
| Schedule B limits |   |   |   |   |   |
| Top of stroke, degrees below horizontal | 16 |   |   |   |   |
| Bottom of stroke, degrees below horizontal | 42 |   |   |   |   |
| Tolerance on both, degrees | 1 |   |   |   |   |
| Pick clear of strings, mm, at least | 20 |   |   |   |   |
| Pushrod to forearm angle, degrees, at least | 50 |   |   |   |   |
| Pushrod to forearm angle, degrees, at most | 130 |   |   |   |   |
| Crank speed variation, at most | 0.1 |   |   |   |   |
| Tempo error, at most | 0.01 |   |   |   |   |
| First full stroke, s, at most | 2 |   |   |   |   |
| Pushrod force, N, at most | 60 |   |   |   |   |
| Drive voltage, V, at most | 22 |   |   |   |   |

**Sheet: Notes**

| Notes for the keeper of this workbook |   |
|---|---|
| When a song changes |   |
| • | Open the Songs sheet. Type over the song name and its arm strokes per minute, or use a spare row. Set the show controller to the voltage shown. |
| • | Read the last column. "Meets all" means the song is within Schedule B. Otherwise it names the requirement that is not met. |
| • | With the recommended arrangement, songs from 49 to 130 strokes per minute meet Schedule B. Slower songs fail on smoothness (B2.5); faster ones need more than 22 V (B2.10). |
| To experiment |   |
| • | Use the Try it sheet. It has its own hole, pushrod, gearmotor and voltage, and leaves the Summary and Songs sheets alone. |
| • | Clear "Your own voltage" to return to the calculated voltage. |
| After the arm is built |   |
| • | Time 50 strokes of one song with a stopwatch and compare with "Strokes per minute at that voltage" on the Songs sheet. If the arm is, say, 3% slow, reduce both the "No-load speed" and the "Stall torque" of the gearmotor on the Data sheet by 3%. All the voltages then correct themselves. |
| • | Do this with the arm warm, after about half an hour of running. |
| How the model works |   |
| • | Motion: the exact geometry of crank, pushrod and forearm on drawing DCM-2611-SK1 rev B. |
| • | Loads: weight and inertia of the forearm parts as weighed (AM-07), 0.18 N·m drag at the elbow opposing the motion, pushrod weight and inertia, crank disc, and the gearmotor rotor seen through its gears. |
| • | Gearmotor: the straight speed-torque line on the Tarrow data sheet, moved in proportion to voltage and continued past no-load speed when the arm drives the motor. The line already includes gearhead and brush losses, so the 75% efficiency figure is not applied again. |
| • | Start: voltage rises in a straight line over 0.8 s from rest at the bottom of the stroke. The "Run" sheets solve this in steps of 0.004 s. The "Turn" sheets solve one steady turn in 2° steps and work back from tempo to voltage. |
| • | Torque is reported as the larger of two figures: what the motor develops, and what reaches the crank after turning its own rotor. |
| Assumptions and limits |   |
| • | The pushrod is treated as half its 74 g at each pin. Against a full treatment of the rod this overstates the pushrod force by about 0.4 N, on the safe side. |
| • | String pitch of 10.4 mm is measured square to the strings. The DXF spaces them 10.4 mm vertically, which is 0.5 mm narrower over the six; the pick clearance shown is the smaller of the two readings. |
| • | Gear backlash (up to 1.0° at the crank) is not modeled. The load on the gearmotor reverses twice in every stroke, so a faint click at the reversals is possible. At the fastest song the pushrod also goes briefly into tension, so fit rod ends without play. |
| • | Data-sheet values are for 20 °C. "High Water Come Calling" has the least margin on smoothness: it would still pass with the gearmotor about 25% softer in speed under load, or with the forearm about 25% heavier. A warm motor is softer than a cold one, so this margin matters. |
| • | The crank is taken to turn one way only. If the voltage is too low to lift the arm, the model shows it stopping, not rolling back. |
| About the workbook |   |
| • | There are no macros and no links to other files. It needs no special functions and works in Excel 2010 or later. Gray tabs are working sheets. |
| • | Sheets are protected without a password to prevent slips. Review &gt; Unprotect Sheet removes it. |

**Sheet: Checks**

| Checks on the model |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Evidence that the workbook agrees with the bench, the drawing and a separate calculation. |   |   |   |   |   |   |   |   |   |
| Against Ms. Matthews's bench checks (AM-07) |   |   |   |   |   |   |   |   |   |
| Quantity | Model | Bench | Difference |   |   |   |   |   |   |
| Mass of forearm, g | 1199 | 1201 | -0.0017 |   |   |   |   |   |   |
| Weight moment about elbow, arm level, N·m | 2.306 | 2.3072 | -0.0006 |   |   |   |   |   |   |
| Drag torque at elbow, N·m | 0.18 | 0.1805 | -0.003 |   |   |   |   |   |   |
| Against the drawing |   |   |   |   |   |   |   |   |   |
| Quantity | Model | Drawing | Difference |   |   |   |   |   |   |
| Pushrod length with H2 pin and forearm as drawn at 29°, mm | 260.002 | 260 | 0.0022 |   |   |   |   |   |   |
| Crank radius as drawn, mm | 25 | 25.0036 | -0.0036 |   |   |   |   |   |   |
| Workbook against itself (settings on "Try it") |   |   |   |   |   |   |   |   |   |
| Quantity | Run in time | Steady turn | Difference |   |   |   |   |   |   |
| Strokes per minute, last full turn of the run | 96.0631 | 96.0631 | -0 |   |   |   |   |   |   |
| Work per turn, J: gearmotor against elbow drag | 0.1651 | 0.1651 | 0 |   |   |   |   |   |   |
| Against a separate calculation, as issued March 18, 2026 |   |   |   |   |   |   |   |   |   |
| A second program, with the pushrod as a solid bar and a different solution method. Its figures are fixed; the workbook figures are live and agree while the songs and arrangement are unchanged. |   |   |   |   |   |   |   |   |   |
| Song | Voltage, V | Strokes/min, workbook | Strokes/min, separate | Speed variation, workbook | Speed variation, separate | First stroke s, workbook | First stroke s, separate | Largest push N, workbook | Largest push N, separate |
| Sunup at the Gin | 12.9 | 75.9216 | 75.9216 | 0.0651 | 0.0651 | 1.2085 | 1.2085 | 25.8936 | 25.5246 |
| High Water Come Calling | 10.6 | 62.2838 | 62.2838 | 0.0775 | 0.0775 | 1.3823 | 1.3823 | 23.3186 | 22.9623 |
| Miss Odessa's Kitchen | 16.3 | 96.0631 | 96.0631 | 0.0551 | 0.0551 | 1.0414 | 1.0414 | 30.6507 | 30.2425 |
| Number Nine Highway Shuffle | 11.2 | 65.8429 | 65.8429 | 0.0736 | 0.0736 | 1.3301 | 1.3301 | 23.9418 | 23.5811 |
| Long Row Home | 14.3 | 84.2173 | 84.2173 | 0.0601 | 0.0601 | 1.1301 | 1.1301 | 27.7087 | 27.3326 |
| Porter Bayou Breakdown | 20 | 117.966 | 117.966 | 0.0498 | 0.0499 | 0.924 | 0.924 | 37.0903 | 36.6512 |
| Crank holes: swing of the forearm, degrees |   |   |   |   |   |   |   |   |   |
| Hole | Pushrod 245 mm | Pushrod 259.5 mm | Pushrod 275 mm | 26° ± 2° possible? |   |   |   |   |   |
| H1 | 21.1739 | 20.9516 | 21.1473 | No |   |   |   |   |   |
| H2 | 26.5794 | 26.2741 | 26.5116 | Yes |   |   |   |   |   |
| H3 | 32.0666 | 31.6564 | 31.9297 | No |   |   |   |   |   |
| The other gearmotor, same hole and pushrod |   |   |   |   |   |   |   |   |   |
| Gearmotor | Name |   |   |   |   |   |   |   |   |
| Gearmotor not chosen on the Songs sheet | TD37-24 |   |   |   |   |   |   |   |   |
| Song | Voltage, V | Strokes/min | Speed variation | Limit | RMS torque, N·m | Finding on B2.5 |   |   |   |
| Sunup at the Gin | 12.3 | 76.0525 | 0.1559 | 0.1 | 0.346 | Does not meet |   |   |   |
| High Water Come Calling | 10.1 | 62.0559 | 0.1865 | 0.1 | 0.3445 | Does not meet |   |   |   |
| Miss Odessa's Kitchen | 15.5 | 96.313 | 0.1322 | 0.1 | 0.354 | Does not meet |   |   |   |
| Number Nine Highway Shuffle | 10.7 | 65.8808 | 0.1764 | 0.1 | 0.3447 | Does not meet |   |   |   |
| Long Row Home | 13.6 | 84.2942 | 0.1441 | 0.1 | 0.3483 | Does not meet |   |   |   |
| Porter Bayou Breakdown | 18.9 | 117.763 | 0.1206 | 0.1 | 0.3724 | Does not meet |   |   |   |

**Sheet: Picture**

| Points for the linkage picture on "Try it" |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet. No inputs here. mm from the elbow; audience side. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Now |   |   | Bottom |   |   | (half turn) |   | Top |   | Limit lines |   |   |   |   |
| angle | -0.496 | -0.5138 |   | -2.0668 | -0.735 |   | 1.0748 | -0.2764 |   |   | 0 | 16 | 42 | 60 | -60 |
| shaft | -30 | -280 |   | -30 | -280 |   | -30 | -280 |   |   | 5 | 16 | 42 | 60 | -60 |
| crank pin | -8.0129 | -291.898 |   | -41.8982 | -301.987 |   | -18.1018 | -258.013 |   |   |   |   |   |   |   |
| rod pin | 95.7958 | -54.0663 |   | 81.6048 | -73.7608 |   | 105.825 | -30.0166 |   |   |   |   |   |   |   |
| elbow | 0 | 0 |   | 0 | 0 |   | 0 | 0 | 0 | 0 |   |   |   |   |   |
| pick tip | 294.354 | -166.131 |   | 250.749 | -226.647 |   | 325.172 | -92.2328 | 325.173 | -92.2327 |   |   |   |   |   |
| Strings |   |   | Pick path |   |   | Crank circle |   |   |   |   |   |   |   |   |   |
| 196 | -152.054 |   | 325.173 | -92.2327 |   | -5 | -280 |   |   |   |   |   |   |   |   |
| 400 | -123.384 |   | 321.411 | -104.588 |   | -5.8519 | -273.529 |   |   |   |   |   |   |   |   |
| 196 | -162.556 |   | 317.181 | -116.792 |   | -8.3494 | -267.5 |   |   |   |   |   |   |   |   |
| 400 | -133.886 |   | 312.487 | -128.824 |   | -12.3223 | -262.322 |   |   |   |   |   |   |   |   |
| 196 | -173.059 |   | 307.337 | -140.669 |   | -17.5 | -258.349 |   |   |   |   |   |   |   |   |
| 400 | -144.388 |   | 301.739 | -152.308 |   | -23.5295 | -255.852 |   |   |   |   |   |   |   |   |
| 196 | -183.561 |   | 295.7 | -163.725 |   | -30 | -255 |   |   |   |   |   |   |   |   |
| 400 | -154.89 |   | 289.229 | -174.902 |   | -36.4705 | -255.852 |   |   |   |   |   |   |   |   |
| 196 | -194.063 |   | 282.335 | -185.824 |   | -42.5 | -258.349 |   |   |   |   |   |   |   |   |
| 400 | -165.393 |   | 275.03 | -196.475 |   | -47.6777 | -262.322 |   |   |   |   |   |   |   |   |
| 196 | -204.565 |   | 267.323 | -206.839 |   | -51.6506 | -267.5 |   |   |   |   |   |   |   |   |
| 400 | -175.895 |   | 259.225 | -216.901 |   | -54.1481 | -273.529 |   |   |   |   |   |   |   |   |
|   |   |   | 250.749 | -226.647 |   | -55 | -280 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -54.1481 | -286.471 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -51.6506 | -292.5 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -47.6777 | -297.678 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -42.5 | -301.651 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -36.4705 | -304.148 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -30 | -305 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -23.5295 | -304.148 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -17.5 | -301.651 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -12.3223 | -297.678 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -8.3494 | -292.5 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -5.8519 | -286.471 |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | -5 | -280 |   |   |   |   |   |   |   |   |

**Sheet: Run try**

| Start from rest, step by step in time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet. No inputs here. Each row is one time step, solved at its mid-point. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set voltage, V | Crank radius, m | Pushrod, m | Elbow to pin, m | Shaft x, m | Shaft y, m | Fixed inertia at crank, kg·m² | Forearm inertia at elbow, kg·m² | Forearm weight moment, N·m | Rod weight at crank pin, N | Drag, N·m | Torque per volt | Torque per rad/s | Rotor inertia at output | Step | Crank angle at bottom, rad |
| 16.3 | 0.025 | 0.2595 | 0.11 | -0.03 | -0.28 | 0.0081 | 0.0622 | 2.3459 | 0.3628 | 0.18 | 0.6042 | 0.9751 | 0.008 | 0.004 | -2.0668 |
| Time, s | Voltage, V | Crank angle, rad | Pin x, m | Pin y, m | Pin to elbow, m | Forearm direction, rad | Pushrod direction, rad | Forearm turn per crank turn | Pushrod turn per crank turn | Rate of change of forearm ratio | Inertia at crank, kg·m² | Half rate of inertia change | Load torque at crank, N·m | Crank speed at end of step, rad/s | Crank angle at end of step, rad |
| 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 | -2.0668 |
| 0.002 | 0.0408 | -2.0668 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0043 | 0.0115 | -2.0668 |
| 0.006 | 0.1222 | -2.0668 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0043 | 0.0382 | -2.0667 |
| 0.01 | 0.2037 | -2.0666 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0042 | 0.0741 | -2.0665 |
| 0.014 | 0.2853 | -2.0663 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0.0001 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0041 | 0.1156 | -2.0661 |
| 0.018 | 0.3668 | -2.0658 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0749 | 0.0002 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0039 | 0.1606 | -2.0655 |
| 0.022 | 0.4482 | -2.0652 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0749 | 0.0003 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0036 | 0.2075 | -2.0648 |
| 0.026 | 0.5298 | -2.0644 | -0.0418 | -0.302 | 0.3049 | -0.735 | 1.075 | 0.0005 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0033 | 0.2558 | -2.0639 |
| 0.03 | 0.6112 | -2.0633 | -0.0418 | -0.302 | 0.3049 | -0.735 | 1.0751 | 0.0007 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0029 | 0.3047 | -2.0628 |
| 0.034 | 0.6927 | -2.0621 | -0.0418 | -0.302 | 0.3049 | -0.735 | 1.0752 | 0.001 | 0.0962 | 0.2115 | 0.0081 | 0 | -0.0024 | 0.354 | -2.0614 |
| 0.038 | 0.7742 | -2.0607 | -0.0418 | -0.3021 | 0.3049 | -0.7349 | 1.0754 | 0.0013 | 0.0962 | 0.2115 | 0.0081 | 0 | -0.0018 | 0.4036 | -2.0599 |
| 0.042 | 0.8558 | -2.0591 | -0.0417 | -0.3021 | 0.3049 | -0.7349 | 1.0755 | 0.0016 | 0.0962 | 0.2115 | 0.0081 | 0 | -0.0011 | 0.4532 | -2.0582 |
| 0.046 | 0.9373 | -2.0573 | -0.0417 | -0.3021 | 0.305 | -0.7349 | 1.0757 | 0.002 | 0.0961 | 0.2115 | 0.0081 | 0 | -0.0004 | 0.5029 | -2.0563 |
| 0.05 | 1.0188 | -2.0553 | -0.0416 | -0.3021 | 0.305 | -0.7349 | 1.0759 | 0.0024 | 0.0961 | 0.2115 | 0.0081 | 0 | 0.0005 | 0.5526 | -2.0542 |
| 0.054 | 1.1002 | -2.0531 | -0.0416 | -0.3021 | 0.305 | -0.7349 | 1.0761 | 0.0029 | 0.096 | 0.2116 | 0.0081 | 0 | 0.0014 | 0.6022 | -2.0519 |
| 0.058 | 1.1818 | -2.0506 | -0.0415 | -0.3022 | 0.305 | -0.7349 | 1.0763 | 0.0034 | 0.096 | 0.2116 | 0.0081 | 0 | 0.0024 | 0.6518 | -2.0494 |
| 0.062 | 1.2632 | -2.048 | -0.0415 | -0.3022 | 0.305 | -0.7349 | 1.0766 | 0.004 | 0.0959 | 0.2116 | 0.0081 | 0.0001 | 0.0035 | 0.7012 | -2.0467 |
| 0.066 | 1.3447 | -2.0452 | -0.0414 | -0.3022 | 0.3051 | -0.7349 | 1.0769 | 0.0046 | 0.0959 | 0.2117 | 0.0081 | 0.0001 | 0.0046 | 0.7507 | -2.0438 |
| 0.07 | 1.4263 | -2.0422 | -0.0414 | -0.3023 | 0.3051 | -0.7349 | 1.0771 | 0.0052 | 0.0958 | 0.2117 | 0.0081 | 0.0001 | 0.0059 | 0.8 | -2.0407 |
| 0.074 | 1.5077 | -2.039 | -0.0413 | -0.3023 | 0.3051 | -0.7349 | 1.0774 | 0.0059 | 0.0957 | 0.2117 | 0.0081 | 0.0001 | 0.0072 | 0.8492 | -2.0374 |
| 0.078 | 1.5893 | -2.0356 | -0.0412 | -0.3023 | 0.3051 | -0.7349 | 1.0778 | 0.0066 | 0.0956 | 0.2118 | 0.0081 | 0.0001 | 0.0086 | 0.8984 | -2.0339 |
| 0.082 | 1.6707 | -2.032 | -0.0411 | -0.3024 | 0.3052 | -0.7348 | 1.0781 | 0.0074 | 0.0955 | 0.2118 | 0.0081 | 0.0001 | 0.0101 | 0.9475 | -2.0302 |
| 0.086 | 1.7523 | -2.0282 | -0.041 | -0.3024 | 0.3052 | -0.7348 | 1.0785 | 0.0082 | 0.0954 | 0.2118 | 0.0081 | 0.0001 | 0.0117 | 0.9965 | -2.0263 |
| 0.09 | 1.8337 | -2.0243 | -0.041 | -0.3025 | 0.3052 | -0.7348 | 1.0789 | 0.009 | 0.0953 | 0.2119 | 0.0081 | 0.0001 | 0.0133 | 1.0454 | -2.0222 |
| 0.094 | 1.9152 | -2.0201 | -0.0409 | -0.3025 | 0.3053 | -0.7347 | 1.0793 | 0.0099 | 0.0952 | 0.2119 | 0.0081 | 0.0001 | 0.0151 | 1.0942 | -2.0179 |
| 0.098 | 1.9968 | -2.0157 | -0.0408 | -0.3026 | 0.3053 | -0.7347 | 1.0797 | 0.0108 | 0.0951 | 0.2119 | 0.0081 | 0.0001 | 0.0169 | 1.1429 | -2.0134 |
| 0.102 | 2.0783 | -2.0111 | -0.0407 | -0.3026 | 0.3053 | -0.7346 | 1.0801 | 0.0118 | 0.095 | 0.2119 | 0.0081 | 0.0002 | 0.0188 | 1.1916 | -2.0088 |
| 0.106 | 2.1597 | -2.0064 | -0.0405 | -0.3027 | 0.3054 | -0.7346 | 1.0806 | 0.0128 | 0.0949 | 0.212 | 0.0081 | 0.0002 | 0.0208 | 1.2401 | -2.0039 |
| 0.11 | 2.2412 | -2.0014 | -0.0404 | -0.3027 | 0.3054 | -0.7345 | 1.081 | 0.0138 | 0.0947 | 0.212 | 0.0081 | 0.0002 | 0.0228 | 1.2886 | -1.9989 |
| 0.114 | 2.3228 | -1.9963 | -0.0403 | -0.3028 | 0.3054 | -0.7344 | 1.0815 | 0.0149 | 0.0946 | 0.212 | 0.0081 | 0.0002 | 0.025 | 1.3369 | -1.9936 |
| 0.118 | 2.4043 | -1.9909 | -0.0402 | -0.3028 | 0.3055 | -0.7343 | 1.082 | 0.0161 | 0.0945 | 0.212 | 0.0081 | 0.0002 | 0.0272 | 1.3852 | -1.9882 |
| 0.122 | 2.4857 | -1.9854 | -0.0401 | -0.3029 | 0.3055 | -0.7343 | 1.0825 | 0.0173 | 0.0943 | 0.212 | 0.0081 | 0.0002 | 0.0295 | 1.4334 | -1.9825 |
| 0.126 | 2.5673 | -1.9796 | -0.0399 | -0.3029 | 0.3056 | -0.7341 | 1.0831 | 0.0185 | 0.0941 | 0.212 | 0.0081 | 0.0002 | 0.0319 | 1.4815 | -1.9767 |
| 0.13 | 2.6488 | -1.9737 | -0.0398 | -0.303 | 0.3056 | -0.734 | 1.0836 | 0.0197 | 0.094 | 0.212 | 0.0081 | 0.0003 | 0.0343 | 1.5295 | -1.9707 |
| 0.134 | 2.7302 | -1.9676 | -0.0397 | -0.3031 | 0.3056 | -0.7339 | 1.0842 | 0.021 | 0.0938 | 0.212 | 0.0081 | 0.0003 | 0.0369 | 1.5774 | -1.9645 |
| 0.138 | 2.8117 | -1.9613 | -0.0395 | -0.3031 | 0.3057 | -0.7338 | 1.0848 | 0.0224 | 0.0936 | 0.2119 | 0.0081 | 0.0003 | 0.0395 | 1.6252 | -1.958 |
| 0.142 | 2.8933 | -1.9548 | -0.0394 | -0.3032 | 0.3057 | -0.7336 | 1.0854 | 0.0237 | 0.0934 | 0.2119 | 0.0081 | 0.0003 | 0.0422 | 1.6729 | -1.9515 |
| 0.146 | 2.9747 | -1.9481 | -0.0392 | -0.3032 | 0.3058 | -0.7335 | 1.086 | 0.0252 | 0.0932 | 0.2119 | 0.0081 | 0.0003 | 0.045 | 1.7206 | -1.9447 |
| 0.15 | 3.0562 | -1.9412 | -0.039 | -0.3033 | 0.3058 | -0.7333 | 1.0867 | 0.0266 | 0.0929 | 0.2118 | 0.0081 | 0.0004 | 0.0479 | 1.7681 | -1.9377 |
| 0.154 | 3.1378 | -1.9341 | -0.0389 | -0.3034 | 0.3058 | -0.7331 | 1.0873 | 0.0281 | 0.0927 | 0.2117 | 0.0081 | 0.0004 | 0.0508 | 1.8155 | -1.9305 |
| 0.158 | 3.2193 | -1.9269 | -0.0387 | -0.3034 | 0.3059 | -0.7329 | 1.088 | 0.0296 | 0.0925 | 0.2117 | 0.0081 | 0.0004 | 0.0539 | 1.8629 | -1.9232 |
| 0.162 | 3.3007 | -1.9194 | -0.0385 | -0.3035 | 0.3059 | -0.7327 | 1.0887 | 0.0312 | 0.0922 | 0.2116 | 0.0081 | 0.0004 | 0.057 | 1.9101 | -1.9156 |
| 0.166 | 3.3822 | -1.9118 | -0.0384 | -0.3036 | 0.306 | -0.7324 | 1.0894 | 0.0328 | 0.0919 | 0.2115 | 0.0082 | 0.0004 | 0.0602 | 1.9573 | -1.9079 |
| 0.17 | 3.4638 | -1.9039 | -0.0382 | -0.3036 | 0.306 | -0.7321 | 1.0901 | 0.0345 | 0.0917 | 0.2113 | 0.0082 | 0.0005 | 0.0634 | 2.0043 | -1.9 |
| 0.174 | 3.5452 | -1.8959 | -0.038 | -0.3037 | 0.3061 | -0.7319 | 1.0909 | 0.0362 | 0.0914 | 0.2112 | 0.0082 | 0.0005 | 0.0668 | 2.0513 | -1.8918 |
| 0.178 | 3.6267 | -1.8877 | -0.0378 | -0.3038 | 0.3061 | -0.7316 | 1.0916 | 0.0379 | 0.0911 | 0.2111 | 0.0082 | 0.0005 | 0.0702 | 2.0981 | -1.8836 |
| 0.182 | 3.7083 | -1.8793 | -0.0376 | -0.3038 | 0.3061 | -0.7312 | 1.0924 | 0.0397 | 0.0907 | 0.2109 | 0.0082 | 0.0005 | 0.0737 | 2.1449 | -1.8751 |
| 0.186 | 3.7898 | -1.8708 | -0.0374 | -0.3039 | 0.3062 | -0.7309 | 1.0931 | 0.0415 | 0.0904 | 0.2107 | 0.0082 | 0.0005 | 0.0773 | 2.1915 | -1.8664 |
| 0.19 | 3.8712 | -1.862 | -0.0372 | -0.3039 | 0.3062 | -0.7305 | 1.0939 | 0.0433 | 0.0901 | 0.2105 | 0.0082 | 0.0006 | 0.0809 | 2.2381 | -1.8575 |
| 0.194 | 3.9527 | -1.853 | -0.037 | -0.304 | 0.3062 | -0.7301 | 1.0947 | 0.0452 | 0.0897 | 0.2103 | 0.0082 | 0.0006 | 0.0847 | 2.2846 | -1.8485 |
| 0.198 | 4.0343 | -1.8439 | -0.0367 | -0.3041 | 0.3063 | -0.7297 | 1.0956 | 0.0471 | 0.0893 | 0.21 | 0.0082 | 0.0006 | 0.0885 | 2.3309 | -1.8393 |
| 0.202 | 4.1158 | -1.8346 | -0.0365 | -0.3041 | 0.3063 | -0.7292 | 1.0964 | 0.0491 | 0.089 | 0.2097 | 0.0082 | 0.0006 | 0.0924 | 2.3772 | -1.8298 |
| 0.206 | 4.1973 | -1.8251 | -0.0363 | -0.3042 | 0.3064 | -0.7288 | 1.0972 | 0.0511 | 0.0886 | 0.2095 | 0.0082 | 0.0007 | 0.0963 | 2.4233 | -1.8202 |
| 0.21 | 4.2787 | -1.8154 | -0.0361 | -0.3043 | 0.3064 | -0.7283 | 1.0981 | 0.0531 | 0.0882 | 0.2091 | 0.0083 | 0.0007 | 0.1004 | 2.4694 | -1.8105 |
| 0.214 | 4.3602 | -1.8055 | -0.0358 | -0.3043 | 0.3064 | -0.7277 | 1.099 | 0.0552 | 0.0877 | 0.2088 | 0.0083 | 0.0007 | 0.1045 | 2.5153 | -1.8005 |

… (1,196 more rows and more columns in the original file)

**Sheet: Turn try**

| Steady running over one crank turn, in 2° steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet. No inputs here. Passes 1 and 2 find the voltage; pass 3 settles at the chosen voltage; pass 4 gives the results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set voltage, V | Crank radius, m | Pushrod, m | Elbow to pin, m | Shaft x, m | Shaft y, m | Fixed inertia at crank, kg·m² | Forearm inertia at elbow, kg·m² | Forearm weight moment, N·m | Rod weight at crank pin, N | Drag, N·m | Torque per volt | Torque per rad/s | Rotor inertia at output | Step | Crank angle at bottom, rad |
| 0 | 0.025 | 0.2595 | 0.11 | -0.03 | -0.28 | 0.0081 | 0.0622 | 2.3459 | 0.3628 | 0.18 | 0.6042 | 0.9751 | 0.008 | 0.0349 | -2.0668 |
| Crank from bottom of stroke, ° | Crank angle, rad | Pin x, m | Pin y, m | Pin to elbow, m | Forearm direction, rad | Pushrod direction, rad | Forearm turn per crank turn | Pushrod turn per crank turn | Rate of change of forearm ratio | Inertia at crank, kg·m² | Half rate of inertia change | Load torque at crank, N·m |   | Speed, pass 1, rad/s | Speed, pass 2 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 10.0531 | 10.138 |
| 1 | -2.0494 | -0.0415 | -0.3022 | 0.305 | -0.7349 | 1.0765 | 0.0037 | 0.096 | 0.2116 | 0.0081 | 0 | 0.0029 |   | 10.0596 | 10.12 |
| 3 | -2.0145 | -0.0407 | -0.3026 | 0.3053 | -0.7347 | 1.0798 | 0.0111 | 0.0951 | 0.2119 | 0.0081 | 0.0001 | 0.0174 |   | 10.0553 | 10.0996 |
| 5 | -1.9795 | -0.0399 | -0.3029 | 0.3056 | -0.7341 | 1.0831 | 0.0185 | 0.0941 | 0.212 | 0.0081 | 0.0002 | 0.0319 |   | 10.0438 | 10.0776 |
| 7 | -1.9446 | -0.0391 | -0.3033 | 0.3058 | -0.7334 | 1.0864 | 0.0259 | 0.093 | 0.2118 | 0.0081 | 0.0003 | 0.0465 |   | 10.0277 | 10.0546 |
| 9 | -1.9097 | -0.0383 | -0.3036 | 0.306 | -0.7323 | 1.0896 | 0.0333 | 0.0919 | 0.2114 | 0.0082 | 0.0004 | 0.061 |   | 10.0087 | 10.031 |
| 11 | -1.8748 | -0.0375 | -0.3039 | 0.3062 | -0.7311 | 1.0928 | 0.0406 | 0.0906 | 0.2108 | 0.0082 | 0.0005 | 0.0756 |   | 9.9878 | 10.0072 |
| 13 | -1.8399 | -0.0366 | -0.3041 | 0.3063 | -0.7295 | 1.0959 | 0.048 | 0.0892 | 0.2099 | 0.0082 | 0.0006 | 0.0901 |   | 9.9658 | 9.9832 |
| 15 | -1.805 | -0.0358 | -0.3043 | 0.3064 | -0.7277 | 1.099 | 0.0553 | 0.0877 | 0.2088 | 0.0083 | 0.0007 | 0.1047 |   | 9.9432 | 9.9593 |
| 17 | -1.7701 | -0.0349 | -0.3045 | 0.3065 | -0.7256 | 1.102 | 0.0626 | 0.0861 | 0.2074 | 0.0083 | 0.0008 | 0.1192 |   | 9.9203 | 9.9356 |
| 19 | -1.7352 | -0.0341 | -0.3047 | 0.3066 | -0.7233 | 1.105 | 0.0698 | 0.0845 | 0.2057 | 0.0084 | 0.0009 | 0.1338 |   | 9.8975 | 9.9122 |
| 21 | -1.7003 | -0.0332 | -0.3048 | 0.3066 | -0.7208 | 1.1079 | 0.0769 | 0.0827 | 0.2039 | 0.0085 | 0.001 | 0.1482 |   | 9.8748 | 9.8891 |
| 23 | -1.6654 | -0.0324 | -0.3049 | 0.3066 | -0.718 | 1.1108 | 0.084 | 0.0809 | 0.2017 | 0.0085 | 0.0011 | 0.1627 |   | 9.8523 | 9.8665 |
| 25 | -1.6305 | -0.0315 | -0.305 | 0.3066 | -0.7149 | 1.1136 | 0.091 | 0.079 | 0.1993 | 0.0086 | 0.0011 | 0.177 |   | 9.8303 | 9.8443 |
| 27 | -1.5956 | -0.0306 | -0.305 | 0.3065 | -0.7116 | 1.1163 | 0.0979 | 0.077 | 0.1966 | 0.0087 | 0.0012 | 0.1913 |   | 9.8087 | 9.8226 |
| 29 | -1.5607 | -0.0297 | -0.305 | 0.3064 | -0.7081 | 1.119 | 0.1047 | 0.075 | 0.1937 | 0.0088 | 0.0013 | 0.2055 |   | 9.7877 | 9.8014 |
| 31 | -1.5258 | -0.0289 | -0.305 | 0.3063 | -0.7043 | 1.1215 | 0.1114 | 0.0729 | 0.1906 | 0.0089 | 0.0013 | 0.2197 |   | 9.7672 | 9.7809 |
| 33 | -1.4909 | -0.028 | -0.3049 | 0.3062 | -0.7003 | 1.124 | 0.118 | 0.0707 | 0.1872 | 0.009 | 0.0014 | 0.2337 |   | 9.7474 | 9.761 |
| 35 | -1.4559 | -0.0271 | -0.3048 | 0.306 | -0.6961 | 1.1265 | 0.1245 | 0.0685 | 0.1835 | 0.0091 | 0.0014 | 0.2475 |   | 9.7282 | 9.7418 |
| 37 | -1.421 | -0.0263 | -0.3047 | 0.3059 | -0.6916 | 1.1288 | 0.1308 | 0.0663 | 0.1796 | 0.0092 | 0.0015 | 0.2613 |   | 9.7097 | 9.7233 |
| 39 | -1.3861 | -0.0254 | -0.3046 | 0.3056 | -0.6869 | 1.1311 | 0.137 | 0.0639 | 0.1755 | 0.0093 | 0.0015 | 0.2749 |   | 9.6919 | 9.7055 |
| 41 | -1.3512 | -0.0246 | -0.3044 | 0.3054 | -0.682 | 1.1333 | 0.1431 | 0.0616 | 0.1711 | 0.0094 | 0.0015 | 0.2883 |   | 9.6749 | 9.6884 |
| 43 | -1.3163 | -0.0237 | -0.3042 | 0.3051 | -0.6769 | 1.1354 | 0.149 | 0.0592 | 0.1666 | 0.0095 | 0.0015 | 0.3015 |   | 9.6586 | 9.6721 |
| 45 | -1.2814 | -0.0229 | -0.304 | 0.3048 | -0.6716 | 1.1374 | 0.1547 | 0.0568 | 0.1618 | 0.0096 | 0.0016 | 0.3145 |   | 9.6432 | 9.6567 |
| 47 | -1.2465 | -0.022 | -0.3037 | 0.3045 | -0.6662 | 1.1394 | 0.1603 | 0.0543 | 0.1568 | 0.0097 | 0.0016 | 0.3273 |   | 9.6285 | 9.642 |
| 49 | -1.2116 | -0.0212 | -0.3034 | 0.3041 | -0.6605 | 1.1412 | 0.1656 | 0.0518 | 0.1516 | 0.0098 | 0.0016 | 0.3399 |   | 9.6147 | 9.6282 |
| 51 | -1.1767 | -0.0204 | -0.3031 | 0.3038 | -0.6546 | 1.143 | 0.1708 | 0.0493 | 0.1462 | 0.0099 | 0.0016 | 0.3522 |   | 9.6017 | 9.6152 |
| 53 | -1.1418 | -0.0196 | -0.3027 | 0.3034 | -0.6485 | 1.1447 | 0.1758 | 0.0468 | 0.1406 | 0.01 | 0.0015 | 0.3642 |   | 9.5896 | 9.6031 |
| 55 | -1.1069 | -0.0188 | -0.3024 | 0.3029 | -0.6423 | 1.1462 | 0.1807 | 0.0442 | 0.1348 | 0.0101 | 0.0015 | 0.3759 |   | 9.5783 | 9.5918 |
| 57 | -1.072 | -0.018 | -0.302 | 0.3025 | -0.6359 | 1.1477 | 0.1853 | 0.0416 | 0.1289 | 0.0102 | 0.0015 | 0.3873 |   | 9.568 | 9.5814 |
| 59 | -1.0371 | -0.0173 | -0.3015 | 0.302 | -0.6294 | 1.1491 | 0.1897 | 0.039 | 0.1228 | 0.0103 | 0.0014 | 0.3984 |   | 9.5585 | 9.572 |
| 61 | -1.0022 | -0.0165 | -0.3011 | 0.3015 | -0.6227 | 1.1505 | 0.1938 | 0.0364 | 0.1166 | 0.0104 | 0.0014 | 0.4091 |   | 9.5499 | 9.5633 |
| 63 | -0.9673 | -0.0158 | -0.3006 | 0.301 | -0.6159 | 1.1517 | 0.1978 | 0.0338 | 0.1102 | 0.0105 | 0.0014 | 0.4195 |   | 9.5421 | 9.5556 |
| 65 | -0.9323 | -0.0151 | -0.3001 | 0.3005 | -0.6089 | 1.1528 | 0.2015 | 0.0312 | 0.1037 | 0.0106 | 0.0013 | 0.4295 |   | 9.5353 | 9.5488 |
| 67 | -0.8974 | -0.0144 | -0.2995 | 0.2999 | -0.6018 | 1.1539 | 0.205 | 0.0286 | 0.0971 | 0.0107 | 0.0012 | 0.439 |   | 9.5294 | 9.5429 |
| 69 | -0.8625 | -0.0137 | -0.299 | 0.2993 | -0.5946 | 1.1548 | 0.2083 | 0.0259 | 0.0903 | 0.0108 | 0.0012 | 0.4482 |   | 9.5243 | 9.5378 |
| 71 | -0.8276 | -0.0131 | -0.2984 | 0.2987 | -0.5872 | 1.1557 | 0.2113 | 0.0233 | 0.0834 | 0.0109 | 0.0011 | 0.4569 |   | 9.5202 | 9.5337 |
| 73 | -0.7927 | -0.0125 | -0.2978 | 0.2981 | -0.5798 | 1.1564 | 0.2141 | 0.0206 | 0.0764 | 0.0109 | 0.001 | 0.4651 |   | 9.5169 | 9.5304 |
| 75 | -0.7578 | -0.0118 | -0.2972 | 0.2974 | -0.5723 | 1.1571 | 0.2167 | 0.018 | 0.0694 | 0.011 | 0.0009 | 0.4729 |   | 9.5145 | 9.5281 |
| 77 | -0.7229 | -0.0113 | -0.2965 | 0.2968 | -0.5647 | 1.1577 | 0.219 | 0.0154 | 0.0622 | 0.0111 | 0.0008 | 0.4801 |   | 9.513 | 9.5266 |
| 79 | -0.688 | -0.0107 | -0.2959 | 0.2961 | -0.557 | 1.1582 | 0.221 | 0.0127 | 0.055 | 0.0111 | 0.0008 | 0.4869 |   | 9.5123 | 9.5259 |
| 81 | -0.6531 | -0.0101 | -0.2952 | 0.2954 | -0.5493 | 1.1586 | 0.2228 | 0.0101 | 0.0476 | 0.0112 | 0.0007 | 0.4931 |   | 9.5126 | 9.5262 |
| 83 | -0.6182 | -0.0096 | -0.2945 | 0.2946 | -0.5415 | 1.1589 | 0.2243 | 0.0074 | 0.0403 | 0.0112 | 0.0006 | 0.4988 |   | 9.5136 | 9.5273 |
| 85 | -0.5833 | -0.0091 | -0.2938 | 0.2939 | -0.5336 | 1.1591 | 0.2256 | 0.0048 | 0.0328 | 0.0113 | 0.0005 | 0.5039 |   | 9.5156 | 9.5292 |
| 87 | -0.5484 | -0.0087 | -0.293 | 0.2932 | -0.5257 | 1.1592 | 0.2266 | 0.0022 | 0.0253 | 0.0113 | 0.0004 | 0.5084 |   | 9.5183 | 9.532 |
| 89 | -0.5135 | -0.0082 | -0.2923 | 0.2924 | -0.5178 | 1.1593 | 0.2274 | -0.0004 | 0.0177 | 0.0113 | 0.0003 | 0.5123 |   | 9.5219 | 9.5356 |
| 91 | -0.4786 | -0.0078 | -0.2915 | 0.2916 | -0.5098 | 1.1592 | 0.2279 | -0.003 | 0.0101 | 0.0113 | 0.0001 | 0.5156 |   | 9.5262 | 9.54 |
| 93 | -0.4437 | -0.0074 | -0.2907 | 0.2908 | -0.5019 | 1.1591 | 0.2281 | -0.0056 | 0.0025 | 0.0113 | 0 | 0.5183 |   | 9.5314 | 9.5451 |
| 95 | -0.4088 | -0.0071 | -0.2899 | 0.29 | -0.4939 | 1.1588 | 0.228 | -0.0082 | -0.0052 | 0.0113 | -0.0001 | 0.5204 |   | 9.5373 | 9.5511 |
| 97 | -0.3738 | -0.0067 | -0.2891 | 0.2892 | -0.486 | 1.1585 | 0.2277 | -0.0108 | -0.0129 | 0.0113 | -0.0002 | 0.5218 |   | 9.544 | 9.5578 |
| 99 | -0.3389 | -0.0064 | -0.2883 | 0.2884 | -0.478 | 1.1581 | 0.2271 | -0.0134 | -0.0206 | 0.0113 | -0.0003 | 0.5225 |   | 9.5515 | 9.5653 |
| 101 | -0.304 | -0.0061 | -0.2875 | 0.2875 | -0.4701 | 1.1575 | 0.2263 | -0.016 | -0.0283 | 0.0113 | -0.0004 | 0.5226 |   | 9.5596 | 9.5735 |
| 103 | -0.2691 | -0.0059 | -0.2866 | 0.2867 | -0.4622 | 1.1569 | 0.2252 | -0.0185 | -0.0361 | 0.0112 | -0.0005 | 0.522 |   | 9.5685 | 9.5824 |
| 105 | -0.2342 | -0.0057 | -0.2858 | 0.2859 | -0.4544 | 1.1562 | 0.2238 | -0.0211 | -0.0438 | 0.0112 | -0.0006 | 0.5208 |   | 9.578 | 9.5919 |
| 107 | -0.1993 | -0.0055 | -0.2849 | 0.285 | -0.4466 | 1.1555 | 0.2221 | -0.0236 | -0.0516 | 0.0112 | -0.0007 | 0.5188 |   | 9.5882 | 9.6021 |

… (143 more rows and more columns in the original file)

**Sheet: Turn songs**

| Steady running over one crank turn, in 2° steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet. No inputs here. Passes 1 and 2 find the voltage; pass 3 settles at the chosen voltage; pass 4 gives the results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set voltage, V | Crank radius, m | Pushrod, m | Elbow to pin, m | Shaft x, m | Shaft y, m | Fixed inertia at crank, kg·m² | Forearm inertia at elbow, kg·m² | Forearm weight moment, N·m | Rod weight at crank pin, N | Drag, N·m | Torque per volt | Torque per rad/s | Rotor inertia at output | Step | Crank angle at bottom, rad |
| 0 | 0.025 | 0.2595 | 0.11 | -0.03 | -0.28 | 0.0081 | 0.0622 | 2.3459 | 0.3628 | 0.18 | 0.6042 | 0.9751 | 0.008 | 0.0349 | -2.0668 |
| Crank from bottom of stroke, ° | Crank angle, rad | Pin x, m | Pin y, m | Pin to elbow, m | Forearm direction, rad | Pushrod direction, rad | Forearm turn per crank turn | Pushrod turn per crank turn | Rate of change of forearm ratio | Inertia at crank, kg·m² | Half rate of inertia change | Load torque at crank, N·m |   | Speed, pass 1, rad/s | Speed, pass 2 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 7.9587 | 8.0253 |
| 1 | -2.0494 | -0.0415 | -0.3022 | 0.305 | -0.7349 | 1.0765 | 0.0037 | 0.096 | 0.2116 | 0.0081 | 0 | 0.0029 |   | 7.9674 | 8.0129 |
| 3 | -2.0145 | -0.0407 | -0.3026 | 0.3053 | -0.7347 | 1.0798 | 0.0111 | 0.0951 | 0.2119 | 0.0081 | 0.0001 | 0.0174 |   | 7.9636 | 7.9968 |
| 5 | -1.9795 | -0.0399 | -0.3029 | 0.3056 | -0.7341 | 1.0831 | 0.0185 | 0.0941 | 0.212 | 0.0081 | 0.0002 | 0.0319 |   | 7.9525 | 7.9786 |
| 7 | -1.9446 | -0.0391 | -0.3033 | 0.3058 | -0.7334 | 1.0864 | 0.0259 | 0.093 | 0.2118 | 0.0081 | 0.0003 | 0.0465 |   | 7.9373 | 7.9591 |
| 9 | -1.9097 | -0.0383 | -0.3036 | 0.306 | -0.7323 | 1.0896 | 0.0333 | 0.0919 | 0.2114 | 0.0082 | 0.0004 | 0.061 |   | 7.9196 | 7.939 |
| 11 | -1.8748 | -0.0375 | -0.3039 | 0.3062 | -0.7311 | 1.0928 | 0.0406 | 0.0906 | 0.2108 | 0.0082 | 0.0005 | 0.0756 |   | 7.9006 | 7.9186 |
| 13 | -1.8399 | -0.0366 | -0.3041 | 0.3063 | -0.7295 | 1.0959 | 0.048 | 0.0892 | 0.2099 | 0.0082 | 0.0006 | 0.0901 |   | 7.8809 | 7.8981 |
| 15 | -1.805 | -0.0358 | -0.3043 | 0.3064 | -0.7277 | 1.099 | 0.0553 | 0.0877 | 0.2088 | 0.0083 | 0.0007 | 0.1047 |   | 7.861 | 7.8776 |
| 17 | -1.7701 | -0.0349 | -0.3045 | 0.3065 | -0.7256 | 1.102 | 0.0626 | 0.0861 | 0.2074 | 0.0083 | 0.0008 | 0.1192 |   | 7.8409 | 7.8572 |
| 19 | -1.7352 | -0.0341 | -0.3047 | 0.3066 | -0.7233 | 1.105 | 0.0698 | 0.0845 | 0.2057 | 0.0084 | 0.0009 | 0.1338 |   | 7.8209 | 7.8371 |
| 21 | -1.7003 | -0.0332 | -0.3048 | 0.3066 | -0.7208 | 1.1079 | 0.0769 | 0.0827 | 0.2039 | 0.0085 | 0.001 | 0.1482 |   | 7.8012 | 7.8172 |
| 23 | -1.6654 | -0.0324 | -0.3049 | 0.3066 | -0.718 | 1.1108 | 0.084 | 0.0809 | 0.2017 | 0.0085 | 0.0011 | 0.1627 |   | 7.7816 | 7.7976 |
| 25 | -1.6305 | -0.0315 | -0.305 | 0.3066 | -0.7149 | 1.1136 | 0.091 | 0.079 | 0.1993 | 0.0086 | 0.0011 | 0.177 |   | 7.7624 | 7.7783 |
| 27 | -1.5956 | -0.0306 | -0.305 | 0.3065 | -0.7116 | 1.1163 | 0.0979 | 0.077 | 0.1966 | 0.0087 | 0.0012 | 0.1913 |   | 7.7435 | 7.7594 |
| 29 | -1.5607 | -0.0297 | -0.305 | 0.3064 | -0.7081 | 1.119 | 0.1047 | 0.075 | 0.1937 | 0.0088 | 0.0013 | 0.2055 |   | 7.7251 | 7.7409 |
| 31 | -1.5258 | -0.0289 | -0.305 | 0.3063 | -0.7043 | 1.1215 | 0.1114 | 0.0729 | 0.1906 | 0.0089 | 0.0013 | 0.2197 |   | 7.707 | 7.7228 |
| 33 | -1.4909 | -0.028 | -0.3049 | 0.3062 | -0.7003 | 1.124 | 0.118 | 0.0707 | 0.1872 | 0.009 | 0.0014 | 0.2337 |   | 7.6894 | 7.7052 |
| 35 | -1.4559 | -0.0271 | -0.3048 | 0.306 | -0.6961 | 1.1265 | 0.1245 | 0.0685 | 0.1835 | 0.0091 | 0.0014 | 0.2475 |   | 7.6723 | 7.688 |
| 37 | -1.421 | -0.0263 | -0.3047 | 0.3059 | -0.6916 | 1.1288 | 0.1308 | 0.0663 | 0.1796 | 0.0092 | 0.0015 | 0.2613 |   | 7.6557 | 7.6714 |
| 39 | -1.3861 | -0.0254 | -0.3046 | 0.3056 | -0.6869 | 1.1311 | 0.137 | 0.0639 | 0.1755 | 0.0093 | 0.0015 | 0.2749 |   | 7.6396 | 7.6553 |
| 41 | -1.3512 | -0.0246 | -0.3044 | 0.3054 | -0.682 | 1.1333 | 0.1431 | 0.0616 | 0.1711 | 0.0094 | 0.0015 | 0.2883 |   | 7.624 | 7.6397 |
| 43 | -1.3163 | -0.0237 | -0.3042 | 0.3051 | -0.6769 | 1.1354 | 0.149 | 0.0592 | 0.1666 | 0.0095 | 0.0015 | 0.3015 |   | 7.609 | 7.6247 |
| 45 | -1.2814 | -0.0229 | -0.304 | 0.3048 | -0.6716 | 1.1374 | 0.1547 | 0.0568 | 0.1618 | 0.0096 | 0.0016 | 0.3145 |   | 7.5946 | 7.6103 |
| 47 | -1.2465 | -0.022 | -0.3037 | 0.3045 | -0.6662 | 1.1394 | 0.1603 | 0.0543 | 0.1568 | 0.0097 | 0.0016 | 0.3273 |   | 7.5807 | 7.5964 |
| 49 | -1.2116 | -0.0212 | -0.3034 | 0.3041 | -0.6605 | 1.1412 | 0.1656 | 0.0518 | 0.1516 | 0.0098 | 0.0016 | 0.3399 |   | 7.5675 | 7.5832 |
| 51 | -1.1767 | -0.0204 | -0.3031 | 0.3038 | -0.6546 | 1.143 | 0.1708 | 0.0493 | 0.1462 | 0.0099 | 0.0016 | 0.3522 |   | 7.5549 | 7.5706 |
| 53 | -1.1418 | -0.0196 | -0.3027 | 0.3034 | -0.6485 | 1.1447 | 0.1758 | 0.0468 | 0.1406 | 0.01 | 0.0015 | 0.3642 |   | 7.5429 | 7.5586 |
| 55 | -1.1069 | -0.0188 | -0.3024 | 0.3029 | -0.6423 | 1.1462 | 0.1807 | 0.0442 | 0.1348 | 0.0101 | 0.0015 | 0.3759 |   | 7.5316 | 7.5473 |
| 57 | -1.072 | -0.018 | -0.302 | 0.3025 | -0.6359 | 1.1477 | 0.1853 | 0.0416 | 0.1289 | 0.0102 | 0.0015 | 0.3873 |   | 7.521 | 7.5367 |
| 59 | -1.0371 | -0.0173 | -0.3015 | 0.302 | -0.6294 | 1.1491 | 0.1897 | 0.039 | 0.1228 | 0.0103 | 0.0014 | 0.3984 |   | 7.511 | 7.5267 |
| 61 | -1.0022 | -0.0165 | -0.3011 | 0.3015 | -0.6227 | 1.1505 | 0.1938 | 0.0364 | 0.1166 | 0.0104 | 0.0014 | 0.4091 |   | 7.5017 | 7.5174 |
| 63 | -0.9673 | -0.0158 | -0.3006 | 0.301 | -0.6159 | 1.1517 | 0.1978 | 0.0338 | 0.1102 | 0.0105 | 0.0014 | 0.4195 |   | 7.493 | 7.5087 |
| 65 | -0.9323 | -0.0151 | -0.3001 | 0.3005 | -0.6089 | 1.1528 | 0.2015 | 0.0312 | 0.1037 | 0.0106 | 0.0013 | 0.4295 |   | 7.4851 | 7.5008 |
| 67 | -0.8974 | -0.0144 | -0.2995 | 0.2999 | -0.6018 | 1.1539 | 0.205 | 0.0286 | 0.0971 | 0.0107 | 0.0012 | 0.439 |   | 7.4778 | 7.4936 |
| 69 | -0.8625 | -0.0137 | -0.299 | 0.2993 | -0.5946 | 1.1548 | 0.2083 | 0.0259 | 0.0903 | 0.0108 | 0.0012 | 0.4482 |   | 7.4713 | 7.487 |
| 71 | -0.8276 | -0.0131 | -0.2984 | 0.2987 | -0.5872 | 1.1557 | 0.2113 | 0.0233 | 0.0834 | 0.0109 | 0.0011 | 0.4569 |   | 7.4654 | 7.4812 |
| 73 | -0.7927 | -0.0125 | -0.2978 | 0.2981 | -0.5798 | 1.1564 | 0.2141 | 0.0206 | 0.0764 | 0.0109 | 0.001 | 0.4651 |   | 7.4603 | 7.4761 |
| 75 | -0.7578 | -0.0118 | -0.2972 | 0.2974 | -0.5723 | 1.1571 | 0.2167 | 0.018 | 0.0694 | 0.011 | 0.0009 | 0.4729 |   | 7.4559 | 7.4716 |
| 77 | -0.7229 | -0.0113 | -0.2965 | 0.2968 | -0.5647 | 1.1577 | 0.219 | 0.0154 | 0.0622 | 0.0111 | 0.0008 | 0.4801 |   | 7.4522 | 7.468 |
| 79 | -0.688 | -0.0107 | -0.2959 | 0.2961 | -0.557 | 1.1582 | 0.221 | 0.0127 | 0.055 | 0.0111 | 0.0008 | 0.4869 |   | 7.4492 | 7.465 |
| 81 | -0.6531 | -0.0101 | -0.2952 | 0.2954 | -0.5493 | 1.1586 | 0.2228 | 0.0101 | 0.0476 | 0.0112 | 0.0007 | 0.4931 |   | 7.4469 | 7.4627 |
| 83 | -0.6182 | -0.0096 | -0.2945 | 0.2946 | -0.5415 | 1.1589 | 0.2243 | 0.0074 | 0.0403 | 0.0112 | 0.0006 | 0.4988 |   | 7.4453 | 7.4612 |
| 85 | -0.5833 | -0.0091 | -0.2938 | 0.2939 | -0.5336 | 1.1591 | 0.2256 | 0.0048 | 0.0328 | 0.0113 | 0.0005 | 0.5039 |   | 7.4445 | 7.4603 |
| 87 | -0.5484 | -0.0087 | -0.293 | 0.2932 | -0.5257 | 1.1592 | 0.2266 | 0.0022 | 0.0253 | 0.0113 | 0.0004 | 0.5084 |   | 7.4443 | 7.4602 |
| 89 | -0.5135 | -0.0082 | -0.2923 | 0.2924 | -0.5178 | 1.1593 | 0.2274 | -0.0004 | 0.0177 | 0.0113 | 0.0003 | 0.5123 |   | 7.4449 | 7.4608 |
| 91 | -0.4786 | -0.0078 | -0.2915 | 0.2916 | -0.5098 | 1.1592 | 0.2279 | -0.003 | 0.0101 | 0.0113 | 0.0001 | 0.5156 |   | 7.4462 | 7.4621 |
| 93 | -0.4437 | -0.0074 | -0.2907 | 0.2908 | -0.5019 | 1.1591 | 0.2281 | -0.0056 | 0.0025 | 0.0113 | 0 | 0.5183 |   | 7.4482 | 7.4641 |
| 95 | -0.4088 | -0.0071 | -0.2899 | 0.29 | -0.4939 | 1.1588 | 0.228 | -0.0082 | -0.0052 | 0.0113 | -0.0001 | 0.5204 |   | 7.4508 | 7.4668 |
| 97 | -0.3738 | -0.0067 | -0.2891 | 0.2892 | -0.486 | 1.1585 | 0.2277 | -0.0108 | -0.0129 | 0.0113 | -0.0002 | 0.5218 |   | 7.4542 | 7.4702 |
| 99 | -0.3389 | -0.0064 | -0.2883 | 0.2884 | -0.478 | 1.1581 | 0.2271 | -0.0134 | -0.0206 | 0.0113 | -0.0003 | 0.5225 |   | 7.4583 | 7.4743 |
| 101 | -0.304 | -0.0061 | -0.2875 | 0.2875 | -0.4701 | 1.1575 | 0.2263 | -0.016 | -0.0283 | 0.0113 | -0.0004 | 0.5226 |   | 7.4631 | 7.4791 |
| 103 | -0.2691 | -0.0059 | -0.2866 | 0.2867 | -0.4622 | 1.1569 | 0.2252 | -0.0185 | -0.0361 | 0.0112 | -0.0005 | 0.522 |   | 7.4685 | 7.4845 |
| 105 | -0.2342 | -0.0057 | -0.2858 | 0.2859 | -0.4544 | 1.1562 | 0.2238 | -0.0211 | -0.0438 | 0.0112 | -0.0006 | 0.5208 |   | 7.4746 | 7.4906 |
| 107 | -0.1993 | -0.0055 | -0.2849 | 0.285 | -0.4466 | 1.1555 | 0.2221 | -0.0236 | -0.0516 | 0.0112 | -0.0007 | 0.5188 |   | 7.4813 | 7.4974 |

… (143 more rows and more columns in the original file)

**Sheet: Turn other**

| Steady running over one crank turn, in 2° steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet. No inputs here. Passes 1 and 2 find the voltage; pass 3 settles at the chosen voltage; pass 4 gives the results. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set voltage, V | Crank radius, m | Pushrod, m | Elbow to pin, m | Shaft x, m | Shaft y, m | Fixed inertia at crank, kg·m² | Forearm inertia at elbow, kg·m² | Forearm weight moment, N·m | Rod weight at crank pin, N | Drag, N·m | Torque per volt | Torque per rad/s | Rotor inertia at output | Step | Crank angle at bottom, rad |
| 0 | 0.025 | 0.2595 | 0.11 | -0.03 | -0.28 | 0.0023 | 0.0622 | 2.3459 | 0.3628 | 0.18 | 0.2833 | 0.43 | 0.0022 | 0.0349 | -2.0668 |
| Crank from bottom of stroke, ° | Crank angle, rad | Pin x, m | Pin y, m | Pin to elbow, m | Forearm direction, rad | Pushrod direction, rad | Forearm turn per crank turn | Pushrod turn per crank turn | Rate of change of forearm ratio | Inertia at crank, kg·m² | Half rate of inertia change | Load torque at crank, N·m |   | Speed, pass 1, rad/s | Speed, pass 2 |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   | 7.9587 | 8.0826 |
| 1 | -2.0494 | -0.0415 | -0.3022 | 0.305 | -0.7349 | 1.0765 | 0.0037 | 0.096 | 0.2116 | 0.0023 | 0 | 0.0029 |   | 7.9861 | 8.0845 |
| 3 | -2.0145 | -0.0407 | -0.3026 | 0.3053 | -0.7347 | 1.0798 | 0.0111 | 0.0951 | 0.2119 | 0.0023 | 0.0001 | 0.0174 |   | 7.9697 | 8.0575 |
| 5 | -1.9795 | -0.0399 | -0.3029 | 0.3056 | -0.7341 | 1.0831 | 0.0185 | 0.0941 | 0.212 | 0.0023 | 0.0002 | 0.0319 |   | 7.935 | 8.0183 |
| 7 | -1.9446 | -0.0391 | -0.3033 | 0.3058 | -0.7334 | 1.0864 | 0.0259 | 0.093 | 0.2118 | 0.0023 | 0.0003 | 0.0465 |   | 7.893 | 7.9743 |
| 9 | -1.9097 | -0.0383 | -0.3036 | 0.306 | -0.7323 | 1.0896 | 0.0333 | 0.0919 | 0.2114 | 0.0024 | 0.0004 | 0.061 |   | 7.8482 | 7.9285 |
| 11 | -1.8748 | -0.0375 | -0.3039 | 0.3062 | -0.7311 | 1.0928 | 0.0406 | 0.0906 | 0.2108 | 0.0024 | 0.0005 | 0.0756 |   | 7.8026 | 7.8823 |
| 13 | -1.8399 | -0.0366 | -0.3041 | 0.3063 | -0.7295 | 1.0959 | 0.048 | 0.0892 | 0.2099 | 0.0024 | 0.0006 | 0.0901 |   | 7.757 | 7.8363 |
| 15 | -1.805 | -0.0358 | -0.3043 | 0.3064 | -0.7277 | 1.099 | 0.0553 | 0.0877 | 0.2088 | 0.0025 | 0.0007 | 0.1047 |   | 7.7119 | 7.7909 |
| 17 | -1.7701 | -0.0349 | -0.3045 | 0.3065 | -0.7256 | 1.102 | 0.0626 | 0.0861 | 0.2074 | 0.0025 | 0.0008 | 0.1192 |   | 7.6674 | 7.7461 |
| 19 | -1.7352 | -0.0341 | -0.3047 | 0.3066 | -0.7233 | 1.105 | 0.0698 | 0.0845 | 0.2057 | 0.0026 | 0.0009 | 0.1338 |   | 7.6236 | 7.7022 |
| 21 | -1.7003 | -0.0332 | -0.3048 | 0.3066 | -0.7208 | 1.1079 | 0.0769 | 0.0827 | 0.2039 | 0.0027 | 0.001 | 0.1482 |   | 7.5807 | 7.659 |
| 23 | -1.6654 | -0.0324 | -0.3049 | 0.3066 | -0.718 | 1.1108 | 0.084 | 0.0809 | 0.2017 | 0.0027 | 0.0011 | 0.1627 |   | 7.5386 | 7.6167 |
| 25 | -1.6305 | -0.0315 | -0.305 | 0.3066 | -0.7149 | 1.1136 | 0.091 | 0.079 | 0.1993 | 0.0028 | 0.0011 | 0.177 |   | 7.4974 | 7.5754 |
| 27 | -1.5956 | -0.0306 | -0.305 | 0.3065 | -0.7116 | 1.1163 | 0.0979 | 0.077 | 0.1966 | 0.0029 | 0.0012 | 0.1913 |   | 7.4572 | 7.535 |
| 29 | -1.5607 | -0.0297 | -0.305 | 0.3064 | -0.7081 | 1.119 | 0.1047 | 0.075 | 0.1937 | 0.003 | 0.0013 | 0.2055 |   | 7.418 | 7.4956 |
| 31 | -1.5258 | -0.0289 | -0.305 | 0.3063 | -0.7043 | 1.1215 | 0.1114 | 0.0729 | 0.1906 | 0.0031 | 0.0013 | 0.2197 |   | 7.3797 | 7.4572 |
| 33 | -1.4909 | -0.028 | -0.3049 | 0.3062 | -0.7003 | 1.124 | 0.118 | 0.0707 | 0.1872 | 0.0032 | 0.0014 | 0.2337 |   | 7.3426 | 7.4199 |
| 35 | -1.4559 | -0.0271 | -0.3048 | 0.306 | -0.6961 | 1.1265 | 0.1245 | 0.0685 | 0.1835 | 0.0033 | 0.0014 | 0.2475 |   | 7.3065 | 7.3837 |
| 37 | -1.421 | -0.0263 | -0.3047 | 0.3059 | -0.6916 | 1.1288 | 0.1308 | 0.0663 | 0.1796 | 0.0034 | 0.0015 | 0.2613 |   | 7.2714 | 7.3486 |
| 39 | -1.3861 | -0.0254 | -0.3046 | 0.3056 | -0.6869 | 1.1311 | 0.137 | 0.0639 | 0.1755 | 0.0035 | 0.0015 | 0.2749 |   | 7.2375 | 7.3146 |
| 41 | -1.3512 | -0.0246 | -0.3044 | 0.3054 | -0.682 | 1.1333 | 0.1431 | 0.0616 | 0.1711 | 0.0036 | 0.0015 | 0.2883 |   | 7.2048 | 7.2818 |
| 43 | -1.3163 | -0.0237 | -0.3042 | 0.3051 | -0.6769 | 1.1354 | 0.149 | 0.0592 | 0.1666 | 0.0037 | 0.0015 | 0.3015 |   | 7.1732 | 7.2501 |
| 45 | -1.2814 | -0.0229 | -0.304 | 0.3048 | -0.6716 | 1.1374 | 0.1547 | 0.0568 | 0.1618 | 0.0038 | 0.0016 | 0.3145 |   | 7.1428 | 7.2197 |
| 47 | -1.2465 | -0.022 | -0.3037 | 0.3045 | -0.6662 | 1.1394 | 0.1603 | 0.0543 | 0.1568 | 0.0039 | 0.0016 | 0.3273 |   | 7.1136 | 7.1905 |
| 49 | -1.2116 | -0.0212 | -0.3034 | 0.3041 | -0.6605 | 1.1412 | 0.1656 | 0.0518 | 0.1516 | 0.004 | 0.0016 | 0.3399 |   | 7.0856 | 7.1625 |
| 51 | -1.1767 | -0.0204 | -0.3031 | 0.3038 | -0.6546 | 1.143 | 0.1708 | 0.0493 | 0.1462 | 0.0041 | 0.0016 | 0.3522 |   | 7.0588 | 7.1357 |
| 53 | -1.1418 | -0.0196 | -0.3027 | 0.3034 | -0.6485 | 1.1447 | 0.1758 | 0.0468 | 0.1406 | 0.0042 | 0.0015 | 0.3642 |   | 7.0333 | 7.1102 |
| 55 | -1.1069 | -0.0188 | -0.3024 | 0.3029 | -0.6423 | 1.1462 | 0.1807 | 0.0442 | 0.1348 | 0.0043 | 0.0015 | 0.3759 |   | 7.0091 | 7.086 |
| 57 | -1.072 | -0.018 | -0.302 | 0.3025 | -0.6359 | 1.1477 | 0.1853 | 0.0416 | 0.1289 | 0.0044 | 0.0015 | 0.3873 |   | 6.9861 | 7.0631 |
| 59 | -1.0371 | -0.0173 | -0.3015 | 0.302 | -0.6294 | 1.1491 | 0.1897 | 0.039 | 0.1228 | 0.0045 | 0.0014 | 0.3984 |   | 6.9644 | 7.0414 |
| 61 | -1.0022 | -0.0165 | -0.3011 | 0.3015 | -0.6227 | 1.1505 | 0.1938 | 0.0364 | 0.1166 | 0.0046 | 0.0014 | 0.4091 |   | 6.944 | 7.0211 |
| 63 | -0.9673 | -0.0158 | -0.3006 | 0.301 | -0.6159 | 1.1517 | 0.1978 | 0.0338 | 0.1102 | 0.0047 | 0.0014 | 0.4195 |   | 6.9249 | 7.0021 |
| 65 | -0.9323 | -0.0151 | -0.3001 | 0.3005 | -0.6089 | 1.1528 | 0.2015 | 0.0312 | 0.1037 | 0.0048 | 0.0013 | 0.4295 |   | 6.9072 | 6.9845 |
| 67 | -0.8974 | -0.0144 | -0.2995 | 0.2999 | -0.6018 | 1.1539 | 0.205 | 0.0286 | 0.0971 | 0.0049 | 0.0012 | 0.439 |   | 6.8908 | 6.9682 |
| 69 | -0.8625 | -0.0137 | -0.299 | 0.2993 | -0.5946 | 1.1548 | 0.2083 | 0.0259 | 0.0903 | 0.005 | 0.0012 | 0.4482 |   | 6.8758 | 6.9533 |
| 71 | -0.8276 | -0.0131 | -0.2984 | 0.2987 | -0.5872 | 1.1557 | 0.2113 | 0.0233 | 0.0834 | 0.0051 | 0.0011 | 0.4569 |   | 6.8621 | 6.9397 |
| 73 | -0.7927 | -0.0125 | -0.2978 | 0.2981 | -0.5798 | 1.1564 | 0.2141 | 0.0206 | 0.0764 | 0.0051 | 0.001 | 0.4651 |   | 6.8498 | 6.9276 |
| 75 | -0.7578 | -0.0118 | -0.2972 | 0.2974 | -0.5723 | 1.1571 | 0.2167 | 0.018 | 0.0694 | 0.0052 | 0.0009 | 0.4729 |   | 6.8389 | 6.9168 |
| 77 | -0.7229 | -0.0113 | -0.2965 | 0.2968 | -0.5647 | 1.1577 | 0.219 | 0.0154 | 0.0622 | 0.0053 | 0.0008 | 0.4801 |   | 6.8294 | 6.9075 |
| 79 | -0.688 | -0.0107 | -0.2959 | 0.2961 | -0.557 | 1.1582 | 0.221 | 0.0127 | 0.055 | 0.0053 | 0.0008 | 0.4869 |   | 6.8214 | 6.8996 |
| 81 | -0.6531 | -0.0101 | -0.2952 | 0.2954 | -0.5493 | 1.1586 | 0.2228 | 0.0101 | 0.0476 | 0.0054 | 0.0007 | 0.4931 |   | 6.8147 | 6.8932 |
| 83 | -0.6182 | -0.0096 | -0.2945 | 0.2946 | -0.5415 | 1.1589 | 0.2243 | 0.0074 | 0.0403 | 0.0054 | 0.0006 | 0.4988 |   | 6.8096 | 6.8882 |
| 85 | -0.5833 | -0.0091 | -0.2938 | 0.2939 | -0.5336 | 1.1591 | 0.2256 | 0.0048 | 0.0328 | 0.0055 | 0.0005 | 0.5039 |   | 6.8059 | 6.8847 |
| 87 | -0.5484 | -0.0087 | -0.293 | 0.2932 | -0.5257 | 1.1592 | 0.2266 | 0.0022 | 0.0253 | 0.0055 | 0.0004 | 0.5084 |   | 6.8037 | 6.8827 |
| 89 | -0.5135 | -0.0082 | -0.2923 | 0.2924 | -0.5178 | 1.1593 | 0.2274 | -0.0004 | 0.0177 | 0.0055 | 0.0003 | 0.5123 |   | 6.8029 | 6.8822 |
| 91 | -0.4786 | -0.0078 | -0.2915 | 0.2916 | -0.5098 | 1.1592 | 0.2279 | -0.003 | 0.0101 | 0.0055 | 0.0001 | 0.5156 |   | 6.8037 | 6.8832 |
| 93 | -0.4437 | -0.0074 | -0.2907 | 0.2908 | -0.5019 | 1.1591 | 0.2281 | -0.0056 | 0.0025 | 0.0055 | 0 | 0.5183 |   | 6.806 | 6.8857 |
| 95 | -0.4088 | -0.0071 | -0.2899 | 0.29 | -0.4939 | 1.1588 | 0.228 | -0.0082 | -0.0052 | 0.0055 | -0.0001 | 0.5204 |   | 6.8099 | 6.8898 |
| 97 | -0.3738 | -0.0067 | -0.2891 | 0.2892 | -0.486 | 1.1585 | 0.2277 | -0.0108 | -0.0129 | 0.0055 | -0.0002 | 0.5218 |   | 6.8153 | 6.8954 |
| 99 | -0.3389 | -0.0064 | -0.2883 | 0.2884 | -0.478 | 1.1581 | 0.2271 | -0.0134 | -0.0206 | 0.0055 | -0.0003 | 0.5225 |   | 6.8222 | 6.9026 |
| 101 | -0.304 | -0.0061 | -0.2875 | 0.2875 | -0.4701 | 1.1575 | 0.2263 | -0.016 | -0.0283 | 0.0055 | -0.0004 | 0.5226 |   | 6.8307 | 6.9113 |
| 103 | -0.2691 | -0.0059 | -0.2866 | 0.2867 | -0.4622 | 1.1569 | 0.2252 | -0.0185 | -0.0361 | 0.0054 | -0.0005 | 0.522 |   | 6.8408 | 6.9216 |
| 105 | -0.2342 | -0.0057 | -0.2858 | 0.2859 | -0.4544 | 1.1562 | 0.2238 | -0.0211 | -0.0438 | 0.0054 | -0.0006 | 0.5208 |   | 6.8524 | 6.9335 |
| 107 | -0.1993 | -0.0055 | -0.2849 | 0.285 | -0.4466 | 1.1555 | 0.2221 | -0.0236 | -0.0516 | 0.0054 | -0.0007 | 0.5188 |   | 6.8656 | 6.9469 |

… (143 more rows and more columns in the original file)

**Sheet: Run 1**

| Start from rest, step by step in time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Working sheet. No inputs here. Each row is one time step, solved at its mid-point. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set voltage, V | Crank radius, m | Pushrod, m | Elbow to pin, m | Shaft x, m | Shaft y, m | Fixed inertia at crank, kg·m² | Forearm inertia at elbow, kg·m² | Forearm weight moment, N·m | Rod weight at crank pin, N | Drag, N·m | Torque per volt | Torque per rad/s | Rotor inertia at output | Step | Crank angle at bottom, rad |
| 12.9 | 0.025 | 0.2595 | 0.11 | -0.03 | -0.28 | 0.0081 | 0.0622 | 2.3459 | 0.3628 | 0.18 | 0.6042 | 0.9751 | 0.008 | 0.004 | -2.0668 |
| Time, s | Voltage, V | Crank angle, rad | Pin x, m | Pin y, m | Pin to elbow, m | Forearm direction, rad | Pushrod direction, rad | Forearm turn per crank turn | Pushrod turn per crank turn | Rate of change of forearm ratio | Inertia at crank, kg·m² | Half rate of inertia change | Load torque at crank, N·m | Crank speed at end of step, rad/s | Crank angle at end of step, rad |
| 0 |   |   |   |   |   |   |   |   |   |   |   |   |   | 0 | -2.0668 |
| 0.002 | 0.0323 | -2.0668 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0043 | 0.0095 | -2.0668 |
| 0.006 | 0.0968 | -2.0668 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0043 | 0.0308 | -2.0667 |
| 0.01 | 0.1613 | -2.0666 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0042 | 0.0594 | -2.0665 |
| 0.014 | 0.2258 | -2.0664 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0748 | 0.0001 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0041 | 0.0923 | -2.0662 |
| 0.018 | 0.2903 | -2.066 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0749 | 0.0002 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.004 | 0.1279 | -2.0658 |
| 0.022 | 0.3548 | -2.0655 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.0749 | 0.0003 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0038 | 0.1651 | -2.0652 |
| 0.026 | 0.4193 | -2.0649 | -0.0419 | -0.302 | 0.3049 | -0.735 | 1.075 | 0.0004 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0035 | 0.2033 | -2.0645 |
| 0.03 | 0.4838 | -2.064 | -0.0418 | -0.302 | 0.3049 | -0.735 | 1.075 | 0.0006 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0032 | 0.242 | -2.0636 |
| 0.034 | 0.5483 | -2.0631 | -0.0418 | -0.302 | 0.3049 | -0.735 | 1.0751 | 0.0008 | 0.0963 | 0.2114 | 0.0081 | 0 | -0.0028 | 0.2811 | -2.0625 |
| 0.038 | 0.6128 | -2.0619 | -0.0418 | -0.302 | 0.3049 | -0.735 | 1.0752 | 0.001 | 0.0962 | 0.2115 | 0.0081 | 0 | -0.0023 | 0.3203 | -2.0613 |
| 0.042 | 0.6773 | -2.0607 | -0.0418 | -0.3021 | 0.3049 | -0.7349 | 1.0754 | 0.0013 | 0.0962 | 0.2115 | 0.0081 | 0 | -0.0018 | 0.3596 | -2.06 |
| 0.046 | 0.7418 | -2.0592 | -0.0417 | -0.3021 | 0.3049 | -0.7349 | 1.0755 | 0.0016 | 0.0962 | 0.2115 | 0.0081 | 0 | -0.0012 | 0.3989 | -2.0585 |
| 0.05 | 0.8063 | -2.0576 | -0.0417 | -0.3021 | 0.305 | -0.7349 | 1.0757 | 0.0019 | 0.0961 | 0.2115 | 0.0081 | 0 | -0.0005 | 0.4382 | -2.0568 |
| 0.054 | 0.8708 | -2.0559 | -0.0417 | -0.3021 | 0.305 | -0.7349 | 1.0758 | 0.0023 | 0.0961 | 0.2115 | 0.0081 | 0 | 0.0002 | 0.4775 | -2.0549 |
| 0.058 | 0.9353 | -2.054 | -0.0416 | -0.3021 | 0.305 | -0.7349 | 1.076 | 0.0027 | 0.0961 | 0.2116 | 0.0081 | 0 | 0.001 | 0.5167 | -2.053 |
| 0.062 | 0.9998 | -2.0519 | -0.0416 | -0.3022 | 0.305 | -0.7349 | 1.0762 | 0.0032 | 0.096 | 0.2116 | 0.0081 | 0 | 0.0019 | 0.5559 | -2.0508 |
| 0.066 | 1.0642 | -2.0497 | -0.0415 | -0.3022 | 0.305 | -0.7349 | 1.0764 | 0.0036 | 0.096 | 0.2116 | 0.0081 | 0 | 0.0028 | 0.595 | -2.0485 |
| 0.07 | 1.1287 | -2.0473 | -0.0415 | -0.3022 | 0.305 | -0.7349 | 1.0767 | 0.0041 | 0.0959 | 0.2116 | 0.0081 | 0.0001 | 0.0038 | 0.634 | -2.0461 |
| 0.074 | 1.1932 | -2.0448 | -0.0414 | -0.3022 | 0.3051 | -0.7349 | 1.0769 | 0.0047 | 0.0958 | 0.2117 | 0.0081 | 0.0001 | 0.0048 | 0.673 | -2.0434 |
| 0.078 | 1.2577 | -2.0421 | -0.0414 | -0.3023 | 0.3051 | -0.7349 | 1.0772 | 0.0052 | 0.0958 | 0.2117 | 0.0081 | 0.0001 | 0.0059 | 0.7119 | -2.0407 |
| 0.082 | 1.3222 | -2.0392 | -0.0413 | -0.3023 | 0.3051 | -0.7349 | 1.0774 | 0.0058 | 0.0957 | 0.2117 | 0.0081 | 0.0001 | 0.0071 | 0.7508 | -2.0377 |
| 0.086 | 1.3867 | -2.0362 | -0.0412 | -0.3023 | 0.3051 | -0.7349 | 1.0777 | 0.0065 | 0.0956 | 0.2118 | 0.0081 | 0.0001 | 0.0084 | 0.7896 | -2.0347 |
| 0.09 | 1.4512 | -2.0331 | -0.0411 | -0.3024 | 0.3052 | -0.7348 | 1.078 | 0.0071 | 0.0956 | 0.2118 | 0.0081 | 0.0001 | 0.0097 | 0.8283 | -2.0314 |
| 0.094 | 1.5157 | -2.0297 | -0.0411 | -0.3024 | 0.3052 | -0.7348 | 1.0783 | 0.0078 | 0.0955 | 0.2118 | 0.0081 | 0.0001 | 0.011 | 0.8669 | -2.028 |
| 0.098 | 1.5802 | -2.0263 | -0.041 | -0.3025 | 0.3052 | -0.7348 | 1.0787 | 0.0086 | 0.0954 | 0.2118 | 0.0081 | 0.0001 | 0.0125 | 0.9055 | -2.0245 |
| 0.102 | 1.6447 | -2.0227 | -0.0409 | -0.3025 | 0.3052 | -0.7347 | 1.079 | 0.0093 | 0.0953 | 0.2119 | 0.0081 | 0.0001 | 0.014 | 0.944 | -2.0208 |
| 0.106 | 1.7092 | -2.0189 | -0.0408 | -0.3025 | 0.3053 | -0.7347 | 1.0794 | 0.0101 | 0.0952 | 0.2119 | 0.0081 | 0.0001 | 0.0156 | 0.9824 | -2.0169 |
| 0.11 | 1.7737 | -2.015 | -0.0407 | -0.3026 | 0.3053 | -0.7347 | 1.0797 | 0.011 | 0.0951 | 0.2119 | 0.0081 | 0.0001 | 0.0172 | 1.0208 | -2.0129 |
| 0.114 | 1.8382 | -2.0109 | -0.0407 | -0.3026 | 0.3053 | -0.7346 | 1.0801 | 0.0118 | 0.095 | 0.2119 | 0.0081 | 0.0002 | 0.0189 | 1.0591 | -2.0088 |
| 0.118 | 1.9027 | -2.0066 | -0.0406 | -0.3027 | 0.3054 | -0.7346 | 1.0805 | 0.0127 | 0.0949 | 0.2119 | 0.0081 | 0.0002 | 0.0206 | 1.0973 | -2.0045 |
| 0.122 | 1.9672 | -2.0022 | -0.0405 | -0.3027 | 0.3054 | -0.7345 | 1.081 | 0.0137 | 0.0948 | 0.212 | 0.0081 | 0.0002 | 0.0225 | 1.1355 | -2 |
| 0.126 | 2.0318 | -1.9977 | -0.0404 | -0.3028 | 0.3054 | -0.7344 | 1.0814 | 0.0146 | 0.0946 | 0.212 | 0.0081 | 0.0002 | 0.0244 | 1.1736 | -1.9954 |
| 0.13 | 2.0962 | -1.993 | -0.0402 | -0.3028 | 0.3055 | -0.7344 | 1.0818 | 0.0156 | 0.0945 | 0.212 | 0.0081 | 0.0002 | 0.0263 | 1.2116 | -1.9906 |
| 0.134 | 2.1608 | -1.9882 | -0.0401 | -0.3029 | 0.3055 | -0.7343 | 1.0823 | 0.0167 | 0.0944 | 0.212 | 0.0081 | 0.0002 | 0.0283 | 1.2495 | -1.9857 |
| 0.138 | 2.2252 | -1.9832 | -0.04 | -0.3029 | 0.3055 | -0.7342 | 1.0828 | 0.0177 | 0.0942 | 0.212 | 0.0081 | 0.0002 | 0.0304 | 1.2874 | -1.9806 |
| 0.142 | 2.2898 | -1.978 | -0.0399 | -0.303 | 0.3056 | -0.7341 | 1.0832 | 0.0188 | 0.0941 | 0.212 | 0.0081 | 0.0002 | 0.0325 | 1.3252 | -1.9754 |
| 0.146 | 2.3542 | -1.9727 | -0.0398 | -0.303 | 0.3056 | -0.734 | 1.0837 | 0.0199 | 0.0939 | 0.212 | 0.0081 | 0.0003 | 0.0348 | 1.3629 | -1.97 |
| 0.15 | 2.4188 | -1.9673 | -0.0397 | -0.3031 | 0.3056 | -0.7339 | 1.0842 | 0.0211 | 0.0938 | 0.212 | 0.0081 | 0.0003 | 0.037 | 1.4006 | -1.9645 |
| 0.154 | 2.4832 | -1.9617 | -0.0395 | -0.3031 | 0.3057 | -0.7338 | 1.0848 | 0.0223 | 0.0936 | 0.2119 | 0.0081 | 0.0003 | 0.0394 | 1.4382 | -1.9588 |
| 0.158 | 2.5478 | -1.9559 | -0.0394 | -0.3032 | 0.3057 | -0.7337 | 1.0853 | 0.0235 | 0.0934 | 0.2119 | 0.0081 | 0.0003 | 0.0418 | 1.4757 | -1.953 |
| 0.162 | 2.6122 | -1.95 | -0.0393 | -0.3032 | 0.3058 | -0.7335 | 1.0859 | 0.0247 | 0.0932 | 0.2119 | 0.0081 | 0.0003 | 0.0442 | 1.5132 | -1.947 |
| 0.166 | 2.6768 | -1.944 | -0.0391 | -0.3033 | 0.3058 | -0.7334 | 1.0864 | 0.026 | 0.093 | 0.2118 | 0.0081 | 0.0003 | 0.0467 | 1.5505 | -1.9409 |
| 0.17 | 2.7412 | -1.9378 | -0.039 | -0.3033 | 0.3058 | -0.7332 | 1.087 | 0.0273 | 0.0928 | 0.2118 | 0.0081 | 0.0004 | 0.0493 | 1.5878 | -1.9346 |
| 0.174 | 2.8058 | -1.9314 | -0.0388 | -0.3034 | 0.3059 | -0.733 | 1.0876 | 0.0287 | 0.0926 | 0.2117 | 0.0081 | 0.0004 | 0.052 | 1.6251 | -1.9282 |
| 0.178 | 2.8702 | -1.9249 | -0.0387 | -0.3034 | 0.3059 | -0.7328 | 1.0882 | 0.0301 | 0.0924 | 0.2116 | 0.0081 | 0.0004 | 0.0547 | 1.6622 | -1.9216 |
| 0.182 | 2.9348 | -1.9183 | -0.0385 | -0.3035 | 0.3059 | -0.7326 | 1.0888 | 0.0315 | 0.0922 | 0.2115 | 0.0081 | 0.0004 | 0.0575 | 1.6993 | -1.9149 |
| 0.186 | 2.9992 | -1.9115 | -0.0384 | -0.3036 | 0.306 | -0.7324 | 1.0894 | 0.0329 | 0.0919 | 0.2115 | 0.0082 | 0.0004 | 0.0603 | 1.7363 | -1.908 |
| 0.19 | 3.0638 | -1.9045 | -0.0382 | -0.3036 | 0.306 | -0.7322 | 1.0901 | 0.0344 | 0.0917 | 0.2113 | 0.0082 | 0.0005 | 0.0632 | 1.7732 | -1.901 |
| 0.194 | 3.1282 | -1.8974 | -0.038 | -0.3037 | 0.306 | -0.7319 | 1.0907 | 0.0359 | 0.0914 | 0.2112 | 0.0082 | 0.0005 | 0.0661 | 1.8101 | -1.8938 |
| 0.198 | 3.1928 | -1.8902 | -0.0378 | -0.3037 | 0.3061 | -0.7316 | 1.0914 | 0.0374 | 0.0912 | 0.2111 | 0.0082 | 0.0005 | 0.0692 | 1.8469 | -1.8865 |
| 0.202 | 3.2572 | -1.8828 | -0.0377 | -0.3038 | 0.3061 | -0.7314 | 1.0921 | 0.039 | 0.0909 | 0.211 | 0.0082 | 0.0005 | 0.0722 | 1.8836 | -1.879 |
| 0.206 | 3.3218 | -1.8753 | -0.0375 | -0.3039 | 0.3062 | -0.7311 | 1.0927 | 0.0405 | 0.0906 | 0.2108 | 0.0082 | 0.0005 | 0.0754 | 1.9202 | -1.8714 |
| 0.21 | 3.3862 | -1.8676 | -0.0373 | -0.3039 | 0.3062 | -0.7308 | 1.0934 | 0.0422 | 0.0903 | 0.2106 | 0.0082 | 0.0006 | 0.0786 | 1.9568 | -1.8637 |
| 0.214 | 3.4508 | -1.8597 | -0.0371 | -0.304 | 0.3062 | -0.7304 | 1.0941 | 0.0438 | 0.09 | 0.2104 | 0.0082 | 0.0006 | 0.0819 | 1.9933 | -1.8558 |

… (546 more rows and more columns in the original file)

… (7 more sheets in the original file: Run 2, Run 3, Run 4, Run 5, Run 6, Run 7, Run 8)
