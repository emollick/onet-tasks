# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-2291\_control\_tests\_2026Q1.xlsx

[Open the file](output/SEC-2291_control_tests_2026Q1.xlsx) · Excel workbook, 59 KB

**Sheet: Start here**

| Control testing and risk assessment, first quarter 2026 |   |   |   |
|---|---|---|---|
| Ticket SEC-2291. Period tested: January 1 to March 27, 2026. Every run, batch, payment and bank change was tested, not a sample. |   |   |   |
| Keep this file off the ticket for now: the Tandem support desk and staff named in it are watchers. It also holds payee phone numbers. |   |   |   |
| Headline figures | Figure | What it means | Where to look |
| Payments sent to the wrong account | 12 | In 5 of the last 6 weekly runs. 11 payees; one was hit twice. | Diverted payments |
| Amount diverted | 43310.7 | Includes \$3,275.00 the intruder added to two payments. | Diverted payments |
| Returned by a bank so far | 2798.29 | One payment. Nothing else has come back in the records I have. | Diverted payments |
| Still missing | 40512.4 | Ask the bank to try to recover it. | Diverted payments |
| Owed to the 11 payees | 40035.7 | What they should have been paid. Check that none has been made good outside SettleDesk. | Payees to call |
| Paid to accounts not yet confirmed | 49233.7 | 5 payees whose new accounts were not properly checked. No sign of loss, but call them before Thursday. | Payees to call |
| Controls operating | 2 | C-04 and C-06. | Control tests |
| Controls not operating | 10 | The other ten. | Control tests |
| Risks rated High | 6 | None was High in 2025. | Risk register |
| Cost of the fixes recommended | 7480 | Against \$12,000. The balance is best held for incident help. | Fix plan |
| Selam's hours to April 30 | 45 | Against 45. There is nothing spare. | Fix plan |
| Tab |   | What is in it |   |
| Control tests |   | What was tested for each of the 12 controls, how many items, what was found, conclusion |   |
| Exceptions |   | Every exception, one line each, with batch, payee or ticket number. Filter on the control |   |
| Diverted payments |   | The 12 stolen payments, with trace numbers for the bank |   |
| Payees to call |   | Who to phone, on which number, and why |   |
| How it was done |   | The intruder's sessions and what happened in each |   |
| Risk register |   | 2025 and 2026 scores. The scores calculate from the Control tests tab |   |
| Bank form |   | A draft answer for each of the 13 statements, to copy across |   |
| Fix plan |   | Fixes in order, what they cost, what is left out and what we live with |   |
| Shared sign-in use |   | All 98 approvals made with settle.sup |   |
| Method and limits |   | How each test was done, what I could not see, questions still open, and things that looked wrong but are not |   |

**Sheet: Control tests**

| Control tests |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Conclusions use the four answers defined in the bank's form. "Exceptions" counts lines on the Exceptions tab. |   |   |   |   |   |   |   |
| No. | Control | What I tested | How many items | Exceptions | Conclusion | What I found | Why this conclusion |
| C-01 | Payee bank changes | Each recorded change against its ticket: caller, number called, time of call, payee, new account. NOC changes against the bank's list. Then the account on every payment against the account it should have had. | 102 recorded changes (77 with a ticket, 7 NOC, 18 with neither) and 6,389 payments | 35 | Not operating | 84 changes were made by our staff; 70 were done properly and 14 were not: 6 called after saving, 3 called by the person who entered the change, 4 called on a number we did not already have, 1 citing an NOC the bank does not list.<br>The other 18 were an intruder changing accounts and changing them … | It did not stop 12 payments going to the wrong accounts. IMPORT lets anyone with payee rights skip the ticket. |
| C-02 | Two people on every batch | Who prepared each batch, who approved it, and at which desk. The shared sign-in was traced to a person by desk computer. | 552 batches, 561 approvals | 30 | Not operating | 30 batches, \$909,378.13, were approved by the person who prepared them, using the shared settle.sup sign-in: Tyrone Rivera 23, Graciela Garcia 7. None of the 30 contains a diverted payment. | SettleDesk blocks this for a named user, but the shared sign-in gets around it in normal use. |
| C-03 | Changes after approval | Every change to an approved batch, and whether the approval dropped off before the file was built. | 28 changes in 22 batches | 19 | Not operating | 9 changes made on screen all dropped the approval and were approved again. 19 loaded by IMPORT, in 13 batches, did not. 17 were Joshua Rice's late loads (net \$2,194.73). 2 were the intruder raising payments by \$1,850.00 and \$1,425.00. | IMPORT bypasses the control every time, and it let unapproved amounts be paid. |
| C-04 | File agrees with register | Count and dollars, by batch, for each file against the register; file control totals; bank totals. | 13 files, 598 batches (552 paid and 46 in the rejected file), 6,389 payments, \$17,730,339.18 | 0 | Operating | No differences. The bank's accepted totals agree too.<br>This control compares counts and dollars only. It does not look at account numbers, so it could not have caught the thefts. | It did what it is meant to do for every file. |
| C-05 | File not altered on the way out | Fingerprint (SHA-256) of each sent file recalculated and compared with the one SettleDesk made and the one in the send log. | 13 files | 1 | Not operating | 12 match. The January 29 file differed and was sent anyway. Selam Gray had changed one account in it by hand on Earl West's instruction (HD-41083). The payee had asked and was called back, and no money was lost. | The send program notes a difference but does not stop. Three people can write to the outgoing folder. |
| C-06 | Bank acknowledgement | Time each file was agreed, and follow-up of rejected files. | 13 acknowledgements (12 accepted, 1 rejected) | 0 | Operating | All 12 accepted files were agreed by 10:00 AM the next business day. The file rejected on February 12 was picked up within 4 minutes and its replacement accepted that day. The two files are identical payment for payment, and only one was accepted. | Done on time for every file. |
| C-07 | Remote access | Every remote session: multi-factor (MFA) result, address it came from, matching ticket. | 167 sessions, 9 remote accounts | 12 | Not operating | 155 staff sessions used MFA. All 12 on the Tandem sign-in did not; it has been exempt since May 13, 2024. 6 of those 12 have no ticket and came from addresses that are not Tandem's. The intruder used them. | The exemption is the door the intruder used. |
| C-08 | User accounts | Each account against a named person; leavers against disable date; who used the shared sign-in and where. | 10 SettleDesk accounts, 9 remote accounts, 1 leaver | 2 | Not operating | Two shared accounts: settle.sup (98 approvals by two people) and Tandem's remote sign-in. The one leaver, the agency temp, was disabled on time (last day Friday January 30, disabled Monday 8:40 AM). | Sharing is normal practice for batch release, and it is how C-02 is bypassed. |
| C-09 | Database access | Account on every payment traced back through recorded changes; final amount of every recorded line edit against the register; database settings. | 6,389 payments, 1,060 line edits, database access settings | 3 | Not operating | 3 payments went to accounts with no recorded change. The database accepts any computer on our network, or connected remotely, as the SettleDesk program without a password, and it keeps no record of connections. All 1,060 recorded edits agree with the register. | Data was changed outside SettleDesk and left no record. |
| C-10 | Backup and recovery | Nightly backup log, backup program and its version, restore test results. | 41 nights in the log (Feb 14 to Mar 26), 1 restore test | 2 | Not operating | The last good backup is Saturday, February 21. For 33 nights since, the same old file was copied and reported as SUCCESS. The March 20 restore test was passed although the data stopped at February 19. | If the server failed today we would lose five runs and more than five weeks of work, not 24 hours. |
| C-11 | Vulnerability management | Scan sign-in for each server each month; days from finding to fix for critical and high items. | 9 scans, 4 critical or high findings | 4 | Not operating | 7 of 9 scans signed in. February and March failed on SD-APP01, the main server. Of 4 findings: one was fixed in 17 days (rsync), one was fixed 11 days late (PostgreSQL), one is still open at 74 days (Tomcat), and one is a false alarm (OpenSSH, already patched by Red Hat). | The most important server went unscanned for two months with a critical item open. |
| C-12 | Audit trail | Retention setting, deletion log, clock status on each server. | 1 setting, 3 server clocks | 1 | Not operating | Records are deleted after 90 days, not 12 months. All three clocks are synchronized. | The retention half of the control is not being done. |

**Sheet: Exceptions**

