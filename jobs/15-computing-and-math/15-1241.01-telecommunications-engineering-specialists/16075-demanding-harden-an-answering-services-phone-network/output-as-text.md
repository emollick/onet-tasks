# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## change-plan.docx

[Open the file](output/change-plan.docx) · Word document, 45 KB

For Zachary, Susan, Gerald and Yolanda. Written Tuesday, April 21, 2026. “C 4.1” means Exhibit C, paragraph 4.1.

**With these files loaded, three parts of Exhibit C still can’t be met by May 1: the carrier trunk isn’t encrypted, the paging gateway is out of support, and nine agent PCs run Windows 10.** Each needs an approved exception, and Earl must have the requests by noon Friday (section 6). Patching, paging, the callback line and the remote agents keep working. Section 4 lists what stops. Gerald can sign once the exceptions are approved in writing and the April 30 checks are done (section 5). Nothing here costs money.

#### 1. Do tonight: two break-ins

- **Former contractor’s access.** Jerry Bryant finished January 31, but his VPN key and a direct port to pbx1 still work. Someone used both in April, from one address (203.0.113.217), and copied data out: 432 MB from pbx1 on April 9 (1:43 to 2:18 AM), then 1.27 GB from NAS1 on April 14 (12:58 to 1:44 AM). Voicemail is on pbx1 and call recordings are on NAS1. I can’t tell who it was or which files were taken.

- **Toll fraud.** On March 21 and 22, hidden callers used the CB-041 callback PIN for 99 calls (2,477 minutes) to Jamaica, Grenada, the Dominican Republic and Turks and Caicos. On March 29, strangers dialed straight through the phone system to Antigua and the British Virgin Islands: 9 calls, 110 minutes. April’s calls weren’t in the folder, so it may still be going on.

C 7.1 gives us 48 hours from finding this, confirmed or not. Counting from when I got the files, **Earl needs to hear by 8:45 AM Wednesday, April 22.** Susan can send this:

> “We are reporting suspected unauthorized access under Exhibit C 7.1. On April 7, 9 and 14 a former contractor’s access was used to reach our phone server and file storage, and about 1.7 GB was copied out. These systems hold voicemail and call recordings. We do not yet know whether MCVHS information is included. Separately, on March 21, 22 and 29 outside callers placed international calls through our phone system. We found both on April 20, are closing the access, and are keeping logs and system images. We will update you as we learn more.”

**Zachary, copy evidence first:** /var/log from edge1, pbx1, NAS1 and LOG1, wg show, /etc, /home and /root from pbx1, and an NAS1 snapshot. Take a disk image of pbx1 before Sunday. Then lock out, tonight if Gerald agrees and by the 3:00 AM Wednesday slot at the latest. None of this drops a call:

[TABLE]

#### 2. Who decides or does what, and when

[TABLE]

#### 3. Loading

**Weekday slot, Thursday, April 23, 3:00 to 5:00 AM. Zachary. Nothing drops.** Post anything that fails by noon Friday, so the files can be corrected before Sunday.

| **Step**                                                                                                                                                                                             | **Check**                                                                                                                                  |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| **Switch Part 2.** Then move LOG1’s nightly switch backup from Telnet to SSH and its polling to SNMPv3.                                                                                              | The dead-jack rehearsal takes every line. The 2:15 AM backups on Friday and Saturday arrive by SSH.                                        |
| **Logs.** On edge1, pbx1 and pbx2, install rsyslog if missing and put :msg, contains, "nft-" @10.40.30.40:514 in /etc/rsyslog.d/60-log1.conf. Set LOG1 to keep them 100 days (C 2.5 asks for 90).    | logger nft-test on each box shows up on LOG1.                                                                                              |
| **Dry run.** nft -c -f with each firewall file on its own machine.                                                                                                                                   | No output means it’s good.                                                                                                                 |
| **Three things I couldn’t see.** What notify911 contacts, whether pbx2 has the callback PINs (the 5-minute copy doesn’t carry them), and whether anything uses IPv6 (conntrack -L -f ipv6 on edge1). | notify911 uses our mail relay or stays inside. pbx2 lists the same PINs as pbx1, without the old CB-041 one. No IPv6 session that matters. |

**Sunday, April 26, 2:00 to 4:00 AM.** Two people on the line, loading from JUMP1. **Start nothing new after 3:40.** Back out any step that isn’t right within 10 minutes. If the carrier can’t reach us for about 90 seconds, calls roll to Gem City, who can hold them for 60 minutes. The **basic check** is: a call in and a call out with sound both ways, a Patch, a test page, a callback-line call, and a remote agent call.

| **Time** | **Step**                                                                                                                                                                                                                | **Check**                                                                                                                                                                                                                               | **Back out**                                                             |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| 1:45     | **1. Ready.** Duane says go. On edge1: (echo flush ruleset; nft list ruleset) \> /root/edge1-before.nft. On pbx1: copy extensions.conf to extensions.conf.before. The nightly offsite backup will be running. Leave it. | Basic check passes before we touch anything. If not, stop.                                                                                                                                                                              | None needed                                                              |
| 2:05     | **2. pbx2 firewall.** nft -f pbx-host.nft                                                                                                                                                                               | pbx2 doesn’t hold 10.40.30.10. Both database copies say Running: Yes. SSH from JUMP1 works.                                                                                                                                             | nft flush ruleset                                                        |
| 2:15     | **3. pbx1 firewall.** Same file                                                                                                                                                                                         | Basic check, screen pop, and pbx2 still on standby. Keep on both: copy to /etc/nftables.conf, systemctl enable nftables.                                                                                                                | nft flush ruleset                                                        |
| 2:25     | **4. Dialplan.** Put extensions.conf in /etc/asterisk on pbx1, then asterisk -rx "dialplan reload"                                                                                                                      | Basic check. 513-555-0151 rings through. 933 reads our address. The callback line refuses a 1-876 number. A Patch to the Ireland doctor connects (7:30 AM there; Susan arranges it). After 5 minutes pbx2’s /srv/sync has the new file. | Copy .before back, reload                                                |
| 2:40     | **5. edge1.** systemctl disable --now radvd, then systemd-run --on-active=600 --unit=edge-undo nft -f /root/edge1-before.nft, then nft -f edge1.nft                                                                     | Within 10 minutes: a new SSH session opens, basic check, a web page from guest Wi-Fi, central station sees the fire panel, refusals arrive on LOG1. Then systemctl stop edge-undo.timer, copy to /etc/nftables.conf, enable.            | It undoes itself after 10 minutes, or load the before file. Start radvd. |
| 3:00     | **6. Switch,** Part 3, blocks A to E. Block D only if the address table is full. Block E only if LOG1’s 2:15 backup came by SSH.                                                                                        | Listed under each block. After each: a floor phone, CallScribe and a page.                                                                                                                                                              | Each block undoes itself after 10 minutes unless confirmed               |
| 3:35     | **7. Standby tests.** PBX pair: stop keepalived on pbx1, test, start it. WAN: as on February 8. **Calls in progress drop at each changeover** (about 9 seconds for the PBX), so Duane picks the moment.                 | Basic check on pbx2, then on WAN2. Remote agents may lose WAN2 if their VPN only knows WAN1. Desk phones still ring after each return.                                                                                                  | Past 3:40, move this to Sunday, May 3                                    |
| 3:50     | **8. Finish.** Switch block F. Standby pager: nft 'insert rule inet filter forward ip saddr 10.40.30.25 ip daddr 198.51.100.140 drop', send a page, then reload /etc/nftables.conf.                                     | The page arrives after about 30 seconds. Basic check once more. A Mill Creek schedule file has come in since 2:40. Tell Duane, the NOC, Gem City and the central station we’re done.                                                    | None needed                                                              |

**How far this is tested.** I loaded both firewall files on a Linux test machine and replayed every kind of traffic in the two weeks of flows. I also ran all 4,720 March calls through the new dialplan’s matching rules. Only what’s in section 4 was refused, plus the fraud and the internet scanning. I had no switch or Asterisk to load on, hence Thursday’s rehearsal and the timed undo.

#### 4. What stops on Sunday

- **Web browsing at positions 14 to 22** (seven seats in daily use and two storm seats) until each has Windows 11. CallScribe, phones and labels still work there.

- **AnyDesk on MSGDESK.** Harbor Point comes in by VPN instead.

