Debra,

The program, the three monthly workbooks and the memorandum to Mr. Gonzales are finished. Please get the memorandum to him today, because one tank should not wait until Friday.

**What the quarter shows**
- **Palisade Tank 1 (unleaded 85) is probably leaking.** It passed the monthly test all three months. But it lost 123 gallons in ten days in June while the pumps were locked, and the two tanks beside it held steady. I recommend he stop using it and call the state today.
- **The Fruita diesel shortage points to meters, not a leak.** It fails the test in May and June. The meter errors found on four truck lanes on June 22 account for the shortage, and it stopped once they were adjusted. A full July is needed to be sure.
- **Montrose has no extra diesel.** The console was set up after the May storm as a 15,000-gallon tank, and the tank holds 12,000. Drivers are being shown more room than there is, so this should be fixed before the next delivery.
- **For Ms. Choi, the tanks held 153,841 net gallons on June 30.** Another 74,659 gallons were loaded that evening but not yet dropped, so they are not in that figure. She needs to decide whether we owned them at quarter end.

**About the program**
- **State of the records:** All three months are open. I entered 19 corrections through the program; the source files are unchanged.
- **Additions to TR-114:** I added commands to enter, list and withdraw corrections, and one for the nightly run. The program also flags any tank that loses fuel while nothing is being sold.
- **Setup:** The operator must set two folder paths in `run_nightly.cmd`. I tested on Linux, not on the office Windows server, so the first nightly run should be watched.

**Please note**
- I worked from my understanding of the federal tank rules and did not have Colorado's. Mr. Gonzales should confirm the reporting deadlines.
- This computer's clock reads December 2026, so the load times stored in the database show that date. I dated the memorandum and corrections July 6.

Everything is in `output/`:
- `Memo_Gonzales_Q2_tanks.docx`
- `tankrec_2026-04.xlsx`
- `tankrec_2026-05.xlsx`
- `tankrec_2026-06.xlsx`
- `tankrec/` (start with `README.txt`)
