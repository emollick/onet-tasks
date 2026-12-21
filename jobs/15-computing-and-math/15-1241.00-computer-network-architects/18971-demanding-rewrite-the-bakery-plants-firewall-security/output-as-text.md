# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## changes/0\_START\_HERE\_run-sheet.txt

[Open the file](output/changes/0_START_HERE_run-sheet.txt) · text, 9 KB

```
============================================================================
0. START HERE   Greensboro firewall change, Sunday July 26, 2026, 4 to 8 am
============================================================================
THE FILES, IN ORDER
   1_GSO-DC1.txt                before the 26th    Jeremy   thin client and PC addresses
   2_GSO-DUO.txt                before the 26th    Jeremy   second factor for vendors
   3_PLANT-FLOOR_Kwame.txt      Sunday July 19     Kwame    nine gateways, SCADA1 clock
   4_GSO-CORE1.txt              in the window      Jeremy   closes the way round the firewall
   5_GSO-FW1.txt                part A before, part B in the window after file 4, part C July 30
Also one setting on GSO-SCAN1, below.

THREE THINGS NOT TO GET WRONG
   1. The three oven PLCs are not touched. Not their settings, not a restart.
   2. The ammonia panel checks in with Triad every 5 minutes. Miss three and Triad rolls a technician
      and warns the fire department. Put the site ON TEST first, and extend it every two hours.
      Do not reload the firewall in the window.
   3. File 4 and file 5 steps B1 and B2 belong together. Do not stop for coffee between them.

============================================================================
BEFORE THE 26TH
============================================================================
 By          Who      What
 ----------  -------  -----------------------------------------------------------------------
 Mon Jul 20  Nancy    Yes or no to closing the internet doors now (file 5, A1). Every day open
                      brings about 380 more tries at remote desktop on the EDI server.
 Mon Jul 20  Jeremy   File 5: A0, A1 (if yes), A2.
 Mon Jul 20  Jeremy   GSO-SCAN1: 10.20.80.0/24 and 10.20.81.0/24 must NOT be in the target list, under
                      any name or range. Add both as exclusions if it has that setting. Save the
                      May 12 result. Next job is Tuesday August 11. New target list: see the memo.
 Mon Jul 20  Jeremy   Save the logs before anything rolls off: GSO-SYSLOG firewall logs from May 1,
                      NetFlow, VPN sign-ins, and the Windows Security log on GSO-EDI1 and GSO-FS1.
 Mon Jul 20  Juan     Ask Ben Elliott (phone, not email): what is 192.168.44.118? It is not one of his
                      four PCs. It took 2.8 GB from our file server in three sessions between
                      May 2 and June 14, the ones we can time late on Saturday nights.
 Tue Jul 21  Tuan     Is 198.51.100.150 your home? It had 19 working remote desktop sessions on EDI1.
                      If not, ring Nancy at once. Either way go through the EDI1 sign-in log with
                      Jeremy for any successful sign-in that was not you.
 Tue Jul 21  Tuan     The nightly archive still ran on every night we have, to the file server, last
                      on July 8 at 02:10 (61 GB in 45 days). EDI1 sent only 0.2 GB to the internet in
                      the same time. Is the SharePoint copy really there? Until it is proved the rule stays.
 Wed Jul 22  Jeremy   Files 1 and 2. File 5, A4. Needs four names and mobiles from Ben.
 Thu Jul 23  Jeremy   File 5, A5. File 4, C1.
 Fri Jul 24  Jeremy   From the firewall log, who sends these? The exports do not say:
                        pings from the plant floor to outside addresses (2,912)
                        pings from the engine room (655, plus 41 from the refrigeration screen)
                        traffic from 10.20.90.x (6,120)
                        mail attempts straight to the internet from inside (37)
                      grep -E '302020.*10\.20\.(80|81|90)\.' <firewall log> | head -50
                      If one is a real need, ring Nancy before the 26th and add a line.
 Fri Jul 24  Jeremy   Mebane's own firewall, five questions for Nicole's form:
                        Can it be managed from the internet (SSH, web page)?
                        Does anyone sign in there from outside, and with a second factor?
                        Is the refrigeration PLC 10.21.81.11 behind a firewall rule set that ends in
                        "refuse everything else", or on the same network as the office?
                        Is any remote desktop or camera open to the internet?
                        When was its rule list last gone through, and who owns each rule?
                      Save its configuration with the answers.
 Fri Jul 24  Keoni    Historian viewer: good enough for the QA office? Yes or no.
 Fri Jul 24  Juan     Book the test with the Triad desk: July 26, 04:00, two hours, extended at 05:40.
                      Tell them the tunnel closes to their technicians that morning and the VPN takes
                      over. Tell the Mebane night man to expect a call at about 05:05.
 Fri Jul 24  Tuan     Tell the four grocery accounts and three AS2 partners: short breaks possible
                      Sunday 4 to 8 am. The chains fine for an hour down without notice.

GO OR NO-GO, FRIDAY JULY 24, 3 PM   All yes, or ring Nancy:
   [ ] File 3 step 2 done (SCADA1 clock)          [ ] Stand-in address rehearsal worked
   [ ] Labelpro and four Triad logins tested      [ ] Duo refuses a denied prompt
   [ ] New rules loaded, element counts match     [ ] QA viewer works, or D1 approved
   [ ] Planners working through the jump host     [ ] Triad test booked
   [ ] Juan knows what the compressors do without the freezer demand message

If only the Triad logins are missing: go ahead anyway. The alarm does not depend on them, and Triad
can send someone. Block D6 lets them back in by the old way, but it makes statement 1 a "No".

============================================================================
SUNDAY JULY 26
============================================================================
 Time    Who             What                                                          File
 ------  --------------  ------------------------------------------------------------  -------
 03:45   Jeremy, Kwame   Both on site. Laptop on a phone hotspot ready. Lines down?
 04:00   Jeremy          Ring Triad desk: site ON TEST, two hours. Write down the name.
 04:05   Jeremy          Historian, MES, ammonia check-in all normal before we start?
 04:10   Jeremy          Shut Vlan80 on the core switch                                4, C2
 04:15   Jeremy          Firewall answers for the ovens' gateway. Ping all 3 ovens     5, B1
 04:25   Jeremy, Kwame   Plant floor and inside rules on. Kwame checks every screen    5, B2
 04:55   BOTH            STOP POINT 1. All 13 PLCs, 3 loggers, freezer demand?
 05:00   Jeremy          Internet and VPN rules on                                     5, B3
 05:20   Jeremy          DMZ rules on. Portal, orders, mail                            5, B4
 05:40   Jeremy          Ring Triad: extend the test by two hours
 05:45   Jeremy, Kwame   Engine room rules on. Test alarm on both paths                5, B5
 06:20   Jeremy          Guest wifi                                                    5, B6
 06:25   Jeremy          Full check, from inside and from outside                      5, B7
 07:00   Keoni, Kwame    STOP POINT 2. Screens, one reject log, trends
 07:10                   LAST MOMENT to start a full back-out
 07:15   Jeremy          Save both boxes                                               4 C3, 5 B8
 07:25   Kwame, Jeremy   Final test alarm. Ring Triad: site OFF test. Write down the name.
 07:30   Tuan (phone)    Orders flowing both ways
 08:00                   Done. Text Nancy.

FULL BACK-OUT   10 to 15 minutes. File 5 "FULL BACK-OUT", then file 4 "BACK OUT", then the last line
of file 5's. The internet doors closed in A1 stay closed.

Calls: Nancy, Juan, Tuan, Ben Elliott, Triad desk, Kessler. Write the numbers here before the day:
   ______________________________________________________________________________

============================================================================
AFTER
============================================================================
 Mon Jul 27  Jeremy   Look at refusals at 9 am, noon and 6 pm. Bank file goes at about 5:30 pm.
 Wed Jul 29  Tuan     Answer on the archive rule (D4).
 Thu Jul 30  Jeremy   File 5 part C, file 4 C4. Fill in "Date done" in the rule review. Owners initial.
 Thu Jul 30  Nancy    Evidence to Nicole: outside port check, office test, Duo refusal test, Mebane
                      answers, signed rule review. Nicole signs or not on that, not on this plan.
 Mon Aug 3   Keoni    First working day of the month: reject logs from all four metal detectors.
 Aug 10-14   Keoni    Thermal validation dock uploads to the QA server.
 Tue Aug 11  Jeremy   First monthly scan on the new list. Watch line 3 that night all the same.
 Sep 5-7     Kwame, Kessler, Jeremy   Ovens to gateway 10.20.80.1. Stand-in address off (end of part C).
```

## changes/1\_GSO-DC1.txt

[Open the file](output/changes/1_GSO-DC1.txt) · text, 4 KB

```
#============================================================================
# 1. GSO-DC1   Windows Server 2022. Addresses for thin clients and named PCs
#============================================================================
# WHEN: Sunday July 19, or any day before July 25. 15 minutes. No outage.
# WHERE: PowerShell as administrator on GSO-DC1.
# Paste ONE block at a time. Lines that start with # are notes.

# ---------------------------------------------------------------------------
# STEP 1  BACKUP
# ---------------------------------------------------------------------------
New-Item -ItemType Directory -Force C:\Before-July26 | Out-Null
Export-DhcpServer -ComputerName GSO-DC1 -File C:\Before-July26\dhcp.xml -Leases -Force
Get-DhcpServerv4OptionValue -ScopeId 10.20.80.0 -All | Format-Table OptionId,Name,Value

# EXPECT: option 3 (Router) shows 10.20.80.2, the core switch. Write down what it shows.

# ---------------------------------------------------------------------------
# STEP 2  THIN CLIENTS ON THE PLANT FLOOR USE THE FIREWALL AS THEIR WAY OUT
# ---------------------------------------------------------------------------
# They pick it up when they next restart. Either address works until then.
Set-DhcpServerv4OptionValue -ScopeId 10.20.80.0 -Router 10.20.80.1

# CHECK: restart one thin client on July 19. It gets an address from .120 to .150, gateway
# 10.20.80.1, and opens the SCADA1 screen.
Get-DhcpServerv4OptionValue -ScopeId 10.20.80.0 -OptionId 3

# BACK OUT
# Set-DhcpServerv4OptionValue -ScopeId 10.20.80.0 -Router 10.20.80.2

# ---------------------------------------------------------------------------
# STEP 3  KEEP TUAN'S DESK PC ON ITS PRESENT ADDRESS
# ---------------------------------------------------------------------------
# The new rules let one office PC reach the EDI server by remote desktop: 10.20.10.77.
# First look: is it Tuan's?
Get-DhcpServerv4Lease -ScopeId 10.20.10.0 -IPAddress 10.20.10.77 | Format-List HostName,ClientId,AddressState

# If yes:
Get-DhcpServerv4Lease -ScopeId 10.20.10.0 -IPAddress 10.20.10.77 | Add-DhcpServerv4Reservation

# If not, reserve Tuan's real address and use that address in rule I16 of file 5, step A5.3.
# ONLY IF Nancy approves spare block D1 (QA screens) or D2 (planners), reserve those PCs too:
# 52,57,63,88,104,131 | ForEach-Object { Get-DhcpServerv4Lease -ScopeId 10.20.10.0 -IPAddress "10.20.10.$_" | Add-DhcpServerv4Reservation }
# 46,71 | ForEach-Object { Get-DhcpServerv4Lease -ScopeId 10.20.11.0 -IPAddress "10.20.11.$_" | Add-DhcpServerv4Reservation }

# BACK OUT
# Remove-DhcpServerv4Reservation -ScopeId 10.20.10.0 -IPAddress 10.20.10.77

# ---------------------------------------------------------------------------
# STEP 4  PUT NAMES TO ADDRESSES   (reading only)
# ---------------------------------------------------------------------------
# These PCs lose something on July 26. Send each group's names to the person shown.
# QA office, on the SCADA1 web screens: to Keoni
52,57,63,88,104,131 | ForEach-Object { Get-DhcpServerv4Lease -ScopeId 10.20.10.0 -IPAddress "10.20.10.$_" -ErrorAction SilentlyContinue } | Format-Table IPAddress,HostName

# Two planners on SCADA1 (.46, .71), and one PC that opened the line 2 PLC web page three times (.83): to Kwame
46,71,83 | ForEach-Object { Get-DhcpServerv4Lease -ScopeId 10.20.11.0 -IPAddress "10.20.11.$_" -ErrorAction SilentlyContinue } | Format-Table IPAddress,HostName

# 19 office PCs that read an outside mailbox (IMAP, port 993): to Nancy
50,56,57,64,73,98,102,113,139,163,172,192,195 | ForEach-Object { Get-DhcpServerv4Lease -ScopeId 10.20.10.0 -IPAddress "10.20.10.$_" -ErrorAction SilentlyContinue } | Format-Table IPAddress,HostName
26,27,148,177,181,193 | ForEach-Object { Get-DhcpServerv4Lease -ScopeId 10.20.11.0 -IPAddress "10.20.11.$_" -ErrorAction SilentlyContinue } | Format-Table IPAddress,HostName
```

## changes/2\_GSO-DUO.txt

[Open the file](output/changes/2_GSO-DUO.txt) · text, 4 KB