- **Zachary’s direct SSH to pbx1 from home.** He goes through JUMP1, where the MFA is.

- **Calls abroad, to the Caribbean and to 900 and 976 numbers,** except the two doctors above, from agent phones and Patch only. Apart from the fraud, March had none.

- **Camera video going to an outside host** (1.7 GB in two weeks). It looks like the phone app nobody uses. Viewing from the office manager’s PC still works.

- **A web connection PAGEGW makes every third night** to 203.0.113.52. Folake says it needs nothing like it. Zachary, ask her what it is.

- **Guest Wi-Fi reaching NAS1 and the cameras; agent PCs reaching each other; IPv6; the Office 7 jack.** Websites still work over IPv4.

#### 5. Before Gerald signs

| **Exhibit C** | **How it’s met**                                                                                                                                                | **Where it stands**                  |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| 2.1 to 2.4    | edge1.nft: everything refused unless listed, same on both connections                                                                                           | Sunday                               |
| 2.5           | Refusals go to LOG1, kept 100 days                                                                                                                              | Thursday and Sunday                  |
| 3.1 to 3.3    | Administration from JUMP1 only, AnyDesk removed, Telnet and old SNMP off                                                                                        | Sunday, plus checks below            |
| 3.4           | Bryant’s access removed                                                                                                                                         | Tonight, plus checks below           |
| 4.1           | PAGEGW and Windows 10                                                                                                                                           | **Exceptions 2 and 3**               |
| 4.2, 4.3      | Switch blocks A to C, and pbx-host.nft                                                                                                                          | Sunday                               |
| 5.1, 5.2      | Switch blocks D and A                                                                                                                                           | Sunday                               |
| 6.1, 6.2      | extensions.conf. The callback line is the one way from an outside call to an outside line. It needs a PIN and is limited to the US, its territories and Canada. | Sunday, plus Susan’s written reasons |
| 6.3           | Carrier trunk                                                                                                                                                   | **Exception 1**                      |
| 7.1           | Incident notice                                                                                                                                                 | Wednesday, 8:45 AM                   |

An inaccurate statement is a material breach, so these need a yes first. If Earl refuses one of the three requests or hasn’t answered, don’t sign that we comply.

- Earl’s written approval of all three exceptions. The statement has to list them.

- MSGDESK remote desktop, the NAS1 console and LOG1 SSH accept JUMP1 only. edge1 can’t filter inside the server segment, so each needs its own firewall setting (C 3.1).

- Unencrypted web pages, Telnet and SNMP v1/v2c are off on ATA1, the phones, UPS1, the door controller, NVR1, AP-1, the copier and the label printer (C 3.3). I had no settings for these.

- Support dates are rechecked for every system. Most of the register was last checked August 14, 2025, before Windows 10 ended. Start with the switch’s IOS XE 17.9.5 and NAS1 (C 4.1).

- Every password and key Bryant knew is changed (C 3.4), and the time clock (10.40.40.245) is added to the register.

#### 6. Exception requests, ready to send

Susan: copy everything below this line. I named Yolanda and Zachary as the people responsible. Change that if it’s wrong, and edit Request 3 if Yolanda decides differently on the Windows 10 seats.

To: earnold@mcvhs.org  
Subject: MCV-BAA-2291, Exhibit C: three exception requests for May 1, 2026

Earl, under section 8.1 we request the three exceptions below. Please send your decision in writing by Wednesday, April 29, so our officer can list them in the compliance statement due May 1.

##### Request 1. Requirement 6.3, encrypted call signaling and audio

**System:** Carrier SIP trunk OR-513-20817, Ohio River Fiber & Voice, to phone servers pbx1 and pbx2

**Reason:** The carrier’s Standard platform doesn’t offer TLS or SRTP. Its Voice Edge 2 platform does, but the move takes 25 business days from a signed order and can’t be shortened.

**In place meanwhile:** From April 26 our firewall accepts signaling only from the carrier’s two addresses and audio only from its three published ranges, on both internet connections. Remote agents’ calls already travel in an encrypted VPN.

**Person responsible:** Yolanda Shaw

**End date:** July 31, 2026

##### Request 2. Requirement 4.1, supported software

**System:** PAGEGW, paging gateway, Windows Embedded Standard 7

**Reason:** It gets no more security updates. About 31 physicians rely on it for pages, which carry a patient’s first name and callback number. A supported replacement is on order and ships the week of June 15.

**In place meanwhile:** From April 26 a filter on its switch port limits it to the message server, the paging carrier’s two addresses, our router for name lookup and time, and remote desktop from one management PC. The other servers on its segment are blocked from it.

**Person responsible:** Zachary Cox

**End date:** July 31, 2026

##### Request 3. Requirement 4.1, supported software

**System:** Nine agent PCs, AG-14 to AG-22, Windows 10 Pro 22H2. Two of them are storm seats and normally off.

**Reason:** Microsoft’s security updates for Windows 10 ended October 14, 2025, and we hold no extended support. Four PCs will be upgraded to Windows 11. Five can’t run it and will be replaced.

**In place meanwhile:** From April 26 a filter on each switch port limits the PC to the message system, the label printer and our router. It has no internet access, and the agent PCs can’t reach each other.

**Person responsible:** Zachary Cox

**End date:** July 31, 2026

## edge1.nft

[Open the file](output/edge1.nft) · NFT file, 15 KB

