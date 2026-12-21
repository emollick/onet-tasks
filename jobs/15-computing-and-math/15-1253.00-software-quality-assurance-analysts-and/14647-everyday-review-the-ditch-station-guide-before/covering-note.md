**To:** Zachary Reed
**Cc:** Judy Rojas; Otis Stone
**Subject:** RE: UM-210-03 Rev F, QA review: revise and resubmit

Mr. Reed,

The QA review of UM-210-03 Rev F is complete. The disposition is **Revise and resubmit**, with 5 Critical, 27 Major and 4 Minor findings. The guide must not go to the printer until a corrected draft has passed a second review.

**Critical findings**
- **5, Section 2.3:** The warning to remove the battery fuse comes after the wiring steps.
- **19, Table 15:** The K value for the 9 in. flume should be 3.07, not 3.70. The printed value gives flow 21% too high.
- **23, Section 7.2 and Tables 18 and 26:** The log holds 122,880 records, not 163,840. A reader who plans exports from the old figures will lose records.
- **27, Table 20:** The running total register is now uint32 with a scale of 0.001, not float32.
- **33, Section 10:** The guide says stored records are kept. The update erases them.

**What you need to do**
- The corrections are tracked changes, and each comment starts with its finding number. With all of them accepted, the settings, registers, bits and messages match the build.
- Please check the new text in Sections 3.2, 10.1 and 10.2 most closely, because I wrote more there.
- Update the Contents after you accept the changes.
- The guide goes to the printer on Monday, April 27. A corrected draft by Thursday, April 23 would leave Friday for the second review.

**Questions for Mr. Stone**
1. Is the build as intended for findings 15, 19, 28 and 29? No change request explains these differences. The bench results support the build on all but 15, the LVL.WARMUP default (3 s in the build, 5 s in the draft).
2. Does an updated station keep its old PWR.CUTOFF of 10.5 V? The bench output suggests that it does. If so, Section 10.2 needs one more line; the wording is in comment 34.
3. Can a settings file saved on 4.1 be loaded safely on 4.2? It holds ALM.DELAY in minutes.

A few statements have no source that QA can check, such as recovery mode and the 6-minute export. They are listed under item 5.6 of the checklist for Mr. Stone.

**For Mr. Arnold:** Finding 6 adds a step to refit the battery fuse. Please confirm the wording.

**For Ms. Rojas**
- I dated the review April 16 in the form and in the tracked changes. Please correct the form if your records differ.
- The release approval block is blank.
- The review holds for build 4.2.0-rc3. If the released build changes a setting, register, message or limit, the guide must be checked again.

Ama Wilson

**Files are in /work/output:**
- UM-210-03_RevF_draft_QA_review.docx
- QF-07_UM-210-03_RevF.xlsx
