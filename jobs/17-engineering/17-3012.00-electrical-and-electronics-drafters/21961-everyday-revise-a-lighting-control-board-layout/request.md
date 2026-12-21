**From:** Raul Munoz <rmunoz@eldenridgelighting.com>
**To:** Noah Khoury <nkhoury@eldenridgelighting.com>
**Cc:** Thuy Coleman <tcoleman@eldenridgelighting.com>
**Date:** Thu, Mar 12, 2026, 10:52 AM
**Subject:** LCN-200 Rev D layout, ECO 26-014

Noah,

Between meetings so this is quick. ECO 26-014 on the LCN-200 control board got its last signature yesterday and I need you to take the layout from C to D.

New occupancy sensor means three pins on J3 change function, firmware is swapping two pins on the micro, and there are two small parts to add. Pin tables are in the ECO. Thuy also reissued DS-107 for the V-score change, so key the Rev F rules into the project file and fix whatever the board no longer meets. Section 8 of DS-107 still applies, i.e. please don't reroute the world.

Then run the checks on the finished board, DRC and the compare against Thuy's Rev D netlist. Both need to come back clean.

What I need from you:

- LCN-200_D.kicad_pcb, with the matching .kicad_pro and .kicad_dru
- check plot, PDF, same four sheets as Rev C
- check report, PDF, per DS-107 section 9

No Gerbers yet. Thuy signs the check plot first. She's going through it Monday morning and the board house wants files Wednesday, so end of day Friday please.

Everything's attached: Rev C board, project and rule files, the Rev C plot and DRC report, the ECO, DS-107 and the new netlist.

I'm in the panel shop review till 2 and then out at the Route 66 building.

Thanks
Raul

Raul Munoz
Drafting & Design Supervisor
Elden Ridge Lighting Manufacturing, Inc., Flagstaff, AZ
