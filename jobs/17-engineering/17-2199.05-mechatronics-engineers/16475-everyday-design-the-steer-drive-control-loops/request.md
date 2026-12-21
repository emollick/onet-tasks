**From:** George Thibodeaux <g.thibodeaux@cordraylift.com>
**To:** Adaeze Nichols <a.nichols@cordraylift.com>
**Cc:** Wei Snyder, Emeka Berry
**Date:** Thursday, August 20, 2026, 8:14 AM
**Subject:** RS-35 steer drive: control loop design for parameter release

Adaeze,

Please complete the control design for the SDU-4 steer drive unit on the RS-35 reach truck. This covers the current, speed and steer angle loops in the SDC-36 controller, including the filtering needed for the drive train resonance. The design must meet every requirement in CRS-2417 Rev C with one parameter set.

Joe Hernandez completed the frequency response tests on truck P3 last week, and both records are attached. Please use them for the speed loop in preference to the calculated stiffness.

I need three items:

1. **PS-2417, completed (.xlsx).** Fill in every yellow row on the attached form, with the engineering value, the register value and a short basis. Emeka Berry will load the truck directly from this sheet. Please leave the grey rows as they are.
2. **Control loop diagram, drawing 84-21760 (PDF, one 11 x 17 sheet).** Show the three loops from steer command to drive unit, with signal units, sample rates, filters, limits, feedback devices and the released values.
3. **Loop calculation, LC-2417 (PDF).** Show how each value was obtained, with the open-loop Bode plots for the speed loop in both test conditions, the step and load responses for the angle loop, and the result against each of R1 to R14. Wei Snyder will check the design from this document, so he must be able to follow it without your working files.

Please send all three to Wei and me by end of day Monday, August 24. Emeka has truck P3 reserved on Tuesday morning.

Attached:
- CRS-2417 Rev C, control requirements
- PS-2417 draft parameter sheet
- ME-2417-04, drive train data
- BSM-90-20 motor data sheet
- SDC-36 parameter manual, sections 4 to 8
- Frequency response records TL-26-0713-A and -B

Thank you,

George Thibodeaux
Manager, Steering and Motion Controls
Cordray Lift Truck Corporation, Cleveland, Ohio
