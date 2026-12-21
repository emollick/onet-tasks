# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## change-note.docx

[Open the file](output/change-note.docx) · Word document, 41 KB

Change board, Thursday 13 August 2026. Window: Sunday 23 August 2026, 02:00 to 05:00. Owner: Deepa Welch, Offensive Security. Presented by Wayne Walker, Infrastructure.

**The board is asked to approve** a new configuration for the two file transfer nodes, so that they do what moving files needs and nothing else. In the July test a guessed partner password led to root on both nodes in just over a day. This change closes every step of that route and brings the pair to SEC-STD-014. No partner has to change anything. No partner transfer is due in the window.

**It depends on one signature.** Tri-County Water can only use old encryption until 14 November, so Christine Meyer has to grant an exception before 23 August (section 4). One more thing should not wait for the window: **the July test left a live root implant on chi-xfer02.**

#### 1. What stays, and why

| **What stays**                                                                                 | **Why**                                                                                     | **How it is held now**                                                                                                                                                                                                           |
|------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SFTP for 12 partners                                                                           | They send statements, bills and notices this way                                            | Registered address and registered key only. Own folder, no shell. A partner cannot change its own key                                                                                                                            |
| Old encryption for Tri-County, one of the 12                                                   | 61,000 water bills a month. Its unit cannot be changed before the site visit on 14 November | A separate listener that only its address can reach. It gets the strongest its unit has, which is SHA-1. The worst (3DES, CBC, MD5, group 1) is off. Nobody else is offered the old encryption any more; until now everybody was |
| FTPS for Sangamon                                                                              | Contract names it until 31 December 2026                                                    | Its address block only, encryption compulsory, 100 data ports. Now on both nodes: it was off on chi-xfer02, so a failover cut Sangamon off                                                                                       |
| Calls to Midland, Cicero, Halsted and Midwest Teachers                                         | Two we send to, two we collect from                                                         | Only these addresses, including Halsted’s standby                                                                                                                                                                                |
| Router, web console, lot database, archive share, both plants, dock 4 tickets                  | The transfer itself. Pershing dock 4 will not start a job without its ticket                | Each path listed in the host firewall. Printing is local to the node                                                                                                                                                             |
| Staff logins                                                                                   | On-call and Infrastructure                                                                  | From the three jump hosts only, own account, password for sudo                                                                                                                                                                   |
| Failover and replication                                                                       | Either node must be able to take over                                                       | The replication key works from the other node only and runs one command                                                                                                                                                          |
| Mail, time, DNS, directory, backup, Prometheus, log forwarding, Cordon, virus scanner, updates | Running and watching the hosts                                                              | Named servers only, both directions                                                                                                                                                                                              |
| bgadmin                                                                                        | Break-glass, at the console                                                                 | Can now become root there. Before, it could not                                                                                                                                                                                  |

Four of these were silent in the 30 days of traffic and are kept on purpose: the Elk Grove plant and its jump host (last used in June, next in the November drill), Midwest Teachers (1 October), Halsted’s standby address, and Prairie Township (October tax bills).

#### 2. What goes

| **Area**  | **Goes**                                                                                                                                                                                                      |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Services  | Web server on port 80, TFTP, SNMP, network printing, Avahi, RPC portmapper, snap, cloud-init and 10 more with no job. The old SNMP poller (10.40.210.20) will show both nodes as down; it alerts nobody       |
| Network   | Everything not listed, in and out, IPv4 and IPv6. Until now the nodes had no firewall and could call any address. Direct logins from desks end: three PCs use them today (10.20.8.41, 10.20.8.57, 10.20.9.12) |
| Accounts  | ubuntu and mftsupport (router vendor, last used November 2023) are deleted. Wabash, terminated 30 June, is locked and its folder kept until 28 September. Partner shells go                                   |
| Keys      | Wayne’s laptop key for root. A second Great Rivers key, mjk-laptop, that is not in the Partner Register. The Wabash key                                                                                       |
| Sudo      | All password-free rights. The on-call rights to vim, find, chown and wildcards, each of which could lead to root. The router account’s rights, unused in 90 days                                              |
| Software  | Compilers, debugger, nmap, tcpdump, telnet                                                                                                                                                                    |
| July test | On chi-xfer02 the implant, the ptsvc admin account and a root key. On both nodes a key in the Tollway account. The test log has them as removed on 17 July; the snapshots of 7 August still show them         |

#### 3. What on-call does differently

Everything in section 4 of the runbook still works at any hour without Infrastructure. Commands not listed here are typed exactly as before.

[TABLE]

For Client Onboarding: the nodes now refuse any address or key they do not know. When a partner moves, as Lincoln Trail did on 20 July, the nodes have to be changed **before** the partner switches. North Shore (14 September) needs its own change for the same reason.

#### 4. Decisions

