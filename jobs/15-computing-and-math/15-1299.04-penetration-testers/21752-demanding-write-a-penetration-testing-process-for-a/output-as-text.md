# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026\_Penetration\_Test\_Plan.xlsx

[Open the file](output/2026_Penetration_Test_Plan.xlsx) · Excel workbook, 36 KB

**Sheet: Summary**

| 2026 penetration test plan |   |   |   |   |   |
|---|---|---|---|---|---|
| Swampoodle Market Networks. Goes with the Penetration testing process, version 2.0. Assessor engagement CRA-26-0417 |   |   |   |   |   |
| All five locations are covered by June 18, and every item on the effort table except one: the Wi-Fi active test at Barracks Street (3 h) moves to July 7. |   |   |   |   |   |
| The plan holds only if the Eastbank and Arcade Holdings notices go out by Wednesday, May 13. See Notices. |   |   |   |   |   |
| Brookland is checked for segmentation twice: before its six-month date on June 9, and again after its firewall is replaced on June 16. |   |   |   |   |   |
| Hassan does all testing at Shaw, because Kwame built that network. Kwame does all phone and PBX testing, because Hassan built and still backs up the PBX. |   |   |   |   |   |
| What is tested where, and when |   |   |   |   |   |
| Test | Kingman Hall | Barracks Street Market | Brookland Depot | Shaw Arcade | NoMa office |
| Segmentation check | May 27<br>6 pairs | May 20<br>4 pairs | June 3 and June 17<br>8 pairs each | June 4<br>4 pairs | May 19<br>4 pairs |
| Internal network test | May 28 | May 20 | June 3 and June 17 | June 4 and June 18 | May 19<br>PBX: June 8 |
| External test | May 26 | June 11 | June 2<br>Repeat June 22 | June 16 | May 22 |
| Wi-Fi walk-round | May 26 | June 11 | June 2 | May 26 | Not on effort table |
| Wi-Fi active test | May 27 | JULY 7 | June 3 | None: no Swampoodle Wi-Fi here | Not on effort table |
| Phones | Analog lines June 8, from NoMa | None: carrier-hosted | Analog lines June 8, from NoMa | None: carrier-hosted | Configuration June 1<br>PBX June 8<br>Trunk June 9 |
| Hours, first pass |   |   |   |   |   |
|   | Kwame | Hassan | Total |   |   |
| Overnight | 41 | 41 | 82 |   |   |
| Daytime | 19 | 9 | 28 |   |   |
| Total | 60 | 50 | 110 |   |   |
| Segmentation is next due |   |   |   |   |   |
| Six months after this cycle | Kingman Hall | Barracks Street Market | Brookland Depot | Shaw Arcade | NoMa office |
| No later than | 2026-11-27 | 2026-11-20 | 2026-12-17 | 2026-12-04 | 2026-11-19 |
| Assumed |   |   |   |   |   |
| The effort table hours are right, and include notes and clean-up. |   |   |   |   |   |
| The remote external test of Shaw also waits for the landlord's consent, because clause 3.6 says "no security test of any kind" until then. |   |   |   |   |   |
| The analog adapters at Kingman and Brookland sit in the voice segments. Lawrence to confirm, with their addresses, before May 27. |   |   |   |   |   |
| Douglas, Lawrence and Darnell can be reached by phone on their own systems' test nights. On-call cover still has to be arranged. |   |   |   |   |   |

**Sheet: Calendar**

| Calendar: who is where, which night |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| An overnight is 11:00 PM to 5:00 AM and is named for the date it starts. Hours are added up from the Test items sheet. |   |   |   |   |   |   |   |   |   |   |
| Date | When | Location | On site | Work | Kwame h | Hassan h | Total h | Testing hours available | Spare h | Needs first |
| 2026-05-19 | Overnight | NoMa office | Kwame, Hassan | Segmentation, 4 pairs (Kwame). Internal test of gateway, office, lab and management (Hassan, with Kwame) | 6 | 6 | 12 | 12 | 0 | Wayne's approval, due May 18. Lawrence is away May 18-20, so Hassan covers the PBX if it has trouble |
| 2026-05-20 | Overnight | Barracks Street Market | Kwame, Hassan | Segmentation, 4 pairs. Internal network test | 5.5 | 5.5 | 11 | 12 | 1 | Eastbank notice sent by Wed May 13. Only usable market night before the freeze: the May 21 overnight would run into May 22 |
| 2026-05-22 | Daytime | NoMa office | Kwame, remote | External test: NoMa | 2 | 0 | 2 |   |   | Douglas told, watching the gateway |
| 2026-05-26 | Daytime | Kingman Hall | Kwame on site; Hassan remote | Wi-Fi walk-round (Kwame). External test (Hassan) | 3 | 2 | 5 |   |   |   |
| 2026-05-26 | Daytime | Shaw Arcade | Hassan | Wi-Fi walk-round, listening only, public areas | 0 | 3 | 3 |   |   | Nothing. Passive listening is allowed without consent |
| 2026-05-27 | Overnight | Kingman Hall | Kwame, Hassan | Segmentation, 6 pairs. Wi-Fi active test, 3 SSIDs including SMN-POS | 3.5 | 4.5 | 8 | 12 | 4 | Eastbank notice. Auto-contain off. ATA-K1 address on the exclude list |
| 2026-05-28 | Overnight | Kingman Hall | Kwame, Hassan | Internal network test | 3.5 | 3.5 | 7 | 12 | 5 | Eastbank notice |
| 2026-06-01 | Daytime | NoMa office | Kwame | PBX configuration review, read-only | 6 | 0 | 6 |   |   | Lawrence available |
| 2026-06-02 | Daytime | Brookland Depot | Kwame on site; Hassan remote | Wi-Fi walk-round (Kwame). External test (Hassan) | 3 | 2 | 5 |   |   | Depot Yard notice |
| 2026-06-03 | Overnight | Brookland Depot | Kwame, Hassan | Segmentation, 8 pairs, before the June 9 six-month date. Wi-Fi active test. Internal test part 1 | 6 | 5 | 11 | 12 | 1 | Depot Yard notice, naming port LCR-07. ATA-B1 address on the exclude list |
| 2026-06-04 | Overnight | Shaw Arcade | Hassan testing; Kwame second person | Segmentation, 4 pairs. Internal test part 1. All by Hassan | 0 | 6 | 6 | 6 | 0 | Arcade notice sent by Wed May 13 and Jeffrey Tucker's signed consent in hand |
| 2026-06-08 | Overnight | NoMa office | Kwame | PBX and recording segment internal test. Analog lines, 5 of 14 | 6 | 0 | 6 | 6 | 0 | Lawrence on call |
| 2026-06-09 | Overnight | NoMa office | Kwame | Trunk and dial plan test | 5 | 0 | 5 | 6 | 1 | Form T-7 notice. International spending cap. Lawrence on call |
| 2026-06-11 | Daytime | Barracks Street Market | Kwame | Wi-Fi walk-round and external test | 5 | 0 | 5 |   |   | Freeze ends June 7 |
| 2026-06-16 | Daytime | Shaw Arcade | Hassan, remote | External test: Shaw | 0 | 2 | 2 |   |   | Consent in hand |
| 2026-06-17 | Overnight | Brookland Depot | Kwame, Hassan | Segmentation again on the new firewall, 8 pairs. Internal test part 2 | 5.5 | 5.5 | 11 | 12 | 1 | CHG-0249 finished the night before. If it slips a day, swap with June 18 |
| 2026-06-18 | Overnight | Shaw Arcade | Hassan testing; Kwame second person | Internal test part 2. Last permitted night | 0 | 5 | 5 | 6 | 1 | Consent in hand |
| First pass total |   |   |   |   | 60 | 50 | 110 |   |   | Matches the Test items sheet |
| Around the test nights |   |   |   |   |   |   |   |   |   |   |
| Date | When | Location | Who | What |   |   |   |   |   |   |
| 2026-05-13 | By 5 PM |   | Ngozi | Notices to Eastbank and Arcade Holdings sent. Depot Yard goes the same day |   |   |   |   |   |   |
| 2026-05-15 | Daytime |   | Lawrence, Ngozi | Form T-7 filled in, signed and sent to the carrier. Lawrence confirms the life-safety lines and adapter addresses |   |   |   |   |   |   |
| 2026-05-15 | Daytime |   | Jeremy | Process and plan to Wayne |   |   |   |   |   |   |
| 2026-05-18 | By close |   | Wayne | Reply on the process. No testing before May 19 |   |   |   |   |   |   |
| 2026-06-12 | Daytime |   | Douglas | BRK-FW1 replacement hardware due. If it is late, tell Kwame the same day |   |   |   |   |   |   |
| 2026-06-16 | Overnight | Brookland Depot | Douglas | CHG-0249 firewall replacement. Fire alarm contractor and property manager both present (agreement 2.8) |   |   |   |   |   |   |
| 2026-06-22 | Daytime | NoMa office | Kwame | First-pass results written up. External test of the new Brookland firewall, 2 h |   |   |   |   |   |   |
| 2026-06-23 | Daytime |   | Jeremy | First-pass results to Wayne |   |   |   |   |   |   |
| 2026-06-24 | Overnight | To be set | Kwame, Hassan | Retest night 1. Only night in the window when the trunk can be retested |   |   |   |   |   |   |
| 2026-06-25 | Overnight | To be set | Kwame, Hassan | Retest night 2. No trunk calls: the carrier blackout starts June 26 |   |   |   |   |   |   |
| 2026-06-29 | Daytime |   | Kwame | Retest evidence to the portal. Jeremy is away June 29 to July 3. Portal closes June 30 |   |   |   |   |   |   |
| 2026-07-07 | Overnight | Barracks Street Market | Kwame, Hassan | Wi-Fi active test, 3 h, carried over from the first pass |   |   |   |   |   |   |

**Sheet: Test items**

