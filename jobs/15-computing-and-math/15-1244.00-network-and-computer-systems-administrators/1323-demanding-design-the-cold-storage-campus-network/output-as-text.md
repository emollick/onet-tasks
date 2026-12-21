# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Condition4\_Change\_File.txt

[Open the file](output/Condition4_Change_File.txt) · text, 69 KB

```
CHANGE FILE: CONDITION 4 AND BLAST FREEZER 3
Squalicum Pacific Seafoods, waterfront campus network
July 17, 2026. Based on running configurations pulled July 5, 2026.

Contents
  A  Windows and who is affected
  B  New addresses, ports and names
  C  Where this breaks a rule
  D  Before Night 1 (daytime, no interruption)
  E  Routine for every window
  F  Night 1, Aug 9      Core, gateways, firewall B, server uplink
  G  Night 2, Aug 23     Cold Store 4 power; second uplinks for offices and plants
  H  Night 3, Aug 30     Fish Dock
  I  Night 4, Sep 6      Engine Room switch; Blast Freezer 3 comes up
  J  Night 5, Sep 20     Cold Store 6 switch; ring closed
  K  Failover tests, Sep 24 to Oct 1
  L  New switch configurations: SW-ENG-1, SW-CS6-1, SW-BF3-1
  M  If something arrives late

C1 is SW-ADM-C1 (Admin data room). C2 is SW-P1-C2 (Plant 1 mezzanine).
"str" is fiber strand. Every window is 22:00 to 04:00.

========================================================================================
A  WINDOWS AND WHO IS AFFECTED
========================================================================================

  Night  Starts            Work                                 Controllers that will trip
  -----  ----------------  -----------------------------------  ---------------------------------
  1      Sun Aug 9, 22:00  Core switches, firewall B, SRV-1,     ALL 32: Cold Store 4 (10),
                           gateway for the refrigeration         Cold Store 6 (8), Engine Room (14).
                           network, CS4-1 settings               People at panels in all three.
  2      Sun Aug 23, 22:00 CS4-1 second supply and UPS;          None expected. One engineer in the
                           uplinks for ADM-1, ADM-2, P1-N,       engine room for Cold Store 4.
                           P1-S, P2-1
  3      Sun Aug 30, 22:00 DOCK-1 second uplink                  None
  4      Sun Sep 6, 22:00  Replace SW-ENG-1; connect SW-BF3-1    Engine Room (14), one at a time
  5      Sun Sep 20, 22:00 Replace SW-CS6-1; close the ring      Cold Store 6 (8), one at a time
  Test 1 Thu Sep 24, 22:00 Cores, firewall, pipe bridge, BF3-1   None if it works. People at
  Test 2 Sun Sep 27, 22:00 ENG-1                                 panels in every room under test,
  Test 3 Tue Sep 29, 22:00 CS4-1                                 and in all four on Test 1.
  Test 4 Thu Oct 1, 22:00  CS6-1

  Not used: Aug 2 and Aug 16 (tenders offloading). Sep 13 (Blast Freezer 3 starts
  charging that Monday). Spare nights: Sep 22 for Night 5; Oct 4, 6 and 8 for tests.
  Robert Fox gets all of these dates on July 20. His week's notice for Night 1 runs out
  on Aug 2.

========================================================================================
B  NEW ADDRESSES, PORTS AND NAMES
========================================================================================

  Addresses (all free in the IPAM export of July 6; add them to IPAM)
    10.20.99.5      HSRP virtual, VLAN 99, inside next hop for the firewalls
    10.20.130.252   SW-ADM-C1 Vlan130
    10.20.130.253   SW-P1-C2 Vlan130
    10.20.130.1     stays the gateway in every controller; becomes HSRP virtual
    10.20.90.20     SW-BF3-1 management

  Ports on C1                                 Ports on C2
    Twe1/0/4   freed (was firewall B)           Twe1/0/6-7  SW-ENG-1, Port-channel20
    Twe1/0/9   freed after Night 4              Twe1/0/8    firewall B
    Twe1/0/10  SW-P1-N                          Twe1/0/9    SW-SRV-1 member 2
    Twe1/0/11  SW-P2-1                          Twe1/0/10   SW-ADM-2
    Twe1/0/12  SW-ENG-1, 10G                    Twe1/0/11   SW-DOCK-1

  F-16 is the number used here for the new Fish Dock cable. Joe Ryan to confirm.

========================================================================================
C  WHERE THIS BREAKS A RULE
========================================================================================

  1. NS-07 section 1, gateway addressing (.2 and .3 for the two cores).
     VLAN 130 uses .252 and .253. PLC-101 is 10.20.130.2 and PLC-102 is 10.20.130.3, and
     refrigeration addresses cannot be changed before November. Permanent exception.
     Needs Cynthia Pruitt's signature before Night 1.
  2. NS-07 section 2, assign only strands with a Pass.
     F-13, F-14 and F-16 are assigned here on paper before they exist. No one patches them
     until the test report shows Pass. Temporary exception, ends with the test reports.
  3. Not a breach, but different: on VLAN 99 the shared address is .5, because .1 is the
     firewall. The .1/.2/.3 rule is for user and device VLANs.
  4. Robert Fox's rule, one refrigeration room a night. Night 1 trips all three rooms at
     once. It is not a switch swap or an uplink move, but all three share the one gateway
     and it can only be moved once. Night 5 swaps Cold Store 6 and plugs the other end of
     its new cable into Blast Freezer 3. He needs to agree to both.

========================================================================================
D  BEFORE NIGHT 1 (DAYTIME, NO INTERRUPTION)
========================================================================================

  D1  Confirm the new addresses are unused. On SW-ADM-C1:
        ping 10.20.99.5
        ping 10.20.130.252
        ping 10.20.130.253
        show ip arp | include 10.20.99.5 |10.20.130.25[23]
      Expect no replies and no ARP entries. If one answers, stop and find it.
      10.20.130.254 (old SCADA gateway) does answer. Leave it alone.
  D2  Confirm SPS-SCADA1 runs nic A (SW-SRV-1 Gi1/0/4) and nic B (Gi2/0/4) as a team that
      survives losing either one.
  D3  Confirm C1, SW-SRV-1 and each firewall have one supply on each Admin UPS.
  D4  Scope and clean F-01 str 11-18, F-03 str 5-6, F-04 str 3-4, F-05 str 1-4.
      Label the new jumpers at both ends with cable and strand numbers.
  D5  Firewall backup to the usual store:  execute backup config (your normal target)
  D6  Have the console cable and the local (non-TACACS) login ready for C1 and C2.
  D7  Before Night 4: load new switches with IOS XE 17.12.4, the version the rest of the
      fleet runs, load the configurations in section L, burn in for 24 hours.
  D8  Before Night 4: mount SW-BF3-1, its UPS, battery module and injectors. Supply A to
      the UPS, supply B to the second wall circuit. Leave its uplinks shut. Charge every
      new UPS for 24 hours before it carries load.
  D9  Before Nights 3, 4 and 5: have the test reports for F-16, F-14 and F-13 in hand.

========================================================================================
E  ROUTINE FOR EVERY WINDOW
========================================================================================

  SAVE. First thing, on every switch named for that night:
        write memory
        copy running-config flash:pre-N1.cfg          (use the number of the night)
      Then trigger an oxidized pull and check the time stamp on each file.
      Full way back for any one switch, if step-by-step fails:
        configure replace flash:pre-N1.cfg force

  WATCH. From a Linux host on VLAN 20, one window each, left running all night:
        ping -D -i 0.2 10.20.130.2       PLC-101,  Engine Room
        ping -D -i 0.2 10.20.130.21      EVAP-101, Cold Store 4
        ping -D -i 0.2 10.20.130.31      EVAP-111, Cold Store 6
        ping -D -i 0.2 10.20.130.39      EVAP-119, Blast Freezer 3 (from Night 4)
      Missing replies x 0.2 s = length of the interruption. Limit is 5 s.

  ALARM TEST. Send a test alarm from SCADA. The monitoring center confirms it by phone.

  ORDER. Do not start a step until the check on the one before it has passed.
  STOP. No new step after 02:30. Anything not proven by 03:00 is backed out.
  CLOSE. Robert's engineer confirms every controller is back on remote. Then
        write memory
      on every switch touched, and a second oxidized pull.

========================================================================================
F  NIGHT 1   SUNDAY AUGUST 9, 22:00   CORE, GATEWAYS, FIREWALL B, SERVER UPLINK
========================================================================================

  Switches: SW-ADM-C1, SW-P1-C2, SW-SRV-1, SW-CS4-1, SPS-FW-A and B.
  SAVE on those and on SW-ENG-1 and SW-CS6-1.
  Steps 1.1 to 1.7 should trip nothing. Steps 1.8 to 1.14 will trip controllers in all
  three rooms. They are run back to back so the panels are reset once. People should be at
  the panels by 23:30. Cold Store 4 alone takes 40 minutes to reset.
  Go / no-go for step 1.8: 1.1 to 1.7 all passed by 00:00. If not, stop there, close the
  night, and run 1.8 onward on August 23, moving Night 2 to August 30 with Night 3.

----------------------------------------------------------------------------------------
STEP 1.1   Give C2 its own way to the firewall
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2
  Impact     None. C2 is standby for every gateway.
  Commands
      configure terminal
       ip route 0.0.0.0 0.0.0.0 10.20.99.1
       no ip route 0.0.0.0 0.0.0.0 10.20.99.2
      end
  Check
      show ip route 0.0.0.0 | include \*        expect  * 10.20.99.1
      ping 10.20.99.1 source Vlan99             expect  replies
      Why: today C2 sends everything to C1, so it is no use when C1 is down.
  Way back
      configure terminal
       ip route 0.0.0.0 0.0.0.0 10.20.99.2
       no ip route 0.0.0.0 0.0.0.0 10.20.99.1
      end

----------------------------------------------------------------------------------------
STEP 1.2   Let C2 pass on DHCP for the warehouse scanners
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2
  Impact     None.
  Commands
      configure terminal
       interface Vlan150
        ip helper-address 10.20.20.11
        ip helper-address 10.20.20.12
      end
  Check
      show running-config interface Vlan150     expect  both helper lines, as on C1
      Why: C1 has them and C2 does not. With C1 down, scanners could not renew an address.
  Way back
      configure terminal
       interface Vlan150
        no ip helper-address 10.20.20.11
        no ip helper-address 10.20.20.12
      end

----------------------------------------------------------------------------------------
STEP 1.3   Shared inside address for the firewalls (VLAN 99)
----------------------------------------------------------------------------------------
  Switch     SW-ADM-C1 first, then SW-P1-C2
  Impact     None. Nothing uses 10.20.99.5 yet.
  Commands
      SW-ADM-C1
      configure terminal
       interface Vlan99
        standby version 2
        standby 99 ip 10.20.99.5
        standby 99 timers msec 250 msec 750
        standby 99 priority 110
        standby 99 preempt delay minimum 180
      end

      SW-P1-C2
      configure terminal
       interface Vlan99
        standby version 2
        standby 99 ip 10.20.99.5
        standby 99 timers msec 250 msec 750
        standby 99 priority 100
        standby 99 preempt
      end
  Check
      show standby vlan 99 brief     C1 expect Active,  C2 expect Standby, virtual 10.20.99.5
      SPS-FW-A # execute ping 10.20.99.5        expect  5 replies
  Way back
      On C2, then C1:
      configure terminal
       interface Vlan99
        no standby 99
      end

----------------------------------------------------------------------------------------
STEP 1.4   Point the firewalls at the shared address; set the failover clock
----------------------------------------------------------------------------------------
  Switch     SPS-FW-A (copies itself to B)
  Impact     Internet and alarm path may drop for a second or two. No controllers.
  Commands
      show full-configuration system ha | grep hb-        (write down the two values)
      config system ha
          set hb-interval 2
          set hb-lost-threshold 6
      end
      config router static
          edit 2
              set gateway 10.20.99.5
          next
      end
  Check
      get router info routing-table static      expect  10.20.0.0/16 via 10.20.99.5, x1
      get system ha status                      expect  Health OK, both units in sync
      ALARM TEST                                expect  confirmed
      Why the clock: 2 x 100 ms x 6 = 1.2 s before B takes over from a dead A.
  Way back
      config router static
          edit 2
              set gateway 10.20.99.2
          next
      end
      config system ha
          set hb-interval (value written down)
          set hb-lost-threshold (value written down)
      end

----------------------------------------------------------------------------------------
STEP 1.5   Move firewall B from C1 to C2
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2, SW-ADM-C1, SPS-FW-B
  Impact     B is the standby unit. No interruption when it moves.
             The swing test drops the internet for a few seconds, twice. No controllers.
  Commands
      SW-P1-C2
      configure terminal
       interface TwentyFiveGigE1/0/8
        description SPS-FW-B port x1 (inside) - F-01 str 13-14
        switchport mode access
        switchport access vlan 99
        spanning-tree portfast
        spanning-tree bpduguard enable
        no shutdown
      end
      Hands: SFP-10G-LR-S in C2 Twe1/0/8. Jumper to F-01 str 13-14 at P1 MDF.
      Hands: at Admin rack 2 pull the DAC from SPS-FW-B x1. Fit SFP-10G-LR-S. Jumper to
             F-01 str 13-14.

      Swing test, only after the first two checks pass:
      SPS-FW-A # diagnose sys ha reset-uptime        (B becomes primary)
         ... run the third check, then
      SPS-FW-B # diagnose sys ha reset-uptime        (A becomes primary again)

      SW-ADM-C1
      configure terminal
       interface TwentyFiveGigE1/0/4
        description SPARE
        no spanning-tree portfast
        no spanning-tree bpduguard enable
        switchport access vlan 999
        shutdown
      end
  Check
      C2: show interfaces TwentyFiveGigE1/0/8 status    expect  connected, 99, 10G, 10GBase-LR
      FW: get system ha status                          expect  Health OK, both in sync
      With B primary: ALARM TEST confirmed; internet reachable from a desk PC
  Way back
      Move the DAC back: SPS-FW-B x1 to C1 Twe1/0/4. Then on C1:
      configure terminal
       interface TwentyFiveGigE1/0/4
        description SPS-FW-B port x1 (inside)
        switchport access vlan 99
        switchport mode access
        spanning-tree portfast
        spanning-tree bpduguard enable
        no shutdown
      end
      On SW-P1-C2:
      configure terminal
       interface TwentyFiveGigE1/0/8
        shutdown
      end

----------------------------------------------------------------------------------------
STEP 1.6   Second uplink for the servers
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2, then SW-SRV-1
  Impact     None expected. The new link comes up blocked.
  Commands
      SW-P1-C2
      configure terminal
       interface TwentyFiveGigE1/0/9
        description SW-SRV-1 TenGigabitEthernet2/1/1 - F-01 str 11-12
        switchport trunk native vlan 999
        switchport trunk allowed vlan 20,60,140,150,900
        switchport mode trunk
        no shutdown
      end

      SW-SRV-1
      configure terminal
       interface TenGigabitEthernet2/1/1
        description SW-P1-C2 TwentyFiveGigE1/0/9 - F-01 str 11-12
        switchport trunk native vlan 999
        switchport trunk allowed vlan 20,60,140,150,900
        switchport mode trunk
        no shutdown
      end
      Hands: SFP-10G-LR-S at both ends. Jumpers to F-01 str 11-12.
  Check
      SRV-1: show spanning-tree vlan 20     expect  Te1/1/1 Root FWD, Te2/1/1 Altn BLK
      SRV-1: show cdp neighbors             expect  SW-ADM-C1 and SW-P1-C2
      WATCH                                 expect  no loss
  Way back
      On SW-SRV-1:
      configure terminal
       interface TenGigabitEthernet2/1/1
        shutdown
      end
      On SW-P1-C2:
      configure terminal
       interface TwentyFiveGigE1/0/9
        shutdown
      end

----------------------------------------------------------------------------------------
STEP 1.7   Faster gateway takeover on the server network
----------------------------------------------------------------------------------------
  Switch     SW-ADM-C1 first, then SW-P1-C2. Keep this order.
  Impact     None. If C2 went first it would hear C1 too slowly and grab the gateway.
  Commands
      SW-ADM-C1
      configure terminal
       interface Vlan20
        standby 20 timers msec 250 msec 750
        standby 20 preempt delay minimum 180
      end

      SW-P1-C2
      configure terminal
       interface Vlan20
        standby 20 timers msec 250 msec 750
      end
  Check
      show standby vlan 20      C1 Active, C2 Standby, hello 250 msec, hold 750 msec on both
      Why: the default is 10 seconds. Controllers trip at 5.
  Way back
      SW-P1-C2 first, then SW-ADM-C1:
      configure terminal
       interface Vlan20
        no standby 20 timers
      end

  >>> GO / NO-GO. People at the panels in Cold Store 4, Cold Store 6 and the Engine Room. <<<

----------------------------------------------------------------------------------------
STEP 1.8   Make C1 the spanning-tree root for every network
----------------------------------------------------------------------------------------
  Switch     SW-ADM-C1, then SW-P1-C2
  Impact     WILL TRIP. Up to 30 s for refrigeration, cameras, wireless and doors, whole campus.
  Commands
      SW-ADM-C1
      configure terminal
       spanning-tree vlan 130,140,150,160,900 priority 24576
      end

      SW-P1-C2
      configure terminal
       spanning-tree vlan 130,140,150,160,900 priority 28672
      end
  Check
      C1: show spanning-tree root            expect  every VLAN: cost 0, no root port
      C2: show spanning-tree root            expect  root b08b.d0a4.1c00, port Po1, all VLANs
      C2: show spanning-tree blockedports    expect  none. Today Po1 is blocked for 140-900
      ENG-1: show spanning-tree blockedports expect  Gi1/0/50 for 30,50,140,150,160,900
      Why: priority was only ever set for VLANs 1 to 99, so the old SW-ENG-1 won the rest.
  Way back
      On C1 and C2:
      configure terminal
       no spanning-tree vlan 130,140,150,160,900 priority
      end

----------------------------------------------------------------------------------------
STEP 1.9   Cold Store 4: stop hiding spanning tree from Cold Store 6
----------------------------------------------------------------------------------------
  Switch     SW-CS4-1
  Impact     WILL TRIP. Up to 30 s for Cold Store 6.
  Commands
      configure terminal
       interface TenGigabitEthernet1/1/2
        no spanning-tree bpdufilter enable
      end
  Check
      CS4-1: show running-config interface TenGigabitEthernet1/1/2 | include bpdufilter
                                             expect  nothing
      CS6-1: show spanning-tree root         expect  root b08b.d0a4.1c00 on Gi1/0/25.
                                                     Today SW-CS6-1 wrongly shows itself as root
      Why: with this filter in place, closing the ring on Night 5 would make a loop that
      nothing would stop. Night 5 checks it again before it starts.
  Way back
      configure terminal
       interface TenGigabitEthernet1/1/2
        spanning-tree bpdufilter enable
      end

----------------------------------------------------------------------------------------
STEP 1.10   Cold Store 4: fast recovery on controller ports and uplinks
----------------------------------------------------------------------------------------
  Switch     SW-CS4-1
  Impact     WILL TRIP. Up to 30 s for Cold Stores 4 and 6.
  Commands
      show spanning-tree interface GigabitEthernet1/0/1 detail | include BPDU
         (repeat for 1/0/2 to 1/0/10; "received" must be 0 before bpduguard goes on)
      configure terminal
       interface range GigabitEthernet1/0/1 - 10
        spanning-tree portfast
        spanning-tree bpduguard enable
       exit
       spanning-tree mode rapid-pvst
      end
  Check
      show spanning-tree summary | include mode     expect  rapid-pvst
      show spanning-tree vlan 130                   expect  Gi1/0/1-10 Desg FWD, type "P2p Edge"
      show interfaces status err-disabled           expect  none
      Why: without portfast a controller port waits 30 s after any change upstream. That alone
      would fail the five-second test.
  Way back
      configure terminal
       spanning-tree mode pvst
       interface range GigabitEthernet1/0/1 - 10
        no spanning-tree portfast
        no spanning-tree bpduguard enable
      end

----------------------------------------------------------------------------------------
STEP 1.11   Carry the refrigeration network between the cores
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2, then SW-ADM-C1
  Impact     None.
  Commands
      SW-P1-C2
      configure terminal
       vlan 130
        name REFRIG
       exit
       interface Port-channel1
        switchport trunk allowed vlan add 130
      end

      SW-ADM-C1
      configure terminal
       interface Port-channel1
        switchport trunk allowed vlan add 130
      end
  Check
      Both: show interfaces Port-channel1 trunk        expect  130 in all three lists
      Both: show etherchannel summary                  expect  Po1(SU), both members (P)
      C2:   show spanning-tree vlan 130                expect  root port Po1
  Way back
      On C1, then C2:
      configure terminal
       interface Port-channel1
        switchport trunk allowed vlan remove 130
      end

----------------------------------------------------------------------------------------
STEP 1.12   Put C2 on the refrigeration network, not yet as a gateway
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2
  Impact     None.
  Commands
      configure terminal
       interface Vlan130
        description REFRIG - controllers, PLCs, ammonia gateways
        ip address 10.20.130.253 255.255.255.0
        no ip redirects
        no ip proxy-arp
        standby version 2
        standby 130 timers msec 250 msec 750
        standby 130 priority 100
        standby 130 preempt
        no shutdown
      end
  Check
      ping 10.20.130.1 source Vlan130       expect  replies (C1)
      ping 10.20.130.2 source Vlan130       expect  replies (PLC-101)
      ping 10.20.130.21 source Vlan130      expect  replies (EVAP-101)
      ping 10.20.130.31 source Vlan130      expect  replies (EVAP-111)
  Way back
      configure terminal
       no interface Vlan130
      end

----------------------------------------------------------------------------------------
STEP 1.13   Turn 10.20.130.1 into a shared address
----------------------------------------------------------------------------------------
  Switch     SW-ADM-C1, then SW-P1-C2
  Impact     MAY TRIP. Gateway gone for 1 to 3 s, all three rooms. Paste the C1 block in one go.
  Commands
      SW-ADM-C1
      configure terminal
       interface Vlan130
        standby version 2
        standby 130 timers msec 250 msec 750
        standby 130 priority 110
        standby 130 preempt delay minimum 180
        ip address 10.20.130.252 255.255.255.0
        standby 130 ip 10.20.130.1
      end

      Check C1 is Active (first check), then on SW-P1-C2
      configure terminal
       interface Vlan130
        standby 130 ip 10.20.130.1
      end
  Check
      C1: show standby vlan 130 brief   expect  Active, local, virtual 10.20.130.1
      C2: show standby vlan 130 brief   expect  Standby, active router 10.20.130.252
      C1: show standby vlan 130         expect  virtual MAC 0000.0c9f.f082
      SCADA                             expect  all 32 devices answering
  Way back
      SW-P1-C2 first:
      configure terminal
       interface Vlan130
        no standby 130 ip
      end
      then SW-ADM-C1, pasted in one go:
      configure terminal
       interface Vlan130
        no standby 130
        ip address 10.20.130.1 255.255.255.0
      end

----------------------------------------------------------------------------------------
STEP 1.14   Prove C2 can be the gateway
----------------------------------------------------------------------------------------
  Switch     SW-ADM-C1, from the CONSOLE, not SSH
  Impact     WILL TRIP any controller still using the old hardware address. All desks lose the
             servers for about 2 minutes.
  Commands
      configure terminal
       interface range vlan 20 , vlan 99 , vlan 130
        shutdown
      end
         ... run the checks, within 2 minutes ...
      configure terminal
       interface range vlan 20 , vlan 99 , vlan 130
        no shutdown
      end
  Check
      C2: show standby brief            expect  20, 99 and 130 Active on C2
      WATCH                             expect  under 5 s lost. Write the figures down
      SCADA                             expect  all 32 answering through C2
      ALARM TEST                        expect  confirmed
      A device that answers through C1 but not C2 has kept C1's old hardware address. Have the
      engineer restart that panel's network connection and repeat the step.
      After "no shutdown", C1 takes the gateways back 180 s later. Wait for it.
      C1: show standby brief            expect  Active for 20, 99 and 130
  Way back
      The second command block is the way back.

----------------------------------------------------------------------------------------
STEP 1.15   Prove the servers can use C2
----------------------------------------------------------------------------------------
  Switch     SW-SRV-1, from the CONSOLE
  Impact     Under 1 s expected, all server traffic.
  Commands
      configure terminal
       interface TenGigabitEthernet1/1/1
        shutdown
      end
         ... run the checks ...
      configure terminal
       interface TenGigabitEthernet1/1/1
        no shutdown
      end
  Check
      show spanning-tree vlan 20      expect  Te2/1/1 Root FWD while Te1/1/1 is down
      WATCH                           expect  under 5 s lost. Write the figure down
  Way back
      The second command block is the way back.

  Reset the panels in all three rooms. CLOSE. Expected finish 02:30.

========================================================================================
G  NIGHT 2   SUNDAY AUGUST 23, 22:00   COLD STORE 4 POWER; OFFICES AND PLANTS
========================================================================================

  Switches: SW-CS4-1, SW-ADM-C1, SW-P1-C2, SW-ADM-1, SW-ADM-2, SW-P1-N, SW-P1-S, SW-P2-1.
  SAVE on all of them. Steps 2.3 to 2.7 all add a link that comes up blocked.

----------------------------------------------------------------------------------------
STEP 2.1   Cold Store 4: second power supply
----------------------------------------------------------------------------------------
  Switch     SW-CS4-1
  Impact     None. The supply is hot-swap.
  Commands
      Hands: fit PWR-C5-1KWAC/2 in slot B. Plug it into the second wall circuit.
  Check
      show environment power        expect  1A OK and 1B OK, Sys Pwr Good, 1000 W each
  Way back
      Unplug and take out supply B.

----------------------------------------------------------------------------------------
STEP 2.2   Cold Store 4: new UPS and battery module
----------------------------------------------------------------------------------------
  Switch     SW-CS4-1
  Impact     None expected. The switch runs on supply B for about 5 minutes. The door panel supply
             is off for about a minute while it moves; tell Security.
  Commands
      Hands: mount UPS-2200LI and EBM-48 (4U; 10U are free), connect the module, plug the UPS
             into wall circuit 1 next to the old one. It must show online and charged.
      Hands: pull supply A from the old UPS, plug it into the new one. Move the door panel supply.
      Then pull supply B from the wall for 10 s and put it back.
  Check
      show environment power        expect  1A and 1B OK after each move
      UPS display                   expect  load about 780 W or less when every device is in
      WATCH                         expect  no loss at any point
  Way back
      Plug supply A and the door panel supply back into the old UPS.

----------------------------------------------------------------------------------------
STEP 2.3   Plant 2: second uplink by the street conduit
----------------------------------------------------------------------------------------
  Switch     SW-ADM-C1, then SW-P2-1
  Impact     None expected. The new link comes up blocked.
  Commands
      SW-ADM-C1
      configure terminal
       interface TwentyFiveGigE1/0/11
        description SW-P2-1 TenGigabitEthernet1/1/3 - F-09 str 5-6
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end

      SW-P2-1
      configure terminal
       interface TenGigabitEthernet1/1/3
        description SW-ADM-C1 TwentyFiveGigE1/0/11 - F-09 str 5-6
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end
      Hands: GLC-LH-SMD at both ends. Jumpers to F-09 str 5-6 (str 1-4 are Facilities).
  Check
      P2-1: show spanning-tree vlan 140      expect  Te1/1/1 Root FWD, Te1/1/3 Altn BLK
  Way back
      On SW-P2-1:
      configure terminal
       interface TenGigabitEthernet1/1/3
        shutdown
      end
      On SW-ADM-C1:
      configure terminal
       interface TwentyFiveGigE1/0/11
        shutdown
      end

----------------------------------------------------------------------------------------
STEP 2.4   Admin floor 2: second uplink to C2
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2, then SW-ADM-2
  Impact     None expected. The new link comes up blocked.
  Commands
      SW-P1-C2
      configure terminal
       interface TwentyFiveGigE1/0/10
        description SW-ADM-2 TenGigabitEthernet1/1/2 - F-01 str 15-16, patched at ADM data room to F-12 str 3-4
        switchport trunk native vlan 999
        switchport trunk allowed vlan 10,30,40,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end

      SW-ADM-2
      configure terminal
       interface TenGigabitEthernet1/1/2
        description SW-P1-C2 TwentyFiveGigE1/0/10 - F-12 str 3-4, patched at ADM data room to F-01 str 15-16
        switchport trunk native vlan 999
        switchport trunk allowed vlan 10,30,40,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end
      Hands: GLC-LH-SMD at both ends. Jumper F-12 str 3-4 to F-01 str 15-16 at the Admin panel.
  Check
      ADM-2: show spanning-tree vlan 10      expect  Te1/1/1 Root FWD, Te1/1/2 Altn BLK
  Way back
      On SW-ADM-2:
      configure terminal
       interface TenGigabitEthernet1/1/2
        shutdown
      end
      On SW-P1-C2:
      configure terminal
       interface TwentyFiveGigE1/0/10
        shutdown
      end

----------------------------------------------------------------------------------------
STEP 2.5   Admin floors 1 and 2: link between them
----------------------------------------------------------------------------------------
  Switch     SW-ADM-1, then SW-ADM-2
  Impact     None expected. The new link comes up blocked.
  Commands
      SW-ADM-1
      configure terminal
       interface TenGigabitEthernet1/1/2
        description SW-ADM-2 TenGigabitEthernet1/1/3 - F-15 str 3-4, patched at ADM data room to F-12 str 5-6
        switchport trunk native vlan 999
        switchport trunk allowed vlan 10,30,40,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end

      SW-ADM-2
      configure terminal
       interface TenGigabitEthernet1/1/3
        description SW-ADM-1 TenGigabitEthernet1/1/2 - F-12 str 5-6, patched at ADM data room to F-15 str 3-4
        switchport trunk native vlan 999
        switchport trunk allowed vlan 10,30,40,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end
      Hands: GLC-LH-SMD at both ends. Jumper F-15 str 3-4 to F-12 str 5-6 at the Admin panel.
  Check
      ADM-2: show spanning-tree vlan 10      expect  Te1/1/3 Altn BLK
      ADM-1: show spanning-tree vlan 10      expect  Te1/1/1 Root FWD, Te1/1/2 Desg FWD
  Way back
      On SW-ADM-2:
      configure terminal
       interface TenGigabitEthernet1/1/3
        shutdown
      end
      On SW-ADM-1:
      configure terminal
       interface TenGigabitEthernet1/1/2
        shutdown
      end

----------------------------------------------------------------------------------------
STEP 2.6   Plant 1 north: second uplink to C1
----------------------------------------------------------------------------------------
  Switch     SW-ADM-C1, then SW-P1-N
  Impact     None expected. The new link comes up blocked.
  Commands
      SW-ADM-C1
      configure terminal
       interface TwentyFiveGigE1/0/10
        description SW-P1-N TenGigabitEthernet1/1/2 - F-01 str 17-18, patched at P1 MDF to F-10 str 3-4
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end

      SW-P1-N
      configure terminal
       interface TenGigabitEthernet1/1/2
        description SW-ADM-C1 TwentyFiveGigE1/0/10 - F-10 str 3-4, patched at P1 MDF to F-01 str 17-18
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end
      Hands: GLC-LH-SMD at both ends. Jumper F-10 str 3-4 to F-01 str 17-18 at P1 MDF.
  Check
      P1-N: show spanning-tree vlan 140      expect  Te1/1/1 Root FWD, Te1/1/2 Altn BLK
  Way back
      On SW-P1-N:
      configure terminal
       interface TenGigabitEthernet1/1/2
        shutdown
      end
      On SW-ADM-C1:
      configure terminal
       interface TwentyFiveGigE1/0/10
        shutdown
      end

----------------------------------------------------------------------------------------
STEP 2.7   Plant 1 north and south: link between them
----------------------------------------------------------------------------------------
  Switch     SW-P1-N, then SW-P1-S
  Impact     None expected. The new link comes up blocked.
  Commands
      SW-P1-N
      configure terminal
       interface TenGigabitEthernet1/1/3
        description SW-P1-S TenGigabitEthernet1/1/2 - F-10 str 5-6, patched at P1 MDF to F-11 str 3-4
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end

      SW-P1-S
      configure terminal
       interface TenGigabitEthernet1/1/2
        description SW-P1-N TenGigabitEthernet1/1/3 - F-11 str 3-4, patched at P1 MDF to F-10 str 5-6
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end
      Hands: GLC-LH-SMD at both ends. Jumper F-10 str 5-6 to F-11 str 3-4 at P1 MDF.
  Check
      P1-S: show spanning-tree vlan 140      expect  Te1/1/1 Root FWD, Te1/1/2 Altn BLK
  Way back
      On SW-P1-S:
      configure terminal
       interface TenGigabitEthernet1/1/2
        shutdown
      end
      On SW-P1-N:
      configure terminal
       interface TenGigabitEthernet1/1/3
        shutdown
      end

----------------------------------------------------------------------------------------
STEP 2.8   Prove the five rooms on their second uplinks
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2 and SW-ADM-C1
  Impact     One or two seconds per room. Plant 2 takes the Fish Dock with it.
  Commands
      One port at a time. Run the check before "no shutdown", and wait 1 minute between ports.
      configure terminal
       interface (port from the list)
        shutdown
         ... check ...
        no shutdown
      end
        On SW-P1-C2     TwentyFiveGigE1/0/5   SW-P2-1
                        TwentyFiveGigE1/0/4   SW-P1-S
                        TwentyFiveGigE1/0/3   SW-P1-N
        On SW-ADM-C1    TwentyFiveGigE1/0/6   SW-ADM-1
                        TwentyFiveGigE1/0/7   SW-ADM-2
  Check
      From C1, ping the switch that just lost its first uplink: 10.20.90.15 (P2-1), .14 (P1-S),
      .13 (P1-N), .11 (ADM-1), .12 (ADM-2)      expect  replies within 2 s
  Way back
      "no shutdown" on the port.

  CLOSE.

========================================================================================
H  NIGHT 3   SUNDAY AUGUST 30, 22:00   FISH DOCK
========================================================================================

  Switches: SW-DOCK-1, SW-P1-C2, SW-P2-1. SAVE on all three. Needs the Pass report for F-16.
  No refrigeration room is touched.

----------------------------------------------------------------------------------------
STEP 3.1   Fish Dock: faster spanning tree
----------------------------------------------------------------------------------------
  Switch     SW-DOCK-1
  Impact     Fish Dock only, up to 45 s.
  Commands
      configure terminal
       spanning-tree mode rapid-pvst
      end
  Check
      show spanning-tree summary | include mode     expect  rapid-pvst
      show spanning-tree root                       expect  root b08b.d0a4.1c00 on Gi1/0/25
  Way back
      configure terminal
       spanning-tree mode pvst
      end

----------------------------------------------------------------------------------------
STEP 3.2   Fish Dock: its own uplink to C2
----------------------------------------------------------------------------------------
  Switch     SW-P1-C2, then SW-DOCK-1
  Impact     Fish Dock, a second or two. The new link becomes the working one.
  Commands
      SW-P1-C2
      configure terminal
       interface TwentyFiveGigE1/0/11
        description SW-DOCK-1 GigabitEthernet1/0/26 - F-06 str 3-4, patched at P2-1 to F-16 str 1-2
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk
        no shutdown
      end

      SW-DOCK-1
      configure terminal
       interface GigabitEthernet1/0/26
        description SW-P1-C2 TwentyFiveGigE1/0/11 - F-16 str 1-2, patched at P2-1 to F-06 str 3-4
        switchport trunk native vlan 999
        switchport trunk allowed vlan 30,40,50,60,140,150,160,900
        switchport mode trunk

… (the rest is in the original file)
```

