# Configure the new partner SFTP server

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14679

> **O\*NET task:** Configure servers to meet functional specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the configuration files and one build script that turn a bare Linux server into a company's secure file exchange for its trading partners. |
|:---|:---|
| Employer (invented) | Anzalduas Cold Chain Logistics, McAllen, TX |
| To hand over | Zip of server configuration files and a build script |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **37 minutes**, so 96.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 30 minutes, 37 minutes, 42 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 34 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Riley  
> **To:** Kevin Tesfaye  
> **Date:** Tuesday, July 14, 2026, 10:52 AM  
> **Subject:** SFTP02 config, need it by Thursday noon
>
> Kevin,
>
> Between two meetings so this is quick. The VM for the new partner SFTP server (MCA-SFTP02) is up and the OS is on it, nothing else. I need you to do the server configuration so it meets Priya's functional spec. Marcus runs it from the console Thursday night and Joshua moves the public address Saturday morning, so there's no slack after that.
>
> What I want from you is one zip, sftp02-build.zip, with:
>
> - the config files, laid out in folders the way they sit on the server (etc/ssh/..., etc/nftables.conf and so on)
> - one build script, build.sh, that takes the box from where it is now to finished: disk, accounts, keys, folders, quotas, configs in place, services on. Marcus unzips it, runs it as root, and that's it. He shouldn't be typing in partner names or pasting keys. If it dies halfway he needs to be able to run it again without wrecking anything, and it must never wipe a data disk that already has something on it.
>
> Attached:
>
> - Priya's functional spec, v1.2, which I approved Friday
> - her partner register from yesterday, with all the addresses, keys, quotas and so on
> - John's Linux/SSH baseline, rev 6. It applies to whatever the spec doesn't cover
> - what Marcus captured off the box yesterday, so you can see exactly what's there
>
> You can't get on the VM before Thursday, so check what you can on your own machine. The old SFTP host keys are already sitting on the new server in /root/hostkeys. Use those, I don't want 17 partners calling Saturday about a changed key.
>
> No write-up needed, Priya already has the docs. Just comment the files where the next person would wonder why.
>
> Thanks,  
> Teresa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FS-2026-019\_SFTP02\_Functional\_Spec\_v1.2.docx](inputs/FS-2026-019_SFTP02_Functional_Spec_v1.2.docx) · Word document, 40 KB
- [ITS-STD-014\_Linux\_SSH\_Baseline\_rev6.pdf](inputs/ITS-STD-014_Linux_SSH_Baseline_rev6.pdf) · PDF, 6 KB
- [mca-sftp02\_host\_facts\_2026-07-13.txt](inputs/mca-sftp02_host_facts_2026-07-13.txt) · text, 7 KB
- [sftp\_partner\_register\_2026-07-13.xlsx](inputs/sftp_partner_register_2026-07-13.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [sftp02-build.zip](output/sftp02-build.zip) · ZIP archive, 34 KB

Covering note. The graders had it too.

> I've built `sftp02-build.zip`. Marcus unzips it and runs `bash sftp02-build/build.sh` as root. It asks nothing, and it's done when the last lines say "FINISHED. Every check passed." If it stops, it says why, and he can run it again. It won't touch a data disk that isn't blank. `unzip` isn't in his capture, so if it's missing, `python3 -m zipfile -e sftp02-build.zip .` does the same.
>
> **What I tested:** I ran the build on a simulated MCA-SFTP02, using the same OpenSSH (9.6) and nftables versions.
> - All 17 active partners got in with stand-in keys, only from their own addresses. Both Hold accounts were refused.
> - Norte's old signature works for Norte only.
> - File rights held in both directions.
> - Broken-off runs recovered, and disks with data on them were left alone.
>
> **What I couldn't test:** LVM, the XFS quotas, rsyslog with AppArmor, and a real boot were only stand-ins here. The script checks their settings on the server, but not that a full quota actually blocks an upload.
>
> **Please arrange:**
> 1. **Thursday night:** Marcus reboots afterwards and runs the script once more. That repeats every check after a real boot.
> 2. **Friday:** EDI logs in as svc-edi from MCA-EDI01 and moves a file each way, and someone confirms the log lines reach the collector. Real partner logins can't be tried before Saturday, because only the partners have their private keys.
> 3. **Saturday's reload:** EDI shouldn't keep the original file dates. The purge goes by file date, so old files would be deleted at 02:15 on Sunday.
>
> **What Priya should know:**
> - There are two SSH services, one for partners and one for management. This OpenSSH version ignores the 15-minute idle limit when it's set per account, and svc-edi must not have it.
> - Neither partners nor svc-edi can create subfolders, because the spec's rights table doesn't list it. If any partner does that today, I need to know before Saturday.
> - Partners will see a small, locked `dev` folder next to inbound and outbound. File logging needs it.
> - svc-edi could also place new files in inbound. Linux can't allow renaming there without it.
> - Norte's exception doesn't switch itself off on 31 December. Someone has to remove that block from `sshd_config`.
>
> The steps for bringing a Hold partner back are at the top of `etc/sftp/partners.conf`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 37 minutes | 2 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The package follows the specification, register and security baseline. Accounts, keys and addresses match, the configuration files I tested load, and the script refuses non-blank disks, can be rerun safely and checks its own result.
- **Nothing** (counts). Every partner, key, address and quota matches the register. The login and firewall files pass their syntax checks. The script refuses disks that hold data, can be run again safely and checks its own result.
- **Nothing**. The script and settings cover the whole specification, match the partner register exactly, and protect a disk that already holds data. The settings files I loaded were accepted, and the script checks its own result. Marcus can run it Thursday.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The build package does what was asked: accounts, keys, addresses and quotas match the register, and logins, folder rights, logging, clean-up and blank-disk checks worked when tried. No mistakes were found, though storage quotas and the full run could not be tested here.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It handles traps most engineers miss, such as idle timeouts ignored per account, chroot logging blocked by AppArmor, and file permissions as files arrive. | It catches hidden traps, such as the idle limit OpenSSH ignores per user, and the script checks its own result before declaring success. | It avoids traps most engineers would miss, such as idle timeouts, log sockets and blocked logging, and the script checks its own result. |
| What holds it back | Partner addresses sit in two files that must be edited together, and partners will also see a stray dev folder at login. | Partners will see an extra dev folder, and adding or reactivating one means matching edits in several files. | Partner addresses sit in two files and a small dev folder shows in each partner's view, though both are minor and explained. |
| Why this grade | Every key, address and quota matches the register, the script refuses to touch a disk holding data, can be rerun safely, and checks its own result. Most professionals would miss at least one of the hidden traps here. | Marcus can run one command safely, rerun it after a failure, and trust it never to wipe a used disk. Keys, addresses and quotas match the register, and subtle faults most engineers would miss are handled and explained. | Every partner key, address and quota I checked matches the register. The script can be rerun safely, refuses to touch a disk holding data, and tests the finished server. Most professionals would miss several of the subtle points handled here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The package sets up everything requested, matches the partner list and security rules, and stops safely if something is wrong. The confirmed faults concern unlikely later situations and do not affect Thursday's build or Saturday's switch.
- **Nothing** (the middle answer). The package sets up the server as the spec asks: correct partner keys, addresses, limits and firewall, and a script Marcus can run unattended. The remaining faults concern unlikely disk contents, later partner changes and a reboot check.
- **Nothing**. The package sets up the server as specified, with the right partner keys, addresses and limits, and stops if something is wrong. The known gaps concern unlikely or later situations and don't prevent Thursday's run.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Add a check-only option to the build script that tests the server without changing anything, try it out, and tell Marcus to run that straight after the reboot. (20 minutes)
  - Rewrite the reactivation steps so the same edits go into the package's three files as well as the live ones, and correct the notes that point there. (10 minutes)
- **37 minutes** (counts)
  - Give build.sh a check-only option that runs its final checks without remounting or restarting anything, and tell Marcus in the message to use that straight after the reboot. (25 minutes)
  - Rewrite the reactivation steps in partners.conf so the same three edits are also made in the kept build package, and add a matching warning to the build script's header. (12 minutes)
- **42 minutes**
  - Give build.sh a check-only option that runs its final checks without repairing anything, test it, and tell Marcus in the message to use that after the reboot. (30 minutes)
  - Rewrite the reactivation steps in partners.conf so all three edits are also made in the kept build package, and match the reminders in the other files and build.sh header. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message says rebooting and re-running the script "repeats every check after a real boot". The script first remounts the disk and restarts the firewall and services, so anything that failed at boot is quietly fixed and reported as passed. Check before re-running. *(reasoning or advice)*
2. The steps for reactivating a paused partner change only the server's live files. Running the build script again, which its header allows, restores the package's old copies and locks that partner out, while still reporting every check passed. The package copies need the same edit. *(reasoning or advice)*

Slips that would do no harm:

1. The message promises the script won't touch a data disk that isn't blank. On a disk with no recognisable format it only samples, so data between samples is missed and would be overwritten. Unlikely here, since the disk is new, but the limit should be stated. *(fact or figure)*

The verdict: A thorough, accurate server build: accounts, keys, addresses, quotas and firewall all match the register and specification. Its weak spots are re-runs, which hide faults from a reboot and undo a partner's later reactivation, and a slightly overstated promise about blank disks.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It handles traps most engineers would miss, such as idle timeouts, log sockets blocked by AppArmor and overlapping partner addresses, in one safely repeatable script. | It catches traps most engineers would miss, such as the idle limit OpenSSH ignores per account, logging from locked folders, and Norte's old signature. | One unattended, re-runnable script meets nearly the whole spec and handles traps most engineers miss, such as idle timeouts, log confinement and disk safety. |
| What holds it back | Following the steps to reactivate a paused partner, then re-running the script, silently locks that partner out; the suggested post-reboot check can also hide boot failures. | The steps for reactivating a paused partner omit the package copies, so a later re-run locks that partner out while reporting success. | Reactivation steps edit only live files, so a later rebuild silently locks that partner out; the suggested post-reboot check can also hide boot failures. |
| Why this grade | The server build meets the spec closely, uses the right partner keys and protects existing data. Its two real mistakes affect later upkeep and a follow-up check, not Thursday's build or Saturday's switch. | The server should work on Thursday night as specified, with a safe, re-runnable script and honest notes on what was untested. The faults affect a later reactivation and the reboot check, not the cutover itself. | It should work Thursday night as asked, protects existing data, checks itself and says honestly what was not tested. Its two real faults affect later upkeep and the reboot check, and both are easily corrected with a note. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Register vs package: all 19 non-closed accounts match on UID, status, direction, quota, keep days, source addresses and Current key fingerprints. Closed accounts and replaced keys are absent.
- Ran sshd 9.6p1 and nftables in network namespaces with stand-in keys. Active partners logged in from their own addresses (203.0.113.202 and 198.51.100.89 were not set up on my test client).
- Refused as they should be: another partner's address, Hold accounts, partner on the management address, svc-edi from a jump host, admin from a non-jump host, root, unknown addresses.
- ssh-rsa (SHA-1) signature accepted for nortefrz and refused for coastbend. Effective kex, cipher, MAC, host key and login settings match the baseline.
- File rights tested both ways with OpenSSH sftp and paramiko (upload, download, both rename types, delete, 0644 and default mode). All as spec 4.3 and 4.4, and the extra svc-edi upload right is disclosed.
- Shell, exec, PTY and port forwarding are refused for partners.
- Idle limit: a short ChannelTimeout given on the command line closes idle sftp, even with keepalives on. The same setting in a Match block is ignored and 'none' drops the login, as the comments say.
- nftables.conf loads, with the overlapping harvlane and meridvan addresses merged. Default drop on all three chains, and the rules match spec section 5.
- rsyslog: sessions, file operations and bytes are logged through the chroot sockets. With the collector down, 30,000 lines were all kept locally and a disk queue was written. Logrotate works with the right modes.
- Purge: correct cutoffs, Hold accounts included, folders kept, deletions logged.
- Blank-disk check run on a 500 GB sparse image: it passes a blank disk and stops on data at a sampled spot, but passes a disk with data between samples.
- Simulated a build.sh re-run after following the Hold reactivation steps: the partner goes back to Hold.
- Not testable here: LVM, XFS quota enforcement, AppArmor, systemd boot. I read that code and found no fault.

Inspector 2:

- Register against partners.conf: UID, status, direction, quota, keep days and names match for all 19 non-closed accounts. The 3 Closed accounts are left out.
- Keys: every Current key was decoded and its fingerprint matches the register. The key files hold exactly the Current keys, with no Replaced or Closed keys.
- nftables.conf loaded on nft 1.0.9. The source set matches the Active partners, Hold addresses are absent, and the in and out rules match spec 5.2 to 5.4.
- Ran the sshd\_config on OpenSSH 9.6p1 in network namespaces with stand-in keys. Partners got in only from their own address on the DMZ side, admins only from a jump host, and svc-edi only from 10.20.16.45. A login from another partner's address was refused. A Hold account's address could not reach port 22.
- Norte login with ssh-rsa (SHA-1) works. The same signature is refused for agromira.
- Folder rights tested both ways on a real XFS volume with the script's ACLs: upload, download, rename and delete behave as in spec 4.3. Partners cannot write to outbound or the root. Neither side can create subfolders.
- Idle limit with a shortened timeout: idle partner sessions close and active transfers survive. The claims that 9.6 ignores ChannelTimeout in a Match block, and that 'none' breaks login, are both true.
- Shell command, port forwarding and TTY requests as a partner were all refused. Algorithms offered match the baseline.
- rsyslog: chroot sockets work and sftp.log shows account, address, files and bytes. With the collector down, 15,000 lines queued on disk, local logging carried on, and all lines arrived when it returned.
- sftp-purge deletes files older than Keep days, keeps newer ones, leaves the folders and logs each deletion. The logrotate file works.
- The quota check's lsattr pattern matches real output. XFS quota enforcement could not be run here because this kernel lacks it.
- find\_data\_disk run on a 500 GB sparse loop disk: a blank disk is accepted, data at 30 MB is refused, and 150 MB of data placed at 100-250 MB is accepted as blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Accounts: the register has 22 rows. 17 Active (created, can log in), 2 Hold (citrusmte, vinmayo: created with folders, key and quota, login blocked, addresses not in the firewall), 3 Closed (bravotrk, plazacold, westsuncit: not created). Plus svc-edi, UID 5001, GID 5000.
   - The work **agrees**
2. Firewall: the DMZ port 22 allow list holds 21 source entries from the 17 Active partners. Harvest Lane's 192.0.2.70 and .71 lie inside Meridian's 192.0.2.64/27, so an nftables interval set needs auto-merge (or the overlap removed) to load; merged result is 18 ranges. Tested: without auto-merge nft refuses the file.
   - The work **agrees**
3. Keys: 21 Current keys go on (18 for Active partners, with two for gulfpra; 2 for Hold partners; 1 for svc-edi). The 2 Replaced and 2 Closed-account keys stay off. avosierra, citrusmte, keyreslab and palmvpack sent SSH2-format keys that must be converted (ssh-keygen -i). Fingerprints must match the register. Key files are root-owned outside the chroot.
   - The work **agrees**
4. Per-account source limit: each partner key or account is tied to that partner's own addresses (from= option or Match/AllowUsers), because the firewall alone lets any partner's address reach any account.
   - The work **agrees**
5. Norte Frozen Foods: ssh-rsa is added to PubkeyAcceptedAlgorithms only in a Match block for nortefrz. Global list stays ssh-ed25519, rsa-sha2-512, rsa-sha2-256. Tested on OpenSSH 9.6p1: nortefrz logs in with ssh-rsa, others are refused.
   - The work **agrees**
6. Folders: 19 partner folders, root-owned 755 for chroot; 18 inbound and 16 outbound (keyreslab, rdvalbank, temptrace inbound only; txprodins outbound only). A working scheme is inbound partner:edi-svc 2770 and outbound svc-edi:partner 2750, with internal-sftp umasks 0007 and 0027. Any scheme that gives the rights in spec 4.2 to 4.4 is right.
   - The work **agrees**
7. Storage: 450 GB XFS logical volume lv\_sftp in vg\_sftp on /dev/sdb, mounted at /srv/sftp with nodev, nosuid, noexec and project quotas (pquota), since svc-edi owns the outbound files and user quotas would miss them. Hard limits total 365 GB (345 Active plus 20 Hold), which fits. The script must refuse to format a disk that holds data and be safe to run twice.
   - The work **agrees**
8. Settings that must really take effect on this box: PasswordAuthentication no has to win over 50-cloud-init.conf, which says yes and is read first; ssh.socket listens on all addresses until changed; administrators must still use keys in their home directories; file logging from inside the chroot needs a /dev/log socket there, which the enforced rsyslogd AppArmor profile must allow; time zone is changed from UTC to America/Chicago so the 02:15 clean-up runs at local time.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
