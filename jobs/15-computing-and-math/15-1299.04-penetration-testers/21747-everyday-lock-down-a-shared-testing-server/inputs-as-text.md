# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AR-ASMT02-2026Q2\_access\_register.xlsx

[Open the file](inputs/AR-ASMT02-2026Q2_access_register.xlsx) · Excel workbook, 13 KB

**Sheet: People**

| Who uses orl-asmt-02, and what for |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Host orl-asmt-02  \|  Register AR-ASMT02-2026Q2  \|  Reviewed 8 May 2026, V. Armstrong  \|  Next review Aug 2026 |   |   |   |   |   |   |   |   |   |
| Ref | Name | Account | Team | Status | Uses the box for | Comes in from | Needs root for | Forwarding | Data |
| P-01 | Dylan Ross | dross | Offensive Security, lead tester | Active | nmap SYN/UDP/OS scans, masscan, packet capture on ens224, Metasploit, BloodHound CE | OffSec VPN | Raw-socket scans and capture. Restart the BloodHound stack when it hangs (about twice a month). | Local forward to the BloodHound UI | Engagements RW; scans read; release/reports RW |
| P-02 | Curtis Ryan | cryan | Offensive Security, tester (restaurants, wireless) | Active | nmap SYN/UDP/OS scans, masscan, packet capture on ens224, Metasploit | OffSec VPN | Raw-socket scans and capture. The CIFS mounts in March were a one-off; smbclient does the job now. | None | Engagements RW; scans read; release/reports RW |
| P-03 | Keoni Bailey | kbailey | Offensive Security, tester (web apps) | Active | nmap SYN/UDP scans, Metasploit, BloodHound CE. Burp on laptop runs through this box to internal web apps (ssh -D), most weeks | OffSec VPN | Raw-socket nmap. Edit /etc/hosts for virtual hosts under test. Restart the BloodHound stack. | Local forward to the BloodHound UI; SOCKS (-D) to in-scope web apps | Engagements RW; scans read; release/reports RW |
| P-04 | Kavita Snyder | ksnyder | Vulnerability Management | Active | Runs Nessus from the web UI; copies .nessus exports up to /srv/scans | VM VPN | Restart nessusd; force a plugin update (nessuscli update --all) | None | Scans RW. No engagement data |
| P-05 | Billy Crawford | bcrawford | Linux Platform Operations | Active | Patching, packages, all administration. Platform admin of record | PAM gateway only | Full root | None | As admin |
| P-06 | Brittany Greene | bgreene | Engagement Coordination (GRC) | Active | Picks up issued reports (PDF) and sends them to system owners | GRC VPN | None | None | release/reports read only, SFTP. No shell |
| P-07 | Backup pull | svc\_bkup | Service account. Owner: B. Crawford | Active | Nightly 01:30 rsync pull from orl-bkp-03 | orl-bkp-03 | Read all of /srv | None | /srv read only |
| P-08 | OffSec shared | offsec | Shared account. Owner: D. Ross | Active | No more logins from this change on. Still owns files under /srv and /opt and runs the nightly capture roll-off (S-13) | None | None | None | Owner of older engagement files |
| P-09 | Elijah Arnold | earnold | Contractor, Redfern Security | Closed | SOW RS-2025-118 ended 30 Apr 2026. Files stay with 2026-10\_ad-review | None | None | None | None |
| P-10 | Luis Powell | lpowell | Was Offensive Security | Closed | Moved to Detection Engineering 23 Feb 2026 | None | None | None | None |
| P-11 | Virginia Armstrong | varmstrong | Manager, Offensive Security | Closed | Does not use the box | None | None | None | None |

**Sheet: Services**

| What orl-asmt-02 runs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Host orl-asmt-02  \|  Register AR-ASMT02-2026Q2  \|  Reviewed 8 May 2026, V. Armstrong  \|  Next review Aug 2026 |   |   |   |   |   |   |   |
| Ref | Service | Unit or file | Listens on | Used by | Owner | Notes | Status |
| S-01 | SSH / SFTP | ssh | tcp/22 on ens192 | P-01 to P-07 | B. Crawford |   | Current |
| S-02 | Nessus | nessusd | tcp/8834 on ens192 | P-01, P-04 | K. Snyder | Web UI. Scans leave on ens224. Plugins come through the proxy. | Current |
| S-03 | Metasploit database | postgresql@14-main | tcp/5432 | P-01, P-02, P-03 | D. Ross | Only msfconsole on this box talks to it. The msf user and password stay as they are. | Current |
| S-04 | BloodHound CE | bloodhound, docker, containerd | UI on tcp/8080 | P-01, P-03 | D. Ross | From this change on the UI is reached by ssh -L only. Nobody uses the Neo4j browser or bolt from outside the stack. | Current |
| S-05 | Zabbix agent | zabbix-agent2 | tcp/10050 on ens192 | Platform monitoring | B. Crawford | Passive checks only. No remote commands. | Current |
| S-06 | Wazuh agent | wazuh-agent | outbound | SOC | SOC |   | Current |
| S-07 | Log forwarding | rsyslog | outbound | SOC | SOC | TLS to SIEM | Current |
| S-08 | Audit | auditd | none | SOC | SOC |   | Current |
| S-09 | Time | chrony | outbound | Host | B. Crawford |   | Current |
| S-10 | Security patches | unattended-upgrades and the apt timers | outbound | Host | B. Crawford |   | Current |
| S-11 | VM tools | open-vm-tools, vgauth | none | Host | B. Crawford |   | Current |
| S-12 | Callback listeners | started by hand from Metasploit | tcp/8443 and tcp/50000-50019 on ens224 | P-01, P-02, P-03 | D. Ross | Up only while a test is running. Port 4444 dropped in March. | Current |
| S-13 | Capture roll-off | cron (offsec crontab) | none | P-08 | D. Ross | Deletes captures older than 180 days. Retention rule, must keep running. | Current |
| S-14 | FTP report drop | vsftpd, account ftpreports | tcp/21 |   |   | Replaced by SFTP in February 2026. /srv/ftp is empty. | Retired |
| S-15 | Copy to orl-asmt-01 | nfs-server, smbd, cron syncshare | tcp/2049, 445 |   |   | orl-asmt-01 was switched off 27 Feb 2026. Nothing else mounts the share. | Retired |
| S-16 | Sliver C2 | sliver | tcp/8888, 31337 |   |   | Runs on orl-asmt-03 since February 2026. | Retired |
| S-17 | Payload hosting | apache2 | tcp/80 |   |   | Moved to orl-asmt-03 with Sliver. /var/www/html holds only the default page. | Retired |
| S-18 | Remote desktop | xrdp | tcp/3389 |   |   | Last user was E. Arnold. | Retired |
| S-19 | SNMP polling | snmpd | udp/161 |   |   | Platform moved to Zabbix in February 2026. | Retired |
| S-20 | capstart | /usr/local/bin/capstart (setuid) | none |   |   | L. Powell's capture wrapper. Nobody uses it. | Retired |

**Sheet: Flows**

| Network flows orl-asmt-02 needs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Host orl-asmt-02  \|  Register AR-ASMT02-2026Q2  \|  Reviewed 8 May 2026, V. Armstrong  \|  Next review Aug 2026 |   |   |   |   |   |   |   |
| Ref | Dir | Interface | Source | Destination | Port | What it is | Notes |
| F-01 | In | ens192 | OffSec VPN 10.44.200.0/26 | this host | tcp/22 | SSH, testers |   |
| F-02 | In | ens192 | VM VPN 10.44.201.0/27 | this host | tcp/22 | SSH, K. Snyder |   |
| F-03 | In | ens192 | GRC VPN 10.44.201.64/27 | this host | tcp/22 | SFTP, B. Greene |   |
| F-04 | In | ens192 | PAM gateway 10.44.12.10 | this host | tcp/22 | SSH, B. Crawford |   |
| F-05 | In | ens192 | orl-bkp-03 10.44.12.30 | this host | tcp/22 | Backup pull |   |
| F-06 | In | ens192 | OffSec VPN 10.44.200.0/26, VM VPN 10.44.201.0/27 | this host | tcp/8834 | Nessus UI |   |
| F-07 | In | ens192 | Zabbix 10.44.12.41 | this host | tcp/10050, ICMP echo | Monitoring |   |
| F-08 | In | ens224 | Standing scope (Scope sheet) | this host | tcp/8443, tcp/50000-50019 | Test callbacks |   |
| F-09 | Out | ens192 | this host | 10.44.10.10, 10.44.10.11 | udp/53, tcp/53 | DNS |   |
| F-10 | Out | ens192 | this host | 10.44.10.10, 10.44.10.11 | udp/123 | NTP |   |
| F-11 | Out | ens192 | this host | repo.halvorsenpike.com 10.44.12.50 | tcp/443 | apt and container images |   |
| F-12 | Out | ens192 | this host | proxy 10.44.12.60 | tcp/3128 | Nessus plugin updates |   |
| F-13 | Out | ens192 | this host | SIEM 10.44.30.15 | tcp/6514 | Syslog over TLS |   |
| F-14 | Out | ens192 | this host | Wazuh manager 10.44.30.20 | tcp/1514 | Agent events |   |
| F-15 | Out | ens192 | this host | git.halvorsenpike.com 10.44.12.70 | tcp/443 | Tool mirror. Public GitHub and PyPI are mirrored here; no direct internet from this box |   |
| F-16 | Out | ens224 | this host | Standing scope (Scope sheet) | any | Scanning and testing | Testers and Nessus |

