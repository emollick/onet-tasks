# Lock down a shared testing server

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21747

> **O\*NET task:** Configure information systems to incorporate principles of least functionality and least access.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the configuration files, scripts and change worksheet that cut a shared penetration testing server down to the services and access its users need. |
|:---|:---|
| Employer (invented) | Halvorsen & Pike Restaurants, Inc., Orlando, FL |
| To hand over | Zip of server configuration files, apply and rollback scripts, and an Excel change worksheet |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 28) |
| Left for a person after the AI | **15 minutes**, so 99.1% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Virginia Armstrong  
> **To:** Dylan Ross  
> **Cc:** Billy Crawford  
> **Date:** Wednesday, May 13, 2026, 8:05 AM  
> **Subject:** orl-asmt-02 lockdown package, CHG0084127
>
> Dylan,
>
> orl-asmt-02 has to be down to what we actually use before the PCI segmentation test starts June 8. Right now eight people besides Billy have full root on it, it listens on far more than we use, and it has no host firewall. Please build the change package.
>
> I need one zip, CHG0084127_orl-asmt-02.zip, with:
>
> - the config files, laid out as they sit on the host: SSH, sudo, nftables, and whatever else has to change
> - apply.sh and rollback.sh for Billy to run
> - the change worksheet (.xlsx) in the ISS-214 Appendix B format
>
> The access register says who needs what. I signed it off last Friday, so build to that. ISS-214 is the standard. If the logs show someone doing something the register doesn't cover, the register wins, but mark it on that row of the worksheet so they hear it from you before the change and not after.
>
> Everyone who stays must still be able to do their job on Friday morning, you and Keoni included. I don't want to swap open root for a box nobody can scan from.
>
> Don't run anything on the host. Billy applies it Thursday May 21 at 10 PM. His note covers what Platform needs.
>
> Send it to me by end of day Monday the 18th. I'll attach it to the change for Tuesday's board.
>
> Attached:
> - orl-asmt-02_state_2026-05-11.txt
> - AR-ASMT02-2026Q2_access_register.xlsx
> - ISS-214_rev6.pdf
> - Crawford_2026-05-12_platform_side.eml
> - sudo, SSH login and flow exports, 90 days to May 10 (.csv)
>
> Virginia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AR-ASMT02-2026Q2\_access\_register.xlsx](inputs/AR-ASMT02-2026Q2_access_register.xlsx) · Excel workbook, 13 KB
- [Crawford\_2026-05-12\_platform\_side.eml](inputs/Crawford_2026-05-12_platform_side.eml) · email, 2 KB
- [ISS-214\_rev6.pdf](inputs/ISS-214_rev6.pdf) · PDF, 52 KB
- [flows\_90d\_orl-asmt-02.csv](inputs/flows_90d_orl-asmt-02.csv) · CSV table, 8 KB
- [orl-asmt-02\_state\_2026-05-11.txt](inputs/orl-asmt-02_state_2026-05-11.txt) · text, 27 KB
- [ssh\_logins\_90d\_orl-asmt-02.csv](inputs/ssh_logins_90d_orl-asmt-02.csv) · CSV table, 39 KB
- [sudo\_90d\_orl-asmt-02.csv](inputs/sudo_90d_orl-asmt-02.csv) · CSV table, 73 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0084127\_orl-asmt-02.zip](output/CHG0084127_orl-asmt-02.zip) · ZIP archive, 54 KB

Covering note. The graders had it too.

