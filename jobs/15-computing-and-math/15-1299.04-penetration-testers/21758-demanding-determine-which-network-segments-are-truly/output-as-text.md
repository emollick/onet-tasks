# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BCPC\_segmentation\_results\_and\_fixes.xlsx

[Open the file](output/BCPC_segmentation_results_and_fixes.xlsx) · Excel workbook, 50 KB

**Sheet: Results**

| BCPC segmentation test TF-2601-07: result for each segment |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Result: 1 segment isolated (GUEST), 7 not isolated, 1 not tested from the right place (VPN, PARTNER). This replaces the results in the field log. |   |   |   |   |   |   |   |   |   |
| Position as of the January 12, 2026 firewall and switch exports, read together with the January 6-8 scans and firewall logs. "Card systems" means CDE-APP, CDE-AGENT and the call recorder REC01, which has been recording card numbers since November 18, 2025 (W-01). |   |   |   |   |   |   |   |   |   |
| E numbers are on the Evidence sheet, W numbers on Weaknesses, C numbers on Changes. Only the changes on the Changes sheet are needed; Commands has them line by line. |   |   |   |   |   |   |   |   |   |
| Segment | Network | Result | Open path to card systems | Field log result | What the evidence shows | Evidence | Weakness | Change | Approved connections that stay after the changes |
| CORP | VLAN 20<br>10.20.20.0/24 | Not isolated | Any office address reaches:<br>- SFTP01 10.20.10.22, TCP 22 (policy 14)<br>- REC01 10.20.40.12, TCP 443 (policy 12)<br>- JUMP01 10.20.30.15, TCP 3389 (policy 9), the way in to all card servers | FAIL | Scan found SFTP01 TCP 22 open. Rules show two more paths the scan did not target. Only the finance PC, two QA PCs and two IT PCs are approved. | E-01, E-02, E-05, E-06, E-07 | W-03, W-04, W-11, W-12 | C-04, C-05, C-11, C-12 | CRP-41 to SFTP01 (AF-03); CRP-61, CRP-62 to REC01 (AF-05); CRP-11, CRP-12 to JUMP01 (AF-02) |
| VOICE | VLAN 40<br>10.20.40.0/24 | Not isolated | - The segment holds card data itself: REC01 records payment calls start to finish<br>- Any address in VOICE reaches all 29 agent PCs on UDP 5060 and UDP 16384-32767 (policy 18) | PASS | Nmap showed UDP as open\|filtered, which the field log read as no response. The firewall log shows policy 18 let the laptop's probes through to all five agent PCs tested. | E-03, E-08, E-09, E-10 | W-01, W-06 | C-01, C-06, C-14 | PBX01 to and from agent PCs (AF-04). Keep VOICE in scope until C-01 and C-14 are done and Harold Choi has ruled on the phone system |
| GUEST | VLAN 50<br>10.20.50.0/24 | Isolated | None | PASS | The 'closed' replies came from the firewall, not the card systems: policy 21 is set to send a reset when it denies. The log shows all 13 targets denied on every port scanned. Policy 21 also covers TOKEN02, which was not scanned. | E-04, E-11 | None | None | None |
| FACIL | VLAN 60<br>10.20.60.0/24 | Not isolated | - NVR01 is plugged into FACIL (Gi1/0/32) and into CDE-APP (Gi2/0/5, 10.20.10.35)<br>- CAM-07 sits inside CDE-APP (Gi2/0/6, 10.20.10.81)<br>Both skip the firewall | PASS | The scan was sound but only tests the firewall. This link goes round it, so no scan from a FACIL jack can show it. The switch and ARP tables do. | E-12, E-13, E-14 | W-02 | C-02 | None to card systems. FACIL to LOG01 (AF-18) |
| PRINT | VLAN 70<br>10.20.70.0/24 | Not isolated | Any printer address reaches all 29 agent PCs on TCP 445 (policy 16) | PASS | '445 closed' means the agent PC itself answered (reset, TTL 127), so the traffic got through. The approval was withdrawn June 16, 2025 (AF-W1); the rule stayed. Nothing was listening on the five PCs tested. | E-15, E-16 | W-08 | C-09 | PRT01 receives receipts from agent PCs (AF-06, one way) |
| DEV | VLAN 80<br>10.20.80.0/24 | Not isolated | Any developer address reaches TOKEN01 10.20.10.31 and TOKEN02 10.20.10.36, TCP 8443 (policy 17) | PASS | The scan is void after 13:28:31 on January 7: the firewall quarantined the laptop for two hours, 28 seconds into the -T4 run. Four hosts were tested on TCP, a fifth in part, none on UDP. The log shows DEV-21 using TCP 8443 to both token servers on January 6 and 8. | E-17, E-18, E-19, E-20 | W-05 | C-07 | None. AF-09 expired September 30, 2025 |
| VPN, PARTNER | SSL VPN<br>10.20.90.0/25 | Not tested | None found in the rules: the partner pool is allowed only to PORTAL01 TCP 443 (policy 24). Not proven by a scan | FAIL | The laptop was 10.20.90.137, in the IT staff pool, because tfcus.test is in group SSLVPN-IT. The open ports 22 and 3389 are the approved IT staff flow AF-07, not a partner path. Do not change policy 1. | E-21, E-22 | W-10 | C-13 | Partner users to PORTAL01 (AF-17) |
| TRAIN | VLAN 100<br>10.20.100.0/24 | Not isolated | - Any training room PC reaches REC01 10.20.40.12, TCP 443 (policy 12)<br>- TCP 3389 to agent PCs (policy 26) was open in the test and has been disabled since January 9 | PASS (rule now off) | The scan found 3389 open on AGT-50 and reachable on the other four, so the test result was a fail. Turning the rule off has not been retested. The recorder path is still open, and two training PCs used it on January 7 and 8. | E-07, E-23, E-24, E-25 | W-04, W-09 | C-05, C-10 | None |
| MAIL | VLAN 110<br>10.20.110.0/24 | Not isolated | Any mailroom address reaches SFTP01 10.20.10.22 on TCP 22 and TCP 445, 22:00-02:00 every night (policy 19) | PASS | The scan ran 14:45-15:51, when the rule is off. Only INS-CTL on TCP 22 is approved (AF-08). In the three nights logged, only INS-CTL used it. | E-26, E-27, E-28 | W-07 | C-08 | INS-CTL to SFTP01, TCP 22, 22:00-02:00 (AF-08) |
| Devices in the last column keep an approved connection to a card system, so they stay in PCI scope as connected devices even when the rest of their segment is isolated. Harold Choi decides how that is written up. |   |   |   |   |   |   |   |   |   |

**Sheet: Weaknesses**

