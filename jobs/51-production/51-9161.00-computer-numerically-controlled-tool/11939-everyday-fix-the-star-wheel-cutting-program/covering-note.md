Karen, Rev B of the program and the setup sheet are done. I backplotted the whole program in software at .785 and .768 thick, but not on the Haas. No tool hits a clamp, everything cuts through, and the wheels stay tabbed in the sheet to M30. The same check on Rev A shows Billy's C5 crash.

Every problem in Billy's log is fixed in the code, and the header lists the edits as B1 to B9. Lines I didn't change are exactly as they were in Rev A. Datum, tool numbers, offset numbers and D05 are the same.

**T6, which never ran:**
- **Clearance:** it had the same Z.1 move through C5 that broke T5. It now crosses at Z2.0.
- **Tabs:** T5 and T6 share the star contour, so I put the tabs in a separate T5 last-pass sub. The chamfer pass doesn't see them.
- **Speed and feed:** it had the same 8000 RPM and thin chip that melted on T5, so I gave it the same 70/130 correction: S5600, F65. This is my call, not proven at the machine.

**Hub bore:** the finish path is now 3.0068 diameter. Billy's bores averaged 2.9943 after resting, so this should land at 3.001. That comes from one blank, and an oversize bore can't be saved.

**One thing to decide:** because of the hub and T6, I had Billy run blank #2 first. He rests it an hour and checks both hubs and the chamfer before cutting #3. He can trim tabs while he waits. If it's out, the sheet tells him to stop and get you. If you don't want the hold, delete step 11 and "Run blank #2 first" in step 3 on the sheet.

**What's different for Billy, marked yellow on the sheet:**
- All knobs go back to 100%, because his 70/130 is in the program now.
- He touches off Z0 on every blank. They run .768 to .785, and the tabs depend on it.
- Rev A has the same O-number, so he checks that the header reads REV B.
- The whole sheet comes out with the wheels still tabbed in. He cuts and trims the tabs at the bench, on the lands only. I marked the tabs on the layout picture.

Files are in output/:
- O04127_B.nc
- O04127_setup_sheet_RevB.xlsx