```
#============================================================================
# 2. GSO-DUO   10.20.20.15, Ubuntu 22.04, Duo authentication proxy
#============================================================================
# WHEN: by Wednesday July 22, before file 5 step A4. 45 minutes.
# STAFF VPN SIGN-INS FAIL for about a minute at step 4. Do it early or late in the day.
# Paste ONE block at a time. Lines that start with # are notes.
# Paths are Duo's normal ones. If yours differ, adjust.

# ---------------------------------------------------------------------------
# STEP 1  DOES DUO ACTUALLY WORK TODAY?   (do this first, it matters for statement 1)
# ---------------------------------------------------------------------------
# The firewall log covers every outgoing web connection since May 24, and this server is not in
# it once. About twelve people use the staff VPN on a working day. If this server cannot reach Duo, it may be
# letting people in on the password alone (Duo's default when its cloud cannot be reached).
#
#   a. Sign in to the staff VPN and press DENY on the phone. You must be refused.
#   b. Sign in again and ignore the prompt. You must be refused.
#   c. Duo admin panel, Reports, Authentication Log: both attempts are listed.
#
# If you got in either time, tell Nancy the same day: staff VPN has no second factor at present.
sudo /opt/duoauthproxy/bin/authproxy_connectivity_tool
sudo grep -nE '^\[|^(port|failmode|api_host|client|radius_ip|security_group_dn)' /opt/duoauthproxy/conf/authproxy.cfg
sudo ufw status

# ---------------------------------------------------------------------------
# STEP 2  DUO ADMIN PANEL
# ---------------------------------------------------------------------------
#   a. Users, filter by status "Bypass". There should be nobody. Fix any you find.
#   b. Applications, Protect an Application, "RADIUS". Name it "RFB vendor VPN".
#      Policy, New User policy: "Deny Access". Keep the three values it shows for step 3.
#   c. Add users: labelpro, triad1, triad2, triad3, triad4. One phone each, belonging to the named
#      person. Ben Elliott sends the four names and mobile numbers.
#   d. Licences: 58 of 75 used. These five make 63. The two planners, if they are not on Duo yet,
#      make 65. No purchase needed.

# ---------------------------------------------------------------------------
# STEP 3  ADD THE VENDOR SECTION
# ---------------------------------------------------------------------------
sudo cp -p /opt/duoauthproxy/conf/authproxy.cfg /opt/duoauthproxy/conf/authproxy.cfg.before-july26
sudo nano /opt/duoauthproxy/conf/authproxy.cfg

# Add this at the bottom, without the # signs. Do not change the staff section's port (1812).
# Make up a long random <VENDOR-RADIUS-SECRET>; the same one goes into file 5, step A4.
#
# [radius_server_duo_only]
# ikey=<FROM-STEP-2b>
# skey=<FROM-STEP-2b>
# api_host=<FROM-STEP-2b>
# radius_ip_1=10.20.254.1
# radius_secret_1=<VENDOR-RADIUS-SECRET>
# port=18120
# failmode=secure
#
# In the STAFF section, set the same last line:   failmode=secure
# "secure" means: if Duo cannot be reached, nobody gets in. Without it statement 1 is not true.
# The cost: if Duo is down, so is the staff VPN. Jeremy can still work from inside the building.

# If "ufw status" in step 1 said "active":
sudo ufw allow from 10.20.254.1 to any port 18120 proto udp

# ---------------------------------------------------------------------------
# STEP 4  RESTART AND CHECK
# ---------------------------------------------------------------------------
sudo /opt/duoauthproxy/bin/authproxyctl restart
sudo ss -lunp | grep -E '1812|18120'
sudo tail -n 30 /opt/duoauthproxy/log/authproxy.log

# EXPECT: two lines, 1812 and 18120. No "error" in the log.
# Then: a staff VPN sign-in works with APPROVE and is refused with DENY.
# Vendors are tested in file 5, step A4.

# BACK OUT
# sudo cp -p /opt/duoauthproxy/conf/authproxy.cfg.before-july26 /opt/duoauthproxy/conf/authproxy.cfg
# sudo /opt/duoauthproxy/bin/authproxyctl restart
```

## changes/3\_PLANT-FLOOR\_Kwame.txt

[Open the file](output/changes/3_PLANT-FLOOR_Kwame.txt) · text, 4 KB

```
============================================================================
3. PLANT FLOOR   Kwame, Sunday July 19, during sanitation. About 1 hour 45 minutes
============================================================================
DO NOT TOUCH: PLC-OV1, PLC-OV2, PLC-OV3 (10.20.80.31, .32, .33). Not the settings, not the
network, not a restart. They move over the Labor Day shutdown with Kessler, September 5 to 7.

Anything you do not get to on the 19th still works on the 26th, because the firewall will answer
on the old gateway address until Labor Day. Do the rest on a later Sunday.

STEP 1  Change ONE setting, the gateway, from 10.20.80.2 to 10.20.80.1. Leave address and mask alone.

   Done  Box         Address       What it is                  Check after
   [ ]   PLC-PKG3    10.20.80.37   Line 3 bagger PLC           Historian and MES still read it
   [ ]   PLC-PKG4    10.20.80.38   Line 4 PLC                  Historian and MES still read it
   [ ]   HMI-OVEN    10.20.80.47   Oven control room screen    Signs in; see note 1
   [ ]   LOG-OVEN    10.20.80.92   Oven exit logger, CCP-1     See note 2
   [ ]   MD-PKG3     10.20.80.72   Line 3 metal detector       Web page opens from GSO-QA1
   [ ]   LBL-3A      10.20.80.64   Label printer               Test label from MES
   [ ]   LBL-3B      10.20.80.65   Label printer               Test label from MES
   [ ]   LBL-4A      10.20.80.66   Label printer               Test label from MES
   [ ]   LBL-4B      10.20.80.67   Label printer               Test label from MES

   Note 1  HMI-OVEN is a screen, not an oven PLC, so it can be changed. Its protection agent has not
           been reporting. The wrong gateway is the likely reason; Jeremy checks it comes back.
   Note 2  Keoni or the QA server must show a fresh oven exit reading within 15 minutes.
   BACK OUT: put the gateway back to 10.20.80.2. It works either way until July 26.

STEP 2  SCADA1 clock. It takes its time from the core switch at 10.20.80.2, and every floor PLC takes
        its time from SCADA1. That source goes away on July 26. On GSO-SCADA1, Command Prompt as
        administrator:

   w32tm /query /source
   w32tm /config /syncfromflags:domhier /update
   net stop w32time
   net start w32time
   w32tm /resync
   w32tm /query /source

   CHECK: the last line names GSO-DC1 or GSO-DC2. SCADA2 and the PLCs still follow SCADA1.
   BACK OUT: w32tm /config /manualpeerlist:10.20.80.2 /syncfromflags:manual /update

STEP 3  The unlisted box at 10.20.80.77. Jeremy gets the switch port (file 5, step A2). Find it, most
        likely in a mixing cabinet that was shut on the walk round. Photograph it, note make, serial
        and any SIM card. Ring Halvorsen: is it theirs, who can use it, and what does it reach?
        Unplug it by July 26. A SIM card is a second way in that our firewall cannot see.

STEP 4  Try the stand-in address with Jeremy (file 5, step A3). Needs your laptop and 10 minutes.

BEFORE FRIDAY JULY 24
   [ ]  Historian web viewer: set up read-only pages of bake and freezer trends for the six QA PCs.
        They open it at https://10.20.20.35. Keoni tries it on at least two production days.
   [ ]  Planners: give both an ordinary login on GSO-ENGJ1, with Duo. From there they remote desktop
        to SCADA1 for the schedule board. Make the SCADA1 login view-only if SCADA allows.
        Windows allows two people at once on a server like this without extra licences. If that gets
        in the controls team's way, tell Jeremy: there is a spare block (D2) for it.
   [ ]  With Juan: what do the compressors do if PLC-FRZ1's demand message stops for a few minutes?
        It will, briefly, at about 04:25 on the 26th.
   [ ]  Was it expected that a Triad technician (192.168.44.52) was on SCADA1 by remote desktop three
        times, June 3 to June 30, the last one at 8 pm?

THE MAY 12 LINE 3 STOP
   The network records show our own vulnerability scanner going through the plant floor that night.
   It was on PLC-PKG3 from 22:39 to 22:41 and on MD-PKG3 from 22:50 to 22:52. That fits both of the
   times you gave. The plant floor was added to its list on May 11 and taken off on May 29. The new
   rules block the scanner from the plant floor and engine room for good.
```

## changes/4\_GSO-CORE1.txt

[Open the file](output/changes/4_GSO-CORE1.txt) · text, 8 KB

```
!============================================================================
! 4. GSO-CORE1   Catalyst 9300 stack. FIRST box in the window, Sunday July 26
!============================================================================
! Why: interface Vlan80 (CHG-1187) gives the switch its own address on the plant floor network.
! Office PCs and servers have been going straight across it, round the firewall. That is why the
! 2023 rule "no office access to plant floor" has never had a single hit, and why Gatewood could
! open SCADA1 from the front office. Closing it puts the firewall in the middle.
!
! It also affects: SCADA1's clock (file 3, step 2), thin client addresses (file 5, B1) and the
! three ovens (file 5, B1). DO NOT START unless file 3 step 2 and file 5 parts A0 to A5 are done.
!
! Work from JB-ADM. It does not use Vlan80, so you stay connected.

! STEP C1  BACKUP   (any day before the 26th)
! >>>>>>>> PASTE
terminal length 0
copy running-config flash:gso-core1-before-july26.cfg
show ip interface brief | exclude unassigned
show running-config interface Vlan80
! <<<<<<<< END

! STEP C2  START OF THE WINDOW   (04:10, after Triad has put the site on test)
! Go straight on to file 5, step B1. Until B1 is done the ovens and thin clients have no way out of
! the plant floor network. The lines are down and nothing on the floor itself stops.
! >>>>>>>> PASTE
configure terminal
interface Vlan80
 shutdown
end
! <<<<<<<< END

! CHECK
show ip interface brief | include Vlan80
show ip cef 10.20.80.10
show vlan id 80
! Expect: Vlan80 "administratively down". Next hop for 10.20.80.10 is 10.20.254.1 (the firewall).
! VLAN 80 itself still "active": the plant floor machines still talk to each other.
! The engine room is not touched: it has never had an address on this switch.
!
! Nothing is saved yet. A power cut brings the old set-up back.

! BACK OUT   (if file 5 B1 or B2 fails; first do their back-outs on the firewall)
! >>>>>>>> PASTE
configure terminal
interface Vlan80
 no shutdown
end
! <<<<<<<< END
! CHECK: Vlan80 up/up. Historian reads all 13 PLCs within 5 minutes.

! STEP C3  SAVE   (07:15, only after stop point 2 in file 5)
! >>>>>>>> PASTE
write memory
! <<<<<<<< END

! STEP C4  TIDY UP   (Thursday July 30, with file 5 part C)
! Takes the interface out altogether, so nobody can bring the side road back with one command.
! >>>>>>>> PASTE
configure terminal
no interface Vlan80
end
write memory
copy running-config flash:gso-core1-approved-july30.cfg
! <<<<<<<< END
! CHECK: "show ip interface brief" has no Vlan80 and no Vlan81. This is part of the monthly check.
!
! ALSO ASK KWAME: this switch accepts SSH from the jump host (10.20.50.20). With planners on the
! jump host that is worth closing. If nobody uses it:
!   configure terminal
!   ip access-list standard ACL-VTY
!   no 20
!   end

!============================================================================
! PLAN B   ONLY IF THE REHEARSAL IN FILE 5, STEP A3, FAILED
!============================================================================
! Keeps Vlan80 up for the three oven PLCs alone and sends everything else through the firewall.
! The switch checks addresses but does not track connections, so it is not a "stateful firewall":
! statement 2 is then "No" for the ovens until Labor Day. Use INSTEAD of C2 and file 5 B1.
! >>>>>>>> PASTE
configure terminal
ip access-list extended OVENS-FROM-PLC
 permit tcp host 10.20.80.31 eq 44818 host 10.20.20.35 established
 permit tcp host 10.20.80.31 eq 44818 host 10.20.50.11 established
 permit tcp host 10.20.80.31 eq 44818 host 10.20.50.12 established
 permit tcp host 10.20.80.31 eq 44818 host 10.20.50.13 established
 permit tcp host 10.20.80.31 eq 44818 host 10.20.50.14 established
 permit tcp host 10.20.80.31 eq 44818 host 10.20.50.20 established
 permit tcp host 10.20.80.32 eq 44818 host 10.20.20.35 established
 permit tcp host 10.20.80.32 eq 44818 host 10.20.50.11 established
 permit tcp host 10.20.80.32 eq 44818 host 10.20.50.12 established
 permit tcp host 10.20.80.32 eq 44818 host 10.20.50.13 established
 permit tcp host 10.20.80.32 eq 44818 host 10.20.50.14 established
 permit tcp host 10.20.80.32 eq 44818 host 10.20.50.20 established
 permit tcp host 10.20.80.33 eq 44818 host 10.20.20.35 established
 permit tcp host 10.20.80.33 eq 44818 host 10.20.50.11 established
 permit tcp host 10.20.80.33 eq 44818 host 10.20.50.12 established
 permit tcp host 10.20.80.33 eq 44818 host 10.20.50.13 established
 permit tcp host 10.20.80.33 eq 44818 host 10.20.50.14 established
 permit tcp host 10.20.80.33 eq 44818 host 10.20.50.20 established
 permit icmp 10.20.80.32 0.0.0.1 10.20.90.0 0.0.0.255 echo-reply
 permit icmp host 10.20.80.31 10.20.90.0 0.0.0.255 echo-reply
 deny ip any any log
ip access-list extended OVENS-TO-PLC
 permit tcp host 10.20.20.35 host 10.20.80.31 eq 44818
 permit tcp host 10.20.50.11 host 10.20.80.31 eq 44818
 permit tcp host 10.20.50.12 host 10.20.80.31 eq 44818
 permit tcp host 10.20.50.13 host 10.20.80.31 eq 44818
 permit tcp host 10.20.50.14 host 10.20.80.31 eq 44818
 permit tcp host 10.20.50.20 host 10.20.80.31 eq 44818
 permit tcp host 10.20.20.35 host 10.20.80.32 eq 44818
 permit tcp host 10.20.50.11 host 10.20.80.32 eq 44818
 permit tcp host 10.20.50.12 host 10.20.80.32 eq 44818
 permit tcp host 10.20.50.13 host 10.20.80.32 eq 44818
 permit tcp host 10.20.50.14 host 10.20.80.32 eq 44818
 permit tcp host 10.20.50.20 host 10.20.80.32 eq 44818
 permit tcp host 10.20.20.35 host 10.20.80.33 eq 44818
 permit tcp host 10.20.50.11 host 10.20.80.33 eq 44818
 permit tcp host 10.20.50.12 host 10.20.80.33 eq 44818
 permit tcp host 10.20.50.13 host 10.20.80.33 eq 44818
 permit tcp host 10.20.50.14 host 10.20.80.33 eq 44818
 permit tcp host 10.20.50.20 host 10.20.80.33 eq 44818
 permit icmp 10.20.90.0 0.0.0.255 10.20.80.32 0.0.0.1 echo
 permit icmp 10.20.90.0 0.0.0.255 host 10.20.80.31 echo
 deny ip any any log
ip route 10.20.80.0 255.255.255.240 10.20.254.1
ip route 10.20.80.16 255.255.255.248 10.20.254.1
ip route 10.20.80.24 255.255.255.252 10.20.254.1
ip route 10.20.80.28 255.255.255.254 10.20.254.1
ip route 10.20.80.30 255.255.255.255 10.20.254.1
ip route 10.20.80.34 255.255.255.254 10.20.254.1
ip route 10.20.80.36 255.255.255.252 10.20.254.1
ip route 10.20.80.40 255.255.255.248 10.20.254.1
ip route 10.20.80.48 255.255.255.240 10.20.254.1
ip route 10.20.80.64 255.255.255.192 10.20.254.1
ip route 10.20.80.128 255.255.255.128 10.20.254.1
interface Vlan80
 no ip helper-address 10.20.20.11
 ip access-group OVENS-FROM-PLC in
 ip access-group OVENS-TO-PLC out
end
! <<<<<<<< END
! On the firewall, instead of B1, only:   configure terminal / dhcprelay enable ot /
! dhcprelay setroute ot / end.   Every other box must be on gateway 10.20.80.1 first (file 3, step 1).
! CHECK: historian reads all 13 PLCs. "show ip cef 10.20.80.10" goes to 10.20.254.1.
! BACK OUT
! >>>>>>>> PASTE
configure terminal
interface Vlan80
 no ip access-group OVENS-FROM-PLC in
 no ip access-group OVENS-TO-PLC out
 ip helper-address 10.20.20.11
no ip route 10.20.80.0 255.255.255.240 10.20.254.1
no ip route 10.20.80.16 255.255.255.248 10.20.254.1
no ip route 10.20.80.24 255.255.255.252 10.20.254.1
no ip route 10.20.80.28 255.255.255.254 10.20.254.1
no ip route 10.20.80.30 255.255.255.255 10.20.254.1
no ip route 10.20.80.34 255.255.255.254 10.20.254.1
no ip route 10.20.80.36 255.255.255.252 10.20.254.1
no ip route 10.20.80.40 255.255.255.248 10.20.254.1
no ip route 10.20.80.48 255.255.255.240 10.20.254.1
no ip route 10.20.80.64 255.255.255.192 10.20.254.1
no ip route 10.20.80.128 255.255.255.128 10.20.254.1
no ip access-list extended OVENS-FROM-PLC
no ip access-list extended OVENS-TO-PLC
end
! <<<<<<<< END
```

