Charlotte,

WO 26-1246 is complete: pick list, program, overlay and release note. **The list may be loaded on Monday, but only after Controls corrects the belt scale and the checks at the cell pass.**

- **Set count for Soo-ah:** 5 complete sets, 5 L and 5 R. The limit is the robot's rack time at 100 mm/s. Even if all 28 plates fully seen were good and in reach, it would still be 5.
- **Belt scale:** the config says 10.63 counts/mm, but run 0917 measures 10.371. The head pulley was relagged thicker on August 26 and the scale was not checked afterward. The old value puts a plate 37 to 42 mm off at the pick line, against a 3 mm limit. The list already uses the measured value; the robot controller still has the old one.
- **Accuracy:** I expect the list to be within 0.5 mm and 0.2°, and the pick within about 1.5 mm and 0.5°. The pick figure includes my allowance for the gripper, valve timing and belt speed, which the files do not show. The pointer check on Monday is the proof, and the targets are in the note.

**To do today, since nobody is in over the weekend:**
1. Forward request 1 in the note to A. Porter. The new scale must be on the robot controller and the vision PC before first shift.
2. Arrange for Dwight King to be there at first shift. Lockout tag 0463 is his, he works second shift, and he is to walk the belt.
3. Have everyone leave the camera, UFRAME 2 and the belt tracking alone until the run is done. A change to any of them voids the list.

Request 2 is for the press shop. SEQ 5 and SEQ 7 each lack a punched 9 mm hole and should come out after the run.

I tested the program on run 0917 and on altered copies of it, not on a second real run. On the next run, read any CHECK lines it prints before loading that list.

Files are in output/:
- picklist_0917.csv
- make_picklist.py
- overlay_0917.pdf
- release_note_0917.docx