**Sheet: Scope**

| Standing test scope |   |   |   |   |
|---|---|---|---|---|
| Host orl-asmt-02  \|  Register AR-ASMT02-2026Q2  \|  Reviewed 8 May 2026, V. Armstrong  \|  Next review Aug 2026 |   |   |   |   |
| Ref | Network | Range | Standing | Notes |
| SC-1 | Corporate data center | 10.50.0.0/16 | Open | Except 10.50.240.0/24, storage controllers. They fell over during the October 2024 scan. Never scan; there is no window. |
| SC-2 | Restaurant Support Center campus | 10.70.0.0/16 | Open |   |
| SC-3 | Restaurant networks | 10.128.0.0/12 | Open | One /24 per restaurant |
| SC-4 | Cardholder data environment | 10.60.8.0/22 | Window only | Open only during PCI segmentation tests. Last window 9-20 Mar 2026, next 8-19 Jun 2026. Closed at all other times. Platform Ops opens and closes it under the test's own change. |
| SC-5 | Franchise partner extranet | 10.66.0.0/16 | Not ours | Never in scope |

## Crawford\_2026-05-12\_platform\_side.eml

[Open the file](inputs/Crawford_2026-05-12_platform_side.eml) · email, 2 KB

```
From: Billy Crawford <billy.crawford@halvorsenpike.com>
To: Dylan Ross <dylan.ross@halvorsenpike.com>
Cc: Virginia Armstrong <virginia.armstrong@halvorsenpike.com>
Date: Tue, 12 May 2026 15:47:09 -0400
Subject: orl-asmt-02 lockdown, CHG0084127: Platform side

Dylan,

State capture from Monday went to Virginia this morning. What I need from your side for
CHG0084127:

1. I run it, Thursday 21 May, 22:00 to 23:30. I'll be root on the vCenter console, bash, so
   a bad SSH or firewall rule won't cut me off. I take a VM snapshot first and keep it for 7
   days.

2. Give me apply.sh and rollback.sh at the top of the zip. I unpack it in /root/CHG0084127
   and run from there. Rollback has to work with the network down.

3. My own access stays as it is: full sudo with my password, coming from the PAM gateway and
   nowhere else. Root's password is sealed in the vault for console use. Root's SSH key is
   left over from the template, and so is the whole ubuntu account. Neither is used.

4. The backup job on orl-bkp-03 makes three pulls a night: /srv/engagements, /srv/scans,
   /srv/release. It calls "sudo rsync" on your end today. It only needs to read /srv. The
   job is mine, so if you change how it comes in, tell me the path and the rsync-path
   setting to put in it and I'll change it in the same window.

5. Wazuh talks on 1514 only. 1515 is for enrolment and this agent is already enrolled.

6. Cron mail goes to a relay nobody reads. No need for a mail server on the box.

7. This is a VMware guest on plain LVM. No multipath, no iSCSI, no modem, no Bluetooth. No
   snaps. udisks2 isn't needed either. I have checked that apt will purge all of those, and
   everything marked Retired in your register, without pulling out anything you keep. cloud-
   init is already switched off and won't rewrite its SSH or sudo files.

8. From now on package installs come to me as a ticket. unattended-upgrades keeps running
   nightly, and it does update nmap, tcpdump and the rest when there's a fix.

9. setfacl, setcap and nft are all installed. There is no Ansible on this VLAN, so plain
   shell please.

Billy

Billy Crawford
Linux Platform Operations
Halvorsen & Pike Restaurants, Inc. | Restaurant Support Center, Orlando
```

## ISS-214\_rev6.pdf

[Open the file](inputs/ISS-214_rev6.pdf) · PDF, 52 KB

```
--- page 1 of 2 ---
Halvorsen & Pike Restaurants, Inc.   |   Information Security   |   Internal
ISS-214  Least Functionality and Least Access: Linux 
Servers
Owner
Approved by
Applies to
Replaces
Security Architecture
CISO, 22 January 2026
All Linux servers, 
including security tooling
Rev 5, March 2024
1  Purpose
A server runs only what its access register says it runs, and each account on it can do only what the 
register says that person or service needs. Anything the register does not list is removed.
2  Access register
2.1
Each server has a register naming its users, services and network flows. The system owner 
reviews it every quarter.
2.2
The register is the authority. Past use in a log is not a reason to keep access.
2.3
The base operating system units in Appendix A need no register entry.
3  Least functionality
3.1
Purge the packages of any service that is not on the register. If something on the register 
depends on the package, stop, disable and mask the unit instead and say so in the change 
worksheet.
3.2
Bind each listener to the narrowest address that works. A service used only from the host itself 
listens on loopback. A service used on one interface listens on that interface's address.
3.3
Run a host firewall that starts at boot and denies by default inbound, outbound and forwarded 
traffic. Allow the registered flows by source, destination, port and interface. Log drops at a limited 
rate.
3.4
Remove setuid files, scheduled jobs and unit files that belong to retired services.
4  Least access
4.1
People log in with named accounts. Shared accounts do not log in.
4.2
Only the platform admin of record has full root. Membership of a group that amounts to root 
(sudo, docker, lxd, disk) counts as full root.
4.3
Every other sudo rule names one full command with its arguments, for named people or a group 
made up only of people who need it. No wildcards. No command that lets the caller reach a shell, 
run code of their choice, or read or write a file of their choice as root. sudoedit of one named file is 
allowed, if the file does not itself lead to root.
4.4
People enter their password for sudo. NOPASSWD is for service accounts only.
4.5
SSH: keys only, no root login, no X11, agent or remote forwarding. An allow list decides who can 
log in, and from where if the register gives a source. Local forwarding only for people whose 
register entry calls for it, and only to the destinations it names. Log level VERBOSE.
ISS-214 rev 6   Effective 1 February 2026

--- page 2 of 2 ---
Halvorsen & Pike Restaurants, Inc.   |   Information Security   |   Internal
4.6
Multi-factor is provided by the VPN profiles and the PAM gateway. No second prompt is needed 
on the server.
4.7
Idle shells close after 15 minutes.
4.8
Data directories are closed to other users. Group and ACL entries follow the Data column of the 
register. Default umask is 027.
4.9
Service accounts that pull or push files are held to the one command and path they need, on the 
server side.
4.10
Closing a person's account: lock the password, expire the account, set the shell to nologin, take it 
out of every supplementary group, and remove its keys. Keep the home directory for 90 days; do 
not delete it or the user's files. A shared or service account that still owns files or runs a job is 
locked but not expired.
5  Change package
5.1
The package holds the configuration files laid out as they sit on the server, one script that applies 
them, one that rolls them back, and the change worksheet in Appendix B.
5.2
The apply script backs up every file it touches, checks each configuration before it loads it, stops 
on the first error, and can be run twice without harm.
5.3
The rollback script puts back configuration, accounts, groups and file access. Purged packages 
may be restored from the pre-change snapshot instead.
5.4
Nothing in the package may need internet access.
Appendix A  Base units, Ubuntu 22.04
apparmor, apport, console-setup, cron, dbus, dpkg-db-backup.timer, e2scrub_all.timer, fstrim.timer, 
getty@, grub-common, keyboard-setup, logrotate.timer, lvm2-monitor, man-db.timer, motd-news.timer, 
networkd-dispatcher, nftables, polkit, remote-fs.target, setvtrgb, systemd-* (journald, logind, networkd, 
resolved, udevd).
Appendix B  Change worksheet
Excel, one row per item: every service or listener, account, privileged group or sudo grant, setuid file, 
scheduled job, and directory the change touches or deliberately leaves alone.
Column
What goes in it
Item
Name of the unit, account, rule, file or port
Type
Service, Listener, Account, Privilege, Job, File or 
Directory
Today
Current state, from the host
Action
Keep, Change or Remove
After
State once the change is applied
Register ref
P-, S-, F- or SC- number, or "none"
Check
Command the operator runs to confirm it, and what it 
should show
ISS-214 rev 6   Effective 1 February 2026
```

## flows\_90d\_orl-asmt-02.csv

[Open the file](inputs/flows_90d_orl-asmt-02.csv) · CSV table, 8 KB

