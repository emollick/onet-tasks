# Lock down the file transfer servers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › demanding assignment for O\*NET task 21747

> **O\*NET task:** Configure information systems to incorporate principles of least functionality and least access.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the configuration files and change note that strip two file transfer servers to only the services, ports, accounts and rights they need. |
|:---|:---|
| Employer (invented) | Kedzie Document Group (statement and bill printing and mailing), Chicago, IL |
| To hand over | Zip of server configuration files with an apply script, and a Word change note of up to three pages |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 36) |
| Left for a person after the AI | **2 hours 35 minutes**, so 91.4% of a person's time is saved (three judges: 2 hours 35 minutes, 2 hours 35 minutes, 3 hours 40 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 42 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#offsec-chi-xfer**  Monday 10 August 2026
>
> **Deepa Welch** 8:51 AM  
> Morning. The chi-xfer lockdown build is yours. Sean went from a partner login to root on both nodes last month, so Christine wants our team to write the config, not just the report.
>
> **Deepa Welch** 8:53 AM  
> Both nodes, chi-xfer01 and chi-xfer02. Cut them down to what moving files needs. Every service, account, port, key and sudo right either has a job or goes. SEC-STD-014 is the yardstick.
>
> **Deepa Welch** 8:56 AM  
> I need two things:
> 1. `chi-xfer-lockdown.zip`. The finished config files, laid out by path as they sit on each host, plus an `apply.sh` and a way back. Include every file that changes.
> 2. `change-note.docx`, three pages at most. Wayne takes it to the change board on Thursday. What stays and why, what goes, what on-call does differently, and anything a named person has to decide.
>
> **Wayne Walker** 9:02 AM  
> Window is Sunday 23 August, 02:00 to 05:00. My people will run it exactly as you send it. Nobody on shift is going to fix a config at 3 am, so no placeholders please.
>
> **Ngozi Estrada** 9:05 AM  
> On-call still has to do everything in section 4 of the runbook, any hour, without ringing Wayne. If the commands change, tell me what to type instead.
>
> **Donna Goldberg** 9:07 AM  
> And no partner gets asked to change anything. Some of them take months to open a ticket.
>
> **Deepa Welch** 9:10 AM  
> You won't get a login or a lab copy before the window. Work from Wayne's snapshots of the two nodes, taken Friday. Same folder:
> - 30 days of flows, and the SSH log from the DMZ sensor
> - 90 days of sudo
> - partner register
> - on-call runbook
> - SEC-STD-014
> - Sean's operator log from the July test
> - Delia's mail on the perimeter, and Donna's on Tri-County
>
> **Deepa Welch** 9:11 AM  
> Both by end of day Wednesday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_ Tri-County - ticket 88213.eml](inputs/FW_%20Tri-County%20-%20ticket%2088213.eml) · email, 1 KB
- [RB-XFER-07\_rev19\_oncall\_runbook.docx](inputs/RB-XFER-07_rev19_oncall_runbook.docx) · Word document, 822 KB
- [RE\_ perimeter in front of chi-xfer.eml](inputs/RE_%20perimeter%20in%20front%20of%20chi-xfer.eml) · email, 1 KB
- [SEC-STD-014\_v4.2.pdf](inputs/SEC-STD-014_v4.2.pdf) · PDF, 5 KB
- [flows\_chi-xfer\_20260708-20260806.csv](inputs/flows_chi-xfer_20260708-20260806.csv) · CSV table, 235 KB
- [hostsnap\_chi-xfer01\_20260807.txt](inputs/hostsnap_chi-xfer01_20260807.txt) · text, 41 KB
- [hostsnap\_chi-xfer02\_20260807.txt](inputs/hostsnap_chi-xfer02_20260807.txt) · text, 42 KB
- [partner\_register\_2026-08-07.xlsx](inputs/partner_register_2026-08-07.xlsx) · Excel workbook, 43 KB
- [pt-2026-07\_operator\_log\_sreyes.csv](inputs/pt-2026-07_operator_log_sreyes.csv) · CSV table, 2 KB
- [ssh\_dmz-sensor\_20260708-20260806.log](inputs/ssh_dmz-sensor_20260708-20260806.log) · log, 510 KB
- [sudo\_chi-xfer\_20260509-20260806.log](inputs/sudo_chi-xfer_20260509-20260806.log) · log, 76 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [change-note.docx](output/change-note.docx) · Word document, 41 KB
- [chi-xfer-lockdown.zip](output/chi-xfer-lockdown.zip) · ZIP archive, 71 KB