## changes/5\_GSO-FW1.txt

[Open the file](output/changes/5_GSO-FW1.txt) · text, 54 KB

```
!============================================================================
! 5. GSO-FW1   Cisco FPR-1120, ASA 9.20(4)10
!============================================================================
! PART A is done before July 26. PART B is done in the window, AFTER 4_GSO-CORE1.txt.
! PART C is the tidy-up on Thursday July 30. PART D is spare blocks, used only if told to.
!
! HOW TO USE THIS FILE
! Work from JB-ADM (10.20.90.10). Paste ONE block at a time, from PASTE to END.
! Never paste the whole file: the back-out blocks are in here too.
! Lines that start with ! are notes and are harmless if pasted.
! Do the CHECK before moving on. If a check fails and is not fixed in 10 minutes,
! paste that step's back-out and ring Nancy.
!
! YOU FILL IN (passwords only, nothing else):
!   <VENDOR-RADIUS-SECRET>  same value you put on GSO-DUO in file 2
!   <LABELPRO-PASSWORD>     new password for Labelpro
!   <TRIAD1-PASSWORD> to <TRIAD4-PASSWORD>   one for each Triad technician
! Keep these out of email. Read them to the person by phone.

!============================================================================
! PART A   BEFORE JULY 26
!============================================================================

! A0  BACKUP AND "BEFORE" PICTURE   (first thing, 5 minutes, no effect on traffic)
! >>>>>>>> PASTE
terminal pager 0
copy /noconfirm running-config disk0:/gso-fw1-before-july26.cfg
copy /noconfirm running-config startup-config
show running-config all sysopt
show arp
show vpn-sessiondb l2l
show conn count
! <<<<<<<< END

! CHECK
! Log the session to a file on JB-ADM and keep it.
! "show running-config all sysopt" should include the line:  sysopt connection permit-vpn
! That line is why none of the Triad, Mebane or VPN rules has ever had a hit. Anything
! coming out of a tunnel skips the rule list. Step B3 turns it off.
! Also copy disk0:/gso-fw1-before-july26.cfg to GSO-FS1 in a folder only you can open:
! unlike "show run", that copy has the tunnel keys in clear.

! --------------------------------------------------------------------------
! A1  CLOSE THE DOORS THAT FACE THE INTERNET   (as soon as Nancy says yes)
! --------------------------------------------------------------------------
! Closes from the internet: remote desktop, remote management and the admin page on EDI1,
! the camera recorder, and SSH and ASDM on this firewall. Orders, portal and mail carry on.
! The line "gt 1023" is what really lets all of that in to EDI1. Deleting the remote desktop
! line on its own would change nothing.
!
! BEFORE YOU PASTE: Tuan must have his VPN login working, because his remote desktop from
! home stops here and goes over the VPN instead. Juan's phone app for the cameras stops.
! You can no longer manage this firewall from outside the building.
! >>>>>>>> PASTE
configure terminal
access-list outside_in line 9 extended permit tcp any host 172.20.10.15 range 50000 50100
no access-list outside_in extended permit tcp any host 172.20.10.15 gt 1023
no access-list outside_in extended permit tcp any host 172.20.10.15 eq 3389
no access-list outside_in extended permit tcp any host 10.20.20.46 eq 8000
no access-list outside_in extended permit tcp any host 10.20.20.46 eq rtsp
object network NAT-NVR1
no nat (inside,outside) static 203.0.113.21
exit
object network HOST-EDI1
host 172.20.10.15
exit
nat (dmz,outside) source static HOST-EDI1 HOST-EDI1 destination static NET-RA-STAFF NET-RA-STAFF no-proxy-arp route-lookup
no ssh 0.0.0.0 0.0.0.0 outside
no http 0.0.0.0 0.0.0.0 outside
end
clear conn address 172.20.10.15 port 3389
clear conn address 172.20.10.15 port 5985
clear conn address 172.20.10.15 port 8443
clear conn address 10.20.20.46
! <<<<<<<< END

! The new "nat" line is needed so Tuan's VPN session can reach EDI1 by its inside address.
! ERP2 may lose the EDI admin page for a second; it can simply be reopened.
! CHECK
show access-list outside_in | include 172.20.10.15
show running-config ssh
show running-config http
show conn address 172.20.10.15

! Expect: hits climbing on "ftp", on "range 50000 50100" and, from today, on "4080".
! ssh and http list 10.20.90.0 only.
! From a laptop on a phone hotspot (not the building wifi), all of these must fail:
!    Test-NetConnection 203.0.113.15 -Port 3389      Test-NetConnection 203.0.113.15 -Port 5985
!    Test-NetConnection 203.0.113.15 -Port 8443      Test-NetConnection 203.0.113.21 -Port 8000
!    Test-NetConnection 203.0.113.2  -Port 22        Test-NetConnection 203.0.113.2  -Port 8443
! Tuan: new FTPS and AS2 orders within 30 minutes; remote desktop to 172.20.10.15 over VPN.
!
! BACK OUT THIS STEP (only if the check fails)
! >>>>>>>> PASTE
configure terminal
no access-list outside_in extended permit tcp any host 172.20.10.15 range 50000 50100
access-list outside_in line 9 extended permit tcp any host 172.20.10.15 range 1024 3388
access-list outside_in line 10 extended permit tcp any host 172.20.10.15 range 3390 5984
access-list outside_in line 11 extended permit tcp any host 172.20.10.15 range 5986 8442
access-list outside_in line 12 extended permit tcp any host 172.20.10.15 range 8444 65535
end
! <<<<<<<< END

! That back-out widens the order ports again in case a partner uses one we have not seen. It does
! NOT reopen remote desktop, remote management or the admin page. There is no reason to.
! Then save:
! >>>>>>>> PASTE
write memory
! <<<<<<<< END

! --------------------------------------------------------------------------
! A2  THE BOX AT 10.20.80.77   (do this the same day as A1)
! --------------------------------------------------------------------------
! It is not on the inventory. It has held an outbound VPN to 198.51.100.212 (UDP 1194) since at
! least May 24 and moved 3.15 GB in 45 days. It is probably the remote access Halvorsen set up
! for the mixers, but nobody has confirmed that. Find it first:
! >>>>>>>> PASTE
show arp | include 10.20.80.77
show conn address 10.20.80.77
! <<<<<<<< END

! Take the MAC address from the first line to GSO-CORE1:   show mac address-table address xxxx.xxxx.xxxx
! Then the same command on the IDF switch it points to. That gives Kwame the port and cabinet.
! Also compare the whole "show arp" list for "ot" and "refrig" with the inventory, for any others.
! Kwame rings Halvorsen. If they do not say "yes, that is ours" the same day, block it at once:
! >>>>>>>> PASTE
configure terminal
access-list ot_in line 1 extended deny ip host 10.20.80.77 any log
end
clear conn address 10.20.80.77
! <<<<<<<< END

! CHECK: "show conn address 10.20.80.77" is empty. Mixers keep running; only the remote link stops.
! If it is Halvorsen's it can stay until July 26, when the new rules stop it anyway.
! BACK OUT THIS STEP (only if the check fails)
! >>>>>>>> PASTE
configure terminal
no access-list ot_in extended deny ip host 10.20.80.77 any log
end
! <<<<<<<< END

! --------------------------------------------------------------------------
! A3  REHEARSE THE STAND-IN ADDRESS   (Sunday July 19 with Kwame, or any day, 10 minutes)
! --------------------------------------------------------------------------
! The three oven PLCs use 10.20.80.2 (the core switch) as their way out and cannot be changed
! before September 5. In the window the switch gives that address up and this firewall answers
! for it. This tries the same trick on a spare address. Do NOT use .2 here: the switch still has it.
! First make sure .254 and .199 are free:  ping 10.20.80.254   and   ping 10.20.80.199   (no reply).
! >>>>>>>> PASTE
configure terminal
arp ot 10.20.80.254 0200.0a14.50fe alias
end
! <<<<<<<< END

! CHECK
! Kwame plugs a laptop into a plant floor port: address 10.20.80.199, mask 255.255.255.0,
! gateway 10.20.80.254. From it:
!    ping 10.20.20.11        replies
!    arp -a                  .254 shows the same hardware address as 10.20.80.1
! If either fails, stop here. Use PLAN B at the end of 4_GSO-CORE1.txt on the 26th and tell Nancy:
! Nicole's answer to statement 2 is then "No" for the ovens until Labor Day.
! Either way, remove the rehearsal line:
! >>>>>>>> PASTE
configure terminal
no arp ot 10.20.80.254 0200.0a14.50fe alias
end
! <<<<<<<< END

! --------------------------------------------------------------------------
! A4  VENDOR VPN WITH DUO   (after file 2 is done, by Wednesday July 22)
! --------------------------------------------------------------------------
! Labelpro and each Triad technician get their own login, their own password and a Duo prompt.
! The old erpconsult login goes: the contract ended in March, and a vendor login reached ERP1 on
! April 14. A login that is not set up for a named vendor is refused.
! >>>>>>>> PASTE
configure terminal
clear configure username erpconsult
aaa-server DUO-VENDOR protocol radius
exit
aaa-server DUO-VENDOR (inside) host 10.20.20.15
key <VENDOR-RADIUS-SECRET>
timeout 60
authentication-port 18120
exit
ip local pool POOL-LABELPRO 10.20.201.65-10.20.201.70 mask 255.255.255.0
ip local pool POOL-TRIAD 10.20.201.73-10.20.201.78 mask 255.255.255.0
access-list SPLIT-LABELPRO standard permit host 10.20.20.36
access-list SPLIT-TRIAD standard permit host 10.20.81.10
access-list SPLIT-TRIAD standard permit host 10.20.81.11
access-list SPLIT-TRIAD standard permit host 10.20.81.12
group-policy GP-NOACCESS internal
group-policy GP-NOACCESS attributes
vpn-simultaneous-logins 0
exit
group-policy GP-LABELPRO internal
group-policy GP-LABELPRO attributes
vpn-simultaneous-logins 1
vpn-idle-timeout 60
vpn-tunnel-protocol ssl-client
split-tunnel-policy tunnelspecified
split-tunnel-network-list value SPLIT-LABELPRO
address-pools value POOL-LABELPRO
exit
group-policy GP-TRIAD-RA internal
group-policy GP-TRIAD-RA attributes
vpn-simultaneous-logins 1
vpn-idle-timeout 60
vpn-tunnel-protocol ssl-client
split-tunnel-policy tunnelspecified
split-tunnel-network-list value SPLIT-TRIAD
address-pools value POOL-TRIAD
exit
username labelpro password <LABELPRO-PASSWORD> privilege 0
username labelpro attributes
vpn-group-policy GP-LABELPRO
service-type remote-access
exit
username triad1 password <TRIAD1-PASSWORD> privilege 0
username triad1 attributes
vpn-group-policy GP-TRIAD-RA
service-type remote-access
exit
username triad2 password <TRIAD2-PASSWORD> privilege 0
username triad2 attributes
vpn-group-policy GP-TRIAD-RA
service-type remote-access
exit
username triad3 password <TRIAD3-PASSWORD> privilege 0
username triad3 attributes
vpn-group-policy GP-TRIAD-RA
service-type remote-access
exit
username triad4 password <TRIAD4-PASSWORD> privilege 0
username triad4 attributes
vpn-group-policy GP-TRIAD-RA
service-type remote-access
exit
tunnel-group TG-VENDOR general-attributes
default-group-policy GP-NOACCESS
secondary-authentication-server-group DUO-VENDOR use-primary-username
exit
end
! <<<<<<<< END

! Write down which person is triad1, triad2, triad3 and triad4. One person, one login, no sharing.
! CHECK
test aaa-server authentication DUO-VENDOR host 10.20.20.15 username triad1 password push

! Expect: that technician's phone rings with a Duo prompt, and the firewall says "Successful".
! Then have them DENY a second one: the firewall must say "Rejected".
! Then a real login for Labelpro and all four Triad technicians: vpn.reedyforkbaking.com, group
! RFB-Vendor, own password, then "push" in the second password box.
!    show vpn-sessiondb anyconnect    Labelpro gets 10.20.201.65-70, Triad gets 10.20.201.73-78
! Labelpro opens MES1. Triad opens the refrigeration screen and both PLCs in Studio.
! Until July 26 these logins can still see more than that, exactly as vendor logins can today.
! The limit to named machines starts with step B3.
!
! BACK OUT THIS STEP (only if the check fails)
! >>>>>>>> PASTE
configure terminal
tunnel-group TG-VENDOR general-attributes
no secondary-authentication-server-group
default-group-policy GP-VENDOR
exit
end
! <<<<<<<< END

! That takes vendors back to password only. Keep it short: it makes statement 1 a "No".
! If all is well:
! >>>>>>>> PASTE
write memory
! <<<<<<<< END

! --------------------------------------------------------------------------
! A5  LOAD THE NEW RULES, NOT YET SWITCHED ON   (by Thursday July 23, no effect on traffic)
! --------------------------------------------------------------------------
! The new rules go in as six new lists next to the old ones. Nothing uses them until Part B, where
! each list is switched on with one line and switched back with one line.
! A5.1  Groups
! >>>>>>>> PASTE
configure terminal
object-group network OG-ENG-WS
network-object host 10.20.50.20
exit
object-group network OG-PLC
network-object host 10.20.80.37
network-object host 10.20.80.38
exit
object-group network OG-LABEL
network-object host 10.20.80.64
network-object host 10.20.80.65
network-object host 10.20.80.66
network-object host 10.20.80.67
exit
object-group network OG-OT-WIN
network-object host 10.20.80.46
network-object host 10.20.80.47
exit
object-group network OG-PKG-PLC
description Packaging PLCs, lines 1 to 4
network-object host 10.20.80.35
network-object host 10.20.80.36
network-object host 10.20.80.37
network-object host 10.20.80.38
exit
object-group network OG-METALDET
description Metal detectors, lines 1 to 4
network-object host 10.20.80.70
network-object host 10.20.80.71
network-object host 10.20.80.72
network-object host 10.20.80.73
exit
object-group network OG-TEMPLOG
description Proofer, oven exit and freezer exit loggers
network-object host 10.20.80.91
network-object host 10.20.80.92
network-object host 10.20.80.93
exit
object-group network OG-SCADA
description SCADA1 and SCADA2
network-object host 10.20.80.10
network-object host 10.20.80.11
exit
object-group network OG-REF-PLC
description Refrigeration PLCs
network-object host 10.20.81.11
network-object host 10.20.81.12
exit
object-group network OG-DMZ-HOSTS
description EDI1, PORTAL1, MXGW1
network-object host 172.20.10.15
network-object host 172.20.10.20
network-object host 172.20.10.40
exit
object-group network OG-PLANT-PCS
description Controls, jump host and maintenance PCs
network-object host 10.20.50.11
network-object host 10.20.50.12
network-object host 10.20.50.13
network-object host 10.20.50.14
network-object host 10.20.50.20
network-object host 10.20.50.31
network-object host 10.20.50.32
exit
object-group network OG-SRV-WEB
description Servers allowed out to secure web: DUO FS1 WSUS ERP1 ERP2 MES1 QA1 VEEAM PRT1 SCAN1
network-object host 10.20.20.15
network-object host 10.20.20.22
network-object host 10.20.20.25
network-object host 10.20.20.31
network-object host 10.20.20.32
network-object host 10.20.20.36
network-object host 10.20.20.37
network-object host 10.20.20.45
network-object host 10.20.20.50
network-object host 10.20.20.60
exit
object-group network OG-MEB-IT
description Mebane office PCs, MEB-DC1, MEB-MNT1. Never 10.21.81.0
network-object 10.21.10.0 255.255.255.0
network-object host 10.21.20.11
network-object host 10.21.50.11
exit
object-group network OG-INTERNAL
description All private networks
network-object 10.0.0.0 255.0.0.0
network-object 172.16.0.0 255.240.0.0
network-object 192.168.0.0 255.255.0.0
exit
object-group service OG-AD-TCP-2026 tcp
description Domain sign-in, TCP
port-object eq domain
port-object eq 88
port-object eq 135
port-object eq ldap
port-object eq 445
port-object eq 464
port-object eq 3268
port-object range 49152 65535
exit
object-group service OG-AD-UDP-2026 udp
description Domain sign-in and time, UDP
port-object eq domain
port-object eq 88
port-object eq ntp
port-object eq 389
exit
object-group service OG-VEEAM-IN tcp
description Veeam to the SCADA servers
port-object eq 445
port-object eq 6160
port-object eq 6162
exit
object-group service OG-ADMIN-TCP tcp
description Server and device administration
port-object eq ssh
port-object eq https
port-object eq 3389
exit
end
! <<<<<<<< END

! A5.2  OUT-2026: traffic coming from the internet and every VPN
! >>>>>>>> PASTE
configure terminal
access-list OUT-2026 remark === Internet housekeeping ===
access-list OUT-2026 remark O01 Jeremy B: Internet error messages coming back (packet too big, host unreachable)
access-list OUT-2026 extended permit icmp any any unreachable
access-list OUT-2026 remark O02 Jeremy B: Internet error messages coming back (traceroute)
access-list OUT-2026 extended permit icmp any any time-exceeded
access-list OUT-2026 remark === EDI server ===
access-list OUT-2026 remark O03 Tuan G: FTPS order drops. Source left open: grocers move address without notice
access-list OUT-2026 extended permit tcp any host 172.20.10.15 eq ftp
access-list OUT-2026 remark O04 Tuan G: The data half of those FTPS order drops
access-list OUT-2026 extended permit tcp any host 172.20.10.15 range 50000 50100
access-list OUT-2026 remark O05 Tuan G: AS2 orders in from the three fixed partners
access-list OUT-2026 extended permit tcp object-group OG-AS2-PARTNERS host 172.20.10.15 eq 4080
access-list OUT-2026 remark === Customer portal and mail ===
access-list OUT-2026 remark O06 Tuan G: Customers to the order portal
access-list OUT-2026 extended permit tcp any host 172.20.10.20 eq https
access-list OUT-2026 remark O07 Tuan G: Portal plain-web address, redirects to the secure one
access-list OUT-2026 extended permit tcp any host 172.20.10.20 eq www
access-list OUT-2026 remark O08 Jeremy B: Incoming mail, from the mail filtering service only
access-list OUT-2026 extended permit tcp object-group OG-EOP host 172.20.10.40 eq smtp
access-list OUT-2026 remark === Mebane (company site, over the site-to-site tunnel) ===
access-list OUT-2026 remark O09 Jeremy B: Mebane domain controller to the Greensboro domain controllers
access-list OUT-2026 extended permit ip host 10.21.20.11 object-group OG-DC
access-list OUT-2026 remark O10 Jeremy B: Mebane office PCs to the file server
access-list OUT-2026 extended permit tcp 10.21.10.0 255.255.255.0 host 10.20.20.22 eq 445
access-list OUT-2026 remark O11 Jeremy B: Mebane office PCs to the print server
access-list OUT-2026 extended permit tcp 10.21.10.0 255.255.255.0 host 10.20.20.50 eq 445
access-list OUT-2026 remark O12 Tuan G: Mebane office PCs to ERP
access-list OUT-2026 extended permit tcp 10.21.10.0 255.255.255.0 host 10.20.20.32 eq https
access-list OUT-2026 remark O13 Tuan G: Mebane RF scanners to ERP
access-list OUT-2026 extended permit tcp 10.21.60.0 255.255.255.0 host 10.20.20.32 eq https
access-list OUT-2026 remark O14 Juan C: Mebane night maintenance PC to the refrigeration operator screen
access-list OUT-2026 extended permit tcp host 10.21.50.11 host 10.20.81.10 eq 3389
access-list OUT-2026 remark === Staff VPN (Duo) ===
access-list OUT-2026 remark O15 Jeremy B: Staff VPN name lookups
access-list OUT-2026 extended permit udp 10.20.200.0 255.255.255.0 object-group OG-DC eq domain
access-list OUT-2026 remark O16 Jeremy B: Staff VPN name lookups, large answers
access-list OUT-2026 extended permit tcp 10.20.200.0 255.255.255.0 object-group OG-DC eq domain
access-list OUT-2026 remark O17 Jeremy B: Staff VPN to the file server
access-list OUT-2026 extended permit tcp 10.20.200.0 255.255.255.0 host 10.20.20.22 eq 445
access-list OUT-2026 remark O18 Tuan G: Staff VPN to ERP
access-list OUT-2026 extended permit tcp 10.20.200.0 255.255.255.0 host 10.20.20.32 eq https
access-list OUT-2026 remark O19 Kwame H: Controls staff at home to the jump host (second Duo prompt there)
access-list OUT-2026 extended permit tcp 10.20.200.0 255.255.255.0 host 10.20.50.20 eq 3389
access-list OUT-2026 remark O20 Tuan G: Tuan at home to the EDI server, over the VPN instead of the open internet
access-list OUT-2026 extended permit tcp 10.20.200.0 255.255.255.0 host 172.20.10.15 eq 3389
access-list OUT-2026 remark === Vendor VPN (Duo from this change on) ===
access-list OUT-2026 remark O21 Tuan G: Labelpro to MES1 and nothing else
access-list OUT-2026 extended permit tcp 10.20.201.64 255.255.255.248 host 10.20.20.36 eq 3389
access-list OUT-2026 remark O22 Juan C: Triad technicians to the refrigeration operator screen

… (the rest is in the original file)
```