| Exceptions |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One line per exception. Times are Charlotte time. Filter on column B for one control, or search for a batch, payee or ticket. |   |   |   |   |   |   |   |   |   |
| Account numbers are cut to the last four digits. A red control number marks the intruder's actions. |   |   |   |   |   |   |   |   |   |
| Ref | Control | Date and time | Batch, payee or item | Payee | Ticket | Amount | What happened | Evidence | What to do |
| E-001 | C-01 | 2026-01-13 10:41 | P20070 | Hornet Flatbed LLC | HD-41036 |   | Callback came after the change was saved. Saved 10:41 AM, call finished 11:09 AM the same day. No payment went out in between. | Audit event 7710910; ticket | None for this payee. Remind staff: call first, then save. |
| E-002 | C-01 | 2026-01-28 10:13 | P21131 | Mockingbird Logistics LLC | HD-41071 |   | Callback came after the change was saved. Saved 10:13 AM, call finished 11:00 AM the same day. No payment went out in between. | Audit event 7711800; ticket | None for this payee. Remind staff: call first, then save. |
| E-003 | C-01 | 2026-02-10 12:15 | P20624 | Big Oak Cartage LLC | HD-41127 |   | Callback came after the change was saved. Saved 12:15 PM, call finished 1:51 PM the same day. No payment went out in between. | Audit event 7712648; ticket | None for this payee. Remind staff: call first, then save. |
| E-004 | C-01 | 2026-02-24 11:34 | P20424 | Sweetgum Reefer LLC | HD-41157 |   | Callback came after the change was saved. Saved 11:34 AM, call finished 2:09 PM the same day. No payment went out in between. | Audit event 7713546; ticket | None for this payee. Remind staff: call first, then save. |
| E-005 | C-01 | 2026-03-11 12:18 | P20464 | Iron Mule Motor Svc LLC | HD-41207 |   | Callback came after the change was saved. Saved 12:18 PM, call finished 12:53 PM the same day. No payment went out in between. | Audit event 7714479; ticket | None for this payee. Remind staff: call first, then save. |
| E-006 | C-01 | 2026-03-17 10:37 | P21092 | Long Haul Express LLC | HD-41226 |   | Callback came after the change was saved. Saved 10:37 AM, call finished 12:41 PM the same day. No payment went out in between. | Audit event 7714939; ticket | None for this payee. Remind staff: call first, then save. |
| E-007 | C-01 | 2026-01-15 10:45 | P20487 | Tidewater Reefer LLC | HD-41042 |   | Luz Thompson entered the change and also made the callback. The call was made before saving, to the number on file. | Audit event 7711127; ticket | A second person to repeat the call. |
| E-008 | C-01 | 2026-02-05 13:10 | P20192 | Hornet Haulers LLC | HD-41117 |   | Luz Thompson entered the change and also made the callback. The call was made before saving, to the number on file. | Audit event 7712560; ticket | A second person to repeat the call. |
| E-009 | C-01 | 2026-03-24 08:37 | P20179 | Osprey Trans LLC | HD-41256 |   | Graciela Garcia entered the change and also made the callback. The call was made before saving, to the number on file. | Audit event 7715353; ticket | A second person to repeat the call. |
| E-010 | C-01 | 2026-01-21 08:09 | P21056 | Midnight Flatbed LLC | HD-41056 | 15357.2 | Callback went to 803-555-7783. The number we already had was 803-555-5223. Amount is what we have paid to the new account since (10 payments). | Audit event 7711360; payee list; phone-change events | Call 803-555-5223 before the April 2 run. Hold payment until confirmed. |
| E-011 | C-01 | 2026-02-17 08:59 | P20289 | Persimmon Trucking LLC | HD-41137 | 11268.1 | Callback went to 336-555-7066. The number we already had was 336-555-2774. Amount is what we have paid to the new account since (6 payments). | Audit event 7713069; payee list; phone-change events | Call 336-555-2774 before the April 2 run. Hold payment until confirmed. |
| E-012 | C-01 | 2026-03-10 13:47 | P20186 | Thunder Reefer LLC | HD-41204 | 4110.38 | Callback went to 803-555-1597. The number we already had was 803-555-5580. Amount is what we have paid to the new account since (3 payments). | Audit event 7714464; payee list; phone-change events | Call 803-555-5580 before the April 2 run. Hold payment until confirmed. |
| E-013 | C-01 | 2026-03-03 10:52 | P20985 | Cedar Haulers LLC | HD-41175 | 9470.02 | Callback went to 980-555-0589. The number we already had was 803-555-1889. The number called came in with the same request and was put on file at 10:14 AM, minutes before the call at 10:26 AM. Amount is what we have paid to the new account since (4 payments). | Audit event 7714001; payee list; phone-change events | Call 803-555-1889 before the April 2 run. Hold payment until confirmed. |
| E-014 | C-01 | 2026-03-19 11:01 | P20357 | Big Oak Transport LLC | None (reference field: NOC 053198460000154) | 9027.97 | No ticket and no callback. The entry cites a bank Notification of Change, but this payee is not on the bank's list for the period. The trace number is that of our own March 12 payment to this payee. Amount is what we have paid to the new account since (2 payments). | Audit event 7715172; bank report, Notifications of change | Call 828-555-6406 before the April 2 run; ask the bank whether an NOC exists. Not to be checked by the person who entered it. |
| E-015 | C-01 | 2026-02-19 15:40 | P20237 | Split Rail Flatbed LLC | None | 3558.3 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 3150. No ticket, no callback, loaded by IMPORT. | Audit event 7713482; from 10.20.9.14 | See Diverted payments tab. |
| E-016 | C-01 | 2026-02-19 15:43 | P20138 | Copperhead Motor Svc LLC | None | 3386.7 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 3150. No ticket, no callback, loaded by IMPORT. | Audit event 7713483; from 10.20.9.14 | See Diverted payments tab. |
| E-017 | C-01 | 2026-02-19 17:32 | P20237 | Split Rail Flatbed LLC | None |   | Intruder put the original account (ending 4492) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7713491; from 10.20.9.14 | See Diverted payments tab. |
| E-018 | C-01 | 2026-02-19 17:36 | P20138 | Copperhead Motor Svc LLC | None |   | Intruder put the original account (ending 1518) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7713492; from 10.20.9.14 | See Diverted payments tab. |
| E-019 | C-01 | 2026-03-05 15:38 | P21002 | Old Mill Logistics LLC | None | 2069.33 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 3150. No ticket, no callback, loaded by IMPORT. | Audit event 7714401; from 10.20.9.22 | See Diverted payments tab. |
| E-020 | C-01 | 2026-03-05 15:40 | P20865 | Magnolia Freight LLC | None | 7050.94 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 3150. No ticket, no callback, loaded by IMPORT. | Audit event 7714402; from 10.20.9.22 | See Diverted payments tab. |
| E-021 | C-01 | 2026-03-05 17:31 | P21002 | Old Mill Logistics LLC | None |   | Intruder put the original account (ending 3835) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7714413; from 10.20.9.22 | See Diverted payments tab. |
| E-022 | C-01 | 2026-03-05 17:35 | P20865 | Magnolia Freight LLC | None |   | Intruder put the original account (ending 4153) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7714414; from 10.20.9.22 | See Diverted payments tab. |
| E-023 | C-01 | 2026-03-12 15:37 | P21065 | Long Haul Flatbed LLC | None | 2798.29 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 4466. No ticket, no callback, loaded by IMPORT. | Audit event 7714879; from 10.20.9.14 | See Diverted payments tab. |
| E-024 | C-01 | 2026-03-12 17:31 | P21065 | Long Haul Flatbed LLC | None |   | Intruder put the original account (ending 9958) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7714887; from 10.20.9.14 | See Diverted payments tab. |
| E-025 | C-01 | 2026-03-19 15:40 | P21002 | Old Mill Logistics LLC | None | 2751.72 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 0428. No ticket, no callback, loaded by IMPORT. | Audit event 7715303; from 10.20.9.31 | See Diverted payments tab. |
| E-026 | C-01 | 2026-03-19 15:43 | P20926 | Eastbound Logistics LLC | None | 4584.41 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 0428. No ticket, no callback, loaded by IMPORT. | Audit event 7715304; from 10.20.9.31 | See Diverted payments tab. |
| E-027 | C-01 | 2026-03-19 17:35 | P21002 | Old Mill Logistics LLC | None |   | Intruder put the original account (ending 3835) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7715313; from 10.20.9.31 | See Diverted payments tab. |
| E-028 | C-01 | 2026-03-19 17:37 | P20926 | Eastbound Logistics LLC | None |   | Intruder put the original account (ending 7795) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7715315; from 10.20.9.31 | See Diverted payments tab. |
| E-029 | C-01 | 2026-03-26 15:39 | P20480 | Jake Brake Roadways LLC | None | 2290.42 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 0428. No ticket, no callback, loaded by IMPORT. | Audit event 7715777; from 10.20.9.22 | See Diverted payments tab. |
| E-030 | C-01 | 2026-03-26 15:41 | P20747 | Kudzu Cartage LLC | None | 3296.02 | Intruder, using Luz Thompson's sign-in over the vendor's remote connection, changed the account to one ending 0428. No ticket, no callback, loaded by IMPORT. | Audit event 7715779; from 10.20.9.22 | See Diverted payments tab. |
| E-031 | C-01 | 2026-03-26 17:32 | P20480 | Jake Brake Roadways LLC | None |   | Intruder put the original account (ending 8291) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7715783; from 10.20.9.22 | See Diverted payments tab. |
| E-032 | C-01 | 2026-03-26 17:36 | P20747 | Kudzu Cartage LLC | None |   | Intruder put the original account (ending 0892) back after the file had gone. No ticket, no callback, loaded by IMPORT. | Audit event 7715785; from 10.20.9.22 | See Diverted payments tab. |
| E-033 | C-01 | 2026-03-05 | P20816 | Stone Creek Lines LLC | None | 3501.17 | Payment went to an account ending 3150. The audit log has no change for this payee, so there was no ticket or callback. | ACH trace 053198460000382; no audit event | See Diverted payments tab. |
| E-034 | C-01 | 2026-03-19 | P20821 | Azalea Trans LLC | None | 4426.13 | Payment went to an account ending 0428. The audit log has no change for this payee, so there was no ticket or callback. | ACH trace 053198460000385; no audit event | See Diverted payments tab. |
| E-035 | C-01 | 2026-03-26 | P20967 | Long Haul Trucking LLC | None | 3597.26 | Payment went to an account ending 0428. The audit log has no change for this payee, so there was no ticket or callback. | ACH trace 053198460000449; no audit event | See Diverted payments tab. |
| E-036 | C-02 | 2026-01-08 13:35 | B26-0108-C129 |   |   | 25807.2 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-037 | C-02 | 2026-01-08 13:58 | B26-0108-C146 |   |   | 15808.4 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-038 | C-02 | 2026-01-15 13:03 | B26-0115-C114 |   |   | 44346.3 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-039 | C-02 | 2026-01-15 14:33 | B26-0115-C118 |   |   | 39881.7 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-040 | C-02 | 2026-01-15 13:07 | B26-0115-C124 |   |   | 25960.5 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-041 | C-02 | 2026-01-15 13:36 | B26-0115-C128 |   |   | 16545.2 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-042 | C-02 | 2026-01-22 12:31 | B26-0122-C110 |   |   | 27981.8 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-043 | C-02 | 2026-01-22 14:03 | B26-0122-C114 |   |   | 42104.5 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-044 | C-02 | 2026-01-22 12:19 | B26-0122-C146 |   |   | 18746.2 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-045 | C-02 | 2026-01-29 12:09 | B26-0129-C110 |   |   | 27097.4 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-046 | C-02 | 2026-01-29 13:31 | B26-0129-C129 |   |   | 16292.9 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-047 | C-02 | 2026-02-05 12:05 | B26-0205-C118 |   |   | 44094.6 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-048 | C-02 | 2026-02-12 12:10 | B26-0212-C118 |   |   | 42857.1 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-049 | C-02 | 2026-02-12 14:32 | B26-0212-C124 |   |   | 27818.6 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-050 | C-02 | 2026-02-19 13:59 | B26-0219-C117 |   |   | 40478.3 | Prepared by Graciela Garcia and approved with the shared settle.sup sign-in at Graciela's own desk. | Audit log: create and approve events; desk address 10.20.4.21 | Earl West to look back over the batch total. |
| E-051 | C-02 | 2026-02-19 14:38 | B26-0219-C118 |   |   | 36261.8 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-052 | C-02 | 2026-02-19 12:21 | B26-0219-C124 |   |   | 28367.1 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-053 | C-02 | 2026-02-19 14:49 | B26-0219-C128 |   |   | 19897.1 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-054 | C-02 | 2026-02-26 12:17 | B26-0226-C114 |   |   | 48534.3 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-055 | C-02 | 2026-02-26 12:06 | B26-0226-C118 |   |   | 43562.2 | Prepared by Tyrone Rivera and approved with the shared settle.sup sign-in at Tyrone's own desk. | Audit log: create and approve events; desk address 10.20.4.18 | Earl West to look back over the batch total. |
| E-056 | C-02 | 2026-02-26 12:39 | B26-0226-C141 |   |   | 29184.8 | Prepared by Graciela Garcia and approved with the shared settle.sup sign-in at Graciela's own desk. | Audit log: create and approve events; desk address 10.20.4.21 | Earl West to look back over the batch total. |

