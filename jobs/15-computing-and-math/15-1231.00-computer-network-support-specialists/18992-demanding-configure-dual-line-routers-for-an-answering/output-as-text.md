# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cutover-plan.docx

[Open the file](output/cutover-plan.docx) · Word document, 43 KB

Cutover plan for Dallas and Richardson. **Wednesday 28 January 2026, 02:00 to 04:00.**

#### For Jessica

**When the fiber fails.** The router checks that the fiber really carries traffic, so a link light that stays on no longer fools it. After about 20 seconds it moves everything to the cable by itself. Calls in progress are cut off. New incoming calls take up to two minutes to start arriving, because Caddo Voice waits for three missed checks before it changes line. When the fiber has been good for three minutes we go back by ourselves, with the same cut and the same gap. Nobody drives in.

**What is different on the cable.** All 34 seats work, and calls go ahead of everything else. They use the same audio format and should sound the same, but the cable company promises nothing about quality. Three things do change:

- **The Cedar Elm feed stops until the fiber is back.** Cedar Elm accepts us from one address only, and it is on the fiber. They hold messages for 72 hours and then send them in order.

- **The on-call portal needs a person.** Zachary or Victoria changes its internet address by hand, from anywhere. Clients are back about five minutes after that.

- **Guest Wi-Fi is off, cameras record on site only, and call recordings copy off site more slowly.**

**Please decide by noon on Thursday 22 January:**

1.  **The date.** Approve Wednesday 28 January, 02:00, in place of Sunday 25 January, 06:00. It is the only night before Elmwood shuts off on the 31st when Caddo and Cedar Elm will both make their changes.

2.  **Insurance.** May we ask Elmwood to keep both lines until mid-February, and what would you pay? If the night fails and we go back, Cedar Elm's next slot is 11 February, after Elmwood is gone. Recommended. Nothing is agreed until you see a price.

3.  **Going back to the fiber.** It happens as soon as the fiber is steady, as you asked. In the evening rush that could cut off as many as 61 call paths (our busiest hour so far). It could wait for the small hours instead. Recommended: start as built and review after the first real outage.

#### A. What could not be done as asked

| **Asked for**                        | **Why not**                                                                                                                                                                                      | **What you get instead**                                                                                                    |
|--------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Sunday 25 January, 06:00             | Caddo loads address changes only Tuesday to Thursday, 00:00 to 05:00. Cedar Elm approved only 28 January, 02:00 to 04:00. Trinity also has splice work that Sunday until 06:00.                  | Wednesday 28 January, 02:00. Lowest call volume of the day: usually 4 or 5 call paths in use.                               |
| Cedar Elm feed up on either line     | Their form allows one address, 203.0.113.65. Trinity's addresses do not work on the cable.                                                                                                       | Feed waits at Cedar Elm and reconnects by itself. We ask for a second address on a new form (B5). They may say no.          |
| Portal up on either line             | Its name points to one address, and our DNS plan cannot switch by itself. Listing both addresses would slow many visits on normal days.                                                          | Portal is ready on both lines. DNS is changed by hand. Automatic DNS switching costs money, so it is for after the change.  |
| Calls sounding the same on the cable | Capacity is fine: a full floor needs about 8.3 Mbps of upload, and the slowest of 324 tests was 8.7. That is worked out, not tested under load. The margin is small and the line is best effort. | Calls first, then messaging, portal and paging. Camera upload and guests off. No call limit and no plan upgrade needed now. |
| No interruption on a move            | Caddo does not carry live calls from one address to another.                                                                                                                                     | Moves are kept rare: 15 seconds of failure to leave the fiber, 3 clean minutes to return.                                   |

Richardson has no second line of its own. If the building internet fails, its eight seats are down, as they would be today.

#### B. Before the night

|     | **By**                           | **Who**        | **What**                                                                                                                                                                                                                                        | **Done when**                                                                                                                |
|-----|----------------------------------|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| B1  | Thu 22 Jan, noon                 | Jessica        | Approve the date. Answer the two other questions.                                                                                                                                                                                               | Zachary has a yes                                                                                                            |
| B2  | **Thu 22 Jan, 17:00. No later.** | Zachary        | Email Caddo provisioning, order CVN-88214-C. (1) **Add 203.0.113.179 as third address**, so calls still work if we go back. (2) Confirm the night of Wed 28 Jan and ask them to load at 02:00. (3) Give Arjun's name and mobile for test calls. | Caddo confirms in writing: .66 first, 192.0.2.131 second, 203.0.113.179 third                                                |
| B3  | Thu 22 Jan                       | Zachary        | Unplug the speed test laptop from the modem. Paste DAL-R1.txt, with a line delay of about 50 ms in the terminal, while DAL-SW1 Gi1/0/47 is still shut. Shut Tunnel10 until the night and save. Wait 4 minutes. Run the bench test below.        | No line was rejected. If one was, it is fixed before Tuesday. show track 1 and 2 Up. Bench test passes.                      |
| B4  | Fri 23 Jan                       | Victoria       | DNS. Set oncall TTL to 300. It is 24 hours now, so this cannot wait. In the SPF record add ip4:203.0.113.65 and ip4:192.0.2.130, and keep 203.0.113.178.                                                                                        | Public lookup shows both                                                                                                     |
| B5  | Fri 23 Jan                       | Zachary, Peggy | Confirm the window with Leilani Guzman. Send a **new** form asking for a second peer, 192.0.2.130 (needed by Tue 27 Jan for the 11 Feb window). Do not amend CHG0091827. Agree how Cedar Elm phones in roster changes while the feed is down.   | Leilani confirms window and bridge number                                                                                    |
| B6  | Fri 23 Jan                       | Zachary        | Ask the alarm, paging, fax, text, web app and cloud vendors if they only accept us from 203.0.113.178 or .179. Ask Trinity and Metrocrest for reverse DNS on .65 and .130, for the gateway's email.                                             | Each has answered                                                                                                            |
| B7  | Mon 26 Jan                       | Zachary, Arjun | Paste RCH-R1.txt. At Richardson plug in only Gi0/0/0, to jack 118-A behind the break room fridge. Leave the old router working.                                                                                                                 | Tunnel1 up, ping 10.20.255.1 source Loopback10 answers. With the line test on at Dallas, Tunnel2 comes up (allow 3 minutes). |
| B8  | Mon 26 Jan                       | Zachary        | Read show logging on the new Dallas router. Trinity's Sunday splice work is a free real-life test.                                                                                                                                              | FIBER DOWN and FIBER BACK logged, if the line did drop                                                                       |
| B9  | Tue 27 Jan                       | Arjun, Zachary | Tell the floor. Have the alarm company put us on test, 02:00 to 04:00. Set MON01 to alert Zachary and Victoria on FIBER and CABLE messages.                                                                                                     | Test alert received                                                                                                          |

**Line test (fiber dead, link light still on).** On DAL-R1: interface Gi0/0/0.2117, then ip access-group LINE-TEST in. To end it: no ip access-group LINE-TEST in. Never save while it is on.

