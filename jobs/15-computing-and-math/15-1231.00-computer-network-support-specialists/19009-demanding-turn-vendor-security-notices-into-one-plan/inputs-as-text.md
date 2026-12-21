# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_B\_service\_continuity\_rev6.docx

[Open the file](inputs/Exhibit_B_service_continuity_rev6.docx) · Word document, 38 KB

#### Exhibit B: Service Continuity and Maintenance

to the Wellsite Monitoring Services Agreement between Deep Fork Telemetry, LLC ("Contractor") and the Customer named in the Order Form. Form WMSA-B, revision 6, effective March 1, 2025. The same form applies to all Customers.

##### B-1. Definitions

"Business Day" means Monday through Friday, excluding federal holidays.

"Designated H2S Site" means a Site marked as such in the Order Form because hydrogen sulfide may be present above 10 ppm.

"Interruption" means any period in which Contractor's systems do not receive, process or pass on telemetry or alarms from a Site, or do not deliver them to Customer by the agreed means.

"Maintenance Event" means one or more Interruptions, for one or more Customers, within a single Maintenance Window.

"Maintenance Window" means 1:00 p.m. to 4:00 p.m. Central Time on a Tuesday or Thursday that is a Business Day.

##### B-2. Planned Maintenance

\(a\) Contractor shall perform work that is expected to cause an Interruption only in a Maintenance Window.

\(b\) Contractor shall give written notice to Customer's notice address not less than five (5) Business Days before the Maintenance Event. Neither the day on which notice is given nor the day of the Maintenance Event is counted.

\(c\) The notice shall state (i) the date and the start time; (ii) the expected and the longest Interruption; (iii) the services affected and, if fewer than all of Customer's Sites are affected, the Sites; (iv) any action required of Customer; and (v) a telephone number staffed during the work. The notice may name one alternate date, in which case no further notice is needed if the work moves to that date.

\(d\) No Site shall be subject to more than thirty (30) minutes of Interruption in one Maintenance Window.

\(e\) No Customer shall be subject to more than two (2) Maintenance Events in a calendar month. Emergency Maintenance is not counted.

##### B-3. Emergency Maintenance

\(a\) Where Contractor reasonably determines that a defect in its systems is being actively exploited, or that failure is imminent, it may perform Emergency Maintenance between 1:00 p.m. and 4:00 p.m. Central Time on any Business Day other than a Friday.

\(b\) Contractor shall give not less than twenty-four (24) hours' notice by email and by telephone to Customer's 24-hour number.

\(c\) Emergency Maintenance shall not exceed thirty (30) minutes of Interruption and shall not be used more than once in a calendar month.

##### B-4. Designated H2S Sites

\(a\) If an Interruption affecting a Designated H2S Site is expected to last, or may last, more than ten (10) minutes, Customer shall post a watch at the Site for the duration. Contractor's notice shall say so and shall name the Sites.

\(b\) Contractor shall not restart, replace or change the firmware of equipment at a Designated H2S Site except with Contractor's technician present at the Site. The technician shall hold a current H2S card and carry a personal monitor.

##### B-5. Work at a Site

Work carried out by Contractor's technician at a Site, with Customer's pumper or lease operator informed beforehand and the technician remaining until telemetry is confirmed, may be done on any Business Day in daylight and is not a Maintenance Event.

##### B-6. Alternate Delivery

If the agreed means of delivery is not available, Contractor may deliver through the customer portal, together with telephone calls to Customer's 24-hour number for each high-high alarm and each H2S alarm. Delivery by these means for up to sixty (60) days is not an Interruption and not a breach, provided Customer has been told before it begins.

##### B-7. Weather

Contractor shall not begin planned maintenance while a Winter Storm Warning, Ice Storm Warning or Extreme Cold Warning is in effect for the office or for an affected Site. Work so prevented moves to the alternate date if one was named. Emergency Maintenance may go ahead with the agreement of the Customers affected.

##### B-8. Changes without Interruption

Configuration changes and other work that do not cause an Interruption need no notice and may be done at any time.

##### B-9. Credits

For each Interruption outside sections B-2 through B-6, Contractor shall credit Customer two percent (2%) of the monthly fee for the affected Sites for each full hour or part of an hour, up to the monthly fee.

## FW-A\_running-config\_2026-01-12.txt

[Open the file](inputs/FW-A_running-config_2026-01-12.txt) · text, 10 KB

```
! Kestrane KeOS running configuration
! device FW-A (K210, serial KN210-7F3A-20886)   role: active
! KeOS 7.4.8 build 2217 (built 2025-06-19)
! standby partition: KeOS 7.4.6 build 2098
! exported 2026-01-12 17:31:08 CST by btesfaye
!
system
 hostname FW-A
 domain-name dft.internal
 timezone America/Chicago
 ntp server 10.20.1.10
 ntp server 192.0.2.123
 dns server 10.20.1.10
 login-banner "Deep Fork Telemetry. Authorized use only."
 admin-session idle-timeout 15
 password-policy length 14 complexity high
 crash-dump keep 4
exit
!
contract
 id KC-88213
 entitlement-through 2026-01-31
exit
!
ha
 mode active-standby
 group 1
 member-priority 200
 peer 10.20.0.3
 heartbeat interface port8
 heartbeat interval 500ms
 hold-time 3
 preempt enable
 session-sync enable
 sa-sync enable
exit
!
interface wan1
 description "Primary fiber, Redhawk Business Fiber, circuit RBF-OKC-20771"
 address 203.0.113.18/28
 gateway 203.0.113.17
 mtu 1500
 management none
exit
interface wan2
 description "Fixed wireless backup"
 address 198.51.100.74/30
 gateway 198.51.100.73
 metric 50
 management none
exit
interface port3
 description "To SW-CORE-1 port 47"
 no address
exit
interface port3.200
 vlan 200
 description "SRV-MGMT"
 address 10.20.0.1/24
exit
interface port3.201
 vlan 201
 description "SERVERS"
 address 10.20.1.1/24
exit
interface port3.202
 vlan 202
 description "SCADA"
 address 10.20.2.1/24
exit
interface port3.203
 vlan 203
 description "DMZ"
 address 10.20.3.1/24
exit
interface port3.204
 vlan 204
 description "OFFICE"
 address 10.20.4.1/24
exit
interface port8
 description "HA heartbeat, direct cable to FW-B"
exit
!
zone outside
 member wan1
 member wan2
exit
zone servers
 member port3.200
 member port3.201
exit
zone scada
 member port3.202
exit
zone dmz
 member port3.203
exit
zone office
 member port3.204
exit
!
object host H-MQTT-1
 address 10.20.2.20
exit
object host H-FM-1
 address 10.20.2.21
exit
object host H-SCADA-1
 address 10.20.2.11
exit
object host H-SCADA-2
 address 10.20.2.12
exit
object host H-WEB-1
 address 10.20.3.10
exit
object host H-DC-1
 address 10.20.1.10
exit
object host H-NAS-1
 address 10.20.1.30
exit
object host H-HV-1
 address 10.20.1.5
exit
object host H-HV-2
 address 10.20.1.6
exit
object network N-SCADA
 address 10.20.2.0/24
exit
object network N-OFFICE
 address 10.20.4.0/24
exit
object network N-SERVERS
 address 10.20.1.0/24
exit
object network N-COLO
 address 10.60.0.0/16
exit
object network N-STROUD-CTRL
 address 172.22.40.0/24
exit
object network N-ANTELOPE-CTRL
 address 192.168.77.0/24
exit
object network N-COTTONWOOD-SCADA
 address 10.140.16.0/22
exit
object network N-QUARTZ-HIST
 address 172.19.8.0/26
exit
object network N-APN-PRIVATE
 address 10.201.0.0/16
exit
!
service-object SVC-MQTTS
 tcp 8883
exit
service-object SVC-PORTAL
 tcp 443
exit
service-object SVC-SFTP
 tcp 22
exit
service-object SVC-OPCUA
 tcp 4840
exit
service-object SVC-HIST
 tcp 5450
exit
service-object SVC-RDP
 tcp 3389
exit
service-object SVC-SMB
 tcp 445
exit
!
nat destination 10
 description "Gateways to broker"
 from outside to address 203.0.113.19 service SVC-MQTTS
 translate H-MQTT-1
exit
nat destination 20
 description "Customer portal"
 from outside to address 203.0.113.20 service SVC-PORTAL
 translate H-WEB-1
exit
nat destination 30
 description "Customer SFTP"
 from outside to address 203.0.113.20 service SVC-SFTP
 translate H-WEB-1
exit
nat source 100
 from office to outside
 translate interface
exit
nat source 110
 from servers to outside
 translate interface
exit
!
local-service
 ! traffic addressed to the firewall itself
 ping interface wan1 allow any
 ike interface wan1 allow any
 ike interface wan2 allow any
 https-admin interface port3.200 allow N-SERVERS
 ssh interface port3.200 allow N-SERVERS
exit
!
ssl-portal
 state disabled
exit
!
web-filter
 state enabled
 profile OFFICE-STD
 block-category malware phishing newly-registered
exit
!
zt-connector
 state enabled
 tenant deepforktelemetry
 ! staff remote access since Nov 2025, outbound connection only
 publish H-HV-1 SVC-RDP group ADMINS
 publish H-HV-2 SVC-RDP group ADMINS
 publish H-DC-1 SVC-SMB group STAFF
exit
!
ipsec tunnel colo-dr
 description "Colo rack, Tulsa"
 ike-version 2
 bind interface wan1
 peer address 198.51.100.201
 authentication pre-shared-key encrypted "$7$8b0e7153bf7c3706d85c524e440066559a6656c9"
 phase1 proposal 1
  encryption aes256-gcm
  integrity sha384
  dh-group 19
  lifetime 28800
 exit
 phase2 proposal 1
  encryption aes256-gcm
  integrity none
  pfs-group 19
  lifetime 3600
 exit
 local-selector N-SERVERS
 remote-selector N-COLO
 dpd interval 20 retries 3
 state enabled
exit
ipsec tunnel stroud-basin
 description "Stroud Basin Energy. Alarms and live values to their control room"
 ike-version 2
 bind interface wan1
 peer address 203.0.113.140
 authentication pre-shared-key encrypted "$7$0bd5482a90a29b9fa5ff5180bc0dbc0e15637ebb"
 phase1 proposal 1
  encryption aes256
  integrity sha1
  dh-group 2
  lifetime 28800
 exit
 phase2 proposal 1
  encryption aes256
  integrity sha1
  pfs-group 2
  lifetime 3600
 exit
 local-selector N-SCADA
 remote-selector N-STROUD-CTRL
 dpd interval 20 retries 3
 state enabled
exit
ipsec tunnel antelope-hills
 description "Antelope Hills Gathering. Alarms and live values to their control room"
 ike-version 2
 bind interface wan1
 peer address 192.0.2.66
 authentication pre-shared-key encrypted "$7$8e3b91d26ab4a829a95249f512c17b8ed411fa64"
 phase1 proposal 1
  encryption 3des
  integrity sha1
  dh-group 2
  lifetime 28800
 exit
 phase2 proposal 1
  encryption 3des
  integrity sha1
  pfs-group 2
  lifetime 3600
 exit
 local-selector N-SCADA
 remote-selector N-ANTELOPE-CTRL
 dpd interval 20 retries 3
 state enabled
exit
ipsec tunnel cottonwood-flat
 description "Cottonwood Flat Midstream. OPC UA"
 ike-version 2
 bind interface wan1
 peer address 198.51.100.18
 authentication pre-shared-key encrypted "$7$4d35db41d94e5efaf89fc43c5fa52f8b2b19b8f8"
 phase1 proposal 1
  encryption aes256
  integrity sha256
  dh-group 14
  lifetime 28800
 exit
 phase2 proposal 1
  encryption aes256
  integrity sha256
  pfs-group 14
  lifetime 3600
 exit
 local-selector N-SCADA
 remote-selector N-COTTONWOOD-SCADA
 dpd interval 20 retries 3
 state enabled
exit
ipsec tunnel quartz-draw
 description "Quartz Draw Resources. Historian feed, every 15 min"
 ike-version 2
 bind interface wan1
 peer address 203.0.113.212
 authentication pre-shared-key encrypted "$7$9a50f8a8e9bb8bdb5eba456bf92d5d98065e5751"
 phase1 proposal 1
  encryption aes256
  integrity sha256
  dh-group 14
  lifetime 28800
 exit
 phase2 proposal 1
  encryption aes256
  integrity sha256
  pfs-group 5
  lifetime 3600
 exit
 local-selector H-SCADA-1
 remote-selector N-QUARTZ-HIST
 dpd interval 20 retries 3
 state enabled
exit
!
policy 10
 name "Gateways to broker"
 from outside to scada
 source any
 destination H-MQTT-1
 service SVC-MQTTS
 action permit
exit
policy 20
 name "Portal"
 from outside to dmz
 source any
 destination H-WEB-1
 service SVC-PORTAL
 action permit
exit
policy 30
 name "SFTP"
 from outside to dmz
 source any
 destination H-WEB-1
 service SVC-SFTP
 action permit
exit
policy 40
 name "Portal reads SCADA"
 from dmz to scada
 source H-WEB-1
 destination H-SCADA-1
 service SVC-OPCUA
 action permit
exit
policy 50
 name "Portal reads SCADA 2"
 from dmz to scada
 source H-WEB-1
 destination H-SCADA-2
 service SVC-OPCUA
 action permit
exit
policy 60
 name "Stroud control room"
 from vpn:stroud-basin to scada
 source N-STROUD-CTRL
 destination N-SCADA
 service SVC-OPCUA
 action permit
exit
policy 70
 name "Antelope control room"
 from vpn:antelope-hills to scada
 source N-ANTELOPE-CTRL
 destination N-SCADA
 service SVC-OPCUA
 action permit
exit
policy 80
 name "Cottonwood OPC UA"
 from vpn:cottonwood-flat to scada
 source N-COTTONWOOD-SCADA
 destination N-SCADA
 service SVC-OPCUA
 action permit
exit
policy 90
 name "Quartz historian"
 from vpn:quartz-draw to scada
 source N-QUARTZ-HIST
 destination H-SCADA-1
 service SVC-HIST
 action permit
exit
policy 100
 name "Colo replication"
 from servers to vpn:colo-dr
 source N-SERVERS
 destination N-COLO
 service any
 action permit
exit
policy 110
 name "Office to web"
 from office to outside
 source N-OFFICE
 destination any
 service any
 action permit
exit
policy 120
 name "Servers to web"
 from servers to outside
 source N-SERVERS
 destination any
 service any
 action permit
exit
policy 130
 name "Office to SCADA client"
 from office to scada
 source N-OFFICE
 destination H-SCADA-1
 service SVC-PORTAL
 action permit
exit
policy 140
 name "Office to SCADA client 2"
 from office to scada
 source N-OFFICE
 destination H-SCADA-2
 service SVC-PORTAL
 action permit
exit
policy 150
 name "SCADA updates"
 from scada to outside
 source N-SCADA
 destination any
 service SVC-PORTAL
 action permit
exit
policy 160
 name "Backups"
 from servers to scada
 source H-HV-2
 destination N-SCADA
 service SVC-SMB
 action permit
exit
policy 170
 name "Default"
 from any to any
 source any
 destination any
 service any
 action deny log
exit
!
logging
 syslog server 10.20.1.10
 level notice
 retain local 30d
exit
!
snmp
 version 3
 user nmon auth sha256 priv aes128
 allow H-HV-1
exit
!
! end of configuration
!
! commit history (last 12)
!  2026-01-12 17:24  btesfaye  policy 70 renamed
!  2025-12-29 09:12  btesfaye  ntp server 192.0.2.123 added
!  2025-11-18 16:42  btesfaye  remove ikev2 remote-access profile RA-STAFF and pool 10.20.9.0/24, staff moved to zt-connector
!  2025-11-12 10:05  btesfaye  zt-connector enabled, pilot group ADMINS
!  2025-10-07 15:38  btesfaye  block-category newly-registered
!  2025-09-11 13:55  btesfaye  ha peer re-added after fan replacement on FW-A
!  2025-08-12 11:20  btesfaye  nat destination 10 description
!  2025-06-30 14:47  btesfaye  ipsec tunnel quartz-draw added, values from customer form
!  2025-06-24 13:31  btesfaye  upgrade 7.4.6 to 7.4.8
!  2025-03-18 16:20  btesfaye  ssl-portal disabled
!  2025-02-04 14:10  btesfaye  wan2 added
!  2024-11-21 13:40  btesfaye  ike ra-staff lifetime
```

