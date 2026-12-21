Ms. Duncan,

The 2026-Q2 set, the updated register and the five restore data sheets are ready. All five back-ups passed the WI-ENG-014 checks, with one known label exception on R2. The zip can go to Ms. Ramirez as it is. Each sheet is one page, front and back.

**Before the shutdown**
1. **R1, part 4471:** The two points moved on June 10 are only in the loaded program; the copy in PARTS is still the old one. If another job is loaded and 4471 is then reloaded from PARTS, the change is lost. It needs to be saved to PARTS. R1 should then be backed up again and its sheet reissued, because the sheet tells the technician not to use the PARTS copy.
2. **R2, axis 6:** The label on the arm is still the old one (4.3879). The correct value is 4.40126, and the sheet says so. The new label has not arrived.
3. **R4, IP address:** The back-ups do not contain IP addresses, so all five come from the register. R4 was rebuilt on May 21, so please have its address confirmed on the pendant.
4. **Restore steps:** The values come from the set, but I wrote the pendant steps from general ABB IRC5 practice and have not tried them at a controller. Please have Mr. Jones walk through one sheet before June 29.

**What changed since March**

| Robot | Files added / changed / removed | Main points |
|---|---|---|
| R1 | 1 / 4 / 0 | P5120 is new; P4102 is at rev C |
| R2 | 2 / 4 / 0 | P3311 and P3312 are new; P3260 is at rev B; gun TCP re-taught May 7; hopper switches added, but no program reads them yet |
| R3 | 0 / 1 / 0 | New axis 5 motor: offset 3.18347, was 3.60912; the March set must not be restored |
| R4 | 0 / 7 / 1 | New system on RobotWare 6.13.04; B1010 is at rev B; BLAST_TEST left off on purpose |
| R5 | 1 / 2 / 1 | R1340 is new; R0905 is at rev C; R0750_OLD deleted |

- **R3:** Only the second back-up (_B) is filed.
- **R4:** I marked its March line in the log as the last set before the RobotWare change. Sets from March and earlier will not restore onto the new system.
- **R5:** A restore does not bring back its part programs. They are in EXTRA, and the sheet explains how to copy them back.
- **Log entries:** I entered LS as "Filed by" and June 15 as the date filed. Please correct the date if you file it on another day.

Files are in output/:
- RBK_2026-Q2.zip
- Robot_Backup_Register.xlsx
- R1_RestoreData_2026-Q2.pdf
- R2_RestoreData_2026-Q2.pdf
- R3_RestoreData_2026-Q2.pdf
- R4_RestoreData_2026-Q2.pdf
- R5_RestoreData_2026-Q2.pdf