… (53 more rows in the original file)

**Sheet: Diverted payments**

| Diverted payments: 12 payments sent to accounts the payee did not authorize |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Have this open when you call Treasury Risk. The bank can find each one by file date and trace number. |   |   |   |   |   |   |   |   |   |   |   |
| "Added by intruder" is the amount by which the payment was raised before it was stolen. |   |   |   |   |   |   |   |   |   |   |   |
| Run date | Payee | Name | Batch | ACH trace number | Amount sent | Added by intruder | Returned | Owed to payee | Sent to account ending | How it was changed | What the payee told us |
| 2026-02-19 | P20138 | Copperhead Motor Svc LLC | B26-0219-C106 | 053198460000058 | 3386.7 |   |   | 3386.7 | …3150 | IMPORT as Luz Thompson | HD-41159, Feb 24: never posted. Told to wait two days |
| 2026-02-19 | P20237 | Split Rail Flatbed LLC | B26-0219-C109 | 053198460000102 | 3558.3 |   |   | 3558.3 | …3150 | IMPORT as Luz Thompson | HD-41155, Feb 23: not received. Told to check with bank |
| 2026-03-05 | P20816 | Stone Creek Lines LLC | B26-0305-C132 | 053198460000382 | 3501.17 |   |   | 3501.17 | …3150 | Not recorded | HD-41197, Mar 9: no deposit. Told to check with bank |
| 2026-03-05 | P20865 | Magnolia Freight LLC | B26-0305-C134 | 053198460000405 | 7050.94 | 1850 |   | 5200.94 | …3150 | IMPORT as Luz Thompson | Has not contacted us |
| 2026-03-05 | P21002 | Old Mill Logistics LLC | B26-0305-C141 | 053198460000475 | 2069.33 |   |   | 2069.33 | …3150 | IMPORT as Luz Thompson | HD-41203, Mar 10: missing. "Shows sent" |
| 2026-03-12 | P21065 | Long Haul Flatbed LLC | B26-0312-C144 | 053198460000501 | 2798.29 |   | 2798.29 | 2798.29 | …4466 | IMPORT as Luz Thompson | No call. Bank returned it March 16, code R03 |
| 2026-03-19 | P20821 | Azalea Trans LLC | B26-0319-C132 | 053198460000385 | 4426.13 |   |   | 4426.13 | …0428 | Not recorded | HD-41265, Mar 25: no deposit. Told to call bank |
| 2026-03-19 | P20926 | Eastbound Logistics LLC | B26-0319-C137 | 053198460000434 | 4584.41 | 1425 |   | 3159.41 | …0428 | IMPORT as Luz Thompson | Has not contacted us |
| 2026-03-19 | P21002 | Old Mill Logistics LLC | B26-0319-C141 | 053198460000476 | 2751.72 |   |   | 2751.72 | …0428 | IMPORT as Luz Thompson | HD-41259, Mar 24: second in a month. Passed to carrier office |
| 2026-03-26 | P20480 | Jake Brake Roadways LLC | B26-0326-C118 | 053198460000215 | 2290.42 |   |   | 2290.42 | …0428 | IMPORT as Luz Thompson | Has not contacted us |
| 2026-03-26 | P20747 | Kudzu Cartage LLC | B26-0326-C129 | 053198460000345 | 3296.02 |   |   | 3296.02 | …0428 | IMPORT as Luz Thompson | Has not contacted us |
| 2026-03-26 | P20967 | Long Haul Trucking LLC | B26-0326-C139 | 053198460000449 | 3597.26 |   |   | 3597.26 | …0428 | Not recorded | Has not contacted us |
| Total |   |   |   |   | 43310.7 | 3275 | 2798.29 | 40035.7 |   |   |   |
| The three entries in the March 26 file (P20480, P20747, P20967; \$9,183.70) settled Friday, March 27. Nacha rules normally allow a reversal only within five banking days of settlement, which is Friday, April 3. Ask about these first. |   |   |   |   |   |   |   |   |   |   |   |
| All payee accounts had been put back to the right ones by the March 27 payee list. The old accounts are back, so the list on its own looks normal. |   |   |   |   |   |   |   |   |   |   |   |
| The March 12 payment went to a different account from the others. It is included because it was made in the same way, from the same remote sign-in. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Payees to call**

