Robert,

The new Doc Type list and the import file for Jack are ready. It has 8 groups and 48 types, inside your limit of 8 and 50, with full-word names except RFI and ASI.

**Old values:** There are 206 once upper/lower case and stray spaces are ignored, and all of them are mapped. I ran the mapping against all 2,665 files in Monday's export using Jack's top-to-bottom rule. I haven't tested the files in his loader.

**Files to open:** 31 go to REVIEW. These are names like "scan0012.pdf", "Doc1.docx", "Final Report.pdf" and three called just "Warranty". To list them, look for REVIEW in the New Type column of the Crosswalk. Some REVIEW rows show 0 files; they only catch new files added before Monday.

**Searches:** Every document word that came back with zero now leads to a type. I skipped office items (W-9, timesheet, PTO form and so on) and misspelled client names.

**Please check these with the leads:**
- **"Bulletin"** goes to ASI. If your people use it for bid-phase changes, it belongs on Addendum.
- **"Subcontract"** goes to Subconsultant Agreement, not to anything between the contractor and its subs.
- **"Inspection"** brings up Field Observation Report, but the word isn't in the name or definition, as Lucas asked.
- **"Warranty", "contract" and "report"** are not synonyms, because each fits more than one type and Jack allows only one.

**For Jack:**
- The Terms sheet has a row for each group with Type left blank, matching the CSV. If his script expects only types there, he can skip the 8 shaded rows.
- Files whose old value was Draft, Final or Superseded get that Status, including the ones that go to REVIEW. None of them had a Status before, so nothing is overwritten.
- If people type new Doc Type values before the 16th, those won't be in the Crosswalk. He should compare against a fresh export just before he loads.

Files are in output/:
- DocType_Taxonomy.xlsx
- DocType_TermSet_Import.csv

Anna
