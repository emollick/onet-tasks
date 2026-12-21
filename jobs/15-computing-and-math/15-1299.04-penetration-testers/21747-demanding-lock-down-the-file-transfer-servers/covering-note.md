Deepa, the config package and the three-page change note are ready. The package has both nodes' files, `apply.sh`, the way back, a run sheet (`README.txt`) and a list of every change with its reason (`CHANGES.txt`).

**Two things shouldn't wait for the 23rd**
- **Sean's implant is still running on chi-xfer02.** It was still calling 203.0.113.211 every five minutes on 6 August.
  - The `ptsvc` admin account and Sean's two keys are also still there, though his log has them removed on 17 July.
  - Please have all of it pulled now, and check with Sean that the address is still ours.
- **Wabash still has access.** It was terminated on 30 June but has logged in four times since and taken 75 MB. Donna needs to say whether it was owed anything.

**Needed before the window**
- **Christine:** sign the Tri-County exception, dated 23 August to 20 November. If the 90 days start at Thursday's board, they run out on 11 November, three days before the site visit.
- **Wayne:** run `apply.sh check` on both nodes by Wednesday 19 August and send you anything that fails. It changes nothing. Only he and Delia can become root there, so one of them has to run the change.

**For Ngozi:** everything in section 4 still works without Infrastructure.
- sudo now asks for a password, and logins come from the jump hosts only.
- Profile edits use `sudoedit`, and the Elk Grove switch is `plant.sh`.
- The `chown` step is gone.

**For Donna:** no partner has to change anything. From now on, though, a partner's new address or key has to be on the nodes before they switch.

**What I could and couldn't test**
- I ran the scripts, including forced failures and rollback, on rebuilds of both nodes made from the snapshots. The firewall and sudo rules ran for real.
- SSH, FTPS, printing, replication and apt were stand-ins. Wayne's check is the first time the real SSH, FTPS and print programs read these files.
- Our logs don't show whether Lincoln Trail and Great Rivers sign their logins with SHA-1, which will now be refused. I think it's unlikely; their first logins are Monday 24 August.
- One gap against the standard: the backup agent still listens on all addresses, because its settings weren't in the snapshot. The firewall lets only the backup server reach it.

Files are in output/:
- chi-xfer-lockdown.zip
- change-note.docx
