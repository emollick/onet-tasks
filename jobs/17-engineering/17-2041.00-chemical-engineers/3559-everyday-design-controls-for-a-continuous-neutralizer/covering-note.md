Nathan,

The P&ID and the control design workbook are done. You have two things to decide before they go to Gabriel.

**What Gabriel and Amanda need to know**
- **Panel:** we go over the quote on discrete inputs, needing 19 against the 16 quoted. One more card is $310, which brings AQ-2641 to $32,160. All other I/O fits.
- **Valves:** all nine come from Amanda's quote for $9,700. Her quote is good for 60 days from July 9.

| Service | Trim | Open at min / normal / max | Fails |
|---|---|---|---|
| Acid | GV-20 | 53 / 72 / 75% | Closed |
| Main KOH | GV-30 | 57 / 76 / 79% | Closed |
| City water | LF-030 | 53 / 71 / 73% | Closed |
| Product | GV-75 | 52 / 72 / 75% | Closed |
| Cooling water | GV-300, carbon steel body | 41 / 72 / 80% | Open |

- **Gain and reset from the June step tests:** pH is 1.5 and 34 min, strength is 6.0 and 28 min, and temperature is 5.5 and 7.2 min.

**The main risk is KOH strength**
- The pH 10 to 11 window is only about 0.16% of the KOH flow. Our last eight loads ran from 44.7 to 45.6%, and the pilot used a single drum lot, so it never saw that swing.
- In my simulation, a 0.5% ratio error puts pH out of the window for about half an hour. The trim pump can correct it, but not quickly.
- The lab needs to test T-102 after every delivery, and the operator needs to enter the result before running.
- Changing rate also upsets pH unless the panel makes up KOH that lags the acid. That math is in the workbook.
- These results are from simulation, not plant data, so check them at startup.

**Questions for you**
1. Should the unit trip when pH stays outside 10.0 to 11.0 for 3 minutes? I assumed yes, because T-210 is the only place the product can go. If T-210 can absorb short excursions, make it an alarm only.
2. Can you confirm three equipment details that DB-201 doesn't give?
   - **P-203 suction and eductor heights:** I assumed both are covered at the 20 in. low-level trip.
   - **P-204 relief valve:** I assumed it has none built in and drew one.

I added some items that are not on PFD-201: a small pH sample loop, the P-204 relief valve, a backflow preventer, a strainer, and check and block valves. Piping still has to add the remaining manual valves and drains. PID-201 is my suggested drawing number, and the drawn, checked and approved boxes are blank.

Files are in output/:
- PID-201_RevA_Unit200.pdf
- Unit200_control_design_RevA.xlsx
