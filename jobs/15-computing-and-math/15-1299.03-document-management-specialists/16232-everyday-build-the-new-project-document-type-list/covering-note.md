Robert,

The new Doc Type list and the import file for Jack are done. I ran the crosswalk against yesterday's export the way Jack describes his script. All 2,665 files matched a row: 2,634 get a type and 31 go to REVIEW.

**The list:** 8 groups and 48 types, built from what the leads decided. The definitions are in plain words and point to the near neighbor where people are likely to mix two up.

**The crosswalk:** 206 old values, once upper/lower case and stray spaces are ignored. 27 of them split by file name. Two of those splits fix problems the leads raised:
- **Change Order:** 11 of the 34 files were really our own added-services amendments, and they now go to Client Agreement Amendment.
- **Submittal and Submittals:** of 130 files, 56 are our reviewed copies and 74 are unreviewed.

**REVIEW:** these 31 files have names like scan0012.pdf, Doc1.docx, Final Report.pdf and Warranty.pdf. They are named in the Notes column, except the single scan filed under "2021".

**Search:** 54 searches came back with zero. 39 were for a kind of document, and each now lands on one type. I skipped 12 office items (W-9, timesheet, PTO form and so on) and 3 misspelled client or project names.

**My calls. Tell me if any are wrong:**
- "Bulletin" goes to ASI, and "subcontract" goes to Subconsultant Agreement.
- "Inspection report" and "site inspection" bring up Field Observation Report, but the word "inspection" isn't in any name or definition.
- "Invoice," "submittal" and "warranty" alone aren't synonyms, because Jack allows a synonym on only one type. Searching those words still finds both types by name.

**For Jack:**
- Don't sort the Crosswalk sheet. The row order matters.
- Group rows on the Terms sheet have an empty Type cell, matching the CSV.
- Two synonyms, "O&M" and "O&M manual", contain an &. Your rule bars it only in group and type names, and people do search "o&m manual". If the loader objects, delete those two.
- The crosswalk covers the library as of November 9. Fill-ins are still on until you load, so please check Monday morning for any new old values. A value that isn't on the sheet has no row.

Files are in output/:
- DocType_Taxonomy.xlsx
- DocType_TermSet_Import.csv

Anna
