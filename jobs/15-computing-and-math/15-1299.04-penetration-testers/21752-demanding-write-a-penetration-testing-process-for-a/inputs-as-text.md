# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## assessor\_letter\_2026-05-06.pdf

[Open the file](inputs/assessor_letter_2026-05-06.pdf) · PDF, 3 KB

```
CRA-26-0417 Assessment planning letter
Page 1
Calvert Row Assessors
Payment security assessment · Washington, DC
May 6, 2026
Engagement CRA-26-0417
Ngozi Mills, Managing Partner
Swampoodle Market Networks LLC
Washington, DC
Re: 2026 PCI DSS v4.0.1 assessment, planning and evidence dates
Dear Ngozi,
Thank you for the call last week. As in 2025, Swampoodle will be assessed as a service provider,
because you run the network that carries card payments for your market vendors. The assessment
covers the NoMa office and every location where vendors were taking cards on or before May 1, 2026.
I would like to see your penetration testing methodology before any testing starts. What you sent in
2025 (the two-page 2024 procedure) recorded who did the work but not how the work is defined, and I
noted then that I would not accept it again. Requirement 11.4 says what a methodology has to contain,
and I will read yours against it.
Dates
Date
Item
Friday, May 15
Methodology and test plan to me. I will reply by close of business Monday,
May 18. Please do not begin test activity before Tuesday, May 19.
Thursday, June 18
First-pass testing complete. The last permitted overnight is the one that starts
on this date. This is also the anniversary of your 2025 internal and external
tests.
Tuesday, June 23
First-pass results to me.
Tuesday, June 30
Evidence portal closes, including evidence that findings were corrected and
retested.
Monday, July 13
On-site fieldwork begins.
Internal testers are fine. I will ask for evidence that they are qualified and that they are organizationally
independent of what they test. With a team your size, I will look at that system by system, not by job
title.
I do not need to see test results for anything outside the assessment scope, but I will ask how you
decided what is outside it.
Regards,
Wayne Fernandez
Qualified Security Assessor, Calvert Row Assessors
```

## catering\_phone\_orders\_vendor\_guide.docx

[Open the file](inputs/catering_phone_orders_vendor_guide.docx) · Word document, 36 KB

#### Taking catering orders by phone

For vendors on the Kingman and Depot catering lines. Version 2, January 2026. Questions to Lawrence at the office, ext. 1005.

##### Before you start

Press \*71 on your counter phone to join the line and \*72 to leave it. Calls ring every vendor who has joined. Please leave the line when you close your stall.

##### Taking the order

1.  Give the market name and your stall name.

2.  Take the pickup date, the number of people and any allergies. Read the order back.

3.  For orders over \$75, take payment on the call. Ask for the card number, the expiry date and the three-digit code on the back, and key them into your reader as a manual sale.

4.  Do not write the card number down.

5.  Give the customer the approval number from the reader.

##### If there is a dispute

Catering calls are recorded and kept for 90 days. If a customer says they ordered something else, send Lawrence the date and time and he will find the recording for you.

Barracks Street and Shaw vendors are not on a catering line. Their customers order online.

## change\_log\_and\_staff\_calendar.xlsx

[Open the file](inputs/change_log_and_staff_calendar.xlsx) · Excel workbook, 7 KB

**Sheet: Change log**

| Ref | Date | Location | Change | Done by | Status |
|---|---|---|---|---|---|
| CHG-0219 | 2025-08-19 | All | Wi-Fi controller upgrade and intrusion settings | D Munoz | Done |
| CHG-0224 | 2025-11-06 | NoMa office | PBX moved to new server. Dial plan rebuilt | H Burton | Done |
| CHG-0228 | 2025-12-18 | Kingman, Brookland | Catering lines switched on, with recording | L Rogers | Done |
| CHG-0231 | 2026-01-14 | Brookland Depot | New transport VLAN for parking operator | D Vega | Done |
| CHG-0233 | 2026-01-27 | Kingman Hall | Replace failed switch, stall row C, like for like | D Munoz | Done |
| CHG-0236 | 2026-02-10 | Shaw Arcade | New site build: firewall, switches, VLANs and policies. Covering for Douglas (leave) | K Watson | Done |
| CHG-0237 | 2026-02-17 | Shaw Arcade | Go-live. First vendors taking cards | D Vega | Done |
| CHG-0241 | 2026-03-24 | NoMa office | PBX patching and certificate renewal | H Burton | Done |
| CHG-0244 | 2026-04-21 | Barracks Street Market | Two guest APs relocated | D Munoz | Done |
| CHG-0246 | 2026-04-28 | NoMa office | PBX admin duties handed from Hassan to Lawrence. Hassan stays as backup admin | L Rogers | Done |
| CHG-0249 | 2026-06-16 | Brookland Depot | Replace firewall BRK-FW1 (end of support June 30). Overnight starting this date. Hardware due from distributor June 12 | D Vega | Approved |
| CHG-0252 | 2026-07-21 | Kingman Hall | Add four APs, mezzanine | D Munoz | Planned |

**Sheet: Staff availability**

| Person | Role | Normal days | Away | Notes |
|---|---|---|---|---|
| Ngozi Mills | Managing partner | Mon-Fri |   |   |
| Jeremy Kowalski | Operations | Mon-Fri | June 29-July 3 |   |
| Douglas Vega | Network engineer | Mon-Fri |   | Runs firewalls and switches |
| Lawrence Rogers | Voice and support | Mon-Fri | May 18-20 | PBX admin since April 28 |
| Darnell Munoz | Field tech | Mon-Fri |   | Installs and runs Wi-Fi |
| Kwame Watson | Security tester | Mon-Fri |   | Overnights may start Mon to Fri |
| Hassan Burton | Security tester, part time | Tue, Wed, Thu only | June 8-12 | Overnights may start Tue, Wed or Thu only. Backup PBX admin |

## firewall\_export\_2026-05-08.txt

[Open the file](inputs/firewall_export_2026-05-08.txt) · text, 8 KB

