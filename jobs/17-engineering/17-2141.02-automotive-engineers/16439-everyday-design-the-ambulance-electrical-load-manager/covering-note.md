Cheyenne,

The S153 load manager code and the five-page design sheet for Opal's review are finished. The code builds with no warnings and ran through Christian's bench, including both sensor dropouts. It has only run on the desktop. Terry's build on Monday will be the first with the BCM tools.

**The two answers Opal will want**
- **Fast idle is 1200 rpm.** The hot alternator makes 281 A there, and the rule needs 278 A. 1150 rpm is 3 A short.
- **Hot night, parked, everything on:** the crew loses the USB outlets and the inverter, once, about a minute after start. The A/C and all lights stay on. To get the inverter back, they have to switch off about 45 A of other loads.

**Recorded call, new against v2**

| | v2 | New |
|---|---|---|
| Hold-offs, engine running | 55 | 2 |
| Inverter drops, whole call | 18 | 2 |
| A/C drops | 5 | 0 |
| Deepest battery discharge (limit 5 Ah) | 0.82 Ah | 2.68 Ah |

- **Battery use:** the new logic draws more from the battery on purpose, to ride through red lights.
- **Voltage signal lost:** the result is the same as with both signals good.
- **Current signal lost:** the inverter stays off through the transport as well.

The bench doesn't reach every requirement, so I wrote a check program for the rest. Section 6 of the sheet says how each one was covered.

**Questions for Friday's review**
1. Is the 5 Ah limit acceptable for a hot truck stuck in Drive? With everything else off, class A alone still drains the battery. It passes 5 Ah in 7 to 14 minutes, and software can't fix that. Park with the brake set brings fast idle.
2. Should the critical buzzer sound 30 seconds into a hot red light with only class A on? FR-214-12 reads that way, so I built it that way.
3. If both battery signals fail, should the 5-minute engine-off rule still act? FR-214-13 blocks all new hold-offs, and the recorded call then drained 13.5 Ah.
4. Can low voltage wait out the 10-second start rule? With a 60% battery, a hot start, everything on and no fast idle, it stays below 12.1 V for 13 seconds against the 10 allowed.

The code follows FR-214 as written on all four, so Monday's flash can go ahead unless the review changes one. Section 7 lists my assumptions and what to check on 0001 before release.

Files are in output/:
- load_mgr.c
- load_mgr_cal.h
- S153_Load_Manager_Design_Sheet.pdf
- support/check_fr214.c
- support/check_results.txt
- support/bench_runs.txt
