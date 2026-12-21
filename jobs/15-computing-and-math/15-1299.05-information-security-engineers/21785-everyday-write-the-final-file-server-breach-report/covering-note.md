Raul,

The final report for INC-2026-014 is done: 11 pages on SEC-F-07, with every section filled in and the guidance text and severity scale removed.

**Main results**
- **Severity:** SEV-2. Access to customer data is confirmed, but none of the SEV-1 marks is met.
- **Files taken:** 86 different files from five carriers.

| Carrier | Files | Taken (Central) |
|---|---|---|
| Blackjack | 18 | June 14 |
| Cimarron | 17 | June 14 |
| Flint Hills | 20 | June 14 and 15 |
| Glass Mountain | 16 | June 15 |
| Nowata | 15 | June 17 |

- **Carriers with nothing taken:** Osage Plains, Redbud, Salt Fork and Washita River.
- **Drivers:** 235 different people had their license number taken. Another 8 were listed without one.
- **Data condition:** The files were not encrypted. Nothing was changed or deleted.

**For Janice**
- **June 15 session:** It shows as June 16 in the server log, which is in UTC. The letters should say June 15.
- **The 8 drivers with no license number:** More than name and phone was in the files. The rosters also have fields for driver number, license class and medical card expiration date.

**Please check before it goes to the auditor**
1. **Old password:** Frank's log says xfer_ops was unlocked "with no password set". The server log shows the password being unlocked, but no step that deletes it. It can't be used while the server is key-only, but Frank should confirm it is gone.
2. **Missing evidence:** Several findings rest only on Frank's work log, including the Graylog search, the host check and the file comparison. The auditor can't recheck them until the output is saved. Graylog starts dropping the November 2025 entries this November.
3. **File comparison:** Frank's June 22 check covers 49 of the 86 files. The other 37 had already been purged, so for those "nothing changed" rests on the server log.
4. **72-hour notice:** I did not have the carrier contracts, so the report cites Frank's log for this.
5. **Independence:** The report notes that Frank both led the investigation and made the original configuration change.

The ten agreed actions are listed as they stand. I added four, marked as proposed. Two cover items 1 and 2. The others add a password strength check and have someone other than the approver review the old exceptions. Their owners and dates are my suggestions, and nobody has agreed to them yet.

I dated the report June 26 and marked it Final. Change the date if you issue it on another day.

Ngozi

The report is at `output/INC-2026-014_Final_Report.docx`.