```
# Firewall configuration export, all locations
# Pulled by D. Vega 2026-05-08 16:40. Secrets and public addresses removed.

!==================================================================
hostname KIN-FW1
! site: Kingman Hall
! model: EdgeGate 120
! firmware 9.4.6
!
interface vlan110
  zone POS
  ip address 10.41.10.1/24
  no shutdown
!
interface vlan120
  zone VENDOR
  ip address 10.41.20.1/24
  no shutdown
!
interface vlan130
  zone GUEST
  ip address 10.41.30.1/24
  no shutdown
!
interface vlan140
  zone VOICE
  ip address 10.41.40.1/24
  no shutdown
!
interface vlan150
  zone BLDG
  ip address 10.41.50.1/24
  no shutdown
!
interface vlan160
  zone MGMT
  ip address 10.41.60.1/24
  no shutdown
!
interface wan0
  zone WAN
  ip address dhcp
!
interface tun0
  zone VPN
  description site tunnel
!
policy 10 from POS to VPN dst host:PAYGW-VIP svc tcp/8443 action permit  ! card traffic to NoMa gateway
policy 20 from VENDOR to WAN dst any svc tcp/80,tcp/443,udp/443 action permit
policy 30 from GUEST to WAN dst any svc any action permit
policy 40 from BLDG to WAN dst grp:BLDG-CLOUD svc tcp/443 action permit
policy 50 from VOICE to VPN dst host:PBX-01 svc udp/5060,tcp/5061,udp/10000-20000 action permit  ! phones to PBX
policy 60 from VPN to MGMT dst any svc tcp/22,tcp/443,udp/161 action permit  ! from NoMa jump host
policy 70 from VENDOR to POS dst any svc any action deny log
policy 80 from GUEST to POS dst any svc any action deny log
policy 90 from VOICE to POS dst any svc any action deny log
policy 100 from BLDG to POS dst any svc any action deny log
policy 110 from any to any dst any svc any action deny log  ! default
!
logging host 10.45.60.20
ntp server 10.45.60.5
end

!==================================================================
hostname BAR-FW1
! site: Barracks Street Market
! model: EdgeGate 120
! firmware 9.4.6
!
interface vlan210
  zone POS
  ip address 10.42.10.1/24
  no shutdown
!
interface vlan220
  zone VENDOR
  ip address 10.42.20.1/24
  no shutdown
!
interface vlan230
  zone GUEST
  ip address 10.42.30.1/24
  no shutdown
!
interface vlan240
  zone VOICE
  ip address 10.42.40.1/24
  no shutdown
!
interface vlan250
  zone BLDG
  ip address 10.42.50.1/24
  no shutdown
!
interface vlan260
  zone MGMT
  ip address 10.42.60.1/24
  no shutdown
!
interface wan0
  zone WAN
  ip address dhcp
!
interface tun0
  zone VPN
  description site tunnel
!
policy 10 from POS to VPN dst host:PAYGW-VIP svc tcp/8443 action permit  ! card traffic to NoMa gateway
policy 20 from VENDOR to WAN dst any svc tcp/80,tcp/443,udp/443 action permit
policy 30 from GUEST to WAN dst any svc any action permit
policy 40 from BLDG to WAN dst grp:BLDG-CLOUD svc tcp/443 action permit
policy 50 from VOICE to WAN dst grp:HOSTED-VOICE svc tcp/5061,udp/16384-32767 action permit  ! carrier-hosted phones
policy 60 from VPN to MGMT dst any svc tcp/22,tcp/443,udp/161 action permit  ! from NoMa jump host
policy 70 from VENDOR to POS dst any svc any action deny log
policy 80 from GUEST to POS dst any svc any action deny log
policy 90 from VOICE to POS dst any svc any action deny log
policy 100 from BLDG to POS dst any svc any action deny log
policy 110 from any to any dst any svc any action deny log  ! default
!
logging host 10.45.60.20
ntp server 10.45.60.5
end

!==================================================================
hostname BRK-FW1
! site: Brookland Depot
! model: EdgeGate 80 (end of support 2026-06-30)
! firmware 9.4.2
!
interface vlan310
  zone POS
  ip address 10.43.10.1/24
  no shutdown
!
interface vlan320
  zone VENDOR
  ip address 10.43.20.1/24
  no shutdown
!
interface vlan330
  zone GUEST
  ip address 10.43.30.1/24
  no shutdown
!
interface vlan340
  zone VOICE
  ip address 10.43.40.1/24
  no shutdown
!
interface vlan350
  zone BLDG
  ip address 10.43.50.1/24
  no shutdown
!
interface vlan360
  zone MGMT
  ip address 10.43.60.1/24
  no shutdown
!
interface vlan170
  zone PARKING-XPORT
  ip address 10.43.70.1/24
  description parking operator pay stations, demarc port LCR-07, CHG-0231
  no shutdown
!
interface wan0
  zone WAN
  ip address dhcp
!
interface tun0
  zone VPN
  description site tunnel
!
policy 10 from POS to VPN dst host:PAYGW-VIP svc tcp/8443 action permit  ! card traffic to NoMa gateway
policy 20 from VENDOR to WAN dst any svc tcp/80,tcp/443,udp/443 action permit
policy 30 from GUEST to WAN dst any svc any action permit
policy 40 from BLDG to WAN dst grp:BLDG-CLOUD svc tcp/443 action permit
policy 50 from VOICE to VPN dst host:PBX-01 svc udp/5060,tcp/5061,udp/10000-20000 action permit  ! phones to PBX
policy 60 from PARKING-XPORT to WAN dst grp:PARK-PROC svc tcp/443 action permit  ! CHG-0231
policy 70 from VPN to MGMT dst any svc tcp/22,tcp/443,udp/161 action permit  ! from NoMa jump host
policy 80 from VENDOR to POS dst any svc any action deny log
policy 90 from GUEST to POS dst any svc any action deny log
policy 100 from VOICE to POS dst any svc any action deny log
policy 110 from BLDG to POS dst any svc any action deny log
policy 120 from PARKING-XPORT to POS dst any svc any action deny log
policy 130 from any to any dst any svc any action deny log  ! default
!
logging host 10.45.60.20
ntp server 10.45.60.5
end

!==================================================================
hostname SHA-FW1
! site: Shaw Arcade
! model: EdgeGate 120
! firmware 9.4.6
!
interface vlan410
  zone POS
  ip address 10.44.10.1/24
  no shutdown
!
interface vlan420
  zone VENDOR
  ip address 10.44.20.1/24
  no shutdown
!
interface vlan440
  zone VOICE
  ip address 10.44.40.1/24
  no shutdown
!
interface vlan460
  zone MGMT
  ip address 10.44.60.1/24
  no shutdown
!
interface vlan930
  zone LL-GUEST
  ip address 10.44.30.1/24
  no shutdown
!
interface vlan950
  zone LL-BLDG
  ip address 10.44.50.1/24
  no shutdown
!
interface wan0
  zone WAN
  ip address dhcp
!
interface tun0
  zone VPN
  description site tunnel
!
policy 10 from POS to VPN dst host:PAYGW-VIP svc tcp/8443 action permit  ! card traffic to NoMa gateway
policy 20 from VENDOR to WAN dst any svc tcp/80,tcp/443,udp/443 action permit
policy 30 from VOICE to WAN dst grp:HOSTED-VOICE svc tcp/5061,udp/16384-32767 action permit  ! carrier-hosted phones
policy 40 from LL-GUEST to WAN dst any svc any action permit  ! licence SMN-L-019 transit
policy 50 from LL-BLDG to WAN dst any svc tcp/443 action permit  ! licence SMN-L-019 transit
policy 60 from VPN to MGMT dst any svc tcp/22,tcp/443,udp/161 action permit  ! from NoMa jump host
policy 70 from VENDOR to POS dst any svc any action deny log
policy 80 from VOICE to POS dst any svc any action deny log
policy 90 from LL-GUEST to POS dst any svc any action deny log
policy 100 from LL-BLDG to POS dst any svc any action deny log
policy 110 from any to any dst any svc any action deny log  ! default
!
logging host 10.45.60.20
ntp server 10.45.60.5
end

!==================================================================
hostname HQ-FW1
! site: NoMa office
! model: EdgeGate 240
! firmware 9.4.6
!
interface vlan10
  zone PAYGW
  ip address 10.45.10.1/24
  no shutdown
!
interface vlan20
  zone PBX
  ip address 10.45.20.1/24
  no shutdown
!
interface vlan30
  zone OFFICE
  ip address 10.45.30.1/24
  no shutdown
!
interface vlan40
  zone LAB
  ip address 10.45.40.1/24
  no shutdown
!
interface vlan60
  zone MGMT
  ip address 10.45.60.1/24
  no shutdown
!
interface wan0
  zone WAN
  ip address [removed]
!
interface tun0
  zone VPN
  description site tunnel
!
policy 10 from VPN to PAYGW dst host:PAYGW-VIP svc tcp/8443 action permit  ! card traffic from markets
policy 20 from PAYGW to WAN dst grp:PROCESSOR svc tcp/443 action permit
policy 30 from VPN to PBX dst host:PBX-01 svc udp/5060,tcp/5061,udp/10000-20000 action permit  ! phones at KIN and BRK
policy 40 from PBX to WAN dst grp:CARRIER-SBC svc tcp/5061,udp/10000-20000 action permit  ! SMN-TG1
policy 50 from OFFICE to WAN dst any svc any action permit
policy 60 from LAB to WAN dst any svc tcp/80,tcp/443 action permit
policy 70 from MGMT to VPN dst any svc tcp/22,tcp/443,udp/161 action permit  ! jump host
policy 80 from OFFICE to PAYGW dst any svc any action deny log
policy 90 from LAB to PAYGW dst any svc any action deny log
policy 100 from OFFICE to PBX dst any svc any action deny log
policy 110 from LAB to PBX dst any svc any action deny log
policy 120 from PBX to PAYGW dst any svc any action deny log
policy 130 from any to any dst any svc any action deny log  ! default
!
logging host 10.45.60.20
ntp server 10.45.60.5
end
```