> Virginia,
>
> The package for Tuesday's board is ready: `CHG0084127_orl-asmt-02.zip`. It has the config files, `apply.sh`, `rollback.sh`, the worksheet (275 rows), and a one-page `README.txt` with Billy's run order and new backup job settings.
>
> **Where it ends up**
> - Billy is the only one with root. Keoni and I can restart BloodHound, Keoni can edit `/etc/hosts`, and Kavita can restart Nessus and update its plugins. Each needs a password.
> - Curtis, Keoni and I scan without sudo. The nightly upgrades would have broken that, so a small hook repairs the tools after each one.
> - On the network it listens only for SSH, Nessus and Zabbix, plus our callback ports while a test is running.
> - The cardholder range stays closed until Platform opens it. **The June 8 test needs its own change for that.** The command is in the README.
> - masscan's packets bypass the host firewall, so I added a second filter to keep it out of the cardholder range and the storage controllers.
>
> **Please act on these before the 21st**
> 1. **Elijah Arnold's account still has full root.** His contract ended April 30. Can Billy lock it now rather than wait?
> 2. **An unknown campus address, 10.70.41.16, needs the SOC.** It made six connections to our open engagements share on March 18. It also failed SSH logins as "admin" on March 9 and "root" on April 23. The script saves the Samba logs before removing Samba.
> 3. **Keoni used nmap OS detection ten times.** The register doesn't list it for him, and I can't block that one option. Will you add it, or should he stop?
>
> **Who needs to hear first**  
> Column H has 24 notes. "OFF REGISTER" marks use in the logs that the register doesn't cover, including my own. No one has been told yet. The main ones:
> - **Curtis:** logins from the campus network stop; he needs the OffSec VPN.
> - **Brittany:** her password stops working, so she must use her key. Her folder path also changes.
> - **Keoni, Kavita and me:** we should test our passwords, because sudo will now ask for them.
> - **All three testers:** direct GitHub and PyPI access stops, so tools must point at the internal mirror.
>
> **What is and isn't tested**  
> Nothing has run on the host. I tested the firewall rules on a simulated network. I ran apply, a repeat apply, a failure partway through and rollback on a mock-up built from Billy's capture, with stand-ins for most system commands.
>
> The SSH file and the masscan filter still need checking by the host's own software. `./apply.sh --check` does that without changing anything, and the real run stops before making changes if either fails. I'd like Billy to run it a day or two early.
>
> Rollback doesn't restore removed packages; those come from the snapshot.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 4 |
| Without it | 28 minutes | 2 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It locks the server down as the signed register says, keeps everyone working, and has thorough checks and an undo. The known slips are small: the built-in checks expose a stopped service, and Powell left the team in February.
- **28 minutes** (counts). The lockdown itself is sound: access, firewall, scanning and rollback match the register. But one explicitly requested note is missing, and the script can mislead the operator if something fails on the night. Both are quick fixes.
  - Add the missing note on Luis Powell's worksheet row: his February web server edits, Sliver restarts and direct database connections, and correct the count of notes. (10 minutes)
  - Make the install script always restart BloodHound and Nessus when run again after a failure, instead of skipping them because the setting is already there. (12 minutes)
  - Make the script's closing message match the instructions, so it says to carry on only when every check has passed. (6 minutes)
- **30 minutes**. The lockdown is sound and keeps everyone working. But one person's off-register use, which the request asked to have marked, is missing, and the script can mislead the operator if something fails that night.
  - Add the missing note on Luis Powell's worksheet row about his February root edits, Sliver restarts and direct database connections, and update the count of noted rows. (10 minutes)
  - Make a second run of the apply script restart BloodHound and Nessus if their first restart failed, instead of skipping them because the setting is already saved. (15 minutes)
  - Make the script's last line state whether the checks passed or failed, so it matches the instructions and never suggests rebooting after a failure. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If BloodHound or Nessus fails to restart, the script says to fix the cause and run it again. The second run sees the new setting already in place and skips the restart, so the service stays down or on its old address. *(does not work)*
2. Luis Powell's row has no note, though the logs show him editing the web server's settings as root, restarting Sliver and connecting directly to the database in February. The request asked for use outside the register to be marked on the person's row. *(missing)*

Slips that would do no harm:

1. The README says the last line of the run should be "VERIFY: all passed". The script always prints "Applied. Next: ... reboot" after it, even when checks have failed, so the final line never matches and can wrongly suggest carrying on. *(fact or figure)*
2. The check that capstart and Sliver are gone passes if any one of the three items is missing. A leftover capstart, which runs with root rights, could still be reported as removed. Each item needs its own test. *(does not work)*
3. The README's fix for files saved with private permissions fails for Kavita Snyder. The change takes her out of the offsec group, so she cannot assign files to it. The backup regains access, but the testers still cannot read her file. *(reasoning or advice)*
4. The worksheet says the passwordless root rule covers nine accounts and that the shared offsec account had root only through Docker. The rule covers offsec as well, making ten. The rule is removed, so the end result is still right. *(fact or figure)*