## Condition4\_Recommendation\_Memo.docx

[Open the file](output/Condition4_Recommendation_Memo.docx) · Word document, 161 KB

**To:** Cynthia Pruitt, Director of IT **Copies:** Otis Garcia, Maxine Peterson, Robert Fox  
**From:** Senior Network Administrator **Date:** July 17, 2026

#### Recommendation

Approve the design below and sign the orders on Monday, July 20. It costs **\$53,206.73 all-in**, which is \$6,793.27 under the \$60,000 ceiling. It brings Blast Freezer 3 up by September 11, finishes the installation on September 20, and puts the signed test records Condition 4 asks for in Maxine's hands by October 9, three weeks before the October 30 deadline.

**Do not accept Justin Robinson's proposal.** It would leave Condition 4 open. We buy the parts we need from his price list.

Two decisions come with your signature: one lasting exception to our own rules and one temporary one. Both are under "Where this breaks our own rules".

#### What is wrong today

Two large switches run the campus: C1 in the Admin data room and C2 in Plant 1. Refrigeration monitoring depends on C1 alone.

- **If C1 fails, everything stops.** The address every refrigeration controller talks through exists only on C1. The SCADA server has one link, to C1. Both firewalls, which carry the alarm calls, plug into C1.

- **One trench feeds three rooms.** Cold Store 4, Cold Store 6 and the Engine Room all depend on the duct bank from Admin. Cold Store 6, where product was lost in February, hangs off the end of Cold Store 4.

