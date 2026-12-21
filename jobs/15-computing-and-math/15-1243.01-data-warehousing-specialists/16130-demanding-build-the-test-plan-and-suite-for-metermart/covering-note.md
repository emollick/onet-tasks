Dear Wanda,

The memo, the test plan, and the test suite with its RC1 results are ready. **RC1 cannot go live on February 2. I recommend Monday, February 23.**

**What I found.** Of 107 tests, 78 pass, 26 fail, and 3 wait for a decision from you. The failures come from eleven defects. Ten could put a wrong figure in front of a client with nothing to show it. The three December nights load correctly, but they contain almost none of the corrections, late changes and gaps where RC1 goes wrong. Estimates can also still set a site's peak, which is what Cranston complained about.

**Why February 23.** Frank's corrections, the 31-hour history reload and the office closings leave no earlier Monday. If the January 30 reload is missed or RC2 fails, the date becomes March 2. That is the last workable date, because QMS stops sending the old file layout after February 28.

**What I need from you**
1. **How should we count readings on the days the clocks change?** I need this by Friday, January 16. The specification expects 96 readings every day, but March 8 will have only 92. As written, every site would print "Data incomplete" for March. Proposed wording is in section 8 of the plan.
2. **Can Frank have the defect list now?** It is `defects.csv` in the zip. The papers are dated January 15 and assume he gets it that day. If he has it by the end of Monday, January 12, and is free all week, RC2 could make the January 16 reload and go-live could be February 9. I would still announce February 23.
3. **Will you ask QMS to keep sending the old layout for a few weeks after February 28?** It would protect the March 2 date.

**Open point for Olga and Frank.** The papers do not say where past meter multipliers will come from for the history reload. `meter.csv` shows only each meter's present version, so this must be settled before January 30.

**What the suite leaves out**
- Five checks, such as the report pack and Excel access, have to be done by hand. They are in the plan for February 3 to 5.
- Opal's pack is carried forward except RG-13, which tested the manual adjustment file we dropped. Five of her cases have new expected values, with reasons in section 4.
- I treated D-21 as in force from your January 8 email, since it is not yet in the log.

The release candidate is unchanged.

Kai

Files are in output/:
- Memo_RC1_Results_and_Go-Live.docx
- MeterMart_3.0_Test_Plan.docx
- MeterMart_3.0_Test_Suite.zip
