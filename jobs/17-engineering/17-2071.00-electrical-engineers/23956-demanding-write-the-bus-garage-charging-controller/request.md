**From:** Tamika Ramirez, Director of Fleet and Facilities, Harpeth Valley Transit Authority
**To:** Leilani Andrews, Controls Group, Caney Fork Electric Company <landrews@caneyforkelectric.com>
**Cc:** Keith Kowalski <kkowalski@caneyforkelectric.com>
**Date:** Monday, May 11, 2026, 8:20 AM
**Subject:** Charging control software, Antioch Pike Garage, Job 25-1187

Leilani,

The eight charging cabinets at Antioch Pike are set and wired. Keith tells me you are writing the software that runs them. We want to start charging from it on June 15.

It has to charge our 16 electric buses overnight, unattended, on the 1,200 amp service we have. In order of importance:

1. Nothing trips and nothing gets overloaded.
2. Buses make their morning pullouts.
3. The garage stays under 580 kW of billed demand. That is what Judy Larson put in the budget.
4. Every bus leaves at 90 percent. I told our board to expect that every morning.

Nobody is in the garage with a laptop at 2 a.m. If a meter, a charger, the network or the controller itself quits during the night, the software has to carry on sensibly and tell dispatch what dispatch needs to know.

Voltara sent a bench program that plays back two of our real nights, April 28 and April 30. Please run both and show me what each bus left with.

Please send me:

- **controller.py** and **site_config.json**. They need to run on the Voltara bench as they are, using only standard Python. Our IT group will maintain this after you, so please make it readable.
- **handover.docx**, three pages at most, written for me, Clyde Fernandez in dispatch and Judy. Tell us what the software does, how the two nights came out, what it can't do, and anything we need to decide or change before June 15. Include the settings the Voltara technician has to load into the cabinets and how you arrived at them.

Attached are your one-line, the Voltara manual and bench, our blocks and buses, three weeks of main meter readings, the rate letter and Clyde's note on what dispatch needs.

I need it by Friday, May 22.

Thank you,

Tamika Ramirez
Harpeth Valley Transit Authority