- **Each refrigeration switch has one power supply,** and the UPS batteries date from 2018 to 2021.

- **Three settings would spoil a second cable if we just plugged one in.** One would keep controllers cut off for 30 seconds after a failure; they give up after five. One hides Cold Store 6 from the protection against network loops. One makes the 2015 Engine Room switch the center of the camera and wireless traffic.

#### What we change, and why

(picture)

Every room gets a second way out. The four refrigeration rooms form a ring that reaches C1 by the trench and C2 by the yard tray. The design is sized for every approved device, not just those installed today.

- **A ring for refrigeration.** The two new Blast Freezer 3 cables join it to the Engine Room and to Cold Store 6. With the cables we have, that closes a loop through all four rooms. Cut any one cable or pathway and the traffic goes the other way. We expect a gap of under two seconds; the limit is five.

- **C2 becomes a true standby for C1.** The controllers keep the address they have, so no vendor visit. C1 and C2 share it. One firewall and one server link move to C2.

- **New switches** in the Engine Room, Cold Store 6 and Blast Freezer 3, and a second power supply in all four refrigeration rooms: one on the UPS, one on the wall.

- **New battery backup (UPS) in all four rooms.** The fullest, Blast Freezer 3, runs 49 minutes on batteries at the end of their life. The requirement is 30. They plug into the outlets already there.

- **Second links for the offices, plants and Fish Dock.** The dock needs a new cable, because today it dies with the Plant 2 switch, and Condition 4 lets one failure take down only one room.

#### What it costs

| **Item**                                                                     | **Before tax**  | **All-in**      |
|------------------------------------------------------------------------------|-----------------|-----------------|
| Blast Freezer 3: switch, second supply, license, four camera power injectors | \$6,606.00      | \$7,867.75      |
| Engine Room and Cold Store 6: two switches, second supplies, licenses        | \$11,700.00     | \$13,934.70     |
| Cold Store 4: second power supply                                            | \$720.00        | \$857.52        |
| UPS and battery module, four rooms                                           | \$10,720.00     | \$12,767.52     |
| New fiber cable to the Fish Dock, installed and tested                       | \$6,850.00      | \$8,158.35      |
| Plug-in fiber modules and patch cables for the second links, with spares     | \$8,078.00      | \$9,620.90      |
| **Total**                                                                    | **\$44,674.00** | **\$53,206.73** |

All-in means the NS-07 way: \$44,674.00 of items, \$4,065.33 sales tax at 9.1%, and \$4,467.40 contingency at 10%. Our own labor is left out. Rounding makes the all-in lines add to one cent more than the total. The full list is in the workbook.

#### Why not the Fairhaven proposal