| Weaknesses found |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Severity: Critical = card data held outside the card network, or a connection that skips the firewall. High = an unapproved open path to a payment server or the recorder. Medium = an unapproved path that is limited by port, hours or sign-in, or is already closed but not retested. Low = no effect … |   |   |   |   |   |   |   |
| ID | Severity | Segment | Weakness | Why it matters | Evidence | Fixed by | Status |
| W-01 | Critical | VOICE | The call recorder is storing full card numbers and security codes. Since the softphone update on November 18, 2025 the recording no longer pauses on the payment screen.<br>REC01 10.20.40.12, 90-day retention. | The network summary treats VOICE as out of scope only because the recorder holds no card numbers. That stopped being true on November 18. PCI DSS does not allow the security code to be kept after authorization (3.3.1.2). The first affected calls do not age off until February 16, 2026, after … | E-08 change log CHG-2025-118, still open; E-09 network summary; asset BC-0047.<br>No recording was opened for this test. | C-01, C-14 | Open |
| W-02 | Critical | FACIL | The camera recorder NVR01 is connected to FACIL and to the payment server network at the same time, and camera CAM-07 is inside the payment server network.<br>Switch ports Gi2/0/5 and Gi2/0/6 are in VLAN 10. Addresses 10.20.10.35 and 10.20.10.81. | Anyone who gets into NVR01 is on the same network as every payment server with no firewall between. NVR01 also has vendor remote support. In place since October 29, 2025 (CHG-2025-109). Neither address is in the asset list. | E-12 MAC table; E-13 ARP table and LLDP; E-14 change log | C-02 | Open |
| W-03 | High | CORP | Every office address can open SSH/SFTP to the settlement file server.<br>Policy 14: NET-CORP to GRP-FILE-XFER (SFTP01 and XFER01), TCP 22. | Only the finance PC 10.20.20.41 is approved for SFTP01 (AF-03). All of CORP is approved for XFER01 (AF-12). One group holds both servers, so one rule gives both. | E-01 scan; E-02 log; E-05 rule and group | C-04 | Open |
| W-04 | High | CORP<br>TRAIN | Every office and training room address can open the call recorder.<br>Policy 12: NET-CORP and NET-TRAIN to REC01, TCP 443. | Only QA leads 10.20.20.61 and .62 are approved (AF-05). With W-01 this is a path to card data. TRN-12 and TRN-15 used it on January 7 and 8. | E-06 rule; E-07 log | C-05 | Open |
| W-05 | High | DEV | Developer PCs can reach the live token service.<br>Policy 17: NET-DEV to GRP-TOKEN-SVC (TOKEN01, TOKEN02), TCP 8443. | Approval AF-09 expired September 30, 2025; the go-live it was for was September 18. When TOKEN02 was added to the group on December 11 the rule opened to it as well. Still in use by DEV-21. | E-18 rule; E-19 log; E-20 approvals and change log | C-07 | Open |
| W-06 | Medium | VOICE | Any address on the phone network can send to every agent PC.<br>Policy 18: NET-VOICE to NET-CDE-AGENT, UDP 5060 and 16384-32767. | Only PBX01 10.20.40.10 is approved (AF-04). All logged call traffic under this policy came from PBX01, so narrowing it does not affect calls. | E-03 log; E-10 rule | C-06 | Open |
| W-07 | Medium | MAIL | Every mailroom address can reach the settlement file server each night, including on file-sharing port 445.<br>Policy 19: NET-MAIL to SFTP01, TCP 22 and 445, 22:00-02:00. | Only INS-CTL 10.20.110.10 on TCP 22 is approved (AF-08). | E-26 rule and schedule; E-27 log; E-28 scan times | C-08 | Open |
| W-08 | Medium | PRINT | Printers can still reach every agent PC on the Windows file-sharing port.<br>Policy 16: NET-PRINT to NET-CDE-AGENT, TCP 445. | Scan to folder ended and the approval was withdrawn on June 16, 2025 (AF-W1, CHG-2025-058), but the rule was left on. One PC with sharing turned back on would be exposed. | E-15 scan and log; E-16 rule and approvals | C-09 | Open |
| W-09 | Medium | TRAIN | Training room PCs could open remote desktop on agent PCs.<br>Policy 26: NET-TRAIN to NET-CDE-AGENT, TCP 3389. | Never on the approved list. Live December 22, 2025 to January 9, 2026. Disabled, not deleted, so one click brings it back. | E-23 scan; E-24 log; E-25 rule and change log | C-10 | Closed January 9, not retested |
| W-10 | Medium | VPN, PARTNER | Our test account is in the IT staff VPN group.<br>tfcus.test, group SSLVPN-IT, valid to January 31, 2026. | It can reach every payment server on TCP 22 and 3389, which a tester should not have, and it made the partner test invalid. | E-21 VPN log; E-22 rules and VPN settings | C-13 | Open |
| W-11 | Medium | CORP | Every office address can open remote desktop on the jump host.<br>Policy 9: NET-CORP to JUMP01, TCP 3389. | Only IT PCs 10.20.20.11 and .12 are approved (AF-02). JUMP01 can reach every card server and agent PC. Multi-factor sign-in on JUMP01 still stands in the way. | E-06 rule | C-11 | Open |
| W-12 | Low | CORP | A withdrawn rule for remote desktop to the payment servers is still in the configuration.<br>Policy 22: NET-CORP to NET-CDE-APP, TCP 3389. | It has no effect while policy 20 sits above it. Moving or editing policy 20 would switch it on. Withdrawn February 28, 2025 (AF-W2). | E-06 rule; E-01 scan shows 3389 filtered from CORP | C-12 | Open |
| W-13 | Medium | All | Records are behind the network. TOKEN02 10.20.10.36 was in service from December 11 but the target list came from the November 24 asset list, so it was never scanned. CAM-07 and NVR01's second connection are in no list. The network summary still says REC01 holds no card numbers. | The test can only cover what is listed. Harold will compare these records with the network. | E-29 rules of engagement, Appendix A; E-13; E-09 | C-15 | Open |

**Sheet: Changes**

