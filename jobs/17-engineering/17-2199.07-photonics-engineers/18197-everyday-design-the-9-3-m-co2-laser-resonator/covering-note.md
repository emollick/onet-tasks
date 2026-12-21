Keoni,

The drawing set (2104-040 rev A, three B-size sheets) and the design calc are ready for Thursday. One stock mirror pair passes every rule we can calculate.

| | Output coupler 2104-041 | Rear mirror 2104-042 |
|---|---|---|
| Shape | Flat, 3.0 mm | Concave 2500 mm, 5.0 mm |
| Substrate | ZnSe | Germanium |
| Coating inside / outside | PR-93-85 / AR-93 | HR-93S / AR-BB |

| Check | Result | Limit |
|---|---|---|
| Power, new tube | 22.8 W | 21 W min |
| Beam at faceplate | 3.68 mm (3.67 to 3.69 over tolerance) | 3.45 to 3.75 mm |
| Divergence | 3.21 mrad | 4.0 max |
| Peak irradiance on coupler | 3.2 kW/cm² | 4.0 max |
| Worst unwanted line, 9P(20) | 0.72 | 0.85 max |
| Pair cost, 50 / 600 pcs | $398 / $270 | $420 / $300 |

**Main options turned down**
- **2000 mm radius, as on the 10.6 tube:** the beam drops to 3.38 mm. At 3000 mm it grows to 3.92 mm.
- **90% coupler:** it puts 4.8 kW/cm² on the coating.
- **HR-93M, the June test mirror:** it fails on 9P(20) at 2.06, and Tyler saw hops to that line with it.
- **Silicon rear mirror:** it blocks the light that has to reach the dump.
- **ZnSe rear mirror:** the pair comes to $493.

**To go over on Thursday**
1. **The power margin depends on the bigger beam.** Rule 3.4's mode-area allowance adds 13% to saturation power; without it the answer is 20.2 W. I also had to fit about 3% round-trip tube loss, because Tyler's coupler data doesn't fit without it. Measure power on the first prototype.
2. **R1 isn't fully covered.** The mirrors can't separate 9R(20) from its neighbors such as 9R(18) and 9R(22), and rule 3.6 doesn't check them. This needs a spectrum check on a prototype, including cold start and short pulses.
3. **20 W at end of life and M² need tube tests.** There is no aging data in the folder.

**For Joshua to raise with Yadkin**
- Do the unwanted-line reflectivity limits hold for the finished part, with the back face coated?
- Will they rate both AR coatings at 10 kW/cm²? The prints ask for it, but their list gives no figure.
- The rear coating takes 6 weeks, so order by August 24 for the October 5 pilot. That leaves no time for incoming inspection.

In the workbook, change the yellow cells on the Design tab; the "As drawn" column keeps the current values for comparison. Checked and approved are blank. I dated the drawings July 13, so change that if you want the issue date. I also included the DXFs for Oscar.

Files are in output/:
- 2104-040_revA_LT20-93_resonator.pdf
- LT20-93_resonator_calc.xlsx
- 2104-040_revA_sheet1_layout.dxf
- 2104-040_revA_sheets2-3_mirrors.dxf
