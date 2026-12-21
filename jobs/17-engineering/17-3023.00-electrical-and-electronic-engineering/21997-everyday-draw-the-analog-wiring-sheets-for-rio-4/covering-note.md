Layla, the four analog wiring sheets are done at Rev A, ISSUED FOR REVIEW, and ready for Charles to check. I traced every conductor in the finished DXFs against Jerry's termination records, the I/O list, the hookup sheets and DS-12, and found no mismatches.

**Wiring points for Charles and Jerry**
- **Out-of-order landings:** these are drawn as Jerry landed them.

| Sheet | Landings out of tag order |
|---|---|
| E-404 | PT-402 on pair 3, PT-403 on pair 2 |
| E-405 | PDT-407 on pair 2, PDT-409 on pair 1 |
| E-406 | TE-423 on quad 4, TE-424 on quad 3 |
| E-406 | TE-427 on triad 4, TE-428 on triad 3 |

- **E-404:** PI-402 is in series between TB3-6 and module terminal 5. The wire number changes to 4301S1 after the indicator.
- **E-405:** JT-410 and ST-412 are 0-10 V, so they land on V+. The other channels use I+.
- **E-407:** the output module's terminals run I+, V+, RTN, which is a different order from the input modules.
- **Green conductors in HR-41B quads 3 and 4:** Jerry has taped them back at JB-41. The RIO-4 ends still need it, and E-406 says so.

**Please confirm**
1. **Drawn by and date:** I entered LW and 02/13/26, the due date. Change the date if you issue on another day. Checked and approved are blank.
2. **Panel wire:** the notes call for #18 AWG MTW, blue for DC, carried over from E-402. Nothing you sent gives an analog wire spec.
3. **Spare-channel shield terminals:** I joined these to the IG lead with the rest, because DS-12 10.2 makes no exception for spares.

**One item to check, no drawing change needed:** TV-433's 24 V supply and 0-10 V signal share the black conductor in IC-433. At 8 W, I estimate the voltage drop takes about 1% off the signal per 100 ft of cable. The cable length isn't in the package, so check valve position at commissioning if the run is long.

The PDF uses the same thin line weights as the released E-402 plot. The DXF layers keep the DS-12 weights.

Files are in /work/output:
- RHC-TS4-E-404_A.dxf
- RHC-TS4-E-405_A.dxf
- RHC-TS4-E-406_A.dxf
- RHC-TS4-E-407_A.dxf
- RHC-TS4-E-404_to_E-407_revA.pdf