| direction | interface | source | destination | proto | dest\_port | flows | first\_seen | last\_seen |
|---|---|---|---|---|---|---|---|---|
| in | ens192 | 10.44.12.10 | 10.44.16.22 | tcp | 22 | 9 | 2026-02-11 | 2026-05-08 |
| in | ens192 | 10.44.12.30 | 10.44.16.22 | tcp | 22 | 270 | 2026-02-10 | 2026-05-10 |
| in | ens192 | 10.44.12.40 | 10.44.16.22 | udp | 161 | 2304 | 2026-02-10 | 2026-02-18 |
| in | ens192 | 10.44.12.41 | 10.44.16.22 | tcp | 10050 | 171360 | 2026-02-11 | 2026-05-10 |
| in | ens192 | 10.44.12.41 | 10.44.16.22 | icmp | echo | 127240 | 2026-02-11 | 2026-05-10 |
| in | ens192 | 10.44.16.21 | 10.44.16.22 | tcp | 2049 | 52 | 2026-02-10 | 2026-02-27 |
| in | ens192 | 10.44.200.14 | 10.44.16.22 | tcp | 22 | 7 | 2026-02-10 | 2026-02-20 |
| in | ens192 | 10.44.200.14 | 10.44.16.22 | tcp | 5432 | 14 | 2026-02-10 | 2026-02-19 |
| in | ens192 | 10.44.200.14 | 10.44.16.22 | tcp | 8888 | 21 | 2026-02-10 | 2026-02-13 |
| in | ens192 | 10.44.200.17 | 10.44.16.22 | tcp | 22 | 55 | 2026-02-11 | 2026-05-08 |
| in | ens192 | 10.44.200.21 | 10.44.16.22 | tcp | 22 | 63 | 2026-02-10 | 2026-05-08 |
| in | ens192 | 10.44.200.21 | 10.44.16.22 | tcp | 8080 | 188 | 2026-02-12 | 2026-05-08 |
| in | ens192 | 10.44.200.21 | 10.44.16.22 | tcp | 8834 | 122 | 2026-02-11 | 2026-05-08 |
| in | ens192 | 10.44.200.26 | 10.44.16.22 | tcp | 22 | 53 | 2026-02-10 | 2026-05-08 |
| in | ens192 | 10.44.200.26 | 10.44.16.22 | tcp | 8080 | 241 | 2026-02-10 | 2026-05-07 |
| in | ens192 | 10.44.200.33 | 10.44.16.22 | tcp | 22 | 14 | 2026-04-13 | 2026-04-29 |
| in | ens192 | 10.44.200.33 | 10.44.16.22 | tcp | 3389 | 9 | 2026-04-13 | 2026-04-23 |
| in | ens192 | 10.44.200.33 | 10.44.16.22 | tcp | 8080 | 36 | 2026-04-14 | 2026-04-28 |
| in | ens192 | 10.44.201.11 | 10.44.16.22 | tcp | 22 | 22 | 2026-02-10 | 2026-05-07 |
| in | ens192 | 10.44.201.11 | 10.44.16.22 | tcp | 8834 | 1904 | 2026-02-10 | 2026-05-09 |
| in | ens192 | 10.44.201.71 | 10.44.16.22 | tcp | 22 | 14 | 2026-02-16 | 2026-05-07 |
| in | ens192 | 10.70.18.44 | 10.44.16.22 | tcp | 22 | 14 | 2026-02-10 | 2026-03-20 |
| in | ens192 | 10.70.22.31 | 10.44.16.22 | tcp | 21 | 3 | 2026-02-10 | 2026-02-12 |
| in | ens192 | 10.70.41.16 | 10.44.16.22 | tcp | 22 | 5 | 2026-03-09 | 2026-04-23 |
| in | ens192 | 10.70.41.16 | 10.44.16.22 | tcp | 445 | 6 | 2026-03-18 | 2026-03-18 |
| in | ens224 | 10.50.12.61 | 10.44.17.22 | tcp | 8443 | 9 | 2026-04-15 | 2026-04-22 |
| in | ens224 | 10.50.31.17 | 10.44.17.22 | tcp | 4444 | 5 | 2026-02-18 | 2026-02-19 |
| in | ens224 | 10.50.64.20 | 10.44.17.22 | tcp | 50000 | 6 | 2026-04-21 | 2026-04-21 |
| in | ens224 | 10.50.77.8 | 10.44.17.22 | tcp | 50001 | 4 | 2026-05-05 | 2026-05-06 |
| in | ens224 | 10.60.9.24 | 10.44.17.22 | tcp | 4444 | 2 | 2026-03-12 | 2026-03-12 |
| in | ens224 | 10.60.9.24 | 10.44.17.22 | tcp | 8443 | 11 | 2026-03-13 | 2026-03-17 |
| in | ens224 | 10.60.10.40 | 10.44.17.22 | tcp | 50003 | 3 | 2026-03-18 | 2026-03-18 |
| in | ens224 | 10.70.14.52 | 10.44.17.22 | tcp | 80 | 4 | 2026-02-11 | 2026-02-12 |
| in | ens224 | 10.70.30.118 | 10.44.17.22 | tcp | 80 | 2 | 2026-02-12 | 2026-02-13 |
| in | ens224 | 10.134.88.14 | 10.44.17.22 | tcp | 8443 | 7 | 2026-04-08 | 2026-04-09 |
| out | ens192 | 10.44.16.22 | 10.44.10.10 | udp | 123 | 8952 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.10.10 | udp | 53 | 214870 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.10.10 | tcp | 53 | 388 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.10.11 | udp | 123 | 1254 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.10.11 | udp | 53 | 30112 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.10.25 | tcp | 25 | 173 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.12.50 | tcp | 443 | 1466 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.12.60 | tcp | 3128 | 2207 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.12.70 | tcp | 443 | 312 | 2026-02-10 | 2026-05-08 |
| out | ens192 | 10.44.16.22 | 10.44.16.21 | tcp | 22 | 4320 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.30.15 | tcp | 6514 | 96 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 10.44.30.20 | tcp | 1514 | 131 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 140.82.112.4 | tcp | 443 | 44 | 2026-02-16 | 2026-05-05 |
| out | ens192 | 10.44.16.22 | 140.82.114.3 | tcp | 443 | 37 | 2026-02-16 | 2026-04-28 |
| out | ens192 | 10.44.16.22 | 151.101.0.223 | tcp | 443 | 58 | 2026-02-16 | 2026-04-24 |
| out | ens192 | 10.44.16.22 | 185.125.188.54 | tcp | 443 | 361 | 2026-02-10 | 2026-05-10 |
| out | ens192 | 10.44.16.22 | 185.125.188.58 | tcp | 443 | 349 | 2026-02-10 | 2026-05-10 |
| out | ens224 | 10.44.17.22 | 10.50.4.0/24 | any | many | 897515 | 2026-02-13 | 2026-05-09 |
| out | ens224 | 10.44.17.22 | 10.50.8.0/24 | any | many | 551402 | 2026-02-14 | 2026-05-09 |
| out | ens224 | 10.44.17.22 | 10.50.12.0/24 | any | many | 979037 | 2026-02-14 | 2026-05-09 |
| out | ens224 | 10.44.17.22 | 10.50.16.0/24 | any | many | 841890 | 2026-02-14 | 2026-05-09 |
| out | ens224 | 10.44.17.22 | 10.50.20.0/24 | any | many | 1055244 | 2026-02-14 | 2026-05-09 |
| out | ens224 | 10.44.17.22 | 10.50.24.0/24 | any | many | 865655 | 2026-02-13 | 2026-05-09 |
| out | ens224 | 10.44.17.22 | 10.50.31.0/24 | any | many | 996203 | 2026-02-14 | 2026-05-09 |

… (52 more rows in the original file)

## orl-asmt-02\_state\_2026-05-11.txt

[Open the file](inputs/orl-asmt-02_state_2026-05-11.txt) · text, 27 KB

