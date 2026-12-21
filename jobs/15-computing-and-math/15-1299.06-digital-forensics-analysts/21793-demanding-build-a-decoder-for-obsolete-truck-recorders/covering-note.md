Ruth,

The decoder is finished and reads all three images. The script, the 12 CSV files and the format document are ready. At FleetView's own rounding, our files match every vehicle value it exported for SL-4471 and SL-5208. Clock times differ, because FleetView's are wrong.

**FleetView clock times are 18 seconds fast.** It shows satellite time without the leap-second correction, and Isabella's drive test confirms this. Our files are corrected and good to about 1 second. FleetView also prints 0.0 mph and brake Off when the recorder had no data, where ours are blank. Any earlier claim that relied on FleetView times or zero speeds may need another look.

**For Winona, on SL-5316** (section 12 of the format document):
- **Time:** the recorder triggered at 05:47:52.6 EST. That is not necessarily the moment of contact.
- **Damaged second:** the event samples from 1.0 to 0.06 seconds before the trigger failed their error check, so they are blank. One good record inside the gap shows 37.3 mph with the brake pedal at 66%.
- **Rebuilt speeds:** the 26 speeds after the gap, from 30.4 down to 14.9 mph, are worked out from a later good record. Each row is marked.
- **Braking:** the brake switch was reporting a fault on every row with data that day, so it shows "Error". Use the pedal column, which first rises 1.9 seconds before the trigger.
- **End of data:** vehicle data stops 1.6 seconds after the trigger, at 14.9 mph. The files do not show the truck stopping.
- **Later session:** the last session in the image has no known date. It fits the yard's jump start, not the collision.

**Not settled:**
- The collision's trigger code, 5, is not identified. Please don't let anyone label it "Impact".
- SL-5316 is our only 4.2 recorder. It passes the internal checks, but we have no FleetView data or drive test for that firmware.
- The script has not been run on an examiner workstation.

Please don't use Otis's script on these. It ignores the error check on 4.x, shows missing speed as zero, and puts November times an hour off plus the 18 seconds.

**Questions for you:**
1. Should section 12.3 go to the other side as written? It shows what the damaged second would read if one byte were corrected. The evidence for that correction is strong, but it is a reconstruction, so I kept it out of the CSVs.
2. Can Jeremy take a second read of the SL-5316 recorder? It would show whether the bad byte is in the recorder or came from the copy. He should use the technician menu only, because a normal power-up starts a new session and could overwrite data.

Files are in output/:
- vr210_decode.py
- VR-210_format.docx
- csv/ (12 files)
