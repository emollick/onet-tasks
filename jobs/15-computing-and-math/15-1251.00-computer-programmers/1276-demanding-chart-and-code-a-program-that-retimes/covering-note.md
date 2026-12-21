William,

The charts, the program, the 104 run and the note to Keisha are done. **The 104 caption file is not ready to ship.** It finished with return code 4: 307 captions placed, 5 dropped, and 37 items for a person to look at.

**What has to happen before 104 goes out**
- **Silenced words:** two captions, at 01:08:02;08 and 01:09:00;05, still show the words standards and practices took out of the sound. The spec says the program never rewrites a caption, so a captioner has to fix them.
- **Bumpers:** the two bumpers have speech and no captions. Someone needs to take them down by ear.
- **Timing:** Nancy has the decoder on Wednesday the 18th. The captioners' fixes need to be in before then, or she will have to check it twice.
- **Reruns:** don't run the job again into the same folder once captioners have started. It writes over their corrections.

**The open item on rules 4.5 to 4.7:** lateness is protected first, then the 30-frame minimum. A caption can wait up to 10 frames to give the one before it its time. Closing small gaps never conflicts with the other two. The order and the reasons are on sheet 17 and in the note.

**What I checked**
- A script confirmed that every numbered box on the routine sheets is in the code, and that every function has a sheet.
- A separate checker played the new caption file back, and it matched the log on every caption. It has not been through a real decoder.
- I also ran about 190 made-up jobs, both good and broken. Bad input stopped with return code 8 and wrote nothing.

**Before you pass it on**
- **"Drawn" is blank** on all 25 chart sheets. PS-07 wants a name there. I dated the charts 13 February and the note the 17th.
- **The run date in the summary says 12 December 2026**, because the clock on my machine is wrong. To correct it, rerun on a workstation before the captioners start. Nothing else in the files should change.
- **The job file has no field for the dialogue channel.** The program uses channel 1, as the work order says, unless the job file has a `dialogue_channel` field. Eric should add that to the spec.

Files are in output/:
- capconform_charts.pdf
- capconform.py
- TBN-104_SYND_v3.scc
- TBN-104_SYND_v3_log.csv
- TBN-104_SYND_v3_exceptions.csv
- TBN-104_SYND_v3_summary.txt
- cover_note_keisha.docx