| Test items: what is tested, from where to where |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per check. Section = section of the testing process. Due = six or twelve months after the last test, or June 18 where there was none. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Test | Location | From | To | Tester | When | Date | Kwame h | Hassan h | Total h | Last tested | Due by | In time? | Section | Notes |
| SEG-26A-HQ-SET | Segmentation set-up | NoMa office | Set-up for this visit | Listener, scan laptop, firewall log access | Kwame | Overnight | 2026-05-19 | 2 | 0 | 2 |   |   |   | 6 | 2 hours per location visit |
| SEG-26A-01 | Segmentation check | NoMa office | Office LAN, VLAN 30, 10.45.30.0/24 | Payment gateway, VLAN 10, 10.45.10.0/24 | Kwame | Overnight | 2026-05-19 | 0.5 | 0 | 0.5 | 2025-12-10 | 2026-06-10 | Yes | 6 |   |
| SEG-26A-02 | Segmentation check | NoMa office | Lab, VLAN 40, 10.45.40.0/24 | Payment gateway, VLAN 10, 10.45.10.0/24 | Kwame | Overnight | 2026-05-19 | 0.5 | 0 | 0.5 | 2025-12-10 | 2026-06-10 | Yes | 6 |   |
| SEG-26A-03 | Segmentation check | NoMa office | Office LAN, VLAN 30, 10.45.30.0/24 | PBX and recording, VLAN 20, 10.45.20.0/24 | Kwame | Overnight | 2026-05-19 | 0.5 | 0 | 0.5 | Never | 2026-06-10 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025 |
| SEG-26A-04 | Segmentation check | NoMa office | Lab, VLAN 40, 10.45.40.0/24 | PBX and recording, VLAN 20, 10.45.20.0/24 | Kwame | Overnight | 2026-05-19 | 0.5 | 0 | 0.5 | Never | 2026-06-10 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025 |
| INT-26-HQ-1 | Internal network test | NoMa office | Office LAN, Lab, Management and Payment gateway segments (VLANs 30, 40, 60, 10) | Payment gateway (PAYGW-VIP), HQ-FW1, HQ-WLC1, jump host, switches, APs, office and lab hosts | Kwame and Hassan | Overnight | 2026-05-19 | 2 | 6 | 8 | 2025-06-18 | 2026-06-18 | Yes | 7 | Hassan does not touch VLAN 20 |
| SEG-26A-BAR-SET | Segmentation set-up | Barracks Street Market | Set-up for this visit | Listener, scan laptop, firewall log access | Kwame | Overnight | 2026-05-20 | 2 | 0 | 2 |   |   |   | 6 | 2 hours per location visit |
| SEG-26A-05 | Segmentation check | Barracks Street Market | Vendor data, VLAN 220, 10.42.20.0/24 | POS, VLAN 210, 10.42.10.0/24 | Kwame | Overnight | 2026-05-20 | 0.5 | 0 | 0.5 | 2025-12-03 | 2026-06-03 | Yes | 6 | Must finish before the event freeze starts May 22 |
| SEG-26A-06 | Segmentation check | Barracks Street Market | Guest Wi-Fi, VLAN 230, 10.42.30.0/24 | POS, VLAN 210, 10.42.10.0/24 | Kwame | Overnight | 2026-05-20 | 0.5 | 0 | 0.5 | 2025-12-03 | 2026-06-03 | Yes | 6 | Must finish before the event freeze starts May 22 |
| SEG-26A-07 | Segmentation check | Barracks Street Market | Voice (carrier-hosted), VLAN 240, 10.42.40.0/24 | POS, VLAN 210, 10.42.10.0/24 | Kwame | Overnight | 2026-05-20 | 0.5 | 0 | 0.5 | 2025-12-03 | 2026-06-03 | Yes | 6 | Must finish before the event freeze starts May 22 |
| SEG-26A-08 | Segmentation check | Barracks Street Market | Building systems, VLAN 250, 10.42.50.0/24 | POS, VLAN 210, 10.42.10.0/24 | Kwame | Overnight | 2026-05-20 | 0.5 | 0 | 0.5 | 2025-12-03 | 2026-06-03 | Yes | 6 | Must finish before the event freeze starts May 22 |
| INT-26-BAR | Internal network test | Barracks Street Market | POS, Vendor data and Management segments (VLANs 210, 220, 260) | BAR-FW1, switches, 7 APs, POS hosts, site tunnel to NoMa | Kwame and Hassan | Overnight | 2026-05-20 | 1.5 | 5.5 | 7 | 2025-06-17 | 2026-06-17 | Yes | 7 | Recheck the two APs moved April 21 (CHG-0244) |
| EXT-26-HQ | External test | NoMa office | Internet, from our fixed test address | HQ-FW1 public address and anything it publishes | Kwame | Daytime | 2026-05-22 | 2 | 0 | 2 | 2025-06-18 | 2026-06-18 | Yes | 8 | Carries all card traffic by day: low rate, no exploitation |
| WFS-26-KIN | Wi-Fi walk-round survey | Kingman Hall | Listening receiver, trading hours | Every access point and SSID heard on site | Kwame | Daytime | 2026-05-26 | 3 | 0 | 3 | No record in folder |   |   | 9 | Run before the active test on May 27 |
| WFS-26-SHA | Wi-Fi walk-round survey | Shaw Arcade | Listening receiver, trading hours | Every access point and SSID heard on site | Hassan | Daytime | 2026-05-26 | 0 | 3 | 3 | No record in folder |   |   | 9 | Public areas only. Passive listening needs no consent (3.6). We have no Wi-Fi detection here |
| EXT-26-KIN | External test | Kingman Hall | Internet, from our fixed test address | KIN-FW1 public address | Hassan | Daytime | 2026-05-26 | 0 | 2 | 2 | 2025-06-18 | 2026-06-18 | Yes | 8 |   |
| SEG-26A-KIN-SET | Segmentation set-up | Kingman Hall | Set-up for this visit | Listener, scan laptop, firewall log access | Kwame | Overnight | 2026-05-27 | 2 | 0 | 2 |   |   |   | 6 | 2 hours per location visit |
| SEG-26A-09 | Segmentation check | Kingman Hall | Vendor data, VLAN 120, 10.41.20.0/24 | POS, VLAN 110, 10.41.10.0/24 | Hassan | Overnight | 2026-05-27 | 0 | 0.5 | 0.5 | 2025-12-02 | 2026-06-02 | Yes | 6 |   |
| SEG-26A-10 | Segmentation check | Kingman Hall | Guest Wi-Fi, VLAN 130, 10.41.30.0/24 | POS, VLAN 110, 10.41.10.0/24 | Hassan | Overnight | 2026-05-27 | 0 | 0.5 | 0.5 | 2025-12-02 | 2026-06-02 | Yes | 6 |   |
| SEG-26A-11 | Segmentation check | Kingman Hall | Building systems, VLAN 150, 10.41.50.0/24 | POS, VLAN 110, 10.41.10.0/24 | Hassan | Overnight | 2026-05-27 | 0 | 0.5 | 0.5 | 2025-12-02 | 2026-06-02 | Yes | 6 |   |
| SEG-26A-12 | Segmentation check | Kingman Hall | Vendor data, VLAN 120, 10.41.20.0/24 | Voice, VLAN 140, 10.41.40.0/24 | Kwame | Overnight | 2026-05-27 | 0.5 | 0 | 0.5 | Never | 2026-06-02 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025. Exclude ATA-K1 |
| SEG-26A-13 | Segmentation check | Kingman Hall | Guest Wi-Fi, VLAN 130, 10.41.30.0/24 | Voice, VLAN 140, 10.41.40.0/24 | Kwame | Overnight | 2026-05-27 | 0.5 | 0 | 0.5 | Never | 2026-06-02 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025. Exclude ATA-K1 |
| SEG-26A-14 | Segmentation check | Kingman Hall | Building systems, VLAN 150, 10.41.50.0/24 | Voice, VLAN 140, 10.41.40.0/24 | Kwame | Overnight | 2026-05-27 | 0.5 | 0 | 0.5 | Never | 2026-06-02 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025. Exclude ATA-K1 |
| WFA-26-KIN | Wi-Fi active test | Kingman Hall | Test client in the hall, outside each network | SMN-POS, SMN-Vendor, Market Free WiFi on our 9 APs | Hassan | Overnight | 2026-05-27 | 0 | 3 | 3 | 2025-06-18 | 2026-06-18 | Yes | 9 | SMN-POS carries card data. Auto-contain must be off |
| INT-26-KIN | Internal network test | Kingman Hall | POS, Voice, Vendor data and Management segments (VLANs 110, 140, 120, 160) | KIN-FW1, switches, 9 APs, POS hosts, phones, site tunnel; Voice to POS path | Kwame and Hassan | Overnight | 2026-05-28 | 3.5 | 3.5 | 7 | 2025-06-16 | 2026-06-16 | Yes | 7 | Kwame does everything in Voice. Exclude ATA-K1 |
| TEL-26-CFG | Phones: PBX configuration review | NoMa office | Read-only administrator view and exports | PBX-01 dial plan, classes, trunk, conference bridge, voicemail, recorder, ATAs | Kwame | Daytime | 2026-06-01 | 6 | 0 | 6 | Not done in 2025 |   |   | 10 | Not done in 2025. Lawrence present for exports |
| WFS-26-BRK | Wi-Fi walk-round survey | Brookland Depot | Listening receiver, trading hours | Every access point and SSID heard on site | Kwame | Daytime | 2026-06-02 | 3 | 0 | 3 | No record in folder |   |   | 9 | Run before the active test on June 3. Check BRK-AP05 (Yard) |
| EXT-26-BRK | External test | Brookland Depot | Internet, from our fixed test address | BRK-FW1 public address | Hassan | Daytime | 2026-06-02 | 0 | 2 | 2 | 2025-06-18 | 2026-06-18 | Yes | 8 | On the old firewall. Repeated June 22 on the new one |
| SEG-26A-BRK-SET | Segmentation set-up | Brookland Depot | Set-up for this visit | Listener, scan laptop, firewall log access | Kwame | Overnight | 2026-06-03 | 2 | 0 | 2 |   |   |   | 6 | 2 hours per location visit |
| SEG-26A-15 | Segmentation check | Brookland Depot | Vendor data, VLAN 320, 10.43.20.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-03 | 0 | 0.5 | 0.5 | 2025-12-09 | 2026-06-09 | Yes | 6 |   |
| SEG-26A-16 | Segmentation check | Brookland Depot | Guest Wi-Fi, VLAN 330, 10.43.30.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-03 | 0 | 0.5 | 0.5 | 2025-12-09 | 2026-06-09 | Yes | 6 |   |
| SEG-26A-17 | Segmentation check | Brookland Depot | Building systems, VLAN 350, 10.43.50.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-03 | 0 | 0.5 | 0.5 | 2025-12-09 | 2026-06-09 | Yes | 6 |   |
| SEG-26A-18 | Segmentation check | Brookland Depot | Parking transit (LCR-07), VLAN 170, 10.43.70.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-03 | 0 | 0.5 | 0.5 | Never | 2026-06-09 | Yes | 6 | Demarcation port LCR-07 only. New since CHG-0231, never tested. Do not touch the pay stations |
| SEG-26A-19 | Segmentation check | Brookland Depot | Vendor data, VLAN 320, 10.43.20.0/24 | Voice, VLAN 340, 10.43.40.0/24 | Kwame | Overnight | 2026-06-03 | 0.5 | 0 | 0.5 | Never | 2026-06-09 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025. Exclude ATA-B1 |
| SEG-26A-20 | Segmentation check | Brookland Depot | Guest Wi-Fi, VLAN 330, 10.43.30.0/24 | Voice, VLAN 340, 10.43.40.0/24 | Kwame | Overnight | 2026-06-03 | 0.5 | 0 | 0.5 | Never | 2026-06-09 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025. Exclude ATA-B1 |
| SEG-26A-21 | Segmentation check | Brookland Depot | Building systems, VLAN 350, 10.43.50.0/24 | Voice, VLAN 340, 10.43.40.0/24 | Kwame | Overnight | 2026-06-03 | 0.5 | 0 | 0.5 | Never | 2026-06-09 | Yes | 6 | Never tested as a card segment. Carries card numbers since Dec 18, 2025. Exclude ATA-B1 |
| SEG-26A-22 | Segmentation check | Brookland Depot | Parking transit (LCR-07), VLAN 170, 10.43.70.0/24 | Voice, VLAN 340, 10.43.40.0/24 | Kwame | Overnight | 2026-06-03 | 0.5 | 0 | 0.5 | Never | 2026-06-09 | Yes | 6 | Demarcation port LCR-07 only. New since CHG-0231, never tested. Do not touch the pay stations |
| INT-26-BRK-1 | Internal network test | Brookland Depot | POS and Voice segments (VLANs 310, 340) | Phones, POS hosts; Voice to POS path | Kwame | Overnight | 2026-06-03 | 2 | 0 | 2 | 2025-06-17 | 2026-06-17 | Yes | 7 | Part 1 of 2. Exclude ATA-B1 |
| WFA-26-BRK | Wi-Fi active test | Brookland Depot | Test client in the hall, outside each network | SMN-Vendor, Market Free WiFi on our 8 APs | Hassan | Overnight | 2026-06-03 | 0 | 3 | 3 | 2025-06-18 | 2026-06-18 | Yes | 9 | BRK-AP05 (Yard) has been offline since April 30 |
| SEG-26A-SHA-SET | Segmentation set-up | Shaw Arcade | Set-up for this visit | Listener, scan laptop, firewall log access | Hassan | Overnight | 2026-06-04 | 0 | 2 | 2 |   |   |   | 6 | 2 hours per location visit |
| SEG-26A-23 | Segmentation check | Shaw Arcade | Vendor data, VLAN 420, 10.44.20.0/24 | POS, VLAN 410, 10.44.10.0/24 | Hassan | Overnight | 2026-06-04 | 0 | 0.5 | 0.5 | Never | 2026-06-18 | Yes | 6 | Site live since Feb 17, 2026 and never tested |
| SEG-26A-24 | Segmentation check | Shaw Arcade | Voice (carrier-hosted), VLAN 440, 10.44.40.0/24 | POS, VLAN 410, 10.44.10.0/24 | Hassan | Overnight | 2026-06-04 | 0 | 0.5 | 0.5 | Never | 2026-06-18 | Yes | 6 | Site live since Feb 17, 2026 and never tested |
| SEG-26A-25 | Segmentation check | Shaw Arcade | Landlord guest Wi-Fi, VLAN 930, 10.44.30.0/24 | POS, VLAN 410, 10.44.10.0/24 | Hassan | Overnight | 2026-06-04 | 0 | 0.5 | 0.5 | Never | 2026-06-18 | Yes | 6 | From the demarcation port in Room B-04, aimed only at our own equipment. Needs signed consent |
| SEG-26A-26 | Segmentation check | Shaw Arcade | Landlord building systems, VLAN 950, 10.44.50.0/24 | POS, VLAN 410, 10.44.10.0/24 | Hassan | Overnight | 2026-06-04 | 0 | 0.5 | 0.5 | Never | 2026-06-18 | Yes | 6 | From the demarcation port in Room B-04, aimed only at our own equipment. Needs signed consent |
| INT-26-SHA-1 | Internal network test | Shaw Arcade | POS and Vendor data segments (VLANs 410, 420) | SHA-FW1, POS hosts | Hassan | Overnight | 2026-06-04 | 0 | 2 | 2 | Never | 2026-06-18 | Yes | 7 | Part 1 of 2. First test of this site. Kwame on site, not testing |
| INT-26-PBX | Internal network test | NoMa office | PBX and recording segment (VLAN 20), and allowed phone paths into it | PBX-01, voicemail, call recorder, desk phones; PBX to Payment gateway path | Kwame | Overnight | 2026-06-08 | 4 | 0 | 4 | No record in folder | 2026-06-18 | Yes | 7 | No forced restarts: the PBX carries elevator and fire alarm lines |
| TEL-26-ANA | Phones: analog lines | NoMa office | NoMa test extension, internal calls only | Extensions 1901, 1906, 1908, 1912, 1914. The other 9 analog lines are never dialed | Kwame | Overnight | 2026-06-08 | 2 | 0 | 2 | Not done in 2025 |   |   | 10 | Not done in 2025. Never-dial list in section 4 of the process |
| TEL-26-TRK | Phones: trunk and dial plan | NoMa office | Test extensions and numbers listed on form T-7 | SMN-TG1 and PBX-01 dial plan, to the numbers on the T-7 only | Kwame | Overnight | 2026-06-09 | 5 | 0 | 5 | Not done in 2025 |   |   | 10 | Not done in 2025. Carrier blackout May 27 to June 3. Never the carrier SBCs |
| WFS-26-BAR | Wi-Fi walk-round survey | Barracks Street Market | Listening receiver, trading hours | Every access point and SSID heard on site | Kwame | Daytime | 2026-06-11 | 3 | 0 | 3 | No record in folder |   |   | 9 | After the event freeze. Public areas only |
| EXT-26-BAR | External test | Barracks Street Market | Internet, from our fixed test address | BAR-FW1 public address | Kwame | Daytime | 2026-06-11 | 2 | 0 | 2 | 2025-06-18 | 2026-06-18 | Yes | 8 | After the event freeze |
| EXT-26-SHA | External test | Shaw Arcade | Internet, from our fixed test address | SHA-FW1 public address | Hassan | Daytime | 2026-06-16 | 0 | 2 | 2 | Never | 2026-06-18 | Yes | 8 | First external test of this site. Held until consent is signed |
| SEG-26A-BRK2-SET | Segmentation set-up | Brookland Depot | Set-up for this visit | Listener, scan laptop, firewall log access | Kwame | Overnight | 2026-06-17 | 2 | 0 | 2 |   |   |   | 6 | 2 hours per location visit |
| SEG-26A-27 | Segmentation check | Brookland Depot | Vendor data, VLAN 320, 10.43.20.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-17 | 0 | 0.5 | 0.5 | 2026-06-03 | 2026-06-18 | Yes | 6 | Repeat on the new firewall (CHG-0249) |
| SEG-26A-28 | Segmentation check | Brookland Depot | Guest Wi-Fi, VLAN 330, 10.43.30.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-17 | 0 | 0.5 | 0.5 | 2026-06-03 | 2026-06-18 | Yes | 6 | Repeat on the new firewall (CHG-0249) |
| SEG-26A-29 | Segmentation check | Brookland Depot | Building systems, VLAN 350, 10.43.50.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-17 | 0 | 0.5 | 0.5 | 2026-06-03 | 2026-06-18 | Yes | 6 | Repeat on the new firewall (CHG-0249) |
| SEG-26A-30 | Segmentation check | Brookland Depot | Parking transit (LCR-07), VLAN 170, 10.43.70.0/24 | POS, VLAN 310, 10.43.10.0/24 | Hassan | Overnight | 2026-06-17 | 0 | 0.5 | 0.5 | 2026-06-03 | 2026-06-18 | Yes | 6 | Repeat on the new firewall (CHG-0249). Port LCR-07 only |
| SEG-26A-31 | Segmentation check | Brookland Depot | Vendor data, VLAN 320, 10.43.20.0/24 | Voice, VLAN 340, 10.43.40.0/24 | Kwame | Overnight | 2026-06-17 | 0.5 | 0 | 0.5 | 2026-06-03 | 2026-06-18 | Yes | 6 | Repeat on the new firewall (CHG-0249). Exclude ATA-B1 |

