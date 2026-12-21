Christine,

The test set and the one-page note for February 3 are done. The test set uses all 12 slots, and I checked it against the limits in the BillRig guide. I calculated the expected bills twice by separate methods, and the two agree. Nothing has been run on the rig or through its loader.

**Act on these before Tuesday**
- **Jeremy's design note has faults that will fail the first bills.** It counts days from elapsed seconds, so cycle 2 (March 2 to 27) comes out at 24 days instead of 25. Each Customer Charge would be $18.00 instead of $22.50, or $954 across the 212 bills. On-Peak hours also shift by an hour after the March 8 clock change. The note lists the rest. It is better to fix these before 5:30 Tuesday than to spend the night confirming them.
- **There is no booked night to re-test a fix before production on February 20.** The next open night is March 10, and I suggest asking Clyde to hold it now.
- **Grace should check one format with Clyde.** The template and guide don't say how to fill in the Night column on the Events sheet. I used 1 and 2.

**How the nights are split**
- **Night 1** uses the real dates of cycles 2, 5 and 9, plus one bill for each hold code.
- **Night 2** is mostly what first matters from June. Three hold checks that apply from the first bills are also there, because Night 1 had no room. The note says what each one risks.

**What I assumed**
- Pamela's January 12 answers replace version 1.3: 48 missing readings, 2 kWh, no event price on filled readings, and 4:00 p.m. exactly is on time.
- Independence Day is Friday, July 3, the observed day in the rate schedule. Appendix B has July 4.
- A Peak Event with late notice does not use up one of the ten for the year. Pamela needs to confirm this before Thursday's load. If she disagrees, only N2-04 changes, and the replacement figures are at the top of the "If it fails" sheet.

I added three sheets that the loader ignores. "If it fails" is for Grace: for each slot it gives the figures each likely fault would produce and what they point to. "Workings" and "Coverage" show the basis for the expected bills.

Files are in output/:
- CR-4417_Test_Set.xlsx
- CR-4417_Test_Note.docx