## last\_cycle\_results\_2025.xlsx

[Open the file](inputs/last_cycle_results_2025.xlsx) · Excel workbook, 7 KB

**Sheet: Segmentation Dec 2025**

| Ref | Date | Location | From segment | To segment | Method | Result | Tester |
|---|---|---|---|---|---|---|---|
| SEG-25B-01 | 2025-12-02 | Kingman Hall | Vendor data | POS | Full TCP and common UDP ports | Blocked | K Watson |
| SEG-25B-02 | 2025-12-02 | Kingman Hall | Guest Wi-Fi | POS | Full TCP and common UDP ports | Blocked | H Burton |
| SEG-25B-03 | 2025-12-02 | Kingman Hall | Voice | POS | Full TCP and common UDP ports | Blocked | K Watson |
| SEG-25B-04 | 2025-12-02 | Kingman Hall | Building systems | POS | Full TCP and common UDP ports | Blocked | H Burton |
| SEG-25B-05 | 2025-12-03 | Barracks Street Market | Vendor data | POS | Full TCP and common UDP ports | Blocked | K Watson |
| SEG-25B-06 | 2025-12-03 | Barracks Street Market | Guest Wi-Fi | POS | Full TCP and common UDP ports | Blocked | H Burton |
| SEG-25B-07 | 2025-12-03 | Barracks Street Market | Voice | POS | Full TCP and common UDP ports | Blocked | K Watson |
| SEG-25B-08 | 2025-12-03 | Barracks Street Market | Building systems | POS | Full TCP and common UDP ports | Blocked | H Burton |
| SEG-25B-09 | 2025-12-09 | Brookland Depot | Vendor data | POS | Full TCP and common UDP ports | Blocked | K Watson |
| SEG-25B-10 | 2025-12-09 | Brookland Depot | Guest Wi-Fi | POS | Full TCP and common UDP ports | Blocked | H Burton |
| SEG-25B-11 | 2025-12-09 | Brookland Depot | Voice | POS | Full TCP and common UDP ports | Blocked | K Watson |
| SEG-25B-12 | 2025-12-09 | Brookland Depot | Building systems | POS | Full TCP and common UDP ports | Blocked | H Burton |
| SEG-25B-13 | 2025-12-10 | NoMa office | Office LAN | Payment gateway | Full TCP and common UDP ports | Blocked | K Watson |
| SEG-25B-14 | 2025-12-10 | NoMa office | Lab | Payment gateway | Full TCP and common UDP ports | Blocked | H Burton |
| SEG-25B-15 | 2025-12-10 | NoMa office | PBX and recording | Payment gateway | Full TCP and common UDP ports | Blocked | K Watson |