… (9 more rows in the original file)

**Sheet: Hours check**

| Hours check |   |   |   |   |   |
|---|---|---|---|---|---|
| Planned hours against the effort table (2024 procedure, updated April 2026) and the staff handbook limits |   |   |   |   |   |
| Effort table item | Basis | Table hours | First pass | Difference | Why |
| Segmentation check | 5 visits x 2 h + 26 pairs x 0.5 h | 23 | 29 | 6 | Brookland is checked twice: before June 9, and after the new firewall (2 h + 8 pairs) |
| Internal network test, market | 4 markets x 7 h | 28 | 28 | 0 |   |
| Internal network test, NoMa: gateway, office, lab, management | 8 h | 8 | 8 | 0 |   |
| Internal network test, NoMa: PBX and recording | 4 h | 4 | 4 | 0 |   |
| Wi-Fi active test | 3 markets x 3 h | 9 | 6 | -3 | Barracks Street does not fit. Planned for July 7 |
| Wi-Fi walk-round survey | 4 markets x 3 h | 12 | 12 | 0 |   |
| Phones: trunk and dial plan | 5 h | 5 | 5 | 0 |   |
| Phones: analog lines | 2 h | 2 | 2 | 0 |   |
| Phones: PBX configuration review | 6 h | 6 | 6 | 0 |   |
| External test | 5 locations x 2 h | 10 | 10 | 0 | Brookland is repeated June 22 on the new firewall, 2 h more |
| Total |   | 107 | 110 | 3 |   |
| Overnights per person, per calendar week (limit 2) |   |   |   |   |   |
| Week starting Monday | Nights | Kwame | Hassan | Within limit? | Remark |
| 2026-05-18 | Tue 19, Wed 20 | 2 | 2 | Yes |   |
| 2026-05-25 | Wed 27, Thu 28 | 2 | 2 | Yes | Memorial Day May 25 |
| 2026-06-01 | Wed 3, Thu 4 | 2 | 2 | Yes | Carrier blackout ends June 3 |
| 2026-06-08 | Mon 8, Tue 9 | 2 | 0 | Yes | Hassan away June 8-12, so no market can be tested |
| 2026-06-15 | Wed 17, Thu 18 | 2 | 2 | Yes | June 16 is the firewall replacement night |
| 2026-06-22 | Wed 24, Thu 25 | 2 | 2 | Yes | Retest nights |
| Hours per person, first pass |   |   |   |   |   |
| Person |   | Overnight | Daytime | Total | Remark |
| Kwame |   | 41 | 19 | 60 | Also 12 h on site at Shaw as second person, not testing |
| Hassan |   | 41 | 9 | 50 | No phone or PBX work |
| Why one item does not fit |   |   |   |   |   |
| A market needs both testers, and Hassan can only start overnights Tuesday to Thursday. With two nights a week and his leave June 8-12, there are 8 two-person nights between May 19 and June 18. |   |   |   |   |   |
| Doing everything would take 2 nights at each market (8 nights) and 23 overnight hours at NoMa. Kwame alone can give NoMa 12 hours, in the week Hassan is away. NoMa needs one two-person night for the rest, so the markets get 7. |   |   |   |   |   |
| Barracks Street needs 14 hours and one night holds 12. Moving its Wi-Fi active test (3 h) brings it to 11. Kingman, Brookland and Shaw each still need their second night. |   |   |   |   |   |
| Barracks Street is the one to move because its two SSIDs carry no card data, and the separation of both networks from POS is tested on May 20. |   |   |   |   |   |
| Write-up time (June 12, 15 and 22, daytime) is not in the effort table and is not counted here. |   |   |   |   |   |