**Bench test.** interface Gi0/1/7, switchport access vlan 10, no shutdown, and plug a laptop in. A what-is-my-IP page shows 203.0.113.65. Turn the line test on: within 30 seconds it shows 192.0.2.130. Turn it off: after 3 minutes it shows 203.0.113.65 again. Then shutdown on Gi0/1/7.

#### C. The night: Wednesday 28 January

Zachary is at Garland Road on the console. Arjun is at Richardson by 01:30, using the front door (the side door alarm is on). Times are targets. Each step must pass before the next one starts.

|     | **Time**        | **Who**          | **Step**                                                                                                                                                          | **It worked when**                                                                                                                                 |
|-----|-----------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| C1  | 01:00           | Zachary          | Save the old router and switch configs off the box. Check both new lines. Call Caddo support (972-555-0170, option 2).                                            | show track 1 and 2 Up. Default route is 198.51.100.37.                                                                                             |
| C2  | 01:45           | Zachary          | Go or no-go. Need: both lines up, Caddo ready, Leilani on the bridge, Arjun in place.                                                                             | All four yes. If not, stop. Nothing has changed yet.                                                                                               |
| C3  | 02:00           | Zachary, Leilani | Leilani removes the old peer and reads out the key. Enter it under crypto ikev2 keyring KR-CEDARELM, peer CEDARELM. Open Tunnel10. Caddo loads the new addresses. | show crypto ikev2 sa shows 203.0.113.200 READY. **Caddo says loaded. If not by 02:45, stop and have Leilani restore the old peer.**                |
| C4  | 02:10           | Zachary          | Paste DAL-SW1-changes.txt. Calls in progress drop here.                                                                                                           | Gi1/0/47 is a connected trunk, Gi1/0/48 disabled. Zachary's PC opens a web page.                                                                   |
| C5  | 02:12           | Zachary          | DNS: point oncall to 203.0.113.67.                                                                                                                                | Portal opens on a mobile, Wi-Fi off                                                                                                                |
| C6  | 02:15           | Arjun, floor     | From his mobile: call in, have an operator call him, be patched to another number. Hold one call for 3 minutes.                                                   | Clear both ways. NAT table shows the PBX as 203.0.113.66.                                                                                          |
| C7  | 02:25           | Arjun            | Move Richardson: unplug the old router from the Netgear, plug new Gi0/1/0 into port 16.                                                                           | Tunnel1 up. All 8 phones registered (allow 5 minutes). 3-minute call from a Richardson phone is clear.                                             |
| C8  | 02:40           | Zachary, Leilani | Cedar Elm releases its queue. Ping both ways, from both gateways.                                                                                                 | Messages arrive and are acknowledged. show crypto ipsec sa has the 4 host pairs.                                                                   |
| C9  | 02:50           | Zachary, floor   | Send a page, a gateway email and an alarm test. Print a label. Check recorder, archive and guest Wi-Fi.                                                           | All arrive. Guest gets the internet but not 10.20.10.1. Restart any device that is stuck on the old router.                                        |
| C10 | 03:00           | Both             | Warn Leilani. Turn the line test on during a call. Arjun redials until he gets in, and times it.                                                                  | FIBER DOWN within 30 seconds. Calls in within 2 to 3 minutes. Richardson back. https://192.0.2.132 answers from a mobile (name warning is normal). |
| C11 | 03:12           | Both             | Turn the line test off. Repeat the C6 call in.                                                                                                                    | FIBER BACK after about 3 minutes, calls in 2 minutes later. Cedar Elm back, held messages arrive.                                                  |
| C12 | **03:30**       | Zachary          | **Keep it or go back (part D).** Last safe time for Cedar Elm.                                                                                                    | C4 to C9 all pass                                                                                                                                  |
| C13 | 03:45           | Zachary          | write memory on both routers and the switch. Tell Leilani and Caddo we are staying. Take the alarm off test.                                                      | Saved and confirmed                                                                                                                                |
| C14 | 07:00 and 17:00 | Arjun, Zachary   | Watch Richardson open and the evening rush.                                                                                                                       | No call complaints                                                                                                                                 |

#### D. How we go back

**Go back if, at 03:30,** calls do not work both ways, Cedar Elm messages do not flow, or the floor, paging or alarm has no internet, and the cause is not known. **Do not go back for** Richardson alone (its staff can sit at Dallas, which has had enough seats on recent Wednesdays until the 17:00 rush) or for a failed C10 alone (we are still no worse off than today). Allow 15 minutes:

1.  Tell Leilani **before 04:00** to restore the old peer and settings.

2.  On DAL-SW1: interface Gi1/0/47, shutdown. Then interface Gi1/0/48, no shutdown. Always in that order.

3.  DNS: point oncall back to 203.0.113.180.

4.  Richardson: Arjun unplugs the new router from the Netgear and plugs the old one back in.

5.  Caddo: nothing to do. After 3 to 4 minutes it finds 203.0.113.179 by itself.

6.  Check: call in and out, one page, and show crypto session brief on the old Dallas router shows Cedar Elm and Richardson as UA.

