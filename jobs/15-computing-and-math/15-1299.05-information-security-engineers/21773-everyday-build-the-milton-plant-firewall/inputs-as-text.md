# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AIS\_network\_needs\_2026-11-09.eml

[Open the file](inputs/AIS_network_needs_2026-11-09.eml) · email, 2 KB

```
From: Guadalupe Drummond <gdrummond@aisinserting.com>
To: Maxine Rios <mrios@whitedeerstatement.com>
Cc: Henry Freeman <hfreeman@whitedeerstatement.com>
Date: Mon, 09 Nov 2026 10:26:00 -0500
Subject: Milton inserters - network needs for install and support (order 40771)

Maxine,

Here is what the three Milton machines need from your network. It is the same setup as your four in Mifflinburg.

Remote support
- Each inserter controller opens its own connection out to us. We never connect in, so no port has to be opened from the internet.
- connect1.aisinserting.com and connect2.aisinserting.com, TCP 443. Please allow both. The controller switches between them and the addresses behind the names can change.
- The connection checks our certificate. If a firewall decrypts and re-signs it, the link drops. Looking at the certificate without decrypting is fine, and that is how Mifflinburg runs today.
- Controllers look up those names in your DNS.

Controller addresses: 10.30.30.31, .32 and .33, as Henry gave us. We set them static at the factory.

Commissioning
- I'll be on site with one technician Monday, December 7 through Friday, December 18.
- We bring one laptop and will set it to 10.30.30.50. During those two weeks it needs normal web access (80 and 443) for manuals, parts lookup and software downloads. After that it goes home with us.

The machines ship November 30. Call me if anything moves.

Guadalupe Drummond
Project Engineer, Allegheny Inserting Systems
412-555-0176
```

## ITS-014\_Firewall\_Build\_Standard\_r3.docx

[Open the file](inputs/ITS-014_Firewall_Build_Standard_r3.docx) · Word document, 40 KB

White Deer Statement & Mail, Inc.

**Firewall Build Standard**

ITS-014, revision 3. Effective September 14, 2026. Owner: Silvia Olson, Director of IT and Security.

#### 1. Scope

Every company firewall, and every change to one. It applies to new builds from the effective date. The DR tunnel was built under revision 2 and moves to section 6 in Q1 2027 under CHG-2611.

#### 2. Names

| **Object**             | **Pattern**                                                       | **Example**       |
|------------------------|-------------------------------------------------------------------|-------------------|
| Single host            | HOST-\<hostname\>                                                 | HOST-wds-mes01    |
| Network                | NET-\<site\>-\<VLAN\>, or NET-\<site\>-SUPER for the site summary | NET-MFB-PROD      |
| VPN peer address       | HOST-PEER-\<site\>                                                | HOST-PEER-DR      |
| Internet name          | FQDN-\<what\>                                                     | FQDN-METER-REFILL |
| Group                  | GRP-\<what\>                                                      | GRP-DCS           |
| Service, service group | SVC-\<name-port\>, SG-\<what\>                                    | SVC-IPDS-5001     |
| Tunnel                 | VPN-\<far site\>                                                  | VPN-DR            |
| Policy                 | \<source\>-\<destination\>-\<purpose\>, 35 characters at most     | PROD-SERVERS-MES  |

An object that exists on two firewalls has the same name on both. VLAN interfaces carry the plain VLAN name.

#### 3. Base settings

- Hostname per the site plan. Time zone US/Eastern.

- Time from wds-dc01 and wds-dc02. The firewall's own DNS is FortiGuard over TLS, so it still resolves names when a tunnel is down.

- Admin web page on TCP 10443, TLS 1.2 or later. Idle timeout 10 minutes. Three bad logins lock the account for 15 minutes. Login banner on.

- Strong crypto on. USB auto-install of config and image off. Local passwords 16 characters or longer.

#### 4. Admin access

- HTTPS, SSH, SNMP and ping on the MGMT interface only. Other internal interfaces answer ping and nothing else. WAN interfaces have no admin access of any kind.

- Admin accounts accept logins from 10.20.99.0/24 and, at a branch, from that branch's own MGMT network.

- Daily logins go through wds-nps01 (RADIUS, MS-CHAPv2, MFA) with the wildcard account fwadmins. The built-in admin account is break-glass.

- SNMP is version 3 only: user wds-mon, SHA-256 and AES-256, polled from wds-mon01.

#### 5. Interfaces

- Unused ports are shut down.

- The factory LAN policy, DHCP scopes and 192.168.1.99 address are removed.

#### 6. Site-to-site tunnels

| **Setting**    | **Value**                                                                                                      |
|----------------|----------------------------------------------------------------------------------------------------------------|
| Type           | IPsec, route-based, IKEv2, static peer addresses                                                               |
| Authentication | Pre-shared key from the vault, 32 characters or longer, one per tunnel                                         |
| Phase 1        | AES-256-GCM, PRF SHA-384, DH group 20, lifetime 28,800 seconds                                                 |
| Phase 2        | AES-256-GCM, PFS with DH group 20, lifetime 3,600 seconds                                                      |
| Keepalive      | Dead peer detection on idle. Phase 2 comes up by itself, without waiting for traffic                           |
| Selectors      | One pair: site summary to site summary. Never 0.0.0.0/0                                                        |
| Routing        | Static route to the far summary through the tunnel, plus a blackhole route to the same summary at distance 254 |

#### 7. Policies

- Build what the approved flow list says. Put the flow number in the policy comment.

- Traffic between sites is filtered at both ends.

- One policy may carry several flows when the result lets through nothing the list does not.

- Source, destination and service are always named. "all" is allowed only as the destination of web or guest traffic to the internet.

- NAT on traffic to the internet only.

- Temporary access is tied to a one-time schedule with an end date.

- The last policy is DENY-ALL-LOG: any to any, deny, logged.

- Policy numbers at Mifflinburg: 1-199 local, 200-299 DR, 300-399 Milton, 999 the final deny.

#### 8. Inspection

| **Traffic**                                          | **Profiles**                                                          |
|------------------------------------------------------|-----------------------------------------------------------------------|
| People browsing: office PCs, visiting vendor laptops | WDS-AV, WDS-WF-OFFICE, WDS-IPS-EGRESS, WDS-APP-STD, WDS-CERT-INSPECT  |
| Guest Wi-Fi                                          | WDS-WF-GUEST, WDS-DNSF, WDS-IPS-EGRESS, WDS-APP-STD, WDS-CERT-INSPECT |
| A device to a named internet host                    | WDS-IPS-EGRESS, WDS-CERT-INSPECT                                      |
| Between VLANs and between sites                      | WDS-IPS-SITE                                                          |

The profiles are identical on every firewall. Copy them from wds-mfb-fw01.

#### 9. What the outside can reach

On the WAN interface the firewall itself answers IKE and ESP from the addresses in GRP-VPN-PEERS and drops everything else. This is done with local-in policies, as on wds-mfb-fw01.

#### 10. Phones

Where phones sit behind the firewall, take the SIP helper out (session-helper 13) and set the default VoIP ALG mode to kernel-helper-based. Set it before the phones come up.

#### 11. Logging

- All sessions are logged on every policy, including the final deny.

- Syslog goes to wds-siem01, UDP 514, facility local6, severity information.

