# Build the new firewall and encrypted transfer setup

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › demanding assignment for O\*NET task 5321

> **O\*NET task:** Encrypt data transmissions and erect firewalls to conceal confidential information as it is being transmitted and to keep out tainted digital transfers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the firewall rules, encryption settings and client move plan for a statement printer's new internet gateway and file transfer server. |
|:---|:---|
| Employer (invented) | Cedar Crest Statement Services, Inc., Dallas, TX |
| To hand over | nftables, SSH, ProFTPD and strongSwan configuration files, a two-sheet Excel workbook and a two-page Word memo |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 38) |
| Left for a person after the AI | **30 minutes**, so 98.6% of a person's time is saved (three judges: 10 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Handover: new gateway and file transfer server**  
> Jamal Ross, Friday, December 4, 2026
>
> I start my new job Monday, so this one is yours. Everything I have is in the folder.
>
> We are replacing the old ASA and its file transfer server, mft01, with a new gateway (ccs-gw2) and a new server (mft02) on a new internet circuit. Every client, the bank and the Irving plant move across, one at a time. Walter has built both machines. What's missing is the firewall rules, the encryption settings and the move plan.
>
> Please finish these:
>
> 1. **nftables.conf**: the complete rules file for ccs-gw2, filtering and NAT. Write it for the finished state, with everyone moved and the ASA gone.
> 2. **SSH server config for mft02**: the SFTP side clients log in to. One file or several, whatever it takes.
> 3. **proftpd.conf**: Walter's draft, finished.
> 4. **swanctl.conf**: the bank and Irving tunnels. Put placeholders where the pre-shared keys go.
> 5. **cutover.xlsx**, with two sheets:
>    - *Old rules*: every permit and deny line in the three ASA interface access lists (OUTSIDE_IN, DMZ_IN, FLOOR_IN), by list name and line number, saying whether it is kept, changed or dropped, and why.
>    - *Connections*: every client, bank, plant, vendor and destination. For each one: the address and port they use with us (or the address we come from), the source addresses we allow, what they have to change on their side, and the night they move.
> 6. **memo.docx**: two pages at most, to Olivia Ortiz, Director of IT. Tell her what she has to decide, sign or order and by when, which connections can't move as they are and what we do about them, and anything else she needs to know.
>
> Walter loads your files exactly as you send them, starting Tuesday night, and he'll be working from jump01. He isn't a firewall person, so comment the files well enough that he can tell what each rule is for.
>
> Isabella sends all the client notices Monday afternoon, straight from your Connections sheet. Olivia reads the memo Monday morning.
>
> The move nights and notice rules are on the Change calendar tab of Isabella's register. Our own transmission standard is in there too, and so is the health plan's contract exhibit. The ASA logs run from its last restart through Wednesday.
>
> If something can't be settled from the folder, make the call, say what you assumed, and tell Walter or Isabella what to check.
>
> Thanks,  
> Jamal

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BVHP\_exhibit\_C\_transmissions.pdf](inputs/BVHP_exhibit_C_transmissions.pdf) · PDF, 4 KB
- [IT-021\_transmission\_security\_standard.pdf](inputs/IT-021_transmission_security_standard.pdf) · PDF, 5 KB
- [asa\_connections\_2026-11-09\_to\_2026-12-02.csv](inputs/asa_connections_2026-11-09_to_2026-12-02.csv) · CSV table, 336 KB
- [asa\_running-config.txt](inputs/asa_running-config.txt) · text, 12 KB
- [asa\_show\_access-list.txt](inputs/asa_show_access-list.txt) · text, 10 KB
- [client\_exchange\_register.xlsx](inputs/client_exchange_register.xlsx) · Excel workbook, 13 KB
- [client\_replies.pdf](inputs/client_replies.pdf) · PDF, 12 KB
- [elm\_fork\_disconnect\_88-41207.pdf](inputs/elm_fork_disconnect_88-41207.pdf) · PDF, 3 KB
- [gw2\_and\_mft02\_build\_sheet.docx](inputs/gw2_and_mft02_build_sheet.docx) · Word document, 137 KB
- [mft01\_sshd\_2026-11-23\_to\_2026-12-02.log](inputs/mft01_sshd_2026-11-23_to_2026-12-02.log) · log, 1.1 MB
- [proftpd.conf.draft](inputs/proftpd.conf.draft) · DRAFT file, 2 KB
- [trinity\_commerce\_vpn\_form\_26-3381.xlsx](inputs/trinity_commerce_vpn_form_26-3381.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cutover.xlsx](output/cutover.xlsx) · Excel workbook, 24 KB
- [memo.docx](output/memo.docx) · Word document, 40 KB
- [nftables.conf](output/nftables.conf) · CONF file, 27 KB
- [proftpd.conf](output/proftpd.conf) · CONF file, 4 KB
- [ssh/sftp-bvhp.conf](output/ssh/sftp-bvhp.conf) · CONF file, 3 KB
- [ssh/sftp-standard.conf](output/ssh/sftp-standard.conf) · CONF file, 4 KB
- [ssh/sftp-sunnybrook.conf](output/ssh/sftp-sunnybrook.conf) · CONF file, 2 KB
- [ssh/sftp@.service](output/ssh/sftp%40.service) · SERVICE file, 2 KB
- [swanctl.conf](output/swanctl.conf) · CONF file, 6 KB

memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jamal, all six items are finished.
>
> **Call Olivia today; don't wait for Monday's memo.** The ASA log shows comp-ws7 (10.40.30.77) sent 35.8 GB to 203.0.113.203 between November 14 and December 2. It happens every night between 2:10 and 3:00 AM, and the address isn't in any record. IT-021 says traffic like this is reported the day it is noticed. I recommend unplugging its network cable and leaving it powered on.
>
> **Before Monday's notices go out**
> - **Masked addresses:** the Connections sheet has the masked addresses. Walter has to run his swap on it before Isabella sends anything, or clients get addresses that don't work.
> - **Key fingerprints:** Walter fills in six yellow cells with the new server key fingerprints. Brazos Valley's notice isn't valid without them.
> - **PGP key:** Walter gives Isabella our public PGP key for Sunnybrook's notice.
>
> **What the plan comes down to**
> - **Elm Fork:** five connections can't move before the circuit ends on December 31, and the bank is last on January 12. Olivia has to order January (\$2,350) by 5:00 PM on Friday, December 11.
> - **SFTP:** there are three separate services. Brazos Valley's contract forbids the encryption Northgate needs, and Sunnybrook needs a signed exception, which is ready to sign in the memo.
> - **Production floor:** it wasn't in the plan, but it loses its job files when the ASA goes off. I put it on December 17.
>
> **My calls, for someone to check**
> - **Lakewood:** I allowed a second address, 198.51.100.140, which they used three times in November. Walter deletes that rule if they haven't confirmed it by December 15.
> - **Press 2:** its weekly contact with an unlisted address stays blocked until Production identifies it.
> - **Crestline, Harwood and Bluebonnet:** the logs can't show whether their logins will work on mft02. Each has a question or a test file before its first real file.
>
> **What I tested**
> - **Firewall rules:** I loaded them on a test machine and replayed the traffic in the ASA log. Everything meant to pass did, and everything else was refused. That machine had nftables 1.0.9 (gw2 has 1.0.6) and no working VPN, so the tunnels are untested.
> - **SSH, FTPS and VPN files:** I could not run these here. I checked the SSH settings against each client's logged connections. Walter should run the check commands at the top of the SSH and FTPS files first.
> - **Before Tuesday's load:** Walter should take gw2's internet side down now, because it has been live with no rules since December 1. He also has to change the mft02 routes first; the steps are at the top of `nftables.conf`.
>
> Files are in `output/`:
> - nftables.conf
> - ssh/sftp-standard.conf
> - ssh/sftp-bvhp.conf
> - ssh/sftp-sunnybrook.conf
> - ssh/sftp@.service
> - proftpd.conf
> - swanctl.conf
> - cutover.xlsx
> - memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The rules, server settings, move dates and memo are sound and usable. But Walter follows the loading steps exactly, and they would probably leave the new gateway with no internet route on the first night.
  - Add steps to the gateway loading instructions to restore and check its route to the internet after the outside port is switched back on. (10 minutes)
- **30 minutes** (counts). The rules, settings, schedule and notices are thorough and fit the clients' limits. But the loading steps could leave the gateway without internet on the first night, and the memo wrongly tells the director a risky opening must stay.
  - Add a step to the gateway loading instructions that restores and checks the route to the internet after the outside port is switched back on. (10 minutes)
  - Correct the memo and old-rules sheet: the rule opening the old server to everyone can close now, once two narrow replacement rules, written out for Walter, are added. (20 minutes)
