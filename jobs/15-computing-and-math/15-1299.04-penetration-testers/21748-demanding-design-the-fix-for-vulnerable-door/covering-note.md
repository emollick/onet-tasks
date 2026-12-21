Cheyenne,

The design document for Tuan is ready, with your one-page summary at the front. So is the workbook, with one row for each of the 82 active buses and the formulas left in.

**Please cancel the February 9 push of 4.1 now.** On DN-2 boards it permanently locks in the insecure loader, and only a technician with a debug pod can undo that. It has already happened to 37 boards at Hop Brook and Talcott Mountain. The push would do the same to the other 486.

**What the design achieves**
- **Findings:** all four close on DN-2 and DN-3, and three close on DN-1. The DN-1 debug header cannot be locked, so 241 doors keep that weakness. Someone who opens one of those boxes gets that door's key and no other.
- **Speed:** on paper, every bus meets the Capitol Ridge limits. The slowest badge time is 0.999 s and the slowest lockdown is 0.483 s. The bench has to confirm both.
- **Boards:** this uses 55 of the 60 DN-3 boards. Tuan's January 8 plan would have needed 109.
- **Visits:** 50 buses can be done entirely from Michael's desk. The other 32 need someone on site, and the workbook says why for each.

**A safety problem we found in the loader source.** While a node is being loaded, its exit button does nothing. On 52 magnet doors the button works only through the node, so people inside could be held in. From the source, someone at one door could also cause this across a whole bus. We have not run this on the bench, and it should be tested first.

**Questions for you** (cancelling 4.1 is decision 1 on the summary page)
1. Can the offline card list come out of DN-1? We recommend yes, because anyone with a debug pod can read working card numbers from it. With the panel down, cards would stop working at those 241 doors, but exit still works.
2. Will you accept each door's first key crossing the bus unencrypted once, at changeover? We assumed yes. The alternative is about 300 hours of pod visits.
3. Are you content to keep the 241 DN-1 boards in service and tell the school district? We assumed yes, with the 58 on the unsecured side replaced first after June.
4. Does the specification's on-site test of every door apply only to Capitol Ridge? We assumed so. If it applies to everyone, all 82 buses need a visit.
5. Will you have the exit buttons on those 52 magnet doors rewired to cut the magnet directly? We recommend it, and a licensed contractor should check those doors against the code.

Section 11 of the design lists what Tuan should confirm in the first week. We have not estimated his coding time, so check the second-quarter date with him before repeating it to dealers.

Files are in output/:
- Door_node_design_4.2.docx
- Door_node_bus_plan.xlsx
