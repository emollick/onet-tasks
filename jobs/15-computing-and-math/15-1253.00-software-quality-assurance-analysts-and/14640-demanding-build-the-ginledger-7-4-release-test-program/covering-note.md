Priya, all three are ready: the test program, the SQL checks and Heather's one-page note. The program has 59 cases and fits Kavita's times.

**Elijah's draft 3 script isn't safe to run on Sandy Bayou's file.** I ran it on the 12 January copy, and it:
- flags all 246 posted settlements for recalculation
- drops a cent on 66 of them
- loses the delivery date on 19 handheld loads
- leaves ten accounts with no operator share
- leaves the bank file, landlord statement, payables summary and patronage base on 7.3 figures

If it arrived unchanged on the 20th, I'd advise no-go, and Heather's note says so. The fixes are short and are on the "Script draft 3" sheet, so please pass that to Elijah now.

**Please ask Charlotte three things:**
- **Hold her postings until the 26th.** Anything posted now is final at 7.3 figures. If someone can't wait, S25-0217 and S25-0253 come out the same either way.
- **No voids or split changes before the 26th.** Either one would move the figures we test against.
- **Expect one surprise.** Rome Road Planting Co. (S25-0272) goes from $28.17 due to owing $43.93. That is right under the new rules.

**The 26 open settlements** come to $7,204.31, up from $6,481.69. I worked them out two separate ways and they agree to the cent.

**Two bugs need different settlements for retest.** S25-0246 (GL-3216) and S25-0222 (GL-3202) come out differently under 7.4 and no longer show the old faults. I chose others that do.

**For Hassan:** 15 of his 52 library cases change. I also need his `handheld_test25.csv`, which wasn't in the folder. Someone must also build a small bad-rows file before Thursday the 22nd; the rows are on the "Test data" sheet.

**What I couldn't check:** I haven't seen the 7.4 program. I tried the SQL checks on draft 3 and on a corrected copy I made myself. They print nothing on the corrected copy once it's recalculated. Before Recalculate, they correctly show 24 settlements waiting. None of our documents say what 7.4 does with bad shares, prices or handheld rows, so I assumed "not saved, message shown".

On Saturday at the gin, nobody should post a settlement or create a bank file. Growers would get texts, and the bank picks files up within 15 minutes.

Yes to coffee. 😊

Files are in output/:
- GL74_test_program.xlsx
- gl74_checks.sql
- GL74_note.docx
