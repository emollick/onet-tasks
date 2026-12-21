I've built `sftp02-build.zip`. Marcus unzips it and runs `bash sftp02-build/build.sh` as root. It asks nothing, and it's done when the last lines say "FINISHED. Every check passed." If it stops, it says why, and he can run it again. It won't touch a data disk that isn't blank. `unzip` isn't in his capture, so if it's missing, `python3 -m zipfile -e sftp02-build.zip .` does the same.

**What I tested:** I ran the build on a simulated MCA-SFTP02, using the same OpenSSH (9.6) and nftables versions.
- All 17 active partners got in with stand-in keys, only from their own addresses. Both Hold accounts were refused.
- Norte's old signature works for Norte only.
- File rights held in both directions.
- Broken-off runs recovered, and disks with data on them were left alone.

**What I couldn't test:** LVM, the XFS quotas, rsyslog with AppArmor, and a real boot were only stand-ins here. The script checks their settings on the server, but not that a full quota actually blocks an upload.

**Please arrange:**
1. **Thursday night:** Marcus reboots afterwards and runs the script once more. That repeats every check after a real boot.
2. **Friday:** EDI logs in as svc-edi from MCA-EDI01 and moves a file each way, and someone confirms the log lines reach the collector. Real partner logins can't be tried before Saturday, because only the partners have their private keys.
3. **Saturday's reload:** EDI shouldn't keep the original file dates. The purge goes by file date, so old files would be deleted at 02:15 on Sunday.

**What Priya should know:**
- There are two SSH services, one for partners and one for management. This OpenSSH version ignores the 15-minute idle limit when it's set per account, and svc-edi must not have it.
- Neither partners nor svc-edi can create subfolders, because the spec's rights table doesn't list it. If any partner does that today, I need to know before Saturday.
- Partners will see a small, locked `dev` folder next to inbound and outbound. File logging needs it.
- svc-edi could also place new files in inbound. Linux can't allow renaming there without it.
- Norte's exception doesn't switch itself off on 31 December. Someone has to remove that block from `sshd_config`.

The steps for bringing a Hold partner back are at the top of `etc/sftp/partners.conf`.
