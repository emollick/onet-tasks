Glenda,

**Do not release Revision B. You can release the panel on Friday, July 17, as Revision C, on four terms.** Nothing has to be ordered, the August 3 date stands, and the basis of design stays as issued.

**What is wrong with Revision B**
- **Stopping:** with one brake failed, the palace front needs 29 or 57 in to stop, depending on which brake. The limit is 18 in. Part of the cause is a wiring error on brake contactor KB2.
- **Motor:** on our 206 V supply, the full load at 200 ft/min needs 111% of the torque the motor can give.
- **Drive:** it would trip while slowing on six of the eight lowering cues.
- **Reset:** pressing RESET after a fault sets the hoist moving again without a GO.
- **Vibration:** the 0.81 Hz "rope bounce" is a false reading. It is motor-shaft vibration seen through a slow logger, so the 1.25 s S-curve and the notch filter go.

**One cue cannot be met as listed.** TUR-04 from 43'-0" takes at least 17.8 s, and the list allows 16.0 s. I recommend starting it from 38'-0", which is still masked and takes 15.9 s. TUR-01, TUR-12 and TUR-33 move to the same trim. With that, all 18 cues pass every limit.

**Terms of release**
1. The panel shop rewires KB2 and proves it before the panel ships.
2. Varick & Dunne accept the changes in writing by Friday. Before August 3 they compile the program and set the console panel to save the load log. Until that is done, clause 6.2 is not met.
3. Shirley agrees the 38'-0" trim and reissues her list before the cue file is loaded.
4. Nothing hangs on SH-4 until Dennis's two changes in JB-4 are done. No scenery hangs until the load test checks pass.

**Before you sign**
- I tested the Revision C program only against a computer model of the hoist. It has not been compiled on the controller or run on the drive.
- Margins are thin on the fastest lowering cues. TRV-31 has 0.09 s and about 0.1 in of stopping distance in hand, with every worst case added up.
- The drive data does not say how the two torque-proving settings, P-215 and P-216, work together. The check is in section 7 of the report.
- Shirley's list has no cue to bring up the ceiling, riddle screen, star drop or temple from 4'-0", or to lower any piece for a strike. I have asked for them and given safe settings.

I put your initials line in the cue file header as CL, following the Revision B layout.

Carmen

Files are in output/:
- SH4_Design_Analysis.docx
- SH4_Analysis.xlsx
- SH4_params_RevC.csv
- SH4_cues_RevC.csv
- SH4_HoistCtl_RevC.st
