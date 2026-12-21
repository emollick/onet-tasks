Denise,

The standard, the abbreviation workbook and the closed request log are ready for your Monday signature. Your approval date is blank.

**Version:** it's 3.0, effective November 2. Section 2 calls for a whole number when something built correctly under the old release no longer meets the new one. The datetime and monthly table rules both do that.

**The 20 requests:** 13 approved, 3 approved with a change, 2 declined, 1 deferred (plain English view names, back in January) and 1 already covered (subject codes in view names).

**Zachary's 40 terms:** 23 are in as he asked, 4 are in with a different abbreviation, 7 were already on the list, and 6 are declined.
- **Changed:** commercial is `cmrcl`, dimensional is `dmnsl`, express is `exprs` and surcharge is `srchg`. The first three were taken, and `srchg` is the more common form in our columns. He may push back on `dim`, but it is already the dimension table prefix.
- **Declined:** label, peak, width and zone are short enough to spell out. Address correction is built from its two words. Incentive means discount here, so it goes on the Do not use tab.

**For Lars:** the examples and checklist match the new rules. Appendix C gives him all 29 parcel names with data types.

**Appendix B:** it now has 48 lines. I added 41 from Joseph's export and took off the two for `fact_frt_bill_old`, which was dropped in August. Nothing is renamed.

**Judgment calls to check before you sign**
- **Vowels:** 9.5 says to drop them, but I accepted a few of Zachary's that keep one, such as `consl`, `decl` and `publ`. The list already has many like that, such as `alloc` and `calc`.
- **Name order:** 6.1 now says where `utc`, `local`, `txn` and `last4` sit in a column name. The review's decisions needed that, but the notes don't spell it out.
- **Dates:** I used October 16 as the prepared date and as the decision date for the abbreviation requests. Change it if you want another.

**One question for Zachary before November 2:** is the parcel shipper account number the same thing as `acct_nbr` in `brdg_clnt_carr`? If so, 6.3 says it should have the same name. I used `shpr_acct_nbr`, following his description.

Files are in output/:
- DW_Naming_Standard_v3.0.docx
- DW_Abbreviations_v3.0.xlsx
- Standards_Change_Requests_2026Q3.xlsx