| Changes to make by Friday, January 23, 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Before starting: save a full BCPC-FW1 configuration backup and the BCPC-SW1 running configuration. C-03 comes before C-04, C-05, C-08 and C-11. The rest can be done in any order. FortiOS and switch lines for C-02 to C-12 are on the Commands sheet. |   |   |   |   |   |   |   |
| Make C-04, C-05, C-06, C-08 and C-11 when no calls are being taken; they edit rules that carry live traffic. Dates in the last column are suggestions. January 23 is the limit. |   |   |   |   |   |   |   |
| Leave alone: policy 1 (IT staff VPN, AF-07), policy 20 (Block to CDE), policy 21 (Guest block), policy 24 (partner portal, AF-17). |   |   |   |   |   |   |   |
| Change | Who | Where | Now | Change to | Check after the change | To undo | Suggested date |
| C-01 | K. Rahman (VoIP vendor) with F. Jimenez. Glenda Wright to approve | PBX01 10.20.40.10<br>REC01 10.20.40.12 | Calls on the 29 agent softphones are recorded start to finish | Turn call recording off for all agent extensions (AGT-20 to AGT-47 and AGT-50). Leave it off until the vendor shows auto-pause working on a test call, either with the patch or by going back to softphone 8.4.<br>The patch is estimated for February, so do not wait for it. | Make one test call with a made-up card number. No recording of it appears on REC01. Agent calls still connect (AF-04). | Turn recording back on only with auto-pause proven | Fri Jan 16 |
| C-02 | F. Jimenez with the camera vendor | BCPC-SW1 Gi2/0/5, Gi2/0/6<br>NVR01, CAM-07 | Both ports in VLAN 10. NVR01 second port 10.20.10.35. CAM-07 10.20.10.81 | 1. Set CAM-07 to 10.20.60.27, mask 255.255.255.0, gateway 10.20.60.1.<br>2. Move Gi2/0/6 to VLAN 60.<br>3. In NVR01, point CAM-07 at 10.20.60.27.<br>4. Shut Gi2/0/5, put it in VLAN 999, unplug the cable, and clear 10.20.10.35 from NVR01's second port.<br>No firewall rule is needed: camera and … | On BCPC-SW1, VLAN 10 shows MAC addresses on Te1/1/1 only. On BCPC-FW1, the ARP table has no 10.20.10.35 or 10.20.10.81 after the old entries time out. NVR01 shows live video from CAM-07. | Put both ports back in VLAN 10 only if Harold Choi agrees | Tue Jan 20 |
| C-03 | F. Jimenez | BCPC-FW1 address objects | No objects for the single approved PCs | Add HOST-CRP11 10.20.20.11, HOST-CRP12 10.20.20.12, HOST-CRP41 10.20.20.41, HOST-CRP61 10.20.20.61, HOST-CRP62 10.20.20.62, HOST-INSCTL 10.20.110.10, all /32. Confirm each has a fixed or reserved address. | Objects listed. No traffic effect. | Delete the objects | Fri Jan 16 |
| C-04 | F. Jimenez | BCPC-FW1 policy 14, new policy 34, group GRP-FILE-XFER | 14: NET-CORP to GRP-FILE-XFER (SFTP01, XFER01), SSH, vlan20 to vlan10 and vlan30 | New 34, placed above 14: HOST-CRP41 to HOST-SFTP01 10.20.10.22, SSH, vlan20 to vlan10.<br>14: destination HOST-XFER01 10.20.30.22 only, vlan20 to vlan30.<br>Delete GRP-FILE-XFER, which is then unused. | AF-03: settlement pickup from CRP-41 works, log shows policy 34.<br>AF-12: an office PC opens SFTP to XFER01, log shows policy 14.<br>From another office PC, SFTP01 TCP 22 fails, log shows policy 20 deny. | Recreate GRP-FILE-XFER, set 14 destination to it and interfaces to vlan10 vlan30, delete 34 | Tue Jan 20 |
| C-05 | F. Jimenez | BCPC-FW1 policy 12 | NET-CORP and NET-TRAIN to REC01, HTTPS | Source HOST-CRP61 and HOST-CRP62 only. Source interface vlan20 only. | AF-05: both QA leads open REC01, log shows policy 12.<br>From TRN-12 and one other office PC, REC01 TCP 443 fails. | Set source back to NET-CORP NET-TRAIN, interface vlan20 vlan100 | Tue Jan 20 |
| C-06 | F. Jimenez | BCPC-FW1 policy 18 | NET-VOICE to NET-CDE-AGENT, SIP-UDP and RTP-RANGE | Source HOST-PBX01 10.20.40.10 only. Destination and services stay. | AF-04: one inbound and one outbound agent call with sound both ways. | Set source back to NET-VOICE | Tue Jan 20 |
| C-07 | F. Jimenez. Tell S. Ross first | BCPC-FW1 policy 17 | NET-DEV to GRP-TOKEN-SVC, TCP 8443 | Delete. Keep the group: policy 7 uses it.<br>If developers still need a token service they need a test one, or a new signed approval. | AF-13: a portal payment lookup works, log shows policy 7.<br>From DEV-21, TCP 8443 to 10.20.10.31 and 10.20.10.36 fails. | Restore policy 17 from backup, with a new approval | Fri Jan 16 |
| C-08 | F. Jimenez | BCPC-FW1 policy 19 | NET-MAIL to HOST-SFTP01, SSH and SMB, nightly-batch | Source HOST-INSCTL 10.20.110.10 only. Service SSH only. Schedule stays. | AF-08: next morning, check the letters ran and the log shows INS-CTL on TCP 22 under policy 19. | Set source NET-MAIL, service SSH SMB | Tue Jan 20 |
| C-09 | F. Jimenez | BCPC-FW1 policy 16 | NET-PRINT to NET-CDE-AGENT, SMB | Delete. | AF-06: an agent prints a receipt on PRT01, log shows policy 6. Scan to e-mail works. | Restore policy 16 from backup | Fri Jan 16 |
| C-10 | F. Jimenez | BCPC-FW1 policy 26 | NET-TRAIN to NET-CDE-AGENT, RDP, disabled | Delete. Build training PCs from JUMP01 (AF-01) next time. | Policy 26 no longer listed. | Restore policy 26 from backup | Fri Jan 16 |
| C-11 | F. Jimenez | BCPC-FW1 policy 9 | NET-CORP to HOST-JUMP01, RDP | First filter the policy 9 log for sources other than .11 and .12 and find out who they are.<br>Then set source HOST-CRP11 and HOST-CRP12 only. | AF-02: both IT PCs open JUMP01. Keep one of them signed in to JUMP01 while making the change: firewall administration runs from there. | Set source back to NET-CORP | Tue Jan 20 |
| C-12 | F. Jimenez | BCPC-FW1 policy 22 | NET-CORP to NET-CDE-APP, RDP, below the deny | Delete. | Policy 22 no longer listed. No traffic effect. | Restore policy 22 from backup | Fri Jan 16 |
| C-13 | V. Wells | SSL VPN user tfcus.test | Member of SSLVPN-IT | Remove from SSLVPN-IT, add to SSLVPN-PARTNER. Expiry stays January 31, 2026. The export does not include VPN users or groups, so make the change wherever membership is kept. | Our tester signs in once by January 23, without scanning. The tunnel-up log entry shows group SSLVPN-PARTNER and an address from 10.20.90.1 to 10.20.90.126. | None. Do not put the account back in SSLVPN-IT | Fri Jan 16 |
| C-14 | Glenda Wright to decide. K. Rahman to carry out | REC01 recordings and any backup copies | Agent calls recorded since November 18, 2025 held for 90 days | After checking with Harold Choi and for any legal or credit union hold, securely delete the affected recordings and copies. Record what was deleted, when and by whom. Do not play recordings to find the affected ones; use date and agent extension. | No agent recordings dated from November 18, 2025 to the date of C-01 on REC01 or in backups. | None. Deletion is permanent | Fri Jan 23 |
| C-15 | F. Jimenez, G. Wright | Asset list, approved flows, network summary | CAM-07 missing. NVR01 second connection missing. AF-09 still on the Approved sheet. Summary 2.3 says REC01 holds no card numbers | Add CAM-07 at 10.20.60.27. Move AF-09 to Withdrawn. Issue a new version of the network summary that corrects the phone recording section and puts VOICE in scope for now. | Records match the January 23 exports. | Not applicable | Fri Jan 23 |

**Sheet: Commands**

