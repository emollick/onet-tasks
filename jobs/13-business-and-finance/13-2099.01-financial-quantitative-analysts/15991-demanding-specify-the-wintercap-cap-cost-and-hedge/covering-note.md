I've prepared the model specification for the Committee (Word, 9 pages against the MS-07 limit of 12) and the supporting workbook (Excel). Neither gives a fee or hedge quantity for 2026-27. Dollar figures marked "test season" only compare designs.

**What changes from v0.3**
- **Run dates:** the model runs on 15 June, weekly to 30 September, then monthly. The draft ran on 1 October, after the fee and cap were fixed.
- **Hedge ratio:** 1.00, not 0.755. The rack file's date changed meaning in September 2020, from the day a price took effect to the day it was published. With the dates aligned, rack prices follow HO futures one for one.
- **Enrolment:** it is now tied to price. More customers enrol when futures rise after June, and ignoring that understates average credits by about a quarter.
- **Gallons:** about half of automatic-delivery homes now burn oil mainly in cold weather, most likely because of heat pumps. The new equation misses next-season gallons by 4.3%, against 9.9% for the draft.
- **Parameters:** 11, against a limit of 12. The draft had 20.

**Decisions for the Committee**
1. **Does the Board also want a limit on all-in cost?** The $1.5 million limit leaves out what the options cost. In the test season's 1-in-20 winter, a full October purchase shows $0.7 million on the Board's measure but $7.3 million all-in. The proposed weekly rule, starting in June, brings the all-in figure to $3.5 million. It has a cost: over past seasons it would have totalled about $2.5 million more than buying in October.
2. **Can the closed-account extract (DR-10) start right after 26 March?** The Cardinal system is switched off on 30 June and its backups are then destroyed.
3. **Is the data plan approved?** It funds five requests for $53,000 and 33 developer days, leaving $62,000 unspent. Tank monitors are not funded: credits are paid on gallons delivered, and perfect gallons data would move the Board figure by only about $1,000. The specification answers Amanda's note directly.

**Check before filing**
- **The 1-in-20 figure:** eleven seasons cannot prove it. The specification says how far Wanda can lean on it.
- **Past hedges:** strikes and premiums are not on file, so the replays assume strikes at the cap and today's volatility. Albert may have the real ones.
- **Premium and fee:** the premium has always been $0.25, so its effect on enrolment can't be estimated, and the fee's effect can't be separated out either.
- **My assumptions:** Noah's build time sits outside the 45 developer days. The July 2018 jump in the No. 2 rack price reflects the change to low-sulfur oil.
- **Not yet independently checked:** the simulation results come from my prototype. The workbook has a worked case and target totals for Noah to match.

Files are in output/:
- WinterCap_Model_Specification_v1.0.docx
- WinterCap_Model_Supporting_Workbook.xlsx
