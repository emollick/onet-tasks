Earl, the command files, workbook and one-page memo are ready. The plan finishes at about 03:15, with nothing reloaded and nothing activated. Every flash ends above 15% free; the lowest is 18.3%.

**The commands haven't been run on a switch.** I wrote them from Monday's captures and checked every delete, copy and MD5 against those captures, the image catalogue and the server listing. Copy speeds and install times are my estimates. If copies run 50% slower and the typing 25% slower, the last close is 03:50, with COL-FRZ-02 left for another night.

**I need two answers from you:**
1. **Are you OK with three boot-setting changes?** They go beyond the change request, but without them a power cut won't bring these three back as they are today:
   - **ORB-WAN-01** would ignore its saved config, and Orangeburg would stay dark.
   - **CAY-DIST-01** switch 2 would boot 16.12.08 and not rejoin its stack.
   - **FLO-WAN-01** has no boot line, so it could start the new release early.

   They're already in the files, first in the run. The first two are exposed now, so I'd fix those tonight.
2. **Which is the 24th device?** The change request, captures and nightly backups all name the same 23, so the zip has 23 files.

**Other people to chase (details in the memo):**
- **Minh** has to create the backup folders on COL-NMS-01 by noon Thursday. Without them the backups fail, and Austin can't delete or stage anything.
- **Anita** needs to decide whether to raise the size limit on the Cayce log folder. It fills around 28 June to 3 July, then the switch deletes the oldest file, before the insurer arrives.
- **Thuy** should tell TAC that their trace file is cut short. The full one goes up Thursday night.

**For Austin:**
- COL-ACC-02 runs from a file that was on his delete list, so it stays. Three other files on the list also stay because the configs use them.
- CAY-DIST-01 gets no `write memory` at close-out.
- He should have Bradley's number ready.

Files are in /work/output:
- CHG-2606-014_command_files.zip
- CHG-2606-014_workbook.xlsx
- CHG-2606-014_memo.docx
