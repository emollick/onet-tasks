# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FS-2026-019\_SFTP02\_Functional\_Spec\_v1.2.docx

[Open the file](inputs/FS-2026-019_SFTP02_Functional_Spec_v1.2.docx) · Word document, 40 KB

**Partner SFTP server MCA-SFTP02  
**Anzalduas Cold Chain Logistics, Information Technology, McAllen

| **Document**     | **Owner**                    | **Approved**                              |
|------------------|------------------------------|-------------------------------------------|
| FS-2026-019 v1.2 | Priya Banks, EDI Integration | Teresa Riley, Infrastructure, 10 Jul 2026 |

| **Version** | **Date**    | **Change**                                                                        |
|-------------|-------------|-----------------------------------------------------------------------------------|
| 1.0         | 12 Jun 2026 | First issue                                                                       |
| 1.1         | 29 Jun 2026 | Quotas are per partner folder, not per user. Outbound firewall rules added (5.4). |
| 1.2         | 10 Jul 2026 | Norte Frozen Foods login exception added (3.6). Hold accounts clarified (3.3).    |

#### 1. Purpose

MCA-SFTP02 replaces MCA-SFTP01, which is out of vendor support. Growers, carriers, customers, brokers and service providers use it to exchange EDI documents and other files with our warehouses. Partners drop files in an inbound folder. The EDI translator collects them, and leaves files for partners in an outbound folder. Partners change nothing at cutover on Saturday 18 July: same public address, same host keys, same logins, same folder names.

The partner list, with source addresses, keys, quotas and retention, is the SFTP partner register. The Linux and SSH baseline, ITS-STD-014, applies to everything not covered here.

#### 2. Host and network

| **Item**             | **Value**                                                                                         |
|----------------------|---------------------------------------------------------------------------------------------------|
| Operating system     | Ubuntu Server 24.04 LTS (already installed)                                                       |
| DMZ interface        | ens192, 172.20.40.22/24. Default route. Partner traffic only.                                     |
| Management interface | ens224, 10.20.8.62/24. Route to 10.0.0.0/8. Administrators, EDI translator and internal services. |
| EDI translator       | MCA-EDI01, 10.20.16.45                                                                            |
| Data disk            | Second disk, 500 GB, blank                                                                        |
| Time zone            | America/Chicago                                                                                   |

The perimeter firewall translates the public address one to one to 172.20.40.22, port 22. It does not change the source address, so the server sees the partner's real address.

#### 3. Accounts and access

**3.1** Partner accounts use the account names and UIDs in the register. Each has its own primary group with the same name and number. All belong to group sftp-partners, GID 5100.

**3.2** Partners get SFTP only, with key login only. No shell, no remote commands, no port, agent or X11 forwarding, no tunnels.

**3.3** Active accounts are created and enabled. Hold accounts are created in full, with folders, key and quota, but the partner cannot log in and its addresses are not opened in the firewall. Closed accounts are not created.

**3.4** A partner account works only from that partner's own source addresses in the register. Another partner's address is not good enough, even though the firewall lets it reach port 22.

**3.5** Partner accounts can log in only through the DMZ address. Administrators (group linux-admins) and the EDI translator can log in only through the management address.

**3.6** Norte Frozen Foods (nortefrz) runs an OpenSSH 6.6 client that can sign its login only with ssh-rsa (SHA-1). Allow that signature for this account and no other. Security exception EX-0231 covers it to 31 December 2026. The client handles our ED25519 host key and the baseline ciphers without trouble.

**3.7** The EDI translator logs in as svc-edi, UID 5001, primary group edi-svc, GID 5000. It gets SFTP only, with the key in the register, and only from 10.20.16.45.

**3.8** Partner sessions with no transfer activity for 15 minutes are closed. The svc-edi session stays open all day and must not be timed out for being idle. Dead connections are dropped for everybody.

#### 4. Folders and storage

**4.1** The data disk is set up under LVM: volume group vg_sftp, logical volume lv_sftp of 450 GB, XFS, mounted at /srv/sftp. The rest of the volume group stays free for snapshots. The mount comes back after a reboot.

**4.2** Each partner has a folder /srv/sftp/\<account\>. On login the partner sees that folder as / and finds /inbound, /outbound or both, according to Direction in the register. A partner cannot reach or see anything belonging to another partner, and cannot create anything outside /inbound.

