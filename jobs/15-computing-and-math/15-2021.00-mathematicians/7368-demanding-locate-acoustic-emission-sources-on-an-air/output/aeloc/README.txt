AELOC: finds where AE sources are on a horizontal tank with dished heads

WHAT YOU NEED
  Python 3.8 or later with numpy, scipy, matplotlib. No internet.
  Keep this folder together. It runs as is, with the V-1104 files in it.

RUN V-1104
  Open a command window in this folder and type
      python aeloc.py V1104.ini
  About 1 1/4 minutes. Answers go in results_V1104.

SET UP THE NEXT TANK
  1. Copy NEXT_TANK.ini to a new name. Make a folder for the hit files and name them under [files].
  2. Fill in the tank off the drawing: OD, length weld to weld, head type, straight flange, and every
     hole over about 3 in. 3.1416 x OD must match the wrap you taped.
  3. Type in the sensors and the lead breaks off the layout sheet. Same X, ARC, UP as the sheet.
  4. Break three leads at each spot: beside every sensor, plus at least 4 field points spread out,
     one on each head. Field points are not used to set the wave speeds. They are your check.
  5. BEFORE you pressurize:
         python aeloc.py NEWTANK.ini --breaks
     Field points should land within 2 in. If not, look at the sensor check in the same printout.
     A line marked MOVED OR MISTYPED is a typing error, a wrong tape reading or two swapped cables.
     Fix the worst one first and run again, because one bad channel throws the others off.
  6. After the test run it without --breaks.
  7. Fill in [names] and [patches] if you want them on the map, and run again.

IF A SENSOR COMES OFF OR DIES
  Note the file time. Put "until SECONDS" on its line. If it goes back on somewhere else, add a line
  (5b = shell X ARC from SECONDS) and tape the new spot. If nobody taped it, put in the old spot, run
  --breaks with a post-test break file, and type in what the sensor check says. Repeat until it
  settles. That is how ch 5 was done on V-1104.

WHAT COMES OUT
  report.txt       everything printed on the screen
  break_check.csv  each lead break: where it was taped, where the program put it, the miss
  events.csv       one row per located event (heard on 4 or more channels)
  groups.csv       one row per group, with counts for each pressure step and hold
  map.png          the tank laid flat, with the two heads

  In events.csv
    X_in is filled for the shell, UP_in for a head. "end" says shell, west or east.
    hits           channels that heard it.  hits_fitted: how many of those agree with the fix
    fix_radius_in  the true spot should be inside this distance 9 times in 10
    fix_grade      A: 3 in or less.  B: 3 to 6.  C: over 6, can be on the wrong side of the tank. Do not
                   put a grinder or a probe on a C.
    group          G1 is the one most active on the holds. "none" means it stands alone.
    weak_fix_could_be   a C fix that would also fit this group. Not counted in the group.

PICKING A SPOT TO LOOK AT
  Use "hold events only" in report.txt, not just the group center. A seam can tick along two feet of its
  length on the way up and come from one end of it on the hold.
  Long signals (median over about 600 us) that stop when the pressure stops are usually rubbing at a
  saddle or air going in, not the metal.

LIMITS
  Steel, one wall thickness (about 1/4 to 5/8 in), horizontal shell with two dished heads. Heads can be
  ellipsoidal, torispherical or hemispherical. Not for legs, spheres, jackets or liquid-filled tanks.
  It says where, not what or how big. A quiet spot is not a clean spot.
  Two events within about 2.5 ms are read as one.
