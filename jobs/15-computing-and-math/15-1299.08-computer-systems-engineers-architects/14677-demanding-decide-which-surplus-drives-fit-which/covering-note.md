Vikram,

I've done the memo to Reggie (two pages) and the workbook. We should **take Lots 1, 2 and 5, leave 3 and 4, and buy 12 new drives from Memphis.** That comes to $9,723.56 all in, $276.44 under budget. The whole room at $9,900 is really $11,652.30 with premium and tax, and we would still need the Memphis drives.

**I would not put the Samsungs in the cluster.** Josiah's test didn't wait for each write to be safely stored, but the bale system does. The QVO sheet lists no power-cut protection, and at 4 TB it's too small for a vault export. Each node gets two NetApps, two PM883s and one S3710 instead.

**The tags that differ from Josiah's list:**
- **Lot 2:** these drives aren't dead. They are in NetApp's own 520-byte format, and eight of the twelve look healthy.
- **Lot 4:** seven of the eight have run close to five years, and their hour counters were reset.
- **1-04** is locked with a password. **1-05** and **5-03** have cable errors, not bad drives.
- **EB-04**, the West scale kiosk, is too hot for an ordinary drive, so four boxes need the industrial ones.

**Not proved yet:**
- **The Lot 2 reformat:** Josiah needs to start today, beginning with 2-03, a worn-out drive. The steps are on the "Tests July 20-23" sheet.
- **If fewer than six NetApps pass:** leave Lot 2 and buy two PM893s, for $9,862.66. That covers two harvests. The cluster then needs more drives before fall 2028, and the photo archive stays on FS01.
- **The 5 ms log write:** nobody has measured it on these drives. Josiah tests it on the drives this week and on the finished cluster before August 28.

**Where it's tight:**
- **Cluster:** if a NetApp dies in June 2030, that node reaches about 83% full, against the 85% warning.
- **Camera recorder:** it has about 6% to spare.

**Needed this week:**
- **Today:** Reggie's approval. The memo asks for the full $10,000, because a replacement recorder spare could add $240.75.
- **Friday before noon:** your lot numbers to Yazoo Basin in writing, and Luz's Memphis order the same day. Memphis doesn't hold stock without one.

The memo is marked from "Systems engineering, for Vikram Bennett"; change that if you want it under your own name.

Files are in output/:
- Memo_Delgado_Sidon_drives.docx
- Sidon_drive_plan.xlsx
