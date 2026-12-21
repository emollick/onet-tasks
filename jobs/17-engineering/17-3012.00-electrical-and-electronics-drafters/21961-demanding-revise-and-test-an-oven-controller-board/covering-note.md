Ms. Begay,

The OB-440 Rev D board file, rules file and layout test record are finished. My script test found no spacing or width violations, no opens and no shorts. KiCad was not available to me, so the board needs one check in KiCad before it goes out.

**To settle before release (section 11 of the record)**
1. **KiCad check.** I tested the files, and filled the copper pour, with a script that applies the rules file. Before sending the board to Mississippi Valley Circuits, Mr. Stone should open it in KiCad 8, refill the pour and run the design rule check once.
2. **Copper weight.** Order 1 oz, not the 2 oz on the bill of material. The display connector's pins are too close together for the board house's 2 oz limits. The load conductors are sized for 1 oz.
3. **Line terminal J1.** It is rated 10 A and will carry 14.5 A. I recommend the TB20-762-2, which fits the same pattern.
4. **Load plugs.** The customer wants to re-use the present plugs. They must be confirmed for 14.4 A on the common and 12.0 A on the steam output.

The record also lists open points on the OK1 approval, standoff height, the PS1 heat spreader and the 30 A supply.

**Layout decisions**
- **Pollution degree 3.** The side console has flour film and morning condensation, and the customer wants no coating. Mains to low-voltage spacing therefore rises from 5.0 to 8.0 mm. The least measured is 8.10 mm.
- **Slot under OK1.** Its pin rows are only 6.02 mm apart, so I added a slot. The surface path around it is 9.31 mm.
- **Controller pins.** The three pins named in the order could not serve the three new signals, because two of them are analog inputs only. I moved two existing signals, which is the fewest possible.

| Signal | U1 pin |
|---|---|
| VENT_PWM | 1 |
| HUM_AIN | 19 |
| SETPOT (was 23) | 22 |
| BUZZ (was 1) | 23 |
| TC2_CS | 26 |

Ms. Park has the full 32-pin table in section 7.

The outline, connectors and fixings match SK-440-D. I left "Tested by / date" blank for signature and dated the board's title block November 16, 2026.

Files are in /work/output:
- OB-440_revD.kicad_pcb
- OB-440_revD.kicad_dru
- OB-440_revD_layout_test_record.pdf
