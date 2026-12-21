Roger,

Version 3.0 of the plan is ready for Diana to sign: 18 pages, v2.1's section order, her pull-out sheet as page 1. The signature, signing date and gap due dates are blank.

**Before you leave tonight, if you can:** put a copy of the service portal's `.env` file in the password manager. It takes a few minutes and changes nothing on the server. It's in no backup, and without its key the customers' saved gate and alarm codes are lost for good. If you can't, I'll do it tomorrow.

**What Diana will see against her targets**

| Site | If Dallas is lost | Target | Gaps |
|---|---|---|---|
| Store | 3 h 35 min | 4 h | Data loss is normally about 32 min against 1 hour. Two missed runs on August 5 made it 1 h 32 min. |
| Portal | 7 h 05 min, only with the `.env` file | 8 h | It could lose 24 hours of tickets and photos; the target is 4. |
| www | 7 h 40 min | 24 h | Meets its targets, with nothing to spare on data. |
| Docs | 8 h 40 min | 3 days | Meets its targets, with nothing to spare on data. |
| Hub | Not affected | 3 days | If the server room is lost, it can't be restored. Its only backup is in that room. |

- **Times:** the Dallas figures are your June times plus DNS. The one-site and one-server times are added up from the same pieces, and the plan says they are untested.
- **Last year's gaps:** two are closed. The off-site one is closed for store, www and docs, but still open for the hub, which lost its USB copy on June 30.
- **Failure emails:** they go only to you, so while you're away someone has to check the backups by hand. Section 5.2 shows how.

**Please check these, since they aren't in your notes:**
- Stopping cron on a rebuilt server, so a half-built one isn't backed up as "latest".
- WordPress normally drops the closed sign after 10 minutes.
- Checking the database address in the settings files after a move to Atlanta.
- Lowering the DNS TTL at the start of a Dallas loss.
- Making a new portal key if the old one is gone. This is the standard Laravel command, never tried here.

**Questions for you**
1. Where are the test customer logins and the Corduroy test card kept? They aren't on the key list, and the checks need them.
2. Where are the two old USB drives? They may hold the only hub copy outside the building, from June at best.
3. Can Liam's laptop run the playbooks? The plan assumes it can. He also isn't on the caller lists for Coldbrook or GitHub.

I dated the plan August 13, listed myself as preparer, and left out Bayou Fiber because the office line belongs in Liam's plan.

The plan is at `output/IT-014_Web_Backup_and_Recovery_Plan_v3.0.docx`. Safe travels, and I'll hold you to the Wayside truck.

Josiah