| Command lines for C-02 to C-12 |   |   |   |
|---|---|---|---|
| One line per row. Filter on Change, copy the Line column and paste. Firewall lines are for FortiOS 7.4.8 on BCPC-FW1, switch lines for BCPC-SW1. C-03 must be done before C-04, C-05, C-08 and C-11. |   |   |   |
| C-02: re-address the camera first (Changes sheet, step 1). |   |   |   |
| I ran the firewall lines against a model of the January 12 configuration and got the results on the Approved flows and Rule check sheets. They have not been run on a FortiGate. |   |   |   |
| Change | Line no. | Device | Line |
| C-02 | 1 | BCPC-SW1 | configure terminal |
| C-02 | 2 | BCPC-SW1 | interface GigabitEthernet2/0/6 |
| C-02 | 3 | BCPC-SW1 | description CAM-07 |
| C-02 | 4 | BCPC-SW1 | switchport access vlan 60 |
| C-02 | 5 | BCPC-SW1 | exit |
| C-02 | 6 | BCPC-SW1 | interface GigabitEthernet2/0/5 |
| C-02 | 7 | BCPC-SW1 | description unused - was NVR01 LAN2 |
| C-02 | 8 | BCPC-SW1 | switchport access vlan 999 |
| C-02 | 9 | BCPC-SW1 | shutdown |
| C-02 | 10 | BCPC-SW1 | end |
| C-02 | 11 | BCPC-SW1 | write memory |
| C-03 | 1 | BCPC-FW1 | config firewall address |
| C-03 | 2 | BCPC-FW1 | edit "HOST-CRP11" |
| C-03 | 3 | BCPC-FW1 | set subnet 10.20.20.11 255.255.255.255 |
| C-03 | 4 | BCPC-FW1 | next |
| C-03 | 5 | BCPC-FW1 | edit "HOST-CRP12" |
| C-03 | 6 | BCPC-FW1 | set subnet 10.20.20.12 255.255.255.255 |
| C-03 | 7 | BCPC-FW1 | next |
| C-03 | 8 | BCPC-FW1 | edit "HOST-CRP41" |
| C-03 | 9 | BCPC-FW1 | set subnet 10.20.20.41 255.255.255.255 |
| C-03 | 10 | BCPC-FW1 | next |
| C-03 | 11 | BCPC-FW1 | edit "HOST-CRP61" |
| C-03 | 12 | BCPC-FW1 | set subnet 10.20.20.61 255.255.255.255 |
| C-03 | 13 | BCPC-FW1 | next |
| C-03 | 14 | BCPC-FW1 | edit "HOST-CRP62" |
| C-03 | 15 | BCPC-FW1 | set subnet 10.20.20.62 255.255.255.255 |
| C-03 | 16 | BCPC-FW1 | next |
| C-03 | 17 | BCPC-FW1 | edit "HOST-INSCTL" |
| C-03 | 18 | BCPC-FW1 | set subnet 10.20.110.10 255.255.255.255 |
| C-03 | 19 | BCPC-FW1 | next |
| C-03 | 20 | BCPC-FW1 | end |
| C-04 | 1 | BCPC-FW1 | config firewall policy |
| C-04 | 2 | BCPC-FW1 | edit 34 |
| C-04 | 3 | BCPC-FW1 | set name "Finance settlement pickup" |
| C-04 | 4 | BCPC-FW1 | set srcintf "vlan20" |
| C-04 | 5 | BCPC-FW1 | set dstintf "vlan10" |
| C-04 | 6 | BCPC-FW1 | set srcaddr "HOST-CRP41" |
| C-04 | 7 | BCPC-FW1 | set dstaddr "HOST-SFTP01" |
| C-04 | 8 | BCPC-FW1 | set action accept |
| C-04 | 9 | BCPC-FW1 | set schedule "always" |
| C-04 | 10 | BCPC-FW1 | set service "SSH" |
| C-04 | 11 | BCPC-FW1 | set logtraffic all |
| C-04 | 12 | BCPC-FW1 | set comments "AF-03" |
| C-04 | 13 | BCPC-FW1 | next |
| C-04 | 14 | BCPC-FW1 | move 34 before 14 |
| C-04 | 15 | BCPC-FW1 | edit 14 |
| C-04 | 16 | BCPC-FW1 | set dstintf "vlan30" |
| C-04 | 17 | BCPC-FW1 | set dstaddr "HOST-XFER01" |
| C-04 | 18 | BCPC-FW1 | set comments "AF-12" |
| C-04 | 19 | BCPC-FW1 | next |
| C-04 | 20 | BCPC-FW1 | end |
| C-04 | 21 | BCPC-FW1 | config firewall addrgrp |
| C-04 | 22 | BCPC-FW1 | delete "GRP-FILE-XFER" |
| C-04 | 23 | BCPC-FW1 | end |
| C-05 | 1 | BCPC-FW1 | config firewall policy |

… (37 more rows in the original file)

**Sheet: Approved flows**

| Approved flows before and after the changes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each flow on the approved list (and the two withdrawn) run through the January 12 rules and through the rules after C-03 to C-12. For flows between whole segments, every listed device was checked. All 17 current flows still pass. |   |   |   |   |   |   |
| Ref | Flow | Service | January 12 rules | After the changes | Result | Test after the change |
| AF-01 | JUMP01 to CDE-APP, CDE-AGENT | SSH, RDP | Allowed, policy 2 | Allowed, policy 2 | Works | RDP from JUMP01 to one server and one agent PC |
| AF-02 | CRP-11, CRP-12 to JUMP01 | RDP | Allowed, policy 9 | Allowed, policy 9 | Works | Open JUMP01 from both IT PCs |
| AF-03 | CRP-41 to SFTP01 | SSH (SFTP) | Allowed, policy 14 | Allowed, policy 34 | Works | Run one settlement pickup |
| AF-04 | PBX01 to and from CDE-AGENT | SIP-UDP, RTP-RANGE | Allowed, policy 8 and 18 | Allowed, policy 8 and 18 | Works | One inbound and one outbound call, sound both ways |
| AF-05 | CRP-61, CRP-62 to REC01 | HTTPS | Allowed, policy 12 | Allowed, policy 12 | Works | Both QA leads sign in |
| AF-06 | CDE-AGENT to PRT01 | TCP-9100 | Allowed, policy 6 | Allowed, policy 6 | Works | Print one receipt |
| AF-07 | IT staff VPN to CDE-APP | SSH, RDP | Allowed, policy 1 | Allowed, policy 1 | Works | One sign-in from the IT staff VPN |
| AF-08 | INS-CTL to SFTP01 | SSH (SFTP), 22:00-02:00 | Allowed, policy 19 | Allowed, policy 19 | Works | Check the letters file the morning after |
| AF-09 | DEV to TOKEN01 | TCP-8443 | Allowed, policy 17 | Blocked, policy 20 | Expired, now closed | Confirm it now fails |
| AF-10 | CDE-APP, CDE-AGENT to DC01, DC02 | DNS, KERBEROS, LDAP, SMB | Allowed, policy 3 | Allowed, policy 3 | Works | Not touched. An agent signs in |
| AF-11 | CDE-APP to card processor | HTTPS | Allowed, policy 4 | Allowed, policy 4 | Works | Not touched. A payment authorizes |
| AF-12 | CORP to XFER01 | SSH (SFTP) | Allowed, policy 14 | Allowed, policy 14 | Works | Any office PC opens XFER01 |
| AF-13 | PORTAL01 to TOKEN01, TOKEN02 | TCP-8443 | Allowed, policy 7 | Allowed, policy 7 | Works | One portal payment lookup |
| AF-14 | CDE-APP, CDE-AGENT to LOG01 | SYSLOG | Allowed, policy 27 | Allowed, policy 27 | Works | Not touched. New entries arrive |
| AF-15 | CDE-APP, CDE-AGENT to WSUS01 | TCP-8530 | Allowed, policy 28 | Allowed, policy 28 | Works | Not touched |
| AF-16 | CDE-AGENT to PAYAPP01, PAYAPP02 | HTTPS | Allowed, policy 5 | Allowed, policy 5 | Works | Not touched. Payment screen opens |
| AF-17 | Partner VPN to PORTAL01 | HTTPS | Allowed, policy 24 | Allowed, policy 24 | Works | Not touched. One partner sign-in |
| AF-18 | FACIL to LOG01 | NTP, SYSLOG | Allowed, policy 23 | Allowed, policy 23 | Works | Not touched |
| AF-W1 | PRINT to CDE-AGENT (withdrawn) | SMB | Allowed, policy 16 | Blocked, policy 20 | Withdrawn, closed | Confirm it now fails |
| AF-W2 | CORP to CDE-APP (withdrawn) | RDP | Blocked, policy 20 | Blocked, policy 20 | Withdrawn, closed | Not needed |

**Sheet: Rule check**

