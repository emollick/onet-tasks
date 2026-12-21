Agnieszka,

Your database, the monitoring and the memo are ready. I built everything on a test copy set up like your server, sent it a full day of readings from all 56 wells, and restored it from a backup. It has not been run on your own server yet.

- **Disk at the end of 2029:** about 81 percent full. This assumes loads level off at 1,400 a day.
- **Photos:** every photo stays on screen until about mid-2028, then the oldest months start to leave. At the end of 2029 you would still see about the last 11 months. It never goes under six, and every photo is kept on the NAS.
- **The slow board:** an Excel sheet on the front-office PC was left partway through reading a list, which kept the database from cleaning up after itself. The new server disconnects anything like that after ten minutes, so you can stop the Monday restarts.
- **Texts in June:** you would have had two.
  - **Saturday, June 13, 9:55 PM:** backups to the NAS had stopped, and they stayed stopped until Monday morning.
  - **Thursday, June 25, 2:25 PM:** the database wasn't answering. I'm inferring this one from an 80-minute gap in Duane's readings.
- **If the server died:** you would lose about five minutes of tickets. Getting running again would take most of a day, because there is no spare machine.

**What can't slip before September 1:**
- **Duane:** take a full backup as soon as the database is built. Until he does, nothing on the NAS can be restored.
- **Duane and Robert:** test one gateway early, by August 7. The old gateways may not be able to log in to the new version without a small fix, which is in Duane's notes.

**Two decisions for you by August 28:**
1. Who acts on a night text when Duane is at the lake?
2. Where should a second copy of the older photos live? Once a photo leaves the screen, the NAS has the only one, and your contract says to keep it 36 months.

The memo has the full list, with names and dates. Please pass `README_for_Duane.txt` to Duane. It has the run order, the daily jobs and how to restore. `app_changes_for_James.sql` goes to James, who needs it before his August 14 freeze.

Thank you for the coffee offer.

Everything is in `output/`:
- Memo_Bistineau_database.docx
- README_for_Duane.txt
- app_changes_for_James.sql
- build/
- monitoring/
- scheduled/
