Rachel,

The deploy script, backout script and tag register for CUST_MART are ready. They cover all 18 tables, 3 views and 325 columns.

**Checks:** I replayed both scripts against the 2/9 extracts. The deploy result matches the register on every tag, and the backout returns the schema to its starting tags. Every value is on the allowed list. I had no Snowflake connection, so please have the release team run both scripts in non-production before the 19th.

**Check query:** It's the last statement in the deploy script, and every row should say OK. It also shows CHECK if a column was added after 2/9 or if GOV_TAG_ADMIN can't see the tables.

**For Delia before Monday**
- **Social Security numbers:** 14 of the bank underwriter notes (`FACT_CREDIT_APP.UW_NOTES_TXT`) match a Social Security number pattern.
- **Card numbers:** 2 of the pharmacy notes (`FACT_PET_RX_ORDER.PHARM_NOTE_TXT`) match a payment card pattern.
- **Both columns are tagged RESTRICTED.** Tagging doesn't remove or mask the numbers, so someone needs to look at those rows.

**For stewards to confirm**
- **`DIM_CUSTOMER` owner:** This changes from MKT_DIGITAL to MKT_LOYALTY, following Christina's intake. The register has no column for the old owner, so Ebony should be told.
- **`DIM_HOUSEHOLD` retention:** Christina said 24 months under the vendor contract. The standard rounds that up to R3Y. If the contract says the data must be deleted at 24 months, the tag overstates what we're allowed to keep.
- **Other retention periods:** Seven more tables were rounded up the same way: points balance, credit applications, credit accounts, pets, pet prescriptions, farm exemptions and surveys.
- **`FACT_CONSENT_EVENT` source:** I used WEB_COMMERCE for the web preference center, which supplies about 85% of the rows. Delia should confirm that is the right system.

**Judgment calls**
- **Tier name in `V_CUSTOMER_360`:** It's PUBLIC because the standard says a view column takes its base column's tag. Delia may question that, since here it sits beside a named customer.
- **`V_CREDIT_APP_SUMMARY_MTH`:** Its totals and averages are INTERNAL because every row covers at least 10 people. The averages skip blanks, so one could rest on fewer than 10 scores or incomes.

**Backout:** It restores the 25 live PII_FLAG values and both earlier DATA_OWNER values. It leaves out three extract rows for `TMP_CUST_DEDUP_2024`, which was dropped in 2024.

In the register, a blank RETENTION_CLASS or PII_CATEGORY means no tag is set. If a steward changes anything at sign-off, both scripts and the register need to be reissued together.

Tyler

Files are in /work/output:
- V2026.02.3__tag_cust_mart.sql
- U2026.02.3__tag_cust_mart.sql
- CUST_MART_tag_register.xlsx