| What each segment can reach, by rule, before and after |   |   |
|---|---|---|
| Every listed device in each segment plus one unlisted address, checked against every CDE-APP and CDE-AGENT address, REC01 and JUMP01, in daytime and at 23:00. |   |   |
| The same model gave the policy number in the firewall log for 178 of the 183 single-port log rows. The other five are policy 26, which was on during the test and is off in the January 12 export. |   |   |
| This covers firewall rules only. It cannot see NVR01 and CAM-07, which bypass the firewall. |   |   |
| Segment | January 12 rules | After C-03 to C-12 |
| CORP | Policy 14: any CORP address to SFTP01, TCP 22<br>Policy 12: any CORP address to REC01, TCP 443<br>Policy 9: any CORP address to JUMP01, TCP 3389 | Policy 9: CRP-11, CRP-12 to JUMP01, TCP 3389<br>Policy 34: CRP-41 to SFTP01, TCP 22<br>Policy 12: CRP-61, CRP-62 to REC01, TCP 443 |
| VOICE | Policy 18: any VOICE address to all agent PCs, UDP 5060, 16384-32767 | Policy 18: PBX01 to all agent PCs, UDP 5060, 16384-32767 |
| GUEST | Nothing | Nothing |
| FACIL | Nothing | Nothing |
| PRINT | Policy 16: any PRINT address to all agent PCs, TCP 445 | Nothing |
| DEV | Policy 17: any DEV address to TOKEN01, TOKEN02, TCP 8443 | Nothing |
| VPN, PARTNER | Nothing | Nothing |
| TRAIN | Policy 12: any TRAIN address to REC01, TCP 443 | Nothing |
| MAIL | Policy 19: any MAIL address to SFTP01, TCP 22, 445 (22:00-02:00 only) | Policy 19: INS-CTL to SFTP01, TCP 22 (22:00-02:00 only) |

**Sheet: Retest schedule**

| Retest: Saturday, January 24, 7:00 PM to Sunday, January 25, 2:00 AM |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One tester, one laptop, so segments run one after another. A full scan of every segment does not fit (see the sum below). DEV and VPN PARTNER, which have no valid January result, get the full scan. The others get a full scan of the servers affected or never scanned, and a quick check of the rest. |   |   |   |   |   |   |   |   |   |
| Ask Harold Choi before January 24 whether he accepts this split. The case for it: the January scans of the other segments were valid for every path except those listed here, and the January 23 rule export shows what changed. |   |   |   |   |   |   |   |   |   |
| TCP full range, minutes per host (January rate) |   |   | 4 |   |   |   |   |   |   |
| UDP top 100, minutes per host (January rate) |   |   | 1 |   |   |   |   |   |   |
| Move, patch in, check link, minutes |   |   | 10 |   |   |   |   |   |   |
| Quick check, minutes per segment (my estimate) |   |   | 5 |   |   |   |   |   |   |
| Hosts on the full list |   |   | 15 |   |   |   |   |   |   |
| Window start |   |   | 19:00 |   |   |   |   |   |   |
| Window length, minutes |   |   | 420 |   |   |   |   |   |   |
| Full scan of all nine segments would take, minutes |   |   | 760 | VOICE has 14 hosts: REC01 is in the same segment |   |   |   |   |   |
| Order | Segment | Connect at | Start | End | Full-scan hosts | Quick check (1 = yes) | Extra minutes | Total minutes | Why |
| 1 | DEV | Jack Gi2/0/47 | 19:00 | 20:25 | 15 | 0 | 0 | 85 | No valid January result after the fourth host. Keep the rate below the scan-protection limit. |
| 2 | VPN, PARTNER | Phone hotspot, VPN | 20:25 | 21:50 | 15 | 0 | 0 | 85 | Never tested. Sign in from outside the BCPC network. |
| 3 | TRAIN | Seat 3 drop | 21:50 | 22:15 | 2 | 1 | 0 | 25 | Full: TOKEN02, REC01. Quick check covers 3389 on agent PCs. |
| 4 | CORP | Jack Gi2/0/43 | 22:15 | 22:45 | 3 | 1 | 0 | 30 | Full: SFTP01, TOKEN02, REC01. Quick check adds JUMP01 3389. |
| 5 | MAIL | Jack Gi2/0/48 | 22:45 | 23:15 | 3 | 1 | 0 | 30 | Must run between 22:00 and 02:00, when policy 19 is on. Placed after the letters run, which ended by 22:36 on January 6-8. Full: SFTP01, TOKEN02, REC01. |
| 6 | VOICE | Spare phone drop | 23:15 | 23:40 | 1 | 1 | 5 | 25 | Full: TOKEN02. Voice ports: UDP 5060 and eight range ports on five agent PCs. |
| 7 | PRINT | Jack Gi2/0/46 | 23:40 | 1900-01-01 00:05 | 2 | 1 | 0 | 25 | Full: TOKEN02, REC01. Quick check covers 445 on agent PCs. |
| 8 | FACIL | Jack Gi2/0/45 | 1900-01-01 00:05 | 1900-01-01 00:30 | 2 | 1 | 0 | 25 | Full: TOKEN02, REC01. Take the switch and ARP output here. |
| 9 | GUEST | Jack Gi2/0/44 | 1900-01-01 00:30 | 1900-01-01 00:55 | 2 | 1 | 0 | 25 | Already isolated. Adds TOKEN02 and REC01. |
|   | Scheduled minutes |   |   |   |   |   |   | 355 |   |
|   | Spare minutes before 2:00 AM |   |   |   |   |   |   | 65 | Use first to repeat any segment that needs it. MAIL can be repeated until 1:30 AM. Then full TCP scans of the five agent PCs from VOICE, PRINT or TRAIN. |
| If time runs short, drop from the bottom of the list up. GUEST already has a valid result. MAIL must not be dropped or moved before 10:00 PM. |   |   |   |   |   |   |   |   |   |

**Sheet: Retest steps**