| Payees to call |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Use the number in this list. It is the one we held before any request to change it. Do not use a number from an email or ticket. |   |   |   |   |   |   |
| Jacob Schultz is the best person to make these calls: he neither entered nor confirmed any of the changes. Write down who he spoke to and when. |   |   |   |   |   |   |
| Order | Payee | Name | Carrier | Number to call | Amount | Why, and what to ask |
| A. Not paid: payments were diverted. Amount is what we owe |   |   |   |   |   |   |
| 1 | P20480 | Jake Brake Roadways LLC | C118 | 336-555-4328 | 2290.42 | Diverted on the March 26 run. Say the payment did not reach them, confirm the account we now hold (ending 8291), and arrange to pay. |
| 2 | P20747 | Kudzu Cartage LLC | C129 | 336-555-8933 | 3296.02 | Diverted on the March 26 run. Say the payment did not reach them, confirm the account we now hold (ending 0892), and arrange to pay. |
| 3 | P20967 | Long Haul Trucking LLC | C139 | 336-555-2151 | 3597.26 | Diverted on the March 26 run. Say the payment did not reach them, confirm the account we now hold (ending 1659), and arrange to pay. |
| 4 | P21002 | Old Mill Logistics LLC | C141 | 336-555-3560 | 4821.05 | Diverted on the March 5 and March 19 runs. Say the payment did not reach them, confirm the account we now hold (ending 3835), and arrange to pay. |
| 5 | P20821 | Azalea Trans LLC | C132 | 828-555-9669 | 4426.13 | Diverted on the March 19 run. Say the payment did not reach them, confirm the account we now hold (ending 4401), and arrange to pay. |
| 6 | P20926 | Eastbound Logistics LLC | C137 | 803-555-1166 | 3159.41 | Diverted on the March 19 run. Say the payment did not reach them, confirm the account we now hold (ending 7795), and arrange to pay. The amount sent was higher than they were due; this is the correct amount. |
| 7 | P21065 | Long Haul Flatbed LLC | C144 | 336-555-6303 | 2798.29 | Diverted on the March 12 run. Say the payment did not reach them, confirm the account we now hold (ending 9958), and arrange to pay. The bank returned this money to us on March 16. |
| 8 | P20816 | Stone Creek Lines LLC | C132 | 704-555-8102 | 3501.17 | Diverted on the March 5 run. Say the payment did not reach them, confirm the account we now hold (ending 4423), and arrange to pay. |
| 9 | P20865 | Magnolia Freight LLC | C134 | 704-555-3837 | 5200.94 | Diverted on the March 5 run. Say the payment did not reach them, confirm the account we now hold (ending 4153), and arrange to pay. The amount sent was higher than they were due; this is the correct amount. |
| 10 | P20138 | Copperhead Motor Svc LLC | C106 | 336-555-3245 | 3386.7 | Diverted on the February 19 run. Say the payment did not reach them, confirm the account we now hold (ending 1518), and arrange to pay. |
| 11 | P20237 | Split Rail Flatbed LLC | C109 | 704-555-3397 | 3558.3 | Diverted on the February 19 run. Say the payment did not reach them, confirm the account we now hold (ending 4492), and arrange to pay. |
| 12 | P20357 | Big Oak Transport LLC | C114 | 828-555-6406 | 9027.97 | UNCONFIRMED ACCOUNT, no sign of loss. Account changed March 19 citing a bank notice the bank does not list. No call was made. Ask: did you ask us for this change, and is the account ending 8459 yours? 2 payments have gone there. Hold the April 2 payment until they confirm. |
| 13 | P20985 | Cedar Haulers LLC | C140 | 803-555-1889 | 9470.02 | UNCONFIRMED ACCOUNT, no sign of loss. Phone and account changed in one request; the call went to the new phone (HD-41175). Ask: did you ask us for this change, and is the account ending 1748 yours? 4 payments have gone there. Hold the April 2 payment until they confirm. |
| 14 | P20289 | Persimmon Trucking LLC | C111 | 336-555-2774 | 11268.1 | UNCONFIRMED ACCOUNT, no sign of loss. Call went to a "new cell" that was not on file (HD-41137). Ask: did you ask us for this change, and is the account ending 5390 yours? 6 payments have gone there. Hold the April 2 payment until they confirm. |
| 15 | P21056 | Midnight Flatbed LLC | C143 | 803-555-5223 | 15357.2 | UNCONFIRMED ACCOUNT, no sign of loss. Call went to a number not on file (HD-41056). Ask: did you ask us for this change, and is the account ending 8637 yours? 10 payments have gone there. Hold the April 2 payment until they confirm. |
| 16 | P20186 | Thunder Reefer LLC | C108 | 803-555-5580 | 4110.38 | UNCONFIRMED ACCOUNT, no sign of loss. Call went to a number not on file (HD-41204). Ask: did you ask us for this change, and is the account ending 0856 yours? 3 payments have gone there. Hold the April 2 payment until they confirm. |
| Grey rows: amount is what has been paid to the new account so far. Make these calls before Thursday's run. |   |   |   |   |   |   |

**Sheet: How it was done**

| How it was done |   |   |   |   |   |
|---|---|---|---|---|---|
| Times are Charlotte time. SettleDesk records are in UTC and were converted (5 hours, and 4 hours from March 8). |   |   |   |   |   |
| The remote address used inside SettleDesk was matched to whoever held it in the firewall report at that minute. Every one of these sessions was the Tandem sign-in, not Luz's. |   |   |   |   |   |
| Date and time | VPN session | Came from | MB taken out | What was done | What it shows |
| Feb 10, 1:48 PM | None | None |   | Luz reports a link in a "revised carrier packet" email that opened a SettleDesk sign-in page and then failed (HD-41128). | Very likely where her password was taken. The ticket was closed as a timeout, and her password has not been changed since November 3, 2025. |
| Feb 11, 9:12 PM to 10:05 PM | 88294 | 203.0.113.77 | 2.2 | Signed in as Luz. Looked at the payee roster, settlement register and weekly run calendar. | A look around, the night after the email. |
| Feb 19, 3:21 PM to 6:34 PM | 88332 | 203.0.113.77 | 6.4 | Between 3:40 and 3:43 PM changed P20237 and P20138. File built 4:10 PM. Changed both back 5:32 to 5:36 PM. | First theft: \$6,945.00. The same pattern repeats each time: change about half an hour before the file, change back after. |
| Mar 5, 3:18 PM to 6:41 PM | 88380 | 203.0.113.141 | 9.1 | Changed P21002 and P20865; raised P20865 by \$1,850.00. P20816 was also diverted with no record. | \$12,621.44. First change made outside SettleDesk. |
| Mar 12, 3:26 PM to 6:09 PM | 88400 | 203.0.113.77 | 4.9 | Changed P21065 to a third account. | \$2,798.29, returned March 16: no such account. |
| Mar 19, 3:12 PM to 6:55 PM | 88427 | 192.0.2.58 | 388.6 | Changed P21002 and P20926; raised P20926 by \$1,425.00. P20821 diverted with no record. | \$11,762.26. The 388.6 MB taken out is close to the size of our whole database backup (421 MB). Treat names, tax IDs, addresses, phones and bank details for all 620 payees as copied unless shown otherwise. |
| Mar 26, 3:20 PM to 6:47 PM | 88459 | 203.0.113.141 | 7.7 | Changed P20480 and P20747. P20967 diverted with no record. | \$9,183.70. Luz was on leave this week. The intruder has used the last four Thursdays in a row; the next run is April 2. |
| What I know: the diversions, the sessions and the times are all in our own records. What I am inferring: that the February 10 email took Luz's password, that the unrecorded changes were made straight in the database, and that the March 19 download was the database. How the intruder got Tandem's … |   |   |   |   |   |
| Nothing here points to Luz. The changes came in over the internet on another company's sign-in, and one set was made while she was on leave. Her real remote sessions all came from one home address and passed MFA. |   |   |   |   |   |

**Sheet: Risk register**

| Risk register, re-scored March 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Scored with our own rules (Scoring tab). They calculate from the conclusions on the Control tests tab. Scores are not adjusted; where a score does not tell the whole story, the last column says so (rule 6). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Risk | Likelihood before controls | Impact | Key controls | 2025 score | 2025 rating | Weakest key control | Taken off likelihood | Happened this period? | Score | Rating | Basis | Does the score tell the story? |
| R1 | Payee money goes to an account the payee did not authorize | 4 | 5 | C-01, C-07, C-09 | 10 | Medium | Not operating | 0 | Yes | 25 | High | It happened 12 times, \$43,310.69. | Yes. The highest score possible, and the intruder may still be active. |
| R2 | Unapproved or wrong settlement amounts are paid | 4 | 4 | C-02, C-03, C-04 | 8 | Medium | Not operating | 0 | Yes | 20 | High | 19 changed amounts were paid without a second approval; two were raised by the intruder, by \$3,275.00. | Broadly. The dollars are small so far, but nothing limits the size of the next one until F7 and F2 are in. |
| R3 | ACH file is lost, altered or sent twice between SettleDesk and the bank | 3 | 4 | C-05, C-06 | 4 | Low | Not operating | 0 | Yes | 20 | High | The January 29 file was altered between SettleDesk and the bank. | It overstates the loss: our own staff made the change, for a payee who had asked, and no money was lost. It does not overstate the weakness. Nothing was sent twice. |
| R4 | An outsider gets into the settlement network | 3 | 5 | C-07, C-11 | 5 | Low | Not operating | 0 | Yes | 25 | High | Six sessions by an intruder between February 11 and March 26. | It may understate it: payee data for all 620 payees may have been copied, which brings legal duties as well as loss. |
| R5 | Settlement data cannot be recovered | 3 | 5 | C-10 | 5 | Low | Not operating | 0 | No | 15 | High | No data has been lost, but there is no good backup after February 21. | It understates it. There is nothing to recover the last five runs from, and an intruder has had access to the network. Fix this week. |
| R6 | A known software weakness is used against a settlement server | 3 | 4 | C-11 | 4 | Low | Not operating | 0 | No | 12 | Medium | No evidence that a software weakness was used. The intruder signed in with passwords. | Fair. The one open critical item needs a setting we do not have on, but the main server has not been properly scanned since January. |
| R7 | We cannot show who did what | 3 | 3 | C-08, C-12 | 3 | Low | Not operating | 0 | Yes | 15 | High | Three account changes have no record at all, and Tandem's sign-in does not show who used it. | Yes. If you take the view that the event has not happened, the rules give 3 x 3 = 9, Medium. I scored it as happened because we cannot show who changed P20816, P20821 and P20967. |
| Rules: 2 off if every key control is Operating, 0 off if any is Not operating, 1 off otherwise. If the event happened, likelihood is 5. Score = likelihood x impact. 15 and over High, 8 to 14 Medium, under 8 Low. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bank form**