## GSO-FW1\_rule\_review.xlsx

[Open the file](output/GSO-FW1_rule_review.xlsx) · Excel workbook, 45 KB

**Sheet: Summary**

| GSO-FW1 firewall rule review |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reedy Fork Baking Company, Greensboro. Review of the configuration of July 8, 2026. Issued July 17, 2026. |   |   |   |   |   |   |
| Status: PLANNED. Changes are made on July 26 and the old rules deleted on July 30. "Date done" and "Owner agrees" are filled in then, and this line changed. Until that is complete this is a plan, not evidence for statement 5. |   |   |   |   |   |   |
| List | Keep | Tighten | Replace | Remove | Total | New rules |
| outside\_in   From the internet and VPNs | 9 | 3 | 2 | 15 | 29 | 27 |
| inside\_in   From office, servers, controls PCs | 16 | 10 | 2 | 4 | 32 | 38 |
| dmz\_in   From the DMZ | 12 | 1 | 0 | 5 | 18 | 14 |
| ot\_in   From the plant floor | 9 | 1 | 0 | 4 | 14 | 11 |
| refrig\_in   From the engine room | 5 | 1 | 0 | 3 | 9 | 7 |
| guest\_in   From guest wifi | 6 | 0 | 0 | 2 | 8 | 5 |
| SPLIT-GSO   VPN route list | 2 | 0 | 0 | 1 | 3 | 2 |
| CRYPTO-MEBANE   Mebane tunnel | 1 | 0 | 0 | 0 | 1 | 1 |
| CRYPTO-TRIAD   Triad tunnel | 1 | 0 | 0 | 0 | 1 | 1 |
| CM-1187   Tracking exception | 0 | 0 | 0 | 2 | 2 | 0 |
| Total | 61 | 16 | 4 | 36 | 117 | 106 |
| How to read it |   |   |   |   |   |   |
| Rule review: every rule on the firewall today, what happens to it, why, and who owns it. |   |   |   |   |   |   |
| New rule set: what is there from July 26, each rule with its owner and the evidence for it. |   |   |   |   |   |   |
| Other settings: things outside the lists that decide what gets through. |   |   |   |   |   |   |
| Traffic check: what the new rules would have allowed and stopped, tested on the recorded traffic. |   |   |   |   |   |   |
| Pen test findings: where each Gatewood finding is dealt with. |   |   |   |   |   |   |
| Outcomes: Keep = same purpose and people, perhaps with a missing machine added. Tighten = same purpose, fewer sources, targets or ports. Replace = need met another way. Remove = no current need, duplicate, or no effect. |   |   |   |   |   |   |
| Owners were assigned from the asset list and each person's own email. Each owner has still to agree. |   |   |   |   |   |   |
| Not covered: the firewall at the Mebane site. Its configuration was not part of this review. |   |   |   |   |   |   |