| **Who**         | **Decision**                                                                                                                                                                                                                                                                                                                                                                                 | **By**     | **If not**                                                                                                    |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|---------------------------------------------------------------------------------------------------------------|
| Christine Meyer | Grant the Tri-County exception in writing, for chi-xfer and P-1026 only: key exchange group14-sha1, ssh-rsa keys, hmac-sha1. Reason: firmware 2.3 has nothing newer. Limits: own listener, one address, one account, files only. **From 23 August to 20 November 2026** (90 days). It must start on the window date: 90 days from this board would end on 11 November, before the site visit | Fri 21 Aug | Tri-County is switched off after the change, with one command, and has no other way to send until 14 November |
| Deepa Welch     | Remove the July leftovers now, not on 23 August. The implant still called 203.0.113.211 every five minutes on 6 August. Confirm with Sean Reyes that this address is still ours and that his copy of the replication key is destroyed                                                                                                                                                        | Now        | A root implant runs for ten more days. The change removes it in any case                                      |
| Donna Goldberg  | Wabash logged in on 13, 20 and 27 July and 3 August and took 75 MB, after its access should have ended. Was anything owed to it? If not, lock it now                                                                                                                                                                                                                                         | Fri 14 Aug | It keeps access until 23 August                                                                               |
| Donna Goldberg  | Great Rivers’ mjk-laptop key: register it if it has a job                                                                                                                                                                                                                                                                                                                                    | Fri 21 Aug | It is removed. Their registered key stays                                                                     |
| Wayne Walker    | Name who runs the change. It has to be him or Delia Fowler: nobody else has the rights on these nodes                                                                                                                                                                                                                                                                                        | Wed 19 Aug | The change cannot start                                                                                       |

#### 5. The night, and the way back

Standby first, then the active node, then a failover and back. Infrastructure runs a few short commands per node from a run sheet. Every file is checked on the host before it is loaded, and the script makes a test login for each SFTP partner before it calls the change good. If a test fails, the node goes back by itself. If nobody confirms from a fresh login within ten minutes, it goes back by itself. Later, one command restores the old state, on both nodes. If the active node is not confirmed by 04:00, the change is withdrawn.

**Risks the board should know.**

- For about an hour there is no standby. It is held back so that it cannot copy old files over new ones.

- We had no login and no lab copy. The scripts and the firewall were tested on a rebuild made from the snapshots. The real SSH, FTPS and print programs read these files for the first time when Infrastructure runs the read-only check, which should be done on both nodes by Wednesday 19 August.

- Lincoln Trail and Great Rivers use RSA keys, and our logs do not show whether their software signs a login with SHA-1. It very likely does not. Their first logins are on Monday 24 August. If one fails, the choice is an exception from Christine Meyer or the way back.

- One gap is left: the backup agent still listens on every address, because its settings were not in the snapshot. The firewall lets in the backup server only.

## chi-xfer-lockdown.zip

[Open the file](output/chi-xfer-lockdown.zip) · ZIP archive, 71 KB