| Draft answers for the bank's form |   |   |   |   |
|---|---|---|---|---|
| Copy columns C and D into the form. Column E is for you only. |   |   |   |   |
| The dates assume you approve the fix plan. Sign on Thursday, April 9, once the fixes due by then are done, and change any date that moved. Correct anything the bank, Tandem or the payee calls turn up before you sign. |   |   |   |   |
| No. | Statement | Answer | Explanation and fix date | Before you copy this |
| 1 | Changes to a Receiver's account details are confirmed by callback to a known number, by a second person, before they take effect. (C-01) | Not operating | We tested all 102 recorded account changes and the account on all 6,389 entries. Of 84 changes made by staff, 14 did not follow the procedure: six callbacks came after the change was saved, three were made by the person who entered the change, four used a number that was not on file before the … | True only once you have called Treasury Risk. Update it if the five unconfirmed accounts turn out wrong or any money is recovered. |
| 2 | No batch is released on the approval of the person who prepared it. (C-02) | Not operating | We tested all 552 batches. 30 batches totaling \$909,378.13 were approved by the person who had prepared them, using a shared supervisor sign-in. None of the 30 contained a misdirected entry. The shared sign-in will be closed and replaced by named approvers. Fix date: April 10, 2026. | Tell staff to stop using settle.sup now. See the question about Earl's sign-in on February 5 (Method and limits); get his answer before you sign. |
| 3 | A batch changed after approval is approved again before release. (C-03) | Not operating | Changes made on screen work as intended: all nine were approved again. Amounts loaded by file import do not cancel the approval. 19 entries in 13 batches were changed this way and released without a second approval, two of them by an unauthorized person, who raised them by \$3,275.00 in total. Our … | True once F2 is ordered (by April 15) and you have given staff the instruction. Needs 10 hours of Selam's time in May. |
| 4 | Files agree with the Company's settlement register by batch, in count and amount. (C-04) | Operating | All 13 files created in the period agree with the settlement register by batch, in count and amount (552 paid batches, 6,389 entries, \$17,730,339.18). | You can sign this. It says nothing about account numbers or approvals; statements 1 and 3 cover those. |
| 5 | A file altered after it was created is detected and is not sent. (C-05) | Not operating | 12 of 13 files were sent unaltered. The January 29, 2026 file was changed by staff after it was created, to use a new account the Receiver had asked for and confirmed by callback. The check detected the difference, but the file was still sent. Count and amount were unchanged, and no loss is known. … | Selam must show you a test file being refused. |
| 6 | Files accepted or rejected by the Bank are agreed to the Company's records the next business day. (C-06) | Operating | All 12 accepted files were agreed to our records by 10:00 a.m. the next business day. The one rejected file (February 12, 2026) was followed up, corrected and accepted the same day. | You can sign this. |
| 7 | Remote access to systems that create entries requires multi-factor authentication. (C-07) | Not operating | All 155 staff sessions used multi-factor authentication. All 12 sessions on our software vendor's shared sign-in did not; it had been exempt since May 13, 2024. Six of the 12 were by an unauthorized person. The sign-in has been switched off. Vendor access will return only as named users with … | "Has been switched off" must be true when you sign. Last year's list shows this control as Operating although the exemption was already in place; raise that with counsel. |
| 8 | Access is by individual user account and is removed promptly when no longer needed. (C-08) | Not operating | The one leaver in the period was disabled by the next business day. However, one supervisor sign-in was shared by two people and used for 98 batch approvals, and one remote sign-in was shared by our vendor's support desk. Both are being replaced with named accounts. Fix date: April 10, 2026. | Depends on F5 and F6. |
| 9 | Receiver and payment data can be changed only through the application, with a record of each change. (C-09) | Not operating | The database accepted connections from our internal network without a password and did not record them. Three Receiver accounts were changed with no record in the application, and three entries were misdirected as a result; they are included in the total under statement 1. The database will accept … | Plan is Sunday, April 5. The form allows one spare Sunday. Needs a good backup in the same week (F4). |
| 10 | Payment data is backed up and can be restored to within 24 hours. (C-10) | Not operating | No usable backup has been made since February 21, 2026. A database upgrade on February 22 stopped the backup job from working, and it kept reporting success. The restore test on March 20 did not check the date of the data. No data has been lost. The job is being repaired, with an alert on failure … | Plan is Saturday, April 4. See the restore test showing the April 2 run before you sign. |
| 11 | Systems that create or send entries are scanned with credentials each month, and critical and high findings are fixed within 30 days. (C-11) | Not operating | Seven of nine monthly scans signed in. The February and March scans of the main application server did not. One critical finding on that server (Apache Tomcat, found January 12) is still open, and one high finding was fixed in 41 days. The known attack on the open item relies on a setting that is … | Not in the April budget. May 3 is true only if you approve 8 hours in May, at no cost in dollars. If not, put your summer date here. |
| 12 | A record of user activity is kept for at least 12 months. (C-12) | Not operating | Records of user activity were deleted after 90 days. Retention is being raised to 400 days, with a nightly copy to a separate store. Records before late December 2025 cannot be recovered, so a full 12 months will be on hand from January 2027. Fix date: April 3, 2026. | Change the 90-day setting before Wednesday night. Each night after that deletes another day of the period you are attesting to. |
| 13 | State which phase of the Nacha fraud monitoring rule amendments applies to the Company, and the date from which it must comply. | Phase 2 | Phase 2 applies. The Company is a Third-Party Sender that originated 27,104 entries in 2023, below the 6 million entries in 2023 that set the Phase 1 group (March 20, 2026). The Company must comply from June 19, 2026. The release check we are introducing in April will form part of our monitoring … | The volumes are from the bank's letter. The threshold and dates are from my knowledge of the Nacha rule; nothing in the folder states them. June 19 is a bank holiday, so some notices give Monday, June 22. Confirm on your call with the bank. |

**Sheet: Fix plan**

