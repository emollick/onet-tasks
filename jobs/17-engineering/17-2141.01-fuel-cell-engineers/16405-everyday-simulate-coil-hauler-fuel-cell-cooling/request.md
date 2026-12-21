**From:** Monique Crawford, Turtle Creek Tractor Co. <monique.crawford@turtlecreektractor.com>
**To:** Caleb Griffin, Applications Engineering, Stanwix Power Modules <caleb.griffin@stanwixpower.com>
**Date:** Tuesday, November 10, 2026, 7:52 AM
**Subject:** TC85 hot-day cooling simulation, SPM-80

Caleb,

We need the thermal simulation of your SPM-80 in our TC85 coil hauler. The first customer trucks go to Nueces Bend in south Texas, where the design day is 43 °C. I have to pick the radiator core: the RC-2204 we fit now or the thicker RC-2206.

First, match the model to Ruben's November 5 load bank run on unit 003, within 1 °C on stack outlet during the steady holds. I expect the core maker's tunnel numbers are optimistic on the truck. If so, scale the core heat rejection, tell me the factor, and use the same one for the RC-2206.

Then run the eight cases on the Cases sheet over the Nueces Bend duty cycle, and find the ambient limit for each core. The pass mark is on that sheet.

Please send:

1. The model, as Python 3 or a live Excel workbook. Roger will rerun it here, so it has to read our files as they are.
2. A results workbook (.xlsx) with the load bank comparison, the case table, the ambient limits and the 1-second traces for all eight cases.
3. A PDF, two pages at most, with the load bank overlay, the 43 °C plots and which core to buy.

I need it by Thursday, November 19. The core order goes in the next morning.

Attached:
- SPM-80-ICD-004_RevC.pdf (your ICD, the copy we work from)
- TC85_cooling_package_rev3.xlsx
- TC85-5510_HT_loop_RevB.pdf
- TC85-003_loadbank_2026-11-05.csv
- TC85_duty_cycle_NuecesBend.csv

Monique Crawford
Vehicle Systems Manager
Turtle Creek Tractor Co.