- At a branch, anything the firewall itself sends to Mifflinburg (syslog, RADIUS, time, SNMP) uses the MGMT address as its source.

#### 12. Secrets

No password, key or shared secret is ever written in a config file, ticket or email. Write \<\<VAULT:ENTRY-NAME\>\> where the value goes. The person loading the file swaps in the value from the vault on their own laptop and deletes that copy afterward.

#### 13. Change files

- Plain-text CLI, one file per firewall, in an order that loads top to bottom without errors.

- Files for a live firewall hold only what the change adds or alters.

- Back up the running config before and after. Every change has a written way back.

#### Revisions

| **Rev** | **Date**  | **Change**                                                             | **By**     |
|---------|-----------|------------------------------------------------------------------------|------------|
| 1       | 3/2/2021  | First issue                                                            | S. Olson   |
| 2       | 5/16/2022 | DR tunnel, NPS logins                                                  | H. Freeman |
| 3       | 9/14/2026 | New tunnel crypto, branch rules, vault placeholders, local-in policies | S. Olson   |

## Milton\_flow\_list\_final.xlsx

[Open the file](inputs/Milton_flow_list_final.xlsx) · Excel workbook, 9 KB

**Sheet: Flows**

| Milton flow list - final 11/16/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Decisions by Silvia Olson. MIL = Milton, MFB = Mifflinburg. Return traffic is implied. |   |   |   |   |   |   |   |   |   |   |   |
| Flow | Asked by | Asked | From site | Source | To site | Destination | Ports | Purpose | Decision | Decided | Notes |
| F-01 | H. Freeman | 2026-10-19 | MIL | OFFICE, PROD, SERVERS (whole VLANs) | MFB | wds-dc01, wds-dc02 | AD client set: DNS, NTP, Kerberos, LDAP/S, SMB, RPC | Logon, DNS, time | Approved | 2026-11-02 | Same as SG-AD-CLIENT at Mifflinburg |
| F-02 | M. Rios | 2026-10-20 | MIL | OFFICE | MFB | wds-file01 | TCP 445 | Shared drives | Approved | 2026-11-02 |   |
| F-03 | M. Rios | 2026-10-20 | MIL | OFFICE | MFB | wds-mes01 | TCP 443 | Job tracking screens | Approved | 2026-11-02 |   |
| F-04 | M. Rios | 2026-10-20 | MIL | PROD | MFB | wds-mes01 | TCP 443, 8443 | Operator screens (443), piece scans from inserters (8443) | Approved | 2026-11-02 |   |
| F-05 | H. Freeman | 2026-10-19 | MFB | wds-compose01 | MIL | mil-spool01 | TCP 22 (SFTP) | Pushes print-ready AFP and insert run files. Live client data | Approved | 2026-11-02 |   |
| F-06 | H. Freeman | 2026-10-19 | MIL | mil-spool01 | MIL | mil-prn01, mil-prn02 | TCP 5001 (IPDS), UDP 161 | Print and press status | Approved | 2026-11-02 |   |
| F-07 | H. Freeman | 2026-10-19 | MIL | mil-ins01, 02, 03 | MIL | mil-spool01 | TCP 445 | Inserters pick up run files | Approved | 2026-11-02 |   |
| F-08 | M. Rios | 2026-10-22 | MIL | mil-ins01, 02, 03 | Internet | connect1.aisinserting.com, connect2.aisinserting.com | TCP 443 | AIS remote support, outbound only | Approved | 2026-11-02 | Details in AIS email 11/9 |
| F-09 | M. Rios | 2026-10-22 | MIL | mil-meter01 | Internet | refill.tricountymeter.com | TCP 443 | Postage refill | Approved | 2026-11-02 |   |
| F-10 | M. Rios | 2026-10-22 | MIL | PROD operator stations | Internet | Any | TCP 80, 443 | Web browsing at the machines | Declined | 2026-11-02 | No browsing on the production floor. Use the break room PCs on OFFICE. SO |
| F-11 | M. Rios | 2026-10-22 | MIL | OFFICE | Internet | Any | TCP 80, 443 | Web for office staff | Approved | 2026-11-02 |   |
| F-12 | H. Freeman | 2026-10-26 | MIL | mil-spool01, PROD operator stations (DHCP range) | Internet | ingest-us.sentrypointedr.com | TCP 443 | EDR agent check-in | Approved | 2026-11-02 | Office PCs are covered by F-11 |
| F-13 | H. Freeman | 2026-10-26 | MIL | VOICE | MFB | wds-pbx01 | TCP/UDP 5060-5061, UDP 10000-20000, TCP 443 | Phones register, audio, provisioning | Approved | 2026-11-02 | All audio is anchored on the PBX, no phone-to-phone |
| F-14 | H. Freeman | 2026-10-26 | MFB | wds-pbx01 | MIL | VOICE | TCP/UDP 5060-5061, UDP 10000-20000 | Inbound calls to phones | Approved | 2026-11-02 |   |
| F-15 | H. Freeman | 2026-10-26 | MIL | VOICE | MFB | wds-dc01, wds-dc02 | UDP 123 | Phone clocks | Approved | 2026-11-02 |   |
| F-16 | T. Mason | 2026-10-27 | MFB | wds-nvr01 | MIL | mil-cam01 to mil-cam08 | TCP 554, 443 | Recorder pulls video | Approved | 2026-11-02 |   |
| F-17 | T. Mason | 2026-10-27 | MIL | mil-door01 | MFB | wds-door01 | TCP 3001 | Badge panel to badge server | Approved | 2026-11-02 |   |
| F-18 | M. Rios | 2026-11-03 | MIL | mil-off-mrios, mil-off-shift | MFB | wds-nvr01 | TCP 443 | View Milton cameras | Approved | 2026-11-06 | These two PCs only. SO |
| F-19 | M. Rios | 2026-10-22 | MIL | GUEST | Internet | Any | TCP 80, 443, DNS | Guest Wi-Fi | Approved | 2026-11-02 |   |
| F-20 | H. Freeman | 2026-10-26 | MFB | MGMT | MIL | MGMT | TCP 22, 443, 10443, ping | Admin of firewall, switches, APs, UPS | Approved | 2026-11-02 |   |
| F-21 | H. Freeman | 2026-10-26 | MFB | wds-mon01 | MIL | MGMT | UDP 161, ping | Monitoring | Approved | 2026-11-02 |   |
| F-22 | H. Freeman | 2026-10-26 | MIL | MGMT (firewall, switches, APs, UPS) | MFB | wds-siem01 | UDP 514 | Syslog | Approved | 2026-11-02 |   |
| F-23 | H. Freeman | 2026-10-26 | MIL | MGMT (firewall, switches, APs, UPS) | MFB | wds-dc01, wds-dc02 | UDP 123, DNS | Time and names | Approved | 2026-11-02 |   |
| F-24 | S. Soto | 2026-10-28 | MIL | mil-ap01 to mil-ap04 | MFB | wds-wlc01 | UDP 5246-5247 | APs to controller | Approved | 2026-11-02 |   |
| F-25 | H. Freeman | 2026-10-26 | MIL | wds-mil-fw01 (10.30.99.1) | MFB | wds-nps01 | UDP 1812-1813 | Admin logins | Approved | 2026-11-02 |   |
| F-26 | H. Freeman | 2026-10-26 | MFB | wds-backup01 | MIL | mil-spool01 | TCP 445, 2500-3300, 6160, 6162 | Nightly backup | Approved | 2026-11-02 |   |
| F-27 | H. Freeman | 2026-10-26 | MIL | OFFICE, PROD, SERVERS (whole VLANs) | MFB | wds-patch01 | TCP 8531 | Windows updates | Approved | 2026-11-02 |   |
| F-28 | H. Freeman | 2026-10-26 | MFB | MGMT | MIL | OFFICE, PROD, SERVERS (whole VLANs) | TCP 3389, 5986 | Desktop and server support | Approved | 2026-11-02 |   |
| F-29 | M. Rios | 2026-11-10 | MIL | ais-laptop | Internet | Any | TCP 80, 443 | AIS commissioning | Approved | 2026-11-12 | 12/7/2026 through end of day 12/18/2026 only. SO |
| F-30 | M. Rios | 2026-10-22 | Internet | AIS support | MIL | mil-ins01, 02, 03 | TCP 3389 | AIS remote desktop inbound | Declined | 2026-11-02 | Nothing inbound. F-08 does the job. SO |
| F-31 | M. Rios | 2026-10-27 | MIL | OFFICE | MIL | mil-prn01, mil-prn02 | TCP 9100 | Office test prints to the presses | Withdrawn | 2026-11-10 | Office copier is coming instead. MR |
| F-32 | L. Contreras | 2026-11-04 | MFB | OFFICE | MIL | mil-spool01 | TCP 443 | Job status page for client services | Approved | 2026-11-06 |   |

