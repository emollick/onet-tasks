GRID_FRAME_20261130.CSV                                   C. White, GIS Services
Extracted 12/02/2026 from the distribution network model, in-service poles as of
close of business 11/30/2026. One row per quarter-section map grid that has at
least one pole of any kind in it. 3,608 rows.

GRID_ID        Township-Range-Section-Quarter, St. Stephens Meridian (04S-02W-17-NE)
DIV            Operating division: MOB Mobile Metro, SMB South Mobile, ESH Eastern
               Shore, GBH Gulf Beaches, NBW North Baldwin, WCK Jackson
               (Washington, Clarke)
SVC_CTR        Service center
ACCESS         How a truck gets to most of the poles in the grid
               R = road / right-of-way   O = off-road, tracked rig   M = marsh, boat
               or mat access
CO_WOOD_DIST   Company-owned wood distribution poles, in service
CO_STEEL_CONC  Company-owned steel, concrete and composite distribution poles
FOREIGN_OWNED  Telephone / municipal poles we are attached to but do not own
CO_XMSN        Company transmission structures carrying distribution underbuild
POLES_ALL      Sum of the four columns above
WOOD_PRE1985   Of CO_WOOD_DIST, number with install year before 1985
RETREAT_YR     Year the grid was done in the 2017-2019 groundline retreatment
               program. Whole grids were done at a time. Blank = not in program
LAST_INSP      Year the routine inspection cycle last went through the grid

Notes
- Grids are not all the same thing on the ground. A grid on the edge of the territory
  can have two poles in it and a grid in midtown can have over two hundred.
- 128 grids have no Company wood distribution poles. I left them in so the file ties
  to the network model.
- 214 Company wood poles have no usable coordinates and are not in any grid. I have
  them as a list by service center (MOB 61, SMB 38, ESH 29, GBH 4, NBW 33, WCK 49).
  We are walking them down this winter and expect to be done in March.
- I have not attached a pole list, it is 165,000 lines. Send me the grid IDs you want
  and I will export tags, coordinates and install year for every pole in those grids,
  in tag order. Two working days.
- Division is by grid. A circuit can cross a division line, a grid cannot.

x4418