```
chi-xfer-lockdown/CHANGES.txt  (5,202 bytes)
chi-xfer-lockdown/README.txt  (6,580 bytes)
chi-xfer-lockdown/SHA256SUMS  (8,438 bytes)
chi-xfer-lockdown/apply.sh  (33,967 bytes)
chi-xfer-lockdown/rollback.sh  (5,753 bytes)
chi-xfer-lockdown/chi-xfer01/etc/nftables.conf  (8,667 bytes)
chi-xfer-lockdown/chi-xfer01/etc/sudoers  (377 bytes)
chi-xfer-lockdown/chi-xfer01/etc/vsftpd.allow  (9 bytes)
chi-xfer-lockdown/chi-xfer01/etc/vsftpd.conf  (1,062 bytes)
chi-xfer-lockdown/chi-xfer01/etc/xfer-sudo.env  (183 bytes)
chi-xfer-lockdown/chi-xfer01/etc/cloud/cloud-init.disabled  (99 bytes)
chi-xfer-lockdown/chi-xfer01/etc/cron.d/xfer-housekeeping  (226 bytes)
chi-xfer-lockdown/chi-xfer01/etc/cups/cupsd.conf  (365 bytes)
chi-xfer-lockdown/chi-xfer01/etc/default/prometheus-node-exporter  (66 bytes)
chi-xfer-lockdown/chi-xfer01/etc/lsyncd/lsyncd.conf.lua  (467 bytes)
chi-xfer-lockdown/chi-xfer01/etc/pam.d/vsftpd  (372 bytes)
chi-xfer-lockdown/chi-xfer01/etc/postfix/main.cf  (236 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/sshd_config  (3,295 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/sshd_config_tricounty  (1,528 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/dpvcu  (202 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/foxvalley  (663 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/fprairie  (198 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/greatrivers  (665 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/illiana  (671 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/lakefront  (274 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/lincolntrail  (657 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/prairietwp  (670 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/rockriver  (676 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/root  (255 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/svdental  (204 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/tollway  (198 bytes)
chi-xfer-lockdown/chi-xfer01/etc/ssh/authorized_keys/tricounty  (511 bytes)
chi-xfer-lockdown/chi-xfer01/etc/sudoers.d/10-linux-admins  (97 bytes)
chi-xfer-lockdown/chi-xfer01/etc/sudoers.d/20-xferops  (2,895 bytes)
chi-xfer-lockdown/chi-xfer01/etc/sysctl.d/90-xfer-lockdown.conf  (623 bytes)
chi-xfer-lockdown/chi-xfer01/etc/systemd/system/ssh-tricounty.service  (532 bytes)
chi-xfer-lockdown/chi-xfer01/etc/systemd/system/ssh.service.d/10-lockdown.conf  (121 bytes)
chi-xfer-lockdown/chi-xfer01/etc/xfer/ui.yml  (142 bytes)
chi-xfer-lockdown/chi-xfer01/opt/xfer/bin/fixperms.sh  (832 bytes)
chi-xfer-lockdown/chi-xfer01/opt/xfer/bin/plant.sh  (1,056 bytes)
chi-xfer-lockdown/chi-xfer01/opt/xfer/bin/repush.sh  (2,202 bytes)
chi-xfer-lockdown/chi-xfer01/usr/local/sbin/xfer-sync-only  (1,414 bytes)
chi-xfer-lockdown/chi-xfer02/etc/nftables.conf  (8,667 bytes)
chi-xfer-lockdown/chi-xfer02/etc/sudoers  (377 bytes)
chi-xfer-lockdown/chi-xfer02/etc/vsftpd.allow  (9 bytes)
chi-xfer-lockdown/chi-xfer02/etc/vsftpd.conf  (1,062 bytes)
chi-xfer-lockdown/chi-xfer02/etc/xfer-sudo.env  (183 bytes)
chi-xfer-lockdown/chi-xfer02/etc/cloud/cloud-init.disabled  (99 bytes)
chi-xfer-lockdown/chi-xfer02/etc/cron.d/xfer-housekeeping  (226 bytes)
chi-xfer-lockdown/chi-xfer02/etc/cups/cupsd.conf  (365 bytes)
chi-xfer-lockdown/chi-xfer02/etc/default/prometheus-node-exporter  (66 bytes)
chi-xfer-lockdown/chi-xfer02/etc/lsyncd/lsyncd.conf.lua  (467 bytes)
chi-xfer-lockdown/chi-xfer02/etc/pam.d/vsftpd  (372 bytes)
chi-xfer-lockdown/chi-xfer02/etc/postfix/main.cf  (236 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/sshd_config  (3,295 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/sshd_config_tricounty  (1,528 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/dpvcu  (202 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/foxvalley  (663 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/fprairie  (198 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/greatrivers  (665 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/illiana  (671 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/lakefront  (274 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/lincolntrail  (657 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/prairietwp  (670 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/rockriver  (676 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/root  (255 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/svdental  (204 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/tollway  (198 bytes)
chi-xfer-lockdown/chi-xfer02/etc/ssh/authorized_keys/tricounty  (511 bytes)
chi-xfer-lockdown/chi-xfer02/etc/sudoers.d/10-linux-admins  (97 bytes)
chi-xfer-lockdown/chi-xfer02/etc/sudoers.d/20-xferops  (2,895 bytes)
chi-xfer-lockdown/chi-xfer02/etc/sysctl.d/90-xfer-lockdown.conf  (623 bytes)
chi-xfer-lockdown/chi-xfer02/etc/systemd/system/ssh-tricounty.service  (532 bytes)
chi-xfer-lockdown/chi-xfer02/etc/systemd/system/ssh.service.d/10-lockdown.conf  (121 bytes)
chi-xfer-lockdown/chi-xfer02/etc/xfer/ui.yml  (142 bytes)
chi-xfer-lockdown/chi-xfer02/opt/xfer/bin/fixperms.sh  (832 bytes)
chi-xfer-lockdown/chi-xfer02/opt/xfer/bin/plant.sh  (1,056 bytes)
chi-xfer-lockdown/chi-xfer02/opt/xfer/bin/repush.sh  (2,202 bytes)
chi-xfer-lockdown/chi-xfer02/usr/local/sbin/xfer-sync-only  (1,414 bytes)
chi-xfer-lockdown/lib/chi-xfer01.before  (3,000 bytes)
chi-xfer-lockdown/lib/chi-xfer01.files  (1,655 bytes)
chi-xfer-lockdown/lib/chi-xfer02.before  (3,000 bytes)
chi-xfer-lockdown/lib/chi-xfer02.files  (1,655 bytes)
```
