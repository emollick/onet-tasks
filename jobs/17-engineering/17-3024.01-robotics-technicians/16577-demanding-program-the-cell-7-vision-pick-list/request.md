**ESTRELLA COOLER MANUFACTURING, INC. – WORK ORDER**

**WO:** 26-1246
**Date:** Friday, September 18, 2026
**Asset:** Cell 7, infeed vision and robot R7
**Requested by:** Charlotte Harper, Automation Supervisor
**Assigned to:** Robotics Technician, Automation
**Priority:** 2. Required before first shift, Monday, September 21

**Subject: Vision program and pick list for Cell 7, run 0917**

Cell 7 returns to automatic on Monday with side plates BSP-1014, both hands mixed. The former list program was lost with the old vision PC drive and is to be replaced. The load imaged on September 17 as run 0917 is still on the belt. The first robot run will be made against it.

Please write the program that turns a captured run into a robot pick list, and use it to produce the list for run 0917. The format, codes and run rules are in CI-7-04 Rev D, which applies in full.

Hand over the following:

1. `picklist_0917.csv`, complete for the run and ready to load.
2. `make_picklist.py`, the program that produced it. One file, started from the command line as described in CI-7-04, section 5. It will be used for later runs captured with the same files and the same camera setup, by technicians who will not edit it.
3. `overlay_0917.pdf`, one page per frame, with each listed plate outlined and marked with its SEQ and code, and the pick center and tool direction shown on those to be picked. Dwight King will walk the belt with it.
4. `release_note_0917.docx`, two pages at most, addressed to me. State whether the list may be loaded on Monday and what must be done at the cell first. Give the sets the run will yield and why it is not more, the accuracy you expect at the pick and what that figure rests on, and anything you found in the setup that the rest of us need to know or act on. Put any request to another department in the note in a form I can forward.

Nobody will be at the cell over the weekend, so the work is to be completed from the attached files. I will read the note first and the list second. Soo-ah Moreno in Blower Assembly will receive the set count from me.

Charlotte Harper
Automation Supervisor

**Attachments:** run frames and trigger log (run 0917); dot plate image and touch-up points (September 15); `cell7_config.json`; CI-7-04 Rev D; drawings BSP-1014 Rev E and EOAT-71-03 Rev B; profile BSP-1014-R.dxf; Cell 7 maintenance log; D. King's message on the belt load