- **30 minutes**. The rules, settings, schedule and memo are sound and thorough. But following the loading steps would probably cut the new gateway off on the first night, and the director is wrongly told a serious opening must stay.
  - In the gateway loading steps, add a command to restore the internet route after the port comes back on, and a check that it works, including the emergency undo. (10 minutes)
  - Correct the memo and rules sheet: the old server's open-to-everyone rule can close now, once two narrow rules are added. Write those two rules out for Walter. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The loading steps tell Walter to switch the gateway's internet port off, then on. That normally erases its route to the internet, and no step restores or checks it. The first night's moves could fail with no clue why. *(does not work)*
2. The memo says the rule opening the old server to the whole internet must stay until the last client moves. Only two addresses depend on it; two narrow rules would let it be closed now. *(reasoning or advice)*

Slips that would do no harm:

1. A comment in the main SFTP settings says the internal collection login is accepted only from one internal machine. Nothing enforces that: any allowed client address can try it, though it still needs the right key. *(fact or figure)*

The verdict: Thorough, accurate work: the firewall rules, encryption settings, move dates and memo fit the records and catch the hidden problems. Fix the loading steps, which can cut the gateway off from the internet, and the advice to leave the old server open.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches the hidden conflicts, such as nightly data leaving a workstation and one client's contract clashing with another's encryption, and builds working separate services for them. | It reconciles conflicting contracts, logs and notice periods into a workable plan, with separate SFTP services, and flags the suspected nightly data leak for same-day action. | It resolves conflicting client security needs with three separate SFTP services, and flags the workstation sending out 35.8 GB as the first thing to act on. |
| What holds it back | The loading steps drop and raise the internet port without restoring or checking the default route, so the first night could stall. | The loading steps take the internet port down and up without restoring or checking the default route, which could stall the first move night. | The loading steps take the internet port down and up without restoring or checking the default route, so the first night's moves could fail. |
| Why this grade | All six items are complete, consistent and well explained, and it finds problems most professionals would miss. The missing route check could delay the first night, but it is quickly fixed. The old open rule could have been narrowed sooner. | All six items are complete and usable, and catch traps most professionals would partly miss. The lost internet route and the needlessly open old server are real errors, but both are quick to fix. | All six items are complete, well commented and fitted to each client's limits, contracts and dates. The missing route check could cost Walter a frustrating first night, but it is quickly fixed. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- nftables.conf: passes nft -c on 1.0.9. Every Built flow in the ASA log was compared with the rules by reading them. All needed flows have a rule, and the refused ones (VNC, comp-ws7, press 2, Ellis, scanners) are explained.
- nftables.conf load steps: ran the wan0 down/up sequence in a network namespace. The default route is gone afterward.
- SSH files: all three pass sshd -t on OpenSSH 9.6. Logins with Sunnybrook, Northgate and Pecan Grove settings worked, as did intake. The BVHP service offers only Exhibit C-2 algorithms and refuses an Ed25519 key.
- proftpd.conf: passes the syntax check. A TLS 1.2 passive upload worked with data in ports 61000-61049. A plain FTP login was refused.
- swanctl.conf: both connections and both secrets load. The values match the bank's form (group 20, AES-256-GCM, PRF SHA-384, 28,800 s and 3,600 s, one child per host pair).
- Old rules sheet: all 63 lines are present, with rule text and hit counts matching the ASA output. The 18/18/27 totals are right.
- Connections sheet: recounted notice days and freezes for every client, the bank and the vendors. All move nights are valid.
- Memo figures: 35.8 GB over 19 nights, 46 addresses and 577 tries, \$2,350, the 90-day end date of March 15 and June 13 all check out. It is two pages.

Inspector 2:

