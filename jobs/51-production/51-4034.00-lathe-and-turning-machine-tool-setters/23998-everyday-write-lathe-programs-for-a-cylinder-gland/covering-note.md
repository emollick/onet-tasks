Hi Kathleen,

The LC-2207 programs and Gabriel's setup sheet are ready. The setup sheet is on Form L-3 with a tab for each op, and each tab prints on one page.

I backplotted both programs on the computer against the print and the tool sizes on the turret list. Every size came out inside the print limits, with no rapids into the part. The turning tools stay at least .250 off the jaws. The programs have not been on the machine yet, so the sheet has Gabriel run the graphics first and then prove them on the spare blank.

**Please check before Thursday:**
1. **Are the soft jaws for op 20 bored?** They need to be 3.997 dia x 1.150 deep. These programs don't bore them, and I assumed they will be ready.
2. **Do we have GO and NO-GO ring gauges for 4 1/4-12 UN-2A?** The program stops after the thread so he can gauge the part while it is still in the chuck.

**What Gabriel should expect:**
- **The first thread will probably gauge tight.** I used the thread height on the route. The insert in the turret has a finer point than a true 12 pitch form, so it will likely need to go a little deeper. The sheet tells him how much to offset, how to rerun the thread, and when to stop.
- **The 63 finish on the pilot and faces is borderline.** I kept the route's .006 feed for the finish tool, but on paper it works out slightly rougher than 63. If it reads over, the sheet has him turn the feed override down to 80% for that tool. Vincent may want to change the route if that happens.
- **Groove widths depend on the insert.** The programs count on both grooving inserts being .125 wide, so he should mic them before he starts.

**My choices:** I programmed the middle of each tolerance, per Igor's notes. Roughing cuts are .085 per side instead of the route's .100 maximum, so the first pass doesn't rub on the bar skin. I left cycle time and operator blank for Gabriel to fill in at the machine.

Files are in output/:
- O22071.NC (op 10, pressure end)
- O22072.NC (op 20, wiper end)
- LC-2207_Setup_Sheet_L-3.xlsx