```
collect-state.sh v1.6   host: orl-asmt-02   run by: bcrawford (root)   2026-05-11 08:12:44 EDT
Read-only capture. Section headers show the command or file. Nothing on the host was changed.

######## hostnamectl; uptime
 Static hostname: orl-asmt-02
       Icon name: computer-vm
         Chassis: vm
  Virtualization: vmware
Operating System: Ubuntu 22.04.5 LTS
          Kernel: Linux 5.15.0-171-generic
    Architecture: x86-64
 08:12:45 up 24 days,  9:51,  2 users,  load average: 0.31, 0.22, 0.18

######## ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
ens192           UP             10.44.16.22/26
ens224           UP             10.44.17.22/24
docker0          DOWN           172.17.0.1/16
br-bhce          UP             172.28.0.1/24
veth3c1f0a2@if9  UP
veth71be94d@if11 UP
vetha90d2e6@if13 UP

######## ip route
default via 10.44.16.1 dev ens192 proto static
10.44.16.0/26 dev ens192 proto kernel scope link src 10.44.16.22
10.44.17.0/24 dev ens224 proto kernel scope link src 10.44.17.22
10.50.0.0/16 via 10.44.17.1 dev ens224 proto static
10.60.8.0/22 via 10.44.17.1 dev ens224 proto static
10.70.0.0/16 via 10.44.17.1 dev ens224 proto static
10.128.0.0/12 via 10.44.17.1 dev ens224 proto static
172.17.0.0/16 dev docker0 proto kernel scope link src 172.17.0.1 linkdown
172.28.0.0/24 dev br-bhce proto kernel scope link src 172.28.0.1

######## sysctl net.ipv4.ip_forward net.bridge.bridge-nf-call-iptables net.ipv6.conf.ens192.disable_ipv6 net.ipv6.conf.ens224.disable_ipv6
net.ipv4.ip_forward = 1
net.bridge.bridge-nf-call-iptables = 1
net.ipv6.conf.ens192.disable_ipv6 = 1
net.ipv6.conf.ens224.disable_ipv6 = 1

######## /etc/passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
sync:x:4:65534:sync:/bin:/bin/sync
man:x:6:12:man:/var/cache/man:/usr/sbin/nologin
lp:x:7:7:lp:/var/spool/lpd:/usr/sbin/nologin
mail:x:8:8:mail:/var/mail:/usr/sbin/nologin
www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin
backup:x:34:34:backup:/var/backups:/usr/sbin/nologin
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
_apt:x:100:65534::/nonexistent:/usr/sbin/nologin
systemd-network:x:101:102:systemd Network Management,,,:/run/systemd:/usr/sbin/nologin
systemd-resolve:x:102:103:systemd Resolver,,,:/run/systemd:/usr/sbin/nologin
messagebus:x:103:104::/nonexistent:/usr/sbin/nologin
syslog:x:104:110::/home/syslog:/usr/sbin/nologin
sshd:x:105:65534::/run/sshd:/usr/sbin/nologin
tcpdump:x:106:113::/nonexistent:/usr/sbin/nologin
_chrony:x:107:115:Chrony daemon,,,:/var/lib/chrony:/usr/sbin/nologin
_rpc:x:108:65534::/run/rpcbind:/usr/sbin/nologin
statd:x:109:65534::/var/lib/nfs:/usr/sbin/nologin
avahi:x:110:118:Avahi mDNS daemon,,,:/run/avahi-daemon:/usr/sbin/nologin
postgres:x:111:119:PostgreSQL administrator,,,:/var/lib/postgresql:/bin/bash
postfix:x:112:120::/var/spool/postfix:/usr/sbin/nologin
xrdp:x:113:122::/run/xrdp:/usr/sbin/nologin
ftp:x:114:123:ftp daemon,,,:/srv/ftp:/usr/sbin/nologin
Debian-snmp:x:115:124::/var/lib/snmp:/bin/false
zabbix:x:116:125::/var/lib/zabbix:/usr/sbin/nologin
wazuh:x:117:126::/var/ossec:/sbin/nologin
sliver:x:997:997:Sliver C2:/opt/sliver:/bin/bash
svc_bkup:x:998:998:Backup pull:/home/svc_bkup:/bin/bash
ubuntu:x:1000:1000:Ubuntu:/home/ubuntu:/bin/bash
offsec:x:1001:1001:OffSec shared:/home/offsec:/bin/bash
dross:x:1002:1002:Dylan Ross:/home/dross:/bin/bash
lpowell:x:1003:1003:Luis Powell:/home/lpowell:/bin/bash
cryan:x:1004:1004:Curtis Ryan:/home/cryan:/bin/bash
varmstrong:x:1005:1005:Virginia Armstrong:/home/varmstrong:/bin/bash
kbailey:x:1006:1006:Keoni Bailey:/home/kbailey:/bin/zsh
ksnyder:x:1007:1007:Kavita Snyder:/home/ksnyder:/bin/bash
bcrawford:x:1008:1008:Billy Crawford:/home/bcrawford:/bin/bash
earnold:x:1009:1009:Elijah Arnold (Redfern):/home/earnold:/bin/bash
bgreene:x:1010:1010:Brittany Greene:/home/bgreene:/bin/bash
ftpreports:x:1011:1011:Report drop:/srv/ftp/reports:/bin/bash

######## /etc/group (groups with members, plus user private groups left out)
adm:x:4:syslog,ubuntu,dross,lpowell
sudo:x:27:ubuntu,dross,cryan,bcrawford,earnold
plugdev:x:46:ubuntu
lxd:x:116:ubuntu,dross
wireshark:x:121:
ssl-cert:x:127:postgres,xrdp
sambashare:x:128:offsec
docker:x:996:dross,lpowell,cryan,kbailey,earnold,offsec
offsec:x:1001:dross,lpowell,cryan,varmstrong,kbailey,ksnyder,earnold,bgreene,svc_bkup

######## passwd -S (accounts with a login shell)
root P 09/18/2024 0 99999 7 -1
postgres L 09/18/2024 0 99999 7 -1
sliver L 10/06/2025 0 99999 7 -1
svc_bkup L 11/14/2024 0 99999 7 -1
ubuntu P 09/18/2024 0 99999 7 -1
offsec P 09/24/2024 0 99999 7 -1
dross P 02/03/2026 0 99999 7 -1
lpowell P 08/11/2025 0 99999 7 -1
cryan P 01/20/2026 0 99999 7 -1
varmstrong P 03/17/2025 0 99999 7 -1
kbailey P 03/02/2026 0 99999 7 -1
ksnyder P 12/15/2025 0 99999 7 -1
bcrawford P 04/06/2026 0 99999 7 -1
earnold P 10/13/2025 0 99999 7 -1
bgreene P 02/16/2026 0 99999 7 -1
ftpreports P 11/04/2024 0 99999 7 -1

######## authorized_keys (type, comment, options)
/root/.ssh/authorized_keys          ssh-rsa      packer-build@tmpl-2204            (no options)
/home/ubuntu/.ssh/authorized_keys   ssh-rsa      packer-build@tmpl-2204            (no options)
/home/offsec/.ssh/authorized_keys   ssh-ed25519  dross@hp-lt-40417                 (no options)
/home/offsec/.ssh/authorized_keys   ssh-ed25519  lpowell@hp-lt-38820               (no options)
/home/offsec/.ssh/authorized_keys   ssh-ed25519  cryan@hp-lt-41102                 (no options)
/home/offsec/.ssh/authorized_keys   ssh-ed25519  earnold@redfern-mbp               (no options)
/home/dross/.ssh/authorized_keys    ssh-ed25519  dross@hp-lt-40417                 (no options)
/home/lpowell/.ssh/authorized_keys  ssh-ed25519  lpowell@hp-lt-38820               (no options)
/home/cryan/.ssh/authorized_keys    ssh-ed25519  cryan@hp-lt-41102                 (no options)
/home/kbailey/.ssh/authorized_keys  ssh-ed25519  kbailey@hp-lt-42250               (no options)
/home/ksnyder/.ssh/authorized_keys  ssh-ed25519  ksnyder@hp-lt-39963               (no options)
/home/bcrawford/.ssh/authorized_keys ssh-ed25519 bcrawford@pam-gw                  (no options)
/home/earnold/.ssh/authorized_keys  ssh-ed25519  earnold@redfern-mbp               (no options)
/home/bgreene/.ssh/authorized_keys  ssh-ed25519  bgreene@hp-lt-40988               (no options)
/home/svc_bkup/.ssh/authorized_keys ssh-ed25519  svc_bkup@orl-bkp-03               (no options)

######## /etc/sudoers (comments stripped)
Defaults        env_reset
Defaults        mail_badpass
Defaults        secure_path="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/snap/bin"
Defaults        use_pty
root    ALL=(ALL:ALL) ALL
%admin  ALL=(ALL) ALL
%sudo   ALL=(ALL:ALL) ALL
@includedir /etc/sudoers.d

######## /etc/sudoers.d/* (each file, comments kept)
==> /etc/sudoers.d/10-offsec <==
# LP 2024-09-24 so tools just work
%offsec ALL=(ALL) NOPASSWD: ALL

==> /etc/sudoers.d/20-nessus <==
ksnyder ALL=(root) NOPASSWD: /usr/bin/systemctl, /opt/nessus/sbin/nessuscli

==> /etc/sudoers.d/30-backup <==
svc_bkup ALL=(root) NOPASSWD: /usr/bin/rsync

==> /etc/sudoers.d/90-cloud-init-users <==
# User rules for ubuntu
ubuntu ALL=(ALL) NOPASSWD:ALL

######## /etc/ssh/sshd_config (comments and blank lines stripped)
Include /etc/ssh/sshd_config.d/*.conf
PermitRootLogin yes
KbdInteractiveAuthentication no
UsePAM yes
AllowAgentForwarding yes
AllowTcpForwarding yes
GatewayPorts yes
X11Forwarding yes
PrintMotd no
AcceptEnv LANG LC_*
Subsystem       sftp    /usr/lib/openssh/sftp-server

######## /etc/ssh/sshd_config.d/*
==> /etc/ssh/sshd_config.d/50-cloud-init.conf <==
PasswordAuthentication yes

######## sshd -V; sshd -T (selected)
OpenSSH_8.9p1 Ubuntu-3ubuntu0.13, OpenSSL 3.0.2 15 Mar 2022
port 22
addressfamily any
listenaddress [::]:22
listenaddress 0.0.0.0:22
usepam yes
logingracetime 120
maxauthtries 6
maxsessions 10
clientaliveinterval 0
clientalivecountmax 3
permitrootlogin yes
pubkeyauthentication yes
kerberosauthentication no
gssapiauthentication no
passwordauthentication yes
kbdinteractiveauthentication no
permitemptypasswords no
x11forwarding yes
allowtcpforwarding yes
allowagentforwarding yes
allowstreamlocalforwarding yes
gatewayports yes
permittunnel no
permituserenvironment no
permitopen any
loglevel INFO
authorizedkeysfile .ssh/authorized_keys .ssh/authorized_keys2
subsystem sftp /usr/lib/openssh/sftp-server

######## ss -tulpn (queues left out)
Netid State   Local Address:Port      Process
tcp   LISTEN  0.0.0.0:22              users:(("sshd",pid=1012))
tcp   LISTEN  [::]:22                 users:(("sshd",pid=1012))
tcp   LISTEN  *:21                    users:(("vsftpd",pid=1033))
tcp   LISTEN  0.0.0.0:25              users:(("master",pid=1877))
tcp   LISTEN  [::]:25                 users:(("master",pid=1877))
tcp   LISTEN  *:80                    users:(("apache2",pid=1140),("apache2",pid=1143),("apache2",pid=1144))
tcp   LISTEN  0.0.0.0:111             users:(("rpcbind",pid=702),("systemd",pid=1))
tcp   LISTEN  0.0.0.0:139             users:(("smbd",pid=1402))
tcp   LISTEN  0.0.0.0:445             users:(("smbd",pid=1402))
tcp   LISTEN  0.0.0.0:2049            (kernel nfsd)
tcp   LISTEN  0.0.0.0:20048           users:(("rpc.mountd",pid=934))
tcp   LISTEN  0.0.0.0:38113           users:(("rpc.statd",pid=931))
tcp   LISTEN  *:3389                  users:(("xrdp",pid=1290))
tcp   LISTEN  [::1]:3350              users:(("xrdp-sesman",pid=1201))
tcp   LISTEN  127.0.0.1:631           users:(("cupsd",pid=15533))
tcp   LISTEN  0.0.0.0:5432            users:(("postgres",pid=1098))
tcp   LISTEN  0.0.0.0:7474            users:(("docker-proxy",pid=2304))
tcp   LISTEN  0.0.0.0:7687            users:(("docker-proxy",pid=2317))
tcp   LISTEN  0.0.0.0:8080            users:(("docker-proxy",pid=2341))
tcp   LISTEN  0.0.0.0:8834            users:(("nessusd",pid=1066))
tcp   LISTEN  *:8888                  users:(("sliver-server",pid=1069))
tcp   LISTEN  *:31337                 users:(("sliver-server",pid=1069))
tcp   LISTEN  *:10050                 users:(("zabbix_agent2",pid=1021))
tcp   LISTEN  127.0.0.1:40221         users:(("containerd",pid=1005))
tcp   LISTEN  127.0.0.53%lo:53        users:(("systemd-resolve",pid=811))
udp   UNCONN  127.0.0.53%lo:53        users:(("systemd-resolve",pid=811))
udp   UNCONN  0.0.0.0:111             users:(("rpcbind",pid=702),("systemd",pid=1))
udp   UNCONN  0.0.0.0:137             users:(("nmbd",pid=1188))
udp   UNCONN  0.0.0.0:138             users:(("nmbd",pid=1188))
udp   UNCONN  0.0.0.0:161             users:(("snmpd",pid=1025))
udp   UNCONN  127.0.0.1:323           users:(("chronyd",pid=990))
udp   UNCONN  0.0.0.0:631             users:(("cups-browsed",pid=15540))
udp   UNCONN  0.0.0.0:5353            users:(("avahi-daemon",pid=868))
udp   UNCONN  0.0.0.0:51877           users:(("avahi-daemon",pid=868))

######## systemctl list-units --type=service --state=running (unit names)
apache2.service                   loaded active running
auditd.service                    loaded active running
avahi-daemon.service              loaded active running
bluetooth.service                 loaded active running
chrony.service                    loaded active running
containerd.service                loaded active running
cron.service                      loaded active running
cups.service                      loaded active running
cups-browsed.service              loaded active running
dbus.service                      loaded active running
docker.service                    loaded active running
getty@tty1.service                loaded active running
ModemManager.service              loaded active running
multipathd.service                loaded active running
nessusd.service                   loaded active running
networkd-dispatcher.service       loaded active running
nmbd.service                      loaded active running
nfs-idmapd.service                loaded active running
nfs-mountd.service                loaded active running
open-vm-tools.service             loaded active running
polkit.service                    loaded active running
postfix@-.service                 loaded active running
postgresql@14-main.service        loaded active running
rpcbind.service                   loaded active running
rpc-statd.service                 loaded active running
rsyslog.service                   loaded active running
sliver.service                    loaded active running
smbd.service                      loaded active running
snapd.service                     loaded active running
snmpd.service                     loaded active running
ssh.service                       loaded active running
systemd-journald.service          loaded active running
systemd-logind.service            loaded active running
systemd-networkd.service          loaded active running
systemd-resolved.service          loaded active running
systemd-udevd.service             loaded active running
udisks2.service                   loaded active running
unattended-upgrades.service       loaded active running
vgauth.service                    loaded active running
vsftpd.service                    loaded active running
wazuh-agent.service               loaded active running
xrdp.service                      loaded active running
xrdp-sesman.service               loaded active running
zabbix-agent2.service             loaded active running
bloodhound.service                loaded active exited
nfs-server.service                loaded active exited

######## systemctl list-unit-files --state=enabled
apache2.service                   enabled
apparmor.service                  enabled
apport.service                    enabled
auditd.service                    enabled
avahi-daemon.service              enabled
bloodhound.service                enabled
bluetooth.service                 enabled
chrony.service                    enabled
console-setup.service             enabled
containerd.service                enabled
cron.service                      enabled
cups.service                      enabled
cups-browsed.service              enabled
docker.service                    enabled
getty@.service                    enabled
grub-common.service               enabled
iscsi.service                     enabled
keyboard-setup.service            enabled
lvm2-monitor.service              enabled
ModemManager.service              enabled
multipathd.service                enabled
nessusd.service                   enabled
networkd-dispatcher.service       enabled
nfs-server.service                enabled
nmbd.service                      enabled
open-iscsi.service                enabled
open-vm-tools.service             enabled
postfix.service                   enabled
postgresql.service                enabled
rpcbind.service                   enabled
rsyslog.service                   enabled
setvtrgb.service                  enabled
sliver.service                    enabled
smbd.service                      enabled
snapd.service                     enabled
snapd.apparmor.service            enabled
snapd.seeded.service              enabled
snmpd.service                     enabled
ssh.service                       enabled
systemd-networkd.service          enabled
systemd-resolved.service          enabled
udisks2.service                   enabled
unattended-upgrades.service       enabled
vgauth.service                    enabled
vsftpd.service                    enabled
wazuh-agent.service               enabled
xrdp.service                      enabled
xrdp-sesman.service               enabled
zabbix-agent2.service             enabled
avahi-daemon.socket               enabled
cups.socket                       enabled
docker.socket                     enabled
iscsid.socket                     enabled
multipathd.socket                 enabled
rpcbind.socket                    enabled
snapd.socket                      enabled
cups.path                         enabled
nfs-client.target                 enabled
remote-fs.target                  enabled
apt-daily.timer                   enabled
apt-daily-upgrade.timer           enabled
dpkg-db-backup.timer              enabled
e2scrub_all.timer                 enabled
fstrim.timer                      enabled
logrotate.timer                   enabled
man-db.timer                      enabled
motd-news.timer                   enabled
snapd.snap-repair.timer           enabled

######## systemctl is-enabled nftables ufw; ufw status
nftables.service disabled
ufw.service      disabled
Status: inactive

######## iptables -S; iptables -t nat -S (all of it is from Docker)
-P INPUT ACCEPT
-P FORWARD DROP
-P OUTPUT ACCEPT
-N DOCKER
-N DOCKER-ISOLATION-STAGE-1
-N DOCKER-ISOLATION-STAGE-2
-N DOCKER-USER
-A FORWARD -j DOCKER-USER
-A FORWARD -j DOCKER-ISOLATION-STAGE-1
-A FORWARD -o br-bhce -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT
-A FORWARD -o br-bhce -j DOCKER
-A FORWARD -i br-bhce ! -o br-bhce -j ACCEPT
-A FORWARD -i br-bhce -o br-bhce -j ACCEPT
-A DOCKER -d 172.28.0.3/32 ! -i br-bhce -o br-bhce -p tcp -m tcp --dport 7474 -j ACCEPT
-A DOCKER -d 172.28.0.3/32 ! -i br-bhce -o br-bhce -p tcp -m tcp --dport 7687 -j ACCEPT
-A DOCKER -d 172.28.0.4/32 ! -i br-bhce -o br-bhce -p tcp -m tcp --dport 8080 -j ACCEPT
-A DOCKER-ISOLATION-STAGE-1 -i br-bhce ! -o br-bhce -j DOCKER-ISOLATION-STAGE-2
-A DOCKER-ISOLATION-STAGE-1 -j RETURN
-A DOCKER-ISOLATION-STAGE-2 -o br-bhce -j DROP
-A DOCKER-ISOLATION-STAGE-2 -j RETURN
-A DOCKER-USER -j RETURN
-t nat -N DOCKER
-t nat -A PREROUTING -m addrtype --dst-type LOCAL -j DOCKER
-t nat -A OUTPUT ! -d 127.0.0.0/8 -m addrtype --dst-type LOCAL -j DOCKER
-t nat -A POSTROUTING -s 172.28.0.0/24 ! -o br-bhce -j MASQUERADE
-t nat -A DOCKER ! -i br-bhce -p tcp -m tcp --dport 7474 -j DNAT --to-destination 172.28.0.3:7474
-t nat -A DOCKER ! -i br-bhce -p tcp -m tcp --dport 7687 -j DNAT --to-destination 172.28.0.3:7687
-t nat -A DOCKER ! -i br-bhce -p tcp -m tcp --dport 8080 -j DNAT --to-destination 172.28.0.4:8080

######## /etc/systemd/system/bloodhound.service
[Unit]
Description=BloodHound CE (compose)
Requires=docker.service
After=docker.service network-online.target

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/opt/bloodhound
ExecStart=/usr/bin/docker compose up -d
ExecStop=/usr/bin/docker compose down

[Install]
WantedBy=multi-user.target

######## /opt/bloodhound/docker-compose.yml
services:
  app-db:
    image: repo.halvorsenpike.com/docker/library/postgres:16
    restart: unless-stopped
    environment:
      PGUSER: bloodhound
      POSTGRES_USER: bloodhound
      POSTGRES_PASSWORD: ${BH_PG_PW}
      POSTGRES_DB: bloodhound
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks: [bhce]
  graph-db:
    image: repo.halvorsenpike.com/docker/library/neo4j:4.4.42
    restart: unless-stopped
    environment:
      NEO4J_AUTH: neo4j/${BH_NEO_PW}
      NEO4J_dbms_allow__upgrade: "true"
    ports:
      - "0.0.0.0:7687:7687"
      - "0.0.0.0:7474:7474"
    volumes:
      - neo4j-data:/data
    networks: [bhce]
  bloodhound:
    image: repo.halvorsenpike.com/docker/specterops/bloodhound:7
    restart: unless-stopped
    environment:
      bhe_database_connection: user=bloodhound password=${BH_PG_PW} dbname=bloodhound host=app-db
      bhe_neo4j_connection: neo4j://neo4j:${BH_NEO_PW}@graph-db:7687/
    ports:
      - "0.0.0.0:8080:8080"
    depends_on: [app-db, graph-db]
    networks: [bhce]
networks:
  bhce:
    driver_opts:
      com.docker.network.bridge.name: br-bhce
    ipam:
      config:
        - subnet: 172.28.0.0/24
volumes:
  postgres-data:
  neo4j-data:

######## postgresql 14/main (non-default lines)
==> /etc/postgresql/14/main/postgresql.conf <==
listen_addresses = '*'
port = 5432
max_connections = 100
ssl = on

==> /etc/postgresql/14/main/pg_hba.conf <==
local   all             postgres                                peer
local   all             all                                     peer
host    all             all             127.0.0.1/32            scram-sha-256
host    all             all             0.0.0.0/0               scram-sha-256

==> /opt/metasploit-framework/config/database.yml <==   (root:offsec 0640, password removed here)
production:
  adapter: postgresql
  database: msf
  username: msf
  host: 127.0.0.1
  port: 5432
  pool: 5

######## /etc/zabbix/zabbix_agent2.conf (comments stripped)
PidFile=/run/zabbix/zabbix_agent2.pid
LogFile=/var/log/zabbix/zabbix_agent2.log
LogFileSize=0
Server=0.0.0.0/0
ListenIP=0.0.0.0
ListenPort=10050
Hostname=orl-asmt-02
AllowKey=system.run[*]
Include=/etc/zabbix/zabbix_agent2.d/*.conf

######## nessuscli fix --list (selected)
listen_address: 0.0.0.0
xmlrpc_listen_port: 8834
proxy: 10.44.12.60
proxy_port: 3128
auto_update: yes
remote_listen_port: (not set)

######## /etc/exports
/srv/engagements   10.44.16.0/26(rw,sync,no_root_squash,no_subtree_check)

######## testparm -s (shares)
[engagements]
        path = /srv/engagements
        guest ok = Yes
        read only = No

######## /etc/snmp/snmpd.conf (comments stripped)
agentaddress udp:161
rocommunity public default

######## /etc/rsyslog.d/60-siem.conf
global(DefaultNetstreamDriverCAFile="/etc/ssl/certs/hp-root-ca.pem")
*.* action(type="omfwd" target="10.44.30.15" port="6514" protocol="tcp"
           StreamDriver="gtls" StreamDriverMode="1" StreamDriverAuthMode="x509/name"
           StreamDriverPermittedPeers="siem-in.halvorsenpike.com"
           queue.type="LinkedList" queue.filename="siem" queue.saveOnShutdown="on")

######## /etc/cron.d/*; crontab -l for each user with one
==> /etc/cron.d/e2scrub_all <==   (package default)
==> /etc/cron.d/syncshare <==
*/30 * * * * root /home/lpowell/bin/syncshare.sh >/dev/null 2>&1

==> crontab: offsec <==
# roll off old captures
15 3 * * * find /srv/engagements -type f -name '*.pcap*' -mtime +180 -delete

######## /home/lpowell/bin/syncshare.sh   (-rwxrwxr-x lpowell offsec)
#!/bin/bash
# keep asmt-01 copy current
rsync -a --delete /srv/engagements/ root@10.44.16.21:/srv/engagements/

######## ls -l  /srv  /srv/*  /opt
/srv:
drwxrwxrwx 11 offsec offsec 4096 May  4 10:22 engagements
drwxr-xr-x  3 root   root   4096 Nov  4  2024 ftp
drwxrwxrwx  3 offsec offsec 4096 Feb 16 09:40 release
drwxrwxrwx  5 offsec offsec 4096 May  9 16:31 scans

/srv/engagements:
drwxrwxr-x 6 offsec  offsec  4096 Nov 21  2025 2025-31_wifi-refresh
drwxrwxr-x 7 offsec  offsec  4096 Jan 16 17:02 2025-34_loyalty-app
drwxrwxr-x 6 lpowell offsec  4096 Feb 20 15:48 2026-02_phish-payroll
drwxrwxr-x 8 dross   offsec  4096 Mar 27 11:10 2026-05_pci-seg-q1
drwxrwxrwx 6 cryan   offsec  4096 Apr 17 14:26 2026-07_store-sampling-fl
drwxrwxr-x 5 kbailey offsec  4096 Apr 29 18:03 2026-09_catering-portal
drwxrwxr-x 4 earnold offsec  4096 Apr 29 16:37 2026-10_ad-review
drwxrwxr-x 4 kbailey offsec  4096 May  8 17:15 2026-12_vendor-portal
drwxrwxr-x 3 dross   offsec  4096 May  4 10:22 2026-13_pci-seg-q2

/srv/release:
drwxrwxrwx 2 offsec offsec 4096 May  7 13:20 reports

/srv/scans:
drwxrwxr-x 2 ksnyder offsec 4096 May  9 16:31 corp
drwxrwxr-x 2 ksnyder offsec 4096 May  2 11:05 restaurants
drwxrwxr-x 2 ksnyder offsec 4096 Mar 20 15:12 cde

/opt:
drwxrwxr-x  2 offsec offsec 4096 Mar  3 09:12 bloodhound
drwxr-xr-x 12 root   offsec 4096 Apr 14 02:10 metasploit-framework
drwxr-xr-x  9 root   root   4096 Mar 30 02:04 nessus
drwxr-xr-x  4 sliver sliver 4096 Oct  6  2025 sliver
drwxrwxr-x 14 offsec offsec 4096 May  5 14:40 tools

######## find / -xdev -perm -4000 (setuid)
-rwsr-xr-x root root       /usr/bin/chfn
-rwsr-xr-x root root       /usr/bin/chsh
-rwsr-xr-x root root       /usr/bin/fusermount3
-rwsr-xr-x root root       /usr/bin/gpasswd
-rwsr-xr-x root root       /usr/bin/mount
-rwsr-xr-x root root       /usr/bin/newgrp
-rwsr-xr-x root root       /usr/bin/passwd
-rwsr-xr-x root root       /usr/bin/su
-rwsr-xr-x root root       /usr/bin/sudo
-rwsr-xr-x root root       /usr/bin/umount
-rwsr-xr-- root messagebus /usr/lib/dbus-1.0/dbus-daemon-launch-helper
-rwsr-xr-x root root       /usr/lib/openssh/ssh-keysign
-rwsr-xr-x root root       /usr/lib/snapd/snap-confine
-rwsr-xr-x root root       /usr/libexec/polkit-agent-helper-1
-rwsr-xr-x root root       /usr/local/bin/capstart
-rwsr-xr-x root root       /usr/sbin/mount.nfs

######## getcap -r /usr
/usr/bin/mtr-packet cap_net_raw=ep
/usr/bin/ping cap_net_raw=ep
/usr/lib/x86_64-linux-gnu/gstreamer1.0/gstreamer-1.0/gst-ptp-helper cap_net_bind_service,cap_net_admin=ep

######## ls -l (tools)
-rwxr-xr-x root root /usr/bin/dumpcap
-rwxr-xr-x root root /usr/bin/masscan
-rwxr-xr-x root root /usr/bin/msfconsole -> /opt/metasploit-framework/bin/msfconsole
-rwxr-xr-x root root /usr/bin/nmap
-rwxr-xr-x root root /usr/bin/rrsync
-rwxr-xr-x root root /usr/bin/rsync
-rwxr-xr-x root root /usr/bin/tcpdump
-rwxr-xr-x root root /usr/bin/tshark

######## snap list
No snaps are installed yet. Try 'snap install hello-world'.

######## dpkg-query -W (packages behind the units and tools above; sliver is not packaged, it is /opt/sliver plus /etc/systemd/system/sliver.service)
apache2                   2.4.52-1ubuntu4.18
auditd                    1:3.0.7-1build1
avahi-daemon              0.8-5ubuntu5.2
bluez                     5.64-0ubuntu1.4
chrony                    4.2-2ubuntu2
containerd.io             1.7.27-1
cups                      2.4.1op1-1ubuntu4.12
cups-browsed              1.28.15-0ubuntu1.4
cups-daemon               2.4.1op1-1ubuntu4.12
docker-ce                 5:28.1.1-1~ubuntu.22.04~jammy
docker-compose-plugin     2.35.1-1~ubuntu.22.04~jammy
masscan                   2:1.3.2+ds1-1
metasploit-framework      6.4.58
modemmanager              1.20.0-1~ubuntu22.04.4
multipath-tools           0.8.8-1ubuntu1.22.04.4
nessus                    10.8.4
nfs-common                1:2.6.1-1ubuntu1.2
nfs-kernel-server         1:2.6.1-1ubuntu1.2
nftables                  1.0.2-1ubuntu3
nmap                      7.91+dfsg1+really7.80+dfsg1-2ubuntu0.1
open-iscsi                2.1.5-1ubuntu1.1
open-vm-tools             2:12.3.5-3~ubuntu0.22.04.2
openssh-server            1:8.9p1-3ubuntu0.13
postfix                   3.6.4-1ubuntu1.3
postgresql-14             14.18-0ubuntu0.22.04.1
rpcbind                   1.2.6-2build1
rsync                     3.2.7-0ubuntu0.22.04.4
rsyslog                   8.2112.0-2ubuntu2.2
rsyslog-gnutls            8.2112.0-2ubuntu2.2
samba                     2:4.15.13+dfsg-0ubuntu1.6
snapd                     2.67.1+22.04
snmpd                     5.9.1+dfsg-1ubuntu2.7
sudo                      1.9.9-1ubuntu2.5
tcpdump                   4.99.1-3ubuntu0.2
tshark                    3.6.2-2
udisks2                   2.9.4-1ubuntu2.2
unattended-upgrades       2.8ubuntu1
vsftpd                    3.0.5-0ubuntu1.1
wazuh-agent               4.11.2-1
wireshark-common          3.6.2-2
xrdp                      0.9.17-2ubuntu2
zabbix-agent2             1:6.0.40-1+ubuntu22.04

######## last login per account (lastlog, accounts with a shell)
root          Never logged in
ubuntu        Wed Sep 18 14:06:10 2024  from 10.44.12.90
offsec        Wed Apr 22 10:17:33 2026  from 10.44.200.21
varmstrong    Mon Mar 17 09:31:52 2025  from 10.44.200.9
lpowell       Fri Feb 20 15:30:05 2026  from 10.44.200.14
ftpreports    Never logged in
sliver        Never logged in
(current users: see the 90-day login export)

######## end of capture
```