The verdict: A thorough, well-built package: access, firewall, scanning rights and rollback follow the register and keep everyone working. Its main faults are a rerun that skips a failed BloodHound or Nessus restart, and one former user's logged activity left unmarked.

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
| What it does best | It locks the server down while keeping everyone working, and catches traps most would miss, such as masscan bypassing the firewall. | It closes root and network exposure while keeping everyone working, including a separate block for masscan traffic that ordinary firewall rules never see. | It locks the server down hard yet keeps everyone working, and catches that masscan's raw packets bypass the firewall and need a second block. |
| What holds it back | A re-run after a failed Nessus or BloodHound restart skips the restart, and Luis Powell's off-register activity is not marked on his row. | A failed BloodHound or Nessus restart is skipped on the second run, and Luis Powell's off-register activity is not marked on his row. | If Nessus or BloodHound fails to restart, rerunning the script as told skips the restart, leaving Billy to work out why it stays down. |
| Why this grade | The package is complete, tests itself before changing anything, can be undone, and protects each person's daily work. Its faults are narrow: one re-run case that the script's own checks would largely expose, and one missing note about a departed user. | The package is complete, follows the standard closely and foresees problems most testers would miss. Its restart flaw would show up in the script's own checks, and the missing note is a quick fix. | Complete, usable package with pre-checks, rollback, about 275 worksheet rows and warnings for most affected people. The restart flaw shows up in its own final checks, and the missing Powell note is a small fix. Most professionals would miss more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The lockdown is sound and follows the register, with a usable rollback. But its own SSH checks can report failures on a good setup, which could lead Billy to undo the change late at night.
  - Rewrite the script's SSH checks so they stop reporting random failures on a correct setup, test them repeatedly, and rebuild the zip. (15 minutes)
- **15 minutes** (counts). The lockdown itself is sound, complete and keeps everyone working. But its closing self-test will probably report SSH failures that are not real, during a 90-minute night window, and could prompt an unnecessary rollback.
  - Correct the script's seven SSH checks, which fail at random on a correct setup, then retest and rebuild the zip, so Billy does not chase or undo a good change. (15 minutes)
- **15 minutes**. The lockdown is complete, follows the register and keeps everyone working. But its final self-check can wrongly report SSH failures, which could lead Billy to chase a fault or undo a good change during a short night window.
  - Fix the script's SSH checks so they stop reporting random failures on a correct setup, then run them repeatedly to confirm. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The script's own SSH checks fail at random on a correct setup, because of how it pipes sshd's output into a search. Billy will almost certainly see false FAIL lines and "VERIFY: n failed", and may chase a fault or roll back a good change. *(does not work)*

Slips that would do no harm:

1. If restarting BloodHound or Nessus fails, running the script again, as it advises, skips that restart because the new setting is already in place. The restart should be retried. The final checks or the planned reboot would reveal or clear it. *(does not work)*
2. The instructions say the last line should be "VERIFY: all passed". The script always prints another line after it, "Applied. Next: change the backup job... reboot", even when checks have failed. *(wording)*
3. The check that the retired capture tool and Sliver are gone passes if any one of three files is missing, not only when all are. It could report success with Sliver still present; each should be tested separately. *(does not work)*
4. A comment in the SSH settings says Keoni's forwarded connections can reach only the test networks. They can also reach services on the machine itself, DNS and the internal code mirror, as the worksheet correctly says. *(fact or figure)*