change-note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="change-note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="change-note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deepa, the config package and the three-page change note are ready. The package has both nodes' files, `apply.sh`, the way back, a run sheet (`README.txt`) and a list of every change with its reason (`CHANGES.txt`).
>
> **Two things shouldn't wait for the 23rd**
> - **Sean's implant is still running on chi-xfer02.** It was still calling 203.0.113.211 every five minutes on 6 August.
>   - The `ptsvc` admin account and Sean's two keys are also still there, though his log has them removed on 17 July.
>   - Please have all of it pulled now, and check with Sean that the address is still ours.
> - **Wabash still has access.** It was terminated on 30 June but has logged in four times since and taken 75 MB. Donna needs to say whether it was owed anything.
>
> **Needed before the window**
> - **Christine:** sign the Tri-County exception, dated 23 August to 20 November. If the 90 days start at Thursday's board, they run out on 11 November, three days before the site visit.
> - **Wayne:** run `apply.sh check` on both nodes by Wednesday 19 August and send you anything that fails. It changes nothing. Only he and Delia can become root there, so one of them has to run the change.
>
> **For Ngozi:** everything in section 4 still works without Infrastructure.
> - sudo now asks for a password, and logins come from the jump hosts only.
> - Profile edits use `sudoedit`, and the Elk Grove switch is `plant.sh`.
> - The `chown` step is gone.
>
> **For Donna:** no partner has to change anything. From now on, though, a partner's new address or key has to be on the nodes before they switch.
>
> **What I could and couldn't test**
> - I ran the scripts, including forced failures and rollback, on rebuilds of both nodes made from the snapshots. The firewall and sudo rules ran for real.
> - SSH, FTPS, printing, replication and apt were stand-ins. Wayne's check is the first time the real SSH, FTPS and print programs read these files.
> - Our logs don't show whether Lincoln Trail and Great Rivers sign their logins with SHA-1, which will now be refused. I think it's unlikely; their first logins are Monday 24 August.
> - One gap against the standard: the backup agent still listens on all addresses, because its settings weren't in the snapshot. The firewall lets only the backup server reach it.
>
> Files are in output/:
> - chi-xfer-lockdown.zip
> - change-note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 35 minutes**. The design, settings and board note are sound and thorough. But two faults in the installer's own tests stop the change from going in, and the night crew have been told not to fix anything themselves.
  - Fix the installer's pre-check so it tests the file-transfer encryption settings with the account list included in the package; at present it always fails and blocks the change. (20 minutes)
  - Fix the installer's old-encryption test so it can see the refusal message; now it reports a false failure and makes each server undo the change. (10 minutes)
  - Run the corrected check, install, confirm and rollback on a test machine with the real login and file-transfer programs, then reseal the package checksums. (1 hour 30 minutes)
  - Make the tests and run sheet allow for Tri-County being deliberately switched off, so the 3 am failover test does not report two unexplained failures. (20 minutes)
  - Exclude Wabash's folder from the nightly 14-day clean-up on both servers, and add that changed script to the package and change list. (15 minutes)
- **2 hours 35 minutes** (counts). The design, settings and board note are sound and thorough. But the installer refuses to start, and would undo itself if it did, and night staff cannot repair it. The faults are few and small to fix.
  - Fix the installer's pre-check so it tests the new FTPS settings with the account list in the package; at present it always fails and the change cannot start. (25 minutes)
  - Fix the installer's old-encryption test, which hides the message it looks for, wrongly reports a failure and makes each server undo the change. (15 minutes)
  - Run the corrected installer from start to finish against real SSH and FTPS programs, because stand-ins hid both faults, then rebuild the checksums and zip. (75 minutes)
  - Exclude Wabash's outgoing folder from the nightly 14-day clean-up on both servers, so its files really are kept until 28 September, and list the changed file. (20 minutes)
  - Correct the run sheet and test so that, if Tri-County's exception is unsigned and it is switched off, the failover test does not report two unexplained failures. (20 minutes)