It comes to \$54,976.56 figured our way, or \$59,645.28 with the four electrical circuits its UPS units need and the proposal leaves out. Under the ceiling, but:

- **Cold Store 6 still has one cable in and out.** Cold Store 4 gets a second, in the same trench as the first. Blast Freezer 3 gets two links in one cable.

- **It merges C1 and C2 into one switch, tied together only across the pipe bridge** that a boom truck hit in 2024. Lose the bridge and both halves believe they are in charge.

- **Both firewalls stay on C1,** so the alarm path still fails with it.

- **Parts of it cannot be built.** It uses fiber strands that failed the May test, and 10-gigabit links over old fiber seven times longer than that equipment can reach.

- **The equipment is undersized.** Cold Store 6 gets 24 ports for 29 devices. Blast Freezer 3's four heated cameras need 60 watts each from ports that give 30. Two of the four UPS units fall short of 30 minutes on worn batteries.

#### What we are not doing

- **New fiber over the yard tray** (\$31,600 before tax): 16 weeks, so November 9, and it needs a refrigeration shutdown. The old fiber there tests good, and two links side by side carry the load.

- **New fiber to Cold Store 6 over the roof** (\$12,400 before tax): it takes Cold Store 6 off the network for two nights. The existing cable is good enough once there is a second way in.

- **A bigger switch for the Blast Freezer 3 cameras:** 11 weeks, so October 5. Too late. Four \$189 injectors do the job.

- **Changing any controller address.**

#### Where this breaks our own rules

| **Rule**                                                                                                 | **What we do instead**                                                                                           | **Why**                                                                                                                                           |
|----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| NS-07 section 1: the two core switches take addresses .2 and .3 on every network. **Lasting exception.** | On the refrigeration network they take .252 and .253.                                                            | Two compressor controllers already have .2 and .3, and their addresses cannot change before November.                                             |
| NS-07 section 2: assign only strands that passed their last test. **Temporary exception.**               | The plan names strands in three cables not yet built: two to Blast Freezer 3, one to the Fish Dock.              | We have to plan now. Nothing is plugged in until the test report says Pass. Ends when the reports are in.                                         |
| Robert's rule: one refrigeration room a night.                                                           | August 9 trips the controllers in all three rooms. September 20 touches Blast Freezer 3 as well as Cold Store 6. | The shared address serves all three rooms and can only move once. The ring's last cable has an end in each room. **Robert has to agree to both.** |

Exceptions to NS-07 approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### What risk is left

- **There is no spare night for Blast Freezer 3.** Switches are due August 31 and the only open night before September 11 is September 6. Fairhaven commits to September 4 only if we order by July 24. If only one switch arrives, it goes to Blast Freezer 3 and the old Engine Room switch carries it.

- **Cold Store 6 stays as exposed as it was in February until September 20.**

- **After one failure there is no second spare way until it is repaired.** The pipe bridge cable has no good spare strands left; Facilities should repair the six that failed.

- **A refrigeration room still goes dark if its own switch fails.** Condition 4 allows this. We will keep the old Engine Room switch as a ready spare.

- **Old batteries.** The 30 minutes holds only if the UPS units are tested every year and batteries replaced at 80% of their new runtime. The 80% is our figure; the letter gives none.

- **Not covered:** losing the whole Admin data room, its servers, or the carrier circuit. Ms. Schmidt is handling those separately.

#### Dates

| **Date**               | **What happens**                                                         | **Who is affected**                                                                                                     |
|------------------------|--------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| Mon July 20            | Orders signed. Robert gets every date below.                             |                                                                                                                         |
| Sun Aug 9              | C1 and C2 share the load; one firewall and one server link move to C2    | **All 32 controllers will trip.** People at the panels in all three rooms. Desks lose the servers for about two minutes |
| Sun Aug 23             | Cold Store 4 power; second links for offices and plants                  | A second or two per office or plant room                                                                                |
| Sun Aug 30             | Fish Dock second link                                                    | Fish Dock, under a minute                                                                                               |
| Sun Sept 6             | New Engine Room switch; Blast Freezer 3 connected                        | 14 Engine Room controllers, one at a time                                                                               |
| **Fri Sept 11**        | **Blast Freezer 3 refrigeration network and cameras working**            |                                                                                                                         |
| Sun Sept 20            | New Cold Store 6 switch; ring closed                                     | 8 Cold Store 6 controllers, one at a time                                                                               |
| Sept 24, 27, 29, Oct 1 | Failover tests: Blast Freezer 3, Engine Room, Cold Store 4, Cold Store 6 | None expected. People at the panels each night; in all four rooms on Sept 24                                            |
| **Fri Oct 9**          | **Test records and final uplink schedule to the insurer**                |                                                                                                                         |

All work is 10 p.m. to 4 a.m. August 2, August 16 and September 13 are left clear. Four nights are held in reserve: September 22 and October 4, 6 and 8.

#### What I need

- **Cynthia:** orders and the exceptions signed July 20.

- **Robert:** agreement to August 9 and September 20, and people at the panels on the nights shown. Cold Store 4 alone takes 40 minutes to reset.

- **Maxine:** send Ms. Schmidt the "Uplink schedule" and "Failure check" sheets now, as a design, not as proof the condition is closed. Ask her to confirm by July 24 that 80% battery life is the right reading of 4.5. Until the tests are signed we should not tell her it is closed.

## Condition4\_Workbook.xlsx

[Open the file](output/Condition4_Workbook.xlsx) · Excel workbook, 50 KB

**Sheet: Cost**

| Priced list: hardware, software and services |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Prices are from Fairhaven contract list SPS-2025 and the Marine Reach field-service quotes, before tax. All-in cost is figured the NS-07 section 6 way: items + 9.1% sales tax + contingency at 10% of the pre-tax items. Our own labor is left out, as you asked. Blue figures are inputs. |   |   |   |   |   |   |   |   |   |
|   | Order date | 2026-07-20 |   |   |   |   |   |   |   |
| # | Part | What it is | Qty | Unit \$ | Extended \$ | Lead (wks) | Arrives by | First needed | Room or link it is for |
| Hardware |   |   |   |   |   |   |   |   |   |
| 1 | C9200L-48P-4X-E | 48-port PoE+ switch, one 1000 W supply | 3 | 4350 | 13050 | 6 | 2026-08-31 | 2026-09-06 | ENG-1 (replaces SW-ENG-1), CS6-1 (replaces SW-CS6-1), BF3-1 (new). One each. |
| 2 | PWR-C5-1KWAC/2 | Second 1000 W supply for C9200L-48P | 4 | 720 | 2880 | 4 | 2026-08-17 | 2026-08-23 | ENG-1, CS6-1, BF3-1, and the existing SW-CS4-1. One each. Puts supply B on the second wall circuit. |
| 3 | INJ-BT60 | Single-port 60 W PoE injector | 4 | 189 | 756 | 1 | 2026-07-27 | 2026-09-04 | BF3-1: the four heated PTZ cameras, CAM-P-101 to 104. The switch port gives 30 W at most; each camera needs 60 W. |
| 4 | UPS-2200LI | UPS, 2200 VA / 1980 W, plug 5-20P | 4 | 1790 | 7160 | 3 | 2026-08-10 | 2026-08-23 | CS4-1, CS6-1, ENG-1, BF3-1. One each. Fits the 5-20R outlets already in the rooms. |
| 5 | EBM-48 | External battery module for UPS-2200LI | 4 | 890 | 3560 | 3 | 2026-08-10 | 2026-08-23 | CS4-1, CS6-1, ENG-1, BF3-1. One each. Without it none of the four rooms holds 30 minutes on worn batteries. |
| 6 | SFP-10G-LR-S | 10G optic, single-mode | 8 | 540 | 4320 | 2 | 2026-08-03 | 2026-08-09 | SRV-1 to C2 (2). Firewall B to C2 (2). BF3-1 to ENG-1 (2). BF3-1 to CS6-1 (2). |
| 7 | SFP-10G-SR-S | 10G optic, multimode | 2 | 260 | 520 | 2 | 2026-08-03 | 2026-09-06 | ENG-1 to C1, on F-04 and F-03 (2). |
| 8 | GLC-SX-MMD | 1G optic, multimode | 2 | 140 | 280 | 2 | 2026-08-03 | 2026-09-06 | ENG-1 to C2, second strand pair on F-05 (2). The first pair reuses optics we own. |
| 9 | GLC-LH-SMD | 1G optic, single-mode | 14 | 165 | 2310 | 2 | 2026-08-03 | 2026-08-23 | ADM-2 to C2 (2). ADM-1 to ADM-2 (2). P1-N to C1 (2). P1-N to P1-S (2). P2-1 to C1 (2). DOCK-1 to C2 (2). Spare pair (2), which is also the Blast Freezer 3 fallback. |
| 10 | PATCH-LC-2M | LC duplex jumper, 2 m | 36 | 18 | 648 | 1 | 2026-07-27 | 2026-08-09 | 30 for the new links (25 OS2, 3 OM3, 2 OM1) and 6 spares (3 OS2, 1 OM3, 2 OM1). State the fiber type on the order. |
| Software |   |   |   |   |   |   |   |   |   |
| 11 | C9200L-DNA-E-3Y | DNA Essentials license, 3-year term | 3 | 780 | 2340 | 1 | 2026-07-27 | 2026-09-06 | One for each new C9200L. Mandatory with the switch. |
| Services |   |   |   |   |   |   |   |   |   |
| 12 | SVC-FIB-DOCK | 12-strand OS2, P2-1 to DOCK-1 in the dock tray, installed and tested (quote MR-2614) | 1 | 6850 | 6850 | 5 | 2026-08-24 | 2026-08-30 | DOCK-1. Lets the Fish Dock reach the core without passing through the Plant 2 switch. Shown as F-16 in these files; Joe Ryan to confirm the number. |
| Items before tax |   |   |   |   | 44674 |   |   |   |   |
| Sales tax, Bellingham, 9.1% |   |   |   |   | 4065.33 |   |   |   |   |
| Contingency, 10% of pre-tax items |   |   |   |   | 4467.4 |   |   |   |   |
| All-in cost |   |   |   |   | 53206.7 |   |   |   |   |
| Ceiling |   |   |   |   | 60000 |   |   |   |   |
| Under the ceiling by |   |   |   |   | 6793.27 |   |   |   |   |
| Where the money goes |   |   |   |   |   |   |   |   |   |
|   | Area |   |   |   | Before tax \$ |   | All-in \$ |   |   |
|   | Two new switches and a second supply for each: Engine Room, Cold Store 6 |   |   |   | 11700 |   | 13934.7 |   |   |
|   | Blast Freezer 3: switch, second supply, license, four injectors |   |   |   | 6606 |   | 7867.75 |   |   |
|   | Cold Store 4: second supply for the switch it has |   |   |   | 720 |   | 857.52 |   |   |
|   | Battery units (UPS and battery module), four refrigeration rooms |   |   |   | 10720 |   | 12767.5 |   |   |
|   | New fiber to the Fish Dock |   |   |   | 6850 |   | 8158.35 |   |   |
|   | Optics and jumpers for the second paths |   |   |   | 8078 |   | 9620.9 |   |   |
|   | Total (matches the list above) |   |   |   | 44674 |   | 53206.7 |   |   |
| On hand and being reused (no cost) |   |   |   |   |   |   |   |   |   |
|   | Both C9500-24Y4C core switches |   | No license upgrade. The gateway sharing we need already runs on them for ten other networks. |   |   |   |   |   |   |
|   | SW-CS4-1, SW-SRV-1, SW-ADM-1, SW-ADM-2, SW-P1-N, SW-P1-S, SW-P2-1, SW-DOCK-1 |   | All stay. SW-CS4-1 gains a second supply. |   |   |   |   |   |   |
|   | Both FortiGate 200F firewalls |   | Firewall A stays on its 2 m DAC to C1. Firewall B's DAC is freed and kept as a spare. |   |   |   |   |   |   |
|   | Optics in service |   | These stay where they are. 10G-LR: C1 to C2 (4), ADM-1 (2), ADM-2 (2), P1-N (2), P1-S (2), P2-1 (2). 10G-SR: CS4-1 (2), SRV-1 (2). 1G-SX: DOCK-1 to P2-1 (2), CS4-1 to CS6-1 (2, one moves to the new CS6-1 switch). |   |   |   |   |   |   |
|   | 1G-SX optics at the Engine Room |   | Two are reused on the first strand pair of F-05. The other two come off the old C1 to ENG-1 link and become spares. |   |   |   |   |   |   |
|   | Fiber |   | F-01, F-03 to F-12 and F-15 as they are. F-13 and F-14 come with the Blast Freezer 3 building contract. |   |   |   |   |   |   |
|   | SW-ENG-1 (old 2960X, 48 ports, 740 W) |   | Keep it on the shelf, configured, as an emergency spare after September 20. SW-CS6-1 (old) can go. |   |   |   |   |   |   |

**Sheet: Uplink schedule**

