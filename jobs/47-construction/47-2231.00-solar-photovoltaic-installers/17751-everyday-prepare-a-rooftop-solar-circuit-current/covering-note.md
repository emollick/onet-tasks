Hi Debra,

The circuit current schedule for E-603 is ready. Of the 78 tagged circuits, 66 are fine as drawn and 12 need a larger conductor. Every inverter input is within its limits.

**Conductors to change, with the same number of conductors in each raceway**

| Circuits | Now | Smallest that works | Why it is short |
|---|---|---|---|
| All 11 array 4 strings (S4A-1 to S4F-1, raceways C4-1 and C4-2) | #10 copper | **#8 copper** | With 10 and 12 conductors in the raceway, #10 is good for 18.2 A and the maximum current is 19.9 A. |
| PVO-5 (combiner CB-5 to inverter 5) | 2/0 copper | **3/0 copper** | It needs 198.75 A at the terminals and 2/0 is rated 175 A. |

All the ac circuits, from the inverters to the main switchboard, carry their current as drawn.

**For Hassan**
- **Array 4 conduit:** Twelve #8 PV wires may not fit in the 1-1/2 inch conduit. The wire dimensions weren't in the package, so he should check the fill. The limits are on the Summary page.
- **Another option for array 4:** #10 also works if the strings run in three raceways (4, 4 and 3 strings), similar to arrays 1 to 3. That is his choice.
- **CB-5 lugs:** Please confirm that the combiner's output lugs accept 3/0. That data sheet wasn't in the package. The inverter end does accept it.
- **PVO-6:** This one passes with only 1.1 A to spare. The spare position in combiner CB-6 can't be used later without a larger conductor.

The module currents are the higher bifacial ratings, as Hassan's design notes on E-001 call for. As you asked, I left the breakers, fuses and disconnects alone. I did not check voltage drop.

The formulas are live. When Hassan enters a new size on the DC Circuits page, that line rechecks itself; with #8 and 3/0 entered, all 78 pass. The workbook prints on six 11x17 pages, and the Summary page answers E-4, E-5 and E-6 by number. The prepared by, checked by and date lines are blank and need filling in before it goes into the set.

Please thank Martha for the kind words about the roof.

The workbook is at `output/DC4_E-603_Circuit_Current_Schedule.xlsx`.