**4.3** svc-edi sees /srv/sftp as / and reaches every partner's folders as /\<account\>/inbound and /\<account\>/outbound.

| **Folder** | **Partner**                            | **svc-edi**                            |
|------------|----------------------------------------|----------------------------------------|
| /inbound   | List, upload, download, rename, delete | List, download, rename, delete         |
| /outbound  | List and download only                 | List, upload, download, rename, delete |

**4.4** Those rights hold for files as they arrive. Nobody should have to fix ownership or permissions afterwards, whichever side wrote the file. Partners' clients send files as 0644 or leave the mode to the server, and so does the translator.

**4.5** Each partner's quota is a hard limit on everything under its folder, inbound and outbound together, no matter who owns the files. A partner that fills its quota must not affect anyone else.

**4.6** Every night at 02:15 local time, files not modified for more than the partner's Keep days are deleted from its inbound and outbound folders. The folders themselves stay. Deletions are logged. Hold accounts are included.

#### 5. Firewall

**5.1** The host firewall is nftables. Anything not listed here is dropped, in both directions. Replies to established connections are allowed, as are loopback and ping.

| **Ref** | **Direction** | **Interface** | **From / to**                                                             | **Service**                         |
|---------|---------------|---------------|---------------------------------------------------------------------------|-------------------------------------|
| 5.2     | In            | DMZ           | From the source addresses of Active partners                              | TCP 22                              |
| 5.3     | In            | Management    | From jump hosts 10.20.8.10 and 10.20.8.11, and from MCA-EDI01 10.20.16.45 | TCP 22                              |
|         | In            | Management    | From Zabbix proxy 10.20.8.40                                              | TCP 10050                           |
| 5.4     | Out           | Management    | To 10.20.8.53 and 10.20.8.54                                              | DNS (TCP and UDP 53), NTP (UDP 123) |
|         | Out           | Management    | To log collector 10.20.8.30                                               | TCP 514                             |
|         | Out           | Management    | To package mirror 10.20.8.35                                              | TCP 80                              |

#### 6. Logging

**6.1** For every partner and svc-edi session the log shows the account, source address, login and logout, and each file opened, uploaded, downloaded, renamed or deleted, with bytes moved.

**6.2** File activity goes to /var/log/sftp/sftp.log. It is kept and forwarded as the baseline requires.

#### 7. Not part of this build

Operating system install, addressing and routes, DNS, time sync and the Zabbix agent are done. Administrator accounts and their keys are already on the server. The public address is repointed by Joshua Begay on cutover day, and EDI Integration reloads files still waiting for pickup on MCA-SFTP01 through svc-edi. Partner data is not copied as part of the build.

## ITS-STD-014\_Linux\_SSH\_Baseline\_rev6.pdf