| Squalicum Pacific Seafoods: schedule of uplinks, waterfront campus |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Policy CHM-PR-118204, Condition 4, item 4.6. Design dated July 17, 2026. "New" links are planned for the date shown; nothing marked new is in service yet. |   |   |   |   |   |   |   |   |   |
| C1 is the core switch in the Admin data room. C2 is the core switch in the Plant 1 mezzanine. Every telecom room is reached by at least two separate ways. Strand numbers are those of Facilities' fiber plant record, revised June 30, 2026. |   |   |   |   |   |   |   |   |   |
| Telecom room | Way | From (switch and port) | To (switch and port) | Cable and strands | Pathway | Length (m) | Speed | State | Where it goes from there |
| Refrigeration rooms (Condition 4.2) |   |   |   |   |   |   |   |   |   |
| ENG-1<br>Engine Room | 1 | SW-ENG-1 Te1/1/1 | SW-ADM-C1 Twe1/0/12 | F-04 str 3-4<br>F-03 str 5-6 | Duct bank | 285 | 10G | New, Sep 6, 2026 | Ends at C1. Joined by a jumper at the Cold Store 4 panel; does not pass through the Cold Store 4 switch. |
|   | 2a | SW-ENG-1 Te1/1/2 | SW-P1-C2 Twe1/0/6 | F-05 str 1-2 | Yard tray | 240 | 1G | New switch, existing fiber, Sep 6, 2026 | Ends at C2. 2a and 2b work as one 2 Gb link. |
|   | 2b | SW-ENG-1 Te1/1/3 | SW-P1-C2 Twe1/0/7 | F-05 str 3-4 | Yard tray | 240 | 1G | New, Sep 6, 2026 | Ends at C2. |
|   | What the ways share: Nothing. Way 1 is the duct bank to C1. Way 2 is the yard tray to C2. |   |   |   |   |   |   |   |   |
| CS4-1<br>Cold Store 4 | 1 | SW-CS4-1 Te1/1/1 | SW-ADM-C1 Twe1/0/8 | F-03 str 1-2 | Duct bank | 195 | 10G | In service | Ends at C1. |
|   | 2 | SW-CS4-1 Te1/1/2 | SW-CS6-1 Te1/1/1 | F-08 str 1-2 | Roof conduit | 140 | 1G | New switch, existing fiber, Sep 20, 2026 | From CS6-1 by F-13 (BF3 conduit west) to BF3-1, F-14 (BF3 conduit south) to ENG-1, F-05 (yard tray) to C2. |
|   | What the ways share: Nothing. Way 2 reaches C2 without using the duct bank. |   |   |   |   |   |   |   |   |
| CS6-1<br>Cold Store 6 | 1 | SW-CS6-1 Te1/1/1 | SW-CS4-1 Te1/1/2 | F-08 str 1-2 | Roof conduit | 140 | 1G | New switch, existing fiber, Sep 20, 2026 | From CS4-1 by F-03 (duct bank) to C1. |
|   | 2 | SW-CS6-1 Te1/1/2 | SW-BF3-1 Te1/1/2 | F-13 str 1-2 | BF3 conduit west | 75 | 10G | New, Sep 20, 2026 | From BF3-1 by F-14 (BF3 conduit south) to ENG-1, then F-05 (yard tray) to C2, or F-04 and F-03 (duct bank) to C1. |
|   | What the ways share: Nothing, as long as the yard tray or the duct bank stands. Either one alone is enough. |   |   |   |   |   |   |   |   |
| BF3-1<br>Blast Freezer 3 | 1 | SW-BF3-1 Te1/1/1 | SW-ENG-1 Te1/1/4 | F-14 str 1-2 | BF3 conduit south | 110 | 10G | New, Sep 6, 2026 | From ENG-1 by F-05 (yard tray) to C2, or F-04 and F-03 (duct bank) to C1. |
|   | 2 | SW-BF3-1 Te1/1/2 | SW-CS6-1 Te1/1/2 | F-13 str 1-2 | BF3 conduit west | 75 | 10G | New, Sep 20, 2026 | From CS6-1 by F-08 (roof conduit) to CS4-1, then F-03 (duct bank) to C1. |
|   | What the ways share: Nothing at the room. In service with way 1 only from September 11; way 2 is in before first product on September 28. |   |   |   |   |   |   |   |   |
| Not yet tested: cables F-13 and F-14 are being installed by the Blast Freezer 3 contractor and are due August 28, 2026. Cable F-16 is a new 12-strand cable ordered for the dock tray. The strands shown for these three go into use only after they pass test; if a strand fails, the next pair that … |   |   |   |   |   |   |   |   |   |
| Power in each refrigeration room: each switch has two supplies, A on the UPS and B on a separate wall circuit. The UPS carries the full design load for at least 49 minutes with batteries at the end of their service life (80% of new capacity). |   |   |   |   |   |   |   |   |   |
| Core and server rooms |   |   |   |   |   |   |   |   |   |
| ADM-DC<br>Admin data room | Core | SW-ADM-C1 Twe1/0/1 | SW-P1-C2 Twe1/0/1 | F-01 str 1-2 | Pipe bridge | 285 | 10G | In service | C1 to C2. The two strand pairs work as one 20 Gb link. |
|   | Core | SW-ADM-C1 Twe1/0/2 | SW-P1-C2 Twe1/0/2 | F-01 str 3-4 | Pipe bridge | 285 | 10G | In service | C1 to C2. |
|   | Servers 1 | SW-SRV-1 (member 1) Te1/1/1 | SW-ADM-C1 Twe1/0/5 | Data room patch | Inside the room | - | 10G | In service | Ends at C1. |
|   | Servers 2 | SW-SRV-1 (member 2) Te2/1/1 | SW-P1-C2 Twe1/0/9 | F-01 str 11-12 | Pipe bridge | 285 | 10G | New, Aug 9, 2026 | Ends at C2. The SCADA server has one network card on each member of SW-SRV-1. |
|   | Firewall A | SPS-FW-A x1 | SW-ADM-C1 Twe1/0/3 | 2 m cable in the rack | Inside the room | - | 10G | In service | Ends at C1. |
|   | Firewall B | SPS-FW-B x1 | SW-P1-C2 Twe1/0/8 | F-01 str 13-14 | Pipe bridge | 285 | 10G | New, Aug 9, 2026 | Ends at C2. Today both firewalls are on C1. |
|   | What the ways share: Nothing between way 1 and way 2 for the servers, or between firewall A and firewall B. |   |   |   |   |   |   |   |   |
| P1-MDF<br>Plant 1 mezzanine | Core | SW-P1-C2 Twe1/0/1 | SW-ADM-C1 Twe1/0/1 | F-01 str 1-2 | Pipe bridge | 285 | 10G | In service | C2 to C1 across the pipe bridge. |
|   | Core | SW-P1-C2 Twe1/0/2 | SW-ADM-C1 Twe1/0/2 | F-01 str 3-4 | Pipe bridge | 285 | 10G | In service | C2 to C1 across the pipe bridge. |
|   | Other | SW-P1-C2 Twe1/0/6, 1/0/7, 1/0/5 | SW-ADM-C1 Twe1/0/12, 1/0/11 | F-05, F-04, F-03<br>F-06, F-09 | Yard tray, duct bank<br>Wharf tray, street conduit | - | 2G<br>1G | New, Aug 23 and Sep 6, 2026 | If the pipe bridge is lost, traffic between C2 and C1 goes by way of ENG-1 and P2-1. |
|   | What the ways share: The two core strand pairs share the pipe bridge. The other two routes do not use it. |   |   |   |   |   |   |   |   |
| Other telecom rooms (Condition 4.3) |   |   |   |   |   |   |   |   |   |
| ADM-1<br>Admin, floor 1 | 1 | SW-ADM-1 Te1/1/1 | SW-ADM-C1 Twe1/0/6 | F-15 str 1-2 | ADM floor 1 ceiling | 40 | 10G | In service | Ends at C1. |
|   | 2 | SW-ADM-1 Te1/1/2 | SW-ADM-2 Te1/1/3 | F-15 str 3-4<br>F-12 str 5-6 | ADM floor 1 ceiling<br>ADM riser | 85 | 1G | New, Aug 23, 2026 | From ADM-2 by F-12 and F-01 (pipe bridge) to C2. |
|   | What the ways share: Cable F-15 inside the building. Losing it affects this room only. |   |   |   |   |   |   |   |   |
| ADM-2<br>Admin, floor 2 | 1 | SW-ADM-2 Te1/1/1 | SW-ADM-C1 Twe1/0/7 | F-12 str 1-2 | ADM riser | 45 | 10G | In service | Ends at C1. |
|   | 2 | SW-ADM-2 Te1/1/2 | SW-P1-C2 Twe1/0/10 | F-12 str 3-4<br>F-01 str 15-16 | ADM riser<br>Pipe bridge | 330 | 1G | New, Aug 23, 2026 | Ends at C2. Joined by a jumper in the Admin data room. |
|   | What the ways share: Cable F-12 inside the building. Losing it affects this room only. |   |   |   |   |   |   |   |   |
| P1-N<br>Plant 1, north | 1 | SW-P1-N Te1/1/1 | SW-P1-C2 Twe1/0/3 | F-10 str 1-2 | P1 riser north | 60 | 10G | In service | Ends at C2. |
|   | 2 | SW-P1-N Te1/1/2 | SW-ADM-C1 Twe1/0/10 | F-10 str 3-4<br>F-01 str 17-18 | P1 riser north<br>Pipe bridge | 345 | 1G | New, Aug 23, 2026 | Ends at C1. Joined by a jumper in the Plant 1 mezzanine. |
|   | What the ways share: Cable F-10 inside the building. Losing it affects this room only. |   |   |   |   |   |   |   |   |
| P1-S<br>Plant 1, south | 1 | SW-P1-S Te1/1/1 | SW-P1-C2 Twe1/0/4 | F-11 str 1-2 | P1 riser south | 85 | 10G | In service | Ends at C2. |
|   | 2 | SW-P1-S Te1/1/2 | SW-P1-N Te1/1/3 | F-11 str 3-4<br>F-10 str 5-6 | P1 riser south<br>P1 riser north | 145 | 1G | New, Aug 23, 2026 | From P1-N by F-10 and F-01 (pipe bridge) to C1. |
|   | What the ways share: Cable F-11 inside the building. Losing it affects this room only. |   |   |   |   |   |   |   |   |
| P2-1<br>Plant 2 | 1 | SW-P2-1 Te1/1/1 | SW-P1-C2 Twe1/0/5 | F-06 str 1-2 | Wharf tray | 130 | 10G | In service | Ends at C2. |
|   | 2 | SW-P2-1 Te1/1/3 | SW-ADM-C1 Twe1/0/11 | F-09 str 5-6 | Street conduit | 410 | 1G | New, Aug 23, 2026 | Ends at C1. |
|   | What the ways share: Nothing. |   |   |   |   |   |   |   |   |
| DOCK-1<br>Fish Dock | 1 | SW-DOCK-1 Gi1/0/26 | SW-P1-C2 Twe1/0/11 | F-16 str 1-2<br>F-06 str 3-4 | Dock tray<br>Wharf tray | 225 | 1G | New, Aug 30, 2026 | Ends at C2. Joined by a jumper at the Plant 2 panel; does not pass through the Plant 2 switch. |
|   | 2 | SW-DOCK-1 Gi1/0/25 | SW-P2-1 Te1/1/2 | F-07 str 1-2 | Dock tray | 95 | 1G | In service | From P2-1 by F-09 (street conduit) to C1. |
|   | What the ways share: The dock tray. Losing it affects this room only. |   |   |   |   |   |   |   |   |

**Sheet: Failure check**