**Sheet: Annual tests 2025**

| Test | Location | Completed | Open items | Closed |
|---|---|---|---|---|
| Internal | Kingman Hall | 2025-06-16 | 1 | 2025-07-02 |
| Internal | Barracks Street Market | 2025-06-17 | 0 |   |
| Internal | Brookland Depot | 2025-06-17 | 2 | 2025-07-08 |
| Internal | NoMa office | 2025-06-18 | 1 | 2025-07-02 |
| External | All four locations then open | 2025-06-18 | 0 |   |
| Wi-Fi active | Kingman, Barracks, Brookland | 2025-06-18 | 1 | 2025-07-02 |
| Phones | Not done (no time) |   |   |   |

## pbx\_extensions\_2026-05-08.csv

[Open the file](inputs/pbx_extensions_2026-05-08.csv) · CSV table, 4 KB

| Extension | Site | Type | Label | Location | Dialing class | Recording | Notes |
|---|---|---|---|---|---|---|---|
| 1001 | HQ | SIP | Front desk |   | Local+LD | No |   |
| 1002 | HQ | SIP | N Mills |   | Local+LD+Intl | No |   |
| 1003 | HQ | SIP | J Kowalski |   | Local+LD+Intl | No |   |
| 1004 | HQ | SIP | D Vega |   | Local+LD | No |   |
| 1005 | HQ | SIP | L Rogers |   | Local+LD | No |   |
| 1006 | HQ | SIP | D Munoz |   | Local+LD | No |   |
| 1007 | HQ | SIP | K Watson |   | Local+LD | No |   |
| 1008 | HQ | SIP | H Burton |   | Local+LD | No |   |
| 1009 | HQ | SIP | Conference room |   | Local+LD | No |   |
| 1010 | HQ | SIP | Lab bench |   | Local+LD | No |   |
| 1050 | HQ | SERVICE | Voicemail |   | n/a | n/a |   |
| 1051 | HQ | SERVICE | Conference bridge | Dial-in from outside | n/a | No |   |
| 1101 | KIN | SIP | Pierogi Window | Counter phone | Local+LD | No |   |
| 1102 | KIN | SIP | Half Smoke Stand | Counter phone | Local+LD | No |   |
| 1103 | KIN | SIP | Oyster Counter | Counter phone | Local+LD | No |   |
| 1104 | KIN | SIP | Anacostia Greens | Counter phone | Local+LD | No |   |
| 1105 | KIN | SIP | Bluebird Bakery | Counter phone | Local+LD | No |   |
| 1106 | KIN | SIP | Bluebird Bakery 2 | Back room | Internal | No |   |
| 1107 | KIN | SIP | Injera House | Counter phone | Local+LD | No |   |
| 1108 | KIN | SIP | Injera House 2 | Back room | Internal | No |   |
| 1109 | KIN | SIP | Cheese Cave | Counter phone | Local+LD | No |   |
| 1110 | KIN | SIP | Pho Corner | Counter phone | Local+LD | No |   |
| 1111 | KIN | SIP | Pho Corner 2 | Back room | Internal | No |   |
| 1112 | KIN | SIP | Flower Stall | Counter phone | Local+LD | No |   |
| 1113 | KIN | SIP | Butcher Block | Counter phone | Local+LD | No |   |
| 1114 | KIN | SIP | Spice Table | Counter phone | Local+LD | No |   |
| 1115 | KIN | SIP | Juice Bar | Counter phone | Local+LD | No |   |
| 1116 | KIN | SIP | Soap Maker | Counter phone | Local+LD | No |   |
| 1117 | KIN | SIP | Print Shop | Counter phone | Local+LD | No |   |
| 1118 | KIN | SIP | Pupusa Grill | Counter phone | Local+LD | No |   |
| 1119 | KIN | SIP | Pie Stand | Counter phone | Local+LD | No |   |
| 1120 | KIN | SIP | Pie Stand 2 | Back room | Internal | No |   |
| 1121 | KIN | SIP | Noodle Bar | Counter phone | Local+LD | No |   |
| 1122 | KIN | SIP | Coffee Cart | Counter phone | Local+LD | No |   |
| 1123 | KIN | SIP | Coffee Cart 2 | Back room | Internal | No |   |
| 1124 | KIN | SIP | Fishmonger | Counter phone | Local+LD | No |   |
| 1125 | KIN | SIP | Honey Table | Counter phone | Local+LD | No |   |
| 1126 | KIN | SIP | Tea Room | Counter phone | Local+LD | No |   |
| 1127 | KIN | SIP | Tea Room 2 | Back room | Internal | No |   |
| 1128 | KIN | SIP | Pickle Barrel | Counter phone | Local+LD | No |   |
| 1180 | KIN | QUEUE | Kingman catering line | Ring group, catering vendors | n/a | Always, keep 90 days | Set up 2025-12-18 LR |
| 1181 | KIN | SIP | Market manager | Office | Local+LD | No |   |
| 1182 | KIN | SIP | Security desk | Entrance | Local+LD | No |   |
| 1301 | BRK | SIP | Platform Pizza | Counter phone | Local+LD | No |   |
| 1302 | BRK | SIP | Platform Pizza 2 | Back room | Internal | No |   |
| 1303 | BRK | SIP | Depot Doughnuts | Counter phone | Local+LD | No |   |
| 1304 | BRK | SIP | Ramen Car | Counter phone | Local+LD | No |   |
| 1305 | BRK | SIP | Ramen Car 2 | Back room | Internal | No |   |
| 1306 | BRK | SIP | Garden Center | Counter phone | Local+LD | No |   |
| 1307 | BRK | SIP | Bike Repair | Counter phone | Local+LD | No |   |
| 1308 | BRK | SIP | Bike Repair 2 | Back room | Internal | No |   |
| 1309 | BRK | SIP | Vinyl Booth | Counter phone | Local+LD | No |   |
| 1310 | BRK | SIP | Vinyl Booth 2 | Back room | Internal | No |   |
| 1311 | BRK | SIP | Taco Siding | Counter phone | Local+LD | No |   |
| 1312 | BRK | SIP | Cider House | Counter phone | Local+LD | No |   |
| 1313 | BRK | SIP | Crepe Cart | Counter phone | Local+LD | No |   |
| 1314 | BRK | SIP | Crepe Cart 2 | Back room | Internal | No |   |
| 1315 | BRK | SIP | Wool Shop | Counter phone | Local+LD | No |   |
| 1316 | BRK | SIP | Bagel Switch | Counter phone | Local+LD | No |   |

