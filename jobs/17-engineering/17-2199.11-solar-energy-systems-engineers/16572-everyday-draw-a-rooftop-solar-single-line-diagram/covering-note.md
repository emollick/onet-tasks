Ms. Tesfaye,

E-601 and E-602 are ready for your check: one DXF for each sheet and one combined PDF. Both are Rev A, dated October 16, with the seal box empty. The basis for every size is on E-602.

**Sizes selected**

| Item | Size |
|---|---|
| INV-1, INV-2 | 80 A 3P breakers; 4 AWG in 1-1/4 in. EMT |
| INV-3 | 60 A 3P breaker; 6 AWG in 1 in. EMT |
| GW-1 | 20 A 1P breaker; 12 AWG in 3/4 in. EMT |
| PVP-1 main and new MDP breaker | 225 A 3P each |
| PV feeder, F-1 to F-3 | 4/0 AWG with 4 AWG ground in 2-1/2 in. EMT |
| PV-DISC | 400 A, non-fused |
| M-2 socket | 320 A class |
| DC home runs | 10 AWG PV wire; 1-1/2 in. EMT (DC-1, DC-2), 1-1/4 in. EMT (DC-3) |

The worst voltage drop is 1.40% DC and 0.78% AC, against the 2% limits.

**Please check these first**
1. **PVP-1 bus:** It passes only under the sum-of-breakers rule, 240 A on a 250 A bus. No breaker can be added or made larger.
2. **MDP bus:** 204.6 A + 600 A = 804.6 A, which is over the 800 A bus. It passes under the 120% rule (960 A), so the PV breaker must stay at the bottom of the bus.
3. **M-2 and PV-DISC:** PV output is 163.7 A, just over the District's 160 A limit for a 200 A class socket. At 125% it is 204.6 A, so a 200 A switch is also too small.
4. **Conduit:** The next smaller EMT exceeds 40% fill on every run except GW-1, which is at the 3/4 in. minimum. The feeder would be at 41.0% in 2 in.

**To confirm before ordering or submittal**
- **Code values:** I had no NEC copy in the job files. Please check the table values, section numbers and placard wording against your 2023 edition.
- **DC conduit length:** It was not surveyed. I scaled 150, 138 and 3 ft from E-101; the wall drops must be measured and added.
- **HRS-1 rapid shutdown device:** No data sheet was supplied. Please have Mr. Salazar confirm it is rated for a 935 V string and 14.2 A Isc.
- **My assumptions:** I used NEMA 3R for the roof junction boxes and a 10 kA minimum short-circuit rating for PV-DISC and the M-2 socket. The available fault current is 9,546 A, so that margin is small.
- **Added tags:** DS covers the string wiring under the modules. E-1, G-1 and G-2 cover the existing service and grounding conductors.
- **Revision note:** The block reads "FOR INTERNAL CHECKING". Please decide whether to change it before the set goes to the District.
- **DXF files:** I checked them through the plotted PDF, not in AutoCAD. Please open each one once before release.

Files are in output/:
- 26-118-E601.dxf
- 26-118-E602.dxf
- 26-118_E-601_E-602_RevA.pdf