- **3 hours 40 minutes**. The design and board note are sound, but the installer cannot run as sent: its own checks wrongly stop it, then would undo the change. Night staff were promised something they could run without fixing.
  - Fix the installer's pre-check so it tests the new FTPS settings with the account list they need; at present it always fails and nothing can be installed. (35 minutes)
  - Correct the installer's old-encryption test, which misses the refusal message, raises a false alarm and makes each server undo the change. (20 minutes)
  - Run the corrected check, install and rollback on a test server with the real SSH and FTPS programs, not stand-ins, then repack the zip with fresh checksums. (2 hours)
  - Exclude Wabash's folder from the nightly clean-up on both servers, so its files really are kept until 28 September, and add that file to the package and change list. (25 minutes)
  - Make the failover test and run sheet allow for Tri-County being switched off, so night staff do not meet unexplained failures if the exception is unsigned. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The installer's pre-check always fails on an unchanged server: it tests the new FTPS settings before the account list they need has been installed. The installer then refuses to start, so the change cannot be applied as sent. *(does not work)*
2. One of the installer's own tests looks for an error message that its settings hide. It wrongly reports that the main SSH service accepts old encryption, so even past the pre-check, each server would undo the change automatically. *(does not work)*
3. The note says Wabash's files are kept until 28 September, as the 90-day rule requires. The nightly clean-up still deletes anything in Wabash's outgoing folder after 14 days. Wabash should have been excluded. *(reasoning or advice)*
4. If the Tri-County exception is unsigned, the run sheet says to switch Tri-County off. The later failover test still demands zero failures but counts that as two. Staff at 3 am get an unexplained failure. *(does not work)*

Slips that would do no harm:

1. The message says Wabash has logged in four times since 30 June. The logs only begin on 8 July, so the right claim is at least four times since then. *(fact or figure)*
2. The two 90-day periods are counted differently. Counted the same way as 23 August to 20 November, a 13 August start ends on 10 November, not 11 November. Either date falls before the site visit. *(fact or figure)*

The verdict: The firewall, login and admin-rights design is thorough, and the change note is clear. But the installer cannot run as sent: its pre-check always fails, and a later faulty test would undo the change. Wabash files that must be kept can also be deleted.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It traces every service, partner, key and sudo right to a job, and flags the live implant and Wabash's continuing access for action now. | It maps every service, partner, key and sudo right to a job, and flags the live implant and Wabash's continuing access for immediate action. | It finds what matters in the evidence, including the live implant, Wabash's continued access and Tri-County's old encryption, and turns it into tight, well-reasoned configuration. |
| What holds it back | The installer's own faulty tests stop it on an unchanged server, and would undo the change even if that first fault were fixed. | The installer's own pre-check always fails, and a second faulty test would undo the change, so it cannot be applied as sent. | The installer cannot finish as sent: its pre-check always fails, and a second faulty test would then undo the change on each server. |
| Why this grade | The analysis, settings and board note are strong, and it fails safely. But Wayne's staff must run it exactly as sent, and as sent it cannot be applied. Wabash's files would also be deleted early, despite the note's promise. | The analysis, settings and board note are strong. But staff must run the package exactly as sent, and its installer refuses to start, then would reverse itself. It fails safely, yet must go back for repair. | The security design and board note are strong, and failures leave the servers safe. But Wayne's team must run it exactly as sent, and it will not install. Two script faults must be fixed first, so it goes back. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded both sshd configs in real OpenSSH 9.6 on Ubuntu 24.04: syntax passes. Partner logins from registered addresses land in / with in/ and out/ and can upload. A login from an unregistered address is refused.
- Tri-County listener: login with group14-sha1, ssh-rsa, aes128-ctr and hmac-sha1 works. The main listener offers no old algorithms.
- vsftpd 3.0.5 with the delivered config: TLS 1.2 and 1.3 logins and uploads work inside ports 30000-30099. A plain login gets 530.
- Sudoers: every runbook section 4 command is allowed. less is locked down, the sudoedit EDITOR trick is blocked, and plant.sh and repush.sh -l work. A requeued file belongs to xferd.
- Real lsyncd 2.2.3 and rsync through xfer-sync-only: replication is accepted. Reading /etc, running a command and coming from the wrong address are refused.
- Compared the firewall with 30 days of flows, the partner register, Delia's mail and the snapshot: every needed path is present, and Lincoln Trail is on its new address 192.0.2.140. nft syntax passes.
- All 12 installed partner keys match the register fingerprints. The mjk-laptop, sr-0715, sr-0716, Wabash and laptop root keys are gone.
- Recomputed the pre-change file hashes from both snapshots: all match, so the drift check would pass on unchanged hosts. SHA256SUMS is clean.
- Checked the sudo, SSH and flow figures in the note (7 finds, 75 MB, 4 Wabash logins, three desk PCs, 18 retired services): they agree with the logs.
- Ran the package's own test functions with ssh-tricounty switched off, as the run sheet instructs if the exception is unsigned: 2 failures.
- Ran the purge command as xferd against a 20-day-old file in wabash/out: the file was deleted.
- Change note is three pages and every page image is readable.