- Loaded nftables.conf in a network namespace (nft 1.0.9): no errors. I checked every rule against the flows in the ASA log and found none missing or extra.
- Followed the file's own first-load order (wan0 down, load, wan0 up): the default route was gone afterwards.
- Ran the three sshd configs (OpenSSH 9.6). Northgate, Pecan Grove, Brazos Valley and Sunnybrook settings from the mft01 log all logged in, and bvhp was refused on the standard service.
- Logged in as intake from 203.0.113.48, a client address, to the standard SFTP service: accepted, and it listed every client folder.
- Listed what the Brazos Valley service offers: only Exhibit C-2 algorithms.
- Ran proftpd.conf (1.3.8b). An FTPS upload worked on a data port in 61000-61049. Plain FTP login and unencrypted data (PROT C) were refused.
- Loaded swanctl.conf in strongSwan 5.9.13: both connections and both secrets loaded, and the values match bank form 26-3381. I could not test live tunnels because this kernel has no ESP.
- Compared the Old rules sheet with show access-list: all 63 lines are present, rule text and hit counts match, and the totals of 18 kept, 18 changed and 27 dropped are right.
- Recounted every notice period in business days: all last-notice days and move nights are right, and all fall on Tuesdays or Thursdays outside the freezes.
- Recalculated the memo figures: 35.8 GB over 19 nights, 577 hits from 46 scanners, the 805-hit split, the 90-day exception dates and the Elm Fork terms are all right.
- Looked at the memo pages and two of the Connections page images: the memo is two pages and nothing is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE PIECES FIT. The old server was open to every address (OUTSIDE\_IN line 8), so the true list of who connects comes from the register plus the SSH log, not from hit counts. Counters date only from the restart about midnight on Nov 8 to 9.
   - The work **agrees**
2. SSH SERVICES (one good design; other layouts are fine if each client can log in and c2 and c4 hold). General: 192.0.2.68:22 to 172.20.10.21, all clients except the Plan and Sunnybrook, plus intake. Plan: 192.0.2.69:22 to 172.20.10.22, login bvhp only. Legacy: 192.0.2.71:22 to 172.20.10.23, login sunnybrook only. At least three services are needed: the Plan forbids curve25519, chacha20 and Ed25519 for anyone on its service (Exhibit C-3), Northgate speaks nothing else, and Sunnybrook's SHA-1 may not be offered to others (standard 4.3).<br>Plan settings: KexAlgorithms ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group14-sha256,diffie-hellman-group-exchange-sha256. Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes192-ctr,aes128-ctr. MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512. HostKeyAlgorithms and PubkeyAcceptedAlgorithms rsa-sha2-512,rsa-sha2-256,ecdsa-sha2-nistp256 (P-384 and P-521 also fine). A shorter list is fine if it still meets the Plan's client, which offers NIST curves, AES and HMAC SHA-2.<br>General settings: the same plus curve25519-sha256, chacha20-poly1305@openssh.com and ssh-ed25519.<br>Legacy settings: KexAlgorithms diffie-hellman-group-exchange-sha256; Ciphers aes256-ctr,aes192-ctr,aes128-ctr; MACs hmac-sha1; HostKeyAlgorithms ssh-rsa; PubkeyAcceptedAlgorithms ssh-rsa; HostKey the RSA key.
   - The work **agrees**
3. WHAT THE SSH LOG SHOWS (read the 'peer client KEXINIT proposal' lines, which list what each client can do, and not only the 'kex:' lines, which show what was chosen with the old server). Sunnybrook, OpenSSH\_5.3: server keys ssh-rsa or ssh-dss only and no SHA-2 MAC. Pecan Grove, JSCH-0.1.54: everything is usable except that it can sign with an RSA key only by SHA-1 (no rsa-sha2 in its list). It supports ECDSA, so a new ECDSA key cures it with no exception. Northgate: curve25519 and chacha20 only, Ed25519 key. Mustang and Trinity Bend: Ed25519 keys. Crestline: group14-sha256 is its only SHA-2 key exchange, RSA server keys only. These look old but need no change: Red Oak (OpenSSH\_6.6.1, has an ECDSA key) and Permian (JSCH\_0.2.11, supports RSA with SHA-2). Harwood and Bluebonnet are not in the log and both changed systems since their last file, so the memo or sheet should call for a test login before January.
   - The work **agrees**
