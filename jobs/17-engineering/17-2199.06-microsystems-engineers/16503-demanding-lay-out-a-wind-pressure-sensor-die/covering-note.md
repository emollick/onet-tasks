Beverly,

The TP5D rev A die is drawn and fits the March run, with no change to the package or the board. The mask file, drawing set and two-page layout note are ready for you to review.

The mask file has no violations when I check it against Manzano's layout and file format rules. I also traced its connections back to the schematic. Manzano's own rule check is still the one that releases it.

**For Dakota:** expect **12.3 mV/V at +5.0 kPa**. That is above the 10.8 must but below the 13.5 target, so the TP4 gain table does not carry over and Joseph needs to make a new one. Thickness variation at the fab alone moves it between 11.4 and 13.4. With every fab limit stacked, the lowest is 11.0.

**Please look at these before you sign:**

1. **The membrane is 1647.5 µm, not Evelyn's 1800.** The etched cavity widens toward the back of the die. At 1800, Trinity Basin would get 0.226 mm of flat silicon to glue to, and they require 0.30 with no waivers. This is what costs us the 13.5.
2. **Pin 5 now gets a bond wire, so there are seven wires, not six.** Your requirements sheet lists it as "Open". With Joseph's excitation switching, the silicon under the resistors has to be held at 3.30 V. The rev F board already supplies that on pin 5 through R17. Please update the sheet, and have Luz confirm R17 is fitted on the built boards.
3. **May 11 does not work as scheduled.** Trinity Basin's ten working days end around May 8 to 11, before we have mounted, calibrated or installed anything. I suggest asking Lisa for an early partial lot covering the 212 taps plus spares.
4. **The die-to-pocket gap is exactly Lisa's 0.08 mm minimum.** It drops to 0.065 if the saw runs to its limit. The layout can't change that, so she needs to accept it. Her bond diagram is sheet 4, due to her March 6.

**Two things are not fully settled:**

- **Zero return after a temperature cycle:** I did not calculate this. I kept all metal off the membrane to protect it, but the first parts need a test.
- **The 12.3 figure:** it includes a 1% correction from my own calculation, which Evelyn should look over before the 27th. Her method alone gives 12.9.

The note also has a question for Joseph about settling time and the full list of who needs to do what.

Maxine

Files are in output/:
- TP5D_revA_SP-PR12_mask.dxf
- TP5D_revA_drawing_set.pdf
- TP5D_revA_layout_note.docx
