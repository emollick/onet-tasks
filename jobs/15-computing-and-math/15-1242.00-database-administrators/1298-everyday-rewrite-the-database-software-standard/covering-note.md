Ronald,

The v3.0 standard and the gap list are ready for your review before Tuesday. The standard is marked draft for approval and keeps v2.1's section order and clause numbers, with new rules added at the end of each section. It has no server names or audit detail. The gap list has 35 lines (30 databases, 5 tools) covering 40 gaps.

**Act on these before the 17th**
1. **QuerySprint:** Eight Corporate Applications staff have been sending query result rows to an outside company. I'd stop its use now and have Information Security treat it as a suspected data exposure. Nothing should be uninstalled until they agree.
2. **Oracle Diagnostics and Tuning Packs on DispensePoint:** These must be off by February 1, the day v3.0 takes effect. Kavita needs to decide how to handle the unlicensed use since 2025 before anyone talks to Oracle.
3. **DispensePoint QA:** It holds real claims and is due to be cleared by February 26. David needs an exception signed by Steven to keep them, and nothing I was given shows he has filed one.
4. **Refrigeration monitoring:** MariaDB 10.6 has to go by July 30, but no MariaDB version qualifies as a place to move it. Facilities needs an answer from the vendor.
5. **Toad:** Drop to six installs or buy three more seats. Kavita needs the answer before the March 1 renewal.

**Wording I added, for you to confirm**
- **Masking (7.6):** Agnieszka's list missed things like card tokens and supplier costs, so I added any other Confidential or Restricted value.
- **Test copies (7.8):** The masking sign-off must give a date the copy will be removed or replaced. v2.1 set none.
- **Access (Appendix A):** I rated it Approved for Public or Internal data only. The committee limited its use but gave no status.
- **Request form:** It goes to dba@ashcreekmarkets.com, the address on Clyde's email. Please confirm that is the right inbox.

**What the inventory can't show**
- **Unrecorded checks:** It doesn't record encryption in transit, passwords in scripts, or sign-offs for the nine existing masked copies. Any gaps there are not on the list.
- **Missing tools:** Oracle Enterprise Manager and our SQL monitoring product are in use but not in the tool scan. They aren't in Appendix A and need a request and a security review.

The Notes sheet lists these, plus items that pass now but come due soon. The gap list does contain server names, so keep it off the intranet and away from vendors.

Files are in output/:
- DBS-ST-03_Database_Software_Standard_v3.0_Draft.docx
- DBS-ST-03_v3.0_Gap_List.xlsx
