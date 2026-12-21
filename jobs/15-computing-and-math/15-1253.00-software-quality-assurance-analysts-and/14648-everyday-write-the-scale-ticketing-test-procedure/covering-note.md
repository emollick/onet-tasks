Nadia,

The test procedure, TP-TL-003, is ready for review as Rev 0.1, DRAFT FOR REVIEW. It is on form ITS-14A and runs 40 pages, with 11 test cases and 183 steps. It covers all 22 requirements in Exhibit B Section 4. Results, signatures and the execution record are blank for your team.

**Comparing with Jerry's run.** TC-01 to TC-10 are his ten session 3 checks, with the same trucks, weights and order. I worked out the expected amounts from Exhibit B and the baseline data. They match his export on all 12 tickets and on the $2,498.79 daily total.

**Why you probably got stuck at the third truck.** That truck, RH-117, is on the last valid day of its stored tare (day 180) only if the system date is 11/17/2026. If TareLine is closed, its clock goes back to the Windows date and RH-117 reads EXPIRED. The procedure sets the date in setup, checks it before RH-117, and says what to do if it is wrong.

**One test added.** Jerry's run did not check the 2027 minimum charge (WT-301) or an environmental fee of exactly half a cent (WT-304). TC-11 covers both with one extra ticket, 700013, at the end. I have no earlier run to compare it with.

**Before January 12**
1. **Do a dry run.** I wrote this from the documents and have not run it in TareLine. Please have Jerry or Willie go through it once on build 118, then restore the baseline. Four places need attention because the sources don't settle what the screen does:
   - **TC-01 step 4:** what the status box reads before the 3 seconds are up.
   - **TC-06 steps 16–18:** I added a Cancel and reopen so the reason code starts empty.
   - **TC-07 steps 7–9:** I added the same Cancel and reopen here, and assumed the truck entry stays on the screen.
   - **TC-08 step 7:** whether "Only tickets dated today can be voided." appears at once or after the Void Ticket window. The step is written to work either way.
2. **Check Yolanda's access.** She needs the CS-07 credential sheet, Windows sign-in to PBTEST01 and SCALE-T1, and write access to the evidence folder. The files I had don't cover Windows sign-ins.
3. **Allow enough time.** Jerry's run took 1 hour 50 minutes. Yours also saves 39 evidence files, and it should be done in one sitting.

The file is `output/TP-TL-003_TareLine_8.4_Weighing_and_Ticketing.docx`.