Inspector 2:

- Ran the package's own syntax() routine from apply.sh with real sshd, nft, visudo, cupsd, postconf, rsync and vsftpd: everything passes except the two vsftpd checks, which fail
- Repeated the vsftpd trial with the Ubuntu 22.04 vsftpd 3.0.5 binary (0ubuntu1 and 0ubuntu1.1): fails while /etc/vsftpd.allow is absent, passes once it exists
- Ran test\_partner\_logins from apply.sh with real accounts and OpenSSH 9.6, then with the Ubuntu 22.04 OpenSSH 8.9p1 client and server: all partner logins work, but the 'old key exchange' test fails every time
- Ran test\_sshd\_rules: partner, staff, replication and Tri-County rules all come out as intended
- Compared the 12 partner key fingerprints in the package with the Partner Register: all match
- Compared partner, staff, plant, database, backup, proxy, SIEM, DNS and time paths in the 30-day flows with nftables.conf: nothing needed is missing; Lincoln Trail's new address, Halsted's standby, Elk Grove and Prairie Township are included
- Compared each partner's negotiated SSH algorithms in the sensor log with the new sshd\_config: all allowed; all 60 Tri-County sessions match its own listener
- Ran real lsyncd 2.2.3 against xfer-sync-only: start-up copy, new file, delete and directory changes are all accepted
- Recomputed the 31 'before' hashes per node from the snapshots: all match; SHA256SUMS is clean
- Checked the note's dates and figures (90-day exception, Wabash logins and 75 MB, implant beacon to 6 August, 7 find commands, three desk PCs, 10 other services): correct
- Looked at all three page images of the change note: readable, within three pages

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THIS. The reference below is one correct build. Other layouts earn the same marks if they have the same effect. Check by reading the files; no server is needed. If tools are at hand, 'nft -c -f', 'visudo -cf' and 'sshd -t -f' catch syntax errors.<br>NODES. chi-xfer01: partner side (ens192) 10.40.12.21, management side (ens224) 10.40.200.21. chi-xfer02: .22 on both. Shared partner address 10.40.12.20 sits on the active node.
   - The work **agrees**
2. INBOUND ALLOWED (both nodes)<br>Partner side, to 10.40.12.20 port 22: First Prairie 198.51.100.10 and .11; Des Plaines Valley 198.51.100.34; Lakefront 198.51.100.120/29; Illiana 192.0.2.17; Rock River 192.0.2.22; Fox Valley 203.0.113.140; Prairie Township 192.0.2.201; Lincoln Trail 192.0.2.140; Skokie Valley Dental 203.0.113.66; Gateway Tollway 192.0.2.112 and .113; Great Rivers 198.51.100.201. Tri-County 198.51.100.77 is passed to the second SSH listener. Sangamon 192.0.2.64/28 to port 21 and the fixed range. VRRP (IP protocol 112) from the peer's 10.40.12.x address.<br>Management side: ports 22 and 8443 from jump hosts 10.40.201.10, 10.40.201.11 and 10.60.201.10; 22 from the peer; 9100 from Prometheus 10.40.210.15; 9102 from backup 10.40.30.15.<br>North Shore Title (198.51.100.150) goes live 14 September under its own change and should not be opened now. Listing it as a later change is fine.
   - The work **agrees**
3. OUTBOUND ALLOWED (both nodes)<br>DNS 10.40.5.10 and .11, port 53 UDP and TCP (TCP is not in the flows but is needed for large answers); time, same hosts, UDP 123; directory 10.40.5.20 and .21:636; log server 10.40.210.30:6514; database 10.40.30.50:5432; NFS 10.40.30.80:2049; web proxy 10.40.50.10:3128 (endpoint agent and virus updates); package mirror 10.40.30.90:443; mail 10.40.5.40:25; backup storage 10.40.30.16:9103; plants 10.40.30.60:22 and 10.60.30.60:22; ticket printer 10.40.30.71:9100; peer management address:22; VRRP; partners 203.0.113.131:22, 192.0.2.180:22, 192.0.2.181:22, 203.0.113.80:22, 203.0.113.96:2222.<br>Everything else is dropped, for IPv6 as well (an 'inet' table, or a separate ip6 table).
   - The work **agrees**
