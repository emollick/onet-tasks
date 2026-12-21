**From:** Lori Snyder, Manager, Locomotive Electronics Design
**To:** Design Engineering, Norfolk
**Date:** Monday, October 5, 2026
**Subject:** PCU-27 circuit design

PCU-27 is yours. It is the power conditioning unit between the locomotive 74 V supply and the new LDVR-6 video recorder, and it goes on 412 units. I want the complete circuit design, ready for Dakota to start the board.

What it must do:

- Take the locomotive supply as defined in SES-410 Rev G and deliver 24 V and the PWR_GOOD line to the recorder as defined in Kestrel's interface document, issue 4.
- Ride through every start in Alan's winter survey with the recorder at full load, with no reset and no false power-fail.
- Give the recorder its full shutdown time whenever the supply really goes away.
- Fit Otis's board envelope, 61-8840-02. The housing is not changing.
- Use parts from the Qualified Parts List, issue 11, status A. We don't have 26 weeks to qualify anything else.

Hand over four files:

1. **PCU-27_schematic.pdf.** Every part with its designator, value or part number, and rating where it matters. Pin numbers and net names shown. Title block: drawing 61-8840-10, issue A.
2. **PCU-27_netlist.csv.** In the format Dakota asks for in her email.
3. **PCU-27_bom.xlsx.** Designator, quantity, part number, our stock number, description.
4. **PCU-27_design_note.pdf.** Twelve pages at most. This is the SES-410 section 6 evidence: how each part and value was chosen, and the worst-case result against the limit for every requirement. Use the survey waveforms themselves, not a summary of them.

I will check the numbers myself, so show where each one comes from. I don't accept typical values, and I don't accept "adequate" or "sufficient margin" without a figure next to it. If you chose between two approaches, say in two or three lines why the other one lost.

The schematic, netlist and BOM must agree with each other to the last pin. Dakota will place from them without asking you anything, and Minh signs the order for the first 20 sets from the BOM the same day.

The package goes to design review on Monday, October 19. Olivia, Alan and Minh will be in the room and they will have read it.

Lori Snyder
Locomotive Electronics Design
Allegheny & Tidewater Railway, Norfolk, VA
