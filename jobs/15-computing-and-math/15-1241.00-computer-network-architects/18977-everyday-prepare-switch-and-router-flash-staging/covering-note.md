Teresa,

The zip of 12 command files and the workbook for CHG-1187 are ready. There is no file for TUL-ACC-04 because it is retired. I checked the commands against Keoni's captures and the workbook, but nothing has been run on a live device.

**Result:** All 17 flashes meet the standard after the load. The tightest is TUL-ACC-03, about 214 MB over the minimum. 121 files and one old image folder come off. In the workbook, filter the Action column on the Files sheet to see them with the reasons.

**Files staying that you might expect to go**
- **TUL-RTR-01:** the old 17.06.05 image stays because the second boot line still names it.
- **SAP-SHP-01:** the November 18 crash file stays because TAC SR 698214377 is open.
- **TUL-ACC-03 and SAP-RTR-01:** one packet capture on each stays. They will be 12 and 13 days old on the night.
- **SAP-RTR-01:** the four phone load files stay because the router serves them to the Plant 2 handsets.

**Images copied to the server first:** These three old images are not in the images folder, so each is copied there before it is deleted:
- 15.2(2)E9 from TUL-SHP-01, switch 2
- 16.12.04 from SAP-ACC-01, switch 2
- 16.09.06 from CAT-RTR-01

**For Keoni**
- **Old packages:** on five of the 9300 and 9200L switches and stacks, `install remove inactive` lists what it will remove and asks y/n. The expected list is in each file. If it differs, he answers n and stops on that device.
- **TUL-ACC-01:** the new image goes on switch 2, the active one. He confirms that before starting.
- **Catoosa:** about 1.28 GB goes down that circuit and 514 MB comes back. It dropped partway through a copy on November 19, so I suggest starting there early.

**Please confirm before you approve**
1. Are there any open TAC cases besides SAP-SHP-01? I went by the device list, which shows none. If there is one for TUL-RTR-01, TUL-ACC-01 or TUL-SHP-01, its crash files must stay, so take those copy and delete lines out.
2. Will Aaron be reachable Tuesday night? The files tell Keoni to call him if something doesn't match.

Files are in output/:
- CHG-1187_command_files_20261215.zip
- CHG-1187_flash_workbook.xlsx