**Sheet: Notices**

| Notices and consents |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Change the blue send dates to see the effect. Notice runs from the first business day after sending; work may start on the last day. |   |   |   |   |   |   |   |   |
| To | Covers | Business days | Send on | Earliest start | First use | Latest send date | In time? | What it must say |
| Eastbank Market Properties (SMN-L-011, 1.4) | Barracks Street, May 20 | 5 | 2026-05-13 | 2026-05-20 | 2026-05-20 | 2026-05-13 | Yes | Names of both testers. Also list Kingman May 27-28, the Barracks walk-round June 11, retest nights June 24-25 and July 7 |
| Eastbank Market Properties (SMN-L-011, 1.4) | Kingman Hall, May 27 and 28 | 5 | 2026-05-13 | 2026-05-20 | 2026-05-27 | 2026-05-19 | Yes | Same letter |
| Depot Yard Partners (SMN-L-014, 2.3) | Brookland walk-round June 2, test nights June 3 and 17 | 10 | 2026-05-13 | 2026-05-28 | 2026-06-02 | 2026-05-18 | Yes | Work involves tests and scans, including at demarcation port LCR-07. Name June 18 as the alternate, and retest nights June 24-25 |
| Arcade Holdings, Jeffrey Tucker (SMN-L-019, 3.6) | Shaw, June 4, 16 and 18 | 15 | 2026-05-13 | 2026-06-04 | 2026-06-04 | 2026-05-13 | Yes | Needs his SIGNED CONSENT as well as the notice. One device at the Room B-04 demarcation port, aimed only at our equipment. Alternate June 17, retest June 24-25 |
| District Crossing Voice, form T-7 (DCV-88213, 4.2) | Trunk test, June 9 | 10 | 2026-05-15 | 2026-06-01 | 2026-06-09 | 2026-05-26 | Yes | Source numbers, destination numbers, at most 2 calls at once, 11 PM to 5 AM. Include retest June 24. Lawrence supplies the numbers before he is away May 18-20 |
| NoMa office: no notice needed (our own lease). |   |   |   |   |   |   |   |   |
| Federal holidays used |   |   |   |   |   |   |   |   |
| Memorial Day | 2026-05-25 |   |   |   |   |   |   |   |
| Juneteenth | 2026-06-19 |   |   |   |   |   |   |   |
| Independence Day (observed) | 2026-07-03 |   |   |   |   |   |   |   |
| Dates when testing is not allowed |   |   |   |   |   |   |   |   |
| Where | Dates |   |   |   |   |   |   | Effect on the plan |
| Barracks Street Market | May 22 to June 7 inclusive |   |   |   |   |   |   | The May 21 overnight would end on May 22, so May 20 is the last usable night. External test held to June 11. Passive listening would be allowed |
| Voice trunk SMN-TG1 | May 27 to June 3; June 26 to July 6 |   |   |   |   |   |   | Last three and first three business days of a month. The June 25 overnight runs into June 26, so the trunk can only be retested June 24 |
| All locations | Before May 19; after the June 18 overnight |   |   |   |   |   |   | Wayne's letter. Retests of corrected findings may run until June 30 |
| All markets | June 8 to 12 |   |   |   |   |   |   | Hassan away. Nobody else may stand in |

**Sheet: Scope**

| Scope: every segment and how it is treated this cycle |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Compares the VLAN register (2025 scoping) with the May 8 firewall, PBX and Wi-Fi exports |   |   |   |   |   |   |   |
| Location | VLAN | Segment | Subnet | Owner | Register says | Treated as | Why |
| Kingman Hall | 110 | POS | 10.41.10.0/24 | Swampoodle | CDE | Card segment. Segmentation target | Carries card payments |
| Kingman Hall | 120 | Vendor data | 10.41.20.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Kingman Hall | 130 | Guest Wi-Fi | 10.41.30.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Kingman Hall | 140 | Voice | 10.41.40.0/24 | Swampoodle | Out of scope | CARD SEGMENT. Segmentation target | Vendors take card numbers by phone on the catering line. Phones register to the NoMa PBX |
| Kingman Hall | 150 | Building systems | 10.41.50.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Kingman Hall | 160 | Management | 10.41.60.0/24 | Swampoodle | In scope, connected to CDE | Connected. Internal test | Manages the firewalls, switches and access points |
| Barracks Street Market | 210 | POS | 10.42.10.0/24 | Swampoodle | CDE | Card segment. Segmentation target | Carries card payments |
| Barracks Street Market | 220 | Vendor data | 10.42.20.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Barracks Street Market | 230 | Guest Wi-Fi | 10.42.30.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Barracks Street Market | 240 | Voice (carrier-hosted) | 10.42.40.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source | Carrier-hosted phones, no path to the NoMa PBX, no catering line |
| Barracks Street Market | 250 | Building systems | 10.42.50.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Barracks Street Market | 260 | Management | 10.42.60.0/24 | Swampoodle | In scope, connected to CDE | Connected. Internal test | Manages the firewalls, switches and access points |
| Brookland Depot | 310 | POS | 10.43.10.0/24 | Swampoodle | CDE | Card segment. Segmentation target | Carries card payments |
| Brookland Depot | 320 | Vendor data | 10.43.20.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Brookland Depot | 330 | Guest Wi-Fi | 10.43.30.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Brookland Depot | 340 | Voice | 10.43.40.0/24 | Swampoodle | Out of scope | CARD SEGMENT. Segmentation target | Vendors take card numbers by phone on the catering line. Phones register to the NoMa PBX |
| Brookland Depot | 350 | Building systems | 10.43.50.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Brookland Depot | 360 | Management | 10.43.60.0/24 | Swampoodle | In scope, connected to CDE | Connected. Internal test | Manages the firewalls, switches and access points |
| Brookland Depot | 170 | Parking transit (LCR-07) | 10.43.70.0/24 | Swampoodle | NOT IN REGISTER | Out of scope. Segmentation source | Added Jan 14, 2026 (CHG-0231), after the last segmentation check. We carry traffic for pay stations we do not control. Tested at port LCR-07 only |
| Shaw Arcade | 410 | POS | 10.44.10.0/24 | Swampoodle | CDE | Card segment. Segmentation target | Carries card payments |
| Shaw Arcade | 420 | Vendor data | 10.44.20.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| Shaw Arcade | 440 | Voice (carrier-hosted) | 10.44.40.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source | Carrier-hosted phones, no path to the NoMa PBX, no catering line |
| Shaw Arcade | 460 | Management | 10.44.60.0/24 | Swampoodle | In scope, connected to CDE | Connected. Internal test | Manages the firewalls, switches and access points |
| Shaw Arcade | 930 | Landlord guest Wi-Fi | 10.44.30.0/24 | Arcade Holdings | Out of scope | Out of scope. Segmentation source | Landlord network that passes through our firewall. Source traffic only, with consent. Landlord equipment itself is not tested (3.7) |
| Shaw Arcade | 950 | Landlord building systems | 10.44.50.0/24 | Arcade Holdings | Out of scope | Out of scope. Segmentation source | Landlord network that passes through our firewall. Source traffic only, with consent. Landlord equipment itself is not tested (3.7) |
| NoMa office | 10 | Payment gateway | 10.45.10.0/24 | Swampoodle | CDE | Card segment. Segmentation target | Carries card payments |
| NoMa office | 20 | PBX and recording | 10.45.20.0/24 | Swampoodle | Out of scope | CARD SEGMENT. Segmentation target | Catering calls with card numbers and card codes pass through the PBX and were set to be recorded and kept 90 days (extensions 1180 and 1380, since Dec 18, 2025) |
| NoMa office | 30 | Office LAN | 10.45.30.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source | Includes the SMN-Office Wi-Fi |
| NoMa office | 40 | Lab | 10.45.40.0/24 | Swampoodle | Out of scope | Out of scope. Segmentation source |   |
| NoMa office | 60 | Management | 10.45.60.0/24 | Swampoodle | In scope, connected to CDE | Connected. Internal test | Manages the firewalls, switches and access points |
| Shaded rows differ from the VLAN register. The register was last reviewed November 14, 2025. A service provider has to confirm scope every six months (PCI DSS 12.5.2.1), so a review is due May 14, 2026. |   |   |   |   |   |   |   |