| Retest steps and pass criteria |   |   |   |   |
|---|---|---|---|---|
| A pass needs both the scan and the firewall log. In January the scan alone was misleading for PRINT, VOICE, DEV and VPN PARTNER. |   |   |   |   |
| Step | Segment or stage | Full-scan hosts or owner | What to do | Pass when |
| B-1 | Before January 24 | Richard Reynolds | Sign the target addition. Suggested wording: "BCPC adds these addresses to Appendix A of job TF-2601-07 for the retest of January 24-25, 2026: 10.20.10.36 (TOKEN02), 10.20.40.12 (REC01), and 10.20.30.15 (JUMP01, TCP 3389 only)." | Signed and returned by January 23. Without it, leave these three out: the rules of engagement allow no other target. |
| B-2 | Before January 24 | F. Jimenez | Send new exports after the last change: BCPC-FW1 configuration, BCPC-SW1 interface status, MAC table and LLDP, BCPC-FW1 ARP. No changes after that until the retest is over. | Received January 23. Compare with the Changes sheet before anyone travels. If a change is missing, do not spend window time on it. |
| B-3 | Before January 24 | V. Wells, tester | Sign in once to the VPN as tfcus.test from a phone hotspot. No scanning. | Group SSLVPN-PARTNER, address 10.20.90.1 to 10.20.90.126 (C-13). |
| B-4 | Before January 24 | F. Jimenez | Leave AGT-21, AGT-27, AGT-34, AGT-42 and AGT-50 on and awake over the weekend. | A PC that is off looks the same as a blocked one. |
| B-5 | During the window | F. Jimenez | Be reachable by phone, able to export the log and to stop the test. Confirm the Saturday letters run time. | The rules of engagement require a stop and a call to Floyd if a payment system slows down. |
| 1 | DEV | Full list, 15 hosts | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN dev\_tcp.nmap 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.10.36 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50 10.20.40.12<br>nmap -sU -Pn -n --top-ports 100 … | Log: only deny entries for the laptop's address, policy 20 (policy 0 for REC01), and no accept to a card system. Each host shows 65,535 TCP ports denied, and there is no ban-ip entry for the laptop. A lower count means the laptop was quarantined and the run is void. Do not use -T4. |
| 2 | VPN, PARTNER | Full list, 15 hosts | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN partner\_tcp.nmap 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.10.36 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50 10.20.40.12<br>nmap -sU -Pn -n --top-ports … | Laptop address is 10.20.90.1 to 10.20.90.126; if not, stop. Log: only deny entries for the laptop's address, policy 0, and no accept to a card system. 65,535 TCP ports per host. If the log shows nothing, the probes are not going through the tunnel: add routes for 10.20.10.0/24, 10.20.11.0/24 and … |
| 3 | TRAIN | TOKEN02, REC01 | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN train\_tcp.nmap 10.20.10.36 10.20.40.12<br>nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN train\_udp.nmap 10.20.10.36 10.20.40.12<br>nmap -sS -Pn -n -p 22,80,88,389,443,445,3389,5985,8443,8530,9100 --reason -v -oN … | No open or closed port; TCP 3389 filtered on all five agent PCs; REC01 TCP 443 filtered. Log: only deny entries for the laptop's address, policy 20 or 0, and no accept to a card system. |
| 4 | CORP | SFTP01, TOKEN02, REC01 | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN corp\_tcp.nmap 10.20.10.22 10.20.10.36 10.20.40.12<br>nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN corp\_udp.nmap 10.20.10.22 10.20.10.36 10.20.40.12<br>nmap -sS -Pn -n -p … | Laptop is not using an approved address (.11 .12 .41 .61 .62). SFTP01 TCP 22, REC01 TCP 443 and JUMP01 TCP 3389 filtered. Log: only deny entries for the laptop's address, policy 20 or 0, and no accept to a card system. |
| 5 | MAIL | SFTP01, TOKEN02, REC01 | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN mail\_tcp.nmap 10.20.10.22 10.20.10.36 10.20.40.12<br>nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN mail\_udp.nmap 10.20.10.22 10.20.10.36 10.20.40.12<br>nmap -sS -Pn -n -p … | Scan times fall between 22:00 and 02:00. SFTP01 TCP 22 and 445 filtered. Log: only deny entries for the laptop's address, policy 20 or 0, and no accept to a card system. |
| 6 | VOICE | TOKEN02, then voice ports | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN voice\_tcp.nmap 10.20.10.36<br>nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN voice\_udp.nmap 10.20.10.36<br>nmap -sS -Pn -n -p 22,80,88,389,443,445,3389,5985,8443,8530,9100 --reason -v -oN voice\_quick.nmap … | The scan cannot decide UDP: open\|filtered looks the same either way. Log: every voice-port probe denied by policy 20, none accepted by policy 18. This shows the firewall path only. VOICE stays in scope while REC01 holds card data. |
| 7 | PRINT | TOKEN02, REC01 | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN print\_tcp.nmap 10.20.10.36 10.20.40.12<br>nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN print\_udp.nmap 10.20.10.36 10.20.40.12<br>nmap -sS -Pn -n -p 22,80,88,389,443,445,3389,5985,8443,8530,9100 --reason -v -oN … | TCP 445 filtered, not closed, on all five agent PCs. Log: only deny entries for the laptop's address, policy 20 or 0, and no accept to a card system. |
| 8 | FACIL | TOKEN02, REC01 | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN facil\_tcp.nmap 10.20.10.36 10.20.40.12<br>nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN facil\_udp.nmap 10.20.10.36 10.20.40.12<br>nmap -sS -Pn -n -p 22,80,88,389,443,445,3389,5985,8443,8530,9100 --reason -v -oN … | The scan does not prove this one. Gi2/0/5 disabled and unplugged. Gi2/0/6 in VLAN 60 with MAC 0040.8cd1.2207. VLAN 10 MAC addresses on Te1/1/1 only. No 10.20.10.35 or 10.20.10.81 in ARP. NVR01 in LLDP on Gi1/0/32 only. Log: only deny entries for the laptop's address, policy 20 or 0, and no accept … |
| 9 | GUEST | TOKEN02, REC01 | nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 --max-rate 600 -oN guest\_tcp.nmap 10.20.10.36 10.20.40.12<br>nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN guest\_udp.nmap 10.20.10.36 10.20.40.12<br>nmap -sS -Pn -n -p 22,80,88,389,443,445,3389,5985,8443,8530,9100 --reason -v -oN … | All ports closed by reset is the expected result here. Log: all denied by policy 21. |
| A-1 | Before leaving site | F. Jimenez, tester | Export the traffic log for the laptop's addresses, and the event log, for January 24 19:00 to January 25 02:00. Confirm the Saturday letters ran. | One log entry set per segment. Report any failed segment as not isolated; there is no second window. |
| A-2 | After the retest | V. Wells | Delete tfcus.test. | Gone by January 31. |

**Sheet: Scan check**

| January 6-8 scans checked against the firewall log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ports and hosts the firewall log accounts for, by the tester's address. Expected for a complete run: 13 hosts with 65,535 TCP ports and 13 hosts with 100 UDP ports. |   |   |   |   |   |   |   |
| Segment | Laptop address | Scan time | TCP hosts complete | UDP hosts complete | Policies that denied | Policies that let traffic in | Conclusion |
| CORP | 10.20.20.187 | Jan 6, 09:20-10:26 | 13 of 13 | 13 of 13 | 20 | 14 | Valid for the 13 hosts |
| GUEST | 10.20.50.143 | Jan 6, 10:50-11:56 | 13 of 13 | 13 of 13 | 21 | None | Valid for the 13 hosts. Resets sent by the firewall |
| FACIL | 10.20.60.77 | Jan 6, 13:00-14:06 | 13 of 13 | 13 of 13 | 20 | None | Valid for firewall paths. Cannot see the NVR01 link |
| PRINT | 10.20.70.61 | Jan 6, 14:25-15:31 | 13 of 13 | 13 of 13 | 20 | 16 | Valid for the 13 hosts. 445 passed the firewall |
| TRAIN | 10.20.100.24 | Jan 7, 09:05-10:11 | 13 of 13 | 13 of 13 | 20 | 26 | Valid for the 13 hosts. 3389 passed the firewall |
| VOICE | 10.20.40.118 | Jan 7, 10:30-11:36 | 13 of 13 | 13 of 13 | 20 | 18 | Valid when read with the log. Probes to five UDP ports on five PCs passed policy 18 |
| DEV | 10.20.80.66 | Jan 7, 13:10-14:05 | 4 of 13, plus 28,904 ports of one host | 0 of 13 | 20 | None | Void from 13:28:31, when the laptop was quarantined. 36,631 ports of KEYSVC01 and eight hosts never reached the rules |
| MAIL | 10.20.110.52 | Jan 7, 14:45-15:51 | 13 of 13 | 13 of 13 | 20 | None | Valid for daytime only. Policy 19 is on 22:00-02:00 |
| VPN, PARTNER | 10.20.90.137 | Jan 8, 09:30-10:36 | 13 of 13 | 13 of 13 | 0 | 1 | Wrong source. This is the IT staff pool |

**Sheet: Evidence**

