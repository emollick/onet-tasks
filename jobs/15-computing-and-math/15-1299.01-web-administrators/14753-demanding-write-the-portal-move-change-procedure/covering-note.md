Harold, Theresa, Frances,

The change procedure, the run sheet and the customer notice for CHG0048213 are ready for the Board.

**The plan:** Bookings close at 01:18 on Sunday 26 April and open on Northgate at 02:09. That is 51 minutes against the limit of 60. The go / no-go call is at 02:03, and the decision must be made by 02:11. Back-out takes 28 minutes and is possible only until bookings open. 01:18 was the only start I found that clears the Prairie Harvest and Cimarron Valley batches and the 02:15 rate load, even if we back out. There are three minutes in hand.

**The Board is asked to agree six departures from the change request (section 2):**
1. The API address stays in Salina for now, and the edge servers pass its traffic to Northgate. Seven of the 34 API customers, Prairie Harvest among them, cannot reach Northgate directly.
2. edge01 and edge02 therefore stay on, and the Facilities collection on 27 April is postponed.
3. Four redirects change from 301 to 308, so that forms on customers' own sites keep working.
4. The rate load (J01) and the claim sweep (J05) are re-pointed beforehand. Changing portal-db alone would not have moved them.
5. There is no return to Salina once bookings open.
6. Three further settings are added. Without one of them, Northgate would start refusing API requests on Monday morning.

**A fault the rehearsal did not show:** Only the pickup numbering was corrected. The other number sequences had also restarted, including PRO numbers, so we would have issued duplicate freight bill numbers. The procedure sets all eight.

**Urgent once the Board approves:**
- **Friday 17 April, noon:** the written request to Mainframe Services for J01, and the postponement of the Facilities collection.
- **Monday 20 April, 14:00:** the redirect test, before Diane sends the notice at 16:00. If it fails, she should first take out the words about tracking boxes.
- **Friday 24 April, noon:** all rehearsal-space test results on the change record. If any is missing or failed, the change does not go ahead that weekend.

**Please check:**
- **New commands:** a few were not run on 11 April, mainly those for the number sequences and the older-system test. They are in the tests above.
- **Owners and due dates:** I assigned these by role and have not confirmed them with anyone.
- **Phone number in the notice:** it gives Diane's number, 785-555-0135, for questions. She should confirm she is content with that.
- **Backup:** I found no mention of one for pgnew01, so Sophia is asked to confirm it.
- **Author:** this line on the front page is left for Theresa.

Files are in output/:
- CHG0048213_change_procedure.docx
- CHG0048213_run_sheet.xlsx
- CHG0048213_customer_notice.docx