… (25 more rows in the original file)

## pen\_test\_procedure\_2024.docx

[Open the file](inputs/pen_test_procedure_2024.docx) · Word document, 37 KB

#### Penetration test procedure

Version 1.2, March 2024. Effort table updated April 2026 (JK).

##### 1. What we test

Network, Wi-Fi and phones at each market and the office. Phones are outside card scope, so they get done when there is time.

Segmentation checks run each visit from the non-card segments to the POS segment.

##### 2. Who

Testing is done by Kwame and Hassan. Either can take any item. Keys are in the lockbox at the office. Sign them out.

##### 3. Crew and hours rules

These come from the staff handbook and still apply.

An overnight is 11:00 PM to 5:00 AM: six working hours per person. It is named for the date it starts.

At a market, both Kwame and Hassan must be on site for the whole overnight. Nobody works a market alone at night, and nobody else has the training to stand in. One person may work alone at the NoMa office. A team works one location per night.

Each person works at most two overnights in a calendar week (Monday to Sunday), and no daytime shift on the date an overnight starts or the date it ends. No weekend or federal holiday overnights.

Both people may test at the same time, on different items or sharing one. Items may be split over nights, except that a segmentation check at a site is finished in a single night.

##### 4. Effort table

Person-hours, based on our own time logs. Includes notes and clean-up.

| **Item**                                                          | **When**               | **Person-hours**                                                             |
|-------------------------------------------------------------------|------------------------|------------------------------------------------------------------------------|
| Segmentation check                                                | Overnight              | 2 set-up per location visit, plus 0.5 for each source-to-target segment pair |
| Internal network test, market                                     | Overnight              | 7 per market                                                                 |
| Internal network test, NoMa: gateway, office, lab and management  | Overnight              | 8                                                                            |
| Internal network test, NoMa: PBX and recording segment            | Overnight              | 4                                                                            |
| Wi-Fi active test of our own SSIDs (Kingman, Barracks, Brookland) | Overnight              | 3 per market                                                                 |
| Wi-Fi walk-round survey, listening only                           | Daytime, trading hours | 3 per market                                                                 |
| Phones: trunk and dial plan                                       | Overnight, from NoMa   | 5                                                                            |
| Phones: analog lines                                              | Overnight, from NoMa   | 2                                                                            |
| Phones: PBX configuration review                                  | Daytime, from NoMa     | 6                                                                            |
| External test                                                     | Daytime, remote        | 2 per location (5 locations)                                                 |

##### 5. Reporting

Write up what was found and give it to Ngozi. Fix and retest when possible.

## site\_access\_terms.pdf

