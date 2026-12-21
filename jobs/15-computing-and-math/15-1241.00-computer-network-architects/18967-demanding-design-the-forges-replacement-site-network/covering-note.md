Ryan,

The design workbook, the two 11x17 drawings and the three-page memo are done. All 27 links and both press line fibers pass loss and distance. The loss limits are the IEEE figures for each optic type and weren't in your folder, so Brittany should confirm them.

**Read these before the meeting**

1. **Core B goes in B25, not B21.** Austin's survey shows B21 was moved onto B1's power feeder in November 2023, so one outage would take both cores. B25 needs the pallets cleared by August 7, then cooling and a UPS.

2. **I left the Powerhouse out of full protection, and Agnieszka put it first.** Three pulls can't protect both the Powerhouse and Open-Die.
   - On May 9 the Powerhouse ran all shift with no network. Open-Die stopped in ten minutes.
   - The Powerhouse still gets two links, but they share one manhole and 120 feet of duct.
   - If she disagrees, the other set of pulls is worked out in the workbook. You may want to call her before Thursday.

3. **The Ring Mill can't be protected by any pull.** The March 1 dig cuts its only separate route. The fix is new duct on the Project 27-003 drawings by September 30. Its fire alarm fiber is in that duct too, so Dmitri needs to call the alarm company.

4. **MES can still stop every building.** If B1 or B25 is lost, or is without power longer than its batteries last, the two database halves lose each other and both stop. It needs a tie-breaker in a third place, which is Brittany's to plan.

**August pulls:** B10 to B25, B18 to B16, and B1 to B27. The pipe bridge waits for spring.

**Also worth knowing**
- The address list shows a block as free that Erie is using. I used 10.41.128.0/18, which is clear.
- The 35K press line gets its own fiber, so core restarts and uplink moves can't stop it. A cut to that fiber still would, so there's a spare to plug in by hand.
- Furnace recorders keep their settings until Dana requalifies them.
- Only four of the 14 buildings fit the October weekends, which leaves ten for the holiday shutdown. The memo asks for one or two more weekends.

**Main assumptions to confirm** (the full list is on the workbook's last sheet)
- The Works' BGP number is 65002.
- The building switches can take the Powerhouse heat, logged at 112 F.
- There is a free port on the WAN router.

The memo is written as coming from you, so change that if you'd rather.

Files are in output/:
- Cleveland_Works_Network_Design.xlsx
- Cleveland_Works_Network_Drawings.pdf
- Cleveland_Works_Network_Memo.docx
