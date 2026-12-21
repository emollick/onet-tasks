Katherine,

The activity record (five pages), the activity register (72 rows) and the one-page note to you are ready. Please read the note first, because three things in it can't wait for Dakota and Gabriel on Monday:

1. **Results are missing, and the lot is booked to ship Friday.** 78 ICT-2 results for lot VC26-3317, sequence 48219 to 48296, never reached MES. The station keeps only its latest 200 results. Under the agreement those units can't ship until the results are recovered or the units retested. The lot is on Friday's 15:00 truck.
2. **A second written report to Vasona is also due Friday.** The temperature and humidity sensors in their stores cage went off the network at 23:17:52 Saturday. They were still off in Wednesday morning's monitoring export. The report must say what control was used in the meantime, and I found none in the files.
3. **Saturday's battery work will take the test stations off MES again.** The fixes on the new switch were never saved, so it will lose them when the power is cut. Someone needs to make and save the fix before 06:30 Saturday, or the B2 closet (IDF-B2) comes out of that job.

**Cause:** the spare still held a 2021 network list, and it overwrote the central switch's list six seconds after it was connected. The restart, a loop and failing hardware are not supported by the logs. This contradicts both Dakota's write-up and Redwood Junction's case closure.

**What the record will say under your signature:**
- The restart began at 03:04:21, and your approval came at 03:10:31.
- The approved steps did not call for checking the spare's old list.
- All five Vasona stations passed 60 minutes of counted time.

**Times and names:** every time traces to a source line in the register. The command log ran 6 min 48 s fast and the badge clock was an hour behind; I corrected both, and the working is in the register. Two times, 05:10 and 05:31, exist only to the minute. From 03:22:47 to 03:30:41 Gabriel and Dakota were both at the new switch on a shared login, so the record names both.

I worked only from the files and did not log in to any equipment. Please keep the register in house, along with the console capture, which shows a password in plain text.

Files are in output/:
- CHG-2026-0147_Activity_Record.docx
- CHG-2026-0147_Activity_Register.xlsx
- CHG-2026-0147_Note_to_K_Abernathy.docx
