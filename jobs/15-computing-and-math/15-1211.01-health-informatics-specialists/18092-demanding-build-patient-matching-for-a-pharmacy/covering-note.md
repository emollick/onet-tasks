Keisha,

The load file, worklist, matching program and Committee memorandum are ready. I recommend that we decline the Northgate rule and use our own matching.

**Results on the January 9 extracts (2,428 Camas profiles)**

| | Northgate rule | Our design |
|---|---|---|
| Linked | 1,100 | 1,338 |
| Known to put prescriptions on the wrong patient | 44 | 0 |
| Known duplicates created | 285 | 0 (42 possible, listed) |
| Allergy screening switched off | 88 patients | 0 |
| Held for review | 0 | 35 |

- **Northgate's "100 percent" pilot:** it checked the same fields the rule matches on, so every link was bound to pass.
- **Accuracy:** I hid the plan numbers, matched without them, then used them to check the links. All 743 links that could be checked were right. That supports an error rate below about 1 in 250. It does not prove the policy's 1 in 10,000, and no test on this conversion could. The memo says so plainly.
- **Review time:** the 35 holds take 34 of the 40 hours. The other six are for overruns and new cases on February 5.
- **Loaded without review:** none of the 42 possible duplicates takes a high-risk medicine at Camas. They need an owner and should be settled by April 9.

I ran the load file against every rejection rule in Northgate's specification, and it passed.

**Please check before January 21**
1. **What happens to the January 23 file?** I assumed it is only staged, and that the February 5 file replaces it with the reviewers' decisions carried over. Carlos needs to confirm this in writing, along with a tested backup.
2. **Are you comfortable with the fallback?** A possible duplicate still undecided on February 6 would load unlocked and be followed up. The eight profiles that appear to hold two patients would stay locked.
3. **Are the owners and dates in the memo right?** They are my suggestions. The most pressing gap is release cover for opening week, when Danielle and Thuy are both on the bench.

Two limits: I set the high-risk medicine list myself, so Danielle should look it over (it is at the top of the program). No patient or store was contacted.

The workbook also has a third sheet, listing nine patients who already had two RxCentral profiles, for merging after opening. Please do not open and save the load file in Excel, because its row order matters.

Emma

Files are in output/:
- camas_patient_load.csv
- review_worklist.xlsx
- camas_match.py
- README_matching_program.md
- committee_memo.docx
