**From:** Heather Austin <haustin@hellgatelung.org>
**To:** Kavita Moretti <kmoretti@hellgatelung.org>
**Date:** Tuesday, October 13, 2026, 8:47 AM
**Subject:** RIDGE data quality rules

Hi Kavita,

Hope the long weekend was good. RIDGE opens Monday, November 2 and the REDCap build is done except for the custom data quality rules. Could you write and test those this week? Friday end of day is fine.

Two things back from you:

- **RIDGE_DQ_Rules_v1.0.xlsx**, with the same tabs as your LANTERN workbook. Same house rules too, they're on the Read me tab.
- **RIDGE_DataQualityRules_upload.csv**, so Jacob can load them. The LANTERN one is there for the layout.

The checks should come from the protocol and from what Ben and Kathryn asked for in their email. The dictionary is final, so write to the fields as they are.

Denise keyed 14 dummy participants into dev last week, some tidy and some a mess. She dated everyone from January on so the Week 26 visits would fit. Jacob has the dev server down for the upgrade until next week, so you can't run the rules in REDCap. Run them against her export however you like, and show me which rules fire on which participants. If nothing in her data sets a rule off, make up a case that does.

Jacob will load the file when the server's back and compare his hits with yours.

Attached:

- RIDGE protocol v2.0
- data dictionary, events and form-to-event list from the build
- Denise's export
- the email from Ben and Kathryn
- LANTERN rules workbook and upload file

Thanks! Shout if you want a second pair of eyes before it goes to Jacob.

Heather