```
#!/usr/sbin/nft -f
#
# edge1 full ruleset.  Replaces everything now loaded.  nftables 1.0.6, Debian 12.
# Load in the Sunday 26 April 2026 window, step 5 of change-plan.docx.  Nothing to fill in.
#
#   check only:   nft -c -f edge1.nft
#   load:         nft -f edge1.nft         (all or nothing, calls in progress stay up)
#
# How to read it
#  - Nothing passes in, out or between segments unless a rule below says so.  Same rules on both WANs.
#  - Replies are accepted by connection tracking.  The asking side is checked against the rules on
#    EVERY packet, so a session that was open before the load and is not allowed stops at once.
#  - Everything refused is logged with a prefix starting "nft-edge".  rsyslog sends those to LOG1.
#  - IPv6 is off.  It is refused from inside, so PCs fall back to IPv4 without waiting.
#  - "C 2.2" and so on is the Exhibit C paragraph the rule serves.

flush ruleset

# ---- our side -------------------------------------------------------------------------------------
define WANS       = { "eno1", "eno2" }
define WAN_IPS    = { 203.0.113.10, 198.51.100.34 }
define PBX_VIP    = 10.40.30.10
define PBX1       = 10.40.30.11
define PBX2       = 10.40.30.12
define MSGDESK    = 10.40.30.20
define PAGEGW     = 10.40.30.25
define NAS1       = 10.40.30.30
define LOG1       = 10.40.30.40
define JUMP1      = 10.40.99.10
define SWITCH     = 10.40.99.2
define ATA1       = 10.40.10.240
define UPS1       = 10.40.60.10
define FIREPANEL  = 10.40.60.20
define DOORCTL    = 10.40.60.30
define NVR1       = 10.40.60.40
define TIMECLOCK  = 10.40.40.245
define COPIER     = 10.40.40.250
define PHONES     = { 10.40.10.50-10.40.10.199, 10.40.10.240, 10.40.10.241 }  # DHCP pool, ATA1, break room
define AGENT_PCS  = 10.40.20.100-10.40.20.199
define OFFICE_PCS = 10.40.40.100-10.40.40.199
define GUESTS     = 10.40.70.20-10.40.70.200
define REMOTE     = 10.40.80.101-10.40.80.112
define VPN_ADMINS = { 10.40.80.5, 10.40.80.6 }      # Zachary, telecom
define VPN_HARBOR = 10.40.80.20                     # Harbor Point.  Dead until Zachary adds their key to wg0

# ---- outside --------------------------------------------------------------------------------------
define SBCS       = { 192.0.2.10, 192.0.2.74 }                       # carrier signaling
define MEDIA      = { 192.0.2.32/27, 192.0.2.96/27, 192.0.2.160/27 } # carrier audio.  .160/27 live 28 April
define MCVHS_SFTP = { 203.0.113.130, 203.0.113.194 }                 # main, and their standby data center
define RELAY      = 198.51.100.90                                    # our mail relay
define SMS        = { 203.0.113.45, 203.0.113.46 }                   # secure text service
define LICENSE    = 203.0.113.61                                     # CallScribe, 1st of month about 03:00
define PAGE_SNPP  = { 198.51.100.140, 198.51.100.172 }               # paging carrier, first and standby
define VAULT      = 203.0.113.80                                     # nightly backup
define VAULT_ARC  = 203.0.113.88                                     # recordings archive, 1st of month 04:00
define FIRE_RX    = { 198.51.100.210, 198.51.100.226 }               # central station, first and second
define DOOR_CLOUD = 198.51.100.180
define CLOCK_HOST = 203.0.113.101                                    # time clock vendor
define DNS_UP     = { 9.9.9.9, 149.112.112.112 }
define GW_PING    = { 203.0.113.9, 198.51.100.33, 9.9.9.9 }          # what wan-failover pings


table inet filter {

	# ---------------------------------------------------------------- to edge1 itself
	chain input {
		type filter hook input priority filter; policy drop;

		iifname "lo" accept
		ct direction reply ct state established accept
		ct state related meta l4proto { icmp, ipv6-icmp } accept

		# VPN listener, the one service open to any address (C 2.3)
		iifname $WANS ip daddr $WAN_IPS udp dport 51820 accept

		# DHCP, only on the four segments that use it
		iifname "vl10" ip saddr { 0.0.0.0, 10.40.10.0/24 } ip daddr { 255.255.255.255, 10.40.10.1 } udp sport 68 udp dport 67 accept
		iifname "vl20" ip saddr { 0.0.0.0, 10.40.20.0/24 } ip daddr { 255.255.255.255, 10.40.20.1 } udp sport 68 udp dport 67 accept
		iifname "vl40" ip saddr { 0.0.0.0, 10.40.40.0/24 } ip daddr { 255.255.255.255, 10.40.40.1 } udp sport 68 udp dport 67 accept
		iifname "vl70" ip saddr { 0.0.0.0, 10.40.70.0/24 } ip daddr { 255.255.255.255, 10.40.70.1 } udp sport 68 udp dport 67 accept

		# DNS and time, each segment to its own gateway address
		iifname "vl10" ip saddr 10.40.10.0/24 ip daddr 10.40.10.1 udp dport { 53, 123 } accept
		iifname "vl20" ip saddr 10.40.20.0/24 ip daddr 10.40.20.1 udp dport { 53, 123 } accept
		iifname "vl30" ip saddr 10.40.30.0/24 ip daddr 10.40.30.1 udp dport { 53, 123 } accept
		iifname "vl40" ip saddr 10.40.40.0/24 ip daddr 10.40.40.1 udp dport { 53, 123 } accept
		iifname "vl60" ip saddr 10.40.60.0/24 ip daddr 10.40.60.1 udp dport { 53, 123 } accept
		iifname "vl70" ip saddr 10.40.70.0/24 ip daddr 10.40.70.1 udp dport { 53, 123 } accept
		iifname "vl99" ip saddr 10.40.99.0/24 ip daddr 10.40.99.1 udp dport { 53, 123 } accept
		iifname "wg0"  ip saddr 10.40.80.0/24 ip daddr 10.40.80.1 udp dport { 53, 123 } accept
		iifname "vl10" ip saddr 10.40.10.0/24 ip daddr 10.40.10.1 tcp dport 53 accept
		iifname "vl20" ip saddr 10.40.20.0/24 ip daddr 10.40.20.1 tcp dport 53 accept
		iifname "vl30" ip saddr 10.40.30.0/24 ip daddr 10.40.30.1 tcp dport 53 accept
		iifname "vl40" ip saddr 10.40.40.0/24 ip daddr 10.40.40.1 tcp dport 53 accept
		iifname "vl60" ip saddr 10.40.60.0/24 ip daddr 10.40.60.1 tcp dport 53 accept
		iifname "vl70" ip saddr 10.40.70.0/24 ip daddr 10.40.70.1 tcp dport 53 accept
		iifname "vl99" ip saddr 10.40.99.0/24 ip daddr 10.40.99.1 tcp dport 53 accept
		iifname "wg0"  ip saddr 10.40.80.0/24 ip daddr 10.40.80.1 tcp dport 53 accept

		# Administration from JUMP1 only (C 3.1).  Metrics to LOG1.
		iifname "vl99" ip saddr $JUMP1 ip daddr 10.40.99.1 tcp dport 22 accept
		iifname "vl99" ip saddr $JUMP1 ip daddr 10.40.99.1 icmp type echo-request accept
		iifname "vl30" ip saddr $LOG1  ip daddr 10.40.30.1 tcp dport 9100 accept

		# IPv6 neighbor discovery on the LAN, only so the refusal in "forward" reaches the PC
		iifname { "vl20", "vl30", "vl40" } icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept

		limit rate 100/second burst 500 packets log prefix "nft-edge-in " level info
		counter drop
	}

	# ---------------------------------------------------------------- through edge1
	chain forward {
		type filter hook forward priority filter; policy drop;

		ct direction reply ct state established accept
		ct state related meta l4proto { icmp, ipv6-icmp } accept

		# ==== in from the internet (addresses here are after the port forwards below) ====
		# Carrier signaling, both SBCs
		iifname $WANS oifname "vl30" ip saddr $SBCS ip daddr $PBX_VIP udp dport 5060 accept
		# Carrier audio.  They may speak first and may change address mid-call, so this cannot rely on replies
		iifname $WANS oifname "vl30" ip saddr $MEDIA ip daddr $PBX_VIP udp sport 20000-45000 udp dport 10000-14999 accept
		# Mill Creek on-call schedule files (port 2022 outside)
		iifname $WANS oifname "vl30" ip saddr $MCVHS_SFTP ip daddr $MSGDESK tcp dport 22 accept

		# ==== out to the internet ====
		# PBX to carrier
		iifname "vl30" oifname $WANS ip saddr $PBX_VIP ip daddr $SBCS udp dport 5060 accept
		iifname "vl30" oifname $WANS ip saddr $PBX_VIP ip daddr $MEDIA udp sport 10000-14999 udp dport 20000-45000 accept
		# PBX pair to our own mail relay, for the notice notify911 sends.  Nothing used this in the two
		# weeks of flows (no 911 call is known in them).  Take it out if Thursday's check shows no need.
		iifname "vl30" oifname $WANS ip saddr { $PBX1, $PBX2 } ip daddr $RELAY tcp dport 587 accept
		# CallScribe: mail, secure text, license
		iifname "vl30" oifname $WANS ip saddr $MSGDESK ip daddr $RELAY tcp dport 587 accept
		iifname "vl30" oifname $WANS ip saddr $MSGDESK ip daddr $SMS tcp dport 443 accept
		iifname "vl30" oifname $WANS ip saddr $MSGDESK ip daddr $LICENSE tcp dport 443 accept
		# Pages, first and standby
		iifname "vl30" oifname $WANS ip saddr $PAGEGW ip daddr $PAGE_SNPP tcp dport 444 accept
		# Backup and recordings archive
		iifname "vl30" oifname $WANS ip saddr $NAS1 ip daddr $VAULT tcp dport 22 accept
		iifname "vl30" oifname $WANS ip saddr $NAS1 ip daddr $VAULT_ARC tcp dport 443 accept
		# LOG1 is the update server, so it may go to any address (C 2.2)
		iifname "vl30" oifname $WANS ip saddr $LOG1 tcp dport { 80, 443 } accept
		# Fire panel, both receivers.  The fire department is called after 5 minutes of silence.
		iifname "vl60" oifname $WANS ip saddr $FIREPANEL ip daddr $FIRE_RX udp dport 3061 accept
		# Door badge list
		iifname "vl60" oifname $WANS ip saddr $DOORCTL ip daddr $DOOR_CLOUD tcp dport 8883 accept
		# Copier scan to email.  Time clock to its vendor.
		iifname "vl40" oifname $WANS ip saddr $COPIER ip daddr $RELAY tcp dport 587 accept
		iifname "vl40" oifname $WANS ip saddr $TIMECLOCK ip daddr $CLOCK_HOST tcp dport 443 accept
		# Web browsing, user and guest segments only (C 2.2).  Positions 14 to 22 are stopped at the switch.
		iifname "vl20" oifname $WANS ip saddr $AGENT_PCS tcp dport { 80, 443 } accept
		iifname "vl40" oifname $WANS ip saddr $OFFICE_PCS tcp dport { 80, 443 } accept
		iifname "vl70" oifname $WANS ip saddr $GUESTS tcp dport { 80, 443 } accept

		# ==== between our segments ====
		# Phones and ATA to the PBX: signaling, audio, provisioning
		iifname "vl10" oifname "vl30" ip saddr $PHONES ip daddr $PBX_VIP udp dport 5060 accept
		iifname "vl10" oifname "vl30" ip saddr $PHONES ip daddr $PBX_VIP udp dport 10000-14999 accept
		iifname "vl10" oifname "vl30" ip saddr $PHONES ip daddr $PBX_VIP tcp dport 443 accept
		# PBX to phones.  Needed in its own right: wan-failover clears the 5060 entries, and after that the
		# PBX speaks first.  Without the 5060 rules phones would not ring after a WAN change or a reboot.
		iifname "vl30" oifname "vl10" ip saddr $PBX_VIP ip daddr $PHONES udp sport 5060 udp dport 1024-65535 accept
		iifname "vl30" oifname "vl10" ip saddr $PBX_VIP ip daddr $PHONES udp sport 10000-14999 udp dport 11780-12780 accept
		# Remote agents: softphone and CallScribe.  (Softphone ports are chosen by the laptop.)
		iifname "wg0" oifname "vl30" ip saddr $REMOTE ip daddr $PBX_VIP udp dport 5060 accept
		iifname "wg0" oifname "vl30" ip saddr $REMOTE ip daddr $PBX_VIP udp dport 10000-14999 accept
		iifname "wg0" oifname "vl30" ip saddr $REMOTE ip daddr $MSGDESK tcp dport { 443, 8443 } accept
		iifname "vl30" oifname "wg0" ip saddr $PBX_VIP ip daddr $REMOTE udp sport 5060 udp dport 1024-65535 accept
		iifname "vl30" oifname "wg0" ip saddr $PBX_VIP ip daddr $REMOTE udp sport 10000-14999 udp dport 1024-65535 accept
		# CallScribe from agent and office PCs
		iifname "vl20" oifname "vl30" ip saddr $AGENT_PCS ip daddr $MSGDESK tcp dport { 443, 8443 } accept
		iifname "vl40" oifname "vl30" ip saddr $OFFICE_PCS ip daddr $MSGDESK tcp dport 443 accept
		# Office share on NAS1.  Cameras from the office manager's PC, OF-02, known by its network card.
		iifname "vl40" oifname "vl30" ip saddr $OFFICE_PCS ip daddr $NAS1 tcp dport 445 accept
		iifname "vl40" oifname "vl60" ether saddr 8c:ec:4b:24:e3:f7 ip saddr $OFFICE_PCS ip daddr $NVR1 tcp dport 443 accept
		# LOG1: polls the UPS and switch (SNMPv3), fetches the switch config (SSH).  Logs and traps back to it.
		iifname "vl30" oifname "vl60" ip saddr $LOG1 ip daddr $UPS1 udp dport 161 accept
		iifname "vl30" oifname "vl99" ip saddr $LOG1 ip daddr $SWITCH udp dport 161 accept
		iifname "vl30" oifname "vl99" ip saddr $LOG1 ip daddr $SWITCH tcp dport 22 accept
		iifname "vl60" oifname "vl30" ip saddr $UPS1 ip daddr $LOG1 udp dport 162 accept
		iifname "vl99" oifname "vl30" ip saddr $SWITCH ip daddr $LOG1 udp dport 514 accept
		# Administration, from JUMP1 only (C 3.1)
		iifname "vl99" oifname "vl30" ip saddr $JUMP1 ip daddr { $PBX1, $PBX2, $LOG1 } tcp dport 22 accept
		iifname "vl99" oifname "vl30" ip saddr $JUMP1 ip daddr { $MSGDESK, $PAGEGW } tcp dport 3389 accept
		iifname "vl99" oifname "vl30" ip saddr $JUMP1 ip daddr $NAS1 tcp dport 5001 accept
		iifname "vl99" oifname "vl30" ip saddr $JUMP1 ip daddr $LOG1 tcp dport 3128 accept
		iifname "vl99" oifname "vl60" ip saddr $JUMP1 ip daddr { $UPS1, $DOORCTL, $NVR1 } tcp dport 443 accept
		iifname "vl99" oifname "vl10" ip saddr $JUMP1 ip daddr $ATA1 tcp dport 443 accept
		# From outside, administration reaches JUMP1's MFA sign-in and nothing else (C 3.1)
		iifname "wg0" oifname "vl99" ip saddr $VPN_ADMINS ip daddr $JUMP1 tcp dport 3389 accept
		iifname "wg0" oifname "vl99" ip saddr $VPN_HARBOR ip daddr $JUMP1 tcp dport 3389 accept

		# ==== everything else ====
		limit rate 100/second burst 500 packets log prefix "nft-edge-fwd " level info
		iifname { "vl20", "vl30", "vl40" } meta nfproto ipv6 counter reject with icmpv6 type admin-prohibited
		counter drop
	}

	# ---------------------------------------------------------------- from edge1 itself
	chain output {
		type filter hook output priority filter; policy drop;

		oifname "lo" accept
		ct direction reply ct state established accept
		ct state related meta l4proto { icmp, ipv6-icmp } accept

		# The router's own DNS and time (C 2.2)
		oifname $WANS ip daddr $DNS_UP udp dport 53 accept
		oifname $WANS ip daddr $DNS_UP tcp dport 53 accept
		oifname $WANS udp dport 123 accept
		# wan-failover: the pings that decide, and the sign-in that tells the PBX its new address
		oifname $WANS ip daddr $GW_PING icmp type echo-request accept
		oifname "vl30" ip saddr 10.40.30.1 ip daddr $PBX_VIP tcp dport 22 accept
		# DHCP answers (broadcast, so tracking does not see them as replies) and dnsmasq's address check
		oifname { "vl10", "vl20", "vl40", "vl70" } udp sport 67 udp dport 68 accept
		oifname { "vl10", "vl20", "vl40", "vl70" } icmp type echo-request accept
		# Logs to LOG1 (C 2.5), updates through LOG1
		oifname "vl30" ip saddr 10.40.30.1 ip daddr $LOG1 udp dport 514 accept
		oifname "vl30" ip saddr 10.40.30.1 ip daddr $LOG1 tcp dport 3128 accept
		# See "input"
		oifname { "vl20", "vl30", "vl40" } icmpv6 type { nd-neighbor-solicit, nd-neighbor-advert } accept

		limit rate 100/second burst 500 packets log prefix "nft-edge-out " level info
		counter drop
	}
}


# ---- WAN2 marks, unchanged: what comes in on WAN2 is answered on WAN2 --------------------------------
table ip mangle {
	chain prerouting {
		type filter hook prerouting priority mangle; policy accept;
		iifname "eno2" ct state new ct mark set 0x00000002
		iifname "vl*" ct mark 0x00000002 meta mark set 0x00000002
	}

	chain output {
		type route hook output priority mangle; policy accept;
		ct mark 0x00000002 meta mark set 0x00000002
	}
}


# ---- port forwards, now for named senders only.  2222 to pbx1 is gone. --------------------------------
table ip nat {
	chain prerouting {
		type nat hook prerouting priority dstnat; policy accept;
		iifname $WANS ip saddr $SBCS udp dport 5060 dnat to 10.40.30.10
		iifname $WANS ip saddr $MEDIA udp sport 20000-45000 udp dport 10000-14999 dnat to 10.40.30.10
		iifname $WANS ip saddr $MCVHS_SFTP tcp dport 2022 dnat to 10.40.30.20:22
	}

	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
		oifname $WANS masquerade
	}
}
```

