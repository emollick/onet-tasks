Dana, the recovery plan, memo and three corrected scripts are ready. **Please forward the memo before 2 pm.** Darnell has to order five tapes from the vault by then, or Willie has nothing when the auditors start on Thursday. Nothing has been ordered, switched off or restored yet.

**What happened:** The disks are fine. The July 11 rebuild left out one small settings file, so the weekly clean-up ran on `/data` instead of temporary space. It ran on July 12 and again yesterday, so KVSU batch 2, JE26H and the Holstein joint calls have gone since the thread.

**Terry's idea of copying it all back from gasconade won't work.** The job he switched off on Friday was an old, unused one. The real mirror is still deleting, and the next round is at 1:30 tonight.

| Missing files | Count |
|---|---|
| Come back as the originals | 3,114 |
| Remade from other data (Keoni's three customer runs) | 152 |
| Lost | 44 |
| Sergio's trial folder, staying gone | 18 |
| **Total** | **3,328** |

- **Rachel:** reads for 20 of the 24 isolates in the June 9 run are lost. You may want to call her before she reads it.
- **Soo-ah:** everything on her list should be back by Tuesday 8 pm, except two KVSU animals, KV1037 and KV1118. Her HO26E files exist only on two tapes that have never been test-read.
- **Willie:** four of his five projects by 5 pm Wednesday, the last of them with only about 20 minutes to spare. HER23A follows about 7 pm.
- **Keoni:** all three customer runs before Friday. He must not start tomorrow's 2 pm run until two run folders are copied off the sequencer.

**For Terry, on the scripts:** I tested the safety checks and the tape logic on stand-in files. I have not run the parts that delete files, or the mirror script against a real copy. He should do the `--dry-run` checks on the Commands sheet first, and follow the set-up steps there before using the tape script.

**My assumptions:**
- Remaking each customer run takes about half a day. Nothing in the folder gives a figure.
- Willie's audit projects go ahead of seven older food safety runs nobody has asked for. Those are due Thursday 9 am.

Files are in output/:
- recovery_plan.xlsx
- recovery_memo.docx
- scratch_clean.sh
- mirror_nightly.sh
- weekly_tape.sh