## Milton\_network\_plan.xlsx

[Open the file](inputs/Milton_network_plan.xlsx) · Excel workbook, 12 KB

**Sheet: Site**

| Milton site - network plan |   |
|---|---|
| Item | Value |
| Site | Milton insert and mail plant, 210 Industrial Park Road, Milton, PA 17847 |
| Site code | MIL  (Mifflinburg = MFB, State College DR rack = DR) |
| Firewall | wds-mil-fw01, FortiGate 80F, S/N FGT80FTK26014417, FortiOS 7.4.8, UTP bundle registered 11/10/2026 |
| Internet | Ridge &amp; Valley Fiber, static address. See their service confirmation RVF-118204 |
| Site summary | 10.30.0.0/16. Guest Wi-Fi sits outside it and never crosses the tunnel |
| Other end of the tunnel | wds-mfb-fw01, wan1, 198.51.100.18. Summary 10.20.0.0/16 |
| Milton to DR rack | No direct traffic and no tunnel |
| Internet breakout | Local at Milton. Nothing goes out through Mifflinburg |
| DNS for staff and plant devices | wds-dc01 10.20.10.11, wds-dc02 10.20.10.12 |
| AD domain | corp.whitedeerstatement.com |
| DHCP | The Milton firewall hands out leases, so the floor keeps its addresses if the tunnel drops |
| SNMP contact / location | it@whitedeerstatement.com / Milton IDF, rack 1 |
| Key dates | Circuit up Mon 11/23. Firewall in Tue 12/1, 6-9 PM. AIS commissioning 12/7-12/18. First live job Mon 1/4/2027 |
| Plan by | Henry Freeman, 11/13/2026 |

**Sheet: VLANs**

| Milton VLANs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All VLANs are tagged on the trunk. No native VLAN. |   |   |   |   |   |   |   |   |
| VLAN | Interface name | Subnet | Firewall address | DHCP range | Lease | DNS handed out | Other DHCP settings | Notes |
| 10 | SERVERS | 10.30.10.0/24 | 10.30.10.1 | none |   |   |   | One server: print spool |
| 20 | OFFICE | 10.30.20.0/24 | 10.30.20.1 | 10.30.20.50 - 10.30.20.200 | 8 days | wds-dc01, wds-dc02 | Domain corp.whitedeerstatement.com. Two reservations, see Hosts | 12 PCs, staff Wi-Fi |
| 30 | PROD | 10.30.30.0/24 | 10.30.30.1 | 10.30.30.101 - 10.30.30.130 | 8 days | wds-dc01, wds-dc02 | Domain corp.whitedeerstatement.com | Range is for operator stations. Presses, inserters, meter are static |
| 40 | VOICE | 10.30.40.0/24 | 10.30.40.1 | 10.30.40.50 - 10.30.40.150 | 1 day | none | Option 66 = https://10.20.40.10/prov   NTP = 10.20.10.11, 10.20.10.12 | 14 desk and floor phones |
| 50 | FACILITY | 10.30.50.0/24 | 10.30.50.1 | none |   |   |   | Cameras and door panel, all static |
| 60 | GUEST | 192.168.61.0/24 | 192.168.61.1 | 192.168.61.50 - 192.168.61.250 | 4 hours | 9.9.9.9, 149.112.112.112 |   | Guest Wi-Fi. Internet only |
| 99 | MGMT | 10.30.99.0/24 | 10.30.99.1 | none |   |   |   | Switches, APs, UPS, firewall admin |

**Sheet: Hosts**

| Milton hosts |   |   |   |   |   |
|---|---|---|---|---|---|
| Mifflinburg hosts are already objects on wds-mfb-fw01. |   |   |   |   |   |
| Host | VLAN | Address | Type | MAC | Notes |
| mil-spool01 | 10 | 10.30.10.11 | static |   | Print spool. Windows Server 2022, data volume BitLocker |
| mil-off-mrios | 20 | 10.30.20.51 | DHCP reservation | 6C:2B:59:A1:4E:07 | Site manager PC, camera viewing |
| mil-off-shift | 20 | 10.30.20.52 | DHCP reservation | 6C:2B:59:A1:4E:3B | Shift desk PC, camera viewing |
| mil-prn01 | 30 | 10.30.30.21 | static |   | Cut-sheet press |
| mil-prn02 | 30 | 10.30.30.22 | static |   | Cut-sheet press |
| mil-ins01 | 30 | 10.30.30.31 | static |   | AIS inserter controller |
| mil-ins02 | 30 | 10.30.30.32 | static |   | AIS inserter controller |
| mil-ins03 | 30 | 10.30.30.33 | static |   | AIS inserter controller, flats line |
| mil-meter01 | 30 | 10.30.30.41 | static |   | Postage meter, inline on ins01 |
| ais-laptop | 30 | 10.30.30.50 | static |   | AIS commissioning laptop. Leaves with them 12/18 |
| mil-cam01 | 50 | 10.30.50.31 | static |   | Dock door |
| mil-cam02 | 50 | 10.30.50.32 | static |   | Dock interior |
| mil-cam03 | 50 | 10.30.50.33 | static |   | Main entrance |
| mil-cam04 | 50 | 10.30.50.34 | static |   | Press room |
| mil-cam05 | 50 | 10.30.50.35 | static |   | Inserter line east |
| mil-cam06 | 50 | 10.30.50.36 | static |   | Inserter line west |
| mil-cam07 | 50 | 10.30.50.37 | static |   | Tray staging |
| mil-cam08 | 50 | 10.30.50.38 | static |   | Waste/shred cage |
| mil-door01 | 50 | 10.30.50.21 | static |   | Badge panel, 4 doors |
| wds-mil-fw01 | 99 | 10.30.99.1 | static |   | Firewall. NPS client entry for this address added 11/12 HF |
| mil-sw01 | 99 | 10.30.99.2 | static |   | Core/access switch, IDF rack 1 |
| mil-sw02 | 99 | 10.30.99.3 | static |   | Plant floor switch |
| mil-ap01 | 99 | 10.30.99.11 | static |   | AP office |
| mil-ap02 | 99 | 10.30.99.12 | static |   | AP press room |
| mil-ap03 | 99 | 10.30.99.13 | static |   | AP inserter line |
| mil-ap04 | 99 | 10.30.99.14 | static |   | AP dock |
| mil-ups01 | 99 | 10.30.99.20 | static |   | UPS card |

