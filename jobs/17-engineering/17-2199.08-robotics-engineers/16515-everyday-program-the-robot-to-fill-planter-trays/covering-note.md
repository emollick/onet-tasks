Ms. Palmer,

The Cell 2 program and the tray check sheets for Ms. Hollis's job are ready. **The program has not run on the robot yet, and it is set to dry run.** On Monday, do the dry run first. Then change `DRY_RUN = True` to `False` near the top of the file to move tubes.

I ran the program in a simulation of the arm and gripper. All 288 tubes reached the right holes, and the arm stayed above the 260 mm travel height between nests. Restarts, missed picks, a dropped tube, low air and jaws that did not open were also handled correctly. The rack file and field book agree for every entry and site, including the four FILL tubes.

**For Ms. Hollis's crew**
- **Tray direction:** in T1 and T2, hole A1 goes at the wall end. In T3 and T4, it goes at the operator end. A tray put in backwards would be filled in the wrong order. The program asks the operator to confirm this before each site.
- **Planting order:** Carrier starts at pass 1 and Kremlin at pass 12, as in the field book. CAR-1 therefore holds passes 1 to 3, and KRE-1 holds passes 12 to 10.
- **Time:** I calculate about 50 minutes of robot time for the live run, with the tray exchange about halfway. The dry run should take about 40 minutes. Stops and tray handling are extra.
- **Tube choice:** where an entry has several tubes at a site, the program takes them in rack order. The sheets show the exact hole each tube came from, so please leave the racks as packed.

**If the run is interrupted**
- The program asks for a start number. Use the last logged move plus one, and check it against the first empty tray hole. I added a "Move" column to the check sheets for this.
- If a tube is still in the jaws, the program tells the operator to hold it and return it to its rack hole.

**April relabel program:** I reused its basic gripper and motion routines. Its nest positions are void since the bench was moved, so this program uses the points taught on July 6.

The check sheets are one letter-size page per tray, with FILL rows shaded and the "Checked by" and "Date" lines left blank. I dated the program July 17, the day it is due.

Respectfully,
Tuan Washington

Files are in output/:
- PON27_TRAY_LOAD.script
- PON27_tray_check.xlsx
