**#wl2-express-up** · Tuesday, October 13, 2026

**Dakota Webb** 8:12 AM
Morning. Sandhills wants to see verification on express-up before they'll sign off the WL2 module. I need you to build us the model for it.

**Dakota Webb** 8:13 AM
Window, motor and regulator as a plant model, with Jin's apinch.c running against it. Compile his file as it is, SW 0.9.4, cal D. I don't want a rewrite of it in Python. Then run it against their spec, SCW-ES-0417, every requirement.

**Jin Nunez** 8:15 AM
C is plain C99, no hardware calls. Call the ISR on hall edges and the task every 1 ms and it behaves. Cal is a RAM struct so you can sweep it.

**Dakota Webb** 8:17 AM
Tamika's bench logs from August are in the folder with her notes. Bench pinch runs all came in well under 100 N so I'm expecting this to be mostly paperwork, but Julie will read it properly.

**Dakota Webb** 8:20 AM
What I need back:
1. the model and harness, zipped (model.zip). Python plus the C is fine. One command reruns everything, short readme
2. results.xlsx, every case you ran with conditions, numbers and verdict
3. report.docx, 4 pages max. It goes to Julie Lindqvist at Sandhills with a copy to Walter. Verdict per requirement, how far the model can be trusted, and what we should do next

**Jin Nunez** 8:22 AM
If anything misses on pinch force, please say whether moving the two thresholds fixes it. That I can do in a day. Anything structural in the code is three weeks.

**Dakota Webb** 8:23 AM
Good point, put that in the report, yes or no with the numbers behind it. Walter decides Friday whether we ship cal D, so I need it Thursday end of day. Everything we have is in the folder, rig's gone back so no new runs.
