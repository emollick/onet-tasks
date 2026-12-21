Ms. Pierce,

The MP-7 package is ready for Mr. Thompson's review. All three documents are at revision A, with the approval blocks open on both drawings. The design uses stocked parts only and meets DS-101, with one point for Mr. Thompson and one check before the panel is cut, both below.

**Pump and analyzer must not overlap during warm-up**

| Condition | Continuous load (limit 32.0 A) |
|---|---|
| Analyzer warm-up, pump and OPC off | 24.5 A |
| Analyzer ready, OPC on, pump off | 22.8 A |
| Survey, everything running | 31.3 A |
| Pump on during warm-up, all else on (not permitted) | 34.8 A |

- **Operating limit:** The planned sequence stays within the limit only because the pump goes on last. The same applies if the analyzer is restarted in flight. Nothing in the PDU prevents the overlap, so please have Ms. Richardson put it in the checklist.
- **No spare capacity:** The survey margin is 0.7 A, so nothing can be added to this pallet.

**Before Mr. Palmer cuts the panel on Monday**
- **CB2 tap length:** The wire from K1 to CB2 may be no longer than 6 in. The papers I have do not show where K1 sits on the tray, so please have him confirm the reach to CB2. If it falls short, CB2 has to move on the panel.
- **What to cut:** He should cut only the CUTOUTS layer and engrave only the LEGEND layer. The legends are drawn as single lines, so no font is needed.
- **Paper print:** The panel PDF is full size on a 22 x 17 sheet. Print it at 100 percent.

**For Mr. Thompson**
- **Heavier wire than the breaker alone requires:** Voltage drop sets the gauge on five cables. W12 and W13 are 14 AWG, W14 and W19 are 18 AWG, and W17 is 20 AWG. The feeder is 8 AWG for the same reason.
- **Meter return:** M1's negative wire goes to the J1 side of the shunt, as the meter data requires. DS-101 6.1 sends control returns to TB1. As a result, the amps reading leaves out the meter's own 0.03 A.

**Panel layout**
- The nine breakers are in one row in power-up order.
- MASTER and PUMP are 6.5 in apart, with CONTROL and INLET HEAT between them.

**My assumptions**
- The documents are dated September 18 and show C. Harvey as drawn by and prepared by.
- The pump and inlet heat switches are numbered S13 and S14 to match their circuits.
- Wire quantities allow 2 ft for each wire inside the PDU, plus 10 percent.

Files are in output/:
- MP7-E-01_RevA_PDU_Wiring_Diagram.pdf
- MP7-M-01_RevA_PDU_Front_Panel.dxf
- MP7-M-01_RevA_PDU_Front_Panel.pdf
- MP7-WL-01_RevA_Loads_Wire_and_Parts_List.xlsx
