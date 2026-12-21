I've finished the incident report (Word, 7 pages) and the workbook (Excel, with Timeline, Suppliers and Indicators sheets).

**What happened**
- **How they got in:** on Wednesday 8 April the intruder registered as a fake supplier and uploaded a program as a W-9. A November 2025 change to the upload page let that file type through, and the server ran it.
- **What was taken:** early Friday 10 April they downloaded 627 W-9 and ACH forms belonging to 355 suppliers: 227 in Georgia, 108 in Florida, 13 in Alabama and 7 in South Carolina. They also took the portal login table, with emails and hashed passwords for 628 suppliers and 14 staff.
- **Handled, not shown to have left:** on Sunday they packed up 640 more forms from 333 suppliers. 273 of those suppliers aren't among the 355, so they are listed separately.
- **Past web01:** they reached only the portal database, using the portal's own password. The firewall refused everything else they tried.

**Needs doing now**
- **Database password:** Dylan should change the `portal_app` password.
- **Bank details:** AP should call suppliers back on a number already on file before changing any. The intruder has enough to pose as a supplier.
- **Second copy of the program:** Dylan's notes list one copy, but another working copy is in the uploads folder. Rebuild web01 rather than cleaning it.

**Check before Thursday's 2:00 call**
- **The list of 355 is rebuilt:** the intruder deleted the stolen package, so I worked the list out from their command and the supplier register. The download size matches it closely.
- **Blank ACH form:** does it ask for a tax ID? If so, the exposed SSNs rise from 143 to 161 and the EINs from 165 to 194.
- **17 February changes:** eleven site files, including the login page, changed together that day. It looks like a normal release, but Nicholas should confirm.
- **Inbound firewall sessions:** Peter's export leaves out internet traffic coming into web01. Pulling it would help confirm both what left on Friday and that Sunday's package didn't.

The logs start on 1 April, so they can't rule out an earlier break-in.

The report is addressed from Kai because the action item is Kai's, and the owners for each fix are my suggestions. I tested the upload fix on an isolated copy, but the Apache settings are untested. The audit log shows the database password in plain text, so limit who can open the evidence folder.

Files are in /work/output:
- supplier_portal_incident_report.docx
- supplier_portal_incident_workbook.xlsx
