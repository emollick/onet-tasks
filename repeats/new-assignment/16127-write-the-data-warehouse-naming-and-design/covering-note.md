Dear Ms. Jordan,

Version 2.0 of the standard and its companion workbook are ready to circulate on March 20. The points the group left to the Cooperative are written as settled rules. A rule that carries out a decision from your minutes shows its number (D1 to D17), and a rule without one is the Cooperative's.

The standard follows the order of item 7 and draws its right and wrong examples from our own tables. Annex A gives Mr. Papadakis's team 12 checks to run before handing a table over, and Annex B is a worked example. The workbook covers all 23 tables, the one view and their 290 columns. In 132 of those columns the values themselves change in the move, and each says how.

I created the new tables, without live data, on a test PostgreSQL 16 database. The names, data types and checks all worked.

**Choices the members may wish to look at before the vote**
- **Abbreviations:** the list has only two entries, org and gl. With every other word spelled out, all the names fit in 30 characters.
- **Identifiers:** promotion codes, ticket type codes and membership level codes now end in `_id`, because each picks out one record in a source system.
- **Gift memberships:** these become `bought_as_present_flag`, because the group kept "gift" for money or property given.
- **Household shares:** these stay as shares that add to 1 and are not turned into percentages.
- **Old-name views:** these show the new values, so reports that test for key 0 or for Y/N must be changed before the move. Two fractions are converted back, so that old reports are not wrong by a factor of 100.
- **Figures I set myself:** the work area is cleared on Sundays at 10:00 p.m. A summary stays a view unless it takes more than 30 seconds to open.

**Points the inventory does not settle**

These do not hold up adoption, but the Cooperative must settle them before the June move:
- It does not say whether the "day sent" for emails follows UTC or Detroit time. The workbook requires the Detroit day.
- It does not explain the sales channel code GR.
- It does not show whether any stored money values carry fractions of a cent. Any that do will be rounded and listed.

The files are in output/:
- BPASC_DW_Standard_v2.0.docx
- BPASC_DW_Standard_v2.0_Workbook.xlsx