[Open the file](inputs/site_access_terms.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Site and carrier access terms: working extracts
Page 1
Site and carrier access terms: working extracts
Pulled from the signed agreements by J. Kowalski, last checked April 29, 2026. "Business day" in every
agreement means Monday to Friday except federal holidays. Notice runs from the first business day
after it is sent, and work may start on the last day of the notice period.
1. Kingman Hall and Barracks Street Market
Agreement SMN-L-011, Eastbank Market Properties.
1.4 After-hours access for network work is from 11:00 PM to 5:00 AM. At least five business days'
written notice, naming the people attending.
1.7 Event freeze. At Barracks Street Market no network work of any kind may take place from Friday,
May 22 to Sunday, June 7, 2026 inclusive (Spring on the Street festival, extended trading). Passive
observation from public areas is not network work.
1.9 Swampoodle owns and operates all network and Wi-Fi equipment at both sites.
2. Brookland Depot
Agreement SMN-L-014, Depot Yard Partners.
2.3 After-hours access from 11:00 PM to 5:00 AM. At least ten business days' written notice for work
involving any test or scan.
2.6 The parking pay stations belong to the parking operator. Swampoodle carries their traffic from the
demarcation port in the lower comms room. Landlord's notice under 2.3 covers work at that port.
Nobody may connect to, scan or open the pay stations.
2.8 Elevator, area-of-refuge and fire alarm communication is a life-safety service. It may not be
interrupted without the fire alarm contractor and the property manager both present.

--- page 2 of 2 ---
Site and carrier access terms: working extracts
Page 2
3. Shaw Arcade
Licence SMN-L-019, Arcade Holdings on Seventh LP. Property manager: Jeffrey Tucker. Commenced
February 17, 2026.
3.2 After-hours access from 11:00 PM to 5:00 AM.
3.5 Licensor's networks. The public Wi-Fi (SSID "ShawArcade-Public"), its access points and the
building systems network are owned and run by Licensor. They reach the internet through Licensee's
firewall as a transit service (VLANs 930 and 950).
3.6 Licensee shall not connect any device to Licensor's networks, or conduct any security test or scan
that originates on or passes through them, without (a) at least fifteen business days' written notice and
(b) Licensor's written consent, signed by the property manager. Consent under this clause will not be
unreasonably withheld for a device placed at the demarcation port in Room B-04 and directed solely at
Licensee's own equipment. No security test of any kind may be carried out at the Arcade until (a) and
(b) are met. Passive observation from public areas is not a security test.
3.7 Licensor's access points, controllers and building systems may not themselves be tested.
4. Voice carrier
Service agreement DCV-88213, District Crossing Voice. SIP trunk group SMN-TG1, 24 channels, ends
on the PBX at the NoMa office.
4.2 Customer testing that places traffic on the trunk group needs at least ten business days' written
notice on form T-7, giving the source numbers, the destination numbers, the maximum number of
simultaneous calls and the hours.
4.3 No customer testing in the last three business days of a month or the first three business days of
the next month.
4.5 The carrier's session border controllers are shared by many customers. They are not to be
scanned, load-tested or otherwise tested by Customer.
4.8 Customer is liable for all charges from calls placed over the trunk group, whoever places them.
International calling is enabled with no spending cap on file.
5. NoMa office
Swampoodle's own lease. No notice needed. Building open to tenants at all hours. The payment
gateway and PBX carry live traffic for the markets from 5:00 AM to 11:00 PM daily.
```

## vlan\_register.csv

[Open the file](inputs/vlan_register.csv) · CSV table, 4 KB

| Site code | Site | VLAN | Name | Subnet | Gateway | Owner | PCI status (per 2025 scoping) | Notes | Last reviewed |
|---|---|---|---|---|---|---|---|---|---|
| KIN | Kingman Hall | 110 | POS | 10.41.10.0/24 | 10.41.10.1 | Swampoodle | CDE | Vendor card readers and tills | 2025-11-14 |
| KIN | Kingman Hall | 120 | Vendor data | 10.41.20.0/24 | 10.41.20.1 | Swampoodle | Out of scope | Back-office PCs, one drop per stall | 2025-11-14 |
| KIN | Kingman Hall | 130 | Guest Wi-Fi | 10.41.30.0/24 | 10.41.30.1 | Swampoodle | Out of scope |   | 2025-11-14 |
| KIN | Kingman Hall | 140 | Voice | 10.41.40.0/24 | 10.41.40.1 | Swampoodle | Out of scope | Registers to NoMa PBX over site VPN | 2025-11-14 |
| KIN | Kingman Hall | 150 | Building systems | 10.41.50.0/24 | 10.41.50.1 | Swampoodle | Out of scope | Refrigeration alarms, HVAC, door controller | 2025-11-14 |
| KIN | Kingman Hall | 160 | Management | 10.41.60.0/24 | 10.41.60.1 | Swampoodle | In scope, connected to CDE | Switches, APs, firewall mgmt. Covered in internal test, not a segmentation source | 2025-11-14 |
| BAR | Barracks Street Market | 210 | POS | 10.42.10.0/24 | 10.42.10.1 | Swampoodle | CDE | Vendor card readers and tills | 2025-11-14 |
| BAR | Barracks Street Market | 220 | Vendor data | 10.42.20.0/24 | 10.42.20.1 | Swampoodle | Out of scope | Back-office PCs, one drop per stall | 2025-11-14 |
| BAR | Barracks Street Market | 230 | Guest Wi-Fi | 10.42.30.0/24 | 10.42.30.1 | Swampoodle | Out of scope |   | 2025-11-14 |
| BAR | Barracks Street Market | 240 | Voice | 10.42.40.0/24 | 10.42.40.1 | Swampoodle | Out of scope | Carrier-hosted phones, internet only. No path to NoMa PBX | 2025-11-14 |
| BAR | Barracks Street Market | 250 | Building systems | 10.42.50.0/24 | 10.42.50.1 | Swampoodle | Out of scope | Refrigeration alarms, HVAC, door controller | 2025-11-14 |
| BAR | Barracks Street Market | 260 | Management | 10.42.60.0/24 | 10.42.60.1 | Swampoodle | In scope, connected to CDE | Switches, APs, firewall mgmt. Covered in internal test, not a segmentation source | 2025-11-14 |
| BRK | Brookland Depot | 310 | POS | 10.43.10.0/24 | 10.43.10.1 | Swampoodle | CDE | Vendor card readers and tills | 2025-11-14 |
| BRK | Brookland Depot | 320 | Vendor data | 10.43.20.0/24 | 10.43.20.1 | Swampoodle | Out of scope | Back-office PCs, one drop per stall | 2025-11-14 |
| BRK | Brookland Depot | 330 | Guest Wi-Fi | 10.43.30.0/24 | 10.43.30.1 | Swampoodle | Out of scope |   | 2025-11-14 |
| BRK | Brookland Depot | 340 | Voice | 10.43.40.0/24 | 10.43.40.1 | Swampoodle | Out of scope | Registers to NoMa PBX over site VPN | 2025-11-14 |
| BRK | Brookland Depot | 350 | Building systems | 10.43.50.0/24 | 10.43.50.1 | Swampoodle | Out of scope | Refrigeration alarms, HVAC, door controller | 2025-11-14 |
| BRK | Brookland Depot | 360 | Management | 10.43.60.0/24 | 10.43.60.1 | Swampoodle | In scope, connected to CDE | Switches, APs, firewall mgmt. Covered in internal test, not a segmentation source | 2025-11-14 |
| SHA | Shaw Arcade | 410 | POS | 10.44.10.0/24 | 10.44.10.1 | Swampoodle | CDE | Vendor card readers and tills | 2026-02-20 |
| SHA | Shaw Arcade | 420 | Vendor data | 10.44.20.0/24 | 10.44.20.1 | Swampoodle | Out of scope | Back-office PCs, one drop per stall | 2026-02-20 |
| SHA | Shaw Arcade | 440 | Voice | 10.44.40.0/24 | 10.44.40.1 | Swampoodle | Out of scope | Carrier-hosted phones, internet only. No path to NoMa PBX | 2026-02-20 |
| SHA | Shaw Arcade | 460 | Management | 10.44.60.0/24 | 10.44.60.1 | Swampoodle | In scope, connected to CDE | Switches, APs, firewall mgmt. Covered in internal test, not a segmentation source | 2026-02-20 |
| SHA | Shaw Arcade | 930 | LL-GUEST | 10.44.30.0/24 | 10.44.30.1 | Arcade Holdings | Out of scope | Transit to internet only | 2026-02-20 |
| SHA | Shaw Arcade | 950 | LL-BLDG | 10.44.50.0/24 | 10.44.50.1 | Arcade Holdings | Out of scope | Transit to internet only | 2026-02-20 |
| HQ | NoMa office | 10 | Payment gateway | 10.45.10.0/24 | 10.45.10.1 | Swampoodle | CDE | Aggregates POS tunnels to processor | 2025-11-14 |
| HQ | NoMa office | 20 | PBX and recording | 10.45.20.0/24 | 10.45.20.1 | Swampoodle | Out of scope | PBX, call recorder and NoMa desk phones. KIN and BRK phones register here | 2025-11-14 |
| HQ | NoMa office | 30 | Office LAN | 10.45.30.0/24 | 10.45.30.1 | Swampoodle | Out of scope |   | 2025-11-14 |
| HQ | NoMa office | 40 | Lab | 10.45.40.0/24 | 10.45.40.1 | Swampoodle | Out of scope | Bench gear, spare firewall | 2025-11-14 |
| HQ | NoMa office | 60 | Management | 10.45.60.0/24 | 10.45.60.1 | Swampoodle | In scope, connected to CDE | Switches, APs, firewall mgmt. Covered in internal test, not a segmentation source | 2025-11-14 |

## wlan\_controller\_export\_2026-05-08.json

[Open the file](inputs/wlan_controller_export_2026-05-08.json) · JSON data, 9 KB

```
{
  "export": {
    "controller": "HQ-WLC1",
    "software": "8.10.3",
    "exported_by": "l.rogers",
    "exported_at": "2026-05-08T16:12:00-04:00"
  },
  "sites_managed": [
    "KIN",
    "BAR",
    "BRK",
    "HQ"
  ],
  "ssids": [
    {
      "ssid": "SMN-POS",
      "sites": [
        "KIN"
      ],
      "vlan": 110,
      "security": "WPA3-Enterprise",
      "broadcast": false,
      "use": "handheld card readers, Kingman roving vendors"
    },
    {
      "ssid": "SMN-Vendor",
      "sites": [
        "KIN",
        "BAR",
        "BRK"
      ],
      "vlan_by_site": {
        "KIN": 120,
        "BAR": 220,
        "BRK": 320
      },
      "security": "WPA2-Enterprise",
      "broadcast": true,
      "use": "vendor laptops and tablets"
    },
    {
      "ssid": "Market Free WiFi",
      "sites": [
        "KIN",
        "BAR",
        "BRK"
      ],
      "vlan_by_site": {
        "KIN": 130,
        "BAR": 230,
        "BRK": 330
      },
      "security": "Open, captive portal",
      "broadcast": true,
      "use": "public guest",
      "client_isolation": true
    },
    {
      "ssid": "SMN-Office",
      "sites": [
        "HQ"
      ],
      "vlan": 30,
      "security": "WPA2-Enterprise",
      "broadcast": true,
      "use": "staff"
    }
  ],
  "wireless_intrusion": {
    "detection": "enabled",
    "rogue_definition": "any BSSID not in managed AP list",
    "rssi_threshold_dbm": -75,
    "on_detect": [
      "log",
      "auto-contain"
    ],
    "containment_method": "over-the-air deauthentication",
    "max_contained_per_ap": 3,
    "alert_email": null,
    "last_changed": "2025-08-19 by d.munoz"
  },
  "access_points": [
    {
      "name": "KIN-AP01",
      "site": "KIN",
      "location": "North hall",
      "model": "AX-310",
      "mac": "a4:a5:4d:ca:18:25",
      "channels": [
        11,
        36
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP02",
      "site": "KIN",
      "location": "South hall",
      "model": "AX-310",
      "mac": "a4:bb:1d:6d:13:2c",
      "channels": [
        6,
        157
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP03",
      "site": "KIN",
      "location": "Mezzanine",
      "model": "AX-310",
      "mac": "a4:23:7b:2e:d9:1e",
      "channels": [
        11,
        36
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP04",
      "site": "KIN",
      "location": "Loading dock",
      "model": "AX-310",
      "mac": "a4:72:1f:cb:19:71",
      "channels": [
        1,
        44
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP05",
      "site": "KIN",
      "location": "Stall row A",
      "model": "AX-310",
      "mac": "a4:94:d6:49:3c:9d",
      "channels": [
        11,
        44
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP06",
      "site": "KIN",
      "location": "Stall row B",
      "model": "AX-310",
      "mac": "a4:34:60:be:31:20",
      "channels": [
        11,
        36
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP07",
      "site": "KIN",
      "location": "Stall row C",
      "model": "AX-310",
      "mac": "a4:69:fe:da:a0:ee",
      "channels": [
        11,
        157
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP08",
      "site": "KIN",
      "location": "Seating",
      "model": "AX-310",
      "mac": "a4:b9:99:7f:5c:7c",
      "channels": [
        1,
        149
      ],
      "status": "online"
    },
    {
      "name": "KIN-AP09",
      "site": "KIN",
      "location": "Comms room",
      "model": "AX-310",
      "mac": "a4:fd:af:e5:93:25",
      "channels": [
        1,
        157
      ],
      "status": "online"
    },
    {
      "name": "BAR-AP01",
      "site": "BAR",
      "location": "Main aisle W",
      "model": "AX-310",
      "mac": "a4:54:af:4d:fa:d7",
      "channels": [
        1,
        36
      ],
      "status": "online"
    },
    {
      "name": "BAR-AP02",
      "site": "BAR",
      "location": "Main aisle E",
      "model": "AX-310",
      "mac": "a4:a0:ae:b3:fe:e9",
      "channels": [
        1,
        36
      ],
      "status": "online"
    },
    {
      "name": "BAR-AP03",
      "site": "BAR",
      "location": "Street side",
      "model": "AX-310",
      "mac": "a4:8a:f2:21:1f:9e",
      "channels": [
        11,
        157
      ],
      "status": "online"
    },
    {
      "name": "BAR-AP04",
      "site": "BAR",
      "location": "Seating",
      "model": "AX-310",
      "mac": "a4:91:c5:b1:0b:ec",
      "channels": [
        6,
        44
      ],
      "status": "online"
    },
    {
      "name": "BAR-AP05",
      "site": "BAR",
      "location": "Kitchen row",
      "model": "AX-310",
      "mac": "a4:3b:fc:1e:6f:93",
      "channels": [
        1,
        44
      ],
      "status": "online"
    },
    {
      "name": "BAR-AP06",
      "site": "BAR",
      "location": "Storage",
      "model": "AX-310",
      "mac": "a4:cb:c8:fe:29:55",
      "channels": [
        6,
        157
      ],
      "status": "online"
    },
    {
      "name": "BAR-AP07",
      "site": "BAR",
      "location": "Comms room",
      "model": "AX-310",
      "mac": "a4:8e:46:dc:8e:d4",
      "channels": [
        6,
        157
      ],
      "status": "online"
    },
    {
      "name": "BRK-AP01",
      "site": "BRK",
      "location": "Platform N",
      "model": "AX-210",
      "mac": "a4:76:4d:2a:5a:4d",
      "channels": [
        1,
        44
      ],
      "status": "online"
    },
    {
      "name": "BRK-AP02",
      "site": "BRK",
      "location": "Platform S",
      "model": "AX-210",
      "mac": "a4:06:f8:5d:86:90",
      "channels": [
        1,
        44
      ],
      "status": "online"
    },
    {
      "name": "BRK-AP03",
      "site": "BRK",
      "location": "Ticket hall",
      "model": "AX-210",
      "mac": "a4:d6:bd:a3:40:1b",
      "channels": [
        6,
        157
      ],
      "status": "online"
    },
    {
      "name": "BRK-AP04",
      "site": "BRK",
      "location": "Upper level",
      "model": "AX-210",
      "mac": "a4:cb:cc:c9:35:f6",
      "channels": [
        11,
        157
      ],
      "status": "online"
    },
    {
      "name": "BRK-AP05",
      "site": "BRK",
      "location": "Yard",
      "model": "AX-210",
      "mac": "a4:1f:61:22:6a:e1",
      "channels": [
        1,
        36
      ],
      "status": "offline since 2026-04-30"
    },
    {
      "name": "BRK-AP06",
      "site": "BRK",
      "location": "Kitchen row",
      "model": "AX-210",
      "mac": "a4:ae:1a:34:00:4d",
      "channels": [
        11,
        36
      ],
      "status": "online"
    },
    {
      "name": "BRK-AP07",
      "site": "BRK",
      "location": "Lower comms",
      "model": "AX-210",
      "mac": "a4:ba:0d:24:6a:c0",
      "channels": [
        1,
        149
      ],
      "status": "online"
    },
    {
      "name": "BRK-AP08",
      "site": "BRK",
      "location": "Freight bay",
      "model": "AX-210",
      "mac": "a4:b1:ba:f2:3e:3b",
      "channels": [
        6,
        157
      ],
      "status": "online"
    },
    {
      "name": "HQ-AP01",
      "site": "HQ",
      "location": "Office",
      "model": "AX-310",
      "mac": "a4:f5:f7:9f:2b:49",
      "channels": [
        1,
        149
      ],
      "status": "online"
    },
    {
      "name": "HQ-AP02",
      "site": "HQ",
      "location": "Lab",
      "model": "AX-310",
      "mac": "a4:87:f5:52:0b:69",
      "channels": [
        11,
        149
      ],
      "status": "online"
    }
  ],
  "neighbor_aps_seen": [
    {
      "site": "KIN",
      "ssid": "Loft4B-5G",
      "bssid": "5c:4b:0d:98:2e:85",
      "rssi_dbm": -71,
      "on_managed_wired_network": false,
      "containment_state": "contained",
      "last_seen": "2026-05-08T13:23"
    },
    {
      "site": "KIN",
      "ssid": "Benning Dental Guest",
      "bssid": "5c:55:b6:72:a8:72",
      "rssi_dbm": -66,
      "on_managed_wired_network": false,
      "containment_state": "contained",
      "last_seen": "2026-05-08T13:51"
    },
    {
      "site": "KIN",
      "ssid": "DIRECT-7F-printer",
      "bssid": "5c:63:7a:cd:74:66",
      "rssi_dbm": -80,
      "on_managed_wired_network": false,
      "containment_state": "ignored, below threshold",
      "last_seen": "2026-05-08T13:31"
    },
    {
      "site": "BAR",
      "ssid": "Barracks Row Books",
      "bssid": "5c:b6:0e:0e:8f:f1",
      "rssi_dbm": -63,
      "on_managed_wired_network": false,
      "containment_state": "contained",
      "last_seen": "2026-05-08T11:12"
    },
    {
      "site": "BAR",
      "ssid": "8thStCoffee",
      "bssid": "5c:b0:e4:b2:ba:29",
      "rssi_dbm": -69,
      "on_managed_wired_network": false,
      "containment_state": "contained",
      "last_seen": "2026-05-08T10:06"
    },
    {
      "site": "BAR",
      "ssid": "Apt2-home",
      "bssid": "5c:74:f0:64:ac:68",
      "rssi_dbm": -84,
      "on_managed_wired_network": false,
      "containment_state": "ignored, below threshold",
      "last_seen": "2026-05-08T12:39"
    },
    {
      "site": "BRK",
      "ssid": "PlatformYoga",
      "bssid": "5c:00:f5:b0:2b:3d",
      "rssi_dbm": -68,
      "on_managed_wired_network": false,
      "containment_state": "contained",
      "last_seen": "2026-05-08T12:50"
    },
    {
      "site": "BRK",
      "ssid": "12thSt-Rectory",
      "bssid": "5c:66:f4:5b:de:aa",
      "rssi_dbm": -82,
      "on_managed_wired_network": false,
      "containment_state": "ignored, below threshold",
      "last_seen": "2026-05-08T09:51"
    }
  ]
}
```