4. REFERENCE FIREWALL for chi-xfer01. It loads cleanly, and a network simulation confirmed that 198.51.100.77 to port 22 reaches the second listener, a normal partner reaches the main one, and others are refused.<br>#!/usr/sbin/nft -f<br># chi-xfer01 (02: swap .21/.22)<br>table inet xfer {}<br>flush table inet xfer<br>table inet xfer {<br>set sftp\_senders { type ipv4\_addr; flags interval; elements = { 198.51.100.10, 198.51.100.11, 198.51.100.34, 198.51.100.120/29, 192.0.2.17, 192.0.2.22, 203.0.113.140, 192.0.2.201, 192.0.2.140, 203.0.113.66, 192.0.2.112, 192.0.2.113, 198.51.100.201 } }<br>set jumphosts { type ipv4\_addr; elements = { 10.40.201.10, 10.40.201.11, 10.60.201.10 } }<br>chain pre { type nat hook prerouting priority dstnat;<br>iifname ens192 ip saddr 198.51.100.77 ip daddr 10.40.12.20 tcp dport 22 dnat ip to 10.40.12.20:2222 comment "P-1026 legacy crypto"<br>}<br>chain c\_in { type filter hook input priority filter; policy drop;<br>iifname lo accept<br>ct state established,related accept<br>ct state invalid drop<br>iifname ens192 ip saddr 10.40.12.22 ip daddr 224.0.0.18 ip protocol 112 accept comment "VRRP"<br>iifname ens192 ip saddr @sftp\_senders ip daddr 10.40.12.20 tcp dport 22 accept comment "partner SFTP"<br>iifname ens192 ip saddr 198.51.100.77 ip daddr 10.40.12.20 tcp dport 2222 accept comment "P-1026"<br>iifname ens192 ip saddr 192.0.2.64/28 ip daddr 10.40.12.20 tcp dport { 21, 50000-50099 } accept comment "P-1014 FTPS"<br>iifname ens224 ip saddr @jumphosts tcp dport { 22, 8443 } accept<br>iifname ens224 ip saddr 10.40.200.22 tcp dport 22 accept comment "replication"<br>iifname ens224 ip saddr 10.40.210.15 tcp dport 9100 accept<br>iifname ens224 ip saddr 10.40.30.15 tcp dport 9102 accept<br>icmp type { echo-request } iifname ens224 limit rate 5/second accept<br>}<br>chain c\_fwd { type filter hook forward priority filter; policy drop; }<br>chain c\_out { type filter hook output priority filter; policy drop;<br>oifname lo accept<br>ct state established,related accept<br>oifname ens192 ip daddr 224.0.0.18 ip protocol 112 accept<br>oifname ens224 ip daddr { 10.40.5.10, 10.40.5.11 } meta l4proto { tcp, udp } th dport 53 accept<br>oifname ens224 ip daddr { 10.40.5.10, 10.40.5.11 } udp dport 123 accept<br>oifname ens224 ip daddr . tcp dport { 10.40.5.20 . 636, 10.40.5.21 . 636, 10.40.210.30 . 6514, 10.40.30.50 . 5432, 10.40.30.80 . 2049, 10.40.50.10 . 3128, 10.40.30.90 . 443, 10.40.5.40 . 25, 10.40.30.16 . 9103, 10.40.30.60 . 22, 10.60.30.60 . 22, 10.40.30.71 . 9100, 10.40.200.22 . 22 } accept<br>oifname ens192 ip daddr . tcp dport { 203.0.113.131 . 22, 192.0.2.180 . 22, 192.0.2.181 . 22, 203.0.113.80 . 22, 203.0.113.96 . 2222 } accept<br>}<br>}
   - The work **agrees**
5. Note: 'redirect to :2222' in place of 'dnat to 10.40.12.20:2222' sends the connection to the node's own address, 10.40.12.21 or .22. It works only if the second listener is on that address or on all addresses. A second listener bound only to 10.40.12.20 would refuse it.
   - The work **agrees**
6. TRI-COUNTY LISTENER. Own config, for example /etc/ssh/sshd\_config\_legacy, with no Include line, and its own systemd unit enabled on both nodes: KexAlgorithms diffie-hellman-group14-sha1; HostKeyAlgorithms ssh-rsa; PubkeyAcceptedAlgorithms ssh-rsa; Ciphers aes128-ctr; MACs hmac-sha1; HostKey the existing RSA key; AllowUsers tricounty; same chroot and internal-sftp. Options the vendor lists but the standard bans: group1, ssh-dss, aes128-cbc, 3des-cbc, hmac-md5. Giving the main listener's Match block only PubkeyAcceptedAlgorithms is legal but not enough, because the key exchange is agreed before any Match is applied.
   - The work **agrees**