| What happens when one thing fails |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One item is failed at a time in a model of the finished design (September 20, 2026 onward), using the spanning-tree costs and the planned traffic for every device. Design result only: the measured interruption comes from the failover tests of September 24 to October 1. |   |   |   |   |   |   |
| Kind of failure | Item that fails | Refrigeration monitoring | Alarm path to the monitoring center | Rooms that lose network service | Busiest uplink | Which uplink that is, and why the room stays up |
| No failure | Normal running | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Core switch | C1, Admin core switch | Continues at all four | Continues | None | 0.5812 | ENG-1 to C2. Firewall B, the servers and all rooms move to C2. C2 takes over the 10.20.130.1 gateway address. |
| Core switch | C2, Plant 1 core switch | Continues at all four | Continues | None | 0.5069 | P1-N to C1. Everything stays on C1. |
| Pathway | ADM floor 1 ceiling (F-15) | Continues at all four | Continues | ADM-1 | 0.306 | CS4-1 to CS6-1. |
| Pathway | ADM riser (F-12) | Continues at all four | Continues | ADM-2 | 0.306 | CS4-1 to CS6-1. |
| Pathway | BF3 conduit south (F-14) | Continues at all four | Continues | None | 0.6019 | CS4-1 to CS6-1. BF3-1 goes by CS6-1 and CS4-1. |
| Pathway | BF3 conduit west (F-13) | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. CS6-1 stays on CS4-1, BF3-1 on ENG-1. |
| Pathway | Dock tray (F-07, F-16) | Continues at all four | Continues | DOCK-1 | 0.306 | CS4-1 to CS6-1. Both dock cables are in this tray. One room, as 4.3 allows. |
| Pathway | Duct bank (F-03, F-04) | Continues at all four | Continues | None | 0.5812 | ENG-1 to C2. CS4-1, CS6-1 and BF3-1 go round the ring to ENG-1 and over the yard tray to C2. |
| Pathway | P1 riser north (F-10) | Continues at all four | Continues | P1-N | 0.306 | CS4-1 to CS6-1. |
| Pathway | P1 riser south (F-11) | Continues at all four | Continues | P1-S | 0.306 | CS4-1 to CS6-1. |
| Pathway | Pipe bridge (F-01) | Continues at all four | Continues | None | 0.3796 | P2-1 to C1. C1 and C2 stay joined through ENG-1 and P2-1. |
| Pathway | Roof conduit (F-08) | Continues at all four | Continues | None | 0.2395 | SRV-1 to C1. CS6-1 goes by BF3-1 and ENG-1. |
| Pathway | Street conduit (F-09) | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. P2-1 stays on C2. |
| Pathway | Wharf tray (F-06) | Continues at all four | Continues | None | 0.3776 | P2-1 to C1. P2-1 goes by the street conduit to C1. DOCK-1 follows it. |
| Pathway | Yard tray (F-05) | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. ENG-1 stays on C1 through the duct bank. |
| Cable | F-01 | Continues at all four | Continues | None | 0.3796 | P2-1 to C1. |
| Cable | F-03 | Continues at all four | Continues | None | 0.5812 | ENG-1 to C2. |
| Cable | F-04 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Cable | F-05 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Cable | F-06 | Continues at all four | Continues | None | 0.3776 | P2-1 to C1. |
| Cable | F-07 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Cable | F-08 | Continues at all four | Continues | None | 0.2395 | SRV-1 to C1. |
| Cable | F-09 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Cable | F-10 | Continues at all four | Continues | P1-N | 0.306 | CS4-1 to CS6-1. |
| Cable | F-11 | Continues at all four | Continues | P1-S | 0.306 | CS4-1 to CS6-1. |
| Cable | F-12 | Continues at all four | Continues | ADM-2 | 0.306 | CS4-1 to CS6-1. |
| Cable | F-13 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Cable | F-14 | Continues at all four | Continues | None | 0.6019 | CS4-1 to CS6-1. |
| Cable | F-15 | Continues at all four | Continues | ADM-1 | 0.306 | CS4-1 to CS6-1. |
| Cable | F-16 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | C1 to C2 (one of the two pairs) | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | SRV-1 to C1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | SRV-1 to C2 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | ADM-1 to C1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | ADM-2 to C1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | ADM-2 to C2 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | ADM-1 to ADM-2 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | P1-N to C2 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | P1-N to C1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | P1-S to C2 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | P1-N to P1-S | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | P2-1 to C2 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | P2-1 to C1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | DOCK-1 to C2 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | P2-1 to DOCK-1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | CS4-1 to C1 | Continues at all four | Continues | None | 0.3614 | CS4-1 to CS6-1. |
| Uplink or transceiver | ENG-1 to C1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | ENG-1 to C2 (one of the two pairs) | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | ENG-1 to BF3-1 | Continues at all four | Continues | None | 0.6019 | CS4-1 to CS6-1. |
| Uplink or transceiver | BF3-1 to CS6-1 | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. |
| Uplink or transceiver | CS4-1 to CS6-1 | Continues at all four | Continues | None | 0.2395 | SRV-1 to C1. |
| Firewall | Firewall A | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. Firewall B takes over, through C2. |
| Firewall | Firewall B | Continues at all four | Continues | None | 0.306 | CS4-1 to CS6-1. Firewall A carries on, through C1. |
| Power supply | Any one power supply, C1 or C2 | Continues at all four | Continues | None |   | Each has two supplies. C1 is on two UPS feeds; C2 is on the UPS and the wall. |
| Power supply | Any one power supply, a refrigeration room switch | Continues at all four | Continues | None |   | The other supply carries the switch and all its PoE. |
| Power supply | Any one power supply, a firewall | Continues at all four | Continues | None |   | At worst that firewall stops and the other takes over. |

… (16 more rows in the original file)

**Sheet: Fiber patching**

| Fiber patching and light budget: for the fiber plant record |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Both ends, strands, optic and jumper point for every inter-room link in the finished design. Loss is the worse strand of the pair from the May 2026 test, added up where cables are joined. Reach and loss limits are the published figures for the optic on that fiber; allow a little more for jumpers. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| End A: switch | Port | End B: switch | Port | Cable and strands, A to B | Jumper between cables at | Fiber | Length (m) | Optic, both ends | Speed | Reach limit (m) | Loss (dB) | Loss limit (dB) | State |
| SW-ADM-C1 | Twe1/0/1 | SW-P1-C2 | Twe1/0/1 | F-01 str 1-2 | None | OS2 | 285 | SFP-10G-LR-S | 10G | 10000 | 0.58 | 6.2 | In service |
| SW-ADM-C1 | Twe1/0/2 | SW-P1-C2 | Twe1/0/2 | F-01 str 3-4 | None | OS2 | 285 | SFP-10G-LR-S | 10G | 10000 | 0.66 | 6.2 | In service |
| SW-SRV-1 (member 2) | Te2/1/1 | SW-P1-C2 | Twe1/0/9 | F-01 str 11-12 | None | OS2 | 285 | SFP-10G-LR-S | 10G | 10000 | 0.73 | 6.2 | Night 1, Aug 9 |
| SPS-FW-B | x1 | SW-P1-C2 | Twe1/0/8 | F-01 str 13-14 | None | OS2 | 285 | SFP-10G-LR-S | 10G | 10000 | 0.55 | 6.2 | Night 1, Aug 9 |
| SW-ADM-1 | Te1/1/1 | SW-ADM-C1 | Twe1/0/6 | F-15 str 1-2 | None | OS2 | 40 | SFP-10G-LR-S | 10G | 10000 | 0.61 | 6.2 | In service |
| SW-ADM-1 | Te1/1/2 | SW-ADM-2 | Te1/1/3 | F-15 str 3-4 + F-12 str 5-6 | Admin data room | OS2 | 85 | GLC-LH-SMD | 1G | 10000 | 1.44 | 4.6 | Night 2, Aug 23 |
| SW-ADM-2 | Te1/1/1 | SW-ADM-C1 | Twe1/0/7 | F-12 str 1-2 | None | OS2 | 45 | SFP-10G-LR-S | 10G | 10000 | 0.79 | 6.2 | In service |
| SW-ADM-2 | Te1/1/2 | SW-P1-C2 | Twe1/0/10 | F-12 str 3-4 + F-01 str 15-16 | Admin data room | OS2 | 330 | GLC-LH-SMD | 1G | 10000 | 1.31 | 4.6 | Night 2, Aug 23 |
| SW-P1-N | Te1/1/1 | SW-P1-C2 | Twe1/0/3 | F-10 str 1-2 | None | OS2 | 60 | SFP-10G-LR-S | 10G | 10000 | 0.71 | 6.2 | In service |
| SW-P1-N | Te1/1/2 | SW-ADM-C1 | Twe1/0/10 | F-10 str 3-4 + F-01 str 17-18 | P1 MDF | OS2 | 345 | GLC-LH-SMD | 1G | 10000 | 1.48 | 4.6 | Night 2, Aug 23 |
| SW-P1-N | Te1/1/3 | SW-P1-S | Te1/1/2 | F-10 str 5-6 + F-11 str 3-4 | P1 MDF | OS2 | 145 | GLC-LH-SMD | 1G | 10000 | 1.45 | 4.6 | Night 2, Aug 23 |
| SW-P1-S | Te1/1/1 | SW-P1-C2 | Twe1/0/4 | F-11 str 1-2 | None | OS2 | 85 | SFP-10G-LR-S | 10G | 10000 | 0.59 | 6.2 | In service |
| SW-P2-1 | Te1/1/1 | SW-P1-C2 | Twe1/0/5 | F-06 str 1-2 | None | OS2 | 130 | SFP-10G-LR-S | 10G | 10000 | 0.78 | 6.2 | In service |
| SW-P2-1 | Te1/1/3 | SW-ADM-C1 | Twe1/0/11 | F-09 str 5-6 | None | OS2 | 410 | GLC-LH-SMD | 1G | 10000 | 0.89 | 4.6 | Night 2, Aug 23 |
| SW-DOCK-1 | Gi1/0/26 | SW-P1-C2 | Twe1/0/11 | F-16 str 1-2 + F-06 str 3-4 | P2-1 panel | OS2 | 225 | GLC-LH-SMD | 1G | 10000 | On test | 4.6 | Night 3, Aug 30 |
| SW-DOCK-1 | Gi1/0/25 | SW-P2-1 | Te1/1/2 | F-07 str 1-2 | None | OM1 | 95 | GLC-SX-MMD | 1G | 275 | 0.78 | 2.6 | In service |
| SW-CS4-1 | Te1/1/1 | SW-ADM-C1 | Twe1/0/8 | F-03 str 1-2 | None | OM3 | 195 | SFP-10G-SR-S | 10G | 300 | 1.17 | 2.6 | In service |
| SW-CS6-1 | Te1/1/1 | SW-CS4-1 | Te1/1/2 | F-08 str 1-2 | None | OM1 | 140 | GLC-SX-MMD | 1G | 275 | 1.17 | 2.6 | Night 5, Sep 20 |
| SW-CS6-1 | Te1/1/2 | SW-BF3-1 | Te1/1/2 | F-13 str 1-2 | None | OS2 | 75 | SFP-10G-LR-S | 10G | 10000 | On test | 6.2 | Night 5, Sep 20 |
| SW-BF3-1 | Te1/1/1 | SW-ENG-1 | Te1/1/4 | F-14 str 1-2 | None | OS2 | 110 | SFP-10G-LR-S | 10G | 10000 | On test | 6.2 | Night 4, Sep 6 |
| SW-ENG-1 | Te1/1/1 | SW-ADM-C1 | Twe1/0/12 | F-04 str 3-4 + F-03 str 5-6 | CS4-1 panel | OM3 | 285 | SFP-10G-SR-S | 10G | 300 | 1.92 | 2.6 | Night 4, Sep 6 |
| SW-ENG-1 | Te1/1/2 | SW-P1-C2 | Twe1/0/6 | F-05 str 1-2 | None | OM1 | 240 | GLC-SX-MMD | 1G | 275 | 1.56 | 2.6 | Night 4, Sep 6 |
| SW-ENG-1 | Te1/1/3 | SW-P1-C2 | Twe1/0/7 | F-05 str 3-4 | None | OM1 | 240 | GLC-SX-MMD | 1G | 275 | 1.28 | 2.6 | Night 4, Sep 6 |
| Why these strands |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - F-01: strands 11 to 18 are the only spare strands that pass. All eight are used here. Strands 19 to 24 failed (5.95 to 10.87 dB). Strands 5 to 10 belong to Facilities and the harbor tenant and are not touched. After this work F-01 has no good spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - F-03 and F-04: the new 10G link to the Engine Room uses fresh strands (F-03 5-6, F-04 3-4), so the old link can stay patched as the way back. F-03 3-4 and F-04 1-2 become spare afterwards. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - F-05 is 240 m of OM1. A 10G-SR optic reaches 33 m on OM1; 1G-SX reaches 275 m. Two 1G links run as one gives 2 Gb. Spare and passing afterwards: 5, 6, 9 to 12. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - F-08 is 140 m of OM1, so it stays at 1G. Strands 3-4 pass and are spare. Strands 5-6 failed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - F-09: strands 7 to 10 stay spare. Strands 1 to 4 are Facilities and are not touched. F-06 5 to 12 and F-07 3 to 6 stay spare. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - F-13, F-14, F-16: strands 1-2 of each, only after they pass. F-16 is a number proposed for the new dock cable. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - C1 to ENG-1 is the tightest link: 285 m of fiber plus jumpers against a 300 m limit, 1.92 dB against 2.6 dB. Clean every connector on it and record the receive power on the night. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Room counts**

| Devices each room is designed for |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the device register of July 2, 2026. Counts are Installed plus Approved. "Retire" units are left out because the approved unit takes their place; "On hold" units are left out because they are not funded. Watts are what the port must allocate for the class (NS-07 section 3), not the draw on the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Device | Power class | Watts per port | Planning Mbps | ADM-1 | ADM-2 | P1-N | P1-S | P2-1 | DOCK-1 | CS4-1 | CS6-1 | ENG-1 | BF3-1 | Total |
| Access point | PoE+ class 4 | 30 | 25 | 5 | 5 | 7 | 6 | 6 | 3 | 8 | 9 | 4 | 6 | 59 |
| Desk / wall phone | PoE class 2 | 7 | 0.1 | 12 | 14 | 5 | 4 | 5 | 2 | 4 | 2 | 6 | 3 | 57 |
| Fixed dome camera, 4K | PoE class 3 | 15.4 | 8 | 3 | 1 | 9 | 10 | 9 | 8 | 20 | 10 | 12 | 10 | 92 |
| Door controller | PoE class 3 | 15.4 | 0.1 | 3 | 0 | 2 | 2 | 2 | 1 | 0 | 0 | 0 | 4 | 14 |
| PTZ camera, heated, -40 F rated | PoE++ class 6, on an injector | 60 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 4 |
| Evaporator controller | No PoE | 0 | 0.1 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 8 | 0 | 11 | 29 |
| Compressor / condenser PLC | No PoE | 0 | 0.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 11 |
| Ammonia detection gateway | No PoE | 0 | 0.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 4 |
| Workstation | No PoE | 0 | 2 | 14 | 16 | 6 | 5 | 6 | 0 | 0 | 0 | 0 | 0 | 47 |
| Scale / label station | No PoE | 0 | 0.2 | 0 | 0 | 11 | 12 | 8 | 5 | 0 | 0 | 0 | 0 | 36 |
| Printer | No PoE | 0 | 0.5 | 3 | 3 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 12 |
| Ports used |   |   |   | 40 | 39 | 42 | 41 | 38 | 19 | 42 | 29 | 36 | 39 | 365 |
| PoE from the switch (W) |   |   |   | 326.4 | 263.4 | 414.4 | 392.8 | 384.4 | 242.6 | 576 | 438 | 346.8 | 416.6 | 3801.4 |
| PoE from injectors (W) |   |   |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 240 | 240 |
| Planning traffic (Mbps) |   |   |   | 180 | 167.9 | 262.9 | 244 | 237.3 | 140.3 | 361.4 | 306 | 199.1 | 295.9 | 2394.8 |
| Cross-check: the same method on today's installed devices gives 326.4, 263.4, 414.4, 392.8, 384.4, 227.2, 454.4, 257.2 and 286.0 W for ADM-1 to ENG-1. Those are exactly the "Used" figures the switches reported on July 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: PoE**