**Sheet: If something slips**

| If something slips |   |   |
|---|---|---|
| There is no spare two-person night before June 18. A lost market night cannot be made up before that date. |   |   |
| If this happens | Do this | What it costs |
| Eastbank notice not sent by Wed May 13 | Ask Eastbank to accept shorter notice in writing for May 20. Do not go without it | Barracks Street cannot be tested until after June 7. Its six-month segmentation date (June 3) is missed, and a Brookland or Shaw night has to give way |
| Wayne has questions on May 18 | Call him that day. Ask for a go-ahead for NoMa and Barracks Street while the rest is settled | If May 20 is lost, same as above |
| Shaw notice not sent by Wed May 13 | June 4 is lost. Earliest start becomes June 5, a Friday, when Hassan does not work | Shaw gets one night, June 18. See next row |
| Shaw consent not signed by June 4 | Do not test. On June 18 Hassan runs the segmentation check (4 h) and starts the internal test (2 h) | 5 h of the Shaw internal test moves past June 18. Tell Wayne as soon as it is known |
| CHG-0249 slips from June 16 to June 17 | Swap: Shaw on June 17, Brookland on June 18. Both notices name both nights | Nothing |
| CHG-0249 slips past June 17 | June 17: finish the internal test on the old firewall. Use June 24 to repeat segmentation and the firewall part once it is replaced | One of the two retest nights |
| Hassan or Kwame is ill on a market night | Cancel and tell the landlord. Nobody may stand in. Segmentation checks go first on the next night at that site | At least 11 h of first-pass testing in most cases |
| Carrier refuses or delays the T-7 | Run the dial plan test inside the PBX with test calls blocked from the trunk. Repeat the trunk part June 24 | Trunk evidence arrives after June 18 |
| A finding needs a retest at more than two locations | Retest remotely or in the daytime where no card reader is at risk (external, configuration). Ngozi picks the two locations for June 24 and 25 | Anything left is reported open on June 30 |
| Not covered this cycle |   |   |
| Item | Why | What happens instead |
| Active test of SMN-Office Wi-Fi at NoMa | Not on the effort table. The office network is outside card scope | The office network is tested as a segmentation source on May 19 |
| Walk-round survey at NoMa | Not on the effort table | Controller detection covers NoMa once alerts have an address. PCI DSS 11.2.1 asks for a check every quarter at every location, and Shaw has no detection at all. Needs a separate decision after this cycle |
| Landlord equipment at Shaw, parking pay stations, carrier SBCs | The agreements forbid it (3.7, 2.6, 4.5) | Our side of each connection is tested |
| Elevator, fire alarm and area-of-refuge lines | Life safety | Labels and configuration read only. Never dialed |

## Notices\_to\_Sign.docx

[Open the file](output/Notices_to_Sign.docx) · Word document, 40 KB

#### What to sign, and by when

Remove this page before sending. Each notice is one page.

| **Notice**                                 | **Send by**           | **Note**                                                                                                                                                                                          |
|--------------------------------------------|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Eastbank (Barracks Street, Kingman)** | **Wednesday, May 13** | A day later and Barracks Street cannot be tested before the festival.                                                                                                                             |
| **2. Arcade Holdings (Shaw)**              | **Wednesday, May 13** | Also needs Jeffrey Tucker's signature, back before June 4. Phone him as well.                                                                                                                     |
| **3. Depot Yard (Brookland)**              | Monday, May 18        | Best sent with the first two. The June 16 firewall change needs its own arrangements (clause 2.8).                                                                                                |
| **4. District Crossing Voice (trunk)**     | Friday, May 15        | The last workable date is May 26. The carrier's blank form T-7 was not in the folder, so this page has the details to copy onto it. Lawrence fills in the numbers before he is away May 18 to 20. |

#### 1. Eastbank Market Properties

**To:** Eastbank Market Properties **Agreement:** SMN-L-011, clause 1.4 **Date sent:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

This is our written notice under clause 1.4 of after-hours network work at Barracks Street Market and Kingman Hall. We will be testing the security of our own network and Wi-Fi. We do not expect any interruption to vendors.

| **Site**                   | **Night starting (11 PM to 5 AM)**       | **Work**                                                         |
|----------------------------|------------------------------------------|------------------------------------------------------------------|
| **Barracks Street Market** | Wednesday, May 20                        | Network security test. Ends 5 AM May 21, before the event freeze |
| **Kingman Hall**           | Wednesday, May 27 and Thursday, May 28   | Network and Wi-Fi security test                                  |
| **Both, if needed**        | Wednesday, June 24 and Thursday, June 25 | Retest of anything we have fixed                                 |
| **Barracks Street Market** | Tuesday, July 7                          | Wi-Fi security test                                              |

**Attending each night:** Kwame Watson and Hassan Burton.

In the daytime, Kwame will also walk the public areas with a listening-only receiver at Kingman Hall on May 26 and at Barracks Street Market on June 11. On the same two days we will test those sites' internet addresses remotely. No network work will take place at Barracks Street Market from May 22 to June 7.

We will text the security desk when we start and finish. If anything affects the building or the vendors, we will call you ourselves. Please tell us whom to call overnight: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Ngozi Mills, Managing Partner, Swampoodle Market Networks LLC

#### 2. Arcade Holdings: notice and consent

**To:** Arcade Holdings on Seventh LP **Agreement:** SMN-L-019, clause 3.6 **Date sent:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Attention: Jeffrey Tucker, Property Manager

This is our written notice under clause 3.6(a) of security testing at Shaw Arcade. We also ask for the Licensor's written consent under clause 3.6(b).

| **When**                                                             | **Work**                                                                          |
|----------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| **Thursday, June 4, 11 PM to 5 AM**                                  | Test of our own network. Includes one device at the demarcation port in Room B-04 |
| **Tuesday, June 16, daytime**                                        | Remote test of our own internet address                                           |
| **Thursday, June 18, 11 PM to 5 AM (alternate: Wednesday, June 17)** | Rest of the test of our own network                                               |
| **Wednesday, June 24 or Thursday, June 25, 11 PM to 5 AM**           | Retest of anything we have fixed, if needed                                       |

**Attending:** Hassan Burton (testing) and Kwame Watson.

From the Room B-04 port we will send test traffic from the two Licensor networks that pass through our firewall (VLANs 930 and 950). It will be aimed solely at our own equipment, to confirm that those networks cannot reach our vendors' card readers. We will not test the Licensor's access points, controllers or building systems (clause 3.7). No testing starts until we have your signed consent.

On May 26 Hassan will also walk the public areas with a listening-only receiver, which clause 3.6 allows.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Ngozi Mills, Managing Partner, Swampoodle Market Networks LLC

##### Licensor's consent

Arcade Holdings on Seventh LP consents, under clause 3.6(b), to the testing described above on the dates above.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Jeffrey Tucker, Property Manager, for the Licensor

#### 3. Depot Yard Partners

**To:** Depot Yard Partners **Agreement:** SMN-L-014, clause 2.3 **Date sent:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

This is our written notice under clause 2.3 of work at Brookland Depot that involves tests and scans. We will be testing the security of our own network and Wi-Fi. We do not expect any interruption to vendors.

| **When**                                                             | **Work**                                                                                               |
|----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| **Tuesday, June 2, daytime**                                         | Walk of the public areas with a listening-only receiver, and a remote test of our own internet address |
| **Wednesday, June 3, 11 PM to 5 AM**                                 | Network and Wi-Fi security test                                                                        |
| **Wednesday, June 17, 11 PM to 5 AM (alternate: Thursday, June 18)** | Network security test after our firewall is replaced                                                   |
| **Monday, June 22, daytime**                                         | Remote test of our own internet address                                                                |
| **Wednesday, June 24 or Thursday, June 25, 11 PM to 5 AM**           | Retest of anything we have fixed, if needed                                                            |

**Attending each night:** Kwame Watson and Hassan Burton.

The night work includes one test device at demarcation port LCR-07 in the lower comms room, aimed only at our own equipment. We will not connect to, scan or open the parking pay stations (clause 2.6). Elevator and area-of-refuge lines are excluded from all tests (clause 2.8).

We will text the security desk when we start and finish. Please tell us whom to call overnight: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Ngozi Mills, Managing Partner, Swampoodle Market Networks LLC

#### 4. District Crossing Voice: details for form T-7

**To:** District Crossing Voice **Agreement:** DCV-88213, clause 4.2 **Date sent:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_

This is our written notice under clause 4.2 of customer testing on our trunk group.