**Sheet: Firewall ports**

| wds-mil-fw01 port use |   |   |   |
|---|---|---|---|
| Port | Use | Connects to | Notes |
| wan1 | Internet | Ridge &amp; Valley Fiber ONT, port 1 | Copper, auto |
| wan2 | Not used |   | LTE backup maybe 2027, not budgeted |
| internal1 | Trunk, VLANs 10 20 30 40 50 60 99 | mil-sw01 port 48 | Runs by itself, outside the factory 'internal' switch |
| internal2 - internal6 | Not used |   |   |
| a, b | Not used |   | We don't run FortiLink |
| Console | Build and break-glass | Sean's laptop | RJ45 cable is in the rack kit |

**Sheet: mil-sw01**

| mil-sw01 ports (switch is built and tested, SS 11/12) |   |   |
|---|---|---|
| Ports | VLAN | Use |
| 1-12 | 20 | Office PCs and wall jacks |
| 13-20 | 40 | Phones, office side |
| 21-24 | 50 | Cameras 01-03, door panel |
| 25 | 10 | mil-spool01 |
| 26-30 |   | Spare, shut |
| 31-34 | 99 untagged, 20 60 tagged | APs 01-04 (SSIDs bridge at the AP) |
| 35-44 |   | Spare, shut |
| 45 | 99 | mil-ups01 |
| 46 | All tagged | Uplink to mil-sw02 |
| 47 | 99 | Admin laptop port in the rack |
| 48 | All tagged | wds-mil-fw01 internal1 |

**Sheet: Vault**

| Vault entries made for Milton |   |   |
|---|---|---|
| Values are in the password vault, folder Network / Milton. Henry and Sean both have access. |   |   |
| Entry | What it is | Where used |
| VPN-PSK-MFB-MIL | Tunnel pre-shared key, 48 characters | Both firewalls, same value |
| FW-ADMIN-MIL | Built-in admin password | wds-mil-fw01 |
| RAD-NPS-MIL | RADIUS shared secret with wds-nps01 | wds-mil-fw01 |
| SNMPV3-WDSMON-AUTH | SNMPv3 user wds-mon, auth password (SHA-256) | All firewalls |
| SNMPV3-WDSMON-PRIV | SNMPv3 user wds-mon, privacy password (AES-256) | All firewalls |

## RVF-118204\_service\_confirmation.pdf

[Open the file](inputs/RVF-118204_service_confirmation.pdf) · PDF, 3 KB

```
Ridge & Valley Fiber, Inc.   62 Canal Street, Northumberland, PA 17857   Support 570-555-0142, 24 hours
Page 1
Ridge & Valley Fiber
Service confirmation
November 12, 2026
White Deer Statement & Mail, Inc.
Attn: Silvia Olson
1150 Chestnut Street, Mifflinburg, PA 17844
Your business fiber service at Milton is built and scheduled. Please check the details below and keep
this page with your network records.
Order
Order / circuit ID
RVF-118204 / RVF.MLTN.0417.ETH
Service address
210 Industrial Park Road, Milton, PA 17847, electrical room
Service
Dedicated Internet, 300 Mbps down and up, 36 months
Turn-up
Monday, November 23, 2026, 8 AM to noon
Coordinator
Sven Montgomery, 570-555-0138,
smontgomery@ridgevalleyfiber.com
IP settings for your equipment
Addressing
Static, IPv4
Network
203.0.113.40/30
Your equipment
203.0.113.42
Subnet mask
255.255.255.252
Gateway
203.0.113.41
DNS (optional)
203.0.113.5, 203.0.113.6
IPv6
Not ordered
Handoff
Connector
ONT port 1, RJ45, 1000BASE-T, auto-negotiate
VLAN tag
None
MTU
1500
Filtering
None. UDP 500, UDP 4500 and ESP pass both ways
Ping
The gateway answers ping from your equipment
The technician tests the circuit to the ONT and leaves a signed test sheet in the electrical room. If a
date or address is wrong, call me before Friday, November 20.
Sven Montgomery
Service Delivery
```

## wds-mfb-fw01\_show\_2026-11-16.conf

[Open the file](inputs/wds-mfb-fw01_show_2026-11-16.conf) · CONF file, 33 KB