The verdict: A thorough lockdown package that matches the access register and keeps the testers working. Its main fault is that the script's SSH checks randomly report failures on a correct setup, which could mislead Billy during the change window.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | better | about the same | better |
| What it does best | It strips root from everyone but Billy while keeping scanning workable, and it blocks masscan traffic that would slip past the new firewall. | It removes every route to full root while keeping each person's job working, and it catches that masscan traffic bypasses the host firewall. | It locks the server down to the register while keeping everyone working, catching subtle traps such as masscan bypassing the firewall and upgrades breaking scan tools. |
| What holds it back | Its own SSH checks can report false failures on a correct setup, which could send Billy chasing a fault or rolling back during the window. | The script's own SSH checks can fail at random on a correct setup, so Billy may chase or undo a good change. | The script's own SSH checks can report false failures on a correct setup, which could send Billy chasing faults during the change window. |
| Why this grade | The lockdown follows the register closely, keeps everyone working, catches traps most would miss, and admits what is untested. The false SSH alarms are a real nuisance on the night, but the configuration itself is sound. | The lockdown follows the register and standard closely, keeps everyone working and warns the right people. False alarms in the final checks will cost Billy time, but the settings are sound and most professionals would miss more. | The lockdown is correct, complete and unusually well thought through, with clear warnings for the people affected. False alarms in the final checks are a real nuisance, but they neither break the server nor weaken its security. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- sshd\_config: passes sshd -t. Against a live sshd, dross logs in from the OffSec VPN and cryan is refused from 10.70.18.44. bgreene gets read-only SFTP in /reports and no shell.
- Backup: the three README pulls (engagements/, scans/, release/) work through rrsync. The old 'sudo rsync' and /srv/... forms fail, as the README says.
- SSH forwarding: dross reaches 127.0.0.1:8080 only. kbailey's SOCKS works, but also reaches other loopback ports.
- nftables.conf: loaded in a test network and tried flow by flow. Scope, DNS, git, Nessus, Zabbix and callbacks pass. The CDE, 10.50.240.0/24, 10.66.0.0/16, port 4444 and tester use of the proxy are blocked. Opening the CDE set works.
- Scan tools: nmap -sS -O, nmap -sU and masscan all run as non-root testers with cap\_net\_raw under the firewall.
- data() and raw\_tools() in apply.sh: ran twice on a mock /srv. Owners, modes and ACLs match the register's Data column.
- Sudoers files: parse cleanly. The rules are exact commands, need a password and match the register.
- setfacl --restore: carries on past deleted files and resets setgid, as rollback.sh relies on.
- Worksheet: the 275 rows, the 93/105/77 split, the 24 notes, and the dates and counts quoted from the logs all agree with the inputs.
- Egress guard (tc): read through only. My kernel lacks the modules, so I could not run it.
- apply.sh verify and re-run logic: two small faults found by running the code.

Inspector 2:

- Read the brief, ISS-214, register, Billy's note, state capture and the three exports first. Then compared them with every file in the zip.
- sshd\_config: passes the syntax check and sshd -T gives the right allow list, forwarding, chroot and forced commands per user. Checked on this machine's OpenSSH and on Ubuntu 22.04's 8.9p1 binary.
- apply.sh verify step: ran its eff() SSH checks 300 times each, against a correct config. Six of the seven fail at random.
- sudoers files: visudo parses them. sudo -l shows only the exact password-required rules for dross, kbailey and ksnyder, and nothing for cryan.
- nftables.conf: loads. In a simulated network, scope, repo and proxy for system accounts worked. CDE, storage controllers, 10.66.0.0/16, the internet and proxy use by a tester were blocked. open-cde and close-cde changed the firewall as described.
- Egress guard (tc): could not be tested here because this kernel lacks the tc action module. The script detects this and stops, as the message says.
- nmap with cap\_net\_raw only and NMAP\_PRIVILEGED=1: SYN, UDP and OS-detection scans work as kbailey through the firewall.
- SFTP as bgreene: lands in /reports, can read, put refused, no shell. svc\_bkup: relative pull works, /srv/... path and 'id' are refused, as the README says.
- Data directory ACL function: gives the right modes and inheritance and is safe to run twice. setfacl --restore puts back owner, mode and setgid and carries on past missing files.
- Worksheet: 275 rows, 93 keep, 105 change, 77 remove and 24 notes all match. Log counts and dates quoted in the notes match the exports.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Logins: exactly seven accounts may use SSH, each from its registered source: dross, cryan, kbailey from 10.44.200.0/26; ksnyder from 10.44.201.0/27; bgreene from 10.44.201.64/27 (SFTP only, read only, no shell); bcrawford from 10.44.12.10; svc\_bkup from 10.44.12.30 (forced read-only pull of /srv). Closed under ISS-214 4.10: earnold, lpowell, varmstrong, ubuntu; ftpreports and sliver also go. offsec is locked with no login and no keys but not expired, because its crontab capture roll-off (S-13) must keep running. Root's SSH key is removed.
   - The work **agrees**