**Sheet: Rule review**

| Rule review |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Every entry in every list on GSO-FW1 as of July 8, 2026. Counters restarted May 24, so "no hits" covers 45 days, not all time. Line numbers are those in "show access-list", where remarks also count. |   |   |   |   |   |   |   |   |   |   |   |
| No. | List and line | Where traffic comes from | What the rule does, in plain English | Rule as it is today | Hits May 24 to July 8 | Outcome | Why | New rule(s) | Owner | Owner agrees (initials, date) | Date done |
| 1 | outside\_in<br>line 2 | From the internet and VPNs | Ping replies from the internet | permit icmp any any echo-reply | 0 | Remove | Not needed. The firewall already lets replies to our own pings back in. No hits. |   | Jeremy Burns |   |   |
| 2 | outside\_in<br>line 3 | From the internet and VPNs | Internet error messages (unreachable) | permit icmp any any unreachable | 18822 | Keep | Needed so connections recover when a path or packet size is wrong. | O01 | Jeremy Burns |   |   |
| 3 | outside\_in<br>line 4 | From the internet and VPNs | Internet error messages (traceroute) | permit icmp any any time-exceeded | 2207 | Keep | Used for fault-finding. | O02 | Jeremy Burns |   |   |
| 4 | outside\_in<br>line 6 | From the internet and VPNs | Anyone to the EDI server, FTPS sign-in | permit tcp any host 172.20.10.15 eq ftp | 5130 | Keep | Four grocery accounts drop orders here. They change address without notice, so the source stays open. Encryption is forced on by the server. | O03 | Tuan Goldberg |   |   |
| 5 | outside\_in<br>line 7 | From the internet and VPNs | Anyone to the EDI server, old-style FTPS | permit tcp any host 172.20.10.15 eq 990 | 0 | Remove | No hits. Partners use port 21. |   | Tuan Goldberg |   |   |
| 6 | outside\_in<br>line 9 | From the internet and VPNs | Anyone to the EDI server, every port above 1023 | permit tcp any host 172.20.10.15 gt 1023 | 28011 | Tighten | Meant for FTPS data but it opened everything: 17,394 remote desktop, 329 remote management and 264 admin page connections came in here. Cut to the server's own data range, 50000 to 50100. | O04 | Tuan Goldberg |   |   |
| 7 | outside\_in<br>line 11 | From the internet and VPNs | Three AS2 partners to the EDI server | permit tcp object-group OG-AS2-PARTNERS host 172.20.10.15 eq 4080 | 0 | Keep | No hits only because line 9 caught the traffic first. The partners made 5,478 connections. | O05 | Tuan Goldberg |   |   |
| 8 | outside\_in<br>line 13 | From the internet and VPNs | Anyone to the EDI server, remote desktop ("TEMP", March 2020) | permit tcp any host 172.20.10.15 eq 3389 | 0 | Remove | Pen test G-01. Tuan uses the staff VPN, which has a second factor. No hits only because line 9 caught the traffic first. | O20 | Tuan Goldberg |   |   |
| 9 | outside\_in<br>line 15 | From the internet and VPNs | Customers to the order portal, secure | permit tcp any host 172.20.10.20 eq https | 41421 | Keep | The portal's purpose. 41,421 connections. | O06 | Tuan Goldberg |   |   |
| 10 | outside\_in<br>line 16 | From the internet and VPNs | Customers to the order portal, plain web | permit tcp any host 172.20.10.20 eq www | 5102 | Keep | Only sends people on to the secure address. | O07 | Tuan Goldberg |   |   |
| 11 | outside\_in<br>line 17 | From the internet and VPNs | Order portal again, by its outside address | permit tcp any host 203.0.113.20 eq https | 0 | Remove | Duplicate that can never match: this firewall checks the inside address. |   | Tuan Goldberg |   |   |
| 12 | outside\_in<br>line 18 | From the internet and VPNs | Anyone to the test portal | permit tcp any host 172.20.10.22 eq 8080 | 0 | Remove | Test portal is powered off. Pen test G-08. |   | Tuan Goldberg |   |   |
| 13 | outside\_in<br>line 20 | From the internet and VPNs | Anyone to old webmail, secure web | permit tcp any host 172.20.10.25 eq https | 0 | Remove | Server retired November 2021. Pen test G-08. |   | Jeremy Burns |   |   |
| 14 | outside\_in<br>line 21 | From the internet and VPNs | Anyone to old webmail, mail | permit tcp any host 172.20.10.25 eq smtp | 0 | Remove | Server retired November 2021. Pen test G-08. |   | Jeremy Burns |   |   |
| 15 | outside\_in<br>line 23 | From the internet and VPNs | Mail filtering service to our mail gateway | permit tcp object-group OG-EOP host 172.20.10.40 eq smtp | 11854 | Keep | All incoming mail. 11,854 connections. | O08 | Jeremy Burns |   |   |
| 16 | outside\_in<br>line 25 | From the internet and VPNs | Anyone to the camera recorder | permit tcp any host 10.20.20.46 eq 8000 | 1358 | Remove | Pen test G-02. Connections came from 655 addresses. Juan can do without the phone app. |   | Juan Chapman |   |   |
| 17 | outside\_in<br>line 26 | From the internet and VPNs | Anyone to the camera recorder, live video | permit tcp any host 10.20.20.46 eq rtsp | 576 | Remove | Pen test G-02. As line 25. |   | Juan Chapman |   |   |
| 18 | outside\_in<br>line 28 | From the internet and VPNs | Triad network to the refrigeration operator screen | permit tcp 192.168.44.0 255.255.255.0 host 10.20.81.10 eq 3389 | 0 | Replace | Moves to the vendor VPN, where each technician has a named login and a second factor. No hits because tunnel traffic skipped this list (see Other settings, row 1). | O22 | Juan Chapman |   |   |
| 19 | outside\_in<br>line 29 | From the internet and VPNs | Triad network to refrigeration PLC 1 | permit tcp 192.168.44.0 255.255.255.0 host 10.20.81.11 eq 44818 | 0 | Replace | As line 28. Triad also needs PLC 2, which this rule left out but which was reachable anyway. | O23 | Juan Chapman |   |   |
| 20 | outside\_in<br>line 30 | From the internet and VPNs | Refuse everything else from Triad | deny ip 192.168.44.0 255.255.255.0 any log | 0 | Keep | It was never applied. From July 26 it is. Until then Triad addresses could and did reach other machines: SCADA1 and the file server. | O24 | Juan Chapman |   |   |
| 21 | outside\_in<br>line 32 | From the internet and VPNs | All of Mebane to all of Greensboro | permit ip 10.21.0.0 255.255.0.0 10.20.0.0 255.255.0.0 | 0 | Tighten | Company site, but every network to every network is more than it uses. Cut to the six flows seen. | O09, O10, O11, O12, O13, O14, O25 | Jeremy Burns |   |   |
| 22 | outside\_in<br>line 33 | From the internet and VPNs | Staff VPN to all of Greensboro | permit ip 10.20.200.0 255.255.255.0 10.20.0.0 255.255.0.0 | 0 | Tighten | Cut to name lookups, file server, ERP, the jump host and, for Tuan, the EDI server. Controls staff at home go through the jump host. | O15, O16, O17, O18, O19, O26 | Jeremy Burns |   |   |
| 23 | outside\_in<br>line 35 | From the internet and VPNs | Anyone to the firewall itself, VPN setup | permit udp any host 203.0.113.2 eq isakmp | 0 | Remove | Has no effect. This list does not govern traffic to the firewall itself. The tunnels work without it. |   | Jeremy Burns |   |   |
| 24 | outside\_in<br>line 36 | From the internet and VPNs | Anyone to the firewall itself, VPN setup (NAT) | permit udp any host 203.0.113.2 eq 4500 | 0 | Remove | Has no effect. As line 35. |   | Jeremy Burns |   |   |
| 25 | outside\_in<br>line 37 | From the internet and VPNs | Anyone to the firewall itself, VPN data | permit esp any host 203.0.113.2 | 0 | Remove | Has no effect. As line 35. |   | Jeremy Burns |   |   |
| 26 | outside\_in<br>line 38 | From the internet and VPNs | Refuse SSH to the firewall from outside | deny tcp any host 203.0.113.2 eq ssh log | 0 | Remove | Had no effect, which is why pen test G-03 found SSH open. Management from outside is switched off at its own setting instead. |   | Jeremy Burns |   |   |
| 27 | outside\_in<br>line 39 | From the internet and VPNs | Refuse the firewall admin page from outside | deny tcp any host 203.0.113.2 eq 8443 log | 0 | Remove | As line 38. |   | Jeremy Burns |   |   |
| 28 | outside\_in<br>line 41 | From the internet and VPNs | ERP consultant to the old ERP server | permit tcp host 198.51.100.17 host 10.20.20.90 eq 3389 | 0 | Remove | Server retired August 2024, consultant's contract ended March 2026. |   | Tuan Goldberg |   |   |
| 29 | outside\_in<br>line 42 | From the internet and VPNs | Refuse everything else from the internet | deny ip any any log | 4188306 | Keep | The default. 4,188,306 refusals. | O27 | Jeremy Burns |   |   |
| 30 | inside\_in<br>line 2 | From office, servers, controls PCs | No office PCs to the plant floor (2023 audit item 7) | deny ip object-group OG-OFFICE 10.20.80.0 255.255.255.0 log | 0 | Replace | Right idea, never had a hit: the core switch passed office traffic straight to the plant floor without it reaching the firewall. That path closes on July 26. The new rule refuses every inside network, not only the office. | I22 | Kwame Hunter |   |   |
| 31 | inside\_in<br>line 4 | From office, servers, controls PCs | Historian to the floor PLCs | permit tcp host 10.20.20.35 object-group OG-PLC eq 44818 | 0 | Keep | Batch record. PLC-PKG3 and PLC-PKG4 were missing and are added: all 13 are read today. | I01 | Kwame Hunter |   |   |
| 32 | inside\_in<br>line 5 | From office, servers, controls PCs | Controls PCs to the plant floor, Studio | permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 44818 | 0 | Tighten | Same people, now to PLCs only. The jump host is added: it was missing. | I04 | Kwame Hunter |   |   |
| 33 | inside\_in<br>line 6 | From office, servers, controls PCs | Controls PCs to the plant floor, remote desktop | permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 3389 | 0 | Tighten | Same people, now to the nine Windows machines only. Jump host added. | I05 | Kwame Hunter |   |   |
| 34 | inside\_in<br>line 7 | From office, servers, controls PCs | Controls PCs to the plant floor, VNC | permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 5900 | 0 | Tighten | Now to HMI-PKG3 only, the one screen that is not Windows. Jump host added. | I06 | Kwame Hunter |   |   |
| 35 | inside\_in<br>line 8 | From office, servers, controls PCs | MES to the label printers | permit tcp host 10.20.20.36 object-group OG-LABEL eq 9100 | 0 | Keep | Lines 3 and 4 were missing and are added: all eight print today. | I03 | Kwame Hunter |   |   |
| 36 | inside\_in<br>line 9 | From office, servers, controls PCs | QA server to the plant floor, logger reads | permit tcp host 10.20.20.37 10.20.80.0 255.255.255.0 eq 502 | 0 | Tighten | Now to the three temperature loggers only. | I07 | Keoni Fowler |   |   |
| 37 | inside\_in<br>line 10 | From office, servers, controls PCs | Backup server to SCADA1 | permit tcp host 10.20.20.45 host 10.20.80.10 eq 445 | 0 | Keep | SCADA2 and two more backup ports added: both servers are backed up nightly. | I09 | Jeremy Burns |   |   |
| 38 | inside\_in<br>line 12 | From office, servers, controls PCs | Historian to refrigeration PLC 1 | permit tcp host 10.20.20.35 host 10.20.81.11 eq 44818 | 1025 | Keep | Merged with line 13. | I10 | Juan Chapman |   |   |
| 39 | inside\_in<br>line 13 | From office, servers, controls PCs | Historian to refrigeration PLC 2 | permit tcp host 10.20.20.35 host 10.20.81.12 eq 44818 | 1068 | Keep | Merged with line 12. | I10 | Juan Chapman |   |   |
| 40 | inside\_in<br>line 14 | From office, servers, controls PCs | Maintenance office to the refrigeration operator screen | permit tcp object-group OG-MAINT host 10.20.81.10 eq 3389 | 199 | Keep | 199 connections. | I11 | Juan Chapman |   |   |
| 41 | inside\_in<br>line 16 | From office, servers, controls PCs | Historian to the Mebane refrigeration PLC | permit tcp host 10.20.20.35 host 10.21.81.11 eq 44818 | 1033 | Keep | 1,033 connections. | I12 | Juan Chapman |   |   |
| 42 | inside\_in<br>line 17 | From office, servers, controls PCs | Domain controllers to Mebane's domain controller | permit ip object-group OG-DC host 10.21.20.11 | 8994 | Keep | Sign-in directory copies between the sites. | I13 | Jeremy Burns |   |   |
| 43 | inside\_in<br>line 19 | From office, servers, controls PCs | Management network to anywhere | permit ip 10.20.90.0 255.255.255.0 any | 6120 | Tighten | Cut to ping, and to the admin PC for the DMZ servers, Mebane and secure web. No way into the plant floor. Jeremy to confirm nothing else is used. | I14, I18, I20, I35 | Jeremy Burns |   |   |
| 44 | inside\_in<br>line 21 | From office, servers, controls PCs | Vulnerability scanner to anywhere | permit ip host 10.20.20.60 any | 0 | Tighten | Now to the DMZ servers and Mebane office machines, and refused to the plant floor and engine room. Its May 12 pass through the plant floor lines up with a stopped PLC on line 3. | I15, I19, I21 | Jeremy Burns |   |   |
| 45 | inside\_in<br>line 22 | From office, servers, controls PCs | Domain controllers, name lookups | permit udp object-group OG-DC any eq domain | 787517 | Keep | 787,517 lookups. | I23 | Jeremy Burns |   |   |
| 46 | inside\_in<br>line 23 | From office, servers, controls PCs | Domain controllers, name lookups (large answers) | permit tcp object-group OG-DC any eq domain | 0 | Keep | No hits, but needed whenever an answer is too long for the usual form. | I24 | Jeremy Burns |   |   |
| 47 | inside\_in<br>line 24 | From office, servers, controls PCs | Domain controllers, time | permit udp object-group OG-DC any eq ntp | 2262 | Keep | Every clock in the company starts here. | I25 | Jeremy Burns |   |   |
| 48 | inside\_in<br>line 25 | From office, servers, controls PCs | Mail relay to the filtering service | permit tcp host 10.20.20.40 object-group OG-EOP eq smtp | 4800 | Keep | 4,800 connections. | I26 | Jeremy Burns |   |   |
| 49 | inside\_in<br>line 26 | From office, servers, controls PCs | Anyone inside to plain web | permit tcp any any eq www | 58761 | Tighten | Only office PCs used it, so only they keep it. The QA server's reject logs, which also used it, get their own rule. | I08, I29 | Jeremy Burns |   |   |
| 50 | inside\_in<br>line 27 | From office, servers, controls PCs | Anyone inside to secure web | permit tcp any any eq https | 2078938 | Tighten | Office PCs, plant office PCs and ten named servers. Phones, handheld scanners and printers never used it. | I28, I33, I34 | Jeremy Burns |   |   |
| 51 | inside\_in<br>line 29 | From office, servers, controls PCs | Phones to the phone service, call setup | permit udp 10.20.30.0 255.255.255.0 host 192.0.2.200 eq sip | 27036 | Keep | 30 phones. | I36 | Jeremy Burns |   |   |
| 52 | inside\_in<br>line 30 | From office, servers, controls PCs | Phones to the phone service, audio | permit udp 10.20.30.0 255.255.255.0 host 192.0.2.200 range 16384 32767 | 5831 | Keep | 30 phones. | I37 | Jeremy Burns |   |   |
| 53 | inside\_in<br>line 32 | From office, servers, controls PCs | Anyone inside, Teams calls | permit udp any any range 3478 3481 | 7928 | Tighten | Office PCs only. | I31 | Jeremy Burns |   |   |
| 54 | inside\_in<br>line 34 | From office, servers, controls PCs | ERP to the bank, positive pay file | permit tcp host 10.20.20.31 host 192.0.2.66 eq ssh | 33 | Keep | Every weekday about 5:30 pm. | I27 | Nicole Lewis |   |   |
| 55 | inside\_in<br>line 36 | From office, servers, controls PCs | Old ERP server to anywhere | permit ip host 10.20.20.90 any | 0 | Remove | Server retired August 2024. |   | Tuan Goldberg |   |   |
| 56 | inside\_in<br>line 38 | From office, servers, controls PCs | Office PCs to the order portal | permit tcp object-group OG-OFFICE host 172.20.10.20 eq https | 0 | Remove | No office PC has used it in 90 days of core switch records. Tuan to confirm. |   | Tuan Goldberg |   |   |
| 57 | inside\_in<br>line 39 | From office, servers, controls PCs | ERP2 to the EDI admin page | permit tcp host 10.20.20.32 host 172.20.10.15 eq 8443 | 62 | Keep | 62 connections. | I17 | Tuan Goldberg |   |   |