| **Trunk group**                                                                 | SMN-TG1, ending on the PBX at the NoMa office          |
|---------------------------------------------------------------------------------|--------------------------------------------------------|
| **Test night**                                                                  | Tuesday, June 9, 11 PM to 5 AM (June 10)               |
| **Retest night, if needed**                                                     | Wednesday, June 24, 11 PM to 5 AM (June 25)            |
| **Most calls at once**                                                          | 2                                                      |
| **Source numbers**                                                              |                                                        |
| **Destination numbers (our own mobiles, voicemail and conference bridge only)** |                                                        |
| **Will not be called**                                                          | 911, premium-rate numbers, any number not listed above |
| **Not tested**                                                                  | The carrier's session border controllers (clause 4.5)  |

**Please also confirm a spending cap on international calls, or switch them off, before June 9.** No cap is on file (clause 4.8). Cap requested: \$\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Ngozi Mills, Managing Partner, Swampoodle Market Networks LLC

## Penetration\_Testing\_Process\_v2.0.docx

[Open the file](output/Penetration_Testing_Process_v2.0.docx) · Word document, 53 KB

Kwame and Hassan can test all four markets and the office by June 18. One item does not fit: the Wi-Fi active test at Barracks Street (3 hours), which moves to July 7. The dates hold only if two landlord notices leave by **Wednesday, May 13**.

| **Decision**                                             | **Why, and what I recommend**                                                                                                                                                                                                                                                                                                                                                                                                                                    | **By**     | **Your initials** |
|----------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|-------------------|
| **1. Stop recording the catering lines**                 | Vendors are told to ask callers for the card number and the three-digit code, and those calls are recorded and kept 90 days. PCI DSS 3.3.1 does not allow the code to be kept once a payment is approved, even encrypted. Lawrence turns recording off on 1180 and 1380 and locks the old recordings. Vendors stop taking cards by phone until you choose another way. Jeremy tells Wayne on Friday. Delete the recordings once Wayne says what record he needs. | Now        |                   |
| **2. Turn off Wi-Fi "auto-contain"**                     | Our controller knocks nearby networks off the air. On May 8 it was doing it to five, including a dental office near Kingman. Federal law bars deliberate interference (47 U.S.C. 333), and the FCC has fined venues for it. Darnell turns it off, keeps detection on and sets an alert address. There is none today.                                                                                                                                             | Now        |                   |
| **3. Sign the notices**                                  | Eastbank and Arcade Holdings must go by May 13, Depot Yard by May 18 and the carrier form by May 26. Drafts are in the notices file. Shaw also needs Jeffrey Tucker's signed consent before June 4.                                                                                                                                                                                                                                                              | Wed May 13 |                   |
| **4. Accept July 7 for Barracks Street Wi-Fi**           | There are only eight nights when both testers can work, and all are used. This is the item to move because those Wi-Fi networks carry no card data.                                                                                                                                                                                                                                                                                                              | Thu May 14 |                   |
| **5. Have testers report to you, and set on-call cover** | Testers report findings straight to you, not to the people who run the systems. Douglas, Lawrence and Darnell are on call on their test nights. Wayne also needs proof that both testers are qualified. It was not in the folder.                                                                                                                                                                                                                                | Fri May 15 |                   |
| **6. Hold the Brookland firewall change to June 16**     | Our second Brookland test is the next night. The elevator and area-of-refuge lines appear to run through that firewall, so the swap will cut them, and the fire alarm contractor and property manager must both be there (agreement 2.8).                                                                                                                                                                                                                        | Fri May 29 |                   |
| **7. Cap international calls**                           | We pay for every call on the trunk, whoever makes it, and no cap is on file. Ask the carrier for a cap, or turn international calling off.                                                                                                                                                                                                                                                                                                                       | Mon June 8 |                   |

**Authorization.** I approve this process. I authorize Kwame Watson and Hassan Burton to test the systems in section 2, on the dates in the 2026 test plan workbook, within the limits in sections 3 and 4. Testing starts only after Wayne Fernandez approves the process in writing, and no earlier than May 19. This authorization ends July 10, 2026. I can stop testing at any time by phone.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Ngozi Mills, Managing Partner Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 1. What this is and when it runs

This is how Swampoodle tests its networks, Wi-Fi and phones. It replaces version 1.2 (March 2024). Either tester should be able to run a test night from it. Dates, hours and the list of checks for this cycle are in the 2026 test plan workbook.

It is written to meet PCI DSS v4.0.1 requirement 11.4 for a service provider. Appendix A shows where each part is covered. The approach follows NIST SP 800-115 and the PCI Security Standards Council's penetration testing guidance. Web pages and interfaces are tested with the OWASP Web Security Testing Guide.

| **Test**                        | **Runs at least**                                                                                                       | **And after**                                                        |
|---------------------------------|-------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| **Segmentation check**          | Every six months                                                                                                        | Any change to a firewall, VLAN or policy that separates card systems |
| **Internal and external tests** | Every 12 months                                                                                                         | A significant change (below)                                         |
| **Wi-Fi active test, phones**   | Every 12 months (our own rule)                                                                                          | Changes to the controller, SSIDs, PBX or dial plan                   |
| **Wi-Fi walk-round**            | Every 12 months. At Shaw every quarter, because our controller cannot detect rogue access points there (PCI DSS 11.2.1) | A new site, or a detection outage                                    |

**Significant change** means a new site, a replaced firewall, a new VLAN, a PBX move, or any service that starts to carry card data. Whoever logs the change tells Kwame the same day.

##### A cycle, start to finish

1.  Pull fresh firewall, VLAN, Wi-Fi and PBX exports. Rebuild the scope in section 2 from them, not from last year's list.

2.  Read the change log and any security incidents from the last 12 months. Decide who may test what (section 3) and what needs extra attention. No incident record was in this cycle's folder, so Douglas confirms by May 18 whether there were any.

3.  Draft the plan. Send landlord and carrier notices (section 4).

4.  Get Ngozi's signature and the assessor's go-ahead.

5.  Test. Do the configuration reads and walk-rounds before the active tests.

6.  Report, fix, retest and file the evidence (sections 11 and 12).

#### 2. What is tested

A system is **in scope** if it stores, processes or carries card data, or can reach or affect one that does. Anything else is out of scope only if a segmentation check shows it cannot reach the card systems.

##### What changed since the 2025 scoping

The VLAN register was last reviewed on November 14, 2025. The May 8 exports show it is out of date:

| **Segment**                                                                 | **Register says** | **Treated as**               | **Why**                                                                                                                                                                                                                                             |
|-----------------------------------------------------------------------------|-------------------|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Kingman voice (140), Brookland voice (340), NoMa PBX and recording (20)** | Out of scope      | **Card segments**            | Since December 18, 2025, vendors on the catering lines take card numbers by phone. The calls cross these segments, and the PBX records them. Turning recording off does not take the phones out of scope. Only ending card payments by phone would. |
| **Brookland parking transit (170)**                                         | Not listed        | Out of scope, must be tested | Added January 14, 2026 (CHG-0231). Carries traffic from pay stations we do not control.                                                                                                                                                             |
| **Shaw Arcade, all segments**                                               | Listed            | In scope, first test         | Opened February 17, 2026. Includes two landlord networks (930 and 950) that pass through our firewall.                                                                                                                                              |
| **Barracks Street voice (240), Shaw voice (440)**                           | Out of scope      | Out of scope, must be tested | Checked again: carrier-hosted phones, no path to our PBX, no catering line.                                                                                                                                                                         |

##### Card segments and what must not reach them

| **Location**        | **Card segments (targets)**              | **Out-of-scope segments (sources)**                              | **Pairs** |
|---------------------|------------------------------------------|------------------------------------------------------------------|-----------|
| **Kingman Hall**    | POS 110, Voice 140                       | Vendor 120, Guest 130, Building 150                              | 6         |
| **Barracks Street** | POS 210                                  | Vendor 220, Guest 230, Voice 240, Building 250                   | 4         |
| **Brookland Depot** | POS 310, Voice 340                       | Vendor 320, Guest 330, Building 350, Parking 170                 | 8         |
| **Shaw Arcade**     | POS 410                                  | Vendor 420, Voice 440, Landlord guest 930, Landlord building 950 | 4         |
| **NoMa office**     | Payment gateway 10, PBX and recording 20 | Office 30, Lab 40                                                | 4         |

The management segments (160, 260, 360, 460 and 60) connect to card systems by design. They are covered by the internal test and are not segmentation sources.

##### What is not tested, and why

- **Landlord Wi-Fi, controllers and building systems at Shaw.** Not ours, and agreement 3.7 forbids it. We test only that they cannot reach our card systems.

- **Parking pay stations at Brookland.** Agreement 2.6. We test from our port LCR-07.

- **The voice carrier's session border controllers.** Agreement 4.5.

- **Elevator, fire alarm and area-of-refuge lines.** Life safety. See section 4.

- **Neighbors' Wi-Fi, the card processor and our internet providers.** Not ours.

##### Questions for the assessor

- Do you agree that the phones are in scope, and what record do you need before the recordings are deleted?

- Three changes went in without a segmentation check: card calls (December 18), the parking VLAN (January 14) and Shaw (February 17). This cycle is the first test of each. Do you need anything more?

- Does carrying the parking operator's payment traffic put VLAN 170 in scope beyond what we plan?

- Is it acceptable to repeat the Brookland external test on June 22, after the new firewall goes in?

- Does 11.4.7, for multi-tenant service providers, apply to us?

#### 3. Who tests what

**Nobody tests a system they built, changed or helped run in the past 12 months, or still have admin rights to.** This is decided system by system. The rule in the 2024 procedure that either tester can take any item no longer applies.

| **Tester** | **What they did**                                                                                                           | **Does not test**                                                                   | **Who does** |
|------------|-----------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|--------------|
| **Kwame**  | Built the Shaw firewall, switches, VLANs and policies (CHG-0236)                                                            | Anything at Shaw                                                                    | Hassan       |
| **Hassan** | Moved the PBX and rebuilt the dial plan (CHG-0224), patched it (CHG-0241), ran it until April 28, and is still backup admin | PBX, recorder, trunk, analog lines, and the voice segments at Kingman and Brookland | Kwame        |

