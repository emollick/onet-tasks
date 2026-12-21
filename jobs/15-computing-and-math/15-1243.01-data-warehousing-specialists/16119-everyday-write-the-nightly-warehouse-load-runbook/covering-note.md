Nadia,

RB-07 is done: 13 pages in Word, in Ravi's RB-03 layout. Page 1 takes Jack from the text on his phone to the fix and the latest time to start it. The approval line says "Not yet signed", ready for Russell on the 29th.

**None of the commands have been run.** I wrote them from your scripts and checked every job, step and procedure name against those. Before July 1, Jack should try the read-only queries, the file access and one by-hand load with his own login.

**What the procedures say about running steps twice**
- **Step 9 is never safe to repeat as it stands.** It adds the tank readings again each time, which is what happened last August. Jack has to delete that batch's rows first.
- **Steps 4 and 5 move their files to archive once loaded.** To repeat them, or to start over from the top, he has to move the files back first.
- **Nobody should skip past a failed step 3.** On a Sunday, step 8 would then mark two years of deliveries as deleted, and running it again would not bring them back.

**Latest restart times, from May**

| Start at step | Mon–Sat | Sunday |
|---|---|---|
| 1, 2 or 3 | 3:40 | 2:05 |
| 4 | 4:08 | 3:46 |
| 5 | 4:12 | 3:49 |
| 6 | 4:13 | 3:51 |
| 7 | 4:21 | 3:58 |
| 8 | 4:29 | 4:05 |
| 9 | 4:48 | 4:49 |
| 10 | 4:50 | 4:50 |

I counted through step 10, because that is when the marts are ready. On a Sunday, step 2 doesn't give up on the BOL file until 2:15, which is already too late for a full reload. Jack then switches to your weeknight-size load, which can start as late as 3:40.

**Rules I added, for you or Russell to change**
- If the marts aren't finished at 4:45, Jack calls Yolanda.
- If the BOL file still isn't there at 3:30, he uses the header-only file.
- On Sundays he also looks at 3:20, because a late start can miss 5:15 without sending a text.
- If a later night has already loaded, he leaves the missed one for the warehouse person. Loading out of order can count corrected BOLs twice.

**Dates for Jack:** he may get a rack price text over the July 4 weekend, when no prices are posted. The next FuelTrac patch night is July 14.

**One question:** is Jack's first load the one at 1:15 am on Wednesday, July 1? The runbook only says he is on call "from 7/1/2026", so please settle that with him.

Enjoy your leave.

Files are in output/:
- RB-07_Nightly_Warehouse_Load.docx
