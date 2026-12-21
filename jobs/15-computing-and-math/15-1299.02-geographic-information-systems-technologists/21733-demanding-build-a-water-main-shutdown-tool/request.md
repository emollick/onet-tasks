**From:** Debra Dixon, Asset Information Manager
**To:** Noah Harper, GIS Technologist
**Date:** Monday, November 16, 2026, 8:12 AM
**Subject:** Shutdown tool for Dispatch, and the valve repair list

Noah,

Two jobs on the Holland Mill system. I need both by Friday.

**1. The tool.** When a main breaks at night, Adam's people guess which valves to send the crew to. I want a Python script called `isolate.py` that they run with the point off the crew's phone:

`python isolate.py LAT LON` and, when the crew knows the main size, `--size 6`

It reads our exports and the valve log from the `inputs` folder beside it, works the shutdown the way SOP D-14 says, and gives the desk one page: which valves to close, who loses water, who to call, and whether an interconnect would get anyone back on. It has to keep working when new exports and a new log land in that folder. Adam's email covers his PC and how they'll use it.

Then run the ten old breaks in `breaks_to_run.csv` through it as if each one happened today.

**2. The repair list.** There is $26,500 left for valve repairs. Tar River's quote is in the folder. Pick the valves that take the most customer interruptions a year out of the system for that money, figured the way Emma's memo lays out. One release, one visit.

Send me:

- `isolate.py`
- `shutdown_results.xlsx`. First tab, one row per work order: valves to close, customers isolated, customers cut off, critical accounts, hydrants out, interconnect yes or no and why, and anything the desk should know. Second tab, the repair list with each valve, the work, the cost, and interruptions a year before and after. Show the bad valves you left off too.
- A memo in Word, two pages at most, to Douglas Garrett and Donald Gilbert. Tell them what to buy and why that set, what the ten breaks show, and where Dispatch should not lean on the tool. Donald signs the purchase order off this memo, so he has to be able to follow it without calling you.

Debra