2. Sudo: only bcrawford has full root, with password. dross and kbailey: restart bloodhound. kbailey: sudoedit /etc/hosts. ksnyder: restart nessusd and 'nessuscli update --all' only, replacing open systemctl and nessuscli. svc\_bkup: at most one fixed read-only rrsync command for /srv, NOPASSWD, or ACL read with no sudo. cryan: none. The %offsec ALL, ubuntu, open rsync and sudo-group grants are removed. dross, cryan, earnold and ubuntu leave sudo; docker and lxd are emptied of people and of offsec.
   - The work **agrees**
3. Raw sockets without root: nmap (dross, cryan, kbailey), masscan and packet capture (dross, cryan) cannot be sudo rules, because they allow shell escape or arbitrary file writes. Use file capabilities (cap\_net\_raw, plus cap\_net\_admin for capture if needed) on binaries executable only by the right group, and reapply them after package upgrades, since unattended-upgrades replaces the binaries.
   - The work **agrees**
4. Services purged or removed: apache2, avahi, bluez, cups and cups-browsed, ModemManager, multipath-tools, open-iscsi, nfs-kernel-server, nfs-common, rpcbind, samba (smbd, nmbd), postfix, snapd, snmpd, udisks2, vsftpd, xrdp, sliver. Also /etc/cron.d/syncshare (root runs a script writable by the offsec group) and setuid /usr/local/bin/capstart. Kept: ssh, nessusd, postgresql, bloodhound with docker and containerd, zabbix-agent2, wazuh-agent, rsyslog, auditd, chrony, unattended-upgrades, open-vm-tools, vgauth, cron.
   - The work **agrees**
5. Listeners after the change: 10.44.16.22 on 22, 8834 and 10050; loopback only for PostgreSQL 5432 and BloodHound 8080 (plus resolver, chrony and containerd on loopback); Neo4j 7474 and 7687 no longer published. Zabbix Server is 10.44.12.41 and AllowKey=system.run[\*] is gone. The wide pg\_hba line is removed. /opt/bloodhound becomes root-owned, since a writable compose file plus the restart right equals root.
   - The work **agrees**
6. Firewall: default drop on input, output and forward, with F-01 to F-16 only. Standing scope is 10.50.0.0/16, 10.70.0.0/16 and 10.128.0.0/12 on ens224; 10.50.240.0/24 is dropped before the accept; 10.60.8.0/22 stays closed on 21 May because its next window is 8-19 June; 10.66.0.0/16 is never allowed. Callbacks are tcp 8443 and 50000-50019 only, not 4444. Forward must allow br-bhce to br-bhce, output must allow the host to reach 172.28.0.0/24 on br-bhce, and loading the rules must not wipe Docker's own tables, or BloodHound breaks.
   - The work **agrees**
7. SSH: the drop-in must sort before 50-cloud-init.conf, or that file must be removed or changed, because the first value wins and it sets PasswordAuthentication yes. Keys only, no root, X11, agent or remote forwarding, LogLevel VERBOSE. Local forwarding: dross only to 127.0.0.1:8080; kbailey to 127.0.0.1:8080 and SOCKS to in-scope hosts, limited by the output rules; nobody else.
   - The work **agrees**
8. Log activity the register does not cover, to be marked on the worksheet: apt installs by dross and cryan; sudo bash or su by dross, kbailey and earnold; cryan running msfconsole as root; cryan logging in from his desk at 10.70.18.44 (10 logins, Feb 10 to Mar 20); direct GitHub and PyPI traffic; BloodHound opened straight on port 8080 by dross and kbailey; shared offsec logins with dross's key (6).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
