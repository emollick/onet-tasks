Nancy,

The program, workbook and charts are ready. SCB-2 has moved up to Action, and you'll want to know that before Stephanie's call on the 20th.

| Casing | Level | Fastest zone (ft below ground) | Zone displacement | Rate |
|---|---|---|---|---|
| SCB-2 | **Action** | 61.2–69.2 | 1.658 in toward 195° | 1.57 in/yr |
| SCB-1 | Watch | 49.8–55.8 | 1.223 in toward 217° | 0.71 in/yr |
| RC-1 | Routine | 13.9–17.9 | 0.216 in toward 163° | 0.19 in/yr |
| SCB-3 | Routine | none | – | – |

**SCB-2**
- **Change:** the rate in this zone was 0.70 in/yr over the interval before, which is Watch.
- **The reading behind it:** the new rate rests on the February 3 survey, taken at 18°F with a short warmup. The anchor zone showed a 14.6-unit shift on A, and the program removed it as GS-114 requires. Without the correction the rate would be about 2.0 in/yr, so it is Action either way.
- **Next reading:** two weeks from February 3 is the 17th. A properly warmed-up reading then would confirm the rate before the call. Action also calls for a site visit and notice to Division Engineering.
- **Which figure to quote:** use the zone displacement, not the top-of-casing figure. The zone moved 0.24 in since December, but the top of casing shows only 0.12 in. The bias correction looks slightly too strong higher in the hole.

**Also useful for the call**
- **Last spring:** SCB-1 and SCB-2 both ran at 2.2 to 2.8 in/yr from mid-March to early June 2025.
- **RC-1:** its figures start from the June 2025 re-initialization. The earlier set reached 0.311 in at top of casing and is noted but not added.
- **SCB-3:** most of its 0.203 in at top of casing is at or near the ground surface, which GS-114 excludes from zones.

**Checks:** SCB-1 for October 14 matches Harold's sheet at all 47 depths with no difference. I tested the program with damaged, missing, duplicate and unregistered files, and it names the problem in plain words. I ran it on Python 3.13 under Linux and only checked the code for compatibility with 3.11, so have Danielle or Harold do one trial run on their own PC.

**My choices where GS-114 is silent**
- If a casing has two surveys on one day, the later one is used and the program says so.
- If an active casing can't be reduced, the Summary says "Not reduced" rather than leaving it out.
- I added the rate from one interval earlier to the zone table.

Files are in output/:
- inclinometer_reduction.py
- Inclinometer_Results_2026-02-05.xlsx
- Inclinometer_Charts_2026-02-05.pdf
