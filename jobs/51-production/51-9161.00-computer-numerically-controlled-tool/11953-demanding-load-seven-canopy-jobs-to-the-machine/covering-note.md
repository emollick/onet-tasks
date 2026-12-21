Danielle,

The load plan, the package and your one-page reply are ready. Six of the seven parts are planned to be cut in full before Tuesday's 6:00 AM truck. The 30 thrust bushings will miss it unless you send a corrected O7710 by **2:45 PM today**.

**What I need from you:** repost O7710 in lathe G-code system A, the way your Rev B was. Keep the number, the Rev C bore and the oil groove. Send it as a new revision with its byte count. Our lathe can't run Rev C as posted. A file sent tonight or Saturday is too late, because nobody here can release a program after 3:30.

**Three jobs are not where R7 put them:**
- **Pivot nodes, V1 to V3:** V1's serial line can't feed your finish pass at F100. It would cut the show face at about F29.
- **Drive plates, V3 to V1:** both jobs on V3 need about 100 hours, and V3 has 88.
- **Latch housings, V1 to V2:** your serial engraving macro has the same number as our tool break check on V1.

**Two risks for your project manager:**
- **Unloading Tuesday:** the pivot nodes, drive plates and trunnions finish Sunday and Monday with the building locked. Nobody is scheduled in before 6:00 AM Tuesday to take them off the pallets. This still has to be settled with Harold today, or the truck may wait.
- **Unattended machines:** if V1, V3 or H1 stops over the weekend, we won't know until Tuesday.

**What I assumed:**
- Finish times use the setup sheet times, with no allowance for stoppages.
- The three V3 files drop ".NC" from their names, because V3 looks programs up by O number. Their contents are unchanged.
- A control may show up to 5 characters fewer than the file size.

The package holds 20 files, all byte-for-byte from your RELEASED folder. O7710 Rev C is left out. In the plan, the evening and Saturday people each have their own page.

Files are in output/:
- load_plan.xlsx
- load_package.zip
- reply.docx
