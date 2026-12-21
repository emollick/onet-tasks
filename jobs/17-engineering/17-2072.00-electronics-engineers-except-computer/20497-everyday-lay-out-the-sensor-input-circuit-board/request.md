**Work order ENG-2638**
**Opened:** Tuesday, July 14, 2026
**Requested by:** Emma Murray, Electronics Engineering (emurray@posocreeksort.com)
**Project:** Pistachio line sensor retrofit
**Board:** PCB-0417 Rev A, 4-channel isolated sensor input
**Needed by:** end of day Thursday, July 16

Hi there,

Good news: Kai signed off the schematic for the sensor input board last week, so it's ready for layout, and I'd love for you to take it from here.

Could you please place and route PCB-0417 and put together the release package? Priya is ordering 30 bare boards from Cal-Mesa on Friday morning, and Logan's bench will stuff them by hand. The first ones go to Russell's field crew before harvest starts.

I've set up the KiCad 8 board file for you. The netlist is loaded, and the outline, mounting holes and connectors are already placed and locked to match Andrew's enclosure drawing. Everything else is parked off to the right, waiting for a home. The schematic and parts are frozen, so please leave those as they are.

Two layers, all parts on top, and our usual rules in ED-012. Russell's crew wires these from the silkscreen, often up a ladder with a flashlight, so please mark every terminal clearly: 24V and 0V on the supply, then IN1 to IN4 with 24V, SIG and 0V on each. The LEDs should read PWR and IN1 to IN4 in the same way.

When you're done, please attach to this work order:

1. The finished board file, `PCB-0417.kicad_pcb`
2. The fab files for Cal-Mesa, `PCB-0417-A_fab.zip` (Gerbers and drill)
3. The prints, `PCB-0417-A_prints.pdf`

Priya will send the ZIP and sheet 1 of the prints straight on to Cal-Mesa, so they should be ready to order from.

Thank you so much. This one is going to make a lot of people's August easier!

Emma

**Attached:** PCB-0417.kicad_pcb, PCB-0417.kicad_pro, PCB-0417.net, SCH-0417_revA.pdf, BOM-0417_revA.xlsx, MECH-2291_revB.dxf, ED-012_revD_PCB_layout_standard.pdf
