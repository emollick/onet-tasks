Jacqueline,

`build-tree.sh`, `path-map.csv` (all 172 items) and `directory-standard.docx` (8 pages) are ready.

**What I decided**
- **Orders:** each order has one folder for as long as LabStream can amend it. It then moves once, to a directory for its retention class and year of last issue, which is the directory Opal signs for.
- **Gem Flats:** the 38 orders on hold have their own tree, outside anything on a form.
- **Malia:** five years of reports, EDD and COC files are on the fast disk. Level IV packages stay there for two years after first issue. Five years of packages would be 1,304 GB, and the whole disk may hold 1,200.
- **Space:** on 31 December 2026 the fast disk is 70.4 percent full and the archive 73.4 percent.
- **Marisol:** she keeps `storage_key`.
- **Cheryl:** no plugin updates from the dashboard.
- **SFTP partners:** none of them has to change anything. The logins xf-simcoe and xf-test get no directory.

**What needs you**
1. **LabStream remembers the old file locations.** Without a fix, no order logged before the move could be amended. My fix is to acknowledge every open order again, but the spec does not say LabStream accepts a second acknowledgement. Ben has to test one order by 23 January. The test and the fallback are in the standard.
2. **Two pieces of work for our team.**
   - By 26 January: a list giving each of the 597,878 orders its new directory. The path map gives only the rule.
   - By 1 March: the monthly job that moves locked orders. Without it the fast disk ends the year at 82 percent.
3. **A database dump has been open to the web on trweb01 since March 2024** (`dump-20240318.sql.gz`). Have the access logs searched before the wipe on 27 February. The password files were readable by every login, so those passwords must change.
4. **The reply to Cheryl promises plugin updates within one working day.** That commits your team, so change it if you disagree.
5. **The edd site shows no GitLab repository in the inventory**, and `/srv/www` is in no backup. It has to go into GitLab before the 31st.

**What I tested**
- **Script:** I built the tree under a prefix and in a mock-up of the real mounts. The second run changed nothing.
- **nginx:** the lines ran against the tree.
- **Not tested:** I had no SELinux, sshd, php-fpm or real NAS here. trtest09 covers the first three. The NAS and enforcing SELinux are first met on trweb02.

My other assumptions are in section 6, the appendix and the path-map notes.