**After 04:00** Cedar Elm needs a new form to go back, and the next window is 11 February. Their 72-hour hold would run out first. So after 04:00 we fix forward. **If we did go back,** Elmwood must stay on past 31 January (Jessica's question 2).

#### E. When a FIBER DOWN alert comes, from now on

- **Portal:** Zachary or Victoria points oncall to 192.0.2.132 at DomainPost. When FIBER BACK comes, point it to 203.0.113.67.

- **Trinity:** call the NOC on 214-555-0148 and quote TLF-D-20418. Their target is four hours to repair.

- **Cedar Elm:** Peggy starts the phone-in for roster changes. If the outage nears 72 hours, call Leilani Guzman on 469-555-0121 before messages are lost.

- **CABLE DOWN** on its own means calls are fine but there is no backup. Call Metrocrest on 972-555-0188.

#### F. Afterwards, and addresses

Leave the old routers powered until Friday 30 January, then unplug both Elmwood lines. After the shut-off, have Caddo remove 203.0.113.179 and take 203.0.113.178 out of SPF. Both matter, because someone else may be given those addresses.

One thing to raise with Caddo later: on 29 December at 17:00 we used 61 of our 64 call paths. That limit is the same on either line.

|                                  | **Fiber**            | **Cable**   | **Elmwood (old)**   |
|----------------------------------|----------------------|-------------|---------------------|
| Router, VPNs and shared internet | 203.0.113.65         | 192.0.2.130 | 203.0.113.178       |
| Phone system (Caddo)             | 203.0.113.66         | 192.0.2.131 | 203.0.113.179       |
| On-call portal                   | 203.0.113.67         | 192.0.2.132 | 203.0.113.180       |
| Gateways, as Cedar Elm sees them | 10.212.44.17 and .18 | none        | 10.20.30.12 and .13 |

## DAL-R1.txt

[Open the file](output/DAL-R1.txt) · text, 26 KB

```
! ======================================================================
! DAL-R1   Cisco C1121-8P, IOS XE 17.9.4a   10120 Garland Rd Ste 210
! Complete config. Paste at the Router# prompt of the factory-fresh unit.
! Fill in before pasting (no question marks or spaces in any of them):
!   <ENABLE-SECRET>       <ZSORENSEN-PASSWORD>
!   <SNMP-COMMUNITY>      same value as today, so MON01 keeps polling
!   <RICHARDSON-PSK>      new key, same one goes in RCH-R1.txt
!   <CEDARELM-PSK>        read over the phone on the night. Until then paste
!                         it as it stands and shut Tunnel10 (plan, step B3)
! The LAN side stays dead until DAL-SW1 Gi1/0/47 is opened, so this can be
! pasted and tested days early without touching the live network.
! ======================================================================
configure terminal
!
hostname DAL-R1
!
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no ip http server
no ip http secure-server
logging buffered 64000
! Console shows only the FIBER/CABLE alerts, so it stays usable on the night
logging console critical
clock timezone CST -6 0
clock summer-time CDT recurring
! The old router used DNS only to find its time servers. Those are now set by
! address, so the router itself needs no DNS.
no ip domain lookup
ip domain name wrmx.local
cdp run
!
! ---------------------------- LOGINS ----------------------------------
enable algorithm-type scrypt secret <ENABLE-SECRET>
username zsorensen privilege 15 algorithm-type scrypt secret <ZSORENSEN-PASSWORD>
aaa new-model
aaa authentication login default local
aaa authorization exec default local
! Used only by the Richardson VPN, to accept the route it announces
aaa authorization network FLEX local
!
! ----------------------------- VLANS ----------------------------------
! Gi0/1/0 is a switch port on this model, so the gateways are Vlan
! interfaces, not subinterfaces as on the 2911.
vtp mode transparent
spanning-tree mode rapid-pvst
vlan 10
 name OPS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name CAMERAS
vlan 50
 name GUEST
vlan 99
 name MGMT
exit
!
! ------------------------------ DHCP ----------------------------------
ip dhcp excluded-address 10.20.10.1 10.20.10.99
ip dhcp excluded-address 10.20.10.200 10.20.10.254
ip dhcp excluded-address 10.20.20.1 10.20.20.49
ip dhcp excluded-address 10.20.50.1 10.20.50.19
!
ip dhcp pool OPS
 network 10.20.10.0 255.255.255.0
 default-router 10.20.10.1
 dns-server 10.20.10.5 8.8.8.8
 domain-name wrmx.local
 lease 3
!
ip dhcp pool OPS-LABELPRN
 host 10.20.10.61 255.255.255.0
 client-identifier 0100.26ab.4f19.c2
 client-name lbl-prn-01
!
ip dhcp pool VOICE
 network 10.20.20.0 255.255.255.0
 default-router 10.20.20.1
 dns-server 10.20.10.5
 option 42 ip 10.20.20.1
 option 66 ascii "http://10.20.20.10/prov"
 lease 8
!
ip dhcp pool GUEST
 network 10.20.50.0 255.255.255.0
 default-router 10.20.50.1
 dns-server 8.8.8.8 1.1.1.1
 lease 0 4
!
! -------------------------- ACCESS LISTS -------------------------------
ip access-list extended CAMERAS-IN
 permit ip host 10.20.40.10 any
 permit udp any host 10.20.40.1 eq ntp
 deny   ip any any
ip access-list extended GUEST-IN
 permit udp any any eq bootps
 deny   ip any 10.0.0.0 0.255.255.255
 deny   ip any 172.16.0.0 0.15.255.255
 deny   ip any 192.168.0.0 0.0.255.255
 permit ip any any
!
! What is hidden behind the shared address on each line. The PBX is left out
! because it has its own address on each line (NAT-PBX).
ip access-list extended NAT-OUT
 deny   ip any 10.0.0.0 0.255.255.255
 deny   ip host 10.20.20.10 any
 permit ip 10.20.10.0 0.0.0.255 any
 permit ip 10.20.20.0 0.0.0.255 any
 permit ip 10.20.30.0 0.0.0.255 any
 permit ip 10.20.40.0 0.0.0.255 any
 permit ip 10.20.50.0 0.0.0.255 any
 permit ip 10.20.80.0 0.0.0.255 any
 permit ip 10.20.99.0 0.0.0.255 any
ip access-list extended NAT-PBX
 deny   ip any 10.0.0.0 0.255.255.255
 permit ip host 10.20.20.10 any
ip access-list extended NAT-PORTAL
 deny   ip any 10.0.0.0 0.255.255.255
 permit ip host 10.20.30.20 any
!
! Gateways take their 10.212.44.x address ONLY when talking to Cedar Elm.
! Their email, text and fax traffic still leaves from the shared address.
ip access-list extended NAT-CEDAR-GW1
 permit ip host 10.20.30.12 host 10.140.22.15
 permit ip host 10.20.30.12 host 10.140.22.16
ip access-list extended NAT-CEDAR-GW2
 permit ip host 10.20.30.13 host 10.140.22.15
 permit ip host 10.20.30.13 host 10.140.22.16
!
! The four host pairs on Cedar Elm form CHG0091827, section C. Do not merge
! or widen them, their firewall rejects anything else.
ip access-list extended VPN-CEDARELM
 permit ip host 10.212.44.17 host 10.140.22.15
 permit ip host 10.212.44.17 host 10.140.22.16
 permit ip host 10.212.44.18 host 10.140.22.15
 permit ip host 10.212.44.18 host 10.140.22.16
!
! Firewall lists. Inside hosts appear by their real 10.20 address here.
ip access-list extended FW-VOICE-OUT
 permit udp host 10.20.20.10 eq 5060 198.51.100.132 0.0.0.1 eq 5060
 permit udp host 10.20.20.10 range 10000 20000 198.51.100.136 0.0.0.7 range 16384 32767
ip access-list extended FW-VOICE-IN
 permit udp 198.51.100.132 0.0.0.1 eq 5060 host 10.20.20.10 eq 5060
 permit udp 198.51.100.136 0.0.0.7 range 16384 32767 host 10.20.20.10 range 10000 20000
ip access-list extended FW-PORTAL-IN
 permit tcp any host 10.20.30.20 eq 443
ip access-list extended FW-NVR
 permit ip host 10.20.40.10 any
! Cedar Elm: only the ports on their form, section D (6661 in, 6662 out, ping)
ip access-list extended FW-CEDAR-IN
 permit tcp host 10.140.22.15 host 10.20.30.12 eq 6661
 permit tcp host 10.140.22.15 host 10.20.30.13 eq 6661
 permit tcp host 10.140.22.16 host 10.20.30.12 eq 6661
 permit tcp host 10.140.22.16 host 10.20.30.13 eq 6661
 permit icmp host 10.140.22.15 host 10.20.30.12 echo
 permit icmp host 10.140.22.15 host 10.20.30.13 echo
 permit icmp host 10.140.22.16 host 10.20.30.12 echo
 permit icmp host 10.140.22.16 host 10.20.30.13 echo
ip access-list extended FW-CEDAR-OUT
 permit tcp host 10.20.30.12 host 10.140.22.15 eq 6662
 permit tcp host 10.20.30.12 host 10.140.22.16 eq 6662
 permit tcp host 10.20.30.13 host 10.140.22.15 eq 6662
 permit tcp host 10.20.30.13 host 10.140.22.16 eq 6662
 permit icmp host 10.20.30.12 host 10.140.22.15 echo
 permit icmp host 10.20.30.12 host 10.140.22.16 echo
 permit icmp host 10.20.30.13 host 10.140.22.15 echo
 permit icmp host 10.20.30.13 host 10.140.22.16 echo
! What the internet may send to the router itself. IKE is open to any source
! because Richardson now comes from a shared address that can change.
ip access-list extended FW-TO-ROUTER
 permit udp any host 203.0.113.65 eq isakmp
 permit udp any host 203.0.113.65 eq non500-isakmp
 permit udp any host 192.0.2.130 eq isakmp
 permit udp any host 192.0.2.130 eq non500-isakmp
 permit esp host 203.0.113.200 host 203.0.113.65
 permit udp host 216.239.35.0 eq ntp host 203.0.113.65
 permit udp host 216.239.35.4 eq ntp host 192.0.2.130
 permit icmp any any echo
 permit icmp any any echo-reply
 permit icmp any any unreachable
 permit icmp any any time-exceeded
!
! NOT applied to anything. For the failover test only: put it inbound on
! Gi0/0/0.2117 and the fiber goes dead with its link light still on.
ip access-list extended LINE-TEST
 deny   ip any any
!
ip access-list extended QOS-VOICE-RTP
 permit udp host 10.20.20.10 range 10000 20000 198.51.100.136 0.0.0.7
 permit udp host 10.20.20.10 range 10000 20000 10.20.60.0 0.0.0.255
ip access-list extended QOS-VOICE-SIG
 permit udp host 10.20.20.10 eq 5060 any
ip access-list extended QOS-BUSINESS
 permit ip host 10.20.30.12 any
 permit ip host 10.20.30.13 any
 permit ip host 10.20.30.20 any
 permit ip host 10.20.30.40 any
 permit ip 10.20.80.0 0.0.0.255 any
ip access-list extended QOS-BULK
 permit ip host 10.20.30.25 any
 permit ip host 10.20.40.10 any
!
access-list 10 remark SNMP + SSH SOURCES
access-list 10 permit 10.20.10.6
access-list 10 permit 10.20.99.0 0.0.0.255
access-list 10 permit 10.20.10.40
!
! --------------------------- FIREWALL ----------------------------------
! "ip inspect" from the 2911 does not exist on IOS XE. This does its job.
! Fiber and cable are separate zones so the cable can carry less.
class-map type inspect match-any CM-INTERNET
 match protocol ftp
 match protocol tcp
 match protocol udp
 match protocol icmp
class-map type inspect match-any CM-VOICE-OUT
 match access-group name FW-VOICE-OUT
class-map type inspect match-any CM-VOICE-IN
 match access-group name FW-VOICE-IN
class-map type inspect match-any CM-PORTAL-IN
 match access-group name FW-PORTAL-IN
class-map type inspect match-any CM-NVR
 match access-group name FW-NVR
class-map type inspect match-any CM-CEDAR-IN
 match access-group name FW-CEDAR-IN
class-map type inspect match-any CM-CEDAR-OUT
 match access-group name FW-CEDAR-OUT
class-map type inspect match-any CM-TO-ROUTER
 match access-group name FW-TO-ROUTER
!
! Caddo traffic is passed, not inspected: Caddo asks for no SIP inspection.
policy-map type inspect PM-LAN-FIBER
 class type inspect CM-VOICE-OUT
  pass
 class type inspect CM-INTERNET
  inspect
 class class-default
  drop
! On the cable the camera upload (4.2 Mbps all day) is stopped. It would not
! fit beside a full floor. The recorder keeps 30 days itself.
policy-map type inspect PM-LAN-CABLE
 class type inspect CM-NVR
  drop
 class type inspect CM-VOICE-OUT
  pass
 class type inspect CM-INTERNET
  inspect
 class class-default
  drop
policy-map type inspect PM-GUEST-FIBER
 class type inspect CM-INTERNET
  inspect
 class class-default
  drop
policy-map type inspect PM-WAN-LAN
 class type inspect CM-VOICE-IN
  pass
 class type inspect CM-PORTAL-IN
  inspect
 class class-default
  drop
policy-map type inspect PM-WAN-ROUTER
 class type inspect CM-TO-ROUTER
  pass
 class class-default
  drop
policy-map type inspect PM-CEDAR-LAN
 class type inspect CM-CEDAR-IN
  inspect
 class class-default
  drop
policy-map type inspect PM-LAN-CEDAR
 class type inspect CM-CEDAR-OUT
  inspect
 class class-default
  drop
!
zone security INSIDE
zone security GUEST
zone security FIBER
zone security CABLE
zone security CEDAR
zone-pair security LAN-FIBER source INSIDE destination FIBER
 service-policy type inspect PM-LAN-FIBER
zone-pair security LAN-CABLE source INSIDE destination CABLE
 service-policy type inspect PM-LAN-CABLE
! There is deliberately no GUEST to CABLE pair: guest Wi-Fi has no internet
! while we are on the cable.
zone-pair security GUEST-FIBER source GUEST destination FIBER
 service-policy type inspect PM-GUEST-FIBER
zone-pair security FIBER-LAN source FIBER destination INSIDE
 service-policy type inspect PM-WAN-LAN
zone-pair security CABLE-LAN source CABLE destination INSIDE
 service-policy type inspect PM-WAN-LAN
zone-pair security FIBER-ROUTER source FIBER destination self
 service-policy type inspect PM-WAN-ROUTER
zone-pair security CABLE-ROUTER source CABLE destination self
 service-policy type inspect PM-WAN-ROUTER
zone-pair security CEDAR-LAN source CEDAR destination INSIDE
 service-policy type inspect PM-CEDAR-LAN
zone-pair security LAN-CEDAR source INSIDE destination CEDAR
 service-policy type inspect PM-LAN-CEDAR
!
! ------------------------- CALL PRIORITY -------------------------------
! Traffic is marked as it enters from the LAN, by address, because once it
! has been through NAT the WAN side cannot tell one host from another.
class-map match-any CM-MARK-RTP
 match access-group name QOS-VOICE-RTP
class-map match-any CM-MARK-SIG
 match access-group name QOS-VOICE-SIG
class-map match-any CM-MARK-BUSINESS
 match access-group name QOS-BUSINESS
class-map match-any CM-MARK-BULK
 match access-group name QOS-BULK
class-map match-any VOICE-RTP
 match dscp ef
class-map match-any VOICE-SIG
 match dscp cs3
class-map match-any BUSINESS
 match dscp af31
class-map match-any BULK
 match dscp cs1
!
policy-map PM-MARK-LAN
 class CM-MARK-RTP
  set dscp ef
 class CM-MARK-SIG
  set dscp cs3
 class CM-MARK-BUSINESS
  set dscp af31
 class CM-MARK-BULK
  set dscp cs1
 class class-default
  set dscp default
policy-map PM-MARK-GUEST
 class class-default
  set dscp cs1
!
policy-map PM-FIBER-QUEUES
 class VOICE-RTP
  priority 8000
 class VOICE-SIG
  bandwidth remaining percent 5
 class BUSINESS
  bandwidth remaining percent 25
 class BULK
  bandwidth remaining percent 10
 class class-default
  bandwidth remaining percent 60
  fair-queue
! Trinity drops everything over 50 Mbps, counted on the whole frame. The
! router leaves 4 bytes a frame out of its count, so 48 and not 50.
policy-map PM-FIBER-OUT
 class class-default
  shape average 48000000
  service-policy PM-FIBER-QUEUES
!
! Cable upload, worst case. Slowest of 324 speed tests: 8.74 Mbps up
! (29 Dec, 18:10), so shape to 8.5 and the queue stays in this router.
!   64 Caddo call paths x 87.2 kbps               5.6
!   8 Richardson phones through the VPN x 118     0.9
!   operator web app 1.2, gateway 0.2, portal 0.3, paging 0.1   1.8
!   total                                         8.3 Mbps
! It fits with every seat busy, so no call limit is set on the PBX.
policy-map PM-CABLE-QUEUES
 class VOICE-RTP
  priority 6700
 class VOICE-SIG
  bandwidth remaining percent 8
 class BUSINESS
  bandwidth remaining percent 30
! The recording archive gets only what is left over. It is not blocked
! because contracts want recordings off site within 24 hours.
 class BULK
  bandwidth remaining percent 2
 class class-default
  bandwidth remaining percent 60
  fair-queue
policy-map PM-CABLE-OUT
 class class-default
  shape average 8500000
  service-policy PM-CABLE-QUEUES
!
! ------------------------------ VPN ------------------------------------
crypto ikev2 proposal PROP-AES256
 encryption aes-cbc-256
 integrity sha256
 group 14
crypto ikev2 policy POL-AES256
 proposal PROP-AES256
!
crypto ikev2 keyring KR-CEDARELM
 peer CEDARELM
  address 203.0.113.200
  pre-shared-key <CEDARELM-PSK>
! Richardson is recognised by name, not address. Its address can change.
crypto ikev2 keyring KR-RICHARDSON
 peer RICHARDSON
  address 0.0.0.0 0.0.0.0
  pre-shared-key <RICHARDSON-PSK>
!
crypto ikev2 authorization policy AUTHZ-RICHARDSON
 route accept any
!
crypto ikev2 profile IKE-CEDARELM
 match identity remote address 203.0.113.200 255.255.255.255
 identity local address 203.0.113.65
 authentication remote pre-share
 authentication local pre-share
 keyring local KR-CEDARELM
 lifetime 86400
 dpd 10 3 periodic
crypto ikev2 profile IKE-RICHARDSON
 match identity remote fqdn rch-r1.wrmx.local
 identity local fqdn dal-r1.wrmx.local
 authentication remote pre-share
 authentication local pre-share
 keyring local KR-RICHARDSON
 dpd 10 3 periodic
 aaa authorization group psk list FLEX AUTHZ-RICHARDSON
 virtual-template 1
!
crypto ipsec transform-set TS-AES256 esp-aes 256 esp-sha256-hmac
 mode tunnel
crypto ipsec profile IPS-CEDARELM
 set security-association lifetime seconds 28800
 set security-association lifetime kilobytes disable
 set transform-set TS-AES256
 set pfs group14
 set ikev2-profile IKE-CEDARELM
crypto ipsec profile IPS-RICHARDSON
 set transform-set TS-AES256
 set pfs group14
 set ikev2-profile IKE-RICHARDSON
!
! --------------------------- INTERFACES --------------------------------
! The router's own internet address on the fiber. It cannot be the 198.51
! interconnect address: Trinity does not announce that to the internet.
! Trinity block: .65 router and shared, .66 PBX, .67 portal.
interface Loopback0
 description ROUTER ON FIBER - VPN PEER AND SHARED ADDRESS
 ip address 203.0.113.65 255.255.255.255
!
interface Loopback10
 description RICHARDSON TUNNEL ADDRESS
 ip address 10.20.255.1 255.255.255.255
!
interface GigabitEthernet0/0/0
 description TRINITY LOOP NID PORT 1, CKT TLF-D-20418
 no ip address
 media-type rj45
 negotiation auto
 no cdp enable
 no shutdown
!
! Trinity discards untagged frames, so the line lives on VLAN 2117.
! "ip verify" drops internet traffic that arrives on the line we are NOT
! using. We could only answer it down the other line, where the provider
! would discard it, and it would leave wrong NAT entries behind.
interface GigabitEthernet0/0/0.2117
 description MAIN LINE - TRINITY LOOP FIBER 50/50
 encapsulation dot1Q 2117
 ip address 198.51.100.38 255.255.255.252
 no ip redirects
 no ip proxy-arp
 ip nat outside
 ip verify unicast source reachable-via rx allow-default
 zone-member security FIBER
 service-policy output PM-FIBER-OUT
!
! Metrocrest block: .130 router and shared, .131 PBX, .132 portal.
! .134 was the speed test laptop. Keep it unplugged.
interface GigabitEthernet0/0/1
 description BACKUP LINE - METROCREST CABLE, ACCT 8260 14 0093317
 ip address 192.0.2.130 255.255.255.248
 no ip redirects
 no ip proxy-arp
 ip nat outside
 ip verify unicast source reachable-via rx allow-default
 zone-member security CABLE
 negotiation auto
 no cdp enable
 service-policy output PM-CABLE-OUT
 no shutdown
!
interface GigabitEthernet0/1/0
 description TRUNK TO DAL-SW1 Gi1/0/47
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,30,40,50,99
 switchport mode trunk
 no shutdown
!
interface range GigabitEthernet0/1/1 - 7
 description UNUSED
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description OPS
 ip address 10.20.10.1 255.255.255.0
 ip nat inside
 zone-member security INSIDE
 service-policy input PM-MARK-LAN
 no shutdown
!
interface Vlan20
 description VOICE
 ip address 10.20.20.1 255.255.255.0
 ip nat inside
 zone-member security INSIDE
 service-policy input PM-MARK-LAN
 no shutdown
!
interface Vlan30
 description SERVERS
 ip address 10.20.30.1 255.255.255.0
 ip nat inside
 zone-member security INSIDE
 service-policy input PM-MARK-LAN
 no shutdown
!
interface Vlan40
 description CAMERAS
 ip address 10.20.40.1 255.255.255.0
 ip access-group CAMERAS-IN in
 ip nat inside
 zone-member security INSIDE
 service-policy input PM-MARK-LAN
 no shutdown
!
interface Vlan50
 description GUEST WIFI
 ip address 10.20.50.1 255.255.255.0
 ip access-group GUEST-IN in
 ip nat inside
 zone-member security GUEST
 service-policy input PM-MARK-GUEST
 no shutdown
!
interface Vlan99
 description MGMT
 ip address 10.20.99.1 255.255.255.0
 ip nat inside
 zone-member security INSIDE
 no shutdown
!
! Cedar Elm. "ipsec policy" makes one VPN entry per line of VPN-CEDARELM,
! which gives the four exact host pairs their firewall wants (IOS XE 16.12
! and later). Their form allows one address for us, 203.0.113.65, so this
! tunnel works on the fiber only. On the cable the feed waits at Cedar Elm.
interface Tunnel10
 description CEDAR ELM REGIONAL HEALTH CHG0091827 - FIBER ONLY
 ip unnumbered Loopback0
 ip mtu 1400
 ip nat outside
 ip tcp adjust-mss 1360
 zone-member security CEDAR
 tunnel source Loopback0
 tunnel mode ipsec ipv4
 tunnel destination 203.0.113.200
 tunnel protection ipsec policy ipv4 VPN-CEDARELM
 tunnel protection ipsec profile IPS-CEDARELM
 no shutdown
!
! Richardson always calls in, to 203.0.113.65 or 192.0.2.130, whichever line
! is live. It has no fixed address for us to call.
interface Virtual-Template1 type tunnel
 description RICHARDSON
 ip unnumbered Loopback10
 ip mtu 1400
 ip tcp adjust-mss 1360
 zone-member security INSIDE
 tunnel mode ipsec ipv4
 tunnel protection ipsec profile IPS-RICHARDSON
!
! ------------------------------ NAT ------------------------------------
route-map RM-SHARED-FIBER permit 10
 match ip address NAT-OUT
 match interface GigabitEthernet0/0/0.2117
route-map RM-SHARED-CABLE permit 10
 match ip address NAT-OUT
 match interface GigabitEthernet0/0/1
route-map RM-PBX-FIBER permit 10
 match ip address NAT-PBX
 match interface GigabitEthernet0/0/0.2117
route-map RM-PBX-CABLE permit 10
 match ip address NAT-PBX
 match interface GigabitEthernet0/0/1
route-map RM-PORTAL-FIBER permit 10
 match ip address NAT-PORTAL
 match interface GigabitEthernet0/0/0.2117
route-map RM-PORTAL-CABLE permit 10
 match ip address NAT-PORTAL
 match interface GigabitEthernet0/0/1
route-map RM-CEDAR-GW1 permit 10
 match ip address NAT-CEDAR-GW1
route-map RM-CEDAR-GW2 permit 10
 match ip address NAT-CEDAR-GW2
!
! SIP rewriting off. Caddo asks for it, and it causes one-way audio.
no ip nat service sip tcp port 5060
no ip nat service sip udp port 5060
ip nat inside source route-map RM-SHARED-FIBER interface Loopback0 overload
ip nat inside source route-map RM-SHARED-CABLE interface GigabitEthernet0/0/1 overload
! PBX addresses must match Caddo order CVN-88214-C, or calls get a 403
ip nat inside source static 10.20.20.10 203.0.113.66 route-map RM-PBX-FIBER extendable
ip nat inside source static 10.20.20.10 192.0.2.131 route-map RM-PBX-CABLE extendable
ip nat inside source static tcp 10.20.30.20 443 203.0.113.67 443 route-map RM-PORTAL-FIBER extendable
ip nat inside source static tcp 10.20.30.20 443 192.0.2.132 443 route-map RM-PORTAL-CABLE extendable
ip nat inside source static 10.20.30.12 10.212.44.17 route-map RM-CEDAR-GW1 extendable
ip nat inside source static 10.20.30.13 10.212.44.18 route-map RM-CEDAR-GW2 extendable
!
! ------------------------- LINE MONITORING -----------------------------
! The Trinity box keeps the link light on when the fiber is dead, so the
! light proves nothing. We ping two unrelated internet services through each
! line. Both must fail before the line counts as down. None of these four is
! used by anything here as DNS (8.8.8.8, 8.8.4.4 and 1.1.1.1 are).
ip sla 11
 icmp-echo 9.9.9.9 source-interface Loopback0
 threshold 1000
 timeout 1000
 frequency 5
ip sla schedule 11 life forever start-time now
ip sla 12
 icmp-echo 208.67.222.222 source-interface Loopback0
 threshold 1000
 timeout 1000
 frequency 5
ip sla schedule 12 life forever start-time now
ip sla 21
 icmp-echo 149.112.112.112 source-interface GigabitEthernet0/0/1
 threshold 1000
 timeout 1000
 frequency 15
ip sla schedule 21 life forever start-time now
ip sla 22
 icmp-echo 208.67.220.220 source-interface GigabitEthernet0/0/1
 threshold 1000
 timeout 1000
 frequency 15
ip sla schedule 22 life forever start-time now
!
track 11 ip sla 11 reachability
track 12 ip sla 12 reachability
track 21 ip sla 21 reachability
track 22 ip sla 22 reachability
! To the cable after 15 s of failure. Back after 3 clean minutes, the longest
! IOS allows, because each move cuts the calls in progress. After a reload we
! are therefore on the cable for the first 3 minutes. That is normal.
track 1 list boolean or
 object 11
 object 12
 delay down 15 up 180
! Track 2 moves nothing. It tells us if the backup line dies while idle.
track 2 list boolean or
 object 21
 object 22
 delay down 60 up 60
!
! ----------------------------- ROUTES ----------------------------------
ip route 0.0.0.0 0.0.0.0 GigabitEthernet0/0/0.2117 198.51.100.37 name FIBER track 1
ip route 0.0.0.0 0.0.0.0 GigabitEthernet0/0/1 192.0.2.129 250 name CABLE
! Test targets and time servers are tied to one line each. Without this the
! fiber test would move to the cable with everything else and never recover.
ip route 9.9.9.9 255.255.255.255 GigabitEthernet0/0/0.2117 198.51.100.37 name FIBER-TEST
ip route 208.67.222.222 255.255.255.255 GigabitEthernet0/0/0.2117 198.51.100.37 name FIBER-TEST
ip route 216.239.35.0 255.255.255.255 GigabitEthernet0/0/0.2117 198.51.100.37 name FIBER-TIME
ip route 149.112.112.112 255.255.255.255 GigabitEthernet0/0/1 192.0.2.129 name CABLE-TEST
ip route 208.67.220.220 255.255.255.255 GigabitEthernet0/0/1 192.0.2.129 name CABLE-TEST
ip route 216.239.35.4 255.255.255.255 GigabitEthernet0/0/1 192.0.2.129 name CABLE-TIME
! Cedar Elm's firewall is always reached by fiber, so the feed reconnects
! as soon as the fiber is back, without waiting for the 3 minutes.
ip route 203.0.113.200 255.255.255.255 GigabitEthernet0/0/0.2117 198.51.100.37 name CEDARELM-PEER
ip route 10.140.22.15 255.255.255.255 Tunnel10 name CEDARELM
ip route 10.140.22.16 255.255.255.255 Tunnel10 name CEDARELM
ip route 10.20.80.0 255.255.255.0 10.20.10.9 name PAGING-TERMINAL
! If a tunnel is down its traffic is discarded here, never sent out
! unencrypted. Second line stops unused Trinity addresses looping.
ip route 10.0.0.0 255.0.0.0 Null0 254 name NO-VPN-NO-SEND
ip route 203.0.113.64 255.255.255.248 Null0 254 name UNUSED-ADDRESSES
!
! --------------------- WHAT HAPPENS ON A MOVE --------------------------
! The PBX talks to Caddo every 20 seconds from one fixed port, so its old NAT
! entry never expires and would keep sending the other line's address. It has
! to be cleared on every move, in both directions, or calls stay dead.
event manager applet MOVE-TO-CABLE authorization bypass
 event track 1 state down maxrun 60
 action 010 wait 3
 action 020 cli command "enable"
 action 030 cli command "clear ip nat translation *"
 action 040 syslog priority critical msg "FIBER DOWN - NOW ON CABLE - POINT ONCALL DNS AT 192.0.2.132"
event manager applet MOVE-TO-FIBER authorization bypass
 event track 1 state up maxrun 60
 action 010 wait 3
 action 020 cli command "enable"
 action 030 cli command "clear ip nat translation *"
 action 040 syslog priority critical msg "FIBER BACK - NOW ON FIBER - POINT ONCALL DNS AT 203.0.113.67"
event manager applet CABLE-DOWN authorization bypass
 event track 2 state down
 action 010 syslog priority critical msg "CABLE DOWN - THERE IS NO WORKING BACKUP LINE"
event manager applet CABLE-UP authorization bypass
 event track 2 state up
 action 010 syslog priority critical msg "CABLE OK - BACKUP LINE AVAILABLE"
!
! ---------------------- MONITORING, TIME, ACCESS -----------------------
logging trap notifications
logging host 10.20.10.6
snmp-server community <SNMP-COMMUNITY> RO 10
snmp-server location 10120 Garland Rd Ste 210 comms closet
snmp-server contact Z Sorensen x411
! One time server per line, so phones and cameras have a clock on either.
ntp server 216.239.35.0 source Loopback0
ntp server 216.239.35.4 source GigabitEthernet0/0/1
!
banner login #
White Rock Medical Exchange - authorized use only
#
!
line con 0
 logging synchronous
line vty 0 4
 access-class 10 in
 transport input ssh
line vty 5 15
 access-class 10 in
 transport input ssh
exit
!
! Left behind on purpose: Lakewood VPN and its 10.44 route, Tri-County remote
! desktop (port 13389), mspadmin login, SNMP "public", telnet, web server,
! 3DES/MD5, and the old ping to 8.8.8.8.
!
! The key takes a few seconds to make. Wait for the prompt to come back.
ip ssh version 2
crypto key generate rsa general-keys label SSH-KEY modulus 2048
!
!
!
ip ssh rsa keypair-name SSH-KEY
end
write memory
```

## DAL-SW1-changes.txt

[Open the file](output/DAL-SW1-changes.txt) · text, 1 KB

```
! ======================================================================
! DAL-SW1   WS-C2960X-48FPS-L   changes only
! DO NOT PASTE EARLY. This moves Dallas from the old router to the new one.
! Paste from the console at step C4 of the plan, after Caddo has confirmed.
! To go back: shut Gi1/0/47, then no shut Gi1/0/48 (plan, part D).
! ======================================================================
configure terminal
!
! The switch resets call priority marks on any port that does not trust them.
! The PBX marks its calls correctly, so trust it.
interface GigabitEthernet1/0/3
 mls qos trust dscp
!
! Old router first. Both have the same gateway addresses and must never be
! live together. Its settings stay in place for going back.
interface GigabitEthernet1/0/48
 description OLD DAL-R1 2911 Gi0/0 - SHUT, KEEP FOR GOING BACK
 shutdown
!
! No "portfast trunk" here, unlike Gi1/0/48. The new router's LAN side is a
! switch and sends spanning-tree messages. With portfast, the bpduguard
! default on this switch would shut the port down at once.
interface GigabitEthernet1/0/47
 description TRUNK TO DAL-R1 C1121 Gi0/1/0
 no switchport access vlan
 switchport trunk allowed vlan 10,20,30,40,50,99
 switchport trunk native vlan 99
 switchport mode trunk
 switchport nonegotiate
 mls qos trust dscp
 spanning-tree bpduguard disable
 no shutdown
end
! Run "write memory" only once the change is accepted (plan, step C13).
```

## RCH-R1.txt

[Open the file](output/RCH-R1.txt) · text, 8 KB

```
! ======================================================================
! RCH-R1   Cisco C1111-4P, IOS XE 17.9.4a   1701 N Greenville Ave Ste 118
! Complete config. Paste at the Router# prompt of the factory-fresh unit.
! Fill in before pasting (no question marks or spaces in any of them):
!   <ENABLE-SECRET>       <ZSORENSEN-PASSWORD>
!   <SNMP-COMMUNITY>      same value as today, so MON01 keeps polling
!   <RICHARDSON-PSK>      same key as in DAL-R1.txt
! Gi0/0/0 -> wall jack 118-A       Gi0/1/0 -> Netgear port 16
! ======================================================================
configure terminal
!
hostname RCH-R1
!
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no ip http server
no ip http secure-server
logging buffered 64000
logging console critical
clock timezone CST -6 0
clock summer-time CDT recurring
! Time servers are set by address below, so the router itself needs no DNS
no ip domain lookup
ip domain name wrmx.local
!
enable algorithm-type scrypt secret <ENABLE-SECRET>
username zsorensen privilege 15 algorithm-type scrypt secret <ZSORENSEN-PASSWORD>
aaa new-model
aaa authentication login default local
aaa authorization exec default local
! Used only by the Dallas VPN, to announce this site's network
aaa authorization network FLEX local
!
ip dhcp excluded-address 10.20.60.1 10.20.60.49
ip dhcp pool RCH-LAN
 network 10.20.60.0 255.255.255.0
 default-router 10.20.60.1
 dns-server 10.20.10.5 8.8.8.8
 domain-name wrmx.local
 option 42 ip 10.20.60.1
 option 66 ascii "http://10.20.20.10/prov"
 lease 3
!
! -------------------------- ACCESS LISTS -------------------------------
ip access-list extended NAT-OUT
 deny   ip any 10.0.0.0 0.255.255.255
 permit ip 10.20.60.0 0.0.0.255 any
! What Dallas is told it can reach here
ip access-list standard VPN-ANNOUNCE
 permit 10.20.60.0 0.0.0.255
 permit host 10.20.255.2
! What the internet may send to the router itself. The building passes UDP
! 500 and 4500 only, so there is no ESP line.
ip access-list extended FW-TO-ROUTER
 permit udp any eq bootps any eq bootpc
 permit udp host 203.0.113.65 eq isakmp any
 permit udp host 203.0.113.65 eq non500-isakmp any
 permit udp host 192.0.2.130 eq isakmp any
 permit udp host 192.0.2.130 eq non500-isakmp any
 permit udp host 216.239.35.0 eq ntp any
 permit udp host 216.239.35.4 eq ntp any
 permit icmp any any echo-reply
 permit icmp any any unreachable
 permit icmp any any time-exceeded
access-list 10 permit 10.20.10.6
access-list 10 permit 10.20.10.40
access-list 10 permit 10.20.99.0 0.0.0.255
access-list 10 permit 10.20.60.0 0.0.0.255
!
! --------------------------- FIREWALL ----------------------------------
! Replaces "ip inspect", which does not exist on IOS XE
class-map type inspect match-any CM-INTERNET
 match protocol ftp
 match protocol tcp
 match protocol udp
 match protocol icmp
class-map type inspect match-any CM-TO-ROUTER
 match access-group name FW-TO-ROUTER
policy-map type inspect PM-LAN-WAN
 class type inspect CM-INTERNET
  inspect
 class class-default
  drop
policy-map type inspect PM-WAN-ROUTER
 class type inspect CM-TO-ROUTER
  pass
 class class-default
  drop
zone security INSIDE
zone security OUTSIDE
zone-pair security LAN-WAN source INSIDE destination OUTSIDE
 service-policy type inspect PM-LAN-WAN
zone-pair security WAN-ROUTER source OUTSIDE destination self
 service-policy type inspect PM-WAN-ROUTER
!
! ------------------------- CALL PRIORITY -------------------------------
! Phones mark their own audio EF and the Netgear leaves it alone. The mark is
! copied to the outside of the VPN packet, so it can be matched here.
class-map match-any VOICE-RTP
 match dscp ef
class-map match-any VOICE-SIG
 match dscp cs3
policy-map PM-WAN-QUEUES
 class VOICE-RTP
  priority 1500
 class VOICE-SIG
  bandwidth remaining percent 10
 class class-default
  bandwidth remaining percent 90
  fair-queue
! Suite limit is 25 Mbps. Stay just under it.
policy-map PM-WAN-OUT
 class class-default
  shape average 24000000
  service-policy PM-WAN-QUEUES
!
! ------------------------------ VPN ------------------------------------
crypto ikev2 proposal PROP-AES256
 encryption aes-cbc-256
 integrity sha256
 group 14
crypto ikev2 policy POL-AES256
 proposal PROP-AES256
crypto ikev2 keyring KR-DALLAS
 peer DALLAS-FIBER
  address 203.0.113.65
  pre-shared-key <RICHARDSON-PSK>
 peer DALLAS-CABLE
  address 192.0.2.130
  pre-shared-key <RICHARDSON-PSK>
crypto ikev2 authorization policy AUTHZ-DALLAS
 route set access-list VPN-ANNOUNCE
! The building drops a quiet UDP session after 60 seconds. This keeps it open.
crypto ikev2 nat keepalive 20
! We are behind the building's NAT on a changing address, so we identify
! ourselves by name.
crypto ikev2 profile IKE-DALLAS
 match identity remote fqdn dal-r1.wrmx.local
 identity local fqdn rch-r1.wrmx.local
 authentication remote pre-share
 authentication local pre-share
 keyring local KR-DALLAS
 dpd 10 3 periodic
 aaa authorization group psk list FLEX AUTHZ-DALLAS
crypto ipsec transform-set TS-AES256 esp-aes 256 esp-sha256-hmac
 mode tunnel
crypto ipsec profile IPS-DALLAS
 set transform-set TS-AES256
 set pfs group14
 set ikev2-profile IKE-DALLAS
!
! --------------------------- INTERFACES --------------------------------
interface Loopback10
 description DALLAS TUNNEL ADDRESS
 ip address 10.20.255.2 255.255.255.255
!
interface GigabitEthernet0/0/0
 description BUILDING INTERNET, WALL JACK 118-A
 ip address dhcp
! The suite network carries 1492 bytes, not 1500
 ip mtu 1492
 no ip redirects
 no ip proxy-arp
 ip nat outside
 zone-member security OUTSIDE
 negotiation auto
 no cdp enable
 service-policy output PM-WAN-OUT
 no shutdown
!
interface GigabitEthernet0/0/1
 description UNUSED
 no ip address
 shutdown
!
interface GigabitEthernet0/1/0
 description RCH LAN - NETGEAR GS316PP PORT 16 (unmanaged)
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast
 no shutdown
!
interface range GigabitEthernet0/1/1 - 3
 description UNUSED
 shutdown
!
interface Vlan1
 description RCH LAN
 ip address 10.20.60.1 255.255.255.0
 ip nat inside
 ip tcp adjust-mss 1452
 zone-member security INSIDE
 no shutdown
!
! Two tunnels, one to each Dallas line. Dallas answers only on the line it is
! using, so one up and one down is normal. Tunnel1 is used whenever it is up.
interface Tunnel1
 description TO DALLAS BY FIBER
 ip unnumbered Loopback10
 ip mtu 1400
 ip tcp adjust-mss 1360
 zone-member security INSIDE
 tunnel source GigabitEthernet0/0/0
 tunnel mode ipsec ipv4
 tunnel destination 203.0.113.65
 tunnel protection ipsec profile IPS-DALLAS
 no shutdown
interface Tunnel2
 description TO DALLAS BY CABLE
 ip unnumbered Loopback10
 ip mtu 1400
 ip tcp adjust-mss 1360
 zone-member security INSIDE
 tunnel source GigabitEthernet0/0/0
 tunnel mode ipsec ipv4
 tunnel destination 192.0.2.130
 tunnel protection ipsec profile IPS-DALLAS
 no shutdown
!
! -------------------------- NAT AND ROUTES -----------------------------
ip nat inside source list NAT-OUT interface GigabitEthernet0/0/0 overload
! The default route comes from the building with the DHCP address.
ip route 10.20.0.0 255.255.0.0 Tunnel1 name DALLAS-BY-FIBER
ip route 10.20.0.0 255.255.0.0 Tunnel2 10 name DALLAS-BY-CABLE
! With both tunnels down, discard Dallas traffic. Never send it in the clear.
ip route 10.0.0.0 255.0.0.0 Null0 254 name NO-VPN-NO-SEND
ip route 10.20.0.0 255.255.0.0 Null0 254 name NO-VPN-NO-SEND
!
! ---------------------- MONITORING, TIME, ACCESS -----------------------
logging trap notifications
logging source-interface Vlan1
logging host 10.20.10.6
snmp-server community <SNMP-COMMUNITY> RO 10
snmp-server location 1701 N Greenville Ave Ste 118 Richardson
ntp server 216.239.35.0
ntp server 216.239.35.4
!
banner login #
White Rock Medical Exchange - authorized use only
#
!
line con 0
 logging synchronous
line vty 0 4
 access-class 10 in
 transport input ssh
line vty 5 15
 access-class 10 in
 transport input ssh
exit
!
! The key takes a few seconds to make. Wait for the prompt to come back.
ip ssh version 2
crypto key generate rsa general-keys label SSH-KEY modulus 2048
!
!
!
ip ssh rsa keypair-name SSH-KEY
end
write memory
```