## extensions.conf

[Open the file](output/extensions.conf) · CONF file, 12 KB

```
; /etc/asterisk/extensions.conf
; Losantiville Physicians Exchange   pbx1 / pbx2 (pbx1 copies to pbx2 every 5 min)
; Asterisk 20.15.2, chan_pjsip
; last full edit J. Bryant 2024-11-19; E.164 line added ZC 2026-03-12 for CallScribe 8.4
; Full replacement for Sunday 26 April 2026, change-plan.docx step 4.  Nothing to fill in.
;   load on pbx1:  asterisk -rx "dialplan reload"      (calls in progress stay up)
;
; What changed, all for Mill Creek Exhibit C section 6
;  1. A caller from outside can no longer reach an outside line.  from-trunk lost its outbound-all line.
;  2. The physician callback line dials the US, its territories and Canada only.
;  3. Every call to the carrier is checked in [screen].  Abroad, offshore "1+" area codes, 900 and 976
;     are refused and logged.  Numbers allowed abroad are listed one by one in [outbound-all], with dates.
;  4. Patches abroad work again.  Since CallScribe 8.4 they have gone out without 011, which the carrier rejects.
;  5. 911 from a Patch goes through [emergency], so it carries the number our address is filed under.
; Context names used by pjsip_phones.conf and CallScribe are unchanged.

[general]
static=yes
writeprotect=yes
autofallthrough=yes
clearglobalvars=no

[globals]
TRUNK_A=orfv-a
TRUNK_B=orfv-b
MAINCID=5135550100
CALLBACKCID=5135550177

;----------------------------------------------------------------------
; INBOUND.  Carrier sends 10 digits in the Request-URI.
;----------------------------------------------------------------------
[from-trunk]
exten => 5135550100,1,Goto(ivr-main,s,1)
exten => 5135550101,1,Goto(ivr-main,s,1)
; client lines, CallScribe works out the account from the DID
exten => _513555011X,1,Goto(client-answer,${EXTEN},1)
exten => _513555012X,1,Goto(client-answer,${EXTEN},1)
exten => _513555013X,1,Goto(client-answer,${EXTEN},1)
exten => _859555010X,1,Goto(client-answer,${EXTEN},1)
exten => _859555012X,1,Goto(client-answer,${EXTEN},1)
exten => _937555014X,1,Goto(client-answer,${EXTEN},1)
; doctors ring this one to call a patient back
exten => 5135550177,1,Goto(callback-line,s,1)
; passthrough accounts, line rings straight through to the practice
exten => 5135550151,1,Goto(passthrough,${EXTEN},1)
exten => 5135550152,1,Goto(passthrough,${EXTEN},1)
exten => 8595550153,1,Goto(passthrough,${EXTEN},1)
; fax
exten => 5135550160,1,Dial(PJSIP/2901,40)
; NEVER put an outbound context in here.  It let anyone who could send us a SIP call dial out on our
; trunk, and on 29 March someone did.  The passthrough accounts do not need it: they dial from
; [passthrough] below, as all 303 of their March calls did.

[ivr-main]
exten => s,1,Answer()
 same => n,Wait(1)
 same => n,Background(lpx-main-greeting)
 same => n,WaitExten(6)
exten => 1,1,Goto(client-answer,5135550100,1)
exten => 2,1,Dial(PJSIP/2204&PJSIP/2205,30)
 same => n,VoiceMail(2204@default,u)
 same => n,Hangup()
exten => t,1,Goto(client-answer,5135550100,1)
exten => i,1,Goto(client-answer,5135550100,1)

[client-answer]
exten => _X.,1,Answer()
 same => n,Set(__LPXDID=${EXTEN})
 same => n,Set(MONFILE=/var/spool/asterisk/monitor/${STRFTIME(${EPOCH},,%Y/%m/%d)}/${EXTEN}-${UNIQUEID}.wav)
 same => n,MixMonitor(${MONFILE},b)
 same => n,Queue(agents,t,,,600)
 same => n,Playback(lpx-please-hold)
 same => n,Queue(agents,t,,,600)
 same => n,Hangup()

[passthrough]
exten => 5135550151,1,Dial(Local/18595550117@outbound-us/n,60)
 same => n,Goto(client-answer,${EXTEN},1)
exten => 5135550152,1,Dial(Local/15135550168@outbound-us/n,60)
 same => n,Goto(client-answer,${EXTEN},1)
exten => 8595550153,1,Dial(Local/18125550129@outbound-us/n,60)
 same => n,Goto(client-answer,${EXTEN},1)

;----------------------------------------------------------------------
; PHYSICIAN CALLBACK LINE  513-555-0177
; Doctor enters a PIN, gets dial tone, calls the patient.  Patient sees
; the practice side number, not the doctor's cell.
; This is our one documented way from an outside call to an outside line (Exhibit C 6.2).  The PIN
; says who it is and goes in the call record.  US, territories and Canada only, with no exceptions:
; do not point DISA at outbound-all.
;----------------------------------------------------------------------
[callback-line]
exten => s,1,Answer()
 same => n,Wait(1)
 same => n,Set(TRIES=0)
 same => n(ask),Read(PIN,lpx-enter-pin,6,,1,10)
 same => n,Set(WHO=${DB(cbpin/${FILTER(0-9,${PIN})})})
 same => n,GotoIf($["${WHO}" = ""]?bad)
 same => n,Set(CDR(accountcode)=${WHO})
 same => n,Set(CALLERID(num)=${CALLBACKCID})
 same => n,DISA(no-password,outbound-us)
 same => n,Hangup()
 same => n(bad),Log(WARNING,callback line wrong PIN from ${CALLERID(num)})
 same => n,Set(TRIES=$[${TRIES}+1])
 same => n,GotoIf($[${TRIES} < 3]?ask)
 same => n,Playback(vm-goodbye)
 same => n,Hangup()

;----------------------------------------------------------------------
; PHONES
;----------------------------------------------------------------------
[internal]
exten => _2[0-2]XX,1,Dial(PJSIP/${EXTEN},25)
 same => n,Hangup()
exten => 2290,1,Dial(PJSIP/2290,25)
exten => *97,1,VoiceMailMain(${CALLERID(num)}@default)
exten => *45,1,AddQueueMember(agents,PJSIP/${CALLERID(num)})
 same => n,Playback(agent-loginok)
 same => n,Hangup()
exten => *46,1,RemoveQueueMember(agents,PJSIP/${CALLERID(num)})
 same => n,Playback(agent-loggedoff)
 same => n,Hangup()

[agents]            ; 2101-2122 floor, 2151-2162 remote
include => internal
include => outbound-all

[supervisors]       ; 2001-2003
exten => _*55X.,1,ChanSpy(PJSIP/${EXTEN:3},qw)
include => internal
include => outbound-all

[office]            ; 2204-2206
include => internal
include => outbound-us

[ata]               ; 2901 fax, 2902 TAP modem (dials 1-888-555-0190)
include => outbound-us

[breakroom]         ; 2290 wall phone
include => internal
exten => 911,1,Goto(emergency,911,1)

;----------------------------------------------------------------------
; CALLSCRIBE PATCH.  Agent presses Patch, CallScribe originates
; Local/<number>@patch-out over AMI and bridges it to the caller.
; CallScribe 8.4 sends + and the country code.  US and Canada: +1 and ten digits.  Abroad: the
; carrier wants 011 in front.  Three-digit codes (988) and older formats fall through to outbound-all.
;----------------------------------------------------------------------
[patch-out]
exten => _+1NXXNXXXXXX,1,Goto(outbound-all,${EXTEN:1},1)
exten => _+X.,1,Goto(outbound-all,011${EXTEN:1},1)
include => outbound-all

;----------------------------------------------------------------------
; OUTBOUND.  Carrier wants 1+10 for area code numbers, 011+ for the
; rest of the world, short codes as dialed.
;
; [outbound-all]  agents, supervisors, Patch.  US, territories, Canada, PLUS the numbers listed here.
; [outbound-us]   everyone and everything else.  US, territories, Canada.
;----------------------------------------------------------------------
[outbound-all]
; ---- Numbers abroad with a current business reason (Exhibit C 6.1).  First day, last day.
; ---- To add one: copy a block, change the number and dates.  It switches itself on and off.
;
; C3066 Hyde Park Cardiology Group, on-call 1, Kingston cell on mission trip
exten => 18765550142,1,Gosub(sub-dialout,s,1(18765550142,20260413,20260510))
 same => n,Hangup()
exten => 918765550142,1,Goto(outbound-all,18765550142,1)
exten => 8765550142,1,Goto(outbound-all,18765550142,1)
; C3472 Mason Telebehavioral Health, on-call 1, sabbatical in Ireland, telehealth nights
exten => 011353209120147,1,Gosub(sub-dialout,s,1(011353209120147,20260418,20260531))
 same => n,Hangup()
exten => 9011353209120147,1,Goto(outbound-all,011353209120147,1)
;
; Left out on purpose: C3217 Bermuda (ended 28 Feb), C3325 Dominican Republic (left practice),
; C3407 Bahamas (text only), C3873 Turks and Caicos (starts 15 June, add it that week).
include => outbound-us

[outbound-us]
exten => 911,1,Goto(emergency,911,1)
exten => 9911,1,Goto(emergency,911,1)
exten => 933,1,Gosub(sub-dialout,s,1(933))
 same => n,Hangup()
exten => 988,1,Gosub(sub-dialout,s,1(988))
 same => n,Hangup()
exten => _N11,1,Gosub(sub-dialout,s,1(${EXTEN}))
 same => n,Hangup()
exten => _NXXNXXXXXX,1,Gosub(sub-dialout,s,1(1${EXTEN}))
 same => n,Hangup()
exten => _1NXXNXXXXXX,1,Gosub(sub-dialout,s,1(${EXTEN}))
 same => n,Hangup()
exten => _91NXXNXXXXXX,1,Gosub(sub-dialout,s,1(${EXTEN:1}))
 same => n,Hangup()
; these two only reach the "cannot be completed" message and the log
exten => _011.,1,Gosub(sub-dialout,s,1(${EXTEN}))
 same => n,Hangup()
exten => _9011.,1,Gosub(sub-dialout,s,1(${EXTEN:1}))
 same => n,Hangup()

; The only road to the carrier, apart from 911.  ARG1 number as the carrier wants it.
; ARG2, ARG3 first and last day, sent by [outbound-all] for a listed number abroad and by nobody else.
[sub-dialout]
exten => s,1,NoOp(out ${ARG1} from ${CALLERID(num)})
 same => n,GotoIf($["${ARG2}" != ""]?listed)
 same => n,Gosub(screen,${ARG1},1)
 same => n,GotoIf($["${GOSUB_RETVAL}" = "OK"]?cid:blocked)
 same => n(listed),Set(LOCAL(TODAY)=${STRFTIME(${EPOCH},,%Y%m%d)})
 same => n,GotoIf($[${TODAY} >= ${ARG2} & ${TODAY} <= ${ARG3}]?cid:blocked)
 same => n(cid),GotoIf($["${CALLERID(num)}" = "${CALLBACKCID}"]?go)
 same => n,Set(CALLERID(num)=${IF($["${LPXDID}" = ""]?${MAINCID}:${LPXDID})})
 same => n(go),Dial(PJSIP/${ARG1}@${TRUNK_A},60)
 same => n,GotoIf($["${DIALSTATUS}" = "CHANUNAVAIL" | "${DIALSTATUS}" = "CONGESTION"]?b:done)
 same => n(b),Dial(PJSIP/${ARG1}@${TRUNK_B},60)
 same => n(done),Return()
 same => n(blocked),Log(WARNING,blocked call to ${ARG1} from ${CALLERID(num)} account ${CDR(accountcode)} channel ${CHANNEL})
 same => n,Progress()
 same => n,Playback(cannot-complete-as-dialed,noanswer)
 same => n,Hangup(21)

; Answers OK or NO for a number in carrier format.  The closest match wins, so order does not matter.
; The "1+" area codes below are every one that is neither US, US territory nor Canada.
; 340 Virgin Islands, 670 Northern Marianas, 671 Guam, 684 American Samoa, 787 and 939 Puerto Rico are
; US territories and pass on the first line.
[screen]
exten => _1NXXNXXXXXX,1,Return(OK)
exten => _[2-578]11,1,Return(OK)
exten => 933,1,Return(OK)
exten => 988,1,Return(OK)
exten => _1242NXXXXXX,1,Return(NO)     ; Bahamas
exten => _1246NXXXXXX,1,Return(NO)     ; Barbados
exten => _1264NXXXXXX,1,Return(NO)     ; Anguilla
exten => _1268NXXXXXX,1,Return(NO)     ; Antigua and Barbuda
exten => _1284NXXXXXX,1,Return(NO)     ; British Virgin Islands
exten => _1345NXXXXXX,1,Return(NO)     ; Cayman Islands
exten => _1441NXXXXXX,1,Return(NO)     ; Bermuda
exten => _1473NXXXXXX,1,Return(NO)     ; Grenada
exten => _1649NXXXXXX,1,Return(NO)     ; Turks and Caicos
exten => _1658NXXXXXX,1,Return(NO)     ; Jamaica
exten => _1664NXXXXXX,1,Return(NO)     ; Montserrat
exten => _1721NXXXXXX,1,Return(NO)     ; Sint Maarten
exten => _1758NXXXXXX,1,Return(NO)     ; St. Lucia
exten => _1767NXXXXXX,1,Return(NO)     ; Dominica
exten => _1784NXXXXXX,1,Return(NO)     ; St. Vincent and the Grenadines
exten => _1809NXXXXXX,1,Return(NO)     ; Dominican Republic
exten => _1829NXXXXXX,1,Return(NO)     ; Dominican Republic
exten => _1849NXXXXXX,1,Return(NO)     ; Dominican Republic
exten => _1868NXXXXXX,1,Return(NO)     ; Trinidad and Tobago
exten => _1869NXXXXXX,1,Return(NO)     ; St. Kitts and Nevis
exten => _1876NXXXXXX,1,Return(NO)     ; Jamaica
exten => _1900NXXXXXX,1,Return(NO)     ; premium rate
exten => _1NXX976XXXX,1,Return(NO)     ; premium rate, 976 exchange in any area code
exten => _1800NXXXXXX,1,Return(OK)     ; toll free, where 976 is an ordinary exchange
exten => _1833NXXXXXX,1,Return(OK)
exten => _1844NXXXXXX,1,Return(OK)
exten => _1855NXXXXXX,1,Return(OK)
exten => _1866NXXXXXX,1,Return(OK)
exten => _1877NXXXXXX,1,Return(OK)
exten => _1888NXXXXXX,1,Return(OK)
exten => _X!,1,Return(NO)              ; everything else, 011 included

[emergency]
exten => 911,1,NoOp(*** 911 from ${CALLERID(num)} ***)
 same => n,System(/usr/local/sbin/notify911 "${CALLERID(num)}" &)
 same => n,Set(CALLERID(num)=${MAINCID})
 same => n,Dial(PJSIP/911@${TRUNK_A})
 same => n,Dial(PJSIP/911@${TRUNK_B})
 same => n,Hangup()
```

