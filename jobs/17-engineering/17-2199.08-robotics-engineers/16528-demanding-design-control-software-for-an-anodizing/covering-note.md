Olivia,

The design description (Word) and the design workbook (Excel) are done, both Rev A for review. I tested the dispatch rules only in a desk simulation built from your move times and process sheet, not on a PLC.

**Two changes to installed equipment (page one)**
1. **Gripper valve:** the jaws open whenever their 24 V supply drops. An E-stop, a power cut or a PLC stop with a rack in the jaws drops the rack. **The interim program has the same fault today.** The April E-stop test was done with the robot empty, so it did not show. Keep people clear of a loaded robot, and don't run the new software with racks until the valve is changed.
2. **Reset button at the load opening:** there isn't one.

Please also measure the distance from each light curtain to the robot. It is not dimensioned on the drawing and looks short. If it is, that becomes a third change.

**Main results**
- **Rate:** 105.0 racks a day at two VB to one PB, with every PS-4410 limit held. The two hard-coat cells cap the line at about 105.5 a day.
- **Gate visits:** none lost a rack in the simulation, but each costs about 10 minutes of production at the best moments, and up to a full cycle at others. Six a day at the best moments takes about four racks off the 105.
- **19 June:** we would have lost $6,240 instead of $9,180. VB-2211 passed its etch scrap limit 65 seconds into the stop, so nothing could save it. The other five racks are saved if START comes within 15 seconds of the robot being ready.
- **E-stops:** with both hard cells running, an E-stop always costs one VB rack, because the two rectifiers share a feeder.

**Where I did not follow your spec**
- **30 s drip over every tank:** it breaks Vincent's limits at etch and deoxidize, and holds the line to 103.7 racks a day.
- **Tank timers that hold during a stop:** the clocks keep running, because the bath keeps working.
- **Self-restart, booth reset for E-stops and the gate bypass:** none is included. Reset takes two presses, one on each side of the dryer.

**What I need from you**
- The seven decisions on page one, each with what I assumed meanwhile.
- The electrical assessment, ESA-0412. Leaving the rectifiers on during a stop depends on it, and I have not seen it.
- The rectifier current setpoints or rack areas, which were not in what you sent.

Before Kwame's group starts, we owe them the robot's job number for moving empty, and confirmation that the recovery moves are in the robot program.

Files are in output/:
- L4_Software_Design_Description_RevA.docx
- L4_Control_Design_Workbook_RevA.xlsx
