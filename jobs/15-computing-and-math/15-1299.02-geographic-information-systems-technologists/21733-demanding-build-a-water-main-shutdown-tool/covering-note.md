Debra,

The shutdown tool, the results workbook and the memo to Douglas and Donald are done.

**Repair list:** Buy eight valves for $26,450, which leaves $50. That takes expected interruptions from about 142 a year to 113, a drop of 28.7. No other set that fits the money does better by Emma's method.

**Ten breaks:** Run as if today, they put 1,354 customers out in total. With the eight valves fixed it would be 409. An interconnect helps in one of them, Sorrell Rd, where opening GV-0675 puts all 228 cut-off customers back on.

**The tool:** `isolate.py` goes in `C:\shutdown` with the `inputs` folder under it. It runs on Python 3.11 and gives a plain-words message when a file is missing, damaged or locked. I could not test it on Adam's Windows PC, so have him run one point before he relies on it. I added `--bad GV-0123` for the SOP's "rerun with the suspect valve marked bad" step.

**Before the memo goes out:**
1. **Is GV-0348 worth buying with the Summit tank due back February 26?** It accounts for 10.7 of the 28.7, but only while the tank is down. After that the package is worth 18.0 a year. Swapping it for three smaller valves would give 18.8. I recommended keeping it because it protects the High zone and the nursing home until then. The memo gives Donald both choices.
2. **What pressure range is acceptable?** The SOP gives no numbers, so I used 30 to 80 psi. The Sorrell Rd answer is 72 to 78 psi, so a lower top limit would turn it into a no. The memo asks Douglas to confirm.

**Calls I made on the data:**
- Fifteen valves logged "OK" stopped well short of their full turns. I counted them as not holding, and five of them are on the buy list.
- The map shows GV-0678 open, but the log says it is seized shut. I went with the log. The map needs correcting.
- The map has 6 ft gaps between main ends on Otter Slide Rd and Bright Leaf Dr. They barely change the numbers, but someone should check them.

I dated the memo November 20 and added a third workbook tab showing how the figures were worked.

Noah

Files are in /work/output:
- isolate.py
- shutdown_results.xlsx
- valve_repair_memo.docx