… (60 more rows in the original file)

**Sheet: New rule set**

| New rule set |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The complete rule set from July 26, 2026. Every list ends in "refuse everything else", and refusals are logged. Read top to bottom: the first match decides. |   |   |   |   |   |   |   |   |
| New rule | List | Section | What it is for | Rule | Evidence it is needed | Comes from | Owner | Owner agrees (initials, date) |
| O01 | OUT-2026 | Internet housekeeping | Internet error messages coming back (packet too big, host unreachable) | permit icmp any any unreachable | 18,822 hits | outside\_in 3 | Jeremy Burns |   |
| O02 | OUT-2026 | Internet housekeeping | Internet error messages coming back (traceroute) | permit icmp any any time-exceeded | 2,207 hits | outside\_in 4 | Jeremy Burns |   |
| O03 | OUT-2026 | EDI server | Grocery accounts sign in to drop orders (FTPS). Source left open: they change address without notice | permit tcp any host 172.20.10.15 eq ftp | 5,130 connections, 4 busy partner addresses | outside\_in 6 | Tuan Goldberg |   |
| O04 | OUT-2026 | EDI server | The data half of those FTPS order drops | permit tcp any host 172.20.10.15 range 50000 50100 | Partners use ports 50009 to 50091 | outside\_in 9 | Tuan Goldberg |   |
| O05 | OUT-2026 | EDI server | AS2 orders in from the three fixed partners | permit tcp object-group OG-AS2-PARTNERS host 172.20.10.15 eq 4080 | 5,478 connections from 3 partners | outside\_in 11 | Tuan Goldberg |   |
| O06 | OUT-2026 | Customer portal and mail | Customers to the order portal | permit tcp any host 172.20.10.20 eq https | 41,421 connections | outside\_in 15 | Tuan Goldberg |   |
| O07 | OUT-2026 | Customer portal and mail | Portal plain-web address, redirects to the secure one | permit tcp any host 172.20.10.20 eq www | 5,102 connections | outside\_in 16 | Tuan Goldberg |   |
| O08 | OUT-2026 | Customer portal and mail | Incoming mail, from the mail filtering service only | permit tcp object-group OG-EOP host 172.20.10.40 eq smtp | 11,854 connections | outside\_in 23 | Jeremy Burns |   |
| O09 | OUT-2026 | Mebane (company site, over the site-to-site tunnel) | Mebane domain controller to the Greensboro domain controllers | permit ip host 10.21.20.11 object-group OG-DC | AD and DNS all day | outside\_in 32 | Jeremy Burns |   |
| O10 | OUT-2026 | Mebane (company site, over the site-to-site tunnel) | Mebane office PCs to the file server | permit tcp 10.21.10.0 255.255.255.0 host 10.20.20.22 eq 445 | 8 PCs, daily | outside\_in 32 | Jeremy Burns |   |
| O11 | OUT-2026 | Mebane (company site, over the site-to-site tunnel) | Mebane office PCs to the print server | permit tcp 10.21.10.0 255.255.255.0 host 10.20.20.50 eq 445 | 8 PCs, daily | outside\_in 32 | Jeremy Burns |   |
| O12 | OUT-2026 | Mebane (company site, over the site-to-site tunnel) | Mebane office PCs to ERP | permit tcp 10.21.10.0 255.255.255.0 host 10.20.20.32 eq https | 8 PCs, daily | outside\_in 32 | Tuan Goldberg |   |
| O13 | OUT-2026 | Mebane (company site, over the site-to-site tunnel) | Mebane RF scanners to ERP | permit tcp 10.21.60.0 255.255.255.0 host 10.20.20.32 eq https | 6 scanners, all day | outside\_in 32 | Tuan Goldberg |   |
| O14 | OUT-2026 | Mebane (company site, over the site-to-site tunnel) | Mebane night maintenance PC to the refrigeration operator screen | permit tcp host 10.21.50.11 host 10.20.81.10 eq 3389 | 51 connections, nightly | outside\_in 32 | Juan Chapman |   |
| O15 | OUT-2026 | Staff VPN (Duo) | Staff VPN name lookups | permit udp 10.20.200.0 255.255.255.0 object-group OG-DC eq domain | 12 people | outside\_in 33 | Jeremy Burns |   |
| O16 | OUT-2026 | Staff VPN (Duo) | Staff VPN name lookups, large answers | permit tcp 10.20.200.0 255.255.255.0 object-group OG-DC eq domain | Standard companion to the line above | outside\_in 33 | Jeremy Burns |   |
| O17 | OUT-2026 | Staff VPN (Duo) | Staff VPN to the file server | permit tcp 10.20.200.0 255.255.255.0 host 10.20.20.22 eq 445 | 12 people, daily | outside\_in 33 | Jeremy Burns |   |
| O18 | OUT-2026 | Staff VPN (Duo) | Staff VPN to ERP | permit tcp 10.20.200.0 255.255.255.0 host 10.20.20.32 eq https | 12 people, daily | outside\_in 33 | Tuan Goldberg |   |
| O19 | OUT-2026 | Staff VPN (Duo) | Controls staff at home to the jump host (second Duo prompt there) | permit tcp 10.20.200.0 255.255.255.0 host 10.20.50.20 eq 3389 | 45 sessions in 90 days | outside\_in 33 | Kwame Hunter |   |
| O20 | OUT-2026 | Staff VPN (Duo) | Tuan at home to the EDI server, over the VPN instead of the open internet | permit tcp 10.20.200.0 255.255.255.0 host 172.20.10.15 eq 3389 | Replaces 19 direct sessions from one outside address | outside\_in 13 | Tuan Goldberg |   |
| O21 | OUT-2026 | Vendor VPN (Duo from this change on) | Labelpro to MES1 and nothing else | permit tcp 10.20.201.64 255.255.255.248 host 10.20.20.36 eq 3389 | 3 sessions in 90 days | (none: ran unfiltered) | Tuan Goldberg |   |
| O22 | OUT-2026 | Vendor VPN (Duo from this change on) | Triad technicians to the refrigeration operator screen | permit tcp 10.20.201.72 255.255.255.248 host 10.20.81.10 eq 3389 | 108 sessions, until now over the tunnel | outside\_in 28 | Juan Chapman |   |
| O23 | OUT-2026 | Vendor VPN (Duo from this change on) | Triad technicians to the two refrigeration PLCs | permit tcp 10.20.201.72 255.255.255.248 object-group OG-REF-PLC eq 44818 | 63 sessions, until now over the tunnel | outside\_in 29 | Juan Chapman |   |
| O24 | OUT-2026 | Everything else is refused and logged | Nothing may start from the Triad network. The ammonia alarm goes the other way and is not affected | deny ip 192.168.44.0 255.255.255.0 any log | Triad technicians move to the VPN | outside\_in 30 | Juan Chapman |   |
| O25 | OUT-2026 | Everything else is refused and logged | Anything else from Mebane | deny ip 10.21.0.0 255.255.0.0 any log | New, so misses show up on their own | outside\_in 32 | Jeremy Burns |   |
| O26 | OUT-2026 | Everything else is refused and logged | Anything else from staff or vendor VPN | deny ip 10.20.200.0 255.255.254.0 any log | New, so misses show up on their own | outside\_in 33 | Jeremy Burns |   |
| O27 | OUT-2026 | Everything else is refused and logged | Anything else from the internet | deny ip any any log | 4,188,306 refusals | outside\_in 42 | Jeremy Burns |   |
| I01 | INS-2026 | Plant floor | Historian polls all 13 floor PLCs (batch record) | permit tcp host 10.20.20.35 object-group OG-PLC eq 44818 | 13 PLCs, around the clock | inside\_in 4 | Kwame Hunter |   |
| I02 | INS-2026 | Plant floor | MES line counts from the four packaging PLCs | permit tcp host 10.20.20.36 object-group OG-PKG-PLC eq 44818 | 4 PLCs, around the clock | inside\_in 44 | Kwame Hunter |   |
| I03 | INS-2026 | Plant floor | MES prints to the eight label printers | permit tcp host 10.20.20.36 object-group OG-LABEL eq 9100 | 8 printers, around the clock | inside\_in 8 | Kwame Hunter |   |
| I04 | INS-2026 | Plant floor | Controls PCs and jump host: Studio to the floor PLCs | permit tcp object-group OG-ENG-WS object-group OG-PLC eq 44818 | Daily | inside\_in 5 | Kwame Hunter |   |
| I05 | INS-2026 | Plant floor | Controls PCs and jump host: remote desktop to the Windows screens | permit tcp object-group OG-ENG-WS object-group OG-OT-WIN eq 3389 | Daily | inside\_in 6 | Kwame Hunter |   |
| I06 | INS-2026 | Plant floor | Controls PCs and jump host: VNC to HMI-PKG3, the one that is not Windows | permit tcp object-group OG-ENG-WS host 10.20.80.45 eq 5900 | 51 sessions in 90 days | inside\_in 7 | Kwame Hunter |   |
| I07 | INS-2026 | Plant floor | QA server reads the three temperature loggers (two are CCPs) | permit tcp host 10.20.20.37 object-group OG-TEMPLOG eq 502 | Every 15 minutes | inside\_in 9 | Keoni Fowler |   |
| I08 | INS-2026 | Plant floor | QA server pulls the metal detector reject logs, all four lines | permit tcp host 10.20.20.37 object-group OG-METALDET eq www | First working day of each month | inside\_in 26 | Keoni Fowler |   |
| I09 | INS-2026 | Plant floor | Nightly backup of SCADA1 and SCADA2 | permit tcp host 10.20.20.45 object-group OG-SCADA object-group OG-VEEAM-IN | Nightly | inside\_in 10 | Jeremy Burns |   |
| I10 | INS-2026 | Engine room | Historian reads the two refrigeration PLCs | permit tcp host 10.20.20.35 object-group OG-REF-PLC eq 44818 | 2,093 connections | inside\_in 12, 13 | Juan Chapman |   |
| I11 | INS-2026 | Engine room | Maintenance office PCs to the refrigeration operator screen | permit tcp object-group OG-MAINT host 10.20.81.10 eq 3389 | 199 connections | inside\_in 14 | Juan Chapman |   |
| I12 | INS-2026 | Mebane | Historian reads the Mebane refrigeration PLC | permit tcp host 10.20.20.35 host 10.21.81.11 eq 44818 | 1,033 connections | inside\_in 16 | Juan Chapman |   |
| I13 | INS-2026 | Mebane | Greensboro domain controllers to the Mebane one | permit ip object-group OG-DC host 10.21.20.11 | 8,994 connections | inside\_in 17 | Jeremy Burns |   |
| I14 | INS-2026 | Mebane | Jeremy manages the Mebane office PCs and server | permit tcp host 10.20.90.10 object-group OG-MEB-IT object-group OG-ADMIN-TCP | Assumed need, Jeremy to confirm | inside\_in 19 | Jeremy Burns |   |
| I15 | INS-2026 | Mebane | Monthly vulnerability scan of the Mebane office PCs and servers | permit ip host 10.20.20.60 object-group OG-MEB-IT | New: never scanned until now | inside\_in 21 | Jeremy Burns |   |
| I16 | INS-2026 | DMZ | Tuan at his desk to the EDI server | permit tcp host 10.20.10.77 host 172.20.10.15 eq 3389 | 68 connections, one PC | inside\_in 40 | Tuan Goldberg |   |
| I17 | INS-2026 | DMZ | EDI admin page, from ERP2 | permit tcp host 10.20.20.32 host 172.20.10.15 eq 8443 | 62 connections | inside\_in 39 | Tuan Goldberg |   |
| I18 | INS-2026 | DMZ | Jeremy manages the three DMZ servers | permit tcp host 10.20.90.10 object-group OG-DMZ-HOSTS object-group OG-ADMIN-TCP | Assumed need, Jeremy to confirm | inside\_in 19 | Jeremy Burns |   |
| I19 | INS-2026 | DMZ | Monthly vulnerability scan of the three DMZ servers | permit ip host 10.20.20.60 object-group OG-DMZ-HOSTS | New: never scanned until now | inside\_in 21 | Jeremy Burns |   |
| I20 | INS-2026 | DMZ | The management network can ping anything, to fault-find | permit icmp 10.20.90.0 255.255.255.0 any | 6,120 hits on the old rule, none of them in the connection log, so most likely ping | inside\_in 19 | Jeremy Burns |   |
| I21 | INS-2026 | Everything else internal is refused and logged | The scanner never touches the plant floor or engine room (May 12 line 3 stop) | deny ip host 10.20.20.60 10.20.80.0 255.255.254.0 log | Scan of 38 plant addresses, May 12 22:31 to 22:55 | inside\_in 21 | Kwame Hunter |   |
| I22 | INS-2026 | Everything else internal is refused and logged | No other inside machine to the plant, engine room, DMZ, Mebane, guests or Triad | deny ip any object-group OG-INTERNAL log | Takes over from the 2023 audit rule | inside\_in 2 | Jeremy Burns |   |
| I23 | INS-2026 | Out to the internet | Domain controllers: name lookups | permit udp object-group OG-DC any eq domain | 787,517 lookups | inside\_in 22 | Jeremy Burns |   |
| I24 | INS-2026 | Out to the internet | Domain controllers: name lookups, large answers | permit tcp object-group OG-DC any eq domain | Standard companion to the line above | inside\_in 23 | Jeremy Burns |   |
| I25 | INS-2026 | Out to the internet | Domain controllers: time | permit udp object-group OG-DC any eq ntp | 2,262 requests | inside\_in 24 | Jeremy Burns |   |
| I26 | INS-2026 | Out to the internet | Outgoing mail from the mail relay | permit tcp host 10.20.20.40 object-group OG-EOP eq smtp | 4,800 connections | inside\_in 25 | Jeremy Burns |   |
| I27 | INS-2026 | Out to the internet | Positive pay file to the bank | permit tcp host 10.20.20.31 host 192.0.2.66 eq ssh | 33 connections, weekdays about 5:30 pm | inside\_in 34 | Tuan Goldberg |   |
| I28 | INS-2026 | Out to the internet | Office PCs: secure web | permit tcp object-group OG-OFFICE any eq https | 121 PCs, daily | inside\_in 27 | Jeremy Burns |   |
| I29 | INS-2026 | Out to the internet | Office PCs: plain web | permit tcp object-group OG-OFFICE any eq www | 81 PCs, daily | inside\_in 26 | Jeremy Burns |   |
| I30 | INS-2026 | Out to the internet | Office PCs: secure web, newer form (HTTP/3) | permit udp object-group OG-OFFICE any eq 443 | 485,040 connections | inside\_in 44 | Jeremy Burns |   |

