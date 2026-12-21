Deepa,

The three TW-03 files are ready: the wiring workbook, the logger program and the door diagram. I have no CRBasic compiler here, so Douglas's compile will be the first. I did run the program's logic in a simulation, and the heater cut-off, the 24 h flag and the calibrations behaved as intended.

**The design**
- **Heater outputs:** set OUT1 to 2.22 V, OUT2 to 2.28 V, OUT3 to 2.27 V and OUT4 to 2.36 V. These include probe lead and cable resistance, so 0.20 W reaches each needle.
- **Battery:** use the DC100. The worst two missed nights mean 63.8 hours on battery, not 48. That leaves the DC100 at 71 % charge, but takes the DC55 to 48 %, which fails the plan.
- **Charger:** use the BC-5. The BC-2 is too slow to recover in three nights, and the BC-10 exceeds the 120 W allowed on the pole.
- **Fuses:** 5 A for the battery, 7.5 A for the charger, 2 A for the modem, and 1 A each for the logger, heater board and sensors. All are in stock.

**Question for you and Carolyn**
- Should the heater cut-off stay at 11.8 V? I programmed it as the plan says. By the stock sheet, 11.8 V is below 25 % charge, so it does not protect the 50 % limit. I suggest 12.2 V, which is one constant in the program. A new DC100 stays above that through two missed nights.

**To check before Pedro starts on 23 March**
- **Conduit (Pedro, Yolanda):** the first 6 m has to carry 16 cables in the 1 in conduit, which is probably too tight. Pedro should measure the cables, and Yolanda should arrange a trial pull.
- **Charger voltage (Pedro):** the BC-5's charging voltage is not on the stock sheet. It must stay under 15.0 V, the limit for the soil sensors.
- **Parts not on the equipment sheet:** four tree boxes with splices, the modem data cable, hook-up wire, fuse mounts for the battery box, and a ground rod at the pole.

**For the build**
- The sap flow probe's red wire is the negative, so it joins the **black** extension wire. This is marked on the schedule and the diagram.
- I assigned the soil sensors to trees in serial order and gave each tree its own SDI-12 port. My other choices are noted on the sheets where they apply.
- I added a fifth sheet showing the dendrometer calibration fit.
- The initials in the program's revision line are blank for you to fill in.
- Print the diagram at 11 x 17.

Files are in output/:
- TW-03_wiring.xlsx
- TW-03.CR1X
- TW-03_wiring_diagram.pdf