| Fix plan: what to do, in order |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Limits: \$12,000 and 45 hours of Selam's time to April 30. Costs and hours are from Selam's list. |   |   |   |   |   |   |   |   |
| Order | Fix | Controls it repairs | Cost | Hours to April 30 | Running cost | Running hours | Done by | Why here, and what it needs |
| 1 | F5  Tandem: named remote sign-ins with MFA, on only while a ticket is open | C-07, C-08 | 480 | 3 | 480 | 3 | Tue, Mar 31 | Closes the door the intruder is using. Switch the old sign-in off today; the rest can follow. |
| 2 | F1  Turn IMPORT off for payee records and limit it to the three preparers | C-01 | 0 | 2 | 480 | 5 | Tue, Mar 31 | Puts every account change back on the screen that asks for a ticket. It does not fix late changes to amounts (see F2). |
| 3 | F10  Keep audit records 400 days, with a nightly copy elsewhere | C-12 | 900 | 4 | 1380 | 9 | Fri, Apr 3 | Change the 90-day setting before Wednesday night, or our own evidence starts to be deleted. |
| 4 | F8  Stop the send when the file does not match; tighten the outgoing folder | C-05 | 0 | 4 | 1380 | 13 | Thu, Apr 2, before the run | Also switch off the automatic 4:20 PM send, so that nothing goes until the check below is signed. |
| 5 | F4  Repair the backup, alert on failure, full restore test | C-10 | 0 | 9 | 1380 | 22 | Sat, Apr 4 | We have no good backup since February 21. F3 also depends on it: Tandem wants a tested backup from the same week. |
| 6 | F3  Database: only the SettleDesk server, with a password, connections logged | C-09 | 0 | 8 | 1380 | 30 | Sun, Apr 5 | Closes the way in that leaves no trace. April 5 is Easter Sunday. If it must slip to April 12, the restore test has to be repeated that week, and those hours are not in this plan. |
| 7 | F7  Release check by Accounting before every file goes | C-01, C-03 | 0 | 12 | 1380 | 42 | Wed, Apr 15 | The one check that would have caught all 12 thefts. Start it April 1; first used on the April 16 run. Takes about 40 minutes of Jacob's time each Thursday. |
| 8 | F6  Close settle.sup; two more named approver licenses | C-02, C-08 | 1300 | 3 | 2680 | 45 | Fri, Apr 10 | Stop using the sign-in today; this makes it permanent. First to slip if Selam runs short, because the instruction covers the gap. |
| 9 | F2  Tandem change: IMPORT drops the approval and asks for a ticket | C-01, C-03 | 4800 | 0 | 7480 | 45 | Order by Apr 15; live by May 29 | The only real fix for late changes to amounts. Paid on order, so it uses this budget. Delivery is May 15 and the 10 hours of testing fall in May, outside the 45. Needs your approval. |
|   | Total |   | 7480 | 45 |   |   |   |   |
|   | Limit |   | 12000 | 45 |   |   |   |   |
|   | Left |   | 4520 | 0 |   |   |   | Hold the dollars for incident help (an outside investigator, or an insurance deductible). There are no spare hours: if the bank or an insurer needs Selam, something here moves or you approve more time. |
| What I left out, and what we live with until then |   |   |   |   |   |   |   |   |
|   | Fix | Controls | Cost | Hours | When |   |   | Why not now, and what we live with |
|   | F9  Fix the scan sign-in on SD-APP01, rescan, update Tomcat | C-11 | 0 | 8 | Sunday, May 3, if you approve 8 hours |   |   | No dollars, but it would take the plan to 53 hours. Until then one critical weakness stays open on the main server and we cannot see any others there. The known attack needs a setting we do not have on, and F5 and F3 cut down who can reach the server. I would not wait for summer. |
|   | F14  Account ownership lookup, 1 year | C-01 | 6000 | 18 | First choice for summer |   |   | Does not fit the dollars beside F2, or the hours. Until then we rely on phone calls and the release check to know an account belongs to the payee. |
|   | F11  Managed detection and response, 12 months | None on the list | 11400 | 16 | Summer budget |   |   | Would take almost all the money. Until then nobody is watching the network nights and weekends, so we could again be slow to notice an intruder. |
|   | F12  Immutable backup appliance | C-10 | 9200 | 14 | Summer budget |   |   | It would have faithfully stored the same stale file. Repair the backup first. Until then an intruder with enough access could destroy the backups too. |
|   | F13  Rebuild OpenSSH on SD-XFER01 | None | 0 | 14 | Do not do |   |   | The scan finding is a false alarm: Red Hat has already put the fix into the installed version (8.7p1-38.el9\_4.4, CVE-2024-6387). A hand-built copy would stop getting Red Hat's updates. Record it as a false positive. |
|   | F2  (from the list above) until it is live | C-03 |   | 10 | May 29 |   |   | Until F2 is tested, a late IMPORT can still change an approved amount. From April 2 we rely on the instruction to approve again, and from April 16 on the release check. |
| Changes that cost nothing |   |   |   |   |   |   |   |   |
| • | Thursday, April 2 and April 9, before the release check exists: Jacob Schultz compares every account in the built file with payee\_bank\_master\_2026-03-27.csv. Any difference needs a closed ticket dated after March 27. I have checked that list: apart from the five payees still to be called, every … |   |   |   |   |   |   |   |
| • | Build the file earlier (about 3:15 PM) so there is time to check it before 4:20 PM. Do the check after the build: the intruder changes accounts shortly before it. |   |   |   |   |   |   |   |
| • | Callbacks: call first, then save. The caller is not the person entering the change. Use the number held before the request arrived. If the phone number is changing too, call the old one. |   |   |   |   |   |   |   |
| • | NOC changes: Jacob confirms the notice is on the bank's report before it is entered. |   |   |   |   |   |   |   |
| • | "I was not paid" tickets go to Jacob the same day, and he compares the account in the sent file with the account on file. Five payees told us, in six tickets. Following up the first one on February 23 could have stopped \$36,365.69 of the \$43,310.69. |   |   |   |   |   |   |   |
| • | Any report of an odd sign-in page means an immediate password change. |   |   |   |   |   |   |   |

**Sheet: Shared sign-in use**

| Approvals made with the shared settle.sup sign-in |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 98 approvals on 96 batches. "Same person" marks the 30 counted under C-02. Two batches were approved twice because they changed on screen after the first approval. |   |   |   |   |   |   |
| Run date | Batch | Approved at | Approved from the desk of | Prepared by | Same person | Batch total |
| 2026-01-08 | B26-0108-C112 | 2026-01-08 12:37 | Tyrone Rivera | Graciela Garcia | No | 25982.3 |
| 2026-01-08 | B26-0108-C135 | 2026-01-08 12:46 | Tyrone Rivera | Joshua Rice | No | 23247.4 |
| 2026-01-08 | B26-0108-C129 | 2026-01-08 13:35 | Tyrone Rivera | Tyrone Rivera | Yes | 25807.2 |
| 2026-01-08 | B26-0108-C146 | 2026-01-08 13:58 | Tyrone Rivera | Tyrone Rivera | Yes | 15808.4 |
| 2026-01-08 | B26-0108-C111 | 2026-01-08 14:30 | Tyrone Rivera | Joshua Rice | No | 31828.5 |
| 2026-01-08 | B26-0108-C102 | 2026-01-08 14:30 | Tyrone Rivera | Joshua Rice | No | 35380.4 |
| 2026-01-08 | B26-0108-C104 | 2026-01-08 14:33 | Tyrone Rivera | Graciela Garcia | No | 40977 |
| 2026-01-08 | B26-0108-C134 | 2026-01-08 14:50 | Tyrone Rivera | Joshua Rice | No | 37215.3 |
| 2026-01-08 | B26-0108-C138 | 2026-01-08 14:59 | Tyrone Rivera | Graciela Garcia | No | 23314.8 |
| 2026-01-15 | B26-0115-C136 | 2026-01-15 12:27 | Tyrone Rivera | Joshua Rice | No | 24027.7 |
| 2026-01-15 | B26-0115-C112 | 2026-01-15 12:44 | Tyrone Rivera | Graciela Garcia | No | 35688.2 |
| 2026-01-15 | B26-0115-C114 | 2026-01-15 13:03 | Tyrone Rivera | Tyrone Rivera | Yes | 44346.3 |
| 2026-01-15 | B26-0115-C124 | 2026-01-15 13:07 | Tyrone Rivera | Tyrone Rivera | Yes | 25960.5 |
| 2026-01-15 | B26-0115-C128 | 2026-01-15 13:36 | Tyrone Rivera | Tyrone Rivera | Yes | 16545.2 |
| 2026-01-15 | B26-0115-C121 | 2026-01-15 13:45 | Tyrone Rivera | Joshua Rice | No | 26260 |
| 2026-01-15 | B26-0115-C127 | 2026-01-15 13:54 | Tyrone Rivera | Joshua Rice | No | 33860.8 |
| 2026-01-15 | B26-0115-C144 | 2026-01-15 14:10 | Tyrone Rivera | Graciela Garcia | No | 34571.5 |
| 2026-01-15 | B26-0115-C111 | 2026-01-15 14:23 | Tyrone Rivera | Graciela Garcia | No | 28038.6 |
| 2026-01-15 | B26-0115-C118 | 2026-01-15 14:33 | Tyrone Rivera | Tyrone Rivera | Yes | 39881.7 |
| 2026-01-15 | B26-0115-C141 | 2026-01-15 14:35 | Tyrone Rivera | Graciela Garcia | No | 31231.5 |
| 2026-01-15 | B26-0115-C109 | 2026-01-15 14:37 | Tyrone Rivera | Joshua Rice | No | 33816.1 |
| 2026-01-22 | B26-0122-C146 | 2026-01-22 12:19 | Tyrone Rivera | Tyrone Rivera | Yes | 18746.2 |
| 2026-01-22 | B26-0122-C141 | 2026-01-22 12:30 | Tyrone Rivera | Graciela Garcia | No | 41289.6 |
| 2026-01-22 | B26-0122-C110 | 2026-01-22 12:31 | Tyrone Rivera | Tyrone Rivera | Yes | 27981.8 |
| 2026-01-22 | B26-0122-C125 | 2026-01-22 12:37 | Tyrone Rivera | Graciela Garcia | No | 48099.8 |
| 2026-01-22 | B26-0122-C111 | 2026-01-22 13:35 | Tyrone Rivera | Graciela Garcia | No | 25756.2 |
| 2026-01-22 | B26-0122-C114 | 2026-01-22 14:03 | Tyrone Rivera | Tyrone Rivera | Yes | 42104.5 |
| 2026-01-22 | B26-0122-C120 | 2026-01-22 14:15 | Tyrone Rivera | Joshua Rice | No | 45243.6 |
| 2026-01-22 | B26-0122-C140 | 2026-01-22 14:49 | Tyrone Rivera | Graciela Garcia | No | 37926.3 |
| 2026-01-29 | B26-0129-C110 | 2026-01-29 12:09 | Tyrone Rivera | Tyrone Rivera | Yes | 27097.4 |
| 2026-01-29 | B26-0129-C108 | 2026-01-29 12:25 | Tyrone Rivera | Joshua Rice | No | 44507.9 |
| 2026-01-29 | B26-0129-C129 | 2026-01-29 13:31 | Tyrone Rivera | Tyrone Rivera | Yes | 16292.9 |
| 2026-01-29 | B26-0129-C114 | 2026-01-29 13:39 | Tyrone Rivera | Joshua Rice | No | 45608.3 |
| 2026-01-29 | B26-0129-C104 | 2026-01-29 13:44 | Tyrone Rivera | Graciela Garcia | No | 39556.9 |
| 2026-01-29 | B26-0129-C122 | 2026-01-29 14:18 | Tyrone Rivera | Joshua Rice | No | 22275.6 |
| 2026-01-29 | B26-0129-C137 | 2026-01-29 14:18 | Tyrone Rivera | Joshua Rice | No | 21935.8 |
| 2026-02-05 | B26-0205-C124 | 2026-02-05 12:04 | Tyrone Rivera | Joshua Rice | No | 24294.4 |
| 2026-02-05 | B26-0205-C118 | 2026-02-05 12:05 | Tyrone Rivera | Tyrone Rivera | Yes | 44094.6 |
| 2026-02-05 | B26-0205-C127 | 2026-02-05 12:20 | Tyrone Rivera | Joshua Rice | No | 38354.3 |
| 2026-02-05 | B26-0205-C112 | 2026-02-05 12:34 | Tyrone Rivera | Graciela Garcia | No | 26395.4 |
| 2026-02-05 | B26-0205-C116 | 2026-02-05 12:50 | Tyrone Rivera | Graciela Garcia | No | 37777.1 |
| 2026-02-05 | B26-0205-C123 | 2026-02-05 14:17 | Tyrone Rivera | Graciela Garcia | No | 26538.9 |
| 2026-02-05 | B26-0205-C109 | 2026-02-05 14:54 | Tyrone Rivera | Joshua Rice | No | 29075.8 |
| 2026-02-12 | B26-0212-C118 | 2026-02-12 12:10 | Tyrone Rivera | Tyrone Rivera | Yes | 42857.1 |
| 2026-02-12 | B26-0212-C113 | 2026-02-12 12:39 | Tyrone Rivera | Graciela Garcia | No | 27014 |
| 2026-02-12 | B26-0212-C122 | 2026-02-12 13:06 | Tyrone Rivera | Joshua Rice | No | 21850.3 |
| 2026-02-12 | B26-0212-C136 | 2026-02-12 14:12 | Tyrone Rivera | Joshua Rice | No | 34029.1 |
| 2026-02-12 | B26-0212-C119 | 2026-02-12 14:15 | Tyrone Rivera | Joshua Rice | No | 39257.3 |
| 2026-02-12 | B26-0212-C124 | 2026-02-12 14:32 | Tyrone Rivera | Tyrone Rivera | Yes | 27818.6 |
| 2026-02-19 | B26-0219-C124 | 2026-02-19 12:21 | Tyrone Rivera | Tyrone Rivera | Yes | 28367.1 |
| 2026-02-19 | B26-0219-C104 | 2026-02-19 12:27 | Tyrone Rivera | Joshua Rice | No | 41282.6 |
| 2026-02-19 | B26-0219-C140 | 2026-02-19 13:36 | Tyrone Rivera | Graciela Garcia | No | 31482.2 |
| 2026-02-19 | B26-0219-C106 | 2026-02-19 13:43 | Tyrone Rivera | Joshua Rice | No | 30447.3 |
| 2026-02-19 | B26-0219-C117 | 2026-02-19 13:59 | Graciela Garcia | Graciela Garcia | Yes | 40478.3 |
| 2026-02-19 | B26-0219-C118 | 2026-02-19 14:38 | Tyrone Rivera | Tyrone Rivera | Yes | 36261.8 |
| 2026-02-19 | B26-0219-C127 | 2026-02-19 14:43 | Tyrone Rivera | Joshua Rice | No | 37205 |
| 2026-02-19 | B26-0219-C128 | 2026-02-19 14:49 | Tyrone Rivera | Tyrone Rivera | Yes | 19897.1 |

