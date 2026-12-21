# Work order GEO-2287

**Opened:** Monday 20 July 2026
**Requested by:** Victoria Ferguson, Post-Closure Compliance Engineer, Verdugo Foothill Solid Waste Authority, Los Angeles (vferguson@verdugofoothillswa.org)
**Assigned to:** Survey and Remote Sensing
**Site:** Tujunga Mesa Landfill, Deck C and south slope
**Due:** Friday 31 July 2026, 5:00 pm
**Subject:** Automated vegetation correction for the Deck C flights

The March and July lidar flights read high wherever anything is growing. Against the 2021 ground survey most of the deck appears to have risen. I cannot put that on the five-year settlement map, which goes to the Regional Board on 30 September.

Build the routine that takes the vegetation out and gives us the ground. It will be run on every flight after these two, by someone who did not write it, so it must meet RS-12 (attached) as written. Run it on both flights.

Hand over:

1. **The routine.** Python source, one settings file, and a short README (.md or .txt) giving the command for each flight and the packages it needs.
2. **Corrected grids** for 18 March and 9 July 2026, in the layers and format in RS-12 section 4.
3. **DeckC_results.csv.** One row per station per flight, 76 rows: station, flight date, corrected ground elevation, correction removed, 95 percent uncertainty of the elevation, accepted (yes or no), settlement since 2021, and over 1.00 ft (yes, no or cannot tell). Feet, two decimals.
4. **A memo, three pages at most** (.docx or .pdf), addressed to Michelle Lucas, Director of Post-Closure Operations. She signs the map and does not work with lidar. Tell her:
   - which stations are over the action level, which are not, and which we cannot call
   - how accurate the corrected ground is in each kind of cover, and how you know
   - how each RS-12 section 5 requirement came out, for each flight
   - any supplied data you adjusted, left out or overruled, and why
   - what ground survey we need, where and when, to close the gaps before 30 September and to support the next flight

Numbers in the memo, the CSV and the grids must agree. Do not send me a surface with hand edits in it.

The flight packages, flight report, RTK shots and field notes, monument readings, inspection log and 2021 station elevations are attached.

V. Ferguson
