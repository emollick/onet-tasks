Action 4.1 is finished: the workbook, a two-page memorandum to Ms. Nelson, and nine customer notices, one for each customer because the sites and instructions differ. Of the 54 items, 35 apply to us. Nothing has been changed on any system.

**What drives the plan**
- **Sunday 25 January:** GW-137 and GW-177 show signs of having been broken into. At last week's rate they use up the shared data pool that morning, and every gateway stops until the 28th.
- **Saturday 31 January, about 3:38 p.m.:** SW-CORE-1 stops forwarding. With five Business Days' notice, 29 January is the only ordinary window before that.
- **Sunday 8 February, 6:00 p.m.:** the broker's certificate chain expires. Before we change it, 99 gateways must be made ready to accept the new one.
- **The firewall pair:** the revised Kestrane notice covers us because of the staff remote-access profile removed in November. The upgrade also disables any tunnel still using the old settings: Stroud Basin, Antelope Hills and Quartz Draw.
- **SCADA-2:** it would install the January Windows update by itself on 1 February, and after that it would place no alarm calls if it became active.

The maintenance windows are 29 January, 3 February and 10 February. New cost is about $2,700, plus extended Windows updates for LT-07, whose price was not in the papers.

**Before the notices go out**
- **Bent Creek and Salt Fork:** their notices say plainly that the gateway appears to have been entered. Hold those two until Ms. Nelson answers decision 6. I had only Exhibit B, so the main agreement may add a duty to report.
- **Ms. Peters:** the notices give her mobile as the number behind the operations line during each window, because the office phones go down too. Please confirm she agrees.
- **Wednesday's visits:** Bent Creek, Salt Fork and Gloss Mountain need a telephone call on Tuesday as well as the email.

**Please confirm**
- **Can the Alarm Callout service ring Antelope Hills for its high-high alarms?** I assumed so. If not, someone must make those calls from 3 February.
- **Do GW-137 and GW-177 have their own broker passwords?** I assumed so. If the whole fleet shares one, it must be changed everywhere.
- **Are the visit times realistic?** The longest times in the notices (45 and 60 minutes) are my estimates, and I had no drive times.

**Left for March:** 120 gateways still need final firmware. They are on the private network, and their remote page will be off. The two host servers also wait until then.

Everything is in `output/`:
- `Action_4.1_register_gateways_work_plan.xlsx` (I added a fourth sheet with the figures and assumptions)
- `Memorandum_to_Ms_Nelson.docx`
- `Customer_notices/` (nine files)
