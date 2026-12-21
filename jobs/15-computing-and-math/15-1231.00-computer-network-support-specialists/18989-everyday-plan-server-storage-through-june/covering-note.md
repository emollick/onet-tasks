I've built the storage review workbook for Gary and the robocopy CSV for Patrick. With Thursday's list done, every volume except SQL01's pre-sized TempDB stays at 20% free or better through June 30. Both datastores stay above 15%.

**Clean up**
- **ERP01 D:** set PressTrack logging back to normal, then delete 79 GB of trace logs.
- **WEB01 C:** delete 23 GB of old IIS logs.
- **WSUS01 D:** run the January clean-up, which should free about 106 GB.

**Move:** 166 old job folders, 1,712 GB, from FS01 E: to ARC01. Everything Cheryl asked to keep stays on E:.

**Extend**

| Volume | Add | Datastore |
|---|---|---|
| RDS01 C: (delete the January 8 snapshot first) | 40 GB | DS-GOLD01 |
| SQL01 D: | 50 GB | DS-GOLD01 |
| SQL01 B: | 200 GB | DS-SILVER01 |
| FS01 D: | 350 GB | DS-SILVER01 |
| FS01 E: | 350 GB | DS-SILVER01 |

DS-GOLD01 goes from 28.1% to 25.4% free, and DS-SILVER01 from 22.1% to 17.3%.

**What Gary should know before approving**
- **PressTrack can't wait.** ERP01 D: fills about January 31. The vendor case closed December 19, but the trace logs are still growing as they did under Verbose. Do this step even if Thursday slips.
- **The folder copy will run past Thursday night.** At the pace of the Tri-Cities copy, it takes about eight nights. E: sits near 13% free until the source folders are removed.
- **There is little slack after June 30.** FS01 D: and E:, RDS01 C: and SQL01 B: all drop below 20% again in July, the first on July 4.
- **WSUS needs its April clean-up too.** If it's missed, WSUS01 D: drops below 20% in early May.

**Questions to settle before Thursday**
1. Is Cheryl fine with the old Tri-Cities jobs moving? She didn't mention them, so I included them (54 folders, 521 GB). If they stay, E: needs 1,000 GB and DS-SILVER01 ends at 13.7%, below the standard.
2. Is ARC01 backed up? Nothing in the folder says. It will hold the only live copy once the sources are removed.
3. Can Patrick confirm the RDS01 snapshot is safe to delete?

**For Patrick:** some folder names contain spaces, `&` or apostrophes, so quote the paths in the robocopy script.

The change number, approval and date boxes on the Work List sheet are blank for Gary.

Files are in output/:
- Storage_Review_2026-01.xlsx
- job_folders_to_ARC01_2026-01-15.csv
