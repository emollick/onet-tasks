Hi Latoya,

My recommendation is **no-go** for 2026.11.2. Four Sev 2 issues are open, and the exit rule doesn't allow any. I ran all 60 cases: 50 passed, 10 failed, and none were blocked or skipped. The workbook is filled in and opens on the Summary tab for your meeting.

**The four Sev 2 issues**
1. **November 30 surcharge is missed.** Parking days that start that day aren't charged the $6 unless drop-off is exactly midnight. The two test stays came out $6.72 and $6.60 too low.
2. **Promo codes also discount the holiday surcharge.** They should come off the daily rate only. The HOLIDAY10 test stay came out $1.98 too low, and CREW20 does the same thing.
3. **Step 2 still says free cancellation up to 24 hours before drop-off.** Everywhere else says 12.
4. **There's no menu at tablet size (768 px).** Neither the menu nor the Menu button shows on any page, so customers can't get to Help.

Six lower issues are also open, four Sev 3 and two Sev 4. Of the three retests, WEB-2188 and WEB-2231 are fixed. WEB-2240 is not, so I reopened it.

**Please check these**
- **Issue 8 isn't from the script.** Ticking a filter on step 1 skips the date checks, and I was able to book a stay with pick-up before drop-off. I rated it Sev 3 because Update results catches the bad dates, but you could argue for Sev 2. I don't know if it was already in 2026.10.3.
- **The price breakdown runs off the screen on phones (issue 5).** I rated it Sev 3 because customers can scroll sideways to see the total. The no-go stands whichever way you rate these two.
- **Help says a late cancellation is charged the first day's rate.** That isn't in the rate sheet or the release notes, so Kimberly should confirm it.

**About the run**
- I used Chrome 158 with the phone and tablet sizes emulated, and drove most of the steps with scripts.
- I checked the screen reader items in Chrome's accessibility data, not with an actual screen reader.
- The Tester and Date columns say Danielle Edwards, November 17, to match your request.

The zip has one screenshot per failed case, plus OFF-01 for issue 8.

Files are in output/:
- Regression_run_2026.11.2.xlsx
- Screenshots_2026.11.2.zip
