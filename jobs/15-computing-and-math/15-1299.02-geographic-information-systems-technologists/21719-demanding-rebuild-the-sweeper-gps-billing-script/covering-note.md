Barbara,

The corrected November quantity is **225.623 curb miles, $14,078.88**. We billed 213.840 miles, $13,343.62, so we were $735.26 short. The new script, the November rerun, the curb-by-curb list and your two-page memo are done.

**What went wrong with the old number**
- It billed 78 curb faces that don't meet the contract. It also used street centerline lengths instead of the Exhibit B curb lengths.
- It missed two whole nights we swept: the Veterans Day make-up (Thursday 11/12) and Monday 11/30.

**Before Thursday**
- **Burke's five "not swept" curbs:** He is right on three. One was swept after his inspector left. One was swept that morning, before a windy afternoon.
- **Two curbs she passed can't be billed:** They are inspections 141 and 144. Tell him before he finds them.
- **The November 19 B1 sweep is not in the number:** It is worth up to 10.780 miles, $672.67, and Burke has to rule on it. Our written evidence is due to him by **Saturday, December 19**, so hand it over at the meeting.
- **Your November 20 email said that route was run:** The tracker shows two courts weren't driven and one side of Dusty Trail St was run too fast. Correct that with him.
- **October came off the same script:** Corrections to that invoice close **January 1**. Someone needs to pull the October tracker export so it can be rerun.

**Judgment calls**
- I left out unit 14's median work from 11/16 to 11/23, because its left broom switch was stuck.
- I left out the Serafina curbs swept before 10 PM on 11/9, because I found no written approval.
- I counted nine median faces swept by unit 07, which has one switch for both brooms. Without them the total is $13,854.98.

**For Sara**
- The command, folder and setup are the same, and the last line is still the total to check. I ran it on Python 3.11, and on November's data re-dated to December as a stand-in. I haven't tried it on the dispatch PC or in the billing import.
- It now also writes the curb-by-curb list each month.
- Written changes to work hours and known tracker faults go in two short lists at the top of the script. It prints CHECK or NOTE lines when something needs a look.
- The new November log has the same file name as the one we billed from. Save the old one under another name first.

Files are in /work/output:
- sweepcalc.py
- sweeplog_2026-11.csv
- sweep_detail_2026-11.csv
- CRGID_November_memo.docx
