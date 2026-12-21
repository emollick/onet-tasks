Joan,

The Line 4 load for WO 118264 is ready for Omar to proof Thursday morning. It's one feeder setup for both sides, bottom side first. I couldn't get hand placement to zero; it's three parts per board, or 420 for the job.

**Why three:** The job needs all 80 feeder slots. The job log has slots 73-80 out, with the connector due 8/7, after our 24 July ship date. Placing L1, SW1 and Y1 by hand frees exactly the eight slots we're short, and no smaller set of parts Omar accepts by hand would. If he gets those slots back before Thursday, I can send a load with no hand parts.

**What you and Omar should know:**
- **The rev D placement file in the library is wrong.** It's the rev C file under a rev D name. It would have put 23 parts out of position and seven in backward. I took positions from the rev D netlist instead, and all 191 parts match the rev D assembly drawing.
- **D21 and D22 go in as printed.** Omar's guide says to turn them 180, but that was for older boards. Rev D fixed the problem, and turning them now would short the relay supply.
- **Parts follow the released ECOs for -03, not just BOM rev F.** The note to Omar lists each change. I left out the rev E changes because that ECO isn't released.

**What I need from you:**
1. Please have Nathan tell the customer about the three hand placements.
2. Please have Linh issue a correct rev D placement file and pull the mislabeled one.

I filled in our row of the job log as built 13 July by A. Spencer, status L (waiting for proof). The library files I used are on its "Files used" tab. The ECO entries there come from the library index, since I only had the printed packet.

Files are in output/:
- 118264_TOP.csv
- 118264_BOT.csv
- 118264_FDR.csv
- 118264_HND.csv
- SP_job_log_Line4.xlsx
- 118264_note_to_Omar.docx