## pbx-host.nft

[Open the file](output/pbx-host.nft) · NFT file, 3 KB

```
#!/usr/sbin/nft -f
#
# Host firewall for pbx1 AND pbx2.  Same file on both.  nftables 1.0.6, Debian 12.
# Exhibit C 4.3.  Load pbx2 first, then pbx1 (change-plan.docx steps 2 and 3).  Nothing to fill in.
#
#   check only:   nft -c -f pbx-host.nft
#   load:         nft -f pbx-host.nft
#   keep it:      install -m 600 pbx-host.nft /etc/nftables.conf && systemctl enable nftables
#
# Inbound and forwarded traffic is refused unless listed.  Outbound from the PBX is left open here:
# edge1 limits what leaves the segment, and the PAGEGW port filter on the switch protects that box.
# Both real addresses and the shared one are listed, so nothing changes when the pair swaps over.

flush ruleset

define PBX_VIP  = 10.40.30.10
define PBX_PAIR = { 10.40.30.11, 10.40.30.12 }
define PBX_ALL  = { 10.40.30.10, 10.40.30.11, 10.40.30.12 }
define EDGE1    = 10.40.30.1
define MSGDESK  = 10.40.30.20
define LOG1     = 10.40.30.40
define JUMP1    = 10.40.99.10
define PHONES   = { 10.40.10.50-10.40.10.199, 10.40.10.240, 10.40.10.241 }   # desk phones, ATA1, break room
define REMOTE   = 10.40.80.101-10.40.80.112                                  # remote agents on the VPN
define SBCS     = { 192.0.2.10, 192.0.2.74 }
define MEDIA    = { 192.0.2.32/27, 192.0.2.96/27, 192.0.2.160/27 }           # .160/27 live 28 April

table inet filter {
	chain input {
		type filter hook input priority filter; policy drop;

		iifname "lo" accept
		ct state established accept
		ct state related meta l4proto icmp accept

		# The pair's heartbeat.  Without this both boxes go live at once.
		ip saddr $PBX_PAIR ip daddr 224.0.0.18 ip protocol 112 accept

		# SIP: carrier, phones, remote agents
		ip saddr $SBCS   ip daddr $PBX_VIP udp dport 5060 accept
		ip saddr $PHONES ip daddr $PBX_VIP udp dport 5060 accept
		ip saddr $REMOTE ip daddr $PBX_VIP udp dport 5060 accept

		# Audio, ports from rtp.conf
		ip saddr $MEDIA  ip daddr $PBX_VIP udp sport 20000-45000 udp dport 10000-14999 accept
		ip saddr $PHONES ip daddr $PBX_VIP udp dport 10000-14999 accept
		ip saddr $REMOTE ip daddr $PBX_VIP udp dport 10000-14999 accept

		# Phone provisioning
		ip saddr $PHONES ip daddr $PBX_VIP tcp dport 443 accept

		# CallScribe manager login (Patch button, screen pop)
		ip saddr $MSGDESK ip daddr $PBX_VIP tcp dport 5038 accept

		# SSH: JUMP1 to administer, edge1 for wan-failover, the pair for the 5-minute copy
		ip saddr $JUMP1    ip daddr $PBX_ALL  tcp dport 22 accept
		ip saddr $EDGE1    ip daddr $PBX_VIP  tcp dport 22 accept
		ip saddr $PBX_PAIR ip daddr $PBX_PAIR tcp dport 22 accept

		# Database copy between the pair.  Metrics to LOG1.
		ip saddr $PBX_PAIR ip daddr $PBX_PAIR tcp dport 3306 accept
		ip saddr $LOG1     ip daddr $PBX_PAIR tcp dport 9100 accept

		# Ping
		ip saddr { $EDGE1, $LOG1, $JUMP1, 10.40.30.11, 10.40.30.12 } icmp type echo-request accept

		# Everything else, IPv6 included
		limit rate 100/second burst 500 packets log prefix "nft-pbx-in " level info
		counter drop
	}

	chain forward {
		type filter hook forward priority filter; policy drop;
	}

	chain output {
		type filter hook output priority filter; policy accept;
	}
}
```

