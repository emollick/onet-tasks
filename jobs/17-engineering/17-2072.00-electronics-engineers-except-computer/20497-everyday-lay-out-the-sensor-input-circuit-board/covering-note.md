Emma, PCB-0417 Rev A is placed and routed, and the release package is ready. **Before Priya sends it out, please open the board in KiCad 8 and run the design rule check.** KiCad isn't on the machine I used, so the board file hasn't been opened in it yet.

I wrote the routing and the Gerbers with scripts and checked them with my own rule and netlist checks, so your KiCad run is the one that satisfies ED-012 section 8.2. Expect some silkscreen or library warnings. If it shows a real error, hold the ZIP, because the Gerbers would need to be replotted.

**Results of my checks**

| Check | Result |
|---|---|
| Netlist | All 33 nets match, nothing unrouted. I also traced them back from the finished Gerbers and drill files. |
| Field-to-logic spacing | 6.02 mm minimum, both layers (5.0 required) |
| Copper spacing | 0.21 mm minimum, between the pins of U2 (0.20 required) |
| 24 V supply run | 2.0 mm wide (1.5 required) |
| C7 to U2 pin 14 | 1.76 mm (3 maximum) |
| Holes | 69 plated (29 of them vias), 4 non-plated |

The outline, mounting holes and connectors match Andrew's drawing and haven't moved. The parts and nets are as you sent them.

**Layout**
- **Terminals:** the labels sit just above each block, where the parts won't cover them. I added the word SUPPLY over the 24V/0V pair so it can't be mistaken for a sensor input.
- **LEDs:** all five sit inside the lid window in Andrew's order, with PWR and IN1 to IN4 printed beside them in the window.
- **Channels:** the four field-side input circuits are laid out identically, in connector order.

**Small additions**
- The board file has no-copper areas around the mounting holes and along the isolation gap, so refilling the pours can't put copper there.
- Sheet 1 asks Cal-Mesa not to add copper or their own marks in the isolation gap.
- Sheet 2 has a parts table from the BOM for Logan's bench.

Sheet 1 doesn't give a quantity, so the 30 boards need to be on Priya's purchase order. There is no drawn-by, checked-by or date block on the prints; tell me if you want one added.

Files are in output/:
- PCB-0417.kicad_pcb
- PCB-0417-A_fab.zip
- PCB-0417-A_prints.pdf
