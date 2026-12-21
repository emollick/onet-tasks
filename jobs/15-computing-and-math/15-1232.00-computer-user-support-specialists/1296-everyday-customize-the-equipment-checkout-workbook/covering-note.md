Teresa,

DH_Loaner_Pool.xlsx is ready. It is built from the Gridwell file with all of Tunde's list done, no macros, the as-of date set to March 16, and the slip on L26-0188.

I had no copy of Excel here, so I checked the calculations and print layout in LibreOffice. Before you share it, please open it in desktop Excel, type a tag that is already on loan (DH-20135) into the first empty log row to see it refused, and print the slip.

**Counts as of March 16, to check against Tunde's**

| Devices | Available | On loan | Needs wipe | In repair |
|---|---|---|---|---|
| 128 | 67 | 52 | 4 | 5 |

- **Overdue:** 13 of the 52 on loan are overdue: 3 at Reminder, 6 at Manager notice and 4 at Report to Security.
- **Loans:** All 230 are in, L26-0001 to L26-0230. I recalculated every due date, status and stage separately from the source files, and they matched.
- **Left out:** 11 devices marked Disposed. None of them appear in this year's loans.
- **Cleaned up:** 16 asset tags are now in DH-20417 style.

**For Tunde on Friday**
- Enter returns and wipes before new loans. DH-20400, DH-20560, DH-20755 and DH-20835 are waiting for a wipe, and the log refuses them until a wiped date is in.
- Excel does not check pasted entries. I added a "Check this row" column to the log that flags bad ones, and it is empty for all 230 loans now. Paste values only, with techs' full names.

**Good to know**
- **Going live:** Clear the as-of date on Settings (cell C10). Until you do, Dashboard shows "fixed on Settings" beside the date.
- **Loan days:** Changing them on Settings also moves the due dates of loans already out.
- **Retiring a device:** Tunde's list has no "retired" state, so techs clear the device's row on Inventory. Its old loans stay in the log but show "Not in Inventory" and lose their due dates.
- **Loan numbers:** I also made the log refuse a number that has already been used, because the slip looks loans up by number.

**Question for you**
- Should the note on L26-0112 stay? It reads "Borrower out sick, picked up by manager", next to an employee ID. I loaded all notes as written, but HR may not want that one in a shared file.

Jessica
