Hi Tammy,

The LBL import workbook and Malia's one-page workflow map are ready.

I checked the workbook against chapter 14, the configuration standards and the groups export. I also ran about 3,500 combinations of change type, brand or private label, agency and claim through the rules. Each one went to the right reviewers, and to the customer and USDA only when it should. I haven't run it through Ledgerstone's own importer, so Friday will be its first real load.

**Two things to decide before Friday**
1. **Should outside auditors see private label?** The notes and our standards let them see labels that are In use or Superseded, and I followed that. The same group covers customer audits, so one customer's auditor could see another customer's labels. Two of our customers have privacy terms in their contracts, so please check with Stephen. If the answer is no, put `OWNER='OWN'` in RowWhen on the two AUDIT-RO rows of the Access sheet.
2. **Should the product specification be required?** I made it required, as on the slip. Packaging can only see specifications that are In use, so a new item's label can't be submitted until its specification is. If Malia starts labels earlier than that, clear Required on SPECREF in the Fields sheet.

**Good to know**
- **Old L-numbers:** putting a new label in use supersedes the old one only if it is linked. If someone types an L-number instead, Malia marks it replaced in her log. The January load then needs to turn those L-numbers into links.
- **Version number:** it is issued at approval for print, not at first run, so the printer's file is already 1.0.
- **Waiting for the first run:** this stage has no deadline or reminder because the notes don't give one. Supervisors get the approval email and the "Approved, not run yet" view.
- **Document Systems administrators:** they keep their standard rights at every stage, including Draft and Cancelled.

My other small calls are in the ChangeLog sheet, along with how I merged the different spellings in Malia's log. After she signs on Thursday, please fill in the signed date on the first ChangeLog line and file the map with the workbook.

Liam

Files are in output/:
- LBL_config_import.xlsx
- LBL_workflow_map_v1.pdf