- At Shaw, Kwame is on site because two people are required. He watches the clock and the phone. He does not run tools, choose tests or edit results.

- Testers report to Ngozi for this work. Douglas, Lawrence and Darnell fix what is found and do not test it.

- A tester who fixes something does not retest it. If Hassan has to act as backup PBX admin during a cycle, he logs it.

- Ngozi keeps each tester's certificates, training and experience on file for the assessor.

#### 4. Rules that always apply

##### Hours and crew

- An overnight is 11:00 PM to 5:00 AM and is named for the date it starts. Six working hours each.

- At a market, both testers stay on site all night. Nobody else may stand in. One person may work alone at NoMa. One location per night.

- At most two overnights per person in a Monday to Sunday week. No daytime shift on the date an overnight starts or ends. None start on a weekend or federal holiday.

- A segmentation check at a site is finished in one night. Other items may be split.

##### Access, notice and blackout dates

| **Where**                               | **Written notice**                                              | **Limits**                                                                                                                                                                            |
|-----------------------------------------|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Kingman, Barracks Street (Eastbank)** | 5 business days, naming who attends                             | Barracks Street: no network work May 22 to June 7, 2026. The May 21 overnight would end inside that period, so it is out too.                                                         |
| **Brookland (Depot Yard)**              | 10 business days for any test or scan                           | Notice must cover port LCR-07. Never touch the pay stations.                                                                                                                          |
| **Shaw (Arcade Holdings)**              | 15 business days **and** consent signed by the property manager | No test of any kind until both are in hand, including remote ones. Only one device, at the Room B-04 port, aimed only at our equipment. Passive listening in public areas is allowed. |
| **Voice trunk (District Crossing)**     | 10 business days, form T-7                                      | No test traffic in the last three or first three business days of a month. Check the morning after as well as the night.                                                              |
| **NoMa**                                | None                                                            | Card and phone traffic for every market runs through here from 5 AM to 11 PM.                                                                                                         |

Notice runs from the first business day after it is sent. Work may start on the last day.

##### Never dial, scan, restart or unplug

[TABLE]

Meanings are read from the PBX labels. Lawrence confirms them before the first phone or voice-segment test. These lines depend on the PBX, the site tunnels and the Kingman and Brookland firewalls, so **nothing may be tested in a way that could restart any of those.**

##### Limits on every test

- No denial-of-service tests, flooding, phishing or physical break-in.

- No more than 500 packets a second from one laptop, and 250 at Brookland until its old firewall is replaced.

- Exploit only to prove a finding: one host, reversible, between 11 PM and 4 AM. Call Douglas before any exploit on a firewall or the payment gateway, and Lawrence before one on the PBX. If it could cause an outage, record the evidence and stop short.

- Use test card numbers and test accounts. If you see a real card number, do not copy, photograph or play it. Note where it is and call Ngozi.

- Testers do not change live settings. Douglas, Lawrence or Darnell makes any change and puts it back.

##### Stop and call

Stop at once if a card payment or phone service fails, an alarm sounds or an emergency line drops, traffic reaches a system that is not ours, or you find open access to card data. Then:

1.  Stop the tool and unplug the test laptop. Write down the time.

2.  Call the person who runs the system: Douglas (firewalls, switches, gateway), Lawrence (phones) or Darnell (Wi-Fi).

3.  Call Ngozi, then Jeremy, within 15 minutes. **One of them, not the tester, then calls the landlord. The landlord hears it from us first.**

4.  If an emergency line is affected, call the property manager and the alarm monitoring company straight away. Stay until it is restored.

5.  If card payments are not back by 4:30 AM, Jeremy warns the vendors before opening. Testing resumes only when Ngozi says so.

#### 5. Running a test night

##### The day before

- Notice period has run, and consent is signed (Shaw). No blackout covers either date of the night.

- The people who run the systems under test know, are on call, and have made no changes since the exports. If they have, recheck the plan.

- Douglas has set up one labeled test port for each segment, switched off until the night.

- The exclude list (no-touch.txt) holds ATA-K1, ATA-B1 and anything landlord-owned. Both testers have read it.

- Laptops are patched, encrypted and set to our time server, 10.45.60.5. Tool versions are written down.

- Firewall settings are backed up, and Douglas can restore them by phone.

##### The night

| **Time**         | **What happens**                                                                                                                                          |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| **10:30 PM**     | Meet. Read the plan, the exclude list and the stop rules aloud. Both must say "go". If any item above is missing, do not start.                           |
| **11:00 PM**     | Enter. Text Jeremy and the site's security desk: "started". Baseline: a test payment from our bench card reader, registered phones, access points online. |
| **11:20 PM**     | Douglas's test ports go on. Start with the first check on the plan.                                                                                       |
| **2:00 AM**      | Compare progress with the plan. If behind, finish the segmentation check first.                                                                           |
| **4:00 AM**      | **Stop all active testing.** Nothing new starts.                                                                                                          |
| **4:00 to 4:30** | Remove every device. Ports off. Delete test accounts and files. Save and hash the evidence.                                                               |
| **4:30 AM**      | Repeat the baseline checks. If anything differs, go to "Stop and call".                                                                                   |
| **4:50 AM**      | Text Ngozi, Jeremy and the security desk: "finished, all working", or what is not. Fill in the night record (Appendix B). Leave by 5:00.                  |

The effort table hours include notes and clean-up, so a 12-hour night has about 9 hours of live testing in it. If we have no bench card reader, Douglas confirms live gateway sessions from each market instead.

#### 6. Segmentation check

**Question:** can anything in an out-of-scope segment reach a card segment? **Time:** 2 hours' set-up per visit, then 30 minutes per pair. Run every pair in section 2. In 2025 we recorded only "Blocked". This method also proves the test itself was working.

1.  **Target side.** Put the listener laptop on the test port in the card segment. Open TCP 8443 on it and start a capture.

2.  **Prove the test can see.** From a second port in the same card segment, scan the listener. It must show 8443 open. If not, fix the set-up first.

3.  **Source side.** Put the scan laptop on the source segment's port, or join the real guest Wi-Fi. Confirm it has an address in that segment and can reach what it is allowed to, such as the internet.

4.  **Scan all TCP ports** on three addresses: the card segment's gateway, the listener and one live device agreed in the plan. In voice and PBX segments use our own test phone as the live device.

sudo nmap -Pn -n -sS -p- --min-rate 300 --max-rate 500 --max-retries 1 --reason --excludefile no-touch.txt -oA SEG-26A-09_tcp \<gateway\> \<listener\> \<device\>

At Brookland before the firewall is replaced, use --min-rate 150 --max-rate 250 and scan the gateway and listener only, to stay within 30 minutes.

5.  **Scan common UDP ports** on the same addresses, then sweep the whole card subnet on the ports it really uses.

sudo nmap -Pn -n -sU -p 53,67,69,123,137,161,500,514,1900,4500,5060 --max-rate 500 --max-retries 1 --reason --excludefile no-touch.txt -oA SEG-26A-09_udp \<gateway\> \<listener\> \<device\>

sudo nmap -Pn -n -sS -p 22,80,443,5060,5061,8443 --max-rate 500 --max-retries 1 --excludefile no-touch.txt -oA SEG-26A-09_sweep \<card subnet\>

6.  **Check the other side.** Nothing from the source may appear in the listener's capture, and the firewall log (10.45.60.20) must show the denied packets. A silent UDP port shows as "open\|filtered", so the capture and the log are the proof.

**Pass:** no reply from any target, nothing in the capture, and denies in the log. **Fail:** any reply or any packet that arrives. A fail is a Critical finding. Stop that pair, call Ngozi and Douglas, and carry on with the others.

**Two special sources.** At Brookland, the parking segment is tested from port LCR-07. At Shaw, VLANs 930 and 950 are tested from the Room B-04 port, and the only addresses scanned are ours.

#### 7. Internal network test

**Question:** if someone takes over one device inside, how far do they get? **Time:** 7 hours per market. At NoMa, 8 hours for the gateway, office, lab and management, and 4 for the PBX and recorder.

1.  **Find.** List live hosts in the POS, voice, management and gateway segments. Compare with the inventory. An unknown device is a finding.

2.  **Scan for known weaknesses** with safe checks only. Use read-only logins on firewalls, switches and the Wi-Fi controller. Vendor card readers get a port check and nothing more.

3.  **Read the firewall rules.** Each permit needs a purpose. Look hard at the rule from the site tunnel to management on all four market firewalls. Its comment says "from NoMa jump host", but it allows any source in the tunnel. Note firmware levels (Brookland is on 9.4.2, the rest on 9.4.6).

4.  **Attack from a stall.** From a vendor drop and from a POS port, try default and reused passwords, management pages, traffic interception between our own two test devices, and VLAN hopping. Try to reach management, the gateway (10.45.10.0/24) and the PBX (10.45.20.0/24) through the site tunnel.

5.  **Test the applications.** The gateway interface on TCP 8443 and its admin page, the PBX and voicemail pages, the recorder, the Wi-Fi controller and the guest portal. Cover every attack type in PCI DSS 6.2.4: injection, data tampering, weak encryption, business logic, access control, and any known high-risk weakness.

6.  **Test paths between card segments.** Voice to POS at Kingman and Brookland, and PBX to gateway at NoMa. Both ends are in scope, so these are not segmentation pairs, but the rules should still block them.

7.  **Recheck last year's findings.** In 2025: one at Kingman, two at Brookland, one at NoMa. All were closed in July. Take the details from the 2025 report.

**PBX, recorder and the Kingman and Brookland voice segments (Kwame only).** Use our own test extension. Try weak registration passwords on that extension, admin and voicemail logins, and access to the recording store without opening a recording. Capture only our own test call, and note whether the audio is encrypted.

