Hi Kimberly,

The ash program model and data dictionary are ready, both v0.1. There are 18 new entities next to core, and no core table has to change.

To check the model, I built it in a scratch database and loaded your spreadsheet. The row counts match the dictionary, and every figure in Rachel's Harmon Lake 2025 summary came out the same, including the class and zone tables.

**I need two dates from you before Jin loads the data.** Stump work orders WO-25-02 and WO-26-04 have no date in the spreadsheet, and the date decides which price applies. The stump prices you entered fit if WO-25-02 is dated September 30, 2025 or earlier and WO-26-04 is dated October 1, 2025 or later. Jin can build the tables without them.

**Please check these choices:**
- **Dose rounding:** When a dose lands exactly on a half, your spreadsheet rounds to the even number, so 60.5 mL becomes 60. I kept that so the database matches the treatment rows on file. Ordinary rounding up would put 11 of the 200 treatments off by 1 mL. Gerald or Christian should confirm it.
- **Agreed prices:** Four removals cost more than the contract rate, so they load as agreed prices: HL-1641, HL-1426, HL-1358 and HL-0676. The note on HL-1641 says only "backyard side, crane", so please confirm that price was agreed.
- **EAB signs:** I added a yes/no for whether signs were recorded on a visit. Without it, the 303 older assessments would look as if no signs were seen.
- **Keeping treatment records:** We keep these 7 years, but core keeps trees and sites only while the city is under contract. If a city leaves, its treated trees and their sites have to stay until the 7 years are up.

**My assumptions**, also listed on the Cover tab:
- Product lots and license numbers are kept for good.
- You maintain the DBH classes, and you wipe sponsor details when they are due.
- The stewards for the new entities are only proposals.

Both files are dated May 15 and list Igor as modeler. Version 1.0 follows your sign-off.

Files are in output/:
- ash_program_model_v0.1.pdf
- ash_program_data_dictionary_v0.1.xlsx
