**From:** Rachel Bennett, Manager, Enterprise Data Warehouse <rbennett@stonefencefarm.com>
**To:** Tyler Alvarez <talvarez@stonefencefarm.com>
**Date:** Tuesday, February 10, 2026, 8:42 AM
**Subject:** CUST_MART tags for release 2026.02.3

Tyler,

CUST_MART is the next schema to go onto the tagging standard, DG-014. It ships in release 2026.02.3 on Thursday, February 19. Please build the release files for it.

I need three files:

1. `V2026.02.3__tag_cust_mart.sql`, the deploy script
2. `U2026.02.3__tag_cust_mart.sql`, the backout script
3. `CUST_MART_tag_register.xlsx`, the tag register

Cover all 18 tables and 3 views, and every column in them. Section 5 of the standard gives the layout for each file, and Appendix A has a piece of the INV_MART script to match. The scripts and the register have to agree with each other.

What's attached:

- DG-014 v2.1, the standard
- `governance_tags.sql`, the tags and allowed values as they stand in production
- `cust_mart_columns_20260209.csv`, every column in the schema
- `cust_mart_tag_references_20260209.csv`, the tags on it today, mostly from the 2024 pilot. This is from ACCOUNT_USAGE.
- `cust_mart_text_profile_20260209.csv`, pattern counts for the text columns
- `cust_mart_views.sql`, the view definitions
- `CUST_MART_steward_intake.xlsx`, what the stewards told us about each object and about the columns we asked them to explain

The pilot tagged columns by searching on their names, so don't carry its answers forward.

Send me all three by end of day Friday the 13th. The register goes to the stewards on Monday for sign-off, and Delia Khoury reads it for Privacy. Most of them don't write SQL, so keep the Basis column short and plain. The release team runs the scripts exactly as you send them.

Thanks,
Rachel

Rachel Bennett
Manager, Enterprise Data Warehouse
Stonefence Farm & Home Supply, Inc., Lexington, KY