## ssh\_logins\_90d\_orl-asmt-02.csv

[Open the file](inputs/ssh_logins_90d_orl-asmt-02.csv) · CSV table, 39 KB

| timestamp | user | source\_ip | method | result | key\_comment |
|---|---|---|---|---|---|
| 2026-02-10 01:30:07 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-10 01:30:52 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-10 01:31:38 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-10 08:04:44 | cryan | 10.70.18.44 | publickey | accepted | cryan@hp-lt-41102 |
| 2026-02-10 11:46:33 | kbailey | 10.44.200.26 | publickey | accepted | kbailey@hp-lt-42250 |
| 2026-02-10 13:37:10 | lpowell | 10.44.200.14 | publickey | accepted | lpowell@hp-lt-38820 |
| 2026-02-10 16:42:56 | ksnyder | 10.44.201.11 | publickey | accepted | ksnyder@hp-lt-39963 |
| 2026-02-10 17:39:27 | dross | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-11 01:30:12 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-11 01:30:56 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-11 01:31:34 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-11 09:47:32 | lpowell | 10.44.200.14 | publickey | accepted | lpowell@hp-lt-38820 |
| 2026-02-11 09:52:36 | dross | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-11 14:27:34 | cryan | 10.44.200.17 | publickey | accepted | cryan@hp-lt-41102 |
| 2026-02-11 14:35:21 | bcrawford | 10.44.12.10 | publickey | accepted | bcrawford@pam-gw |
| 2026-02-11 16:19:21 | kbailey | 10.44.200.26 | publickey | accepted | kbailey@hp-lt-42250 |
| 2026-02-12 01:30:08 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-12 01:30:42 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-12 01:31:27 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-12 08:07:41 | offsec | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-12 10:21:18 | dross | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-12 11:05:44 | cryan | 10.44.200.17 | publickey | accepted | cryan@hp-lt-41102 |
| 2026-02-12 13:16:20 | lpowell | 10.44.200.14 | publickey | accepted | lpowell@hp-lt-38820 |
| 2026-02-12 15:39:54 | bcrawford | 10.44.12.10 | publickey | accepted | bcrawford@pam-gw |
| 2026-02-12 17:11:56 | kbailey | 10.44.200.26 | publickey | accepted | kbailey@hp-lt-42250 |
| 2026-02-13 01:30:15 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-13 01:30:58 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-13 01:31:22 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-13 11:58:27 | cryan | 10.44.200.17 | publickey | accepted | cryan@hp-lt-41102 |
| 2026-02-13 12:33:57 | kbailey | 10.44.200.26 | publickey | accepted | kbailey@hp-lt-42250 |
| 2026-02-13 13:31:22 | ksnyder | 10.44.201.11 | publickey | accepted | ksnyder@hp-lt-39963 |
| 2026-02-13 13:45:56 | dross | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-14 01:30:16 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-14 01:30:51 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-14 01:31:29 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-15 01:30:09 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-15 01:30:58 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-15 01:31:32 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-16 01:30:15 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-16 01:30:45 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-16 01:31:35 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-16 08:10:29 | dross | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-16 11:40:29 | kbailey | 10.44.200.26 | publickey | accepted | kbailey@hp-lt-42250 |
| 2026-02-16 11:40:32 | cryan | 10.44.200.17 | publickey | accepted | cryan@hp-lt-41102 |
| 2026-02-16 13:29:29 | bgreene | 10.44.201.71 | password | accepted |   |
| 2026-02-17 01:30:15 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-17 01:30:45 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-17 01:31:25 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-17 09:22:03 | dross | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-17 10:52:59 | cryan | 10.44.200.17 | publickey | accepted | cryan@hp-lt-41102 |
| 2026-02-17 13:25:14 | kbailey | 10.44.200.26 | publickey | accepted | kbailey@hp-lt-42250 |
| 2026-02-17 19:59:44 | bcrawford | 10.44.12.10 | publickey | accepted | bcrawford@pam-gw |
| 2026-02-18 01:30:13 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-18 01:30:54 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-18 01:31:23 | svc\_bkup | 10.44.12.30 | publickey | accepted | svc\_bkup@orl-bkp-03 |
| 2026-02-18 08:48:12 | ksnyder | 10.44.201.11 | publickey | accepted | ksnyder@hp-lt-39963 |
| 2026-02-18 08:50:50 | dross | 10.44.200.21 | publickey | accepted | dross@hp-lt-40417 |
| 2026-02-18 13:52:31 | kbailey | 10.44.200.26 | publickey | accepted | kbailey@hp-lt-42250 |
| 2026-02-18 16:23:37 | cryan | 10.70.18.44 | publickey | accepted | cryan@hp-lt-41102 |