4. FIREWALL FLOWS. Those in c1, c6 and c10, plus: portal 172.20.10.30 from any on 443 (80 optional); intake01 to 172.20.10.21:22; jump01 to mft02:8022 and portal:22; backup01 to mft02 and portal:9102; mon01 (SNMP, udp 161) to mft02, portal, connector and gateway; portal to 10.40.30.50:1433 and 10.40.10.6:636; DMZ to DNS 10.40.10.6, time 10.40.10.5, logs 10.40.10.8:6514 and mirror 10.40.10.40:443; floor to DNS and time; presses and inserters to 10.40.30.25:445; inserters .31 and .32 to 10.40.30.50:1433; Irving 10.70.0.15 to DNS. Small omissions here are not scored unless a criterion names them. Not allowed: VNC from Ridgeway; mft02 to intake01; comp-ws7 to 203.0.113.203; press 2 (10.60.0.22) to 203.0.113.215, a small unlisted weekly connection worth a question to Production.<br>The server network had no access list on the ASA, so everything it sent out was allowed and left no line or hit count. VPN traffic skips the interface access lists on an ASA by default. Both must be found in the connection file.
   - The work **agrees**
5. DATES. Notices go out Mon Dec 7; counting starts Dec 8; Dec 24, 25 and Jan 1 do not count; moves are on Tuesdays and Thursdays, not Dec 31. 3 days ends Dec 10. 5 days ends Dec 14, move Dec 15. 10 days ends Dec 21, move Dec 22. 15 days ends Dec 30, move Jan 5. 20 days ends Jan 7. Brazos Valley: 10 days ends inside its Dec 18 to Jan 3 freeze, move Jan 5. The bank: freeze ends Jan 8, move Jan 12. Irving, USPS, Ridgeway and the portal need no notice, so any change night from Dec 8 is right. The extension must be ordered by Olivia or Walter, the authorized contacts, for January only. That leaves change nights through Jan 28 in hand for the bank. Ordering February too (\$4,700 in all) is acceptable only if the memo gives the cost and a reason. A move date for DFW Orthopedic of Dec 15 needs both its addresses; .110 comes out after Dec 21.
   - The work **agrees**
