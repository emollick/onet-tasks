Sophia, Ingrid,

The DLVFCST trial run is done, and my recommendation is **Not ready**. The completed log and the zip of test files are attached. I tested 111 conditions across all 21 rules: 90 passed and 21 failed. They come down to 11 defects: 7 critical, 2 serious and 2 minor.

**Why not ready**
- **Missing stops:** on the real accounts the program listed 13 stops, and the spec calls for 19. The six missing tanks are exactly 3 days from reserve. Nothing in the output says they were left off.
- **Critical accounts on credit hold:** class X accounts (nursing homes, clinics, child care) drop off the delivery list. None of the five real ones is on hold today.
- **Two tickets in one day:** only the last one counts. This happened to 31988 in the real data, so its gallons are 2,597 short in the file for the master update.
- **K-factor limit:** there is no lower limit, so one bad ticket can pull a K-factor down too far.
- **Blank dates or weather:** a new account with no last delivery date stops the whole run, with no list for anyone. A blank ticket date or weather reading does the same.

**Run sheet:** steps 3, 5, 7 and 10 need correcting. The command in step 3 doesn't run. Step 5 tells Thuy to throw away a good run whenever she gets RC=4, which will be most nights. Corrected wording is on the last tab.

**To make the 21st:** Brian fixes defects 1 to 7, and 9 if he can. Then all 29 tests are rerun, and the corrected run sheet is walked through once on the operations PC. One command in the zip reruns everything in seconds and shows what still differs from the spec.

**Please check or fill in**
- **Sophia:** I left "Trial run by" blank on the cover for you.
- **Ingrid and Brian:** the spec doesn't say what to do with a blank weather reading. I treated it as "no reading", which is the basis for defect 7.
- **Gloria, three tickets:**
  - T418796 (11187) is dated the 8th, so it was rejected and that fill never gets posted.
  - T418823 is for 24771, which isn't on the customer file.
  - T418809 (16512) shows 129.2 gallons where about 203 was expected, so it may be a keying error.

I ran this on a Linux test machine, not the operations PC, and didn't try printing. For the 11 pm update I only checked that the file is there. I didn't change the program.

Files are in output/:
- DLVFCST_trial_run_log.xlsx
- DLVFCST_trial_run_pack.zip
