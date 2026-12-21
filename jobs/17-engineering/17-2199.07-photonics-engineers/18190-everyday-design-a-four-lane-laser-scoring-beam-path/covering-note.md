The layout drawing (DXF and PDF print) and the design workbook for Job 26-0417 are finished. The design runs all three products at full speed, with head moves only between products. All 49 checks against LS-DG-210, the interface drawing and the parts list limits pass.

**Design**
- **Laser:** LX-102-600 (10.2 µm, 600 W) with chiller CH-9. At 10.6 µm, Product B needs about 2.5 times the energy, and the lab saw a melted lip.
- **Optics:** 2.0x expander BX-20 and 158.75 mm lens FL-38-6.25. This is the only standard expander and lens pair that passes every check.
- **Splitters:** 25%, 33% and 50% on heads 4, 3 and 2, with a mirror on head 1. Head shares are within 0.9% of their mean.
- **Beam path:** the laser lies along the web direction, and a two-mirror periscope takes the beam up to rail RL-1500. This gives s-polarization at the splitters. Beam height is 938 mm at the laser and 1418.75 mm at the rail.
- **Spot and clearance:** the spot is 0.174 to 0.176 mm at every head, against 0.180 mm in the lab. The lens cell clears the hood by 18.75 mm.

| | Product A | Product B | Product C |
|---|---|---|---|
| Laser power, W | 447 | 417 | 422 |
| Percent of rated | 74.5% | 69.5% | 70.3% |
| Lowest head, W at web | 105.0 | 98.0 | 99.1 |
| PWM frequency, kHz | 65 | 55 | 40 |

**Cost:** $82,184 for the module plus $1,565 for spares, $83,749 in total at standard cost. Every item is covered by the January 12 stock figures; Theresa should confirm these before ordering.

**Needs action**
1. **Riser, for Christina:** the periscope post needs a riser 78 mm high to reach this laser's beam height. It is not in LS-PL-07, so it has to be detailed and made, and it is not in the cost.
2. **Splitter tolerance:** at the worst end of the ±1.5 point coating tolerance, Product A would need 80.2% of rated power. The highest head would also cut too deep on Products B and C. Measure the splitters at receiving and the power at each head at commissioning.
3. **Laser beam quality:** the guide sizes the spot at the maximum M² of 1.2. A laser near 1.1 would put the spot about 11% under the lab spot, outside the ±10% band. Measure the spot at commissioning.
4. **Head moves, for controls:** all four heads must move together. Moving head 1 alone from Product A to C would over-compress its beam tube.

**Please check**
- The title block shows P. Esposito as drawn, dated 02/13/2026, with "Checked" left blank.
- The parts list arrival dates assume an order on February 16.
- The machine geometry is unmoved. Christina's notes and a few labels are on a frozen layer.
- The chiller's floor position is not set.

Files are in output/:
- 26-0417-300_A_layout.dxf
- 26-0417-300_A_layout.pdf
- 26-0417-CALC.xlsx