… (447 more rows in the original file)

## sudo\_90d\_orl-asmt-02.csv

[Open the file](inputs/sudo_90d_orl-asmt-02.csv) · CSV table, 73 KB

| timestamp | user | tty | pwd | runas | command |
|---|---|---|---|---|---|
| 2026-02-10 01:30:08 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-10 01:30:53 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |
| 2026-02-10 01:31:39 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/release/ |
| 2026-02-10 08:12:00 | cryan | pts/0 | /home/cryan | root | /usr/bin/tcpdump -i ens224 -s0 -w cap19.pcap host 10.130.242.113 |
| 2026-02-10 08:54:35 | cryan | pts/3 | /home/cryan | root | /usr/bin/nmap -sS -sV -p 22,80,443,445,3389,8443 -oX 10-128-61.xml 10.128.61.0/24 |
| 2026-02-10 08:54:46 | cryan | pts/2 | /home/cryan | root | /usr/bin/nmap -sU --top-ports 200 -oA 10-139-183\_udp 10.139.183.0/24 |
| 2026-02-10 11:25:51 | cryan | pts/2 | /home/cryan | root | /usr/bin/masscan -p1-65535 --rate 2000 -e ens224 10.135.29.0/24 |
| 2026-02-10 12:11:05 | kbailey | pts/1 | /home/kbailey | root | /usr/bin/nmap -sU --top-ports 200 -oA 10-50-90\_udp 10.50.90.0/24 |
| 2026-02-10 13:46:09 | lpowell | pts/4 | /srv/engagements/2026-02\_phish-payroll | root | /usr/bin/vim /etc/apache2/sites-available/000-default.conf |
| 2026-02-10 14:28:19 | lpowell | pts/2 | /srv/engagements/2026-02\_phish-payroll | root | /usr/bin/vim /etc/apache2/sites-available/000-default.conf |
| 2026-02-10 16:47:48 | ksnyder | pts/4 | /home/ksnyder | root | /usr/bin/systemctl restart nessusd |
| 2026-02-10 17:51:18 | dross | pts/2 | /home/dross | root | /usr/bin/masscan -p1-65535 --rate 2000 -e ens224 10.70.10.0/24 |
| 2026-02-11 01:30:13 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-11 01:30:57 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |
| 2026-02-11 01:31:35 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/release/ |
| 2026-02-11 10:07:16 | lpowell | pts/0 | /srv/engagements/2026-02\_phish-payroll | root | /usr/bin/systemctl restart sliver |
| 2026-02-11 10:12:31 | dross | pts/0 | /home/dross | root | /usr/bin/tcpdump -i ens224 -s0 -w run23.pcap host 10.50.52.215 |
| 2026-02-11 14:38:52 | cryan | pts/0 | /home/cryan | root | /usr/bin/msfconsole -q |
| 2026-02-11 14:42:00 | bcrawford | pts/0 | /home/bcrawford | root | /usr/bin/vim /etc/zabbix/zabbix\_agent2.conf |
| 2026-02-11 15:46:49 | dross | pts/0 | /home/dross | root | /usr/bin/tcpdump -i ens224 -s0 -w seg14.pcap host 10.50.118.62 |
| 2026-02-11 15:56:35 | dross | pts/0 | /home/dross | root | /usr/bin/nmap -sS -p- -T4 -oA 10-50-77\_tcp 10.50.77.0/24 |
| 2026-02-11 16:27:01 | lpowell | pts/0 | /srv/engagements/2026-02\_phish-payroll | root | /usr/bin/systemctl restart sliver |
| 2026-02-11 16:29:56 | cryan | pts/3 | /home/cryan | root | /usr/bin/nmap -sS -p- -T4 -oA 10-134-208\_tcp 10.134.208.0/24 |
| 2026-02-11 17:55:34 | lpowell | pts/5 | /srv/engagements/2026-02\_phish-payroll | root | /usr/bin/systemctl restart sliver |
| 2026-02-12 01:30:09 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-12 01:30:43 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |
| 2026-02-12 01:31:28 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/release/ |
| 2026-02-12 10:27:05 | dross | pts/2 | /home/dross | root | /usr/bin/tcpdump -i ens224 -s0 -w run07.pcap host 10.50.90.106 |
| 2026-02-12 12:16:01 | dross | pts/5 | /home/dross | root | /usr/bin/tcpdump -i ens224 -s0 -w cap17.pcap host 10.50.20.121 |
| 2026-02-12 13:38:46 | lpowell | pts/3 | /srv/engagements/2026-02\_phish-payroll | root | /usr/bin/vim /etc/apache2/sites-available/000-default.conf |
| 2026-02-12 15:23:53 | dross | pts/5 | /home/dross | root | /usr/bin/nmap -sS -p- -T4 -oA 10-70-22\_tcp 10.70.22.0/24 |
| 2026-02-12 15:40:26 | lpowell | pts/0 | /srv/engagements/2026-02\_phish-payroll | root | /usr/bin/vim /etc/apache2/sites-available/000-default.conf |
| 2026-02-12 15:46:33 | bcrawford | pts/0 | /home/bcrawford | root | /usr/bin/vim /etc/zabbix/zabbix\_agent2.conf |
| 2026-02-12 17:26:53 | kbailey | pts/3 | /home/kbailey | root | /usr/bin/nmap -sS -O -sV --top-ports 1000 10.50.64.0/24 |
| 2026-02-13 01:30:16 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-13 01:30:59 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |
| 2026-02-13 01:31:23 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/release/ |
| 2026-02-13 12:15:21 | cryan | pts/0 | /home/cryan | root | /usr/bin/nmap -sS -O -sV --top-ports 1000 10.133.22.0/24 |
| 2026-02-13 12:18:17 | cryan | pts/5 | /home/cryan | root | /usr/bin/nmap -sS -O -sV --top-ports 1000 10.128.38.0/24 |
| 2026-02-13 13:48:23 | ksnyder | pts/4 | /home/ksnyder | root | /usr/bin/systemctl restart nessusd |
| 2026-02-13 14:03:00 | dross | pts/3 | /home/dross | root | /usr/bin/tcpdump -i ens224 -s0 -w seg03.pcap host 10.50.52.231 |
| 2026-02-13 15:18:32 | dross | pts/3 | /home/dross | root | /usr/bin/nmap -sS -p- -T4 -oA 10-50-24\_tcp 10.50.24.0/24 |
| 2026-02-13 16:19:01 | dross | pts/4 | /home/dross | root | /usr/bin/nmap -sS -p- -T4 -oA 10-50-4\_tcp 10.50.4.0/24 |
| 2026-02-13 17:32:44 | dross | pts/4 | /home/dross | root | /usr/bin/systemctl restart bloodhound |
| 2026-02-14 01:30:17 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-14 01:30:52 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |
| 2026-02-14 01:31:30 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/release/ |
| 2026-02-15 01:30:10 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-15 01:30:59 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |
| 2026-02-15 01:31:33 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/release/ |
| 2026-02-16 01:30:16 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-16 01:30:46 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |
| 2026-02-16 01:31:36 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/release/ |
| 2026-02-16 08:25:17 | dross | pts/1 | /home/dross | root | /usr/bin/nmap -sS -p- -T4 -oA 10-50-36\_tcp 10.50.36.0/24 |
| 2026-02-16 10:10:33 | dross | pts/0 | /home/dross | root | /usr/bin/nmap -sS -p- -T4 -oA 10-70-14\_tcp 10.70.14.0/24 |
| 2026-02-16 11:53:07 | cryan | pts/3 | /home/cryan | root | /usr/bin/nmap -sS -O -sV --top-ports 1000 10.135.209.0/24 |
| 2026-02-16 14:24:11 | cryan | pts/1 | /home/cryan | root | /usr/bin/nmap -sS -p- -T4 -oA 10-140-195\_tcp 10.140.195.0/24 |
| 2026-02-17 01:30:16 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/engagements/ |
| 2026-02-17 01:30:46 | svc\_bkup | unknown | /home/svc\_bkup | root | /usr/bin/rsync --server --sender -logDtprze.iLsfxCIvu . /srv/scans/ |

… (553 more rows in the original file)
