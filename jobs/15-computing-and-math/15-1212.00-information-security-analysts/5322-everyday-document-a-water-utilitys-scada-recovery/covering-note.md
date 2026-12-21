Deepa,

SCP-07 Rev 3 (13 pages) and test record TR-2026-01 (6 pages) are ready for your review. Randy's signature lines are blank in both. Only the test record goes in the Board packet; SCP-07 is nonpublic.

**What the Board will read**

Two of the seven recovery targets were missed, and the record says so plainly:
- **Hand operation:** it took 66 minutes against a target of 60.
- **Historian:** the backup we restored was 54 hours 25 minutes old, against a limit of 48 hours.

SCADA was back in 5 hours 54 minutes against 8 hours, but Justin was already at the plant. Travel of up to 2 hours could use nearly all of that margin, and the record says that too. I worded some actions more generally than in the debrief notes because the packet is public.

**Needed before Randy signs SCP-07**

1. **License key and admin passwords.** Policy 6.4 says the procedure must state where these are kept, and nothing you sent does. The spot is highlighted on page 7 for Justin to fill in.
2. **Opening the fire safe every morning.** The daily disk swap needs it open seven days a week, but only Abebe and Randy are listed as able to open it. Who covers weekends?

**What I added or assumed, for you to confirm**

- Operators pull the internet cable, which also cuts the VPN. Our technician turns the VPN off in the firewall on arrival.
- Operators do not swap the backup disks during an incident. If they are unsure of the cause, they treat it as malware.
- The technician collects the spare, disk and password from the District office on the way to the plant.
- New server passwords also go in a sealed envelope in the fire safe.
- While the spare is in service after an attack, Rice's Point backs it up daily to a clean disk.
- Rice's Point reruns any failed backup the same day. One missed night can put the historian past 48 hours again.

**Gaps still open**

- **Only a day or two of offline history.** With two disks swapped daily, malware that goes unnoticed longer than that could be on both. I suggest a third disk, swapped weekly.
- **Alarm text modem.** It stays connected during an attack, and the debrief did not cover it. Reggie and Justin should decide whether it gets unplugged too.
- **Not yet practiced.** The hardware-failure restore from NAS-01 was not part of the drill. Justin, not the operators, did the unplugging, so please include that in the September repeat.
- **April 30 backup failure.** The backup storage ran out of space. The next night worked, but nothing shows the cause was fixed.
- **Spare server.** The log says its disks are "to be wiped," but no one is assigned and there is no date.

Files are in output/:
- SCP-07_SCADA_Recovery_Procedure_Rev3.docx
- TR-2026-01_SCADA_Recovery_Drill_Test_Record.docx