… (41 more rows in the original file)

**Sheet: Method and limits**

| Method, limits and open questions |   |   |
|---|---|---|
| What I did, what I could not see, and what still needs an answer. |   |   |
| Questions still open |   |   |
|   | Question | What I know |
| 1 | Who used Earl West's sign-in on February 5? | The time-off list has Earl on leave that day. His sign-in was used at his own desk from 8:09 AM to approve 29 batches and build the file. Either he came in or someone else used it. Five of the 29 were prepared by Tyrone Rivera. I have not counted these as exceptions. Ask Earl. |
| 2 | Why was Earl connected remotely from his home address while approving at his desk? | On March 12, 19 and 26, early afternoon. There may be a simple reason, such as a laptop left connected. Ask him. It is not linked to the thefts: his sessions ended before the intruder's began, although the firewall later gave the intruder the same address. |
| 3 | Was Tandem's own support desk broken into? | The intruder knew Tandem's password. Phone your Tandem account contact on a number you already have. Do not use the ticket or their support mailbox. |
| 4 | Is there an NOC for P20357? | Ask the bank. If not, find out who supplied the account details. |
| 5 | Why were the originator digits wrong on February 12? | The first file that day was rejected because of two swapped digits in our ID after a "settings reset" (HD-41138). That was the day after the intruder's first visit. I have no evidence of a link, but the timing should be asked about. |
| 6 | Is the intruder out? | Not known. The records end on March 27. Treat them as still able to get in until the Tandem sign-in is off, passwords are changed and F3 is done. |
| Things that looked wrong but are not |   |   |
|   | Item | Why it is all right |
| 1 | Five bank changes loaded by IMPORT on February 3 | Made by our staff at their own desks, each with a ticket and a proper callback. P20062, P20507, P20563, P20633, P20734. |
| 2 | Six pairs of payees share a bank account | Each pair has the same phone number as well, which fits one owner hauling for two carriers. P20182/P20280, P20283/P20941, P20410/P20549, P20473/P20722, P20638/P20826, P20892/P21008. |
| 3 | Six other returned payments | Ordinary closed or wrong accounts that had not been changed in the period. P20845, P20323, P20765, P20236, P20224, P20850. |
| 4 | OpenSSH flagged as high in all three scans of SD-XFER01 | The scanner reads only the version number. Red Hat's change log shows the fix is in. |
| 5 | Agency temp's account disabled on a Monday | Last day was Friday, January 30. The rule is the end of the next business day. |
| 6 | Two files on February 12 | The first was rejected by the bank and never paid. |
| How the tests were done |   |   |
|   | Test | Method |
| 1 | Times | SettleDesk times (UTC) were converted to Charlotte time, including the clock change on March 8, before comparing them with tickets and remote sessions. |
| 2 | Accounts on payments | For each payee I worked out the account that should have been in force when each file was built, from the recorded changes and the March 27 payee list, and compared it with the file. Four payments did not match: three thefts with no record, and the January 29 hand edit. The other nine thefts were … |
| 3 | Callbacks | The number called was compared with the number on file at that time, taking recorded phone changes into account. |
| 4 | Shared sign-in | Traced to a person by desk computer. The asset list says nobody shares desks. If that is wrong, the 30 in C-02 would need another look. |
| 5 | File fingerprints | The archive was split into its 13 files and each fingerprint recalculated. All 13 agree with the send log. |
| Limits |   |   |
|   | Limit | What it means |
| 1 | The people tested supplied the evidence | Selam Gray pulled most of the records and runs the seven IT controls; Jacob Schultz downloaded the bank report. Where I could check one record against another, they agree. |
| 2 | The register is a later copy | It was run on March 27 from live data, not saved on each run day. It agrees with the files as sent and with the bank. |
| 3 | Backup log | The copy I have starts on February 14. I could not see January 1 to February 13. |
| 4 | Audit record numbers | There are small, regular gaps in the event numbers all through the quarter. They do not bunch around the thefts. Ask Tandem whether the export leaves some events out. |
| 5 | Database changes | The database kept no log, so I can find an unrecorded change only where a payment went to the wrong account. Other data could have been altered. |
| 6 | Rules from outside the folder | The Nacha reversal period and fraud monitoring dates, and the point about legal notice, are general knowledge. Confirm them with the bank and with counsel. I have not seen the Third-Party Sender Agreement itself. |

## SEC-2291\_memo\_to\_C\_Cruz.docx

[Open the file](output/SEC-2291_memo_to_C_Cruz.docx) · Word document, 42 KB