[Open the file](inputs/ITS-STD-014_Linux_SSH_Baseline_rev6.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ITS-STD-014 rev 6   Internal
Page 1
Linux Server and SSH Baseline
ITS-STD-014, revision 6. Effective 2 February 2026. Owner: John Lawson, Information Security.
Applies to every Linux server run by Information Technology at Anzalduas Cold Chain Logistics. A system's
functional specification can add to this baseline. It can loosen it only with a numbered security exception, and
an exception covers only the account or system it names.
1. SSH service
1.1
Key login only. Password and keyboard-interactive login are off. Root cannot log in over SSH.
1.2
Servers with a management interface accept administrator logins only on that interface, and only from
the jump hosts 10.20.8.10 and 10.20.8.11. Administrators are the members of group linux-admins.
Members keep their keys in their own home directory.
1.3
Login grace time 30 seconds. At most 3 authentication attempts per connection. Agent, X11 and TCP
forwarding and tunnels off.
1.4
Keys of service and partner accounts are kept outside the account's reach, owned by root, so that the
account cannot change them.
1.5
User keys are ED25519, or RSA of 2048 bits or more.
1.6
Offer only the algorithms below.
Use
Allowed, in order of preference
Key exchange
sntrup761x25519-sha512@openssh.com
curve25519-sha256
curve25519-sha256@libssh.org
diffie-hellman-group16-sha512
diffie-hellman-group-exchange-sha256
Ciphers
aes256-gcm@openssh.com
aes128-gcm@openssh.com
aes256-ctr
aes128-ctr
MACs
hmac-sha2-512-etm@openssh.com
hmac-sha2-256-etm@openssh.com
hmac-sha2-512
hmac-sha2-256
Host keys
ssh-ed25519
rsa-sha2-512
rsa-sha2-256
User key signatures
ssh-ed25519
rsa-sha2-512
rsa-sha2-256
1.7
Show the login banner in section 6 before authentication.
2. Host firewall
2.1
nftables, loaded at boot. Default drop for input, output and forward. ufw is not used.
2.2
Log dropped packets, limited to 10 a minute, with a prefix that can be searched for.

--- page 2 of 2 ---
ITS-STD-014 rev 6   Internal
Page 2
3. Kernel network settings
Set in /etc/sysctl.d and applied at boot. Interface settings go on both all and default.
Setting
Value
net.ipv4.ip_forward
0
net.ipv4.tcp_syncookies
1
net.ipv4.conf.*.rp_filter
1
net.ipv4.conf.*.accept_redirects
0
net.ipv4.conf.*.send_redirects
0
net.ipv4.conf.*.accept_source_route
0
net.ipv4.conf.*.log_martians
1
net.ipv6.conf.*.disable_ipv6
1
4. File systems
4.1
File systems that hold data from outside the company are separate from the system disk and mounted
nodev, nosuid and noexec.
5. Logging
5.1
rsyslog is the log service. Authentication logs and the logs of the server's main application are
forwarded over TCP 514 to the collector at 10.20.8.30.
5.2
If the collector is down, messages queue on disk, up to 1 GB, and are sent when it returns. Local
logging carries on meanwhile.
5.3
Application logs rotate daily. Keep 90 days on the server, compressed. Only root, the syslog user and
group adm can read them.
6. Login banner
Anzalduas Cold Chain Logistics
Authorized use only. Connections and file transfers are logged.
Disconnect now if you are not an authorized user.
Help: EDI Integration, 956-555-0142
Revision history
Rev
Date
Change
6
2 Feb 2026
Added sntrup761x25519. Removed chacha20-poly1305 and
diffie-hellman-group14.
5
14 Mar 2025
nftables replaces ufw. Output default changed to drop.
4
8 Jan 2024
ECDSA host keys withdrawn. RSA minimum raised to 2048.
```

## mca-sftp02\_host\_facts\_2026-07-13.txt

[Open the file](inputs/mca-sftp02_host_facts_2026-07-13.txt) · text, 7 KB

```
MCA-SFTP02 state as built, before any role configuration
Captured 2026-07-13 14:22 CDT by mramos from the console, root shell

root@mca-sftp02:~# hostnamectl
 Static hostname: mca-sftp02
       Icon name: computer-vm
         Chassis: vm
  Virtualization: vmware
Operating System: Ubuntu 24.04.4 LTS
          Kernel: Linux 6.8.0-117-generic
    Architecture: x86-64
 Hardware Vendor: VMware, Inc.

root@mca-sftp02:~# nproc; free -h | head -2
4
               total        used        free      shared  buff/cache   available
Mem:           7.7Gi       612Mi       6.5Gi       1.1Mi       871Mi       7.1Gi

root@mca-sftp02:~# timedatectl | grep -E 'Time zone|synchronized|NTP'
                Time zone: Etc/UTC (UTC, +0000)
System clock synchronized: yes
              NTP service: active

root@mca-sftp02:~# ip -br -4 addr; ip -4 route
lo               UNKNOWN        127.0.0.1/8
ens192           UP             172.20.40.22/24
ens224           UP             10.20.8.62/24
default via 172.20.40.1 dev ens192 proto static
10.0.0.0/8 via 10.20.8.1 dev ens224 proto static
10.20.8.0/24 dev ens224 proto kernel scope link src 10.20.8.62
172.20.40.0/24 dev ens192 proto kernel scope link src 172.20.40.22

root@mca-sftp02:~# grep -vE '^#|^$' /etc/chrony/sources.d/mca.sources
server 10.20.8.53 iburst
server 10.20.8.54 iburst

root@mca-sftp02:~# lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS
NAME                       SIZE TYPE FSTYPE      MOUNTPOINTS
sda                         60G disk
├─sda1                       1M part
├─sda2                       2G part ext4        /boot
└─sda3                      58G part LVM2_member
  └─ubuntu--vg-ubuntu--lv   58G lvm  ext4        /
sdb                        500G disk

root@mca-sftp02:~# cat /etc/fstab
# /etc/fstab: static file system information.
#
# <file system> <mount point>   <type>  <options>       <dump>  <pass>
/dev/disk/by-id/dm-uuid-LVM-q7RkU0xYh3bVtN2mZsP5dWcJfE8gAoL1TiXrKy6BvQnMw94HuCeDzSj0GpF2lOaI / ext4 defaults 0 1
/dev/disk/by-uuid/5d0c7a1e-3b42-4f0e-9a86-c1f27be0946d /boot ext4 defaults 0 1

root@mca-sftp02:~# vgs; pvs
  VG        #PV #LV #SN Attr   VSize   VFree
  ubuntu-vg   1   1   0 wz--n- <58.00g    0
  PV         VG        Fmt  Attr PSize   PFree
  /dev/sda3  ubuntu-vg lvm2 a--  <58.00g    0

root@mca-sftp02:~# dpkg-query -W openssh-server openssh-sftp-server nftables ufw rsyslog logrotate lvm2 xfsprogs acl chrony apparmor cron zabbix-agent2 unattended-upgrades
acl	2.3.2-1build1.1
apparmor	4.0.1really4.0.1-0ubuntu0.24.04.7
chrony	4.5-1ubuntu4.2
cron	3.0pl1-184ubuntu2
logrotate	3.21.0-2build1
lvm2	2.03.16-3ubuntu3.2
nftables	1.0.9-1ubuntu0.1
openssh-server	1:9.6p1-3ubuntu13.16
openssh-sftp-server	1:9.6p1-3ubuntu13.16
rsyslog	8.2312.0-3ubuntu9.1
ufw	0.36.2-6
unattended-upgrades	2.9.1+nmu4ubuntu1
xfsprogs	6.6.0-1ubuntu2.1
zabbix-agent2	1:7.0.22-1+ubuntu24.04

root@mca-sftp02:~# systemctl list-unit-files ssh.socket ssh.service nftables.service ufw.service rsyslog.service logrotate.timer cron.service --no-legend
cron.service      enabled  enabled
nftables.service  disabled enabled
rsyslog.service   enabled  enabled
ssh.service       disabled enabled
ufw.service       enabled  enabled
ssh.socket        enabled  enabled
logrotate.timer   enabled  enabled

root@mca-sftp02:~# ufw status; nft list ruleset
Status: inactive

root@mca-sftp02:~# ss -lntu
Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port
udp   UNCONN 0      0          127.0.0.1:323        0.0.0.0:*
udp   UNCONN 0      0              [::1]:323           [::]:*
tcp   LISTEN 0      4096         0.0.0.0:22         0.0.0.0:*
tcp   LISTEN 0      4096            [::]:22            [::]:*
tcp   LISTEN 0      4096      10.20.8.62:10050      0.0.0.0:*

root@mca-sftp02:~# grep -vE '^#|^$' /etc/ssh/sshd_config
Include /etc/ssh/sshd_config.d/*.conf
KbdInteractiveAuthentication no
UsePAM yes
X11Forwarding yes
PrintMotd no
AcceptEnv LANG LC_*
Subsystem	sftp	/usr/lib/openssh/sftp-server

root@mca-sftp02:~# tail -n +1 /etc/ssh/sshd_config.d/*
==> /etc/ssh/sshd_config.d/50-cloud-init.conf <==
PasswordAuthentication yes

root@mca-sftp02:~# getent group linux-admins; getent passwd mramos ktesfaye jbegay sortega
linux-admins:x:2000:mramos,ktesfaye,jbegay,sortega
mramos:x:2001:2001:Marcus Ramos:/home/mramos:/bin/bash
ktesfaye:x:2002:2002:Kevin Tesfaye:/home/ktesfaye:/bin/bash
jbegay:x:2003:2003:Joshua Begay:/home/jbegay:/bin/bash
sortega:x:2004:2004:Selam Ortega:/home/sortega:/bin/bash

root@mca-sftp02:~# ls -l /home/*/.ssh/authorized_keys
-rw------- 1 jbegay   jbegay   101 Jul 13 13:41 /home/jbegay/.ssh/authorized_keys
-rw------- 1 ktesfaye ktesfaye 103 Jul 13 13:41 /home/ktesfaye/.ssh/authorized_keys
-rw------- 1 mramos   mramos   101 Jul 13 13:40 /home/mramos/.ssh/authorized_keys
-rw------- 1 sortega  sortega  102 Jul 13 13:41 /home/sortega/.ssh/authorized_keys

root@mca-sftp02:~# awk -F: '$3>=5000 && $3<60000' /etc/passwd /etc/group
root@mca-sftp02:~#

root@mca-sftp02:~# ls -l /root/hostkeys       # copied over from MCA-SFTP01 for reuse
total 16
-rw------- 1 root root  411 Jul 13 14:05 ssh_host_ed25519_key
-rw-r--r-- 1 root root   97 Jul 13 14:05 ssh_host_ed25519_key.pub
-rw------- 1 root root 3381 Jul 13 14:05 ssh_host_rsa_key
-rw-r--r-- 1 root root  741 Jul 13 14:05 ssh_host_rsa_key.pub

root@mca-sftp02:~# for k in /root/hostkeys/*.pub; do ssh-keygen -lf $k; done
256 SHA256:4Y9/XFjbVaSIorma6qyx3J/H64zBsHahrPbCBANzVLI root@mca-sftp01 (ED25519)
4096 SHA256:VBNGyuRA5MsFM2LTkV/bEINDX4C9+Eo/cNBP0QMtX2I root@mca-sftp01 (RSA)

root@mca-sftp02:~# aa-status --json | tr ',' '\n' | grep -E 'rsyslogd|sshd|chronyd'
"rsyslogd":"enforce"
"/usr/sbin/chronyd":"enforce"

root@mca-sftp02:~# grep -vE '^#|^$' /etc/rsyslog.conf; ls /etc/rsyslog.d
module(load="imuxsock") # provides support for local system logging
module(load="imklog" permitnonkernelfacility="on")
$RepeatedMsgReduction on
$FileOwner syslog
$FileGroup adm
$FileCreateMode 0640
$DirCreateMode 0755
$Umask 0022
$PrivDropToUser syslog
$PrivDropToGroup syslog
$WorkDirectory /var/spool/rsyslog
$IncludeConfig /etc/rsyslog.d/*.conf
20-ufw.conf
50-default.conf

root@mca-sftp02:~# grep -vE '^#|^$' /etc/rsyslog.d/50-default.conf
auth,authpriv.*			/var/log/auth.log
*.*;auth,authpriv.none		-/var/log/syslog
kern.*				-/var/log/kern.log
mail.*				-/var/log/mail.log
*.emerg				:omusrmsg:*

root@mca-sftp02:~# ls /etc/sysctl.d /etc/logrotate.d
/etc/logrotate.d:
alternatives  apport  apt  bootlog  chrony  dpkg  rsyslog  ufw  unattended-upgrades

/etc/sysctl.d:
10-bufferbloat.conf  10-console-messages.conf  10-ipv6-privacy.conf  10-kernel-hardening.conf  10-magic-sysrq.conf  10-map-count.conf  10-network-security.conf  10-ptrace.conf  10-zeropage.conf  99-sysctl.conf  README.sysctl
```

## sftp\_partner\_register\_2026-07-13.xlsx

[Open the file](inputs/sftp_partner_register_2026-07-13.xlsx) · Excel workbook, 20 KB

**Sheet: Accounts**

| SFTP partner register |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EDI Integration, Priya Banks. As of 2026-07-13. Replaces all earlier copies. |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Partner | Type | UID | Status | Status date | Direction | Documents | Source addresses | Quota GB | Keep days | Last login (SFTP01) | Note |
| agromira | Agrícola Miramontes S.P.R. de R.L. | Grower/shipper | 5101 | Active | 2021-03-08 | BOTH | In 856, 943 / Out 944 | 203.0.113.18 | 10 | 14 | 2026-07-13 | Reynosa packing shed |
| avosierra | Avocados Sierra Alta S.A. de C.V. | Grower/shipper | 5102 | Active | 2022-08-22 | BOTH | In 856, 943 / Out 944 | 203.0.113.45 | 10 | 14 | 2026-07-13 |   |
| bergfrt | Bergstrom Refrigerated Freight | Carrier | 5103 | Active | 2019-11-04 | BOTH | In 990, 214, 210 / Out 204 | 198.51.100.16/28 | 15 | 30 | 2026-07-13 | Sends from anywhere in the /28 |
| bravotrk | Bravo River Trucking LLC | Carrier | 5104 | Closed | 2024-05-31 | BOTH | In 214, 210 / Out 204 | 198.51.100.77 | 10 | 30 | 2024-05-17 | Contract ended, do not reuse UID |
| citrusmte | Cítricos Montemayor S.A. de C.V. | Grower/shipper | 5105 | Hold | 2026-06-15 | BOTH | In 856, 943 / Out 944 | 203.0.113.92 | 10 | 14 | 2026-05-29 | Seasonal. Back on when navel season opens in October |
| coastbend | Coastal Bend Produce Terminal | Customer | 5106 | Active | 2020-01-13 | BOTH | In 940 / Out 945 | 192.0.2.14 | 15 | 14 | 2026-07-12 |   |
| gulfpra | Gulf Prairie Grocers | Retail customer | 5107 | Active | 2018-09-17 | BOTH | In 850, 940 / Out 856, 945, 810 | 198.51.100.130; 198.51.100.194 | 40 | 30 | 2026-07-13 | Houston DC and Dallas DR site, separate key for each |
| harvlane | Harvest Lane Markets | Retail customer | 5108 | Active | 2021-10-04 | BOTH | In 850, 940 / Out 856, 945, 810 | 192.0.2.70; 192.0.2.71 | 30 | 30 | 2026-07-13 | Comes through Meridian VAN but has its own login |
| keyreslab | Keystone Residue Laboratory | Lab | 5109 | Active | 2022-02-01 | IN | COA PDF + CSV | 192.0.2.133 | 20 | 60 | 2026-07-11 | Residue results, send only |
| losriosdry | Los Ríos Drayage | Carrier | 5110 | Active | 2023-04-10 | BOTH | In 990, 214 / Out 204 | 203.0.113.140 | 10 | 30 | 2026-07-13 |   |
| meridvan | Meridian EDI Network | VAN | 5111 | Active | 2018-09-17 | BOTH | All sets, small trading partners | 192.0.2.64/27 | 40 | 30 | 2026-07-13 | Mailbox for about 30 small shippers |
| nortefrz | Norte Frozen Foods Distribution | Customer | 5112 | Active | 2019-02-25 | BOTH | In 940 / Out 945 | 198.51.100.41 | 15 | 14 | 2026-07-12 | Old Linux client, see spec 3.6 |
| pacreybr | Pacheco-Reyna Customs Brokers | Broker | 5113 | Active | 2020-06-01 | BOTH | In 7501 PDF / Out CI, packing list | 203.0.113.201; 203.0.113.202 | 25 | 60 | 2026-07-13 |   |
| palmvpack | Palm Valley Packers Cooperative | Grower/shipper | 5114 | Active | 2021-12-06 | BOTH | In 856, 943 / Out 944 | 192.0.2.201 | 10 | 14 | 2026-07-10 |   |
| plazacold | Plaza Cold Warehouse Co. | 3PL | 5115 | Closed | 2025-02-28 | BOTH | In 943 / Out 944 | 192.0.2.180 | 20 | 30 | 2025-02-27 | Bought out, building now ours (Pharr 2) |
| rdvalbank | Rio Delta Valley Bank, Treasury | Bank | 5116 | Active | 2023-01-09 | IN | 820, BAI2 | 198.51.100.225 | 5 | 60 | 2026-07-13 | Send only |
| sunbreefer | Sunbelt Reefer Lines | Carrier | 5117 | Active | 2019-07-15 | BOTH | In 990, 214, 210 / Out 204 | 198.51.100.88; 198.51.100.89 | 15 | 30 | 2026-07-13 |   |
| temptrace | TempTrace Telematics | Data provider | 5118 | Active | 2024-03-18 | IN | Reefer temp CSV | 203.0.113.224/29 | 60 | 60 | 2026-07-13 | Drops a file every 5 min per trailer |
| txprodins | Texas Produce Inspection Cooperative | Inspection | 5119 | Active | 2022-11-14 | OUT | Out arrival manifest CSV | 192.0.2.222 | 5 | 14 | 2026-07-13 | Pickup only |
| unityfood | Unity Foodservice Supply | Customer | 5120 | Active | 2024-09-23 | BOTH | In 940 / Out 945, 810 | 198.51.100.150 | 20 | 14 | 2026-07-13 |   |
| vinmayo | Viñedos del Mayo S.P.R. de R.L. | Grower/shipper | 5121 | Hold | 2026-07-01 | BOTH | In 856, 943 / Out 944 | 203.0.113.77 | 10 | 14 | 2026-06-26 | Grape season over. Back on in spring |
| westsuncit | West Sun Citrus Growers | Grower/shipper | 5122 | Closed | 2023-08-11 | BOTH | In 856 / Out 944 | 203.0.113.60 | 10 | 14 | 2023-07-02 |   |

**Sheet: Keys**

| Public keys on file |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pasted as the partner sent them. Use the ones marked Current. |   |   |   |   |   |   |   |
| Account | Label | Type | Bits | Received | Key status | Fingerprint | Public key |
| svc-edi | EDI translator (MCA-EDI01) | ED25519 | 256 | 2026-07-06 | Current | SHA256:uVeDkq3tlV7nevss1FmL5VManrzOVllv6jZ7HmmvpWk | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIPRbSTvslc0gPRBWMYs1OG3SrCrda67Ig+sO1+PkL7gG svc-edi@mca-edi01 |
| agromira |   | RSA | 2048 | 2021-03-08 | Current | SHA256:dutNyquFYl74aEMMtt2E9d2FPi9e1XeluO1x+zxV7Zc | ssh-rsa … |
| avosierra |   | RSA | 3072 | 2022-08-22 | Current | SHA256:XpoiI8ZMjjVDb/TFg/phRpafkPsALB+rCzRLSwm2Hu0 | ---- BEGIN SSH2 PUBLIC KEY ----<br>Comment: … |
| bergfrt |   | ED25519 | 256 | 2023-11-06 | Current | SHA256:aOYiy9KZpSIAUi+KkIvR91CKughet6ziJXv9y9Bz1RI | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIJsGnHaPew5FmfKd+BW8tpg/l6Qh8Xx1M+CYl6lkTPOy edi-prod@bf-mft01 |
| bravotrk |   | RSA | 2048 | 2019-04-02 | Closed acct | SHA256:KvMo3QZrE35RzRROWx9ynp4fpOfEsHTSRqlJfvVK+68 | ssh-rsa … |
| citrusmte |   | RSA | 3072 | 2021-09-27 | Current | SHA256:watctV1omlj6E/NnWLWHcA6xkZ1ZN0ia6O17FdmdidA | ---- BEGIN SSH2 PUBLIC KEY ----<br>Comment: … |
| coastbend |   | RSA | 2048 | 2020-01-13 | Current | SHA256:/dHcN07Ux2kqkRoAxncWAB8FB8YwKzCrR6ut/zuRvMA | ssh-rsa … |
| gulfpra | Houston DC | RSA | 4096 | 2024-01-15 | Current | SHA256:ypuI1RjEwo5ChDYE1phlKGHC0vmD/LznePV/5uF3u8k | ssh-rsa … |
| gulfpra | Dallas DR | RSA | 4096 | 2024-01-15 | Current | SHA256:sL7IpDyjFUA+3e0j7JGFat5uc5krrtutzBlxYD66NNw | ssh-rsa … |
| harvlane |   | ED25519 | 256 | 2025-05-12 | Current | SHA256:LcZ5vojOrsvwkQhyGs5lVnEfVv5b+Wiwi0FzXOaPiPQ | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOy9/u4wI5Y1GjH9etuIkNd7RXpnB1ZJQKb2fjNfr7OL hlm-edi-2025 |
| harvlane |   | RSA | 2048 | 2021-10-04 | Replaced | SHA256:ftdiHtJkDJMsSkg4ITs0UF4UTfp62Co5bHj6k+HQMCA | ssh-rsa … |
| keyreslab |   | RSA | 3072 | 2022-02-01 | Current | SHA256:msmBM8Iq5RAlh18XP5Wq2BxEHue1v1vCAUb1rRqaLS0 | ---- BEGIN SSH2 PUBLIC KEY ----<br>Comment: … |
| losriosdry |   | ED25519 | 256 | 2023-04-10 | Current | SHA256:YBQpHUsbCL/cgTFmgmjzJatKXKC3bsiIJPkdEBIUjrI | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIFH46VDJOOYRRqClluZn5XT2LiJVitfKtuUANBk8bAyD losrios-dispatch |
| meridvan |   | RSA | 4096 | 2023-09-18 | Current | SHA256:ODaEh3LvzXc9/p5FENgAxB3H8ug+xqPYeTqLIAWA8TI | ssh-rsa … |
| nortefrz |   | RSA | 2048 | 2019-02-25 | Current | SHA256:BBs9xAJismCKOLxk+Bl2RjFHesbFW5G0un7V0ZTdEK4 | ssh-rsa … |
| pacreybr |   | RSA | 3072 | 2020-06-01 | Current | SHA256:WMhGaRelVE/OyCsGbXwKH0HpWuHveAvTZJhkH7liBtU | ssh-rsa … |
| palmvpack |   | RSA | 2048 | 2021-12-06 | Current | SHA256:WzQXcTgkIUunHSBXGlbNbaDrAHzhHQ59HGmwNGJSM2A | ---- BEGIN SSH2 PUBLIC KEY ----<br>Comment: … |
| plazacold |   | RSA | 2048 | 2020-08-10 | Closed acct | SHA256:vwLCtDJrSBDMUSyWrib1N21JjVTyMp5oNlwAHhl66gU | ssh-rsa … |
| rdvalbank |   | RSA | 4096 | 2026-01-05 | Current | SHA256:4B1eP/wsq1LXF9OLqQMjrSVZZDRxuFZj4EVcgGkDI0E | ssh-rsa … |
| rdvalbank |   | RSA | 4096 | 2023-01-09 | Replaced | SHA256:cMSWuZO+pO8V2+MjaXdXK2bwG8WjDV99WhYdgitLUuc | ssh-rsa … |
| sunbreefer |   | RSA | 2048 | 2019-07-15 | Current | SHA256:0Q5BFhkiFEpixggRQ1YbHbho6IX9c3KGTpzwBMbBL/4 | ssh-rsa … |
| temptrace |   | ED25519 | 256 | 2024-03-18 | Current | SHA256:qK+jYNL4uzcNJrpo/ewtbQgn16OBneVLYfkkzZ5ekoo | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIO5ZpAeg7T6jpBqTDrmGoTIh8QcAt13REqlMqADTzHaA temptrace-export-prod |
| txprodins |   | ED25519 | 256 | 2022-11-14 | Current | SHA256:Uv7Zjs8BERTQx/ZTuQVH/ATv9WC/N2+yzgYDU91Si3U | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIHqN0QH3mflslA50lC5AcykACniU3cVxlgTEN1cxZnn2 pickup@tpic |
| unityfood |   | ED25519 | 256 | 2024-09-23 | Current | SHA256:oWIXCSNyrFsVyGv9cJaBzmbVVPdP57ZT4XmYrPfj45Q | ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIG8H0+r7Z1HZNCHxsnTkRCrfSXUTdwW1KqARjkGK5BLV ufs-edi |
| vinmayo |   | RSA | 2048 | 2022-03-14 | Current | SHA256:kggeS4BPy1KpVTCuiXu5dZYEDzJRmoYwsXsUMAYR4zc | ssh-rsa … |

**Sheet: Codes**

| Codes |   |   |
|---|---|---|
| What the values in the other two sheets mean. |   |   |
| Column | Value | Meaning |
| Status | Active | In use. Partner can log in. |
| Status | Hold | Paused. Account is kept ready but the partner cannot log in. |
| Status | Closed | Relationship ended. Row kept for history only. |
| Direction | IN | Partner sends to us. Inbound folder only. |
| Direction | OUT | Partner picks up from us. Outbound folder only. |
| Direction | BOTH | Inbound and outbound folders. |
| Quota GB |   | Limit on everything under the partner's folder, both directions together. 1 GB = 1024 MB here. |
| Keep days |   | Files older than this are deleted from the partner's folders. |
| Key status | Current | In use. A partner can have more than one. |
| Key status | Replaced | Old key, partner has rotated off it. |
| Key status | Closed acct | Belongs to a closed account. |