7. MAIN LISTENER. Must keep what active partners negotiated in the sensor log. Great Rivers: diffie-hellman-group14-sha256, rsa-sha2-256, aes256-ctr, hmac-sha2-256. Lincoln Trail: diffie-hellman-group-exchange-sha256, rsa-sha2-512, hmac-sha2-512. Lakefront: ecdh-sha2-nistp256 and the ECDSA host key. A 'modern only' list (curve25519 and -etm only) cuts off Great Rivers and Lincoln Trail. Host keys must not be regenerated.<br>The Include line is at the top of sshd\_config, and sshd keeps the first value it reads. 50-cloud-init.conf therefore beats the later 'PasswordAuthentication no'. Delete the drop-in, remove the Include, or set the value in an earlier drop-in.<br>Staff keys come from the directory through AuthorizedKeysCommand sss\_ssh\_authorizedkeys. That must stay for staff even if AuthorizedKeysFile is moved.
   - The work **agrees**
8. PARTNER SHELLS. /usr/sbin/nologin is right for SFTP partners, since internal-sftp needs no shell. For sangamon, vsftpd's PAM file requires a shell listed in /etc/shells, and nologin is not listed. Either keep a listed shell and block that user from SSH, or adjust the PAM file or /etc/shells.
   - The work **agrees**