| PoE: does the load fit on one supply? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| NS-07 section 3: size on allocated power, and in a switch with two supplies the load must fit on one of them. Budgets for the C9200L models are from the price list. The C9300-48P and 2960X budgets come from what the switches reported on July 5. |   |   |   |   |   |   |   |   |
| Room | Switch in the design | Ports on it | Ports used | Switch PoE load (W) | Budget, one supply (W) | Load as % of budget | Fits? | Note |
| ENG-1 | C9200L-48P-4X-E, new | 48 | 36 | 346.8 | 740 | 0.4686 | Yes |   |
| CS4-1 | C9200L-48P-4X, existing | 48 | 42 | 576 | 740 | 0.7784 | Yes | During the AP changeover all 48 ports are in use until the six old APs come out. |
| CS6-1 | C9200L-48P-4X-E, new | 48 | 29 | 438 | 740 | 0.5919 | Yes | The 24-port model is too small twice over: 29 devices, and 438 W against 370 W on one supply. |
| BF3-1 | C9200L-48P-4X-E, new | 48 | 39 | 416.6 | 740 | 0.563 | Yes | The four PTZ cameras need 60 W each. They are on injectors and their switch ports have PoE turned off. |
| ADM-1 | C9200L-48P-4X, existing | 48 | 40 | 326.4 | 740 | 0.4411 | Yes | No change |
| ADM-2 | C9200L-48P-4X, existing | 48 | 39 | 263.4 | 740 | 0.3559 | Yes | No change |
| P1-N | C9300-48P, existing | 48 | 42 | 414.4 | 437 | 0.9483 | Yes | The switch reports 1152 W with both 715 W supplies; losing one leaves 437 W. It fits, but there is no room for more here. |
| P1-S | C9300-48P, existing | 48 | 41 | 392.8 | 437 | 0.8989 | Yes | As P1-N |
| P2-1 | C9200L-48P-4X, existing | 48 | 38 | 384.4 | 740 | 0.5195 | Yes | No change |
| DOCK-1 | WS-C2960X-24PS-L, existing | 24 | 19 | 242.6 | 370 | 0.6557 | Yes | Includes the one approved camera |
| Options looked at |   |   |   |   |   |   |   |   |
| Room | Option | Ports on it | Ports used | PoE load (W) | Budget, one supply (W) | Load as % of budget | Fits? | Why not |
| CS6-1 | C9200L-24P-4X-E (Fairhaven line 9) | 24 | 29 | 438 | 370 | 1.1838 | NO | 740 W needs both supplies running. Lose one and cameras or access points go dark. |
| BF3-1 | C9300-48H-E with C9300-NM-8X, license and second supply | 48 | 39 | 656.6 | 822 | 0.7988 | Yes | It would power the PTZ cameras directly, but the lead time is 11 weeks: October 5, after the September 11 date. It also costs \$13,220 before tax against \$6,606 for the design. |
| BF3-1 | C9200L-48P-4X-E without injectors (Fairhaven line 12) | 48 | 39 | 656.6 | 740 | 0.8873 | NO | Not a budget problem. Each port gives 30 W at most and each PTZ camera needs 60 W. |

**Sheet: UPS**

| UPS: will it hold 30 minutes on old batteries? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Load is figured by NS-07 section 4: (switch draw + allocated PoE, injectors included) / 0.90, plus the other load on the room's UPS. Supply A is taken as carrying all of it. |   |   |   |   |   |   |   |   |   |   |
| Condition 4.5 asks for 30 minutes "at any time in the service life of its batteries". A battery is normally replaced when it falls to 80% of its new capacity, so the new-battery runtime is multiplied by 0.80. That means 37.5 minutes when new. The 80% is our assumption; neither the letter nor NS-07 … |   |   |   |   |   |   |   |   |   |   |
| Assumptions |   |   |   |   |   |   |   |   |   |   |
| Capacity left at end of battery life | 0.8 |   |   |   |   |   |   |   |   |   |
| Runtime required (minutes) | 30 |   |   |   |   |   |   |   |   |   |
| Supply efficiency | 0.9 |   |   |   |   |   |   |   |   |   |
| Load in each refrigeration room |   |   |   |   |   |   |   |   |   |   |
| Room | Switch draw (W) | Switch PoE (W) | Injectors (W) | Other load (W) | UPS load (W) |   |   |   |   |   |
| ENG-1 | 90 | 346.8 | 0 | 180 | 665.333 |   |   |   |   |   |
| CS4-1 | 90 | 576 | 0 | 40 | 780 |   |   |   |   |   |
| CS6-1 | 90 | 438 | 0 | 35 | 621.667 |   |   |   |   |   |
| BF3-1 | 90 | 416.6 | 240 | 60 | 889.556 |   |   |   |   |   |
| Manufacturer runtime, new batteries, 77 F (minutes) |   |   |   |   |   |   |   |   |   |   |
| Configuration | 200 | 400 | 600 | 700 | 800 | 900 | 1000 | 1200 | 1400 | Rating (W) |
| UPS-1500LI | 52 | 23 | 13 | 10 | 8 | 6 | 5 | - | - | 1000 |
| UPS-2200LI | 96 | 52 | 33 | 27 | 22 | 19 | 16 | 12 | 9 | 1980 |
| UPS-2200LI + 1 x EBM-48 | 268 | 148 | 97 | 82 | 70 | 61 | 54 | 42 | 34 | 1980 |
| UPS-3000LI | 128 | 70 | 46 | 38 | 33 | 28 | 25 | 20 | 16 | 2700 |
| UPS-3000LI + 1 x EBM-72 | 350 | 195 | 128 | 109 | 94 | 83 | 74 | 60 | 50 | 2700 |
| Every option on the price list, in every room |   |   |   |   |   |   |   |   |   |   |
| Room and option | UPS load (W) | Runtime, new (min) | Runtime, worn (min) | 30 min worn? | Load as % of rating | 80% rule? | Plug | Outlet in room | Cost before tax (\$) | Result |
| ENG-1: UPS-1500LI | 665.333 | 11.04 | 8.832 | NO | 0.6653 | Yes | 5-15P | 5-20R | 960 | Too short |
| ENG-1: UPS-2200LI | 665.333 | 29.08 | 23.264 | NO | 0.336 | Yes | 5-20P | 5-20R | 1790 | Too short |
| ENG-1: UPS-2200LI + 1 x EBM-48 | 665.333 | 87.2 | 69.76 | Yes | 0.336 | Yes | 5-20P | 5-20R | 2680 | CHOSEN |
| ENG-1: UPS-3000LI | 665.333 | 40.7733 | 32.6187 | Yes | 0.2464 | Yes | L5-30P | 5-20R: new circuit | 3460 | Works, costs more |
| ENG-1: UPS-3000LI + 1 x EBM-72 | 665.333 | 115.587 | 92.4693 | Yes | 0.2464 | Yes | L5-30P | 5-20R: new circuit | 4620 | Works, costs more |
| CS4-1: UPS-1500LI | 780 | 8.4 | 6.72 | NO | 0.78 | Yes | 5-15P | 5-20R | 960 | Too short |
| CS4-1: UPS-2200LI | 780 | 23 | 18.4 | NO | 0.3939 | Yes | 5-20P | 5-20R | 1790 | Too short |
| CS4-1: UPS-2200LI + 1 x EBM-48 | 780 | 72.4 | 57.92 | Yes | 0.3939 | Yes | 5-20P | 5-20R | 2680 | CHOSEN |
| CS4-1: UPS-3000LI | 780 | 34 | 27.2 | NO | 0.2889 | Yes | L5-30P | 5-20R: new circuit | 3460 | Too short |
| CS4-1: UPS-3000LI + 1 x EBM-72 | 780 | 97 | 77.6 | Yes | 0.2889 | Yes | L5-30P | 5-20R: new circuit | 4620 | Works, costs more |
| CS6-1: UPS-1500LI | 621.667 | 12.35 | 9.88 | NO | 0.6217 | Yes | 5-15P | 5-20R | 960 | Too short |
| CS6-1: UPS-2200LI | 621.667 | 31.7 | 25.36 | NO | 0.314 | Yes | 5-20P | 5-20R | 1790 | Too short |
| CS6-1: UPS-2200LI + 1 x EBM-48 | 621.667 | 93.75 | 75 | Yes | 0.314 | Yes | 5-20P | 5-20R | 2680 | CHOSEN |
| CS6-1: UPS-3000LI | 621.667 | 44.2667 | 35.4133 | Yes | 0.2302 | Yes | L5-30P | 5-20R: new circuit | 3460 | Works, costs more |
| CS6-1: UPS-3000LI + 1 x EBM-72 | 621.667 | 123.883 | 99.1067 | Yes | 0.2302 | Yes | L5-30P | 5-20R: new circuit | 4620 | Works, costs more |
| BF3-1: UPS-1500LI | 889.556 | 6.2089 | 4.9671 | NO | 0.8896 | NO | 5-15P | 5-20R | 960 | Too short |
| BF3-1: UPS-2200LI | 889.556 | 19.3133 | 15.4507 | NO | 0.4493 | Yes | 5-20P | 5-20R | 1790 | Too short |
| BF3-1: UPS-2200LI + 1 x EBM-48 | 889.556 | 61.94 | 49.552 | Yes | 0.4493 | Yes | 5-20P | 5-20R | 2680 | CHOSEN |
| BF3-1: UPS-3000LI | 889.556 | 28.5222 | 22.8178 | NO | 0.3295 | Yes | L5-30P | 5-20R: new circuit | 3460 | Too short |
| BF3-1: UPS-3000LI + 1 x EBM-72 | 889.556 | 84.1489 | 67.3191 | Yes | 0.3295 | Yes | L5-30P | 5-20R: new circuit | 4620 | Works, costs more |
| - The 3000 VA units have an L5-30P plug. The rooms have 5-20R outlets, so each would need the \$980 circuit (SVC-ELE-L530); that is in the cost shown. The 2200 VA unit plugs into what is there. |   |   |   |   |   |   |   |   |   |   |
| - In CS6-1 the 2200 VA unit without the battery module shows 31.7 minutes. It passes on the day it is installed and fails before its batteries are due for replacement. |   |   |   |   |   |   |   |   |   |   |
| - Upkeep: run a load test on each unit every year and replace the batteries when a unit is measured at 80% of its new runtime, or at the maker's service life, whichever is first. The table is for 77 F; a hotter closet shortens battery life. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Link load**

