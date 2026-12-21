Diana,

The Lorne Street job is mapped and the as-built sheet is ready for your check. I left the checked-by box blank.

**What's in the GeoPackage**
- It holds only new and changed records, in the live layer names and fields. Load it by the ID fields (LINE_ID, STRUCT_ID and so on), not by `fid`.

| New line | Steam | Return |
|---|---|---|
| Main, MH-214 to MH-231 | TM-2261, 290.0 ft | TM-2262, 291.0 ft |
| Stub to cap | TM-2263, 39.0 ft | TM-2264, 39.5 ft |
| Service to 690 Lorne | TM-2265, 158.0 ft | TM-2266, 162.4 ft |

- It also has MH-231, 14 fittings, 6 foreign crossings and easement E-0142 (1,530 sq ft, matching the deed). All the new pipe is marked installed, not in service.
- **MH-214:** it moved 2.7 ft to the GPS position, with new rim and floor elevations and the two new valves added. The four old lines that meet there had only their ends moved and their lengths updated.

**Field data**
- I left out the two FLOAT shots, 1018 and 1040. Point 1017 is mapped as an anchor, per Marvin's note.
- The carport elbow and the wall entry come from his tapes. The elbow checks to 22.99 ft against his taped 23.0.
- The three check shots on the return fall within 0.03 ft of the drawn line.

**The sheet**
- Sheet 1 is the plan at 1" = 30'. Sheet 2 has the tables and an enlarged 1" = 20' plan of the service with the taped ties. Print at 100%.

**Please check**
1. **Install date:** I used 05/14/2026, the accepted pressure test, for everything new. MH-231 was set 05/07, and that is in its notes.
2. **Title block:** I put A. Russell as drawn by and 05/18/2026 as the drawing date. Tell me if either should change.
3. **Easement:** all the pipe on Lot 25 is inside it. It ends at the Lot 25 line, so the last 18 ft to the wall is on the health center's own lot. I had nothing recorded for that piece, so Jacqueline may want to confirm it's covered.
4. **Old lines on Penniman:** away from MH-214 they are still digitized from the cards, and MH-214 was off by 2.7 ft. Ngozi's crew shouldn't rely on those lines for position.

Files are in output/:
- WO26-0417_asbuilt.gpkg
- AB-2026-031.pdf
