Floyd,

The change file, backout file and test sheet for WO-26-0187 are ready for Silvia. I had no CME to load them on. I checked both files with a script that replays the commands against the 02/11 config. The finished stations, keys and groups match the feature request, only the 22 phones on the order are reset, and the backout returns every entry to baseline. That script does not prove the switch's own parser will accept every line.

**Before Saturday**
- **Old sets:** The old sets for Care 4, Care 5 and Mei Bryant (phones 14, 15 and 19) must be unplugged before the paste. Silvia should keep them on hand in case she backs out. The sheet checks this first.
- **Time:** The sheet has 56 lines for a three-hour window. A second person in Dispatch will help with the paging and park tests. I set the go or back-out decision at 15:30, so change that if you want a different time.

**Silvia must not skip**
- **Log-ins:** Unanswered test calls will log Care phones out under the two-miss rule. The last section checks that everyone is logged back in. Any phone left out gets no group calls Monday.
- **Night service:** The load falls inside night service. The sheet switches to day for the group tests, then back to night. The schedule returns it to day at 05:30 Monday.

**Good to know**
- **Care Leads lines:** VS-04 2.4 applies to Bryant and Howell too, so 4219 and 4234 now take one call at a time.
- **Labels left alone:** The speed dials on Sales 1-3 still read "Order Desk", and Credit's still reads "Cust Svc". They aren't on the order, and both still reach Customer Care.
- **Backout:** The one thing it can't restore is the date stamp on the `create cnf-files` line, which the switch writes itself.
- **Prepared date:** I used 02/12/2026, the day the order opened.
- **Toll test numbers:** The calling class tests dial the public time-signal lines in Kauai and Colorado. I gave those numbers from memory, so try both before Saturday.

**Question for you**
- Should 4711-4713 be reserved for Care and Dispatch? As requested, they join the general pool. The Park softkey on any phone can use them, and a Care call can land in 4701-4704, which no longer have keys on Care phones. The screen shows the slot, so the call can still be picked up. Reserving them means extra lines in both files, so tell me before the load if you want it.

Files are in output/:
- WO-26-0187_change.txt
- WO-26-0187_backout.txt
- WO-26-0187_test.xlsx