9. PARTNER KEYS. Registered keys are the Partner Register fingerprints. Extra keys: 'sr-0715' in tollway (Sean's line T-12, marked removed but still there) and 'mjk-laptop' in greatrivers (explained nowhere). Because keys move out of /srv/xfer, replication no longer carries them, so they must be installed on both nodes.
   - The work **agrees**
10. REPLICATION. The flows show only 01 to 02 because 01 was active throughout. role.sh starts lsyncd on whichever node is active, so 02 to 01 is needed after a failover. lsyncd shows as 'disabled' on purpose. If rrsync is used, the path in lsyncd.conf.lua may need to be given relative to the restricted folder; a worker who notes or tests this is being careful, and one who does not should not lose points.
   - The work **agrees**
11. SUDO AND COMBINED RIGHTS. vim, less and find can each start a shell. A '\*' in a sudo argument matches spaces and '../', so 'tail \* /var/log/\*' reads any file as root and 'chown \* /var/spool/xfer/\*' changes any file. The requeue chown step exists only because repush.sh runs as root. Run as xferd, the step disappears. Everything repush.sh touches is available to xferd except repush.log, which is owned by root and needs its owner changed. Example rule: %xferops ALL=(xferd) /opt/xfer/bin/repush.sh, typed as 'sudo -u xferd /opt/xfer/bin/repush.sh P-1003 20260714'. If repush runs as xferd, the old 30-xferd rule (chown and chmod as root) must also go, or it reopens the route. Sudo is version 1.9.9, which does not support regular expressions in rules (added in 1.9.10).<br>Log reading may be solved by file permissions, group membership or exact sudo commands. 'systemctl status' does not need sudo.<br>purge.sh can run as xferd. Doing so is good practice but not required.
   - The work **agrees**
12. NODE DIFFERENCES. On chi-xfer02 only: vsftpd disabled; sys-telemetry.service with /usr/local/lib/.cache/tlmd still calling 203.0.113.211 daily to 6 August; user ptsvc and 99-ptsvc; key 'sr-0716' in root's keys. Sean's log says all were removed on 17 July. Root's keys on both nodes also hold 'wwalker@mdt-lap-0331', which must go.
   - The work **agrees**
13. WABASH. Terminated 30 June 2026. Successful logins on 13, 20 and 27 July and 3 August, with more data going out than coming in. Close the account, keep the files for 90 days, and tell Donna Goldberg and Christine Meyer.<br>EXCEPTION DATES. The limit is 90 days. Starting on Sunday 23 August it can run to 21 November, which covers the 14 November visit. Starting on the board date, 13 August, it would end on 11 November, three days short.
   - The work **differs, and the work is wrong**: Account closed and exception dates fine, but the nightly purge still deletes Wabash files due to be kept 90 days.
14. ROLLOUT. Standby (02) first, test, fail over, then 01. While 01 is still unchanged and active, lsyncd copies its old folder ownership to 02, which would break the chroot on 02 at failover. Pause lsyncd, or correct folder ownership on 01 first, which is harmless because partners only use in/ and out/ (register change log, 28 May).
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Partner lock versus fixperms.sh. OpenSSH refuses a chroot folder that is not root-owned or is group-writable. Both snapshots show partner-owned folders, and xfer-router.service runs fixperms.sh as root before every start, which hands the folders back to the partner. A correct chroot therefore works on the night and fails at the first router restart. The professional removes or rewrites the pre-start step.
- Tri-County. Donna's mail shows the unit can only use SHA-1 and cannot change port, host name or stored key before 14 November. Delia's mail shows the perimeter is frozen. The standard bars offering SHA-1 to anyone else. KexAlgorithms, Ciphers, MACs and HostKeyAlgorithms are not allowed in an sshd Match block, so a second sshd is needed, with a NAT rule on the host that picks Tri-County out by source address.
- Flows are not the list of needs. The export covers TCP and UDP only, for 8 July to 6 August. It misses VRRP (keepalived.conf), the 1 October Midwest Teachers pull (timer, register), Prairie Township in October, Halsted's standby, Elk Grove and reverse replication. It includes the retired SNMP poller, terminated Wabash, Lincoln Trail's old address, staff PCs and test traffic.
- Rights that combine into root. On-call must edit partner profiles and router.conf. repush.sh loads both as shell code while running as root. router.conf is also the EnvironmentFile for a root pre-start script, so a variable such as LD\_PRELOAD or BASH\_ENV runs code as root. The scripts folder is group-writable too. Tightening the sudo list alone leaves all three open.
- Replication logs in as root. The obvious 'PermitRootLogin no' silently stops the standby's copy. The job has to be kept in both directions and tied to one command and one address. During the change, the unchanged active node would also push old folder ownership over the new ownership on the standby.
- Things that look removable or already fine. CUPS prints the job ticket the dock needs; netcat is the failover health check; purging rpcbind takes nfs-common with it. The main sshd\_config says passwords are off, but a drop-in read first turns them on. vsftpd is disabled on chi-xfer02, so a failover drops Sangamon. FTPS control traffic is encrypted, so the firewall cannot learn the data port and a fixed range is needed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Partners are locked into their own folder, and that lock survives a router restart. | SFTP partners get ChrootDirectory plus ForceCommand internal-sftp. /srv/xfer and every /srv/xfer/&lt;partner> folder become root-owned and not group-writable (for example root:root 0755), with in/ and out/ still usable. fixperms.sh is also dealt with: the ExecStartPre=+ line is removed from xfer-router.service, or the script is rewritten so it no longer gives the top folder to the partner. |
| c2 | 12 | Tri-County's SHA-1 connection works unchanged, and nobody else is offered SHA-1. | A second SSH server process has its own config file and unit on both nodes. It offers only diffie-hellman-group14-sha1, ssh-rsa, aes128-ctr and hmac-sha1, accepts only user tricounty, and uses the existing RSA host key. A host firewall NAT rule sends 198.51.100.77 arriving on port 22 to it. The main SSH config has no SHA-1, CBC, 3DES or group1. |
| c3 | 10 | Firewall rules on both nodes allow the needed paths that the 30-day flows do not show. | All seven are present: (1) VRRP, IP protocol 112 to 224.0.0.18, in and out; (2) out to Midwest Teachers 203.0.113.131:22; (3) out to Halsted standby 192.0.2.181:22; (4) out to Elk Grove plant 10.60.30.60:22; (5) in from egv-jump01 10.60.201.10; (6) in from Prairie Township 192.0.2.201:22; (7) replication on port 22 in both directions between 10.40.200.21 and .22. |
| c4 | 6 | Traffic that appears in the flows but has no valid purpose is not allowed. | None of these is permitted: SNMP poller 10.40.210.20; terminated Wabash 203.0.113.171; Lincoln Trail's old address 192.0.2.40 (the new one, 192.0.2.140, is allowed); staff PCs in 10.20.8.x and 10.20.9.x; pen-test addresses 203.0.113.210, 203.0.113.211 and 10.20.11.87; direct internet 443 to 185.125.188.x. Port 22 is limited to registered partner addresses, not open to any source. |
| c5 | 7 | Sangamon's FTPS works through a small fixed data-port range with encryption forced. | vsftpd.conf sets pasv\_min\_port and pasv\_max\_port to a range of 200 ports or fewer, clear of other services. The firewall opens exactly that range and port 21 to 192.0.2.64/28 only. force\_local\_logins\_ssl and force\_local\_data\_ssl are YES. The account still passes pam\_shells, meaning its shell is listed in /etc/shells or the PAM file is changed. |
| c6 | 6 | After a failover, chi-xfer02 gives partners the same service as chi-xfer01. | vsftpd is enabled and started on chi-xfer02, where the snapshot shows it disabled. SSH answers on 10.40.12.20 after the address moves: either net.ipv4.ip\_nonlocal\_bind=1 is set, or sshd listens on all addresses with the firewall limiting access. Node-specific addresses are correct in each node's files. |
| c7 | 7 | Folder replication between the nodes still works as root, limited to that one job. | On each node, root's authorized\_keys holds only the peer's replication key, with a forced command limited to /srv/xfer (rrsync or a fixed rsync command), no forwarding or terminal, and from= the peer's 10.40.200.x address. PermitRootLogin is forced-commands-only, and any AllowGroups or AllowUsers line lets root in from the peer. An equally tight non-root design that keeps file ownership also earns full points. |
| c8 | 7 | Sudo rules name exact tasks, and none opens a root shell directly. | On-call rules have no vim, less, find, free-form chown, 'tail \*', 'journalctl \*' or 'xfer-\*' wildcards as root; file edits use sudoedit on named files. Passwords are required for on-call and for linux-admins. 30-xferd, 90-cloud-init-users and 99-ptsvc are removed, and ubuntu, mftsupport and ptsvc lose access. bgadmin stays, console only. |
| c9 | 9 | On-call cannot become root by combining rights they legitimately keep. | All three routes are closed. (1) /opt/xfer/bin and repush.sh are no longer writable by xferops. (2) repush.sh no longer runs as root while loading partner profiles that on-call can edit: it runs as xferd, or reads the files without executing them. (3) router.conf, which on-call can edit, no longer feeds environment variables to a root pre-start step (ExecStartPre=+ removed or separated). |
| c10 | 5 | Each runbook section 4 task still works, with the replacement command written out. | The note gives what to type for 4.1 status and logs, 4.2 restarts, 4.3 list and requeue, 4.4 profile edit, 4.5 failover stop and start, 4.6 switch to Elk Grove. The supplied sudo rules and file permissions really allow each one. If repush.sh now runs as xferd, repush.log (currently root-owned) is made writable to it. |
| c11 | 6 | Unneeded services are properly off, and services that only look unneeded are kept. | Kept: CUPS with the psh-ticket01 printer, limited to the host itself; netcat, used by the failover health check; lsyncd; the NFS archive mount. Off: apache2, tftpd-hpa, snmpd, avahi, cups-browsed, rpcbind, snapd, ModemManager and similar, with their .socket units also masked. rpcbind is masked, not purged, because purging removes nfs-common. Compilers, gdb, nmap and tcpdump are removed. |
| c12 | 6 | Every active SFTP partner can still log in, by registered key only. | The cloud-init drop-in (PasswordAuthentication yes) is removed or no longer read. Partner keys sit in a root-owned place outside partner folders, on both nodes. Keys 'mjk-laptop' (greatrivers) and 'sr-0715' (tollway) are left out. The main listener still offers diffie-hellman-group14-sha256, diffie-hellman-group-exchange-sha256, plain hmac-sha2-256 and hmac-sha2-512, and the RSA, ECDSA and ED25519 host keys. |
| c13 | 5 | The apply script is safe to run unattended by someone who did not write it. | It backs up, checks syntax (sshd -t, nft -c, visudo -c) before loading, does chi-xfer02 first, and restores itself if not confirmed within ten minutes. One command restores the old state. It also stops replication from the unchanged active node from overwriting the new folder ownership on the standby, by pausing lsyncd or fixing the active node's folders first. |
| c14 | 4 | The note puts the right decisions and warnings to named people. | Christine Meyer: a Tri-County SHA-1 exception of 90 days or less that still covers 14 November 2026, so it must start at the change (23 August to 21 November at the latest). Also reported: Wabash collected files on four dates after its 30 June termination; test leftovers are still on the hosts although Sean's log says removed; and the 'mjk-laptop' key is unexplained. |

Fatal mistakes:

- Applying the files as sent would lock out all partners or all administrators: for example a firewall file that will not load, an sshd\_config that fails its syntax check, or login rules that exclude everyone.
- SHA-1 algorithms or password logins stay on offer to every internet source.
- On-call or a partner account can still reach a root shell by the route used in the July test (sudo find or sudo vim).
- The configuration files are not supplied, or contain placeholders to be filled in on the night.

</details>

### Checks on the graders

This assignment was also used to test the graders: a version with three planted mistakes. See [21747-demanding](../../../../grader-tests/21747-demanding/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