… (70 more rows in the original file)

**Sheet: Other settings**

| Other settings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Settings that decide what gets through but are not rules in a list. Two of them made parts of the old list meaningless. |   |   |   |   |   |   |
| No. | Setting | Today | From July 26 | Why | Owner | Date done |
| 1 | Tunnel traffic and the rule list | Traffic from the Mebane, Triad, staff and vendor tunnels skips the rule list (sysopt connection permit-vpn, the factory setting) | It must obey the rule list | Why lines 28 to 33 never had a hit. 68,953 tunnel connections since May 24 were not checked by any rule. | Jeremy Burns |   |
| 2 | Second path to the plant floor (GSO-CORE1, interface Vlan80) | The core switch has its own address on the plant floor network (10.20.80.2) and passes office and server traffic straight to it | Switched off July 26, deleted July 30. All traffic to and from the plant floor goes through the firewall | Why inside\_in line 2 never had a hit and pen test G-04 got through. | Jeremy Burns |   |
| 3 | Connection tracking on the plant floor (PM-1187) | Switched off for all plant floor TCP traffic | Removed: traffic is tracked | Only there because of the second path. A firewall that does not track is not "stateful". | Jeremy Burns |   |
| 4 | Stand-in gateway address 10.20.80.2 | Held by the core switch | Firewall answers for it until September 7, then removed | The three oven PLCs use it and cannot be changed before Kessler re-verifies the burner safeties over Labor Day. | Kwame Hunter |   |
| 5 | SSH to the firewall | From 10.20.90.0/24 and from anywhere on the internet | From 10.20.90.0/24 only | Pen test G-03. | Jeremy Burns |   |
| 6 | Admin web page of the firewall (8443) | From 10.20.90.0/24 and from anywhere on the internet | From 10.20.90.0/24 only | Pen test G-03. | Jeremy Burns |   |
| 7 | Public address 203.0.113.21, camera recorder | Points at GSO-NVR1 on the server network | Removed | Pen test G-02. | Juan Chapman |   |
| 8 | Public address 203.0.113.22, test portal | Points at GSO-PORTALT | Removed | Powered off. Pen test G-08. | Tuan Goldberg |   |
| 9 | Public addresses .15 (EDI), .16 (mail), .20 (portal) | In use | Stay | Live services. | Tuan Goldberg |   |
| 10 | Vendor VPN sign-in (TG-VENDOR) | Password only, held on the firewall | Own password plus a Duo prompt. Each named vendor person sees only their machines | Pen test G-05. | Jeremy Burns |   |
| 11 | Vendor login erpconsult | Active | Deleted | Contract ended March 2026. | Tuan Goldberg |   |
| 12 | Vendor login labelpro | Active, can reach everything | Named person, Duo, MES1 only | Active vendor. | Tuan Goldberg |   |
| 13 | Vendor logins triad1 to triad4 | Do not exist: Triad comes in over its own tunnel | One per technician, Duo, refrigeration screen and two PLCs only | Replaces access over the tunnel, which had no second factor. | Juan Chapman |   |
| 14 | Staff VPN sign-in (TG-STAFF) | Duo | Duo, set to refuse people if Duo cannot be reached. To be tested before July 30 | The log shows no connection from the Duo server to Duo since May 24. It has to be proved to work. | Jeremy Burns |   |
| 15 | Triad tunnel | Both directions | Outgoing ammonia alarm only | Life safety. Encryption settings not touched. | Juan Chapman |   |
| 16 | Mebane tunnel | Both directions, everything | Both directions, named uses only | Encryption settings not touched. | Jeremy Burns |   |
| 17 | Thin client addresses (DHCP) | Passed on by the core switch | Passed on by the firewall | The switch no longer has an address there. | Jeremy Burns |   |
| 18 | VPN route to the EDI server (NAT rule, HOST-EDI1) | Missing | Added | Lets Tuan reach the EDI server over the VPN. | Tuan Goldberg |   |

**Sheet: Traffic check**

| Traffic check |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All traffic in both exports was run through the new rules: 1,940 records that cross the firewall (core switch April 9 to July 8, firewall May 24 to July 8). 1,630 are allowed. The other 310 are the sixteen cases below, and all are meant to stop. Ping and guest wifi are only partly in the exports, … |   |   |   |   |   |   |
| No. | Who | To what | Connections seen | Allowed from July 26? | What happens instead | Owner |
| 1 | Triad technicians (192.168.44.50 to .53), over the tunnel | Refrigeration screen and two PLCs | 171 in 45 days | Over the VPN | Same machines, by named VPN login with Duo. | Juan Chapman |
| 2 | Triad technician (.51) | File server, drawings share | 3 in 90 days | No | Juan sends drawings when asked. | Juan Chapman |
| 3 | Triad address not on their list (.118) | File server | 3 in 90 days | No | No known need. Query open with Triad. | Juan Chapman |
| 4 | Triad technician (.52) | SCADA1, remote desktop | 3 in 45 days | No | No known need. Query open with Triad. | Kwame Hunter |
| 5 | Six QA office PCs | SCADA1 web screens | 3,422 in 90 days | No | Read-only trends on the historian web viewer. Temporary rule ready if it is not good enough. | Keoni Fowler |
| 6 | Two planners | SCADA1, remote desktop | 233 in 90 days | No | Jump host with Duo, then SCADA1. Temporary rule ready. | Kwame Hunter |
| 7 | One office PC (10.20.11.83) | Line 2 PLC web page | 3 in 90 days | No | No known need. Kwame to ask. | Kwame Hunter |
| 8 | Pen tester, May 19 | Plant floor | 45 in one day | No | This is the hole being closed. | Kwame Hunter |
| 9 | Controls person at home (VPN .22) | SCADA1 and PLC-MIX1 directly | 18 in 45 days | No | Through the jump host, which Kwame says is the normal way. | Kwame Hunter |
| 10 | Old vendor addresses (10.20.201.10, .11) | MES1 and ERP1 | 4 in 90 days | Labelpro only | Labelpro gets a new VPN address that may reach MES1. The ERP consultant login is gone. | Tuan Goldberg |
| 11 | Unlisted box, 10.20.80.77 | VPN to 198.51.100.212 | 59 in 45 days | No | To be found and unplugged. Mixer support by named VPN login if Kwame wants it. | Kwame Hunter |
| 12 | Vulnerability scanner | 38 plant floor addresses | 228 checks, May 12 | No | Never again by this route. Plant floor is covered by other checks. | Jeremy Burns |
| 13 | 19 office PCs | Outside mailboxes (IMAP) | 11,261 in 45 days | No | Unless approved as a business need. Rule ready. | Jeremy Burns |
| 14 | Internet, 1,873 addresses plus 198.51.100.150 | EDI server remote desktop | 17,394 in 45 days | No | Tuan uses the staff VPN. | Tuan Goldberg |
| 15 | Internet | EDI server remote management and admin page | 593 in 45 days | No | Admin page stays reachable from ERP2. | Tuan Goldberg |
| 16 | Internet, 655 addresses | Camera recorder | 1,934 in 45 days | No | Cameras are viewed in the building. | Juan Chapman |

**Sheet: Pen test findings**

| Pen test findings |   |   |   |   |   |
|---|---|---|---|---|---|
| Gatewood report GSA-26-0517, June 5, 2026. |   |   |   |   |   |
| Ref | Rating | Finding | What is done | When | Owner |
| G-01 | High | Remote desktop on the EDI server open to the internet | Closed. The wide rule on outside\_in line 9 was letting it in as well as the named rule, so both go. | July 26 or before | Tuan Goldberg |
| G-02 | High | Camera recorder open to the internet | Public address removed. Firmware and the default viewer account on the recorder still need fixing. | July 26 or before | Juan Chapman |
| G-03 | High | Firewall management reachable from the internet | Closed at the management setting. | July 26 or before | Jeremy Burns |
| G-04 | High | Plant floor reachable from the office network | The report suggested adding a rule. The rule was already there (2023). Traffic never reached it because of the second path through the core switch. That path is closed. | July 26 | Jeremy Burns |
| G-05 | Medium | Vendor VPN logins have no second factor | Duo for every vendor person. | By July 22 | Jeremy Burns |
| G-06 | Medium | EDI administration ports open to the internet | Closed. Same cause as G-01. | July 26 or before | Tuan Goldberg |
| G-07 | Low | TLS 1.0 and 1.1 accepted on FTPS | Not a firewall setting. Tuan to ask the four grocery accounts, then switch off on the server. | By September 30 (proposed) | Tuan Goldberg |
| G-08 | Low | Leftover rules and translations | Removed: webmail, old ERP, test portal. | July 30 | Jeremy Burns |
| Section 5 | No finding | Triad tunnel "limited by rule" | The rule exists but tunnel traffic skipped it. From July 26 it applies. | July 26 | Juan Chapman |
| Section 5 | No finding | Inside interface ends in a general permit | Replaced by named services and a final refusal. | July 26 | Jeremy Burns |
| Section 5 | Not tested | Log retention | To be checked: 12 months of scan results and firewall logs. | By July 30 | Jeremy Burns |

