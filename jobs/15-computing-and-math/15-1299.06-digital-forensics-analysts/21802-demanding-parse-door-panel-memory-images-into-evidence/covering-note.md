Dear Ms. Khoury,

I enclose the script, the two CSV tables, the cage schedule and the two-page note. All four panels could be read. The results match your server's last daily summary (June 16) on every line.

**Cage doors, 6:00 p.m. June 27 to 6:00 a.m. June 29**

The schedule lists 27 complete badge reads, plus one incomplete read that is shaded. The times are within 4 seconds of true Boston time. Please note the following before relying on it:

- **Gaps in the record.** The cage panel had no power from 9:40:00 to 10:55:08 p.m. on Saturday, June 27, and from 4:12:21 to 4:31:05 a.m. on Monday, June 29. It recorded nothing in those periods. When it restarted on Saturday night, door C-1 was standing open.
- **One badge cannot be identified.** Someone was admitted at C-1 just as the power failed at 9:40 p.m. The badge number was not saved, and nearby reads should not be used to guess it.
- **The outside reader at C-2 has refused every badge since its June 23 repair.** The likely cause is two crossed data wires, which we have not inspected. The badges can still be read and are shown as refused. The reader was still refusing badges on July 1 and should be repaired.
- **Two badges in the schedule have since changed hands, or had just done so.** We give the holder on the date of the read: RV-0377 for badge 47-20311 and RC-1188 for badge 47-20137. Both handovers were entered from a paper log we have not seen. Please keep that log.

**Times**

Your server clock was about 4 minutes 7 seconds fast, so the panels were too. We have corrected this. Other times printed by that server are probably fast by the same amount. Accuracy is 2 to 8 seconds from late May 2026 onward, and widens to 40 seconds by October 2025.

**Other points**

- **Damaged records.** Nine events are damaged beyond reliance, including the incomplete cage read. They are in `exceptions.csv`, not `events.csv`.
- **Another site's data.** The cage panel is a reconditioned unit and still holds 8,194 records from before it was installed at Drydock Avenue. We left these out. Please handle that image as containing someone else's data.
- **Battery and clock cell.** Both need replacing in the cage panel. Until then, each power cut will stop it recording and reset its clock.

**For Ms. Coleman**

`README.txt` explains how to run the script and lists the file fingerprints her results should match. It also covers use at your other terminals. The script needs `drydock_settings.json` beside it, and `run_log.txt` shows each check.

Yours faithfully,

Digital Forensics Unit
Colonnade Protective Services

Files are in output/:
- panel_events.py
- drydock_settings.json
- README.txt
- events.csv
- exceptions.csv
- cage_schedule.xlsx
- Note_on_method_and_reliance.docx
- run_log.txt
