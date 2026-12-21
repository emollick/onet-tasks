Lars, version 3.7 of the dictionary and the description script are ready for Noah. The script has not been run: there is no SQL Server here, so please have it run on a test copy before January 26. This is a first draft. I looked over the workbook's layout but did not proofread the wording a second time.

**`SEEDOPS_Data_Dictionary_v3.7.xlsx`**
- The sheets and columns are in the same order as 3.6. The log runs on from CHG-0207 to CHG-0306, 100 rows, each with its authority.
- **New entries:** two terms (Available weight, Total viable percentage), the `inv.LotHold` table, 15 columns and nine codes.
- **Retired:** `BinNo`, `FaxNo` and lot status OLD. `IsOrganic` is Deprecated until R2026.07.
- **Types and nullability:** these were compared with the catalog for every column still in the database, and 12 entries changed.
- **Handover to Abebe:** 33 entries moved from Layla, logged as one row per sheet.
- **November hotfix:** `IsCreditHold` is in, under H2025.11.
- Approved by is blank until Noah signs off.

**`SEEDOPS_descriptions_v3.7.sql`**
- It compares all 154 columns when it runs and changes only those that are missing or different. Against the January 15 extract, that is 21 to add and 21 to update, each marked in the script.
- Those 42 include your backlog, such as `CapacityLb`, `TreatmentCd`, `InertPct`, `SalesRepName` and `CustomerPoNo`.
- If a listed column is not in the database, it stops without changing anything.

**For Noah to check**
1. **Crop year synonym:** "Contract year" is still listed as a synonym for Crop year. The council did not remove it, but it now sits badly with the rule that the signing date makes no difference.
2. **Crop year rule:** I left Derivation Rule blank on the three `CropYear` columns. The release shows a one-time recalculation, not what sets the value on new rows. Jin would know.
3. **Stewards I assumed:** Lauren for `IsCreditHold` and `BolNo`, and Otis for the Biological treatment code and Available weight. Each is the steward of that subject area.
4. **Organic indicator rule:** the rule for `IsOrganic` comes from Jin's comment about the trigger. The trigger's code was not in the files.