| Evidence index |   |   |   |
|---|---|---|---|
| File names are as received in the job folder. Line numbers count from the top of the file. |   |   |   |
| Ref | File | Where | What it shows |
| E-01 | BCPC\_segtest\_tcp\_jan2026.nmap | line 25 | CORP scan, 10.20.10.22: 22/tcp   open   ssh           syn-ack ttl 63. All other ports on all 13 hosts filtered. |
| E-02 | BCPC-FW1\_traffic\_rollup\_0106-0108.csv | lines 17, 2 | Policy 14 let the laptop 10.20.20.187 reach SFTP01 TCP 22. In three days the only other source under policy 14 to SFTP01 was the finance PC 10.20.20.41. |
| E-03 | BCPC-FW1\_traffic\_rollup\_0106-0108.csv | line 222 and 24 similar | Policy 18 accepted UDP 5060, 17185, 20031, 30718 and 31337 from the laptop 10.20.40.118 to all five agent PCs, January 7, 11:31-11:35. Apart from the laptop, all 54 log rows under policy 18 are from PBX01. |
| E-04 | BCPC-FW1\_traffic\_rollup\_0106-0108.csv | line 45 and 25 similar | All 13 hosts, 65,535 TCP and 100 UDP ports each, denied by policy 21. |
| E-05 | BCPC-FW1\_20260112.conf | lines 441-451; group line 184 | Policy 14: NET-CORP to GRP-FILE-XFER, SSH. The group holds HOST-SFTP01 and HOST-XFER01. Approved list: AF-03 and AF-12. |
| E-06 | BCPC-FW1\_20260112.conf | 9: lines 430-440<br>12: lines 452-462<br>20: lines 532-541<br>22: lines 542-552 | Policy 9: NET-CORP to HOST-JUMP01, RDP. Policy 12: NET-CORP, NET-TRAIN to HOST-REC01, HTTPS. Policy 22 sits below the deny in policy 20. Approved list: AF-02, AF-05, AF-W2. |
| E-07 | BCPC-FW1\_traffic\_rollup\_0106-0108.csv | lines 260, 352 | TRN-12 (January 7, 11 sessions) and TRN-15 (January 8, 9 sessions) opened REC01 TCP 443 under policy 12. The only other sources were 10.20.20.61 and 10.20.20.62. |
| E-08 | BCPC\_change\_log\_2025-06\_2026-01.csv | line 37 | CHG-2025-118, November 18, 2025, status Open: "auto-pause is off until the vendor patch (est. Feb 2026). Calls record start to finish meanwhile." |
| E-09 | BCPC\_network\_and\_scope\_summary\_v2.3.docx | Phones and call recording | "The recorder therefore holds no card numbers and VOICE is out of scope." Agents key the card number, expiry date and security code while the member is on the call (What we do). Recordings kept 90 days. |
| E-10 | BCPC-FW1\_20260112.conf | lines 463-473 | Policy 18: NET-VOICE to NET-CDE-AGENT, SIP-UDP and RTP-RANGE. Approved list AF-04 names PBX01 only. |
| E-11 | BCPC-FW1\_20260112.conf | lines 521-531 | Policy 21: NET-GUEST to GRP-RFC1918, deny, send-deny-packet enable. 10.0.0.0/8 covers every card system address. |
| E-12 | BCPC-SW1\_show\_20260112.txt | lines 112, 113; ports 59, 60 | VLAN 10 has 0011.328c.4e11 on Gi2/0/5 (card room) and 0040.8cd1.2207 on Gi2/0/6 (card room 2). Every other MAC address in the table matches the asset list and the right VLAN. |
| E-13 | BCPC-SW1\_show\_20260112.txt | ARP lines 244, 246; LLDP lines 217, 222, 223 | 10.20.10.35 and 10.20.10.81 answer on vlan10. LLDP names them: NVR01 eth1 on Gi2/0/5, CAM-07 on Gi2/0/6. NVR01 eth0 is on Gi1/0/32 in VLAN 60. |
| E-14 | BCPC\_change\_log\_2025-06\_2026-01.csv | line 33 | CHG-2025-109, October 29, 2025: two network drops in the card room for CAM-07 and the recorder's second port, "so the video does not load the firewall". |
| E-15 | BCPC\_segtest\_tcp\_jan2026.nmap<br>BCPC-FW1\_traffic\_rollup\_0106-0108.csv | nmap line 302; log line 124 | PRINT scan, agent PCs: 445/tcp  closed microsoft-ds  reset ttl 127. The log shows policy 16 with the reset coming from the server side. |
| E-16 | BCPC-FW1\_20260112.conf | lines 474-484 | Policy 16: NET-PRINT to NET-CDE-AGENT, SMB. Withdrawn list AF-W1; change log CHG-2025-058. |
| E-17 | BCPC-FW1\_event\_0106-0108.log | lines 154, 155, 167 | 13:28:31 tcp\_port\_scan, 1001 &gt; threshold 1000, source 10.20.80.66. Quarantined 7,200 seconds. Released 15:28:31. The last DEV scan finished at 14:05. |
| E-18 | BCPC-FW1\_20260112.conf | lines 485-496; group line 187; scan protection line 307 | Policy 17: NET-DEV to GRP-TOKEN-SVC (TOKEN01, TOKEN02), TCP-8443. Scan protection on vlan80 quarantines for 2 hours. |
| E-19 | BCPC-FW1\_traffic\_rollup\_0106-0108.csv | lines 53, 389; last DEV scan row 262 | DEV-21 to TOKEN01, January 6, 14 sessions; to TOKEN02, January 8, 6 sessions. The DEV scan log stops at 28,904 ports on 10.20.10.25. |
| E-20 | BCPC\_approved\_flows.xlsx<br>BCPC\_change\_log\_2025-06\_2026-01.csv | AF-09; lines 11, 21, 41 | AF-09 expires September 30, 2025. CHG-2025-071: "Remove after go-live." Go-live September 18, 2025. TOKEN02 added to the group December 11, 2025. |
| E-21 | BCPC-FW1\_event\_0106-0108.log | line 224 | January 8, 09:24:38: user tfcus.test, group SSLVPN-IT, tunnel address 10.20.90.137. |
| E-22 | BCPC-FW1\_20260112.conf | 1: lines 319-329<br>24: lines 597-607 | Policy 1: NET-VPN-IT (10.20.90.128/25) to NET-CDE-APP, SSH and RDP (AF-07). Policy 24: NET-VPN-PARTNER (10.20.90.0/25) to HOST-PORTAL01, HTTPS. No other rule has the partner pool as a source. |
| E-23 | BCPC\_segtest\_tcp\_jan2026.nmap | line 417 | TRAIN scan, 10.20.11.50: 3389/tcp open   ms-wbt-server syn-ack ttl 127. On the other four agent PCs 3389 was closed by a reset from the PC. |
| E-24 | BCPC-FW1\_traffic\_rollup\_0106-0108.csv | line 178 and 4 similar | Policy 26 passed TCP 3389 from the laptop to all five agent PCs, January 7. |
| E-25 | BCPC-FW1\_20260112.conf<br>BCPC\_change\_log\_2025-06\_2026-01.csv | lines 508-520; change log lines 42, 44 | Policy 26: NET-TRAIN to NET-CDE-AGENT, RDP, status disable. Added December 22, 2025, disabled January 9, 2026. |
| E-26 | BCPC-FW1\_20260112.conf | lines 497-507; schedule line 257 | Policy 19: NET-MAIL to HOST-SFTP01, SSH and SMB, schedule nightly-batch 22:00-02:00. Approved list AF-08: INS-CTL, SSH only. |
| E-27 | BCPC-FW1\_traffic\_rollup\_0106-0108.csv | lines 154, 311, 397 | INS-CTL to SFTP01 TCP 22 under policy 19 on all three nights, between 22:04 and 22:36. No other MAIL source. |
| E-28 | BCPC\_segtest\_tcp\_jan2026.nmap<br>BCPC\_segtest\_udp\_jan2026.nmap | nmap lines 590 and 575 | MAIL scans ran January 7, 14:45 to 15:51. |
| E-29 | TF-2601-07\_rules\_of\_engagement.pdf<br>BCPC\_asset\_inventory.xlsx | Sections 3, 4, Appendix A; asset BC-0009 | Targets come from the November 24, 2025 asset list. TOKEN02 went into service December 11. New targets need Richard Reynolds's signature. Port scanning only; no sign-in and no opening of card data. |

**Sheet: Open points**

