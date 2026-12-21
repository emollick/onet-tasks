Margaret,

The run specification and the filled-in control file are ready for Igor. The pilot working, with the warm-up plot and the numbers behind the replication count, is in Appendix A.

**What it settles**
- **Run length:** each replication has a 16-week warm-up, then 62 weeks that count. First-priority waits settle in about five weeks. Booked-transfer waits under option D take until about week 16, so that sets the warm-up for every roster.
- **Replications:** there are 64 for each of the six rosters. On the pilot figures 37 would just do, but 12 pilot replications are a thin basis. I estimate 37 has about a 3 in 10 chance of meeting the committee's precision on all ten results, and 64 about 8 in 10.
- **Thursday's timing:** the run takes about 9 h 53 min, so an 18:00 start finishes around 03:53, two hours before the backup takes the PC.
- **Random numbers:** every roster gets the same patients. The numbering starts at replication 13, so nothing from the pilot is reused.
- **Intervals:** differences are taken replication by replication. The intervals are widened so that the 95% confidence covers all ten results together.
- **If Friday falls short:** Monday's 64 extra replications per roster are already in the control file, held until released. The specification also covers a larger shortfall or an incomplete night. The decision rests only on the margins, not on which options look good.

**For Igor**
- The 90th percentile needs the event log, which was off in the pilot. Section 6 has a one-minute test to run before the main run on Thursday.
- The notes don't give the event log's time unit. I assumed minutes, and that test will show it.
- Please confirm that Monday night has the same hours and all 8 workers.
- The appendix has pilot values his post-processing code should reproduce.

**Please don't pass the pilot figures in the appendix to the committee.** They are there to trace the settings and test the code; they are not results.

I haven't run the engine or loaded the control file into it. As a side check on the warm-up, I built a rough version of the model from the description. It also had option D settling by about week 16. None of its numbers are in the specification.

The files are in output/:
- run_specification.docx
- run_control.xlsx
