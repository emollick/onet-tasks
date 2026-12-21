Elizabeth,

The commented `hbelig.pl` and `hbelig_run.sh`, HB-100 revision D and the one-page cover note are ready. The commented files are safe to promote. However, **the April 22 run will be wrong unless the May rates row is corrected first**, and six members have lost April coverage they should have. I fixed none of this, because the CR is comments only.

**Before April 22**
1. **May rates:** the new row is dated 202605, but the table goes by work month, so it should be 202603. As it stands, May and June coverage will run at the old 130 hours and old dollar rates. This needs a CR, Amanda to change the row, Patricia to test, and Charles's approval.
2. **Manifest:** even a comment change fails the integrity check, and the job then won't run. Ronald must remake the manifest when he promotes the files.
3. **Failed runs don't stop:** since October 2020 the job carries on after a failure and replaces the good master with a bad one or none. Have Ronald run with `-n` first and check the result until this is fixed.

**Coverage to restore now (Patricia and the carrier)**

4. **Falls Creek Mechanical:** it was given employer number 4417, which is still on hold from the old Meridian bankruptcy, so its hours are dropped. Members 1001247, 1001480, 1002241, 1002674 and 1002897 lost April coverage. January's hours were very likely dropped too.
5. **Member 1003386:** the program cut 130.00 reciprocity hours to 129.99. The CR log says this was fixed in 2018, but it never was.

**For the Fund, Charles and your privacy officer**

6. **Plan rules:** Amendment 7 (bank maximum) was undone by accident in August 2023. The pre-apprentice "no bank" rule has never worked. Arthur and the trustees need to decide about past months.
7. **Privacy:** a source comment held a member's Social Security number and a medical note. I removed it, but it is still in production, in Subversion and in the log in your folder.
8. **Audit:** three CRs are marked implemented but are not in effect, and two changes had no CR.

**Your three examples:** 1002951 was correctly covered and is due a $13.20 refund. 1004467 was correctly covered. 1003386 should have been covered.

**For Charles:** the program compiles to the same code as production, and a rerun of February gives identical files. A plain compare will show production lines 51, 60 and 250 as changed. Each had a wrong comment at the end of the line, and I corrected only that.

**For Brandon:** answers 4, 5, 7, 8 and 9 in Homer's e-mail don't match production. HB-100 section 8.14 corrects them.

I had only the February run, so I can't say who was affected in other months. I dated the documents April 10 and left the HB-100 sign-off lines blank.

Files are in output/:
- hbelig.pl
- hbelig_run.sh
- HB-100_HBELIG_revD.docx
- Cover_note_CR-2026-007.docx