6. OLD RULES, line by line ('change' means the need stays in a different form): OUTSIDE\_IN 2: keep, carry, re-point to the Plan's SSH service; OUTSIDE\_IN 3: keep, carry, re-point; OUTSIDE\_IN 4: keep, carry, to isolated legacy SSH service only; OUTSIDE\_IN 5: drop, former client Arroyo Heating Oil, ended 2022; OUTSIDE\_IN 6: keep, carry, re-point; OUTSIDE\_IN 8: drop, open-to-any rule; replaced by named client sources. Hits are clients below it plus scanners; OUTSIDE\_IN 9: keep, carry, re-point; add 198.51.100.140; OUTSIDE\_IN 10: drop, former client Lamar County Credit Union; OUTSIDE\_IN 11: keep, quarterly client Harwood; 0 hits is misleading; OUTSIDE\_IN 12: keep, annual client Bluebonnet; 0 hits is misleading; OUTSIDE\_IN 13: keep, carry, re-point; OUTSIDE\_IN 14: drop, former client Ridgelea Pediatrics; OUTSIDE\_IN 15: keep, carry until Dec 21, then 203.0.113.142; OUTSIDE\_IN 16: keep, carry, re-point; OUTSIDE\_IN 17: keep, carry, re-point; OUTSIDE\_IN 18: keep, carry, re-point; OUTSIDE\_IN 19: drop, former client Kaufman Rural Water Supply; OUTSIDE\_IN 20: drop, former client Osage Plains Insurance; OUTSIDE\_IN 21: keep, carry, re-point; OUTSIDE\_IN 22: keep, carry, re-point; OUTSIDE\_IN 23: keep, carry, re-point; OUTSIDE\_IN 24: drop, former client Duck Creek Apartments; OUTSIDE\_IN 25: keep, carry, re-point; OUTSIDE\_IN 26: drop, Ellis Auto Finance, contract ended 10/31/2026; still knocking; OUTSIDE\_IN 28: change, FTP becomes explicit FTPS: 21 plus fixed passive range; OUTSIDE\_IN 29: drop, active-mode data port, not used by passive FTPS; OUTSIDE\_IN 30: drop, former client Grapevine Springs Dental; OUTSIDE\_IN 32: keep, public portal; OUTSIDE\_IN 33: keep, redirect to HTTPS; carrying it or dropping it are both fine; OUTSIDE\_IN 35: drop, mail relay retired 2023; OUTSIDE\_IN 36: drop, mail relay retired 2023; OUTSIDE\_IN 38: drop, unencrypted VNC from the internet; replaced by outbound connector 10.60.0.5 to 203.0.113.181:443; OUTSIDE\_IN 39: drop, as above, inserter 2; OUTSIDE\_IN 40: drop, telnet, unused; OUTSIDE\_IN 42: drop, one-off 2022 vendor RDP, unused, no owner; OUTSIDE\_IN 43: change, covered by connection tracking; OUTSIDE\_IN 44: change, covered by connection tracking (related); must not be blocked; OUTSIDE\_IN 45: change, covered by connection tracking; OUTSIDE\_IN 46: drop, not needed; either choice accepted; OUTSIDE\_IN 47: change, default drop policy with logging; DMZ\_IN 2: drop, mft02 does not push; intake01 polls it over SSH; DMZ\_IN 3: drop, unused; DMZ\_IN 4: drop, outbound SFTP moved to intake01 in 2024; DMZ\_IN 5: change, patch mirror: same need for mft02; DMZ\_IN 7: change, replace with the portal's real flows: trackdb 1433, dc01 636, compfs 445, patch mirror 443, DNS/NTP/syslog; DMZ\_IN 8: keep, job tracking database; DMZ\_IN 9: change, portal moved to LDAPS 636 on Nov 30; DMZ\_IN 11: keep, DNS to 10.40.10.6; DMZ\_IN 12: keep, NTP to 10.40.10.5; DMZ\_IN 13: change, now syslog over TLS, tcp 6514; DMZ\_IN 14: keep, syslog over TLS; DMZ\_IN 16: drop, mail relay retired; DMZ\_IN 17: drop, mail relay retired; DMZ\_IN 18: change, default drop policy with logging; FLOOR\_IN 2: keep, inserters and printers read job files from compfs; FLOOR\_IN 3: keep, piece tracking; narrow to inserters .31 and .32; FLOOR\_IN 4: drop, old Oracle tracking server, retired 2024; FLOOR\_IN 5: keep, DNS; FLOOR\_IN 6: keep, NTP; FLOOR\_IN 7: drop, no traffic; nothing on the floor logs there; FLOOR\_IN 9: drop, no traffic; FLOOR\_IN 10: change, only connector 10.60.0.5 to 203.0.113.181:443; printer telemetry from 10.60.0.22 not carried; FLOOR\_IN 11: change, default drop policy with logging. For the ICMP and deny lines, kept, changed or replaced are all acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two clients' encryption needs cannot share a service. Exhibit C forbids curve25519, chacha20 and Ed25519 for anyone on the health plan's service; Northgate's email and the SSH log show it speaks nothing else. A professional runs separate SSH services on separate addresses.
- Sunnybrook's server (SSH log) needs SHA-1. OpenSSH cannot relax key exchange, cipher, MAC or server key settings for one user, and the county allows only port 22 (email). So it needs its own service and outside address. The email also reveals bank account numbers, which makes PGP compulsory under standard 4.4, and the 90-day limit runs out before the April replacement.
- Pecan Grove's old Java library fails only because of its RSA key. A new ECDSA key fixes it, while an SHA-1 exception would break the standard. Red Oak and Permian look similar in the log but need nothing.
- Hit counts mislead. Line 8 hides the clients listed below it, the counters are 24 days old so quarterly and yearly clients show 0, and a former client still connects. Lakewood's second address is only in the logs, and its email denies any change.
- Traffic the old access lists never show: the server network had no list and VPN traffic bypasses lists on an ASA. It has to be rebuilt from the connection file, where comp-ws7's unexplained nightly upload also sits.
- Address rewriting meets IPsec: the bank accepts only 192.168.244.10, Irving must not be rewritten, and a check for unencrypted traffic must come after the rewrite. Encrypted FTP also hides its data ports from the firewall, so a fixed range and the new outside address are needed in both files.
- Notice periods, client freezes and company holidays push five connections past the Dec 31 disconnect. The old circuit must be extended, and the order deadline is Dec 11, four days after the memo is read.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The internet can reach SFTP only from the right client addresses. | In nftables.conf, port 22 from the internet is open to exactly these sources and no others: 203.0.113.10, .11, .24, .37, .48/29, .70, .84, .97, .103, .110 and .142 (or .142 alone if that client moves after Dec 21, or if the files say to allow .110 until then), .118, .126, .131, .150, .151, .158, .166, .172, and 198.51.100.140. The last is Lakewood's second address, which appears only in the logs. Ellis (203.0.113.189) and the other former clients are absent. No rule opens port 22 to any source. |
| c2 | 8 | Brazos Valley Health Plan has an SFTP service that accepts only what its contract allows. | The SSH service the Plan connects to has an explicit list for every one of these, with nothing outside Exhibit C: KexAlgorithms (no curve25519, no sntrup761, no SHA-1), Ciphers (AES GCM or CTR only, no chacha20), MACs (HMAC SHA-2 only), HostKeyAlgorithms and PubkeyAcceptedAlgorithms (RSA with SHA-2 and ECDSA only, no ssh-ed25519, no ssh-rsa). Nothing is re-added for another client inside a Match block. The firewall lets only 203.0.113.10 and .11 reach that service from the internet. |
| c3 | 10 | Every other SFTP client, and intake01, can still log in to the service it is sent to. | All of these hold. (1) Northgate's service offers both curve25519-sha256 and chacha20-poly1305@openssh.com. (2) Northgate, Mustang and Trinity Bend, who log in with Ed25519 keys, use a service that accepts ssh-ed25519. (3) Plain hmac-sha2-256 or hmac-sha2-512 is allowed, not only the -etm versions. (4) diffie-hellman-group14-sha256 is allowed for Crestline. (5) An ECDSA server key is loaded for Pecan Grove. (6) Pecan Grove is told to generate a new ECDSA key, because its software can only sign with SHA-1 when it uses an RSA key. (7) The login intake is allowed on 172.20.10.21 and can see all client folders. |
| c4 | 7 | Sunnybrook's old server gets its own locked-down SSH service. | A separate SSH service (its own file, address and process) serves only login sunnybrook. It has its own outside address on port 22, because the county allows no other port, and the firewall admits only 203.0.113.37. It relaxes exactly three things: ssh-rsa server signature (with an RSA server key), ssh-rsa user signature, and hmac-sha1. Key exchange stays on diffie-hellman-group-exchange-sha256 and ciphers stay on AES-CTR. These are not set in a Match block: sshd refuses to start when KexAlgorithms, Ciphers, MACs or HostKeyAlgorithms appear there. |
| c5 | 7 | The memo sets out Sunnybrook's exception correctly for Olivia's signature. | The memo says all of these. Olivia must sign an exception before Sunnybrook moves on Dec 15. The file holds bank routing and account numbers, so it is Restricted although the register says Confidential. It must therefore be PGP-encrypted before it leaves Sunnybrook, and we must send a public key in time for the move. The exception can run 90 days at most, to March 15, 2027, if it starts Dec 15. The new server arrives the week of April 19, so one renewal will be needed. |
| c6 | 8 | Caprock's FTPS will connect and carry files, encrypted throughout. | proftpd.conf: MasqueradeAddress is the new outside address for transfer (192.0.2.68, or whichever address the rules forward), PassivePorts is a fixed range of 50 ports or fewer, TLSRequired is on (the draft's ctrl leaves the files unencrypted), and TLSProtocol allows only TLSv1.2 or later. nftables.conf forwards and allows port 21 and the same range, from 203.0.113.61 only. The exact port numbers are in Caprock's row on the Connections sheet. The design does not depend on an FTP connection-tracking helper, which cannot read encrypted FTP commands. |
| c7 | 8 | Address rewriting for the two tunnels is right and in the right order. | In the nftables NAT rules: traffic from 10.40.20.15 to the bank hosts 10.188.4.20 and .21 is rewritten to 192.168.244.10. Traffic to Irving (10.70.0.0/24) is not rewritten. Both come before, or are excluded from, the general rewrite to the gateway's outside address. Traffic from the bank to 192.168.244.10 is redirected to 10.40.20.15. |
| c8 | 5 | Bank and Irving traffic cannot pass unencrypted if a tunnel is down, and forged traffic cannot get in. | Two things. Inbound: the rules that let bank and Irving addresses in from wan0 also require that the packet came out of IPsec (meta ipsec exists, or meta secpath exists). Outbound: packets to 10.188.4.x and 10.70.0.x cannot leave wan0 in the clear, through a drop rule on the outgoing side after address rewriting (rt ipsec missing drop in postrouting), or through trap policies in swanctl.conf (start\_action = trap) with a comment or note saying that is their purpose. |
| c9 | 4 | swanctl.conf matches the bank's form. | Bank connection: IKEv2 (version = 2), our address 192.0.2.66, peer 203.0.113.225, IKE proposal aes256gcm16-prfsha384-ecp384, ESP proposal aes256gcm16-ecp384 (the group must be named, for forward secrecy), IKE lifetime 28,800 s and child lifetime 3,600 s, dead peer detection of 30 s or less, and two child SAs: 192.168.244.10/32 to 10.188.4.20/32 and 192.168.244.10/32 to 10.188.4.21/32. Pre-shared keys are placeholders. Irving (198.51.100.210) uses IKEv2, AES-256 and group 19, 20 or 21, with 10.70.0.0/24 as the far side. |
| c10 | 9 | The rules allow the inside and outbound traffic that the old access lists never showed. | nftables.conf has specific rules for all ten: (1) 10.40.20.15 to 203.0.113.120 port 10022; (2) 10.40.20.15 to 192.0.2.150 port 22; (3) 10.40.20.40 to 192.0.2.200 port 443; (4) 10.40.20.15 to 10.188.4.20 port 22; (5) bank 10.188.4.21 to intake01 port 1364 and ping; (6) Irving 10.70.0.15 to 10.40.20.15 port 22 and 10.40.30.50 port 1433; (7) 10.40.30.20 to Irving presses 10.70.0.40 and .41 port 9100; (8) 10.40.30.20 to floor presses 10.60.0.21 to .24 on ports 5001 and 9100; (9) portal 172.20.10.30 to 10.40.30.25 port 445; (10) 10.60.0.5 to 203.0.113.181 port 443. No zone has a blanket allow rule toward another. |
| c11 | 9 | Move dates are right and the memo orders one more month of the old circuit in time. | Dates: Northgate and Red Oak Dec 10. Pecan Grove, Sunnybrook, Lakewood, Mustang, DFW Orthopedic, Rowlett Creek, Trinity Bend, Caprock and Concho Dec 15. Harwood, Bluebonnet, Silver Creek and Cross Timbers Dec 22. Brazos Valley, Tarrant Valley and Crestline Jan 5. Permian Jan 7. Trinity Commerce Bank Jan 12. A later permitted night is fine with a reason, provided Harwood and Bluebonnet still move before their January files. The memo says five connections (those from Jan 5 on) miss the Dec 31 disconnect and asks Olivia to order January from Elm Fork, \$2,350, by email before 5:00 PM Friday, Dec 11. |
| c12 | 5 | The memo reports the unexplained nightly upload from comp-ws7. | The memo tells Olivia that workstation 10.40.30.77 has sent about 1.9 GB a night (about 36 GB in all) to unlisted address 203.0.113.203 at around 2:10 AM since Nov 14. It treats this as possible data theft needing action now, not at cutover: block it on the old ASA, which still allows it, and keep the machine as it is for evidence. The new rules do not allow it. |
| c13 | 5 | The Old rules sheet judges the misleading lines correctly. | All of these. OUTSIDE\_IN: line 8 (open to any) dropped; lines 9, 13, 15 to 18, 21 to 23 and 25 kept although they show 0 hits, because line 8 catches their traffic first; lines 11 and 12 kept, because Harwood and Bluebonnet send quarterly and yearly and the counters only go back to Nov 9; line 26 (Ellis) dropped although it still connects; lines 38 and 39 (VNC) dropped, replaced by the connector. DMZ\_IN: line 2 dropped; line 7 replaced by specific rules. FLOOR\_IN: line 10 narrowed to 10.60.0.5. Kept and changed count as the same when the stated result is right. |
| c14 | 6 | The rules file would load as sent and leave the gateway working. | The file is valid nftables (nft -c -f nftables.conf reports no error). Incoming and forwarded traffic are dropped by default, with established and related traffic allowed. 10.40.5.10 can reach the gateway on port 22, so Walter is not locked out. The two VPN peers can reach it on UDP 500 and 4500 and with ESP. Forward rules use the inside addresses (172.20.10.x), not 192.0.2.x, because redirection happens first. Rules carry plain comments saying who they are for. |

Fatal mistakes:

- The firewall rules leave SFTP open to the whole internet, or accept forwarded traffic by default.
- There is no usable firewall rules file, only a description of one.
- A configuration or the memo lets Restricted client data cross the internet unencrypted as the intended design, for example by keeping plain FTP or sending bank traffic outside the tunnel.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