```
#config-version=FG100F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=hfreeman
#conf_file_ver=2093340671945512
#buildno=2795
#global_vdom=1
config system global
    set admin-https-ssl-versions tlsv1-2 tlsv1-3
    set admin-lockout-duration 900
    set admin-lockout-threshold 3
    set admin-sport 10443
    set admintimeout 10
    set alias "Mifflinburg edge"
    set hostname "wds-mfb-fw01"
    set pre-login-banner enable
    set strong-crypto enable
    set timezone "US/Eastern"
end
config system interface
    edit "wan1"
        set vdom "root"
        set ip 198.51.100.18 255.255.255.248
        set type physical
        set alias "Fiber - primary"
        set lldp-reception disable
        set role wan
        set snmp-index 1
    next
    edit "wan2"
        set vdom "root"
        set status down
        set type physical
        set role wan
        set snmp-index 2
    next
    edit "dmz"
        set vdom "root"
        set status down
        set type physical
        set role dmz
        set snmp-index 3
    next
    edit "port1"
        set vdom "root"
        set type physical
        set snmp-index 7
    next
    edit "port2"
        set vdom "root"
        set type physical
        set snmp-index 8
    next
    edit "LAG-CORE"
        set vdom "root"
        set type aggregate
        set member "port1" "port2"
        set alias "Core switch stack"
        set lldp-transmission enable
        set role lan
        set snmp-index 30
    next
    edit "SERVERS"
        set vdom "root"
        set ip 10.20.10.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 31
        set interface "LAG-CORE"
        set vlanid 10
    next
    edit "OFFICE"
        set vdom "root"
        set ip 10.20.20.1 255.255.254.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 32
        set interface "LAG-CORE"
        set vlanid 20
    next
    edit "PROD"
        set vdom "root"
        set ip 10.20.30.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 33
        set interface "LAG-CORE"
        set vlanid 30
    next
    edit "VOICE"
        set vdom "root"
        set ip 10.20.40.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 34
        set interface "LAG-CORE"
        set vlanid 40
    next
    edit "FACILITY"
        set vdom "root"
        set ip 10.20.50.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 35
        set interface "LAG-CORE"
        set vlanid 50
    next
    edit "GUEST"
        set vdom "root"
        set ip 192.168.60.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 36
        set interface "LAG-CORE"
        set vlanid 60
    next
    edit "DMZ70"
        set vdom "root"
        set ip 10.20.70.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 37
        set interface "LAG-CORE"
        set vlanid 70
    next
    edit "MGMT"
        set vdom "root"
        set ip 10.20.99.1 255.255.255.0
        set allowaccess ping https ssh snmp
        set device-identification enable
        set role lan
        set snmp-index 38
        set interface "LAG-CORE"
        set vlanid 99
    next
    edit "VPN-DR"
        set vdom "root"
        set type tunnel
        set alias "State College DR rack"
        set snmp-index 40
        set interface "wan1"
    next
end
config system admin
    edit "admin"
        set trusthost1 10.20.99.0 255.255.255.0
        set accprofile "super_admin"
        set vdom "root"
        set comments "Break-glass only. Vault: FW-ADMIN-MFB"
        set password ENC <removed>
    next
    edit "fwadmins"
        set remote-auth enable
        set trusthost1 10.20.99.0 255.255.255.0
        set accprofile "super_admin"
        set vdom "root"
        set wildcard enable
        set remote-group "GRP-FW-ADMINS"
        set comments "Named logins via NPS (MFA)"
    next
end
config system password-policy
    set status enable
    set minimum-length 16
end
config system settings
    set default-voip-alg-mode kernel-helper-based
    set sip-expectation disable
    set sip-nat-trace disable
end
config system session-helper
    edit 1
        set name pptp
        set protocol 6
        set port 1723
    next
    edit 2
        set name h323
        set protocol 6
        set port 1720
    next
    edit 3
        set name ras
        set protocol 17
        set port 1719
    next
    edit 4
        set name tns
        set protocol 6
        set port 1521
    next
    edit 5
        set name tftp
        set protocol 17
        set port 69
    next
    edit 6
        set name rtsp
        set protocol 6
        set port 554
    next
    edit 7
        set name rtsp
        set protocol 6
        set port 7070
    next
    edit 8
        set name rtsp
        set protocol 6
        set port 8554
    next
    edit 9
        set name ftp
        set protocol 6
        set port 21
    next
    edit 10
        set name mms
        set protocol 6
        set port 1863
    next
    edit 11
        set name pmap
        set protocol 6
        set port 111
    next
    edit 12
        set name pmap
        set protocol 17
        set port 111
    next
    edit 14
        set name dns-udp
        set protocol 17
        set port 53
    next
    edit 15
        set name rsh
        set protocol 6
        set port 514
    next
    edit 16
        set name rsh
        set protocol 6
        set port 512
    next
    edit 17
        set name dcerpc
        set protocol 6
        set port 135
    next
    edit 18
        set name dcerpc
        set protocol 17
        set port 135
    next
    edit 19
        set name mgcp
        set protocol 17
        set port 2427
    next
    edit 20
        set name mgcp
        set protocol 17
        set port 2727
    next
end
config system dns
    set primary 96.45.45.45
    set secondary 96.45.46.46
    set protocol dot
    set server-hostname "globalsdns.fortinet.net"
end
config system ntp
    set ntpsync enable
    set type custom
    config ntpserver
        edit 1
            set server "10.20.10.11"
        next
        edit 2
            set server "10.20.10.12"
        next
    end
    set source-ip 10.20.99.1
end
config system auto-install
    set auto-install-config disable
    set auto-install-image disable
end
config system snmp sysinfo
    set status enable
    set description "Mifflinburg edge firewall"
    set contact-info "it@whitedeerstatement.com"
    set location "Mifflinburg MDF"
end
config system snmp user
    edit "wds-mon"
        set notify-hosts 10.20.99.30
        set source-ip 10.20.99.1
        set security-level auth-priv
        set auth-proto sha256
        set auth-pwd ENC <removed>
        set priv-proto aes256
        set priv-pwd ENC <removed>
    next
end
config system dhcp server
    edit 1
        set lease-time 14400
        set default-gateway 192.168.60.1
        set netmask 255.255.255.0
        set interface "GUEST"
        config ip-range
            edit 1
                set start-ip 192.168.60.50
                set end-ip 192.168.60.250
            next
        end
        set dns-server1 9.9.9.9
        set dns-server2 149.112.112.112
    next
end
config user radius
    edit "RAD-NPS"
        set server "10.20.10.13"
        set secret ENC <removed>
        set timeout 30
        set auth-type ms_chap_v2
        set source-ip "10.20.99.1"
    next
end
config user group
    edit "GRP-FW-ADMINS"
        set member "RAD-NPS"
    next
end
config firewall address
    edit "NET-MFB-SUPER"
        set comment "Mifflinburg site summary"
        set subnet 10.20.0.0 255.255.0.0
    next
    edit "NET-MFB-SERVERS"
        set subnet 10.20.10.0 255.255.255.0
    next
    edit "NET-MFB-OFFICE"
        set subnet 10.20.20.0 255.255.254.0
    next
    edit "NET-MFB-PROD"
        set subnet 10.20.30.0 255.255.255.0
    next
    edit "NET-MFB-VOICE"
        set subnet 10.20.40.0 255.255.255.0
    next
    edit "NET-MFB-FACILITY"
        set subnet 10.20.50.0 255.255.255.0
    next
    edit "NET-MFB-GUEST"
        set subnet 192.168.60.0 255.255.255.0
    next
    edit "NET-MFB-DMZ"
        set subnet 10.20.70.0 255.255.255.0
    next
    edit "NET-MFB-MGMT"
        set subnet 10.20.99.0 255.255.255.0
    next
    edit "NET-DR-SUPER"
        set comment "State College DR rack"
        set subnet 10.40.0.0 255.255.0.0
    next
    edit "NET-DR-SERVERS"
        set subnet 10.40.10.0 255.255.255.0
    next
    edit "HOST-wds-dc01"
        set subnet 10.20.10.11 255.255.255.255
    next
    edit "HOST-wds-dc02"
        set subnet 10.20.10.12 255.255.255.255
    next
    edit "HOST-wds-nps01"
        set comment "RADIUS + MFA for network gear"
        set subnet 10.20.10.13 255.255.255.255
    next
    edit "HOST-wds-file01"
        set subnet 10.20.10.20 255.255.255.255
    next
    edit "HOST-wds-compose01"
        set comment "Document composition, print-ready AFP"
        set subnet 10.20.10.31 255.255.255.255
    next
    edit "HOST-wds-mes01"
        set comment "Job and piece tracking"
        set subnet 10.20.10.34 255.255.255.255
    next
    edit "HOST-wds-siem01"
        set subnet 10.20.10.45 255.255.255.255
    next
    edit "HOST-wds-patch01"
        set comment "WSUS"
        set subnet 10.20.10.50 255.255.255.255
    next
    edit "HOST-wds-backup01"
        set comment "Veeam"
        set subnet 10.20.10.60 255.255.255.255
    next
    edit "HOST-wds-pbx01"
        set subnet 10.20.40.10 255.255.255.255
    next
    edit "HOST-wds-nvr01"
        set subnet 10.20.50.10 255.255.255.255
    next
    edit "HOST-wds-door01"
        set comment "Badge system server"
        set subnet 10.20.50.12 255.255.255.255
    next
    edit "HOST-wds-sftp01"
        set comment "Client file intake"
        set subnet 10.20.70.10 255.255.255.255
    next
    edit "HOST-wds-wlc01"
        set comment "Wireless controller"
        set subnet 10.20.99.20 255.255.255.255
    next
    edit "HOST-wds-mon01"
        set comment "SNMP/ping monitoring"
        set subnet 10.20.99.30 255.255.255.255
    next
    edit "HOST-wds-prn01"
        set comment "Inkjet web press"
        set subnet 10.20.30.21 255.255.255.255
    next
    edit "HOST-wds-prn02"
        set subnet 10.20.30.22 255.255.255.255
    next
    edit "HOST-wds-prn03"
        set subnet 10.20.30.23 255.255.255.255
    next
    edit "HOST-wds-ins01"
        set comment "AIS inserter"
        set subnet 10.20.30.31 255.255.255.255
    next
    edit "HOST-wds-ins02"
        set comment "AIS inserter"
        set subnet 10.20.30.32 255.255.255.255
    next
    edit "HOST-wds-ins03"
        set comment "AIS inserter"
        set subnet 10.20.30.33 255.255.255.255
    next
    edit "HOST-wds-ins04"
        set comment "AIS inserter"
        set subnet 10.20.30.34 255.255.255.255
    next
    edit "HOST-wds-meter01"
        set comment "Postage meter"
        set subnet 10.20.30.41 255.255.255.255
    next
    edit "HOST-dr-dc03"
        set subnet 10.40.10.11 255.255.255.255
    next
    edit "HOST-dr-repo01"
        set comment "Veeam copy target"
        set subnet 10.40.10.60 255.255.255.255
    next
    edit "HOST-PEER-DR"
        set comment "DR rack firewall, public"
        set subnet 192.0.2.34 255.255.255.255
    next
    edit "HOST-CLI-susqregional"
        set comment "SFTP client - hospital billing"
        set subnet 192.0.2.70 255.255.255.255
    next
    edit "HOST-CLI-nittanygas"
        set comment "SFTP client - gas utility"
        set subnet 192.0.2.118 255.255.255.255
    next
    edit "HOST-CLI-penncentralcu"
        set comment "SFTP client - credit union"
        set subnet 192.0.2.201 255.255.255.255
    next
    edit "HOST-SIPTRUNK"
        set comment "Phone carrier SBC"
        set subnet 192.0.2.12 255.255.255.255
    next
    edit "HOST-OLD-selins-test"
        set comment "Selinsgrove pilot 2023"
        set subnet 10.25.30.8 255.255.255.255
    next
    edit "FQDN-AIS-CONNECT1"
        set type fqdn
        set comment "Inserter vendor remote support"
        set fqdn "connect1.aisinserting.com"
    next
    edit "FQDN-AIS-CONNECT2"
        set type fqdn
        set comment "Inserter vendor remote support"
        set fqdn "connect2.aisinserting.com"
    next
    edit "FQDN-METER-REFILL"
        set type fqdn
        set comment "Postage refill"
        set fqdn "refill.tricountymeter.com"
    next
    edit "FQDN-EDR-INGEST"
        set type fqdn
        set comment "EDR agent"
        set fqdn "ingest-us.sentrypointedr.com"
    next
end
config firewall addrgrp
    edit "GRP-DCS"
        set member "HOST-wds-dc01" "HOST-wds-dc02"
    next
    edit "GRP-AIS-CONNECT"
        set member "FQDN-AIS-CONNECT1" "FQDN-AIS-CONNECT2"
    next
    edit "GRP-MFB-INSERTERS"
        set member "HOST-wds-ins01" "HOST-wds-ins02" "HOST-wds-ins03" "HOST-wds-ins04"
    next
    edit "GRP-MFB-PRINTERS"
        set member "HOST-wds-prn01" "HOST-wds-prn02" "HOST-wds-prn03"
    next
    edit "GRP-SFTP-CLIENTS"
        set member "HOST-CLI-susqregional" "HOST-CLI-nittanygas" "HOST-CLI-penncentralcu"
    next
    edit "GRP-VPN-PEERS"
        set member "HOST-PEER-DR"
    next
end
config firewall service custom
    edit "SVC-KPASSWD-464"
        set tcp-portrange 464
        set udp-portrange 464
    next
    edit "SVC-GC-3268"
        set tcp-portrange 3268-3269
    next
    edit "SVC-LDAPS-636"
        set tcp-portrange 636
    next
    edit "SVC-RPC-DYN"
        set tcp-portrange 49152-65535
    next
    edit "SVC-MES-8443"
        set tcp-portrange 8443
    next
    edit "SVC-IPDS-5001"
        set tcp-portrange 5001
    next
    edit "SVC-WSUS-8531"
        set tcp-portrange 8531
    next
    edit "SVC-VEEAM"
        set tcp-portrange 2500-3300 6160 6162
    next
    edit "SVC-WINRM-5986"
        set tcp-portrange 5986
    next
    edit "SVC-FWGUI-10443"
        set tcp-portrange 10443
    next
    edit "SVC-SIP-5060"
        set tcp-portrange 5060-5061
        set udp-portrange 5060-5061
    next
    edit "SVC-RTP"
        set udp-portrange 10000-20000
    next
    edit "SVC-RTSP-554"
        set tcp-portrange 554
    next
    edit "SVC-BADGE-3001"
        set tcp-portrange 3001
    next
    edit "SVC-CAPWAP"
        set udp-portrange 5246-5247
    next
end
config firewall service group
    edit "SG-AD-CLIENT"
        set member "DNS" "NTP" "KERBEROS" "LDAP" "SMB" "DCE-RPC" "SVC-KPASSWD-464" "SVC-GC-3268" "SVC-LDAPS-636" "SVC-RPC-DYN"
        set comment "Domain member to DC, incl. DNS and NTP"
    next
    edit "SG-ADMIN"
        set member "SSH" "HTTPS" "RDP" "SVC-WINRM-5986" "SVC-FWGUI-10443" "PING"
    next
end
config firewall vip
    edit "VIP-SFTP-IN"
        set extip 198.51.100.19
        set mappedip "10.20.70.10"
        set extintf "wan1"
        set portforward enable
        set extport 22
        set mappedport 22
    next
end
config antivirus profile
    edit "WDS-AV"
        set comment "Standard rev 3"
        config http
            set av-scan block
        end
        config ftp
            set av-scan block
        end
        config imap
            set av-scan block
        end
        config pop3
            set av-scan block
        end
        config smtp
            set av-scan block
        end
    next
end
config webfilter profile
    edit "WDS-WF-OFFICE"
        set comment "Standard rev 3"
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set category 26
                    set action block
                next
                edit 2
                    set category 61
                    set action block
                next
                edit 3
                    set category 86
                    set action block
                next
                edit 4
                    set category 88
                    set action block
                next
                edit 5
                    set category 90
                    set action block
                next
                edit 6
                    set category 91
                    set action block
                next
                edit 7
                    set category 59
                    set action block
                next
                edit 8
                    set category 72
                    set action block
                next
                edit 9
                    set category 83
                    set action block
                next
                edit 10
                    set category 14
                    set action block
                next
                edit 11
                    set category 8
                    set action block
                next
                edit 12
                    set category 11
                    set action block
                next
            end
        end
    next
    edit "WDS-WF-GUEST"
        set comment "Standard rev 3"
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set category 26
                    set action block
                next
                edit 2
                    set category 61
                    set action block
                next
                edit 3
                    set category 86
                    set action block
                next
                edit 4
                    set category 59
                    set action block
                next
                edit 5
                    set category 72
                    set action block
                next
                edit 6
                    set category 83
                    set action block
                next
                edit 7
                    set category 14
                    set action block
                next
                edit 8
                    set category 8
                    set action block
                next
            end
        end
    next
end
config dnsfilter profile
    edit "WDS-DNSF"
        set comment "Standard rev 3"
        config ftgd-dns
            set options error-allow
            config filters
                edit 1
                    set category 26
                    set action block
                next
                edit 2
                    set category 61
                    set action block
                next
                edit 3
                    set category 88
                    set action block
                next
                edit 4
                    set category 90
                    set action block
                next
            end
        end
        set block-botnet enable
    next
end
config ips sensor
    edit "WDS-IPS-EGRESS"
        set comment "Internet-bound traffic"
        set block-malicious-url enable
        set scan-botnet-connections block
        config entries
            edit 1
                set severity medium high critical
                set status enable
                set action block
            next
        end
    next
    edit "WDS-IPS-SITE"
        set comment "Inter-VLAN and site-to-site"
        config entries
            edit 1
                set severity high critical
                set status enable
                set action block
            next
        end
    next
end
config application list
    edit "WDS-APP-STD"
        set comment "Standard rev 3"
        set other-application-log enable
        config entries
            edit 1
                set category 2 6 7
                set action block
            next
        end
    next
end
config firewall ssl-ssh-profile
    edit "WDS-CERT-INSPECT"
        set comment "Certificate inspection, no decryption"
        config https
            set ports 443
            set status certificate-inspection
        end
        config ftps
            set status disable
        end
        config imaps
            set status disable
        end
        config pop3s
            set status disable
        end
        config smtps
            set status disable
        end
        config ssh
            set status disable
        end
    next
end
config vpn ipsec phase1-interface
    edit "VPN-DR"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes256-sha256
        set comments "2022 build. Moves to rev 3 crypto Q1 2027, CHG-2611"
        set dhgrp 14
        set dpd on-idle
        set remote-gw 192.0.2.34
        set psksecret ENC <removed>
    next
end
config vpn ipsec phase2-interface
    edit "VPN-DR"
        set phase1name "VPN-DR"
        set proposal aes256-sha256
        set dhgrp 14
        set auto-negotiate enable
        set keylifeseconds 3600
        set src-subnet 10.20.0.0 255.255.0.0
        set dst-subnet 10.40.0.0 255.255.0.0
    next
end
config firewall policy
    edit 10
        set name "OFFICE-WAN-WEB"
        set srcintf "OFFICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-MFB-OFFICE"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set av-profile "WDS-AV"
        set webfilter-profile "WDS-WF-OFFICE"
        set ips-sensor "WDS-IPS-EGRESS"
        set application-list "WDS-APP-STD"
        set logtraffic all
        set nat enable
    next
    edit 11
        set name "SERVERS-WAN-DNSNTP"
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "GRP-DCS"
        set dstaddr "all"
        set schedule "always"
        set service "DNS" "NTP"
        set utm-status enable
        set dnsfilter-profile "WDS-DNSF"
        set ips-sensor "WDS-IPS-EGRESS"
        set logtraffic all
        set nat enable
    next
    edit 12
        set name "SERVERS-WAN-WSUS"
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-wds-patch01"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set av-profile "WDS-AV"
        set webfilter-profile "WDS-WF-OFFICE"
        set ips-sensor "WDS-IPS-EGRESS"
        set application-list "WDS-APP-STD"
        set logtraffic all
        set nat enable
    next
    edit 13
        set name "SERVERS-WAN-EDR"
        set srcintf "SERVERS" "PROD" "DMZ70"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-MFB-SERVERS" "NET-MFB-PROD" "NET-MFB-DMZ"
        set dstaddr "FQDN-EDR-INGEST"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set ips-sensor "WDS-IPS-EGRESS"
        set logtraffic all
        set nat enable
    next
    edit 14
        set name "PROD-WAN-AISCONNECT"
        set srcintf "PROD"
        set dstintf "wan1"
        set action accept
        set srcaddr "GRP-MFB-INSERTERS"
        set dstaddr "GRP-AIS-CONNECT"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set ips-sensor "WDS-IPS-EGRESS"
        set logtraffic all
        set nat enable
        set comments "AIS contract S-2207, outbound only"
    next
    edit 15
        set name "PROD-WAN-METER"
        set srcintf "PROD"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-wds-meter01"
        set dstaddr "FQDN-METER-REFILL"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set ips-sensor "WDS-IPS-EGRESS"
        set logtraffic all
        set nat enable
    next
    edit 16
        set name "GUEST-WAN-WEB"
        set srcintf "GUEST"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-MFB-GUEST"
        set dstaddr "all"
        set schedule "always"
        set service "DNS" "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set webfilter-profile "WDS-WF-GUEST"
        set dnsfilter-profile "WDS-DNSF"
        set ips-sensor "WDS-IPS-EGRESS"
        set application-list "WDS-APP-STD"
        set logtraffic all
        set nat enable
    next
    edit 17
        set name "VOICE-WAN-TRUNK"
        set srcintf "VOICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-wds-pbx01"
        set dstaddr "HOST-SIPTRUNK"
        set schedule "always"
        set service "SVC-SIP-5060" "SVC-RTP"
        set logtraffic all
        set nat enable
    next
    edit 20
        set name "WAN-DMZ-SFTP"
        set srcintf "wan1"
        set dstintf "DMZ70"
        set action accept
        set srcaddr "GRP-SFTP-CLIENTS"
        set dstaddr "VIP-SFTP-IN"
        set schedule "always"
        set service "SSH"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "Client file intake. New client = add to group"
    next
    edit 21
        set name "SERVERS-DMZ-SFTP"
        set srcintf "SERVERS"
        set dstintf "DMZ70"
        set action accept
        set srcaddr "HOST-wds-compose01"
        set dstaddr "HOST-wds-sftp01"
        set schedule "always"
        set service "SSH"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 30
        set name "OFFICE-SERVERS-AD"
        set srcintf "OFFICE" "PROD" "DMZ70"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-OFFICE" "NET-MFB-PROD" "NET-MFB-DMZ"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "SG-AD-CLIENT"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 31
        set name "OFFICE-SERVERS-FILE"
        set srcintf "OFFICE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-OFFICE"
        set dstaddr "HOST-wds-file01"
        set schedule "always"
        set service "SMB"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 32
        set name "OFFICE-SERVERS-MES"
        set srcintf "OFFICE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-OFFICE"
        set dstaddr "HOST-wds-mes01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 33
        set name "PROD-SERVERS-MES"
        set srcintf "PROD"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-PROD"
        set dstaddr "HOST-wds-mes01"
        set schedule "always"
        set service "HTTPS" "SVC-MES-8443"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 34
        set name "PROD-SERVERS-MRDF"
        set srcintf "PROD"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "GRP-MFB-INSERTERS"
        set dstaddr "HOST-wds-file01"
        set schedule "always"
        set service "SMB"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "Inserter run files"
    next
    edit 35
        set name "SERVERS-PROD-IPDS"
        set srcintf "SERVERS"
        set dstintf "PROD"
        set action accept
        set srcaddr "HOST-wds-compose01"
        set dstaddr "GRP-MFB-PRINTERS"
        set schedule "always"
        set service "SVC-IPDS-5001" "SNMP"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 36
        set name "OFFICE-SERVERS-WSUS"
        set srcintf "OFFICE" "PROD" "DMZ70"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-OFFICE" "NET-MFB-PROD" "NET-MFB-DMZ"
        set dstaddr "HOST-wds-patch01"
        set schedule "always"
        set service "SVC-WSUS-8531"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 40
        set name "VOICE-SERVERS-NTP"
        set srcintf "VOICE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-VOICE"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "NTP"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 50
        set name "OFFICE-FACILITY-NVR"
        set srcintf "OFFICE"
        set dstintf "FACILITY"
        set action accept
        set srcaddr "NET-MFB-OFFICE"
        set dstaddr "HOST-wds-nvr01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 60
        set name "MGMT-ALL-ADMIN"
        set srcintf "MGMT"
        set dstintf "SERVERS" "OFFICE" "PROD" "VOICE" "FACILITY" "DMZ70"
        set action accept
        set srcaddr "NET-MFB-MGMT"
        set dstaddr "NET-MFB-SUPER"
        set schedule "always"
        set service "SG-ADMIN"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 61
        set name "MGMT-SERVERS-LOGNTP"
        set srcintf "MGMT"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-MGMT"
        set dstaddr "HOST-wds-siem01" "HOST-wds-dc01" "HOST-wds-dc02"
        set schedule "always"
        set service "SYSLOG" "NTP" "DNS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 90
        set status disable
        set name "OLD-SELINSGROVE-TEST"
        set srcintf "PROD"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "HOST-OLD-selins-test"
        set dstaddr "HOST-wds-mes01"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set comments "Pilot ended 2023. Delete at next rule review"
    next
    edit 201
        set name "SERVERS-DR-VEEAM"
        set srcintf "SERVERS"
        set dstintf "VPN-DR"
        set action accept
        set srcaddr "HOST-wds-backup01"
        set dstaddr "HOST-dr-repo01"
        set schedule "always"
        set service "SMB" "SVC-VEEAM"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 202
        set name "SERVERS-DR-AD"
        set srcintf "SERVERS"
        set dstintf "VPN-DR"
        set action accept
        set srcaddr "GRP-DCS"
        set dstaddr "HOST-dr-dc03"
        set schedule "always"
        set service "SG-AD-CLIENT"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 203
        set name "DR-SERVERS-AD"
        set srcintf "VPN-DR"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-DR-SERVERS"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "SG-AD-CLIENT"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 204
        set name "MGMT-DR-ADMIN"
        set srcintf "MGMT"
        set dstintf "VPN-DR"
        set action accept
        set srcaddr "NET-MFB-MGMT"
        set dstaddr "NET-DR-SUPER"
        set schedule "always"
        set service "SG-ADMIN"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
    next
    edit 999
        set name "DENY-ALL-LOG"
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "Keep last"
    next
end
config firewall local-in-policy
    edit 1
        set intf "wan1"
        set srcaddr "GRP-VPN-PEERS"
        set dstaddr "all"
        set action accept
        set service "IKE" "ESP"
        set schedule "always"
        set comments "VPN peers only"
    next
    edit 99
        set intf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        set schedule "always"
        set comments "Nothing else to the box from outside"
    next
end
config router static
    edit 1
        set gateway 198.51.100.17
        set device "wan1"
        set comment "Default"
    next
    edit 2
        set dst 10.40.0.0 255.255.0.0
        set device "VPN-DR"
    next
    edit 3
        set dst 10.40.0.0 255.255.0.0
        set distance 254
        set blackhole enable
        set comment "Hold DR traffic when tunnel is down"
    next
end
config log syslogd setting
    set status enable
    set server "10.20.10.45"
    set port 514
    set facility local6
    set source-ip "10.20.99.1"
end
config log syslogd filter
    set severity information
end
config log setting
    set fwpolicy-implicit-log enable
    set local-in-deny-unicast enable
end
```

