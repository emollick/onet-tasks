Jeanette,

The database, the partner copy, the build script and the board memo (four pages) are done.

**Your four answers**
1. **Living trees:** there were 690 on December 31, 2023 and 694 on September 30, 2026. The memo has the count by site. Kenilworth did not double; it went from 148 to 188.
2. **Genetically different elms alive:** 78. DNA confirms 76, and PET-073 and PET-074 are not tested yet. Five "survivors" turned out to be second copies of elms we already had.
3. **Tolerant clones:** 10. They are Valley Forge, PET-034, Jefferson, SV-05, New Harmony, SV-03, PET-031, PET-026, PET-012 and Princeton. Ramets, trial years and averages are in the memo.
4. **Trees for the city:** 114, with tag numbers in the memo. Our agreements would allow 132, but I held back 18 that Silvia infected with live Dutch elm disease in 2025.

**Before anyone loads a truck**
- George must go by the tag list, not the labels. Going by the labels would have sent 18 trees the Shenandoah or Champlain agreement forbids, plus two that are really Siberian elm rootstock.
- Twelve of those 18 are cross C2021-03. DNA shows the pollen was SV-04, so they need the Shenandoah Cooperative's consent.
- Tags 0775, 0778 and 0779 are on the list but should be DNA tested before they leave.

**Before you send Yolanda her copy**
- It leaves out phone numbers, staff names, letters, and the location of any tree whose owner said no or never answered.
- It does include 10 private home addresses whose owners said yes. Are you comfortable with those going to the other elm groups?

**Calls for Silvia to confirm**
- **2021 trial:** I did not count it, because even the susceptible controls stayed healthy. Counting it would add PET-019 and SV-06 to the tolerant list.
- **Trees killed by the disease before their one-year reading:** I scored these as 100% dieback. Otherwise PET-038 would pass.
- **2025 pot trial:** I counted it, though it used half the usual dose on younger trees. Jefferson needs it to qualify.

**Using it from here:** enter new records in the database, not the old workbook. The memo explains how to change the date for next year's answers. `python3 build_elms.py` rebuilds both files from the originals, and it refuses to overwrite a database someone has since edited. To make a fresh partner copy later, add `--partner-only`.

Files are in output/:
- elms.sqlite
- elms_partner.sqlite
- build_elms.py
- elm_database_memo.docx