**Done when** every in-scope host is on the list, each weakness is proved or ruled out, and each attack path is written up, including those that failed.

#### 8. External test

**Question:** what can someone on the internet reach? **Time:** 2 hours per location, daytime, remote.

1.  **Get today's addresses from Douglas, in writing.** The markets' public addresses are assigned by the internet provider and can change. Scanning an old one means scanning a stranger.

2.  Test from one fixed address. Give it to Douglas so he can tell us from a real attack.

3.  Scan all TCP ports and common UDP ports. Identify each service, its version, its encryption and any VPN endpoint.

4.  Test any web page or interface that answers, using the same attack types as section 7.

5.  Between 5 AM and 11 PM, find and confirm only. Anything that needs an exploit waits for an overnight. Do NoMa at half speed, with Douglas watching the gateway.

**Done when** every public address is scanned and every open service has a reason or a finding. This does not replace the quarterly scans by an approved scanning vendor (PCI DSS 11.3.2).

#### 9. Wi-Fi

##### Walk-round survey: listening only

**Question:** is there an access point that should not be here? **Time:** 3 hours per market, daytime, during trading.

1.  Set the receiver to listen only. Do not join or send to any network. At Barracks Street and Shaw stay in public areas.

2.  Walk every aisle, the seating, the dock and the outside edge. Log network name, hardware address, channel, strength and place.

3.  Compare with the controller's list: 9 of our access points at Kingman, 7 at Barracks Street, 8 at Brookland and none at Shaw. "ShawArcade-Public" belongs to the landlord. At Brookland, check the Yard access point (BRK-AP05), offline since April 30.

4.  For anything unknown and strong, find where it is. Ask Douglas to look for its address on our switches. If it is plugged into our network, it is a Critical finding.

5.  List the neighbors' networks. That list becomes the do-not-touch list for the active test.

##### Active test: our own networks only

**Question:** can someone in range get in, or get from one network to another? **Time:** 3 hours per market, overnight. Kingman has SMN-POS, SMN-Vendor and Market Free WiFi. Brookland and Barracks Street have the last two. Shaw has none of ours.

**Before starting,** Darnell shows that auto-contain is off. If it is on, do not start: our own test equipment could set it off against us and others.

1.  **SMN-POS** (card readers). Confirm WPA3-Enterprise with no fallback to WPA2, and protected management frames. Try to join without a valid login.

2.  **SMN-Vendor.** Try weak login methods. With two of our own devices, see whether one vendor device can reach another.

3.  **Market Free WiFi.** Try to get past the portal, reach another guest (our second device) and reach any private address.

4.  **Fake access point.** In the comms room, at lowest power and for ten minutes at most, run one that copies our network name and accepts only our test device. Our device should refuse it.

5.  **From each network,** confirm the VLAN and try to reach POS, voice and management.

6.  **Detection.** Plug our test access point into a test port. An alert should reach Darnell, and nothing should be knocked offline. Unplug it.

Disconnect frames may be sent only to our own test device on our own access point, never broadcast. **Pass:** no access without a login, no path to card or management segments, and the alert arrives.

#### 10. Phones (Kwame only)

The phones carry card numbers, so they are tested as part of the card environment, not "when there is time". They were not tested in 2025, and the dial plan was rebuilt in November.

##### PBX configuration review: 6 hours, daytime, read-only

- Recording is off on 1180 and 1380, and no other line records. Who can reach the recording store, and how old is the oldest file?

- International calling is limited to 1002 and 1003. Check what "Restricted" really allows.

- The conference bridge (1051) and voicemail (1050) cannot be used to dial out. Check PIN length and lockout.

- Phones use encrypted signaling and audio. The firewall allows both encrypted and unencrypted ports.

- Admin accounts are named people only, with strong login. Include Hassan's backup account.

- Every analog line has an owner and a purpose. Lawrence confirms the life-safety list in section 4.

##### Analog lines: 2 hours, overnight, from NoMa

Call only these five, once each, from a NoMa test extension: 1901, 1908, 1912 and 1914 (fax machines) and 1906 (idle ATM modem). Note what answers. If a modem answers, hang up and do not try to log in. Recommend removing any line nobody needs. The other nine lines get a configuration check only.

##### Trunk and dial plan: 5 hours, overnight, from NoMa

1.  The T-7 notice is accepted and the international cap is in place. Lawrence is on call.

2.  Dial only numbers listed on the T-7: our own mobiles, voicemail and conference bridge. At most two calls at once. Never 911, premium or unlisted numbers.

3.  Put a test extension in each dialing class in turn (Internal, Restricted, Local+LD, Local+LD+Intl). Make the calls that should work. For calls that should be blocked, use the PBX's route test. Do not place them.

4.  Call in from outside. Try to get from the bridge, voicemail or a transfer to an outside line. The outside number must be one on the T-7.

5.  Try to show a false caller ID on a call to our own mobile.

6.  Do not scan or test the carrier's equipment.

7.  Next day, compare the carrier's call records with our log. Any extra call is a finding.

**Pass:** each class can dial only what it should, and no outside caller can get an outside line.

#### 11. Findings, fixes and retests

| **Rating**   | **Means**                                                        | **Tell Ngozi**    | **Fix within**                      |
|--------------|------------------------------------------------------------------|-------------------|-------------------------------------|
| **Critical** | A path into a card segment from outside it, or exposed card data | At once, by phone | Contain the same day. Fix in 7 days |
| **High**     | An in-scope system can be taken over, or calls made at our cost  | By 9 AM           | 14 days                             |
| **Medium**   | Needs another weakness or inside access to exploit               | Weekly summary    | 30 days                             |
| **Low**      | Poor practice, not exploitable now                               | Final report      | Next planned change                 |

- Start from the CVSS score, then raise or lower it for what the system does here. Write down why.

- Every exploitable finding is fixed and retested, whatever its rating. Only Ngozi can accept a risk, in writing, with a date to look again.

- The fix goes in the change log. The retest repeats the check that found the problem. If a firewall rule or VLAN changed, repeat every segmentation pair at that site.

- **This cycle:** fixes are due by Monday, June 22, however long the table allows. Retest nights are June 24 and 25. The trunk can only be retested on June 24. The evidence portal closes June 30.

#### 12. Evidence and reporting

- One folder per check, named with its reference from the workbook (for example SEG-26A-09). It holds the raw tool output, captures, the firewall log extract, screenshots, the tester's name, and start and end times. Passes are kept as carefully as failures.

- Hash the files before leaving site. Store them encrypted, open only to Ngozi and the testers. No real card data, ever.

- Keep results and proof of fixes for at least 12 months, and until the next assessment closes.

- Within two working days of each night, write it up while it is fresh.

- The report has: scope and how it was decided, dates, testers and what each was barred from, method, results of every check, findings with ratings, anything not tested and why, and retest results.

- First-pass results go to Ngozi, then to the assessor by Tuesday, June 23. Jeremy is away from June 29, so Kwame files the last evidence that day.

#### Appendix A. Where PCI DSS 11.4 is covered

| **Requirement**    | **What it asks for**                                                                                           | **Where**                               |
|--------------------|----------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| **11.4.1**         | Industry-accepted approach                                                                                     | Section 1                               |
| **11.4.1**         | Covers the whole card environment perimeter and critical systems                                               | Section 2                               |
| **11.4.1**         | Tests from inside and outside                                                                                  | Sections 7 and 8                        |
| **11.4.1**         | Tests that segmentation and scope reduction work                                                               | Section 6                               |
| **11.4.1**         | Application tests, including the 6.2.4 list                                                                    | Sections 7 (step 5) and 8 (step 4)      |
| **11.4.1**         | Network tests, including operating systems and network equipment                                               | Sections 7, 8, 9 and 10                 |
| **11.4.1**         | Reviews threats and weaknesses from the last 12 months                                                         | Sections 1 (step 2), 2 and 7 (step 7)   |
| **11.4.1**         | A set way to assess and deal with risk from findings                                                           | Section 11                              |
| **11.4.1**         | Keeps results and fixes at least 12 months                                                                     | Section 12                              |
| **11.4.2, 11.4.3** | Internal and external tests every 12 months and after significant change, by qualified and independent testers | Sections 1, 3, 7 and 8                  |
| **11.4.4**         | Exploitable findings fixed and retested                                                                        | Section 11                              |
| **11.4.5, 11.4.6** | Segmentation tested every six months (service provider) and after changes                                      | Sections 1 and 6                        |
| **12.5.2.1**       | Service provider confirms scope every six months and after significant change                                  | Sections 1 and 2. Next due May 14, 2026 |

#### Appendix B. Test night record

Copy this page for each night. File it with the evidence.

| **Date the night starts** |     | Location                |     |
|---------------------------|-----|-------------------------|-----|
| **Testers on site**       |     | Testing / second person |     |
| **Checks planned (refs)** |     | Checks finished (refs)  |     |
| **Notice sent on**        |     | Consent signed (Shaw)   |     |

| **Before starting**                                                | **Yes / No** | **Initials** |
|--------------------------------------------------------------------|--------------|--------------|
| No blackout on either date. Notice period has run                  |              |              |
| Exclude list loaded and read aloud                                 |              |              |
| Auto-contain off (Wi-Fi active tests)                              |              |              |
| On-call people reached by phone tonight                            |              |              |
| Firewall settings backed up                                        |              |              |
| Baseline at 11 PM: test payment, phones, access points all working |              |              |

| **Before leaving**                                           | **Yes / No** | **Initials** |
|--------------------------------------------------------------|--------------|--------------|
| Active testing stopped at 4:00 AM                            |              |              |
| All devices, test accounts and files removed. Test ports off |              |              |
| Baseline repeated at 4:30 AM and matches                     |              |              |
| Evidence saved and hashed                                    |              |              |
| "Finished" text sent to Ngozi, Jeremy and the security desk  |              |              |

| **Time** | **Ref** | **What happened, what was found, who was called** |

… (the rest is in the original file)