| Link load: is any uplink over 70% with one thing out? |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| NS-07 section 5. For each uplink this shows the single failure that loads it most, found by failing every link, cable, pathway and switch in turn, and then adds up the rooms whose traffic it carries. All traffic is taken as going to the servers in the Admin data room. An EtherChannel counts as the … |   |   |   |   |   |   |   |   |
| Uplink | Speed (Mbps) | Worst single failure | Traffic it then carries | Normal (Mbps) | Worst (Mbps) | Worst, % of speed | Under 70%? | Note |
| ENG-1 to C2 | 2000 | C1, or cable F-03, or the duct bank | All four refrigeration rooms | 0 | 1162.4 | 0.5812 | Yes | Two 1G links. One alone would be at 116%. |
| CS4-1 to CS6-1 | 1000 | SW-ENG-1, or F-14 (BF3 conduit south) | CS6-1 and BF3-1 | 306 | 601.9 | 0.6019 | Yes | The fullest uplink in the design. |
| P1-N to C1 | 1000 | C2 | P1-N and P1-S | 0 | 506.9 | 0.5069 | Yes |   |
| P2-1 to C1 | 1000 | F-01 (pipe bridge) | P2-1, DOCK-1 and the Plant 1 printers | 0 | 379.6 | 0.3796 | Yes | Printer and guest networks are not carried to ENG-1, so in this case they go round by P2-1. |
| ADM-2 to C2 | 1000 | C1 | ADM-1 and ADM-2 | 0 | 347.9 | 0.3479 | Yes |   |
| P1-N to P1-S | 1000 | C2, or the P1-S uplink to C2 | P1-S | 0 | 244 | 0.244 | Yes |   |
| SRV-1 to C1 | 10000 | None: this is normal running | Every room | 2394.8 | 2394.8 | 0.2395 | Yes |   |
| SRV-1 to C2 | 10000 | C1, or the SRV-1 uplink to C1 | Every room | 0 | 2394.8 | 0.2395 | Yes |   |
| ADM-1 to ADM-2 | 1000 | C1, or the ADM-1 uplink to C1 | ADM-1 | 0 | 180 | 0.18 | Yes |   |
| DOCK-1 to C2 | 1000 | None: this is normal running | DOCK-1 | 140.3 | 140.3 | 0.1403 | Yes |   |
| P2-1 to DOCK-1 | 1000 | C2, or the DOCK-1 uplink to C2 | DOCK-1 | 0 | 140.3 | 0.1403 | Yes |   |
| C1 to C2 | 20000 | The SRV-1 uplink to C1 | All rooms, some of them both ways | 884.5 | 2703.3 | 0.1352 | Yes | Gateways stay on C1 while the servers are reached through C2. Camera traffic crosses once at most. |
| ENG-1 to C1 | 10000 | The CS4-1 uplink to C1 | All four refrigeration rooms | 495 | 1162.4 | 0.1162 | Yes |   |
| CS4-1 to C1 | 10000 | SW-ENG-1, or F-14 | CS4-1, CS6-1 and BF3-1 | 667.4 | 963.3 | 0.0963 | Yes |   |
| ENG-1 to BF3-1 | 10000 | C1, or the duct bank | CS4-1, CS6-1 and BF3-1 | 295.9 | 963.3 | 0.0963 | Yes |   |
| BF3-1 to CS6-1 | 10000 | C1, or the duct bank | CS4-1 and CS6-1 | 0 | 667.4 | 0.0667 | Yes | At 1G this would be 67%, and over 70% once the five on-hold cameras are funded. |
| P1-N to C2 | 10000 | The P1-S uplink to C2 | P1-N and P1-S | 262.9 | 506.9 | 0.0507 | Yes |   |
| P2-1 to C2 | 10000 | The DOCK-1 uplink to C2 | P2-1 and DOCK-1 | 237.3 | 377.6 | 0.0378 | Yes |   |
| ADM-2 to C1 | 10000 | The ADM-1 uplink to C1 | ADM-1 and ADM-2 | 167.9 | 347.9 | 0.0348 | Yes |   |
| P1-S to C2 | 10000 | None: this is normal running | P1-S | 244 | 244 | 0.0244 | Yes |   |
| ADM-1 to C1 | 10000 | None: this is normal running | ADM-1 | 180 | 180 | 0.018 | Yes |   |
| Firewall uplinks are left out: the register gives no traffic figure for the internet link. Each is 10G, the same as today. |   |   |   |   |   |   |   |   |
| EtherChannel balance: the two F-05 links share traffic by address pair, so the split will not be exactly even. At 58% in total there is room for that. |   |   |   |   |   |   |   |   |
| Speeds that cannot be had on the fiber we own |   |   |   |   |   |   |   |   |
| Link | Speed (Mbps) | Fiber | Why not |   |   |   |   |   |
| F-05, yard tray | 10000 | OM1, 240 m | 10G-SR reaches 33 m on this fiber. 10G-LRM is not supported on the C9500. |   |   |   |   |   |
| F-08, roof conduit | 10000 | OM1, 140 m | Same. |   |   |   |   |   |
| Today, for comparison |   |   |   |   |   |   |   |   |
| The old Engine Room switch is the spanning-tree root for the camera, wireless, door and management networks, because nobody set a priority for networks above 99. C2 blocks its 20 Gb link to C1 for those networks and sends them through the Engine Room on 1 Gb links. At planning figures for the … |   |   |   |   |   |   |   |   |

**Sheet: Fairhaven check**

| Fairhaven proposal FN-26-0417, line by line |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Verdict: do not accept as written. It would not close Condition 4 and parts of it cannot be built on our fiber. Prices and lead times are fine and we buy from the same list. |   |   |   |   |   |   |
| Line | Where | Part | Qty | Extended \$ | Use it? | What we found |
| 1 | Core | C9500-24Y4C-E-A | 1 | 8450 | No | Joins the two core switches into one. All of its joining links, and the watchdog link in line 2, run over the pipe bridge. Lose the bridge and both switches believe they are in charge, with the same addresses. Also means restarting both cores. |
| 2 | Core | SFP-10G-LR-S | 2 | 1080 | No | As line 1. |
| 3 | Admin, servers, Plant 1 | SFP-10G-LR-S | 10 | 5400 | In part | Second uplinks are right. But lines 2 to 4 need 14 strands of F-01 and he counts 12 (13 to 24). Strands 19 to 24 failed test. Only 11 to 18 are spare and good. |
| 4 | Plant 2 | SFP-10G-LR-S | 2 | 1080 | No | Both uplinks leave Plant 2 by the wharf tray. Lose the tray and Plant 2 and the Fish Dock both go down: two rooms. We use the street conduit (F-09). |
| 5 | Fish Dock | GLC-SX-MMD | 2 | 280 | No | Both pairs still end on the Plant 2 switch. If that switch fails, two rooms go down. |
| 6 | Engine Room | C9200L-48P-4X-E | 1 | 4350 | Yes | Right switch. No second power supply is quoted for it, so one supply failing would stop monitoring there. |
| 7 | Engine Room | SFP-10G-SR-S | 4 | 1040 | In part | Works on F-03/F-04. Will not work on F-05: 240 m of OM1, where this optic reaches 33 m. |
| 8 | Cold Store 4 | SFP-10G-SR-S | 2 | 520 | No | The second uplink leaves by the same duct bank as the first, and then needs 10G over F-05. No second power supply for this room either. |
| 9 | Cold Store 6 | C9200L-24P-4X-E | 1 | 2690 | No | 24 ports for 29 devices. |
| 10 | Cold Store 6 | PWR-C5-600WAC/2 | 1 | 540 | No | 438 W of PoE does not fit on one 600 W supply (370 W), which NS-07 requires. |
| 11 | Cold Store 6 | SFP-10G-SR-S | 2 | 520 | No | 140 m of OM1: too far for this optic. And it is still the only way in or out of Cold Store 6, the room with the February loss. |
| 12 | Blast Freezer 3 | C9200L-48P-4X-E | 1 | 4350 | Yes | Right switch, but it cannot run the four PTZ cameras: 30 W a port, 60 W needed. We add injectors. |
| 13 | Blast Freezer 3 | PWR-C5-1KWAC/2 | 1 | 720 | Yes |   |
| 14 | Blast Freezer 3 | SFP-10G-LR-S | 4 | 2160 | In part | Both links are in one cable to one switch. We use two of the optics there and two on F-13 to Cold Store 6. |
| 15 | All new C9200L | C9200L-DNA-E-3Y | 3 | 2340 | Yes |   |
| 16 | Four refrigeration rooms | UPS-3000LI | 4 | 9920 | No | L5-30P plug; the rooms have 5-20R outlets, and he leaves the electrical work out. Runtime at our loads with worn batteries is under 30 minutes in Cold Store 4 (27) and Blast Freezer 3 (23). In Blast Freezer 3 it is 28.5 even when new. |
| 17 | All | PATCH-LC-2M | 40 | 720 | In part | 36 needed. |
| Subtotal |   |   |   | 46160 |   |   |
| His total, with 9.1% tax |   |   |   | 50360.6 |   |   |
| NS-07 all-in (add 10% contingency) |   |   |   | 54976.6 |   |   |
| NS-07 all-in with the four 30 A circuits his UPS units need (4 x \$980) |   |   |   | 59645.3 |   |   |
| Not in the proposal at all |   |   |   |   |   |   |
| - Both firewalls stay plugged into C1. If C1 fails, the alarm path to the monitoring center fails with it. |   |   |   |   |   |   |
| - The refrigeration network (VLAN 130) and its gateway 10.20.130.1 exist only on C1 today. The proposal does not say how they get to C2. |   |   |   |   |   |   |
| - The setting on the Cold Store 4 to Cold Store 6 link that hides spanning-tree messages (BPDU filter). With any ring in place it would let a loop form. |   |   |   |   |   |   |
| - The fiber to the Fish Dock that does not pass through the Plant 2 switch. |   |   |   |   |   |   |

**Sheet: Failover test record**

| Failover test record, Condition 4.6 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Policy CHM-PR-118204. One record for each refrigeration room. Limit: 5 seconds. Blank until the tests of September 24 to October 1, 2026. Measure from a host on the server network sending 5 pings a second to one controller in the room; interruption = longest run of lost pings x 0.2 s. Note also … |   |   |   |   |   |   |
| ENG-1, Engine Room (Sunday, September 27) |   |   |   |   |   |   |
| # | Failure made | Controller watched (name, address) | Time | Measured interruption (s) | 5 s or less? (Y/N) | Remarks |
| 1 | Core switch C1 off  (shared test, Sep 24) |   |   |   |   |   |
| 2 | Core switch C2 off  (shared test, Sep 24) |   |   |   |   |   |
| 3 | Firewall A off (send a test alarm)  (shared test, Sep 24) |   |   |   |   |   |
| 4 | Pipe bridge: unplug our F-01 strands  (shared test, Sep 24) |   |   |   |   |   |
| 5 | Uplink 1: unplug Te1/1/1 |   |   |   |   |   |
| 6 | Uplink 2: unplug Te1/1/2, one of the pair |   |   |   |   |   |
| 7 | Uplink 2: unplug Te1/1/2 and Te1/1/3 |   |   |   |   |   |
| 8 | Duct bank: unplug F-03 str 1-2 and 5-6 at Admin |   |   |   |   |   |
| 9 | Yard tray: unplug F-05 str 1-4 at P1 MDF |   |   |   |   |   |
| 10 | Power supply A off |   |   |   |   |   |
| 11 | Power supply B off |   |   |   |   |   |
| 12 | UPS off |   |   |   |   |   |
| Tested by (name, signature, date): |   |   |   |   |   |   |
| Refrigeration engineer present (name, signature, date): |   |   |   |   |   |   |
| CS4-1, Cold Store 4 (Tuesday, September 29) |   |   |   |   |   |   |
| # | Failure made | Controller watched (name, address) | Time | Measured interruption (s) | 5 s or less? (Y/N) | Remarks |
| 1 | Core switch C1 off  (shared test, Sep 24) |   |   |   |   |   |
| 2 | Core switch C2 off  (shared test, Sep 24) |   |   |   |   |   |
| 3 | Firewall A off (send a test alarm)  (shared test, Sep 24) |   |   |   |   |   |
| 4 | Pipe bridge: unplug our F-01 strands  (shared test, Sep 24) |   |   |   |   |   |
| 5 | Uplink 1: unplug Te1/1/1 |   |   |   |   |   |
| 6 | Uplink 2: unplug Te1/1/2 |   |   |   |   |   |
| 7 | Duct bank: unplug F-03 str 1-2 and 5-6 at Admin |   |   |   |   |   |
| 8 | Roof conduit: unplug F-08 str 1-2 at CS4-1 |   |   |   |   |   |
| 9 | Power supply A off |   |   |   |   |   |
| 10 | Power supply B off |   |   |   |   |   |
| 11 | UPS off |   |   |   |   |   |
| Tested by (name, signature, date): |   |   |   |   |   |   |
| Refrigeration engineer present (name, signature, date): |   |   |   |   |   |   |
| CS6-1, Cold Store 6 (Thursday, October 1) |   |   |   |   |   |   |
| # | Failure made | Controller watched (name, address) | Time | Measured interruption (s) | 5 s or less? (Y/N) | Remarks |
| 1 | Core switch C1 off  (shared test, Sep 24) |   |   |   |   |   |
| 2 | Core switch C2 off  (shared test, Sep 24) |   |   |   |   |   |
| 3 | Firewall A off (send a test alarm)  (shared test, Sep 24) |   |   |   |   |   |
| 4 | Pipe bridge: unplug our F-01 strands  (shared test, Sep 24) |   |   |   |   |   |
| 5 | Uplink 1: unplug Te1/1/1 (roof conduit) |   |   |   |   |   |
| 6 | Uplink 2: unplug Te1/1/2 (BF3 conduit west) |   |   |   |   |   |
| 7 | Duct bank: unplug F-03 str 1-2 and 5-6 at Admin |   |   |   |   |   |
| 8 | Power supply A off |   |   |   |   |   |
| 9 | Power supply B off |   |   |   |   |   |
| 10 | UPS off |   |   |   |   |   |
| Tested by (name, signature, date): |   |   |   |   |   |   |
| Refrigeration engineer present (name, signature, date): |   |   |   |   |   |   |
| BF3-1, Blast Freezer 3 (Thursday, September 24) |   |   |   |   |   |   |
| # | Failure made | Controller watched (name, address) | Time | Measured interruption (s) | 5 s or less? (Y/N) | Remarks |
| 1 | Core switch C1 off  (shared test, Sep 24) |   |   |   |   |   |
| 2 | Core switch C2 off  (shared test, Sep 24) |   |   |   |   |   |
| 3 | Firewall A off (send a test alarm)  (shared test, Sep 24) |   |   |   |   |   |
| 4 | Pipe bridge: unplug our F-01 strands  (shared test, Sep 24) |   |   |   |   |   |
| 5 | Uplink 1: unplug Te1/1/1 (BF3 conduit south) |   |   |   |   |   |
| 6 | Uplink 2: unplug Te1/1/2 (BF3 conduit west) |   |   |   |   |   |
| 7 | Duct bank: unplug F-03 str 1-2 and 5-6 at Admin |   |   |   |   |   |
| 8 | Yard tray: unplug F-05 str 1-4 at P1 MDF |   |   |   |   |   |
| 9 | Power supply A off |   |   |   |   |   |
| 10 | Power supply B off |   |   |   |   |   |
| 11 | UPS off |   |   |   |   |   |

… (2 more rows in the original file)
