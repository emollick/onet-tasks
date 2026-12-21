Dear Ms. McCoy,

The Stage 2 workbook and animation are ready. In simulation, the recommended arrangement meets all ten Schedule B requirements for all six songs. Nothing has been built or tested yet.

**Recommended arrangement:** crank hole H2 (25 mm), pushrod 259.5 mm, Tarrow TD45-26 gearmotor.

| Song | Drive voltage |
|---|---|
| Sunup at the Gin | 12.9 V |
| High Water Come Calling | 10.6 V |
| Miss Odessa's Kitchen | 16.3 V |
| Number Nine Highway Shuffle | 11.2 V |
| Long Row Home | 14.3 V |
| Porter Bayou Breakdown | 20.0 V |

**Why the larger gearmotor:** the smaller TD37-24 is strong enough but not smooth enough. The arm's weight changes its speed by 12% to 19%, against the 10% allowed, so it fails on every song. With the TD45-26 the worst figure is 7.7%, on "High Water Come Calling."

**Two matters for the Board**

1. **Should the arm stay on the beat through a whole song?** Schedule B does not ensure this. It allows a 1% tempo error, and the drive cannot sense or correct its own speed. Even with a gearmotor that matches its data sheet exactly, "High Water Come Calling" would finish about one full stroke ahead of the recording. For part of that song, the hand would move against the beat. A once-per-turn sensor that lets the controller correct itself would cure this. It is outside the present agreement and not priced here, and is best decided before fabrication.
2. **The voltages will need trimming at installation.** They rest on data-sheet values, and individual gearmotors vary. The Notes sheet gives Mr. Warren a short stopwatch method.

**For Mr. Warren**
- **Songs sheet:** he enters a song's strokes per minute and reads the voltage. Songs from 49 to 130 strokes per minute meet Schedule B with this arrangement.
- **Try it sheet:** he can change the voltage, crank hole, pushrod length and gearmotor, and see the motion, speed, torque and pushrod force follow.

The workbook has no macros. Its results agree with a separate calculation and with Ms. Matthews's bench checks. I tested it in LibreOffice, not in Excel itself, so please have Mr. Warren open it on a museum computer before the 23rd.

**The animation** is silent and runs 12 seconds at true speed, beginning with the start from rest. The guitar, sleeve and seat box are see-through so that the linkage shows.

Files are in output/:
- DCM-2611_strumming_arm_model.xlsx
- DCM-2611_strumming_arm_animation.mp4