## Kestrane\_KeOS\_7.4\_release\_notes.pdf

[Open the file](inputs/Kestrane_KeOS_7.4_release_notes.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Kestrane Networks   78-40117-11   14 January 2026
Page 1
KeOS 7.4 Maintenance Releases
Release notes, 7.4.9 through 7.4.11. Kestrane Networks, document 78-40117-11. Updated 14 January 2026. Read
all sections between your present release and the release you are moving to; changes are cumulative.
1. Releases covered
Release
Build
Built
Notes
7.4.8
2217
19 Jun 2025
Last release before this document
7.4.9
2260
24 Sep 2025
7.4.10
2291
18 Nov 2025
Withdrawn 21 Nov 2025, see KOS-31877
7.4.11
2340
8 Jan 2026
Recommended
2. Platforms
Platform
7.4.x
7.6.x
K110, K120
Yes
No
K210
Yes
No. 7.6 needs 8 GB of memory
K310, K320
Yes
Yes
K500 series
Yes
Yes
K-Virtual
Yes
Yes
3. Entitlement
The installer compares the build date of the image with the entitlement date in the contract section. An image built
after the entitlement date will not install. Images built on or before it install at any time, including after the contract has
ended.
4. Changes in 7.4.11
• Security: KSA-2026-002, IKE responder.
• Security: KSA-2025-031, SSL portal.
• Changed: the dataplane watchdog waits 8 seconds, was 5.
• Fixed: SNMPv3 engine ID changed after failover. (KOS-32204)
• Fixed: web filter category lookups timed out when the second DNS server was not set. (KOS-32166)
• Fixed: ZT connector did not reconnect after a WAN failover. (KOS-32051)
• Fixed: log export to syslog over TLS stopped after certificate renewal. (KOS-31990)
5. Changes in 7.4.10
• New: local-service rules accept domain names as well as addresses.
• Fixed: NAT port exhaustion counter. (KOS-31702)
• Fixed: BGP hold timer on sub-interfaces. (KOS-31688)
• Withdrawn for KOS-31877, dataplane restart under fragmented UDP. Corrected in 7.4.11.

--- page 2 of 2 ---
Kestrane Networks   78-40117-11   14 January 2026
Page 2
6. Changes in 7.4.9
• New: ML-KEM hybrid key exchange for site tunnels, off by default.
• New: policy hit counters survive a restart.
• Changed: the HA state format is new. Members on 7.4.8 and members on 7.4.9 or later see each other but do not
share sessions or security associations.
• Removed: DES, 3DES and Diffie-Hellman groups 1, 2 and 5, everywhere they could be set. A tunnel with any
removed value is kept in the configuration and marked disabled (unsupported value) at start.
• Deprecated: SHA-1 integrity. Still accepted, logged at each rekey.
• Fixed: policy names over 31 characters were cut. (KOS-31340)
• Fixed: DHCP relay on VLAN 1. (KOS-31322)
• Fixed: CRL download through a proxy. (KOS-31275)
7. Upgrading
Single firewalls
Copy the image to the standby partition, set it as next boot, restart. Allow 9 minutes.
HA pairs
1. Export the configuration of both members.
2. Install on the standby member and restart it. Traffic is not affected. Check that it returns as standby.
3. Fail over. Between releases with different HA state formats all sessions and tunnels are dropped and set up
again by the remote ends. Allow up to 12 minutes for long-lived sessions to recover. Between like releases the
failover takes under 2 seconds.
4. Install on the other member and restart it. It rejoins as standby.
5. Fail back only if you need to. A second failover between like releases is under 2 seconds.
The previous release stays on the other partition. To go back, set it as next boot. The configuration saved by the
newer release is not read by the older one; load the export.
8. Known issues in 7.4.11
Ref
Issue
Workaround
KOS-32260
Policy list is slow to open in the web page above 2,000 policies.
Use the command line.
KOS-32251
With preempt enable, the higher-priority member may take the active
role back before its interfaces are ready after a restart. Both members
then answer for the same addresses until one is restarted.
Set preempt disable on both
members before the upgrade.
KOS-32238
ZT connector status shows amber for 10 minutes after start.
None needed.
KOS-32199
The show ipsec history command lists deleted profiles with a zero
peer.
Cosmetic.
KOS-32170
Email alerts are sent twice after a failover.
None.
KOS-31946
LDAP group names with a slash are not matched.
Rename the group.
9. Configuration defaults worth checking
The following are unchanged by the upgrade but generate many support cases: local-service ping is open on
all interfaces, admin-session idle-timeout is 15 minutes, and syslog level is notice. Local-service
changes take effect on commit and do not disturb open tunnels.
```

## Marlinko\_RX\_release\_notes\_revD.pdf

[Open the file](inputs/Marlinko_RX_release_notes_revD.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Marlinko   ML-RN-0510 rev D   14 January 2026
Page 1
RX Series firmware and Fleet Manager
Cumulative release notes and operating supplement. Document ML-RN-0510, revision D, 14 January 2026.
Covers RX-40 and RX-55 gateways on MLX 5.2 and later, and self-hosted Fleet Manager 4.4 and later.
Revision D withdraws MLX 5.10.2 for RX-40 and adds MLX 5.8.4. Earlier revisions of this document should be
discarded.
1. Released firmware
MLX
Released
RX-40
RX-55
Image over the air
Status
5.2.4
14 Mar 2023
Yes
No
29 MB
No longer maintained
5.4.1
06 Nov 2023
Yes
No
31 MB
No longer maintained
5.4.6
18 Jun 2024
Yes
No
31 MB
No longer maintained. Required step from
5.2.x
5.6.3
09 Dec 2024
Yes
Yes
40 MB / 45 MB
Superseded
5.8.2
22 Jul 2025
Yes
Yes
46 MB / 50 MB
Superseded
5.8.4
14 Jan 2026
Yes
No
46 MB
Current for RX-40
5.10.1
02 Dec 2025
No
Yes
52 MB
Superseded
5.10.2
07 Jan 2026
Withdrawn 14
Jan
Yes
52 MB
Current for RX-55
Image sizes are per device and include transport overhead. An interrupted transfer resumes; a failed one starts over.
2. Upgrade paths
From
To
Path
5.2.x
Anything later
5.4.6 first, then the target. Fleet Manager refuses a direct job.
5.4.0 or later
5.6.3, 5.8.x
Direct
5.6.3 or later (RX-55)
5.10.x
Direct
Each step is a full image and one restart. Allow 18 minutes per step from start of flash to the device reporting again.
The device does not report or forward alarms in that time. Transfer takes place beforehand, while the device is in
service, if stage first is ticked on the job.
Bootloader
Over-the-air jobs need bootloader 1.9 or later. RX-40 hardware revision A left the factory with 1.7 or 1.8. On those
units Fleet Manager will send the image and the device will accept it, but it does not come back after the restart and
has to be recovered by USB. Upgrade them at the device with the USB loader, which brings the bootloader to 2.1 at
the same time.
Signal
Do not schedule over-the-air jobs for devices reporting RSRP below -112 dBm. The recovery image is fetched over
the same radio link, so a device that fails there stays failed.
3. Release notes by version
5.10.2 (RX-55 only)
• Security: corrects the fault described in MSA-2026-001.

--- page 2 of 4 ---
Marlinko   ML-RN-0510 rev D   14 January 2026
Page 2
• Fixed: 5G SA attach loop on two carriers. (MLX-9120)
• Fixed: Modbus gateway dropped the first poll after a TCP reset. (MLX-9077)
• RX-40 images withdrawn. On some units the new power manager reads a supply dip at modem start as a
brown-out and restarts without end. No fix date.
5.10.1
• New: 5G SA support on RX-55.
• New: container slot, 64 MB.
• Changed: GNSS reports altitude in metres.
• Fixed: serial port B stuck at 9600 after warm restart. (MLX-8840)
5.8.4 (RX-40 only)
• Security: the MSA-2026-001 correction from 5.10.2, applied to the 5.8 line.
• Fixed: DNP3 outstation replied with a stale class 1 event count. (MLX-9033)
• No other change from 5.8.2.
5.8.2
• New: TLS 1.3 for the broker connection.
• New: store and forward buffer raised from 2,000 to 20,000 records.
• Changed: Remote Administration page moved under Network > Access.
• Fixed: RSRP reported 6 dB high on RX-40 revision C. (MLX-8512)
• Fixed: analog input 2 filter reset on template change. (MLX-8466)
5.6.3
• New: RX-55 support.
• New: per-port NAT.
• Changed: built-in trust store refreshed. Added Corriden Global Root G2 and four others, removed seven retired
roots. Earlier releases carry the 2021 trust store.
• Fixed: time zone rule for Mexico. (MLX-7920)
• Fixed: modem firmware update could stall at 99 percent. (MLX-7871)
5.4.6
• Fixed: broker session not resumed after carrier IP change. (MLX-7402)
• Fixed: digital output latched through restart. (MLX-7388)
• Fixed: template pushes larger than 64 KB rejected. (MLX-7319)
5.4.1
• New: Remote Administration service, the device web page over HTTPS on port 8443. A device coming from 5.2.x
takes the factory setting, which is on for LAN and WAN.
• New: Trusted CAs page. PEM certificates can be added to the trust store at the device, from LAN or USB, without
a restart.
• New: template variables.
• Changed: 5.2.x configuration is converted at first start. Broker address, credentials and I/O map carry over.
• Fixed: RS-485 echo on revision B. (MLX-6901)

--- page 3 of 4 ---
Marlinko   ML-RN-0510 rev D   14 January 2026
Page 3
5.2.4
• Last release of the 5.2 line.
• Fixed: APN password with special characters. (MLX-6410)
• Fixed: battery voltage scaling. (MLX-6377)
4. Broker connection
The gateway opens one outbound TLS session to the broker and keeps it. Telemetry, alarms, templates and
firmware jobs all travel on it. There is no second management path, and Fleet Manager cannot reach a device that
has no broker session.
At each connection the gateway checks the server name and the certificate chain. It follows the chain as the broker
sends it, up to a root in its own trust store, and checks the dates on every certificate including the root. It does not
fetch missing certificates or look for another path. A session already open when a certificate changes is left alone;
sessions normally last until the carrier renews the address, the radio drops or the broker restarts. Certificate checking
cannot be turned off on MLX 5.x.
After a broker restart devices retry on a spread timer. Allow three minutes for a fleet of up to 500 to come back.
5. Fleet Manager
4.6.1 (16 December 2025)
• Security: corrects MSA-2025-014.
• New: Trust Store section in templates. CA certificates can be deployed to devices on MLX 5.4 or later, no restart.
A certificate is about 2 KB.
• New: job calendar.
• Changed: minimum managed firmware is MLX 5.4. Devices below it stay listed and their telemetry is unaffected,
but templates and firmware jobs are no longer offered.
• Changed: database moved to a new schema at first start. There is no way back other than restoring the 4.5
server.
• Upgrade takes 15 to 20 minutes. Devices stay connected to the broker throughout.
4.5.2 (3 June 2025)
• Fixed: CSV export left out offline devices.
• Fixed: job status stayed at sent after success.
4.5.0 (11 March 2025)
• New: a template can be assigned to a device before a firmware job. It is applied at the first report after the restart.
• New: up to 10 firmware jobs at once, the rest queue.
• Changed: Remote Administration can be set by template, separately for LAN and WAN. No restart.
4.4.0 (20 August 2024)
• New: stage first option.
• New: device groups up to 250.

--- page 4 of 4 ---
Marlinko   ML-RN-0510 rev D   14 January 2026
Page 4
6. Storage and reset
The configuration partition holds settings, local user accounts, scripts and added packages. A firmware job replaces
the system partition only and leaves the configuration partition as it was. Factory reset with erase, done at the device
with the USB loader, clears both and takes about 25 minutes including reload of the template.
7. Known issues
Ref
Applies to
Issue
MLX-9131
5.10.x, RX-55
Container slot shows 0 MB free until first use.
MLX-9098
5.8.x
LTE band 71 not shown on status page; works normally.
MLX-9044
5.8.x
First DNP3 integrity poll after restart may time out.
MLX-8803
5.6 and later
Daylight saving change shown one hour late in local log. Reported times are UTC and
correct.
MLX-7555
5.4.x
Templates with more than 40 variables apply in two passes.
FM-2210
FM 4.6
Export to XLSX drops leading zeros in ICCID. Use CSV.
FM-2174
FM 4.5
Dashboard counts suspended lines as offline.
```

## asset\_register.xlsx

[Open the file](inputs/asset_register.xlsx) · Excel workbook, 32 KB

**Sheet: Core**

| Deep Fork Telemetry, LLC. Core systems. Last walked 9 January 2026 (BT). |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Asset | Role | Maker | Model / product | OS / firmware | Location | IP | Last restart (local) | How it updates | Notes |
| FW-A | Edge firewall, HA member 1 (active) | Kestrane Networks | K210 | KeOS 7.4.8 | Office server room | 10.20.0.2 | 2025-09-11 13:20 | Manual | Pair carries all inbound traffic: gateways to MQTT-1, customer tunnels, portal. Replaced fan Sept 2025. |
| FW-B | Edge firewall, HA member 2 (standby) | Kestrane Networks | K210 | KeOS 7.4.8 | Office server room | 10.20.0.3 | 2025-09-11 13:42 | Manual | Heartbeat on port 8 |
| SW-CORE-1 | Core switch, servers and firewall inside ports | Tarnholm | TS-2448 | TOS 3.9.2 | Office server room | 10.20.0.10 | 2024-09-21 14:10 | Manual | MQTT-1, FM-1, SCADA-1, SCADA-2 and both firewalls land here. Moved to new UPS circuit at last restart. |
| SW-CORE-2 | Access switch, desks and phones | Tarnholm | TS-2448 | TOS 3.9.2 | Office server room | 10.20.0.11 | 2025-08-05 17:05 | Manual |   |
| SW-COLO-1 | Colo switch | Tarnholm | TS-2424 | TOS 3.8.7 | Colo rack, Tulsa | 10.60.0.10 | 2025-06-18 11:30 | Manual |   |
| AP-1 | Wireless, front office | Luxmoor | AP-6 | 6.6.71 | Front office | 10.20.4.21 | 2025-12-02 06:00 | Auto (controller) |   |
| AP-2 | Wireless, shop | Luxmoor | AP-6 | 6.6.71 | Shop | 10.20.4.22 | 2025-12-02 06:00 | Auto (controller) |   |
| HV-1 | Virtual host (SCADA-1, MQTT-1, FM-1, DC-1) | Dell | PowerEdge R450 | Windows Server 2022, Hyper-V | Office server room | 10.20.1.5 | 2025-12-14 17:40 | Manual | Secure Boot on |
| HV-2 | Virtual host (SCADA-2, WEB-1) | Dell | PowerEdge R450 | Windows Server 2022, Hyper-V | Office server room | 10.20.1.6 | 2025-12-14 18:15 | Manual | Secure Boot on |
| SCADA-1 | SCADA server, primary | Ondine Automation | Ondine SCADA 2022 R2 SP1 | Windows Server 2022 | VM on HV-1 | 10.20.2.11 | 2025-12-11 14:05 | Manual (D. Delgado) | Alarm Callout service runs on whichever node is active |
| SCADA-2 | SCADA server, hot standby | Ondine Automation | Ondine SCADA 2022 R2 SP1 | Windows Server 2022 | VM on HV-2 | 10.20.2.12 | 2025-12-28 03:20 | Windows Update, automatic; quality updates deferred 14 days; restart Sunday 03:00 | Rebuilt Nov 2025 |
| MQTT-1 | Message broker for all gateways, port 8883 | Eclipse | Mosquitto | Debian 12 | VM on HV-1 | 10.20.2.20 | 2025-12-14 17:52 | unattended-upgrades, security only | See Certificates sheet |
| FM-1 | Gateway management, self-hosted | Marlinko | Fleet Manager 4.5.2 | Debian 12 | VM on HV-1 | 10.20.2.21 | 2025-12-14 17:55 | Manual | Devices reach it through MQTT-1. Not reachable from outside. Admin logins: B. Tesfaye, D. Delgado |
| WEB-1 | Customer portal and SFTP drop | Debian | nginx / PostgreSQL 15 / OpenSSH | Debian 12 | VM on HV-2 | 10.20.3.10 | 2025-12-29 02:10 | unattended-upgrades, security only | 443 and 22 published to the internet |
| DC-1 | Directory, DNS, file shares | Microsoft | Windows Server 2022 | Windows Server 2022 | VM on HV-1 | 10.20.1.10 | 2025-12-14 18:02 | Manual |   |
| NAS-1 | Backup target | Dunmere | DS-8 | DunOS 6.2.9 | Office server room | 10.20.1.30 | 2025-10-03 09:15 | Manual | LAN only. Photo and media add-ons not installed |
| BK-1 | Backup software | Carrack | Backup &amp; Replicate 12.2 | runs on HV-2 | Office server room |   |   | Manual | Workgroup, not domain-joined |
| UPS-1 | UPS network card | Volterre | NMC-3 | fw 2.1.4 | Office server room | 10.20.0.40 | 2024-09-21 13:30 | Manual | SNMP v1 read/write still at factory strings (ticket open since Oct) |
| UPS-2 | UPS network card, colo | Volterre | NMC-2 | fw 1.9.8 | Colo rack, Tulsa | 10.60.0.40 |   | Manual |   |
| PH-1 | Phones, hosted | Cordwain Voice | Hosted | n/a | Provider |   |   | Provider | 9 handsets |
| LT-01..LT-05 | Office laptops | Various |   | Windows 11 Pro 24H2 | Staff | DHCP |   | Windows Update, automatic |   |
| LT-06 | Laptop, A. Peters | Lenovo | ThinkPad | Windows 11 Pro 23H2 | Staff | DHCP |   | Windows Update, automatic |   |
| LT-07 | Field laptop, shared, gateway USB recovery | Panasonic | Toughbook | Windows 10 Pro 22H2 | Truck 1 | DHCP |   | Windows Update, automatic | Marlinko USB loader installed. Not enrolled in anything since October |
| PRN-1 | Printer | Brother |   |   | Front office | 10.20.4.40 |   | None |   |

**Sheet: Gateways**

| One row per gateway ever issued. Field details kept by M. Hawkins. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Asset | Customer | Site | County | Status | Designated H2S Site | Model | HW rev | Serial | SIM ICCID | Installed | Firmware at Aug 2025 audit | Power | Notes |
| DFT-GW-001 | Stroud Basin Energy | Barrow 3-2H | Lincoln | Active | N | RX-40 | C | RX40-24-03351 | 8901890668239506038 | 2024-10-28 | 5.6.3 | Solar 12 V |   |
| DFT-GW-002 | Stroud Basin Energy | Friesen Battery | Lincoln | Active | Y | RX-40 | B | RX40-24-03126 | 8901890836389898560 | 2024-11-06 | 5.6.3 | Solar 12 V |   |
| DFT-GW-003 | Stroud Basin Energy | Friesen 27-1H | Payne | Active | N | RX-40 | B | RX40-25-01116 | 8901890971319901880 | 2025-06-15 | 5.8.2 | AC |   |
| DFT-GW-004 | Stroud Basin Energy | Yandell 5-17 | Creek | Active | N | RX-55 | B | RX55-25-03802 | 8901890916394884293 | 2025-09-05 | 5.4.6 | Solar 12 V |   |
| DFT-GW-005 | Stroud Basin Energy | Friesen 1-3 | Payne | Active | N | RX-40 | B | RX40-23-08712 | 8901890442941836039 | 2023-08-07 | 5.4.6 | Solar 12 V | Moved from old pad 2024 |
| DFT-GW-006 | Stroud Basin Energy | Regier 36-5H | Lincoln | Active | N | RX-40 | B | RX40-23-09502 | 8901890015350186033 | 2023-03-06 | 5.2.4 | AC |   |
| DFT-GW-007 | Stroud Basin Energy | Hajek 14-4H | Payne | Active | N | RX-40 | C | RX40-22-01137 | 8901890180103884595 | 2022-03-25 | 5.4.6 | AC |   |
| DFT-GW-008 | Stroud Basin Energy | Lott 19-5H | Payne | Active | N | RX-40 | C | RX40-25-02556 | 8901890458702025529 | 2025-06-01 | 5.8.2 | AC |   |
| DFT-GW-009 | Stroud Basin Energy | Friesen 8-2H | Payne | Active | N | RX-40 | C | RX40-23-04515 | 8901890268650642418 | 2023-07-19 | 5.2.4 | Solar 12 V |   |
| DFT-GW-010 | Stroud Basin Energy | Barrow 2-12 | Creek | Decommissioned | N | RX-40 | C | RX40-23-05749 |   | 2023-10-18 | 5.2.4 | Solar 12 V | Pulled, line cancelled |
| DFT-GW-011 | Stroud Basin Energy | Musgrove 21-3H | Creek | Active | N | RX-40 | C | RX40-25-02201 | 8901890783822499246 | 2025-05-17 | 5.8.2 | Solar 12 V | Landowner asks for a call first |
| DFT-GW-012 | Stroud Basin Energy | Choate 32-5H | Lincoln | Active | N | RX-40 | B | RX40-25-06342 | 8901890600915338326 | 2025-09-23 | 5.6.3 | Solar 12 V | Moved from old pad 2024 |
| DFT-GW-013 | Stroud Basin Energy | Redwine 8-28 | Lincoln | Active | N | RX-40 | B | RX40-24-05673 | 8901890686874207821 | 2024-04-02 | 5.4.1 | Solar 12 V | Access road soft after rain |
| DFT-GW-014 | Stroud Basin Energy | Fransen 16-4H | Lincoln | Active | N | RX-55 | B | RX55-24-02280 | 8901890424325578168 | 2024-10-13 | 5.6.3 | Solar 12 V |   |
| DFT-GW-015 | Stroud Basin Energy | Svoboda 34-2H | Payne | Active | N | RX-55 | A | RX55-25-09014 | 8901890366712423591 | 2025-07-14 | 5.6.3 | Solar 12 V |   |
| DFT-GW-016 | Stroud Basin Energy | Wingo Battery | Creek | Active | N | RX-55 | B | RX55-24-07361 | 8901890600669639810 | 2024-09-23 | 5.6.3 | Solar 12 V | Battery replaced 2025-10 |
| DFT-GW-017 | Stroud Basin Energy | Crabtree 3-13 | Payne | Active | Y | RX-40 | C | RX40-22-04438 | 8901890452175427873 | 2022-07-12 | 5.4.6 | AC w/ battery | Cattle guard out, use north gate |
| DFT-GW-018 | Stroud Basin Energy | Crabtree 16-3H | Creek | Active | N | RX-55 | B | RX55-25-01776 | 8901890309221715047 | 2025-04-07 | 5.10.1 | Solar 12 V |   |
| DFT-GW-019 | Stroud Basin Energy | Schroeder 19-5H | Payne | Active | N | RX-40 | C | RX40-24-05183 | 8901890201281389983 | 2024-07-31 | 5.8.2 | Solar 12 V |   |
| DFT-GW-020 | Stroud Basin Energy | Fransen 6-3 | Lincoln | Active | N | RX-40 | C | RX40-25-04996 | 8901890641041450188 | 2025-09-27 | 5.6.3 | AC |   |
| DFT-GW-021 | Stroud Basin Energy | Fransen 33-2H | Lincoln | Active | N | RX-55 | B | RX55-25-05473 | 8901890728059574399 | 2025-07-19 | 5.4.6 | Solar 12 V | Gate code 4419 |
| DFT-GW-022 | Stroud Basin Energy | Kessler 21-2H | Creek | Active | N | RX-55 | B | RX55-25-06495 | 8901890201615570485 | 2025-09-11 | (not yet audited) | AC w/ battery | 1-minute compressor data, agreed with customer |
| DFT-GW-023 | Stroud Basin Energy | Boecker 16-1H | Creek | Active | N | RX-40 | C | RX40-22-01091 | 8901890832776299685 | 2022-08-30 | 5.2.4 | AC w/ battery |   |
| DFT-GW-024 | Stroud Basin Energy | Boecker 4-14 | Payne | Active | N | RX-40 | C | RX40-25-03485 | 8901890173156330043 | 2025-05-07 | 5.6.3 | AC w/ battery |   |
| DFT-GW-025 | Stroud Basin Energy | Regier 26-4H | Lincoln | Active | N | RX-40 | B | RX40-25-03738 | 8901890030119073107 | 2025-07-31 | 5.6.3 | Solar 12 V |   |
| DFT-GW-026 | Stroud Basin Energy | Dilbeck CDP | Payne | Active | N | RX-40 | B | RX40-24-09716 | 8901890101820429039 | 2024-06-22 | 5.8.2 | AC |   |
| DFT-GW-027 | Stroud Basin Energy | Yandell Battery | Creek | Active | N | RX-40 | B | RX40-25-05805 | 8901890425298593039 | 2025-11-15 | 5.6.3 | Solar 12 V | Access road soft after rain |
| DFT-GW-028 | Stroud Basin Energy | Dolese Rd 6-3H | Payne | Active | N | RX-40 | C | RX40-24-01246 | 8901890099708806791 | 2024-07-08 | 5.6.3 | Solar 12 V |   |
| DFT-GW-029 | Stroud Basin Energy | Wingo 4-3 | Lincoln | Active | N | RX-40 | B | RX40-24-04938 | 8901890792437768246 | 2024-06-27 | 5.4.6 | AC w/ battery |   |
| DFT-GW-030 | Stroud Basin Energy | Boecker 20-2H | Payne | Active | N | RX-40 | C | RX40-23-01129 | 8901890621895590185 | 2023-09-28 | 5.2.4 | Solar 12 V | Moved from old pad 2024 |
| DFT-GW-031 | Stroud Basin Energy | Bierschenk 28-2H | Creek | Active | Y | RX-40 | C | RX40-22-06550 | 8901890738914330771 | 2022-05-01 | 5.2.4 | AC |   |
| DFT-GW-032 | Stroud Basin Energy | Bierschenk 2-35 | Creek | Active | N | RX-40 | B | RX40-23-02551 | 8901890416816583089 | 2023-06-20 | 5.4.6 | AC |   |
| DFT-GW-033 | Stroud Basin Energy | Teel 28-3H | Payne | Active | N | RX-40 | B | RX40-23-09340 | 8901890982240980933 | 2023-04-12 | 5.4.6 | Solar 12 V |   |
| DFT-GW-034 | Stroud Basin Energy | Nault 8-4H | Lincoln | Shut-in | N | RX-40 | C | RX40-24-08154 | 8901890924002512533 | 2024-09-11 | 5.4.1 | AC | Well shut in, panel power off. Customer to call before return to production |
| DFT-GW-035 | Antelope Hills Gathering | Musgrove 11-4H | Dewey | Active | N | RX-40 | C | RX40-25-06022 | 8901890692451157504 | 2025-07-11 | 5.8.2 | Solar 12 V |   |
| DFT-GW-036 | Antelope Hills Gathering | Boecker 1-4H | Ellis | Active | N | RX-40 | B | RX40-22-05866 | 8901890692386392545 | 2022-04-11 | 5.2.4 | Solar 12 V |   |
| DFT-GW-037 | Antelope Hills Gathering | McKnab 10-4H | Ellis | Active | N | RX-40 | B | RX40-25-05151 | 8901890289287488208 | 2025-11-09 | 5.8.2 | Solar 12 V |   |
| DFT-GW-038 | Antelope Hills Gathering | Dilbeck 8-27 | Dewey | Active | N | RX-40 | B | RX40-24-01435 | 8901890258442509385 | 2024-11-24 | 5.8.2 | Solar 12 V |   |
| DFT-GW-039 | Antelope Hills Gathering | Nault Battery | Roger Mills | Active | N | RX-40 | B | RX40-24-07990 | 8901890846316425453 | 2024-04-16 | 5.8.2 | Solar 12 V |   |
| DFT-GW-040 | Antelope Hills Gathering | Whitlow 36-4H | Dewey | Active | N | RX-40 | B | RX40-25-05457 | 8901890885374208172 | 2025-07-29 | 5.6.3 | Solar 12 V |   |
| DFT-GW-041 | Antelope Hills Gathering | Regier 30-4H | Roger Mills | Active | N | RX-40 | C | RX40-23-04752 | 8901890283951056722 | 2023-08-23 | 5.2.4 | Solar 12 V |   |
| DFT-GW-042 | Antelope Hills Gathering | Yandell 1-3H | Ellis | Active | N | RX-40 | B | RX40-23-09291 | 8901890285880602326 | 2023-10-08 | 5.4.1 | Solar 12 V |   |
| DFT-GW-043 | Antelope Hills Gathering | Fransen 1-18 | Roger Mills | Active | N | RX-40 | B | RX40-23-03758 | 8901890512444464019 | 2023-05-30 | 5.2.4 | Solar 12 V |   |
| DFT-GW-044 | Antelope Hills Gathering | Dilbeck 6-14 | Roger Mills | Active | N | RX-40 | B | RX40-25-08706 | 8901890195863529698 | 2025-07-26 | 5.4.6 | Solar 12 V |   |
| DFT-GW-045 | Antelope Hills Gathering | Boecker 9-5 | Ellis | Active | N | RX-40 | A | RX40-23-01349 | 8901890768930697336 | 2023-05-01 | 5.4.6 | Solar 12 V |   |
| DFT-GW-046 | Antelope Hills Gathering | Kessler 16-5H | Roger Mills | Active | N | RX-40 | B | RX40-23-07249 | 8901890061540808401 | 2023-11-06 | 5.4.6 | Solar 12 V |   |
| DFT-GW-047 | Antelope Hills Gathering | Osage Bend 8-13 | Roger Mills | Active | N | RX-40 | A | RX40-24-08564 | 8901890687274538274 | 2024-07-09 | 5.4.1 | AC w/ battery |   |
| DFT-GW-048 | Antelope Hills Gathering | Hennessey CDP | Roger Mills | Active | N | RX-40 | B | RX40-24-05230 | 8901890527180178428 | 2024-09-13 | 5.6.3 | Solar 12 V |   |
| DFT-GW-049 | Antelope Hills Gathering | Yandell 1-27 | Roger Mills | Active | N | RX-40 | C | RX40-25-02388 | 8901890817389783146 | 2025-11-23 | 5.6.3 | Solar 12 V | Enclosure key with pumper |
| DFT-GW-050 | Antelope Hills Gathering | McKnab 2-32 | Dewey | Active | N | RX-40 | C | RX40-24-08196 | 8901890134456093261 | 2024-07-31 | 5.8.2 | Solar 12 V | Antenna remounted 2025-06 |
| DFT-GW-051 | Antelope Hills Gathering | Musgrove 31-2H | Ellis | Active | N | RX-40 | B | RX40-23-08151 | 8901890197214599768 | 2023-08-13 | 5.4.6 | AC | Antenna remounted 2025-06 |
| DFT-GW-052 | Antelope Hills Gathering | Vanaman 1-1H | Ellis | Active | N | RX-40 | C | RX40-23-05660 | 8901890135290609987 | 2023-06-28 | 5.2.4 | Solar 12 V |   |
| DFT-GW-053 | Antelope Hills Gathering | Tarwater Battery | Roger Mills | Active | N | RX-40 | B | RX40-24-01119 | 8901890235109286887 | 2024-10-24 | 5.2.4 | AC w/ battery |   |
| DFT-GW-054 | Antelope Hills Gathering | Wingo 33-1H | Dewey | Active | N | RX-40 | B | RX40-24-08967 | 8901890648594552097 | 2024-07-03 | 5.4.6 | Solar 12 V |   |
| DFT-GW-055 | Antelope Hills Gathering | Choate 3-1H | Dewey | Active | N | RX-40 | B | RX40-25-01689 | 8901890514617835409 | 2025-07-14 | 5.6.3 | AC |   |
| DFT-GW-056 | Antelope Hills Gathering | Dilbeck 10-1H | Roger Mills | Active | N | RX-55 | A | RX55-25-06868 | 8901890568483493132 | 2025-11-27 | (not yet audited) | Solar 12 V |   |
| DFT-GW-057 | Antelope Hills Gathering | Fransen 6-35 | Roger Mills | Active | N | RX-40 | B | RX40-25-08873 | 8901890860728414175 | 2025-06-25 | 5.6.3 | Solar 12 V |   |
| DFT-GW-058 | Antelope Hills Gathering | Barrow 35-1H | Dewey | Active | N | RX-40 | B | RX40-25-09444 | 8901890321230879723 | 2025-09-08 | 5.6.3 | Solar 12 V |   |

… (154 more rows in the original file)

**Sheet: Certificates**

| Kept by B. Tesfaye. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Name | Where used | Used as | Issued by | Issued | Expires | Chain file installed | Notes |
| mqtt.deepforktelemetry.com | MQTT-1 listener 8883. Gateways and FM-1 | Server | Corriden TLS RSA CA 2 | 2025-08-12 | 2026-08-14 | Leaf + Corriden TLS RSA CA 2 (issued by Corriden Global Root G1) | /etc/mosquitto/certs/chain.pem. Broker reads it at restart |
| portal.deepforktelemetry.com | WEB-1, HTTPS | Server | Corriden TLS RSA CA 2 | 2025-12-16 | 2027-01-14 | Leaf + Corriden TLS RSA CA 2 (issued by Corriden Global Root G2) |   |
| push.deepforktelemetry.com | WEB-1. Presented by our hourly production push to the Cottonwood Flat Midstream API, which requires mutual TLS | Client | Corriden TLS RSA CA 2 | 2025-01-21 | 2026-02-19 | Leaf + Corriden TLS RSA CA 2 (issued by Corriden Global Root G1) | Cottonwood Flat matches on subject name |
| fm-1.dft.internal | FM-1 web console | Server | DC-1 internal CA | 2025-02-03 | 2027-02-03 | Internal |   |
| scada.dft.internal | SCADA-1 and SCADA-2 web client | Server | DC-1 internal CA | 2025-11-20 | 2027-11-20 | Internal |   |
| fw.dft.internal | FW-A/B admin page | Server | Self-signed | 2024-05-02 | 2034-04-30 | n/a |   |

**Sheet: Contracts**

| Vendor | Covers | Terms as they affect us | Ends | Notes |
|---|---|---|---|---|
| Plains Cellular IoT | Data for gateways | Pooled plan, 200 active lines at 25 MB each. Cycle runs 28th to 27th. Pool limit set to BLOCK AT 100%: all lines in the pool stop passing data until the next cycle (chosen March 2025 after the overage bill). Lines can be suspended or restored in the account portal at any time. Pool add-on: 500 MB … | 2027-03-27 | N. Nakamura holds the portal login |
| Kestrane Networks | K210 pair, firmware and support | Standard Care, \$1,480 a year. Contract KC-88213 | 2026-01-31 | Renewal quote received, not signed |
| Marlinko | RX firmware and Fleet Manager | Included with hardware, no end date |   | Two-step download from support site |
| Ondine Automation | SCADA 2022 R2, 2 nodes | Customer First Silver | 2026-09-30 | D. Delgado is named contact |
| Corriden Trust | Public certificates | Pay per certificate, \$96 |   | Reissue free within term |
| Tarnholm | Switches | Lifetime firmware |   |   |
| Carrack | Backup software | Subscription | 2026-06-14 |   |

**Sheet: Customers**

| Customer | Active gateways | Of which Designated H2S Sites | Firewall tunnel | Portal login | Technical contact | Notice address | 24-hour number |
|---|---|---|---|---|---|---|---|
| Stroud Basin Energy | 32 | 3 | stroud-basin | Y | Russell Hanson, Automation | notices@stroudbasin.com | 405-555-0131 |
| Antelope Hills Gathering | 26 | 0 | antelope-hills | Y | Henry Graham, Control Room | notices@antelopehills.com | 405-555-0132 |
| Cottonwood Flat Midstream | 23 | 1 | cottonwood-flat | Y | Control room | notices@cottonwoodflat.com | 405-555-0133 |
| Quartz Draw Resources | 21 | 3 | quartz-draw | Y | Control room | notices@quartzdraw.com | 405-555-0134 |
| Gloss Mountain Operating | 23 | 2 |   | Y | Control room | notices@glossmountain.com | 405-555-0135 |
| Salt Fork Production | 20 | 4 |   | Y | Control room | notices@saltfork.com | 405-555-0136 |
| Kiamichi Ridge Oil | 13 | 1 |   | Y | Control room | notices@kiamichiridge.com | 405-555-0137 |
| Bent Creek Petroleum | 21 | 3 |   | Y | Control room | notices@bentcreek.com | 405-555-0138 |
| Nine Mile Operating | 19 | 2 |   | Y | Control room | notices@ninemile.com | 405-555-0139 |

**Sheet: People**

| 24-hour operations line: 405-555-0100 |   |   |   |
|---|---|---|---|
| Name | Role | Mobile | H2S card expires |
| Beverly Nelson | Managing Member | 405-555-0110 |   |
| Ngozi Nakamura | Office and Contracts | 405-555-0111 |   |
| Abigail Peters | Customer Accounts | 405-555-0112 |   |
| David Delgado | SCADA Engineer | 405-555-0113 | 2026-08-31 |
| Brian Tesfaye | Network Support | 405-555-0114 |   |
| Mark Hawkins | Field Technician | 405-555-0115 | 2026-01-25 |
| Ethan Banks | Field Technician (since Nov 2025) | 405-555-0116 | not yet held |

## email\_antelope\_hills\_tunnel.eml

[Open the file](inputs/email_antelope_hills_tunnel.eml) · email, 1 KB

```
From: Henry Graham <hgraham@antelopehills.com>
To: Brian Tesfaye <btesfaye@deepforktelemetry.com>
Cc: Abigail Peters <apeters@deepforktelemetry.com>
Date: Fri, 16 Jan 2026 08:27:03 -0600
Subject: Re: Tunnel settings

Brian

Our box is from 2011. 3DES, SHA-1 and group 2 is the top of what it does. The new one is on order and the installer has us down for the week of March 9. I have asked twice about sooner and the answer is no.

What the control room looks at over the tunnel is the same alarm list and tank levels they can see on your portal. They prefer the tunnel because it lands on the wall screen. We had the portal up on a desk for three days in November when our fiber was cut and nobody missed anything, but the overnight man would need a phone call on the high-high alarms because he is not always at the desk.

None of our sites are H2S so that part of the agreement does not come into it.

Henry Graham
Control Room Supervisor
Antelope Hills Gathering
```

## email\_stroud\_basin\_tunnel.eml

[Open the file](inputs/email_stroud_basin_tunnel.eml) · email, 1 KB

```
From: Russell Hanson <rhanson@stroudbasin.com>
To: Brian Tesfaye <btesfaye@deepforktelemetry.com>
Cc: Abigail Peters <apeters@deepforktelemetry.com>
Date: Thu, 15 Jan 2026 16:12:40 -0600
Subject: RE: Tunnel settings on your side

Brian,

You asked what our end can do. It was rebuilt last summer, so AES-256 with SHA-256 and group 14 or 19 is all fine. We only left it on group 2 because that is what your form said.

Our firewall changes go in on Wednesdays. If I have the new values from you by 10:00 that morning it will be done by noon the same day. Miss that and it is the next Wednesday.

The control room works alarms off that tunnel around the clock, so I would like it up whenever it can be. If it ever has to be down we can watch the portal, just tell them first. Number is the one on your list.

Russell Hanson
Automation, Stroud Basin Energy

> On Jan 15, 2026, at 2:05 PM, Brian Tesfaye wrote:
>
> Russell, we have your tunnel at AES-256, SHA-1, DH group 2 on both
> phases. Can your side take anything newer, and how much warning do you
> need for a change?
>
> Brian
```

## fleet\_manager\_devices\_2026-01-16.csv

[Open the file](inputs/fleet_manager_devices_2026-01-16.csv) · CSV table, 17 KB

| serial | model | hw\_rev | bootloader | fw\_running | last\_checkin\_utc | state | rsrp\_dbm | supply\_v | remote\_admin\_wan | template |
|---|---|---|---|---|---|---|---|---|---|---|
| RX40-22-01062 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:57:11Z | online | -97 | 13.7 | n/a | dft-std-07 |
| RX40-22-01091 | RX-40 | C | 2.0 | 5.2.4 | 2026-01-16T13:55:05Z | online | -108 | 13.7 | n/a | dft-std-07 |
| RX40-22-01137 | RX-40 | C | 1.9 | 5.2.4 | 2026-01-16T13:54:28Z | online | -82 | 13.8 | n/a | dft-std-07 |
| RX40-22-01329 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:57:25Z | online | -94 | 12.2 | n/a | dft-std-07 |
| RX40-22-01611 | RX-40 | A | 1.7 | 5.2.4 | 2026-01-16T13:56:03Z | online | -108 | 13.3 | n/a | dft-std-07 |
| RX40-22-01622 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:56:29Z | online | -108 | 13.2 | n/a | dft-std-07 |
| RX40-22-04038 | RX-40 | A | 1.7 | 5.2.4 | 2026-01-16T13:49:28Z | online | -106 | 12.5 | n/a | dft-std-07 |
| RX40-22-04088 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:59:05Z | online | -111 | 13.1 | n/a | dft-std-07 |
| RX40-22-04438 | RX-40 | C | 1.9 | 5.2.4 | 2026-01-16T13:52:26Z | online | -104 | 13.6 | n/a | dft-std-07 |
| RX40-22-04472 | RX-40 | A | 1.7 | 5.2.4 | 2026-01-16T13:58:29Z | online | -94 | 12.4 | n/a | dft-std-07 |
| RX40-22-04553 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:53:12Z | online | -110 | 13.8 | n/a | dft-std-07 |
| RX40-22-05119 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:59:43Z | online | -82 | 12.7 | n/a | dft-std-07 |
| RX40-22-05866 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:51:50Z | online | -88 | 13.2 | n/a | dft-std-07 |
| RX40-22-06550 | RX-40 | C | 2.0 | 5.2.4 | 2026-01-16T13:51:32Z | online | -88 | 13.7 | n/a | dft-std-07 |
| RX40-22-06558 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:49:27Z | online | -111 | 12.2 | n/a | dft-std-07 |
| RX40-22-07037 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:58:46Z | online | -88 | 13.0 | n/a | dft-std-07 |
| RX40-22-07522 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:51:24Z | online | -106 | 13.2 | n/a | dft-std-07 |
| RX40-22-08178 | RX-40 | C | 1.9 | 5.2.4 | 2026-01-16T13:53:29Z | online | -108 | 13.3 | n/a | dft-std-07 |
| RX40-22-09500 | RX-40 | C | 1.9 | 5.2.4 | 2026-01-16T13:58:37Z | online | -115 | 13.6 | n/a | dft-std-07 |
| RX40-23-01007 | RX-40 | C | 2.0 | 5.4.1 | 2026-01-16T13:53:42Z | online | -108 | 12.3 | off | dft-std-07 |
| RX40-23-01129 | RX-40 | C | 1.9 | 5.2.4 | 2026-01-16T14:01:16Z | online | -108 | 13.4 | n/a | dft-std-07 |
| RX40-23-01349 | RX-40 | A | 1.8 | 5.4.6 | 2026-01-16T13:55:42Z | online | -94 | 12.7 | off | dft-std-07 |
| RX40-23-01403 | RX-40 | B | 1.9 | 5.4.6 | 2026-01-16T13:54:42Z | online | -103 | 12.5 | on | dft-std-07 |
| RX40-23-01411 | RX-40 | B | 2.1 | 5.4.6 | 2026-01-16T13:59:35Z | online | -94 | 13.3 | on | dft-std-07 |
| RX40-23-01413 | RX-40 | A | 1.7 | 5.2.4 | 2026-01-16T13:52:59Z | online | -117 | 13.6 | n/a | dft-std-07 |
| RX40-23-01708 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T14:01:04Z | online | -104 | 12.9 | n/a | dft-std-07 |
| RX40-23-01928 | RX-40 | A | 1.8 | 5.4.1 | 2026-01-16T13:58:15Z | online | -88 | 13.2 | off | dft-std-07 |
| RX40-23-02330 | RX-40 | A | 1.8 | 5.4.1 | 2026-01-16T13:58:43Z | online | -97 | 12.1 | off | dft-std-07 |
| RX40-23-02551 | RX-40 | B | 2.0 | 5.4.6 | 2026-01-16T13:56:28Z | online | -101 | 13.6 | off | dft-std-07 |
| RX40-23-03165 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:47:35Z | online | -96 | 13.8 | n/a | dft-std-07 |
| RX40-23-03322 | RX-40 | B | 1.9 | 5.4.6 | 2026-01-16T13:48:29Z | online | -96 | 13.3 | off | dft-std-07 |
| RX40-23-03619 | RX-40 | B | 2.0 | 5.4.1 | 2025-10-05T19:27:58Z | offline | -103 | 12.4 | off | dft-std-07 |
| RX40-23-03730 | RX-40 | C | 1.9 | 5.4.1 | 2026-01-16T13:48:08Z | online | -113 | 12.5 | off | dft-std-07 |
| RX40-23-03758 | RX-40 | B | 2.0 | 5.4.1 | 2026-01-16T13:51:28Z | online | -115 | 13.2 | off | dft-std-07 |
| RX40-23-03805 | RX-40 | B |   | 5.2.4 | 2025-11-02T15:37:06Z | offline | -85 | 13.8 | n/a | dft-std-07 |
| RX40-23-04227 | RX-40 | C | 2.0 | 5.4.1 | 2026-01-16T13:47:11Z | online | -110 | 12.7 | on | dft-std-07 |
| RX40-23-04515 | RX-40 | C | 1.9 | 5.2.4 | 2026-01-16T13:54:51Z | online | -110 | 12.1 | n/a | dft-std-07 |
| RX40-23-04752 | RX-40 | C | 2.0 | 5.2.4 | 2026-01-16T13:50:28Z | online | -117 | 12.3 | n/a | dft-std-07 |
| RX40-23-04784 | RX-40 | C | 2.0 | 5.2.4 | 2026-01-16T13:52:10Z | online | -106 | 13.4 | n/a | dft-std-07 |
| RX40-23-04895 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:54:18Z | online | -97 | 12.2 | n/a | dft-std-07 |
| RX40-23-05386 | RX-40 | B | 2.0 | 5.4.6 | 2026-01-16T14:00:07Z | online | -110 | 13.3 | on | dft-std-07 |
| RX40-23-05660 | RX-40 | C | 2.1 | 5.4.6 | 2026-01-16T13:58:51Z | online | -85 | 12.2 | off | dft-std-07 |
| RX40-23-05816 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T13:53:41Z | online | -88 | 12.1 | n/a | dft-std-07 |
| RX40-23-06045 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:57:41Z | online | -78 | 13.2 | n/a | dft-std-07 |
| RX40-23-06082 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:50:47Z | online | -103 | 13.2 | n/a | dft-std-07 |
| RX40-23-06176 | RX-40 | B | 2.0 | 5.2.4 | 2026-01-16T13:48:08Z | online | -110 | 12.4 | n/a | dft-std-07 |
| RX40-23-06343 | RX-40 | B |   | 5.2.4 | 2025-11-13T16:14:37Z | offline | -88 | 12.8 | n/a | dft-std-07 |
| RX40-23-06463 | RX-40 | B | 1.9 | 5.4.6 | 2026-01-16T13:58:10Z | online | -110 | 12.7 | off | dft-std-07 |
| RX40-23-06536 | RX-40 | B | 2.1 | 5.4.1 | 2025-11-12T07:57:51Z | offline | -99 | 12.3 | off | dft-std-07 |
| RX40-23-06737 | RX-40 | B | 1.9 | 5.2.4 | 2026-01-16T14:00:55Z | online | -99 | 13.6 | n/a | dft-std-07 |
| RX40-23-06903 | RX-40 | C | 2.0 | 5.2.4 | 2026-01-16T14:00:06Z | online | -110 | 12.5 | n/a | dft-std-07 |
| RX40-23-07249 | RX-40 | B | 1.9 | 5.4.6 | 2026-01-16T13:55:36Z | online | -111 | 12.7 | off | dft-std-07 |
| RX40-23-07363 | RX-40 | B | 2.0 | 5.4.1 | 2026-01-16T13:54:51Z | online | -115 | 13.6 | off | dft-std-07 |
| RX40-23-07688 | RX-40 | B | 2.0 | 5.4.1 | 2026-01-16T13:49:13Z | online | -88 | 12.1 | on | dft-std-07 |
| RX40-23-08151 | RX-40 | B | 1.9 | 5.4.6 | 2026-01-16T13:59:13Z | online | -96 | 13.4 | on | dft-std-07 |
| RX40-23-08152 | RX-40 | B | 1.9 | 5.4.1 | 2026-01-16T13:57:27Z | online | -106 | 12.4 | off | dft-std-07 |
| RX40-23-08322 | RX-40 | A | 1.7 | 5.2.4 | 2026-01-16T13:54:24Z | online | -99 | 13.3 | n/a | dft-std-07 |
| RX40-23-08553 | RX-40 | A | 1.7 | 5.2.4 | 2026-01-16T13:49:38Z | online | -104 | 12.6 | n/a | dft-std-07 |
| RX40-23-08712 | RX-40 | B | 2.0 | 5.4.6 | 2026-01-16T13:52:43Z | online | -85 | 13.4 | on | dft-std-07 |

… (148 more rows in the original file)

## linux\_hosts\_packages.txt

[Open the file](inputs/linux_hosts_packages.txt) · text, 2 KB

```
# Pulled 2026-01-16 08:41 CST  bt

===== MQTT-1 =====
$ cat /etc/debian_version
12.12
$ dpkg-query -W
libmosquitto1	2.0.11-1.2+deb12u1
libssl3	3.0.17-1~deb12u3
linux-image-6.1.0-41-amd64	6.1.158-1
mosquitto	2.0.11-1.2+deb12u1
mosquitto-clients	2.0.11-1.2+deb12u1
openssh-server	1:9.2p1-2+deb12u7
openssl	3.0.17-1~deb12u3
systemd	252.39-1~deb12u1
unattended-upgrades	2.9.1+nmu3
$ apt list --upgradable
Listing... Done
$ ss -ltnp | awk '{print $4,$6}'
0.0.0.0:22 users:(("sshd"))
0.0.0.0:8883 users:(("mosquitto"))
$ grep -v '^#' /etc/mosquitto/conf.d/dft.conf
listener 8883
certfile /etc/mosquitto/certs/mqtt.crt
keyfile /etc/mosquitto/certs/mqtt.key
cafile /etc/mosquitto/certs/chain.pem
require_certificate false
password_file /etc/mosquitto/passwd
tls_version tlsv1.2

===== WEB-1 =====
$ cat /etc/debian_version
12.12
$ dpkg-query -W
adduser	3.134
apt	2.6.1
base-files	12.4+deb12u12
bash	5.2.15-2+b9
bind9-host	1:9.18.41-1~deb12u1
ca-certificates	20230311+deb12u1
cron	3.0pl1-162
curl	7.88.1-10+deb12u14
fail2ban	1.0.2-2
gnupg	2.2.40-1.1+deb12u1
libc6	2.36-9+deb12u13
libcurl4	7.88.1-10+deb12u14
libpq5	15.15-0+deb12u1
libssl3	3.0.17-1~deb12u3
libxml2	2.9.14+dfsg-1.3~deb12u4
linux-image-6.1.0-41-amd64	6.1.158-1
logrotate	3.21.0-1
nginx	1.22.1-9+deb12u3
nginx-common	1.22.1-9+deb12u3
openssh-client	1:9.2p1-2+deb12u7
openssh-server	1:9.2p1-2+deb12u7
openssh-sftp-server	1:9.2p1-2+deb12u7
openssl	3.0.17-1~deb12u3
perl	5.36.0-7+deb12u3
postgresql-15	15.15-0+deb12u1
python3	3.11.2-1+b1
python3-cryptography	38.0.4-3+deb12u1
rsync	3.2.7-1+deb12u4
sudo	1.9.13p3-1+deb12u2
systemd	252.39-1~deb12u1
tzdata	2025b-0+deb12u2
unattended-upgrades	2.9.1+nmu3
$ apt list --upgradable
Listing... Done
$ ss -ltnp | awk '{print $4,$6}'
0.0.0.0:22 users:(("sshd"))
0.0.0.0:443 users:(("nginx"))
127.0.0.1:5432 users:(("postgres"))
```

## plains\_cellular\_usage\_2026-01-15.csv

[Open the file](inputs/plains_cellular_usage_2026-01-15.csv) · CSV table, 15 KB

| iccid | line\_label | line\_status | ip\_type | mb\_cycle\_ending\_2025-10-27 | mb\_cycle\_ending\_2025-11-27 | mb\_cycle\_ending\_2025-12-27 | mb\_2025-12-28\_to\_2026-01-15 | mb\_last\_7\_days |
|---|---|---|---|---|---|---|---|---|
| 8901890006046492931 | DFT-GW-112 | Active | Private APN | 15.2 | 14.4 | 14.3 | 9.2 | 3.5 |
| 8901890015350186033 | DFT-GW-006 | Active | Private APN | 16.6 | 16.4 | 16.3 | 10.4 | 3.8 |
| 8901890030119073107 | DFT-GW-025 | Active | Private APN | 14.4 | 13.4 | 14.0 | 8.8 | 3.2 |
| 8901890038841913018 | DFT-GW-145 | Active | Private APN | 20.5 | 20.3 | 20.1 | 12.7 | 4.5 |
| 8901890039334353665 | DFT-GW-167 | Active | Public static | 17.3 | 17.7 | 17.5 | 10.8 | 3.9 |
| 8901890061540808401 | DFT-GW-046 | Active | Private APN | 16.4 | 16.5 | 17.1 | 9.9 | 3.9 |
| 8901890065036330674 | DFT-GW-201 | Active | Private APN | 15.4 | 16.3 | 16.5 | 9.8 | 3.5 |
| 8901890072453089760 | DFT-GW-193 | Active | Private APN | 16.2 | 16.4 | 17.2 | 10.5 | 3.8 |
| 8901890072707466523 | DFT-GW-178 | Active | Private APN | 18.0 | 17.9 | 19.1 | 11.1 | 4.3 |
| 8901890074986312455 | DFT-GW-121 | Active | Private APN | 21.5 | 19.9 | 20.7 | 12.5 | 4.5 |
| 8901890080193303432 | DFT-GW-194 | Active | Public static | 17.5 | 16.5 | 16.9 | 10.5 | 4.0 |
| 8901890096133567542 | DFT-GW-075 | Active | Private APN | 20.8 | 20.8 | 21.6 | 13.3 | 4.7 |
| 8901890099708806791 | DFT-GW-028 | Active | Private APN | 14.8 | 13.9 | 15.0 | 8.9 | 3.2 |
| 8901890100763788099 | DFT-GW-173 | Active | Public static | 16.6 | 16.0 | 16.6 | 9.9 | 3.7 |
| 8901890101820429039 | DFT-GW-026 | Active | Public static | 14.6 | 15.4 | 14.9 | 9.4 | 3.3 |
| 8901890108842076135 | DFT-GW-069 | Suspended | Private APN | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 8901890110317399110 | DFT-GW-127 | Active | Public static | 17.6 | 17.4 | 18.6 | 11.4 | 3.9 |
| 8901890111863443821 | DFT-GW-176 | Active | Private APN | 14.0 | 14.5 | 14.0 | 9.0 | 3.4 |
| 8901890128059526417 | DFT-GW-125 | Active | Public static | 17.8 | 18.4 | 17.9 | 11.3 | 4.1 |
| 8901890134456093261 | DFT-GW-050 | Active | Private APN | 15.3 | 15.0 | 14.7 | 9.3 | 3.3 |
| 8901890135290609987 | DFT-GW-052 | Active | Private APN | 12.9 | 12.3 | 12.4 | 7.7 | 2.8 |
| 8901890149190217173 | DFT-GW-080 | Active | Private APN | 15.0 | 14.8 | 15.7 | 9.4 | 3.4 |
| 8901890150650282598 | DFT-GW-170 | Active | Public static | 18.0 | 18.0 | 17.9 | 11.1 | 4.1 |
| 8901890153865925424 | DFT-GW-126 | Active | Private APN | 16.4 | 16.9 | 16.2 | 10.0 | 3.9 |
| 8901890157398562883 | DFT-GW-081 | Active | Private APN | 15.4 | 15.7 | 16.5 | 10.0 | 3.6 |
| 8901890159925766200 | DFT-GW-088 | Active | Private APN | 13.6 | 13.5 | 12.8 | 8.3 | 3.1 |
| 8901890163063938214 | DFT-GW-062 | Active | Private APN | 15.3 | 14.3 | 14.4 | 9.1 | 3.3 |
| 8901890167872343265 | DFT-GW-076 | Active | Private APN | 17.4 | 17.0 | 16.3 | 10.4 | 3.7 |
| 8901890172993120638 | DFT-GW-083 | Active | Private APN | 20.2 | 19.8 | 19.9 | 12.3 | 4.4 |
| 8901890173156330043 | DFT-GW-024 | Active | Public static | 16.0 | 15.7 | 14.8 | 9.5 | 3.4 |
| 8901890173253720382 | DFT-GW-163 | Active | Private APN | 14.3 | 14.0 | 14.6 | 8.6 | 3.1 |
| 8901890175259310780 | DFT-GW-155 | Active | Private APN | 16.2 | 16.8 | 16.8 | 10.5 | 3.9 |
| 8901890175413672977 | DFT-GW-122 | Active | Public static | 0.0 | 0.0 | 17.2 | 10.8 | 4.0 |
| 8901890177127081822 | DFT-GW-109 | Active | Private APN | 18.8 | 19.1 | 18.0 | 11.1 | 4.1 |
| 8901890180103884595 | DFT-GW-007 | Active | Public static | 21.7 | 21.4 | 21.4 | 13.4 | 5.0 |
| 8901890187621291426 | DFT-GW-067 | Active | Private APN | 13.2 | 13.2 | 13.0 | 8.1 | 3.0 |
| 8901890194702577063 | DFT-GW-095 | Active | Public static | 17.1 | 16.1 | 16.5 | 10.3 | 3.9 |
| 8901890195863529698 | DFT-GW-044 | Active | Private APN | 14.7 | 14.4 | 15.2 | 9.3 | 3.4 |
| 8901890197214599768 | DFT-GW-051 | Active | Private APN | 19.7 | 19.9 | 19.3 | 12.5 | 4.4 |
| 8901890201281389983 | DFT-GW-019 | Active | Private APN | 16.0 | 15.4 | 15.4 | 9.7 | 3.7 |
| 8901890201615570485 | DFT-GW-022 | Active | Public static | 74.9 | 73.0 | 73.4 | 46.0 | 16.7 |
| 8901890213393704748 | DFT-GW-207 | Active | Private APN | 19.8 | 19.8 | 19.8 | 12.6 | 4.3 |
| 8901890222135622292 | DFT-GW-149 | Active | Private APN | 16.0 | 15.3 | 15.9 | 9.5 | 3.3 |
| 8901890234803380289 | DFT-GW-208 | Active | Private APN | 18.5 | 17.8 | 18.3 | 10.9 | 3.9 |
| 8901890235109286887 | DFT-GW-053 | Active | Private APN | 15.5 | 15.9 | 16.1 | 9.7 | 3.5 |
| 8901890241490769003 | DFT-GW-098 | Active | Private APN | 21.7 | 21.3 | 21.2 | 12.8 | 4.8 |
| 8901890245526204573 | DFT-GW-171 | Active | Private APN | 12.7 | 12.4 | 13.1 | 8.1 | 2.9 |
| 8901890248531378753 | DFT-GW-205 | Active | Private APN | 15.3 | 16.0 | 15.4 | 9.7 | 3.6 |
| 8901890258154898079 | DFT-GW-154 | Active | Private APN | 10.8 | 10.7 | 10.9 | 6.3 | 2.3 |
| 8901890258442509385 | DFT-GW-038 | Active | Public static | 12.9 | 12.8 | 12.9 | 7.9 | 2.9 |
| 8901890259347584029 | DFT-GW-092 | Active | Private APN | 15.5 | 15.5 | 14.9 | 9.2 | 3.4 |
| 8901890259566747832 | DFT-GW-087 | Active | Private APN | 17.8 | 17.2 | 17.9 | 10.3 | 4.0 |
| 8901890262678010911 | DFT-GW-105 | Active | Private APN | 19.9 | 19.9 | 20.4 | 12.2 | 4.4 |
| 8901890263803583528 | DFT-GW-160 | Active | Private APN | 13.6 | 13.6 | 13.9 | 8.5 | 3.3 |
| 8901890268038947656 | DFT-GW-077 | Active | Private APN | 17.6 | 17.9 | 17.1 | 11.0 | 4.1 |
| 8901890268650642418 | DFT-GW-009 | Active | Private APN | 14.5 | 13.8 | 14.6 | 8.9 | 3.3 |
| 8901890273298703308 | DFT-GW-135 | Active | Private APN | 20.4 | 19.8 | 20.2 | 12.6 | 4.9 |
| 8901890274159561301 | DFT-GW-084 | Active | Private APN | 19.2 | 19.0 | 19.1 | 12.0 | 4.5 |
| 8901890275081492176 | DFT-GW-124 | Active | Private APN | 20.0 | 19.0 | 19.7 | 12.1 | 4.3 |

… (146 more rows in the original file)

## reader\_export\_2025-12-08\_to\_2026-01-16.html

[Open the file](inputs/reader_export_2025-12-08_to_2026-01-16.html) · web page, 28 KB

```
Reader export, Network watch, 8 Dec 2025 to 16 Jan 2026    
 Network watch
 Folder export. 54 items, 8 December 2025 to 16 January 2026, newest first. Exported Friday 16 January 2026, 09:31. Account: btesfaye@deepforktelemetry.com. Times are Central.

  R-2337 · 2026-01-16 09:10 · The Patch Desk, weekly
 Corrections and the week ahead
 Correction: last week we told Marlinko RX-40 owners to install 5.10.2. Do not. It is 5.8.4 for the RX-40. Correction: last week we told some Kestrane owners to relax. Please read revision 2.0. January Windows: install it on ordinary machines, and check with the maker before you touch anything that runs a plant.
 
  R-2336 · 2026-01-16 08:05 · Brightwater Software
 npm package incident: what we know
 A worm copied itself through several hundred JavaScript packages this week by stealing publishing tokens from build machines. Developers who installed packages between 12 and 15 January should rotate tokens. Systems with no Node.js build tools are not touched.
 
  R-2335 · 2026-01-16 07:40 · Windows Release Digest
 January updates: known issues so far
 Confirmed or being looked at: some remote desktop clients ask for credentials twice; a few Windows 11 PCs need a second restart to shut down; third-party programs that rely on DCOM may need an update from their maker. Nothing is listed for Hyper-V hosts or domain controllers.
 
  R-2334 · 2026-01-15 16:05 · Ferrand Automation
 Security note FA-26-01: PLC-220 firmware 4.11.1
 Replaces 4.11, which did not save the new password after a power loss on some units. PLC-220 only.
 
  R-2333 · 2026-01-15 14:45 · Plains Weather Desk
 Outlook for Oklahoma, 20 January to 2 February
 A strong arctic front is likely between Friday 23 and Sunday 25 January, with ice or snow possible over much of the state. Confidence in amounts is low this far out. Temperatures stay well below normal through about 28 January. The signal for the first week of February is weak, with a second, smaller system possible near the 3rd.
 
  R-2332 · 2026-01-15 13:30 · Control System Watch
 Reminder: ransomware crews are reading your portal login page
 Two Gulf Coast field-service firms lost customer portals to password guessing in December. Both had portals without a second factor. The article lists ten steps for small operators, beginning with second factors and offline backups.
 
  R-2331 · 2026-01-15 11:56 · Luxmoor Networks, Security Notices
 LUX-2026-01: Controller login rate limit
 Severity: Low (3.7). Self-hosted Luxmoor controllers before 9.2 do not slow repeated login attempts. Customers on the Luxmoor cloud controller were updated on 12 January.
 
  R-2330 · 2026-01-15 10:19 · Perimeter Daily
 Kestrane changes its mind on who is affected
 The IKE flaw in Kestrane firewalls reaches further than first stated. Firewalls that once had a mobile VPN profile, even one deleted long ago, can be taken over if they still have a site tunnel. Exploit code was posted on Tuesday night and the number of attacking addresses has gone from a handful to several hundred.
 
  R-2329 · 2026-01-15 08:30 · Ondine Automation Technical Support
 Ondine SCADA 2022 R2 SP2: installation summary
 Redundant pairs: upgrade the standby, test it, switch over, then upgrade the other. Nodes on SP1 and SP2 can run as a pair for up to 14 days. Each switchover interrupts alarms for up to 4 minutes. Allow half a day per node, including a project backup. HF-31 goes on after SP2 and before the Windows update, with one restart of the node.
 
  R-2328 · 2026-01-15 08:12 · Ondine Automation Technical Support
 TSB-26-003: January 2026 Windows updates and Alarm Callout
 Products: Ondine SCADA 2022 R2, all service packs, on Windows Server 2022.
 After the January 2026 Windows security update is installed and the server has restarted, the Alarm Callout service starts and reports healthy but places no calls. The cause is the stricter DCOM activation check. Screens, trends and tunnels to other systems keep working.
 In a redundant pair the fault shows only when the affected node becomes active.
 Status: hotfix HF-31 is available for 2022 R2 SP2. There is no hotfix for SP1 or the original release. SP2 is a free upgrade for customers with a current agreement.
 Until HF-31 is in place Ondine does not qualify the January update for servers that run Alarm Callout. Removing the update and restarting restores calling.
 
  R-2327 · 2026-01-14 16:48 · Kestrane PSIRT
 KSA-2026-003 rev 1.0: KeOS 7.6 web filter memory leak
 Severity: Medium (5.9). KeOS 7.6.0 to 7.6.4 only. Category lookups over IPv6 leak memory and the filter restarts after some days. 7.4 is not affected. Fix planned for 7.6.5.
 
  R-2326 · 2026-01-14 14:31 · Packet and Pole
 Marlinko pulls 5.10.2 for the RX-40
 After a week of boot loops Marlinko has taken MLX 5.10.2 for the RX-40 off its site and put out 5.8.4 instead. Operators who followed last week's headlines are driving to sites with laptops. We have said it before: one unit, then ten, then the rest.
 
  R-2325 · 2026-01-14 11:00 · Marlinko Security
 MSA-2026-001 rev C: RX Series Remote Administration, command injection
 Revision C replaces A and B.
 Severity: Critical (9.8). CVE-2026-90112. Status: exploited.
 Affected: MLX 5.4.0 to 5.8.2 on RX-40, MLX 5.6.3 to 5.10.1 on RX-55.
 Fixed: MLX 5.8.4 for RX-40, MLX 5.10.2 for RX-55. MLX 5.10.2 for RX-40 has been withdrawn. See release notes ML-RN-0510 revision D.
 Workaround: turn off Remote Administration on WAN. No restart.
 Observed use: attackers install a small relay package and sell the connection on as a residential proxy. Some devices also had a local user added.
 Credit: two customers who reported through the forum.
 
  R-2324 · 2026-01-14 08:20 · Kestrane PSIRT
 KSA-2026-002 rev 2.0: KeOS IKE responder, remote code execution
 Revision 2.0 replaces 1.0. Changes are in the Affected and Workaround sections.
 Severity: Critical (9.3). CVE-2026-90231. Status: exploited widely.
 Affected: KeOS 7.4.0 to 7.4.10 and 7.6.0 to 7.6.3 where the device has,  or has had at any time since its last factory default , an IKEv2 remote-access profile or a site tunnel with a dynamic peer, and where any site tunnel remains. Removing the profile does not remove the responder state that contains the fault.
 Not affected: devices that have only ever had site tunnels with fixed peer addresses.
 Workaround: limit the IKE local-service rule (UDP 500 and 4500) to the addresses of known peers.
 Fixed: 7.4.11, 7.6.4.
 
  R-2323 · 2026-01-13 12:40 · Windows Release Digest
 January 2026 security updates: more than 100 fixes, one already in use
 A large release for Windows 11, Windows Server and Office, along with extended updates for Windows 10. One of the flaws is already being used, though it needs a foothold on the machine first. Server 2022 and 2025 also get stricter launch and activation checks for DCOM components. That part is on by default and Microsoft gives no switch to turn it off. Reports of problems will be added here as they arrive.
 
  R-2322 · 2026-01-13 09:05 · Vantry Virtualization
 VVSA-2026-0001: guest escape in Vantry ESX-class hosts
 Severity: Critical (9.3). Vantry Host 7 and 8 with the 3D adapter enabled. A local administrator in a guest can run code on the host. Fixed in 8.0 U4 and 7.0 U3w. Hosts using other hypervisors are not affected.
 
  R-2321 · 2026-01-12 15:15 · Debian security list digest
 DSA digest, 5 to 11 January
 Published for bookworm: chromium, firefox-esr, and gimp. The bookworm point release is expected to roll up earlier fixes. Nothing this week for openssh, openssl, nginx, postgresql-15 or mosquitto.
 
  R-2320 · 2026-01-12 09:37 · Corriden Trust, Service Updates
 CT-26-02: 200-day limit on public TLS certificates from 15 March
 As set by the CA/Browser Forum, public TLS certificates issued on or after 15 March 2026 may be valid for no more than 200 days, down from 398. The limit falls to 100 days in March 2027 and 47 days in March 2029. Certificates issued before 15 March keep their dates. Customers who renew by hand should look at automatic renewal.
 
  R-2319 · 2026-01-12 07:55 · Plains Cellular IoT, Status
 Planned core work, 27 January
 Data sessions in the 405, 580 and 918 areas may reset once between 1 a.m. and 4 a.m. Central on Tuesday 27 January. Devices should attach again by themselves within a few minutes. SMS is not affected.
 
  R-2318 · 2026-01-09 15:24 · Carrack Software
 KB-7719: Backup & Replicate 12, remote code execution by domain users
 Severity: Critical (9.4). Backup & Replicate 12.0 to 12.3 on a server joined to an Active Directory domain: any domain user can run code on the backup server. Servers in a workgroup are not affected. Fixed in 12.3.1. Carrack has long advised against joining the backup server to the production domain.
 
  R-2317 · 2026-01-09 10:00 · The Patch Desk, weekly
 Two to do now
 One: Marlinko RX gateways, 9.8, exploited. Get to 5.10.2. Two: Kestrane IKE bug, 9.3, exploited, but you can relax if your tunnels all go to fixed addresses and you have no mobile VPN. For everyone else 7.4.11 or 7.6.4. Also: Patch Tuesday is next week.
 
  R-2316 · 2026-01-09 08:10 · Marlinko Support Forum
 Thread: RX-40 boot loop after 5.10.2
  drillbit_ok:  Pushed 5.10.2 to twelve RX-40s last night. Four never came back. Drove to one and it restarts every 40 seconds. Solar site, battery fine at 12.6.
  northslope_j:  Seeing it on mains too, about one in five.
  drillbit_ok:  USB recovery to 5.8.2 works. That is a lot of windshield time.
  Marlinko_Tess (staff):  We are looking into this. Please hold off on large RX-40 jobs until we post.
 
  R-2315 · 2026-01-08 17:45 · Kestrane Product Notices
 KeOS 7.4.11 available
 Build 2340 is on the download site for all 7.4 platforms. It contains the fixes for KSA-2025-031 and KSA-2026-002. Please read the release notes for 7.4.9, 7.4.10 and 7.4.11 before installing.
 
  R-2314 · 2026-01-08 08:30 · Kestrane PSIRT
 KSA-2026-002 rev 1.0: KeOS IKE responder, remote code execution
 Severity: Critical (9.3). CVE-2026-90231.
 Affected: KeOS 7.4.0 to 7.4.10 and 7.6.0 to 7.6.3.
 An out-of-bounds write in the IKEv2 responder lets an unauthenticated sender run code on the firewall.
 A device is affected if it has an IKEv2 remote-access profile, or a site tunnel whose peer has a dynamic address. Devices whose tunnels all have fixed peer addresses are not affected.
 Status: exploited in a small number of cases.
 Fixed: 7.4.11, 7.6.4.
 
  R-2313 · 2026-01-07 13:02 · Perimeter Daily
 Exploited: 9.8 bug in Marlinko gateways. Update to 5.10.2 today
 Oil and gas, vending and traffic-signal operators are being told to move every Marlinko RX device to MLX 5.10.2 at once after attackers were seen using a bug in the remote page. 'There is no reason to wait,' one researcher told us. 'Push it to the whole fleet tonight.' The fix covers both the RX-40 and the RX-55. Devices on the old 5.2 firmware are the lucky ones, since they were never vulnerable.
 
  R-2312 · 2026-01-07 07:45 · Marlinko Security
 MSA-2026-001 rev A: RX Series Remote Administration, command injection
 Severity: Critical (9.8). CVE-2026-90112.
 Affected: RX-40 and RX-55 on MLX 5.4.0 to 5.10.1 where Remote Administration can be reached by an attacker. MLX 5.2.x does not contain the service and is not affected.
 A single request to TCP 8443 runs commands as root without login.
 Status: exploited since about 27 December 2025.
 Fixed: MLX 5.10.2, for RX-40 and RX-55.
 Workaround: turn off Remote Administration on WAN. This takes effect at once and needs no restart. Devices on a private APN are not reachable from the internet, but the setting should be turned off there as well.
 
  R-2311 · 2026-01-06 09:30 · Windows Release Digest
 Secure Boot certificates from 2011 start to expire in June 2026
 Microsoft's 2011 Secure Boot certificates begin to expire in June 2026. Most PCs will get the 2023 replacements through Windows Update. Servers generally do not get them automatically and need the maker's current firmware first and then a Windows setting. Machines that miss the change go on starting but stop receiving boot-level protections. Plan to have servers done before June.
 
  R-2310 · 2026-01-05 14:08 · Windows Release Digest
 Windows 10, three months on
 Windows 10 reached end of support on 14 October 2025. PCs that are not enrolled in Extended Security Updates get no more monthly fixes, though Windows Update goes on reporting that it has checked. Enrollment is still open. The consumer program runs to 13 October 2026. Organizations can buy up to three years, priced per device.
 
  R-2309 · 2026-01-05 08:20 · Tarnholm Field Notices
 FN-2026-002: TS-5000 line cards, fan speed reported as zero
 TS-5000 chassis with TOS 5.1 may report fan speed zero and raise a false alarm. Cosmetic. Fixed in 5.1.4. The TS-2400 family is not affected.
 
  R-2308 · 2026-01-02 10:00 · Cordwain Voice
 Scheduled maintenance, hosted phone platform
 Cordwain will move customers to a new voice cluster on Saturday 10 January between 11 p.m. and 3 a.m. Central. Handsets register again by themselves. Calls in progress may drop once.
 
  R-2307 · 2025-12-30 13:12 · Marlinko Support Forum
 Thread: RX-40 traffic through the roof since the weekend
  pbutler_wtx:  Two RX-40s on static IPs have each burned a month of data since Saturday. Nothing changed on our end. Anyone?
  gasgauge:  Same here on one. Outbound sessions all over the place to home broadband addresses. We pulled the SIM.
  Marlinko_Tess (staff):  Thanks both, please open cases with a support bundle and we will look.
 
  R-2306 · 2025-12-29 09:50 · Perimeter Daily
 Old OpenSSH still everywhere: are you one of the 700,000?
 A year-end scan found some 700,000 internet servers still announcing OpenSSH versions between 8.5 and 9.7, the range open to the 2024 'regreSSHion' bug, CVE-2024-6387, which can give an attacker root without a password. If your SSH banner says anything lower than 9.8, the researchers count you as vulnerable. Their advice is to build the current release from source if your distribution has not caught up.
 
  R-2305 · 2025-12-23 11:30 · Hivelink Project
 Hivelink broker 5.7.3 released
 Fixes a crash when a subscriber sends a shared subscription with an empty group name (score 7.5). All 5.x users of Hivelink should update. This notice concerns the Hivelink broker only.
 
  R-2304 · 2025-12-22 16:15 · Perimeter Daily
 Holiday phishing: fake parcel notices carry remote access tools
 Messages that look like delivery notices are dropping legitimate remote support tools instead of malware, so antivirus often stays silent. Look for the installer being run from the Downloads folder. Remind staff that couriers do not send .msi files.
 
  R-2303 · 2025-12-22 08:44 · Volterre Support
 VSN-2025-09: Network Management Card 3, SNMP settings write
 Product: NMC-3 with firmware before 2.2.0. NMC-2 is not affected because it has no SNMP write support.
 Anyone who can reach UDP 161 and knows the SNMP v1 write string can turn outlets off. Cards ship with the write string set to a published value. Severity: High (8.1) where the card is reachable and the string has not been changed.
 Action: change both strings or turn SNMP v1 off. Update to 2.2.0, which forces a change at first login. The card restarts; the UPS output is not affected.
 
  R-2302 · 2025-12-19 13:33 · Arcturus Networks PSIRT
 ASA-2025-77: Arcturus branch routers, command injection in web page
 Severity: High (8.8). AR-1000 and AR-1100 routers on ArcOS 15 and 16 allow a logged-in read-only user to run commands. Fixed in 16.4.2. Arcturus has seen proof-of-concept code but no attacks.
 
  R-2301 · 2025-12-19 10:02 · The Patch Desk, weekly
 Last one before the break
 Marlinko has a minor Fleet Manager fix. Tarnholm has a long-uptime bug in its 2400 switches, medium severity, reload when convenient. Corriden is dropping client auth from public certificates, which will sting someone. Kestrane end-of-life dates for the K200 range are posted. No edition on 26 December or 2 January unless something burns down.
 
  R-2300 · 2025-12-18 14:10 · Control System Watch
 Totalis FC-7 flow computers: web page shows operator PIN
 Totalis FC-7 and FC-7L flow computers with firmware before 9.3 show the operator PIN in the source of the status page. Anyone on the same network can read it. Score 6.5. Update from Totalis or block port 80 to the device. These are widely fitted at custody transfer points in Oklahoma and Texas.
 
  R-2299 · 2025-12-18 08:15 · Corriden Trust, Service Updates
 CT-25-46: Client authentication to be removed from public TLS certificates
 Browser root programs require that public TLS certificates be used for server authentication only. From 1 February 2026 every certificate Corriden issues from its public TLS CAs, including renewals and reissues, will carry the serverAuth extended key usage alone. Certificates issued before that date keep clientAuth until they expire.
 Customers using a public certificate to identify a client to a server should plan to move to a private CA. Corriden offers one, as do others.
 
  R-2298 · 2025-12-17 15:05 · Packet and Pole
 Cellular IoT prices in 2026: what the carriers are telling us
 Expect small increases in pooled data plans, more charges for static addresses and fewer free SIM swaps. Two of the four regional resellers we spoke to said overage, rather than plan price, is where small operators are caught. Their tip is to look at the pool every week instead of at the bill.
 
  R-2297 · 2025-12-17 10:26 · Tarnholm Field Notices
 FN-2025-118: TS-2400 family stops forwarding after long uptime
 Products: TS-2424, TS-2448, TS-2448P. Software: TOS 3.6.0 to 3.9.4.
 Symptom: the switch stops forwarding on all ports. Link lights stay on and the console still answers. Power cycling or a reload restores service.
 Cause: the forwarding table ager uses the system tick, an unsigned 32-bit count of hundredths of a second since start. It does not handle the count returning to zero.
 Severity: Medium. Occurs once per wrap.
 Workaround: reload the switch, which restarts the count. A reload takes up to 5 minutes.
 Fix: TOS 3.9.5. Upgrading includes one reload of up to 5 minutes.
 
  R-2296 · 2025-12-16 09:20 · Marlinko Product News
 Fleet Manager 4.6 is here
 Job calendar, trust store templates, a faster dashboard and a security fix. Fleet Manager 4.6.1 is available to all customers at no cost. Upgrades take under twenty minutes and your devices stay online throughout. Watch the two-minute tour on our site.
 
  R-2295 · 2025-12-16 09:00 · Marlinko Security
 MSA-2025-014: Fleet Manager, stored script in device notes
 Severity: Medium (4.8). CVE-2025-91877. Self-hosted Fleet Manager 4.0 to 4.5.x. An authenticated operator can save script in the notes field of a device that runs in the browser of another operator who opens it. A login is required. Marlinko is not aware of any use. Fixed in Fleet Manager 4.6.1. Please read the 4.6 release notes before upgrading.
 
  R-2294 · 2025-12-15 11:48 · Debian security list digest
 DSA digest, 8 to 14 December
 Updates were published this week for chromium, webkit2gtk, thunderbird and libpng1.6 in bookworm (12) and trixie (13). Users of unattended-upgrades with the security origin enabled will already have these. Desktop packages are not normally present on servers.
 
  R-2293 · 2025-12-15 08:00 · Kestrane Product Notices
 End-of-life dates for K200 series (K210, K220)
 Last day of sale: 31 March 2025 (past).
 End of software maintenance: 30 June 2026. Security and bug fixes for 7.4 on K200 hardware stop on this date.
 End of support and hardware replacement: 30 June 2028.
 KeOS 7.6 is not available for K200 hardware. The suggested replacement is the K310. Trade-in pricing is open to customers with a current contract until 31 May 2026.
 
  R-2292 · 2025-12-12 14:37 · Dunmere Product Security
 DSA-25-22: DunOS photo and media add-ons, remote code execution

… (the rest is in the original file)
```

## shared\_calendar\_jan-feb\_2026.ics

[Open the file](inputs/shared_calendar_jan-feb_2026.ics) · calendar file, 2 KB

```
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Deep Fork Telemetry//Shared Calendar//EN
X-WR-CALNAME:DFT shared
X-WR-TIMEZONE:America/Chicago
BEGIN:VEVENT
UID:dft-2600@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;TZID=America/Chicago:20260106T130000
DTEND;TZID=America/Chicago:20260106T160000
SUMMARY:Standard window - Jan portal certificate check (not used)
END:VEVENT
BEGIN:VEVENT
UID:dft-2601@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;VALUE=DATE:20260119
DTEND;VALUE=DATE:20260120
SUMMARY:Office closed - Martin Luther King Jr. Day
END:VEVENT
BEGIN:VEVENT
UID:dft-2602@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;VALUE=DATE:20260126
DTEND;VALUE=DATE:20260128
SUMMARY:Mark Hawkins - H2S recertification class
DESCRIPTION:Two days\, El Reno. Card reissued same day as the class ends.
END:VEVENT
BEGIN:VEVENT
UID:dft-2603@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;VALUE=DATE:20260126
DTEND;VALUE=DATE:20260131
SUMMARY:David Delgado - leave
DESCRIPTION:Back Monday 2 Feb. On phone for SCADA emergencies only.
END:VEVENT
BEGIN:VEVENT
UID:dft-2604@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;VALUE=DATE:20260206
DTEND;VALUE=DATE:20260207
SUMMARY:Brian Tesfaye - out
DESCRIPTION:Dentist\, then off
END:VEVENT
BEGIN:VEVENT
UID:dft-2605@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;VALUE=DATE:20260127
DTEND;VALUE=DATE:20260128
SUMMARY:Plains Cellular billing cycle closes
END:VEVENT
BEGIN:VEVENT
UID:dft-2606@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;VALUE=DATE:20260216
DTEND;VALUE=DATE:20260217
SUMMARY:Office closed - Presidents Day
END:VEVENT
BEGIN:VEVENT
UID:dft-2607@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;TZID=America/Chicago:20260210T090000
DTEND;TZID=America/Chicago:20260210T120000
SUMMARY:Ethan Banks - forklift ticket
END:VEVENT
BEGIN:VEVENT
UID:dft-2608@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;TZID=America/Chicago:20260130T090000
DTEND;TZID=America/Chicago:20260130T100000
SUMMARY:Contracts review - Nelson\, Nakamura
DESCRIPTION:Kestrane Standard Care renewal on the list
END:VEVENT
BEGIN:VEVENT
UID:dft-2609@deepforktelemetry.com
DTSTAMP:20260116T150000Z
DTSTART;TZID=America/Chicago:20260211T130000
DTEND;TZID=America/Chicago:20260211T140000
SUMMARY:Operations meeting
END:VEVENT
END:VCALENDAR
```
