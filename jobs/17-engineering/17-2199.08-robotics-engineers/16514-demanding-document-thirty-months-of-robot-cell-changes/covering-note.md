Richard,

I've finished all three files: the record (17 pages), the change register (34 changes) and the one-page cover note. Rev D can be signed as a description. The cell it describes should not be running in automatic, and that decision shouldn't wait for Thursday.

**What to act on now**
- **The stack-side light curtain is too close.** It needs to be 1,184 mm from the gripper, and it is 865 mm at best.
    - **Causes:** the robot has run at 100% override since May 19. A 30 mm curtain replaced the 14 mm one in January. The controller's safety model is still the old gripper.
    - **What won't fix it:** going back to 80% alone leaves it 95 mm short. 100% doesn't work with the curtain where it is, even after everything else is corrected.
    - **What I recommend:** place heads by hand until Laura releases the cell.
- **The March 2025 near miss can happen again.** The controller repair last November loaded a nine-month-old image. That removed the vacuum circuit B check and the slow carry for large heads. CMMS still shows the corrective action as closed and effective.
- **Ten settings are away from their approved values.** Six of them came from that same repair. They have to be corrected in the order given in Section 14. Nobody should touch up the S3 pick, or correct the tool length on its own.
- **No saved image matches the cell.** Have Christian take a full one before anyone changes anything.

**Before you sign**
- The validation line reads NOT CURRENT, and only a new stop test changes that.
- The author line is blank for you to fill in.
- The open-item owners are my proposals, including new owners for Julia's items. Please confirm them.
- Six changes since November have no change request. You need to rule on whether restoring approved values needs a new one.

**Where I used judgment**
- The extra 128 mm for the 30 mm curtain comes from the ISO 13855 formula, which is not in the folder. Laura should confirm it.
- I inferred what the old image contained from its date and from what came back, because the image itself isn't in the folder.
- The controller clock is 31 days slow, so I converted its dates. Its stamp for the 100% change falls on the day of April's approved trial, but the change was made on May 19.
- Section 12 lists everything the folder doesn't answer.

Files are in output/:
- GLD-AR-0231_RevD_RW2-R1_application_record.docx
- GLD-AR-0231_RevD_RW2-R1_change_register.xlsx
- GLD-AR-0231_RevD_cover_note.docx