## Memo\_firewall\_and\_insurance\_form.docx

[Open the file](output/Memo_firewall_and_insurance_form.docx) · Word document, 44 KB

#### Greensboro firewall: what changes, and what can be signed on July 31

**To:** Nicole Lewis, Chief Financial Officer; Nancy Whitfield, IT Director **Date:** July 17, 2026

**If the form were signed today, the honest answer to all five statements would be No.** The work on Sunday July 26 can turn statements 1, 3 and 5 into a Yes, if the checks below are done and you have seen the results. Statement 2 also needs an answer from Old Salem. Statement 4 stays No, and the letter for it is attached. **Please send that letter by Thursday July 23.** Martha Edwards takes up to five business days, and a No without a proposal cuts ransomware cover to \$500,000.

##### What we found

- **There is a way round the firewall.** The main network switch connects the office straight to the plant floor. A 2023 rule says "no office access to plant floor", but it has never stopped anything, because the traffic never reaches it.

- **The connection from Triad, our ammonia contractor, is not limited as we thought.** Traffic from Triad skips our rules. A Triad technician's PC opened the plant's main control screen three times in June. Another computer there, not one of the four Triad listed, took 2.8 GB from our file server in three sessions between May 2 and June 14. We do not know who that was or what was taken.

- **An unlisted box on the plant floor** holds its own private connection to the internet. It is probably the mixer company, Halvorsen. Nobody has confirmed that.

- **The ordering (EDI) server's remote sign-in page is open to the world.** It had over 17,000 connections from some 1,900 addresses in 45 days. The pen test saw constant password guessing. Separately, a vendor login opened the ERP server on April 14, although the ERP consultant's contract ended in March. That login is being deleted.

- **The second sign-in step (Duo) on the staff VPN may not be working.** Our records show no contact between our Duo server and Duo. One five-minute test will settle it.

- **Our own vulnerability scanner almost certainly stopped packaging line 3 on May 12.** It reached that controller at 10:39 pm and the line's metal detector at 10:50, the times Kwame reported. This is why statement 4 cannot be a Yes.

##### What changes on July 26

The way round is closed. 102 new rules replace 110. Each has a named owner and a reason, and anything not listed is refused. We ran them against three months of recorded traffic, and apart from the changes below, everything people told us they need is let through. That is a test on paper. The real one is that morning. The three oven controllers are not touched, because any change means re-verifying the burner safeties. They move over Labor Day. No new equipment is needed. If it goes wrong, Jeremy can put everything back in about 15 minutes, and he decides by 7:10 am. These people will notice:

- **QA office (6 PCs):** temperature trends move to a read-only page on another server. Keoni tries it first.

- **Two planners:** they reach the schedule board through the controls team's shared computer, with a Duo prompt.

- **Triad and Labelpro:** each person gets their own login with a Duo prompt, and sees only the machines they look after. **The ammonia alarm to Triad carries on as now.** Both its paths are tested that morning.

- **Tuan** uses the VPN from home. **Juan** loses the camera app. **19 office PCs** lose outside mailboxes, unless Nancy says otherwise.

##### The five statements

| **Statement**                                                          | **Today** | **July 31**    | **What Nicole can say, and what she needs in her hand first**                                                                                                                                                                                                                                                                                                                        |
|------------------------------------------------------------------------|-----------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1.** Second sign-in step for everyone coming in from outside         | **No**    | **Yes, if**    | All four shown: a refused Duo prompt keeps the person out; Labelpro and four Triad technicians are on Duo; the unlisted box is unplugged; Mebane has no other way in. If one is missing: No, with paragraph B1.                                                                                                                                                                      |
| **2.** Plant and building systems walled off from the business network | **No**    | **No, unless** | The Greensboro plant floor and engine room will meet it. Two parts are open. "Building systems" may include our camera recorder, which sits with the office servers, and the door badges, which are on no equipment list. Mebane's refrigeration has not been checked. Yes only if Martha Edwards agrees in writing on the first and Mebane passes. Otherwise No, with paragraph B2. |
| **3.** No remote sign-in or admin page open to the internet            | **No**    | **Yes, if**    | The July 26 check from outside finds nothing open that should not be, here and at Mebane.                                                                                                                                                                                                                                                                                            |
| **4.** Monthly scan, with login, of everything                         | **No**    | **No**         | Scanning the plant controllers can stop them. Send the letter (Attachment A).                                                                                                                                                                                                                                                                                                        |
| **5.** Every rule reviewed, owned, and unneeded ones removed           | **No**    | **Yes, if**    | The old rules are deleted on July 30, each owner has initialed the rule review, and Mebane's firewall has had the same review. If Mebane has not: No, with paragraph B3.                                                                                                                                                                                                             |

The form speaks for the whole company as of the day it is signed. Nobody has looked at Mebane's own firewall: the pen test left it out, and we have no copy of its settings. If July 26 is backed out, 1, 2 and 5 are No.

##### Risk that is left

- **The ordering server stays open to any address for orders**, because the grocers move without telling us. It also still accepts older encryption. Tuan to ask the grocers and switch that off by September 30.

- **An infected office PC can still reach the servers.** The July 26 work protects the plant, not the office from itself.

- **The refrigeration screen** has one Windows login shared by all of Triad, and shows no sign of updates or virus protection.

- **The ovens rely on a stand-in address on the firewall** until Labor Day. Jeremy tries the method beforehand.

- **The ammonia alarm's backup path has not been used once in our records.** Until July 26 we cannot say it works.

##### What we need you to decide

|     | **Decision**                                                                                                                         | **Recommended**                                                                                                                                                                                                         | **Who, by when**              |
|-----|--------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| 1   | Close the openings to the internet now, or wait for July 26?                                                                         | Now. It is a short job that can be undone.                                                                                                                                                                              | Nancy, Mon July 20            |
| 2   | The 2.8 GB, the April 14 login and the open sign-in page: treat as a possible break-in?                                              | Yes, until explained. Save the records now. If Triad cannot explain it by July 22, or a stranger signed in to the ordering server, bring in outside help. Ask the broker whether Old Salem must be told before renewal. | Nancy and Nicole, Mon July 20 |
| 3   | Give Jeremy a day to check and review Mebane's firewall?                                                                             | Yes. Three answers depend on it, and part of a fourth.                                                                                                                                                                  | Nancy, Mon July 20            |
| 4   | Halvorsen's box: keep or remove?                                                                                                     | Remove. Give them a named login with Duo if mixers need support.                                                                                                                                                        | Nancy with Kwame, Fri July 24 |
| 5   | Outside mailboxes on 19 office PCs: allow?                                                                                           | No, unless someone shows a business need. They bypass our mail filter.                                                                                                                                                  | Nancy, Fri July 24            |
| 6   | Tuan says the nightly order archive now goes to SharePoint. Our records show it still going to the file server every night. Stop it? | Not until he shows the SharePoint copy is complete. Then the rule goes.                                                                                                                                                 | Tuan to Nancy, Wed July 29    |
| 7   | If the QA page or Triad logins are not ready?                                                                                        | Go ahead. QA keeps the old screens until August 31. Triad sends a technician if needed.                                                                                                                                 | Nancy, Fri July 24            |

##### Checks from now on

| **Check**                      | **On what**                                                                                                                                                                                                                        | **How often**                                   | **Who**             |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|---------------------|
| Vulnerability scan, with login | Servers, office, controls and maintenance PCs, the three internet-facing servers, Mebane office PCs and server. Network gear, printers and phones without login. **Never the plant floor or engine room.** Keep results 12 months. | Monthly, second Tuesday, 10 pm. Next: August 11 | Jeremy              |
| Plant check, without scanning  | Plant and engine room: anything connected that is not on the list; controller versions against the maker's security notices; updates and virus protection on the Windows screens                                                   | Monthly                                         | Kwame, Juan, Jeremy |
| Outside check                  | Our 32 internet addresses and Mebane's: only the VPN, ordering and portal answer                                                                                                                                                   | Monthly, and after every change                 | Jeremy              |
| Wall check                     | From an office PC, six tries at plant machines. All must fail                                                                                                                                                                      | Monthly, and after every change                 | Jeremy              |
| Settings check                 | Firewall and main switch against the copy approved July 30                                                                                                                                                                         | Monthly                                         | Jeremy, Nancy signs |
| Refused traffic                | Firewall log: who was turned away, and why                                                                                                                                                                                         | Weekly, 15 minutes                              | Jeremy              |
| Ammonia alarm and logins       | Test alarm on both paths. Who still needs a VPN login; nobody excused from Duo                                                                                                                                                     | Every three months                              | Juan; Nancy         |
| Full rule review and pen test  | Every rule with its owner. Pen test to include Mebane, the main switch and Triad's link                                                                                                                                            | Yearly, by June                                 | Nancy               |

##### What Nicole should be handed on July 30

The form asks for "reasonable inquiry". Please do not sign on the strength of this memo. It describes a plan. Sign on these, and keep them with a copy of the form:

- Jeremy's note that July 26 was completed and saved, not backed out, and that the old rules were deleted on July 30.

- The outside check and the wall check, both from after July 26 (statements 2 and 3).

- The result of the Duo test, the list of vendor logins, and a photo of the unplugged box (statement 1).

- Jeremy's written answers on Mebane (statements 1, 2, 3 and 5).

- The rule review with every owner's initials and the dates filled in. This is the copy Old Salem gets (statement 5).

- Martha Edwards's reply, if it has come (statements 2 and 4).

#### Attachment A. Letter for statement 4

*For Nicole to check, put on letterhead and send by Thursday July 23. Items in \[brackets\] are for you to confirm.*

July \_\_, 2026

Martha Edwards, Senior Underwriter, Cyber  
Old Salem Specialty Casualty Company  
medwards@oldsalemspecialty.com

**Re: Policy OSC-CY-0048812, Form OSC-CY-210, statement 4. Proposed compensating control, and two questions**

Dear Ms. Edwards,

We expect to mark statement 4 "No" when we sign the attestation. We ask you to accept the control below in its place for the coming policy period.

**What is not met.** Not every networked asset gets an authenticated vulnerability scan each month. At present our monthly scan covers 22 machines in Greensboro: 15 servers and 7 controls and maintenance PCs. From August 11, 2026 it will also cover our office PCs, our internet-facing servers and the office PCs and server at our Mebane site. It will not cover the 60 devices on our inventory for the Greensboro plant floor and engine room, or the refrigeration controller at Mebane. Network equipment, printers, phones and handheld scanners will be scanned without a login, because they do not support one.

**Why.** Industrial controllers can stop when they are scanned. On May 12, 2026 our own scan crossed the plant floor. A packaging line controller faulted at the time the scan reached it, and the shift lost two hours. The same networks hold oven controllers tied to burner safeties, and ammonia detection.

**What we will do instead.**

- From July 26, 2026, a firewall will separate the plant floor and engine room from the rest of our network. It refuses everything except named connections, each with an owner. The scanner itself is refused.

- Outside support reaches those networks only through our VPN, with multi-factor authentication for each person.

- Each month we will compare the devices present with our inventory, and controller software versions with the manufacturers' security notices, without scanning.

- Each month we will check updates and endpoint protection on the nine Windows machines on the plant floor. The engine room operator screen will be added by \[September 30, 2026\].

- Each week we will review the connections the firewall refused.

- By \[November 30, 2026\] we will try an authenticated scan on our standby SCADA server during a Sunday shutdown. If it is safe, we will extend it to the other Windows machines on the plant floor. The controllers will stay out of scope.

**Who owns it.** Jeremy Burns for the scans and monthly checks, Kwame Hunter for the plant floor and Juan Chapman for the engine room, reporting to Nancy Whitfield, IT Director. Results will be kept for at least twelve months.

**Until when.** The end of the policy period, July 31, 2027. We will write to you with the result of the trial by \[December 15, 2026\].

We also have two questions, so that we answer the form correctly:

1\. Statement 1 covers "every person who connects to the insured's network". We read this as people who sign in to our internal network. We do not read it as customers using our order portal or grocery accounts sending us orders. Do you agree?

2\. Statement 2 includes "building systems". Our camera recorder is on the same network as our office servers, and our door badge system has not yet been placed on our inventory. Do you count cameras and door badges as building systems for this statement? If so, we will answer "No" and send you a proposal.

We would be grateful for your answer by July 30, as the form is due on July 31.

Sincerely,

Nicole Lewis  
Chief Financial Officer, Reedy Fork Baking Company

#### Attachment B. Spare paragraphs for statements 1, 2 and 5

*Use a paragraph only if that statement still has to be "No" on July 31. Delete the parts that have been fixed. There is none for statement 3: if something is found open, close it and check again before signing.*

##### B1. Statement 1, second sign-in step

**What is not met.** \[Choose: one or more outside technicians still connect without multi-factor authentication / our staff VPN did not refuse a sign-in when the second factor was denied / remote access at our Mebane site has not been confirmed.\]

**Why.** \[Enrollment was not finished by July 31 / the fault was found in testing on July \_\_.\]

**What is done instead.** \[That access is switched off until it is fixed. The person comes to site.\] Access is limited to named machines and every connection is logged.


… (the rest is in the original file)