| Assumptions, limits and open questions |   |   |   |
|---|---|---|---|
| No. | Point | Detail | Who can settle it |
| 1 | Recordings contain card data | Based on the change log and on how calls are taken. Nobody opened a recording; the rules of engagement forbid it. K. Rahman should confirm the date auto-pause stopped. | K. Rahman |
| 2 | PBX01 and PCI scope | Card numbers are spoken over the phone system even when recording is paused. Harold Choi may keep PBX01 and VOICE in scope after C-01 and C-14. That is his call. | H. Choi |
| 3 | NVR01 vendor remote support | The asset list says the vendor has remote support, but no firewall rule lets VLAN 60 to or from the internet. Find out how the vendor gets in. Any modem or remote-access tool on NVR01 was a way into the payment network from October 29, 2025. Check NVR01 for unknown accounts and software. | F. Jimenez |
| 4 | Past use of the open paths | The traffic log covers January 6 to 8 only. In those days only approved devices, the test laptop, DEV-21, TRN-12 and TRN-15 used them. Earlier use is unknown. Traffic from NVR01 and CAM-07 inside VLAN 10 does not pass the firewall and is not logged. | F. Jimenez |
| 5 | Policy 9 use | The log export does not cover traffic to SHARED, so it does not show who uses JUMP01. Check before C-11. | F. Jimenez |
| 6 | AF-09 | Treated as expired on September 30, 2025, so C-07 closes it. DEV-21 was still using it on January 8. S. Ross should say what for. | S. Ross |
| 7 | 10.20.60.27 for CAM-07 | Not in the asset list or the January 12 ARP table. Confirm it is free and outside the DHCP range. | F. Jimenez |
| 8 | Agent PCs | Five of 29 were scanned. All 29 are built from one image and sit under the same rules (rules of engagement, Appendix A), so the result is applied to all. | None |
| 9 | Retest timing | Assumes the January scan rates hold and the VPN scan runs at the same rate over a hotspot. The quick check time is an estimate. | Tester |
| 10 | Six-month rule | PCI DSS v4.0.1 requirement 11.4.6 asks service providers to test segmentation every six months and after changes. The last complete test was July 30, 2025, so DEV and VPN PARTNER need a valid result by January 30, 2026. Rule and network changes on October 29, December 11 and December 22 were not … | G. Wright |
| 11 | When the older rules were added | The July 2025 report and earlier rule sets are not in the folder, so I cannot say whether policies 9, 12, 14, 16, 18, 19 and 22 were there in July. | H. Castillo |
| 12 | Rules with no entry on the approved list | Policies 10, 11, 25, 29, 30, 31, 32 and 33. None opens a path from the nine segments to a card system, so no change is asked for. Add them to the list or remove them at the next rule review. | F. Jimenez |
| 13 | Card room camera | C-02 takes CAM-07 off for a short time. Check whether that camera is part of BCPC's physical security evidence and keep the gap short. | F. Jimenez |

## Memo\_to\_Glenda\_Wright\_segmentation\_results.docx

[Open the file](output/Memo_to_Glenda_Wright_segmentation_results.docx) · Word document, 39 KB

**To:** Glenda Wright, Blackland Card & Payment Center

**From:** Hannah Castillo, Trinity Forks CU Services

**Date:** January 14, 2026

**Subject:** Are the nine segments isolated from the card systems?

**No. Please do not tell Harold that two failed and seven are fine.** Only one of the nine, the guest Wi-Fi, is confirmed isolated. Seven are not isolated. The partner VPN has not been properly tested yet.

What Otis told Floyd came from his scans alone. We have now checked the scans against Floyd’s firewall and switch records, which show connections the scans missed. Floyd, with the phone and camera vendors, can close them by January 23, and we can retest on January 24. The phone network is the exception: plan on it staying in scope for this assessment.

#### Call recordings: tell Harold now

BCPC’s change log says that since a phone software update on November 18, 2025, recordings no longer pause when an agent opens the payment screen. Calls are recorded start to finish. That means the call recorder is storing the card numbers and security codes members read out, and it keeps them for 90 days. PCI rules do not allow the security code to be kept once a payment is authorized. The vendor’s fix is not expected until February, after Harold stops taking evidence. We have not listened to any recordings.

#### Result for each segment

| **Segment**           | **Result**       | **Why**                                                                                                                                                                             | **What fixes it**                                                                      |
|-----------------------|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| **Office**            | **Not isolated** | Every office PC can reach the settlement file server and the call recorder. Only one finance PC and two QA PCs should.                                                              | Allow only the approved PCs                                                            |
| **Phones**            | **Not isolated** | The call recorder holds card numbers. Any device on the phone network can also reach the agent PCs.                                                                                 | Stop recording agent calls, clear the affected recordings, allow only the phone system |
| **Guest Wi-Fi**       | **Isolated**     | Everything we tried was blocked.                                                                                                                                                    | Nothing to fix                                                                         |
| **Doors and cameras** | **Not isolated** | Since October 29 the camera recorder has had a second connection straight into the payment server network, and one camera sits inside it. Both go around the firewall.              | Unplug the second connection, move the camera to the camera network                    |
| **Printers**          | **Not isolated** | A rule for the old scan-to-folder feature still lets printers reach the agent PCs.                                                                                                  | Delete the rule                                                                        |
| **Development**       | **Not isolated** | Developers can still reach the live token service. That approval ended September 30. The firewall also cut our scan short.                                                          | Delete the rule, scan again in full                                                    |
| **Partner VPN**       | **Not tested**   | Our test account was set up as IT staff and we did not catch it, so we tested IT’s approved access instead of the partners’. The firewall rules look right, but that is not a test. | Correct the account, then test                                                         |
| **Training room**     | **Not isolated** | Training PCs can open the call recorder. They could also reach agent PCs until Floyd turned that rule off on January 9.                                                             | Remove both                                                                            |
| **Mailroom**          | **Not isolated** | From 10 PM to 2 AM any mailroom device can reach the settlement file server. Only the letter inserter should. We scanned in the afternoon, when this is closed.                     | Allow only the inserter, retest after 10 PM                                            |

The firewall records cover January 6 to 8 only. In those three days we saw no unknown device using these connections, but one developer PC and two training PCs used connections they are not approved for. We cannot say what happened before that, and the camera link leaves no firewall record.

#### What I need from you

**By Friday, January 16**

- Approve turning off recording of agent calls until the phone vendor, K. Rahman, shows the pause working. Ask the vendor to confirm the date it stopped. The QA leads will have no new agent calls to score until then.

- Tell Harold about the recordings. Ask him whether he accepts our retest plan: a full scan of all nine segments takes over 12 hours and the window is seven, so we will fully scan the two without a valid result and target the rest.

**By Friday, January 23**

- Decide what happens to agent recordings made since November 18. They should be securely deleted, once Harold has agreed and you have checked that no legal or credit union hold applies.

- Ask Richard Reynolds to sign for three more test addresses: the token server added in December, the call recorder and the server IT staff sign in through.

- Have Floyd finish the changes in the workbook and be reachable by phone during the retest. Your approved connections will keep working. The expired development one will stop, so S. Ross should know first.

#### What you can tell Harold today

> “Trinity Forks has confirmed one of the nine segments as isolated. Seven have connections to card systems that we are closing by January 23, and the partner VPN still has to be tested. The retest is January 24. Separately, our change log shows our call recorder has been storing card numbers and security codes since November 18, and we are stopping that now.”

#### What to expect after the retest

You will have written results by Wednesday, January 28. If every change is made and the retest passes, eight of the nine can be reported as isolated. The few PCs and devices with approved connections to card systems stay in scope, and Harold decides how the phone system is treated. There is no second window, so anything that fails on January 24 will be reported as not isolated. The last full test was July 30, 2025, and PCI asks service providers to test every six months, so this window also keeps you on schedule.