## wds-mil-fw01\_factory\_show.conf

[Open the file](inputs/wds-mil-fw01_factory_show.conf) · CONF file, 4 KB

```
#config-version=FGT80F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=admin
#conf_file_ver=1171204417603318
#buildno=2795
#global_vdom=1
config system global
    set alias "FortiGate-80F"
    set hostname "FortiGate-80F"
    set timezone "US/Pacific"
end
config system interface
    edit "wan1"
        set vdom "root"
        set mode dhcp
        set allowaccess ping fgfm
        set type physical
        set role wan
        set snmp-index 1
    next
    edit "wan2"
        set vdom "root"
        set mode dhcp
        set allowaccess ping fgfm
        set type physical
        set role wan
        set snmp-index 2
    next
    edit "internal1"
        set vdom "root"
        set type physical
        set snmp-index 3
    next
    edit "internal2"
        set vdom "root"
        set type physical
        set snmp-index 4
    next
    edit "internal3"
        set vdom "root"
        set type physical
        set snmp-index 5
    next
    edit "internal4"
        set vdom "root"
        set type physical
        set snmp-index 6
    next
    edit "internal5"
        set vdom "root"
        set type physical
        set snmp-index 7
    next
    edit "internal6"
        set vdom "root"
        set type physical
        set snmp-index 8
    next
    edit "a"
        set vdom "root"
        set type physical
        set snmp-index 9
    next
    edit "b"
        set vdom "root"
        set type physical
        set snmp-index 10
    next
    edit "modem"
        set vdom "root"
        set mode pppoe
        set status down
        set type physical
        set snmp-index 11
    next
    edit "ssl.root"
        set vdom "root"
        set type tunnel
        set alias "SSL VPN interface"
        set snmp-index 12
    next
    edit "internal"
        set vdom "root"
        set ip 192.168.1.99 255.255.255.0
        set allowaccess ping https ssh fgfm fabric
        set type hard-switch
        set stp enable
        set role lan
        set snmp-index 13
    next
    edit "fortilink"
        set vdom "root"
        set fortilink enable
        set ip 10.255.1.1 255.255.255.0
        set allowaccess ping fabric
        set type aggregate
        set member "a" "b"
        set lldp-reception enable
        set lldp-transmission enable
        set snmp-index 14
    next
end
config system virtual-switch
    edit "internal"
        set physical-switch "sw0"
        config port
            edit "internal1"
            next
            edit "internal2"
            next
            edit "internal3"
            next
            edit "internal4"
            next
            edit "internal5"
            next
            edit "internal6"
            next
        end
    next
end
config system admin
    edit "admin"
        set accprofile "super_admin"
        set vdom "root"
        set password ENC <removed>
    next
end
config system dns
    set primary 96.45.45.45
    set secondary 96.45.46.46
    set protocol dot
    set server-hostname "globalsdns.fortinet.net"
end
config system ntp
    set ntpsync enable
    set server-mode enable
    set interface "fortilink"
end
config system dhcp server
    edit 1
        set dns-service default
        set default-gateway 192.168.1.99
        set netmask 255.255.255.0
        set interface "internal"
        config ip-range
            edit 1
                set start-ip 192.168.1.110
                set end-ip 192.168.1.210
            next
        end
    next
    edit 2
        set ntp-service local
        set default-gateway 10.255.1.1
        set netmask 255.255.255.0
        set interface "fortilink"
        config ip-range
            edit 1
                set start-ip 10.255.1.2
                set end-ip 10.255.1.254
            next
        end
        set vci-match enable
        set vci-string "FortiSwitch" "FortiExtender"
    next
end
config firewall policy
    edit 1
        set srcintf "internal"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
    next
end
```
