Kathryn, the standard (Word, six pages with the approval page) and the go/no-go scorecard (Excel, prints on one page) are ready for Olga and Lawrence. The scorecard has the 7.10 dates and pilot branches filled in. The results are blank.

**For Lawrence:** there are fifteen checks, each a yes/no or a number with a name against it. They would have stopped all four releases we had to chase.
- **7.3:** it would have passed the meeting. It is stopped only because the build number is checked again on the morning of wave 1.
- **Held for nothing:** 6.6, 6.8 and 6.9, out of the ten that went fine.
- **The limits:** I set them from these same releases, so catching all four is partly by design. The sync and crash limits rest on 7.0 alone.

**7.10 can't wait for December 1.** Testing finishes November 19 and the pilot starts November 20.
- **Must-have test cases:** five are now required. I can only confirm that the nine-hour offline one exists. Please check for cold product, tax-exempt split-tank, backing out of the leak check, and every printer model.
- **Pilot trucks:** Cheyenne, Walden and Sidney need to start comparing tickets with the meter register on day one.
- **Rollback:** Paul needs to try going back to the old version from the 7.10 build before December 3.
- **Open defects:** RH-2993 (Nebraska deposit tax) would stop 7.10, and it can't be waived. RH-3009 (login timeout closes an unsaved ticket) looks like an S1 under the new definitions.

**My calls, please confirm:**
- Each pilot truck compares at least one ticket a day with its meter.
- Any build change means rerunning the critical path and the cases for what changed, retrying the rollback, and half a day on trucks. Wording-only changes skip the truck time.
- Hotfixes get that same retest, but skip the Friday, holiday and month-end limits.
- An unexplained pilot ticket holds the next wave during rollout too.
- Signers can name a stand-in, except on waivers.

**Questions**
1. For Paul: do build numbers always change when the code does? In seven releases the defect log shows a fix made during the pilot, but the build number stayed the same. If those were new builds, we would have held six good releases for nothing, not three.
2. For Olga and Lisa: should a doubled or missing pilot ticket be waivable? Lisa listed only gallons, price and tax, and the leak check, so as written it is, with both signatures. After September you may want it on the "never" list.

The sheets are locked without a password so nobody overwrites a formula by accident.

Files are in output/:
- FS-QA-012_RouteHand_Release_Readiness_Standard.docx
- RouteHand_GoNoGo_Scorecard.xlsx