## sw-core1-changes.txt

[Open the file](output/sw-core1-changes.txt) · text, 13 KB

```
! sw-core1 changes, C9200L-48P-4G, IOS XE 17.9.5.   Goes with change-plan.docx.
!
! Paste one block at a time from JUMP1, in this order.  Lines starting with ! are ignored by the switch.
! <SECRET> marks the five values Zachary fills in before Thursday.  None is needed on Sunday.
!
!   PART 1   with the lockout, Wednesday 22 April at the latest    1 line
!   PART 2   Thursday 23 April, 03:00 to 05:00, weekday slot       drops nothing
!   PART 3   Sunday 26 April, 02:00 to 04:00, plan step 6          blocks A to E, then F saves
!
! Sunday blocks A to E open with "configure terminal revert timer 10".  If the session is lost, or
! "configure confirm" is not typed within 10 minutes, the switch puts the block back by itself.
! Never use "reload in" as a safety net here: this is the only switch and everything hangs off it.
!
! By hand, all of Sunday:     configure replace flash:before-sunday.cfg force
! By hand, all of Thursday:   configure replace flash:before-thursday.cfg force


! =====================================================================================================
! PART 1   Remove Jerry Bryant's login (Exhibit C 3.4)
! =====================================================================================================
! The "no username" line asks [confirm].  The empty line after it answers Enter.
configure terminal
no username jbryant

end
write memory
show running-config | include ^username


! =====================================================================================================
! PART 2   THURSDAY 23 APRIL, 03:00 to 05:00
! =====================================================================================================

! ---- 2.1  Saved copy, and what the Sunday auto-revert needs -------------------------------------------
configure terminal
 file prompt quiet
 archive
  path flash:revert-
  maximum 5
end
copy running-config flash:before-thursday.cfg

! ---- 2.2  Named logins, SSH key, SNMPv3.  Telnet, SNMP v2c and "admin" keep working until Sunday. -----
configure terminal
 enable algorithm-type scrypt secret <SECRET>
 no enable password
 username zcox privilege 15 algorithm-type scrypt secret <SECRET>
 username log1backup privilege 15 algorithm-type scrypt secret <SECRET>
 crypto key generate rsa general-keys label LPX-SSH modulus 3072
 ip ssh rsa keypair-name LPX-SSH
 ip ssh version 2
 ip access-list standard LOG1-ONLY
  permit host 10.40.30.40
 ip access-list standard JUMP1-ONLY
  permit host 10.40.99.10
 ip access-list standard ADMIN-HOSTS
  permit host 10.40.99.10
  permit host 10.40.30.40
  deny any log
 snmp-server view LPX-ALL iso included
 snmp-server group LPX-RO v3 priv read LPX-ALL access LOG1-ONLY
end
configure terminal
 snmp-server user log1poll LPX-RO v3 auth sha <SECRET> priv aes 128 <SECRET>
end
show ip ssh
show snmp user
! Now, before going on:
!  - open a second window from JUMP1:  ssh zcox@10.40.99.2   and reach the # prompt
!  - on LOG1 move the config backup to SSH (user log1backup) and the switch polling to SNMPv3 (user
!    log1poll, SHA, AES-128).  Run both once by hand.  The 02:15 backup on Friday, Saturday and Sunday
!    has to arrive by SSH before block E goes in.

! ---- 2.3  DHCP snooping.  Must run from now so the table is full by Sunday. --------------------------
! Phones renew at 48 hours, PCs at 12.  There are 71 hours from here to Sunday 02:00.
! Trust goes on first, on the edge1 port only (Exhibit C 5.1).
configure terminal
 interface GigabitEthernet1/0/48
  ip dhcp snooping trust
 exit
 no ip dhcp snooping information option
 ip dhcp snooping database flash:dhcp-snoop.db
 ip dhcp snooping database write-delay 60
 ip dhcp snooping vlan 10,20,30,40,99
 ip dhcp snooping
end
show ip dhcp snooping
! Want: enabled, VLANs 10,20,30,40,99, GigabitEthernet1/0/48 trusted, option 82 insertion disabled.

! ---- 2.4  Filters, written but not yet used ----------------------------------------------------------
configure terminal
 !
 ! What PAGEGW may send: pages, answers to MSGDESK and to JUMP1's remote desktop, DNS and time.
 ip access-list extended PAGEGW-IN
  permit tcp host 10.40.30.25 host 198.51.100.140 eq 444
  permit tcp host 10.40.30.25 host 198.51.100.172 eq 444
  permit tcp host 10.40.30.25 eq 5500 host 10.40.30.20
  permit tcp host 10.40.30.25 eq 3389 host 10.40.99.10
  permit udp host 10.40.30.25 host 10.40.30.1 eq 53
  permit tcp host 10.40.30.25 host 10.40.30.1 eq 53
  permit udp host 10.40.30.25 host 10.40.30.1 eq 123
  deny ip any any
 !
 ! What the other servers may send to PAGEGW: MSGDESK's page jobs, nothing else.  Their other traffic is free.
 ip access-list extended SERVER-IN
  permit tcp host 10.40.30.20 host 10.40.30.25 eq 5500
  deny ip any host 10.40.30.25
  permit ip any any
 !
 ! Positions 14 to 22, Windows 10.  PC: DHCP, DNS, time, CallScribe, label printer.  Phone: PBX, DNS, time.
 ip access-list extended W10-SEAT-IN
  permit udp any eq 68 any eq 67
  permit udp 10.40.20.0 0.0.0.255 host 10.40.20.1 eq 53
  permit tcp 10.40.20.0 0.0.0.255 host 10.40.20.1 eq 53
  permit udp 10.40.20.0 0.0.0.255 host 10.40.20.1 eq 123
  permit icmp 10.40.20.0 0.0.0.255 host 10.40.20.1
  permit tcp 10.40.20.0 0.0.0.255 host 10.40.30.20 eq 443
  permit tcp 10.40.20.0 0.0.0.255 host 10.40.30.20 eq 8443
  permit ip 10.40.20.0 0.0.0.255 host 10.40.20.250
  permit udp 10.40.10.0 0.0.0.255 host 10.40.30.10 eq 5060
  permit udp 10.40.10.0 0.0.0.255 host 10.40.30.10 range 10000 14999
  permit tcp 10.40.10.0 0.0.0.255 host 10.40.30.10 eq 443
  permit udp 10.40.10.0 0.0.0.255 host 10.40.10.1 eq 53
  permit tcp 10.40.10.0 0.0.0.255 host 10.40.10.1 eq 53
  permit udp 10.40.10.0 0.0.0.255 host 10.40.10.1 eq 123
  deny ip any any
 !
 ipv6 access-list NO-IPV6
  deny ipv6 any any
 !
 ! Fixed addresses, so ARP inspection knows them without DHCP.  From edge1's neighbor table and this
 ! switch's MAC table, 17 April.  10.40.30.10 is the shared PBX address and appears behind either box.
 arp access-list FIXED-HOSTS
  permit ip host 10.40.10.240 mac host 000b.82c0.7eb4
  permit ip host 10.40.10.241 mac host 805e.c05a.cd41
  permit ip host 10.40.20.250 mac host 0007.4d52.ed29
  permit ip host 10.40.30.10 mac host 0cc4.7a58.45ac
  permit ip host 10.40.30.10 mac host 0cc4.7a6e.1689
  permit ip host 10.40.30.11 mac host 0cc4.7a58.45ac
  permit ip host 10.40.30.12 mac host 0cc4.7a6e.1689
  permit ip host 10.40.30.20 mac host 3c52.8235.ea4d
  permit ip host 10.40.30.25 mac host 00d0.c97c.c326
  permit ip host 10.40.30.30 mac host 0011.3201.7e77
  permit ip host 10.40.30.40 mac host a036.9fc7.7637
  permit ip host 10.40.40.245 mac host 0004.a337.d108
  permit ip host 10.40.40.250 mac host 5838.7956.9be4
  permit ip host 10.40.99.10 mac host 8cec.4bd0.7d70
  permit ip host 10.40.99.20 mac host 7845.587f.a327
end
! In that list: ATA1, break room phone, label printer, PBX shared (two), PBX1, PBX2, MSGDESK, PAGEGW, NAS1,
! LOG1, time clock, copier, JUMP1, AP-1.  The break room phone is fixed at .241 although the register
! says DHCP, and the time clock is not in the register at all.

! ---- 2.5  Rehearsal on a dead jack.  Gi1/0/31, Office 7, has nothing in it. --------------------------
! This proves the switch takes every line Sunday will use.  Any "% Invalid input" here: stop and post it in the channel.
configure terminal
 interface GigabitEthernet1/0/31
  switchport protected
  switchport port-security maximum 3
  switchport port-security violation restrict
  switchport port-security aging time 5
  switchport port-security aging type inactivity
  switchport port-security
  ip arp inspection limit rate 100
  ip access-group W10-SEAT-IN in
  ipv6 traffic-filter NO-IPV6 in
end
show running-config interface GigabitEthernet1/0/31
configure terminal
 default interface GigabitEthernet1/0/31
 interface GigabitEthernet1/0/31
  description Office 7, not in use
  switchport access vlan 40
  switchport mode access
  switchport voice vlan 10
  spanning-tree portfast
end
write memory


! =====================================================================================================
! PART 3   SUNDAY 26 APRIL, plan step 6
! =====================================================================================================

! ---- 3.0  Before block A: saved copy, and is the address table full? ----------------------------------
copy running-config flash:before-sunday.cfg
show ip dhcp snooping binding
show interfaces status err-disabled
! GO for block D needs: VLAN 10, 26 phones (ports 1 to 20 and 25 to 30).  VLAN 20, every agent PC in use.
! VLAN 40 and Wi-Fi, whatever is switched on.  ATA1 and the break room phone are fixed and will not show.
! Phone missing: unplug its network cable, count to five, plug it in.  It shows up in about two minutes.

! ---- Block A   Jacks (Exhibit C 5.2, and PC-to-PC isolation for 4.2) -----------------------------------
! Maximum 3 is one phone and one PC: the phone's address is also learned on the PC side (seen on ports
! 4, 9, 16, 18 and 27).  Training room is five laptops.  An extra device is ignored and logged, and the
! jack stays up.  Positions 21 and 22 stay open for storm seats.  AP-1 is a trunk and carries many devices.
configure terminal revert timer 10
 interface range GigabitEthernet1/0/1 - 23
  switchport protected
 interface range GigabitEthernet1/0/1 - 22, GigabitEthernet1/0/25 - 30
  switchport port-security maximum 3
 interface GigabitEthernet1/0/23
  switchport port-security maximum 5
 interface range GigabitEthernet1/0/24, GigabitEthernet1/0/32 - 45, GigabitEthernet1/0/47
  switchport port-security maximum 1
 interface range GigabitEthernet1/0/1 - 30, GigabitEthernet1/0/32 - 45, GigabitEthernet1/0/47
  switchport port-security violation restrict
  switchport port-security aging time 5
  switchport port-security aging type inactivity
  switchport port-security
 interface range GigabitEthernet1/0/31, GigabitEthernet1/1/1 - 4
  shutdown
end
show port-security
! Want: every port "Restrict", SecurityViolation 0.  One floor call and one page still work.
configure confirm

! ---- Block B   PAGEGW cut off from everything it does not need (Exhibit C 4.2) -------------------------
configure terminal revert timer 10
 interface range GigabitEthernet1/0/37 - 39, GigabitEthernet1/0/41 - 42
  ip access-group SERVER-IN in
  ipv6 traffic-filter NO-IPV6 in
 interface GigabitEthernet1/0/40
  ip access-group PAGEGW-IN in
  ipv6 traffic-filter NO-IPV6 in
end
show ip access-lists PAGEGW-IN
! Want: a test page from CallScribe reaches the test pager.  Remote desktop from JUMP1 to PAGEGW opens.
configure confirm

! ---- Block C   Windows 10 seats, positions 14 to 22 (Exhibit C 4.2) ------------------------------------
! When a seat gets Windows 11, take it off that port:
!   no ip access-group W10-SEAT-IN in        and        no ipv6 traffic-filter NO-IPV6 in
configure terminal revert timer 10
 interface range GigabitEthernet1/0/14 - 22
  ip access-group W10-SEAT-IN in
  ipv6 traffic-filter NO-IPV6 in
end
show running-config interface GigabitEthernet1/0/14
! Want: at position 14, CallScribe opens, screen pop arrives, a label prints, the phone makes a call,
! and an outside web page does NOT open.
configure confirm

! ---- Block D   ARP inspection (Exhibit C 5.1).  Only if 3.0 was GO. -----------------------------------
! The trusted port goes first.  One segment at a time, agents and phones last.  Building and guest are
! left out: they carry no phones, workstations or servers.
configure terminal revert timer 10
 interface GigabitEthernet1/0/48
  ip arp inspection trust
 interface range GigabitEthernet1/0/1 - 30, GigabitEthernet1/0/32 - 47
  ip arp inspection limit rate 100
 exit
 errdisable recovery cause arp-inspection
 errdisable recovery interval 30
 ip arp inspection filter FIXED-HOSTS vlan 10,20,30,40,99
 ip arp inspection vlan 99
 ip arp inspection vlan 40
 ip arp inspection vlan 30
 ip arp inspection vlan 20
 ip arp inspection vlan 10
end
show ip arp inspection vlan 10,20,30,40,99
show ip arp inspection statistics
show logging | include SW_DAI
! Want: all five Enabled and Active.  "Dropped" not climbing.  A SW_DAI line naming 0.0.0.0 is only a PC
! checking its own address and is harmless.  A SW_DAI line with a real address is one of ours: find the
! jack, replug it.  If more than two devices are stuck, let the timer put the block back.
configure confirm

! ---- Block E   Management (Exhibit C 3.1, 3.3) --------------------------------------------------------
! Only if LOG1's 02:15 backup came in by SSH.  Be signed in as zcox, not admin.
! "no username admin" asks [confirm].  The empty line after it answers Enter.
configure terminal revert timer 10
 no snmp-server community lpx-read
 no snmp-server community lpx-write
 no ip http server
 ip http access-class ipv4 JUMP1-ONLY
 line vty 0 4
  no password
 line vty 0 15
  login local
  transport input ssh
  access-class ADMIN-HOSTS in
 exit
 no username admin

end
show running-config | include ^username|^snmp|^ip http|transport input|access-class
! Want: a NEW window from JUMP1, ssh zcox@10.40.99.2, gets in.  Telnet is refused.  LOG1 still graphs the
! switch.  Try all three before the next line.
configure confirm

! ---- Block F   Keep it --------------------------------------------------------------------------------
write memory
copy running-config flash:after-sunday.cfg
show archive config differences flash:before-sunday.cfg flash:after-sunday.cfg
```
