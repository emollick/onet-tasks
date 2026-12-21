Virginia,

IE-INS-063 Rev A is finished: 46 pages on the IE-TMP-03 template. Your name and Teresa's are in, and the signatures are blank. Back-out starts on its own page, 32. That number is on the cover, at the start of Part B and on every data sheet. Each site has a one-page data sheet, in cutover order.

I had no node to test on. The commands come from Hiroshi's log, the capture file and the design spec, except those listed in point 2. **I recommend that Vincent run Part A on the Seagoville unit early, with someone from IE nearby.** The bench window for it closes November 2.

**Before you sign**
1. **Revision history:** the "By" initials are blank for you to fill in.
2. **Commands I added that are not in the log:**
   - `ssh-keygen -R`, because every node uses the same service address and a laptop that has seen one node will refuse the next.
   - A second `mount` after the restart, `umount`, `cat` to read files back, and `systemctl is-active` and `start`.
3. **Times:** 4 hours on the bench, 1 hour on site before the scale closes, then 2 hours with one scale or 3 with two, tests included. These are my estimates from the pilot, and so is the "Arrive by" time on each data sheet. Two-scale sites close at 5:00 PM, so they have about an hour to spare before 9:00 PM.
4. **Early start on site:** the node, network and printer go in before the scale closes. WeighPoint and the indicators are not touched until it has closed with 0 open tickets.
5. **Test order:** AT-3 (ticket screen) runs first, because the other tests use that screen.

**Open items**
- **Waco and Fort Worth:** the register shows the cabinet and UPS only as scheduled, for October 28 and 26. Both data sheets say not to travel until Facilities confirms.
- **Technicians:** Bridgeport, Fort Worth, Chico and Waco have nobody named yet.
- **Vault:** techs need to open the SHN folder from site. I assumed they can, so please have Teresa confirm it.
- **Slipped dates:** a cutover more than 14 days after the bench data load stops the job, and the tech calls IE on-call.

**Where sites differ from the pilot**
- **Fort Worth:** /26 subnet, gateway .62, old baud rate 2400.
- **Waco S1 and Chico S2:** RS-485 on Port 2. Back-out there is only a plug.
- **Seagoville:** the only HW-720, with its own steps.

If you edit the document, press Ctrl+A then F9 to refresh the page numbers.

The file is `output/IE-INS-063_Rev_A_Scalehouse_Node_Installation.docx`.