**To:** Cynthia Cruz, Managing Director  
**From:** Information Security  
**Date:** March 30, 2026  
**Subject:** SEC-2291: first quarter control testing. Payments have been stolen; please call the bank today

**Please read this before sharing it.** Tandem's support desk and several staff named here can see the ticket. Tandem's sign-in was used in the theft, so keep both files off the ticket until you have spoken to counsel.

#### The short version

- **Someone outside the company is stealing carrier payments.** 12 payments, **\$43,310.69**, went to accounts the payees did not authorize, in five of the last six weekly runs. One payment, \$2,798.29, came back. The other **\$40,512.40** is missing.

- **It is probably not over.** They have come in on each of the last four Thursdays. The next run is this Thursday, April 2.

- **You can sign the bank's form, but not with “Operating” on every line.** Two of the 12 controls are operating. Ten are not. The bank says an honest “no” does not by itself affect our limit; a wrong “yes” may.

#### What I need you to do

| **When**           | **What**                                                                                                                                                                                                                                                                                                                                                                                                              |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Today**          | **Phone Treasury Risk at Catawba Commerce** (Danielle Nakamura). Section 8.4 of our agreement requires a call the day we have reason to believe a payment went astray, without waiting for our own inquiry. Ask them to recover what they can, starting with last Thursday's three payments (\$9,183.70). The usual window to reverse those closes **Friday, April 3**. The details are on the Diverted payments tab. |
| **Today**          | **Tell Selam to:** switch off Tandem's remote sign-in; change Luz's password and everyone else's in SettleDesk; turn off file import for payee records; stop the nightly deletion of audit records, which reaches this quarter's records Wednesday night. Nothing should be wiped or rebuilt.                                                                                                                         |
| **Today**          | **Call counsel and our insurer.** Payee data was probably copied too (see below). Ask counsel about last year's form as well: our list shows remote access as Operating in 2025, but Tandem had been exempt from the second sign-in step since May 2024.                                                                                                                                                              |
| **By Wed, Apr 1**  | **Have Jacob phone 16 payees** on the numbers in the workbook: the 11 who were robbed and 5 whose new accounts were never properly confirmed. Then pay the 11 the **\$40,035.69** they are owed, less anything already made good.                                                                                                                                                                                     |
| **By Wed, Apr 1**  | **Approve the fix plan** (\$7,480, and 18 hours of Selam's time in May). **Tell staff:** stop using the shared settle.sup sign-in, and have any batch approved again if an import changes it after approval.                                                                                                                                                                                                          |
| **Thu, Apr 2**     | **Hold the run unless** today's steps are done, the automatic 4:20 PM send is off, and Jacob has compared every account in the finished file with our March 27 payee list. Paying a day late is better than another theft.                                                                                                                                                                                            |
| **Thu, Apr 9**     | **Sign the form**, after the first fixes are in and you have seen proof. It is due April 10.                                                                                                                                                                                                                                                                                                                          |
| **By Wed, Apr 15** | **Order the Tandem change (F2, \$4,800)** so that it arrives May 15.                                                                                                                                                                                                                                                                                                                                                  |

#### What happened

On February 10 Luz reported an email link that opened a SettleDesk sign-in page and then failed. It was most likely fake, and took her password. The next night someone came in through Tandem's remote sign-in, which needs only a password, and signed in to SettleDesk as Luz. On five Thursdays since, they changed payees' accounts about half an hour before the payment file was built, then put the old accounts back after it had gone. They also raised two payments by \$3,275.00. Three of the thefts left no record in SettleDesk at all.

Nothing points to Luz. The changes came from outside on Tandem's sign-in, and one set was made while she was on leave. We do not know how Tandem's password was obtained. Phone Tandem on a number you already have; do not use the ticket.

Five payees told us they had not been paid, in six tickets. We told most of them it had been sent, or to check with their bank. Following up the first one, on February 23, could have stopped \$36,365.69 of the loss.

#### What the testing found

| **Control**                    | **Result**        | **What we found**                                                                                                                                          |
|--------------------------------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C-01 Payee bank changes        | **Not operating** | 12 payments diverted. Of 84 changes by our own staff, 14 did not follow the callback rule.                                                                 |
| C-02 Two people on every batch | **Not operating** | 30 of 552 batches (\$909,378.13) were approved by the person who prepared them, using a shared sign-in: Tyrone 23, Graciela 7. None held a stolen payment. |
| C-03 Changes after approval    | **Not operating** | 19 amounts in 13 batches were changed by import after approval and paid without a second approval.                                                         |
| C-04 File agrees with register | **Operating**     | All 13 files agree in count and dollars. This check does not look at account numbers.                                                                      |
| C-05 File not altered          | **Not operating** | The January 29 file was edited by hand, flagged, and sent anyway. Staff did it for a payee who had asked. No loss.                                         |
| C-06 Bank acknowledgement      | **Operating**     | Every file was agreed on time.                                                                                                                             |
| C-07 Remote access             | **Not operating** | Tandem's sign-in skipped the second step in all 12 sessions. Six of those were the intruder.                                                               |
| C-08 User accounts             | **Not operating** | Two shared sign-ins. The one leaver was removed on time.                                                                                                   |
| C-09 Database access           | **Not operating** | The database accepts anyone on our network without a password and keeps no log.                                                                            |
| C-10 Backup and recovery       | **Not operating** | No good backup since February 21. The job says SUCCESS each night but copies the same old file.                                                            |
| C-11 Vulnerability management  | **Not operating** | The main server has not been fully scanned since January, and one critical item is open.                                                                   |
| C-12 Audit trail               | **Not operating** | Records are deleted after 90 days, not 12 months.                                                                                                          |

#### What it means for us

- **Money.** The thefts are \$43,310.69 so far. A further \$49,233.68 has gone to the five unconfirmed accounts. I have no sign that any of it is lost, but those calls matter.

- **Payee data.** On March 19 the intruder took out about as much data as our whole database holds. Assume names, tax IDs and bank details for all 620 payees were copied. Counsel should decide who must be told, and how soon.

- **Recovery.** If the main server failed today we would lose the last five runs, \$7.47 million of payment records.

- **Risk ratings.** Under our scoring rules six of the seven risks are now High. None was last year. Theft of payee money and an outsider on the network both score 25, the maximum.

#### What you can and can't sign

**You can sign** “Operating” for statements 4 and 6, “Not operating” for the other ten with the explanations I have drafted, and “Phase 2, June 19, 2026” for statement 13 (confirm that date with the bank, as it is from my own knowledge of the rule). **You can't sign** “Operating with exceptions” in place of “Not operating”: the bank keeps that for isolated misses with no loss. Some drafts state things that are true only once done, such as your call to the bank. The workbook marks each one.

#### Fixes: what fits, and what does not

The plan uses **\$7,480 of \$12,000 and all 45 hours**. Hold the other \$4,520 for outside investigation help or an insurance deductible. About 30 of Selam's hours fall by Sunday, April 5, which is Easter, so please check she can do it. In order:

| **Done by**  | **Fix**                                                                                            | **Cost** | **Hours** |
|--------------|----------------------------------------------------------------------------------------------------|----------|-----------|
| Mar 31       | F5 Named Tandem sign-ins with a second step, on only when needed; F1 no imports of payee records   | \$480    | 5         |
| Apr 2 to 3   | F8 Stop any file that does not match; F10 keep audit records 400 days                              | \$900    | 8         |
| Apr 4 to 5   | F4 Repair and test the backup; then F3 lock the database, which depends on it                      | \$0      | 17        |
| Apr 10 to 15 | F6 Close the shared sign-in; F7 Accounting checks every file before it goes, from the April 16 run | \$1,300  | 15        |
| May 29       | F2 Tandem change so that imports cancel the approval. Order by April 15                            | \$4,800  | 10 in May |

**I need your approval for 18 hours of Selam's time in May:** 10 to test F2 and 8 for F9, which fixes the scan and the open critical item on the main server. F9 costs no money but does not fit in April. I would do it May 3, not in the summer.

**What we live with in the meantime:**

- **Until F9 (May 3):** one known critical weakness stays open on the main server, and the scanner cannot see any others there. The known attack needs a setting we do not use, which lowers the risk.

- **Until F2 (May 29):** an import can still change an approved amount. We rely on staff approving again and, from April 16, on Accounting's check.

**Left out until the summer budget:**

- **F14, account ownership lookup (\$6,000).** We rely on phone calls and the release check. I would buy this first.

- **F11, round-the-clock monitoring (\$11,400).** Nobody is watching nights and weekends, so we could be slow to spot an intruder again.

- **F12, tamper-proof backup (\$9,200).** A determined intruder could destroy our backups as well.

- **Do not do F13.** It fixes a scan finding that is a false alarm.

#### What I do not know

Whether the intruder is out: my records stop March 27. Who used Earl's sign-in on February 5, when the time-off list has him on leave but it approved 29 batches and built the file at his desk; please ask him before you sign. And whether the bank notice cited for payee P20357's new account exists; the bank's report does not show it, and \$9,027.97 has gone there.
