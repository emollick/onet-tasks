Diane,

The review sheet and the filter script are ready. All 159 messages have a decision:

| Decision | Messages |
|---|---|
| RELEASE | 57 |
| DELETE | 52 |
| LEAVE | 45 |
| NONE (already released 9/14) | 3 |
| REFER to Margaret | 2 |

**Time-sensitive**
- **Margaret:** Arroyo Equipment Rental and Sonoita Water Treatment both sent bank changes. They are at the top of the sheet and on their own tab, with the phone numbers on file. Crystal asked for the Arroyo one so she could update their details before the next check run, so she needs to hold off until Margaret has called.
- **PayDraw lien waiver (draw 6, job 2607):** Margaret needs it signed by Wednesday. Kai should release it first.

**The script** makes 20 changes, and each number matches the Filter change column in the sheet.
- **Nine changes stop the repeat holds:** BidTrellis, PlanVault, Desertaire quotes, Old Pueblo invoices, Trailhead, Rincon Valley Metals, Marilyn's home address, and zip files from Linden & Ames and Vega Alta.
- **Eleven are blocks:** five lookalike domains, two forged-address pairs, and four phishing addresses for 90 days.
- **It only adds entries.** Nothing existing is changed, and it is safe to run twice. I tested it against simulated Exchange commands, not your tenant.

**What will still get held**
- **PayDraw:** Microsoft marked it high confidence phish, which the standard says we can't allow by an entry. Both messages are marked Submit to Microsoft. When Kai submits them, he should not add an allow entry.
- **Cholla Bend:** Lars asked for a whitelist, but they aren't in the register. Both emails are released, with no filter change.
- **Job applicants:** Tamika asked us to allow gmail.com, which the standard rules out. Four applications are released. A fifth only links to a resume, so it stays held.
- **Catalina updater:** It's an .exe, so it is never released. Ingrid needs Catalina to use the file drop before Thursday's PM.

I added a tab of suggested ticket answers for Kai. Some say the filter is already fixed, so those are marked to send only after your 6:00 run.

Files are in output/:
- quarantine_review_2026-09-21.xlsx
- filter_changes_2026-09-21.ps1
