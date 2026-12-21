**Ticket 26-0093**
**Queue:** Network Support  **Priority:** High  **Type:** Security incident
**Opened:** Tue 2026-02-10 13:20, Selam Washington, Systems Manager
**Assigned to:** Kyle Hernandez
**Due:** Thu 2026-02-12, 12:00
**Subject:** Incident report, unauthorized VPN use, account mcarlson

At 07:40 today I found VPN logins on Mei Carlson's account (Alder Creek) at hours she was not working. I disabled the account in AD at 07:52. Nothing else has been changed or blocked. Ronald and Amy Whitfield were told by phone this morning.

Mei last used the VPN late Friday afternoon, 2/6, from home. On Monday she worked at her desk in Alder Creek. Ronald has been in Phoenix since Saturday; his logins from there are his own.

Log exports for 2/5 through noon today are attached, with the account, host and share listing and ADM-14. The "Exports" sheet says what each log holds.

Hand over two files:

1. **Incident report, Word (.docx).** Follow ADM-14 section 5, every section, in order. Ronald will send it to Amy and to our insurance carrier, so the summary must make sense to someone who does not work with networks.
2. **Evidence workbook, Excel (.xlsx),** three sheets:
   - Timeline: each significant intruder action, with its log reference.
   - Accounts: every username tried against the VPN by an outsider, number of failed attempts, first and last, whether it is a real VPN account, whether it got in.
   - Addresses: every hostile outside address, what it did, how many times, first and last seen. I will load the firewall block list from this sheet. Nothing of ours, our staff's or our vendor's may be on it.

Requirements:

- Exact counts. No "approximately" where the logs give a number.
- Name every file holding personal data that was opened, with record counts. Mei's own work is not to be counted as the intruder's.
- State whether the ILS was reached.
- Cover the IPS hits on the catalog server for the same period and state whether any request succeeded.
- Recommendations must be things an office of seven can carry out.

Selam Washington
