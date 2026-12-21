Margaret,

The governor for J1214 is done and works in Homer's simulator. It has not been on the truck yet. As the truck sits today it would fail the pressure rise test.

**By noon Monday (11/16), send Crystal the list on page 2.**
- The repair order says the engine slows at 300 rpm per second. The November 5 log shows 60, the factory setting.
- At 60, shutting everything in 3 seconds from 500 gpm overshoots by 47 to 49 psi. The spec allows 30, and no code can fix that.
- With her change the simulator gives 23 to 26 psi. If she doesn't get the list in time, her next bay is the second week of December.

**Before the 24th, send the Chief two written exceptions.** The wording is on page 2 for you to sign.
- **300 psi from the tank:** the truck holds 250, or 265 with only the reel or turret open. Going higher overspeeds the PTO.
- **100 psi at 3 mph:** it makes about 65 psi at 3 mph. Reaching 100 takes 3.6 mph, because one engine drives both the wheels and the pump. I won't let the panel drive the truck with a man on foot beside it, so the driver's foot runs it and the panel caps it at 3 mph.

Pump-and-roll is why his board went for this truck, so I'd call him before you forward the page. He can refuse the exceptions, and the last 40 percent ($114,960) rides on acceptance.

**Call Elm Bend Monday.** Their log shows the suction choked, our governor ran the engine to 2,400 rpm, and the line came back at 325 psi on a 130 setting. The nozzleman didn't cause it. That truck is still running the same code. The Chief's page says only that you'll talk to him about it.

**Before you forward the Chief's page (page 6),** please confirm the PTO switch is in the cab. The page tells his driver to use it to get out in a hurry, and I couldn't find its location on the build sheet.

**Still to do on the truck after the 17th:** Homer's port, then the six checks on page 5. The tightest is 250 gpm at 250 psi, which has 11 rpm to spare and wasn't run on the 5th. On the 24th, close the valves evenly over about 5 seconds.

I added two files you didn't ask for: a second plant file showing the truck after Crystal's change, and 19 test runs for Homer to check his port against.

Files are in output/:
- governor.py
- plant_J1214.json
- plant_J1214_after_dealer.json
- scenarios_J1214.json
- J1214_governor_design_note.docx
- J1214_governor_design_note.pdf
