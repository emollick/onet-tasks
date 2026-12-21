# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Action\_4.1\_register\_gateways\_work\_plan.xlsx

[Open the file](output/Action_4.1_register_gateways_work_plan.xlsx) · Excel workbook, 65 KB

**Sheet: Register**

| Register of reader items, 8 December 2025 to 16 January 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 54 items, newest first. 35 apply to us and 19 do not. "Step" refers to the Work plan sheet. |   |   |   |   |   |   |   |   |
| Checked against the asset register (9 January), device export and cellular usage (15 and 16 January), firewall configuration (12 January) and package lists (16 January). |   |   |   |   |   |   |   |   |
| Item | Date | Source | Title | Applies to us | Reason | Our equipment concerned | What is to be done | When |
| R-2337 | 2026-01-16 | The Patch Desk, weekly | Corrections and the week ahead | Yes | Covers three things we run. It corrects its own advice of 9 January on both counts that matter to us. | RX-40 gateways, FW-A/B, Windows servers | Follow the makers' notices (R-2325, R-2324, R-2328), not the digest. RX-40 gets 5.8.4. | Step 3, 33, 53 |
| R-2336 | 2026-01-16 | Brightwater Software | npm package incident: what we know | No | We have no Node.js build machines, and no Node.js on the published package lists for WEB-1 and MQTT-1. | None | Nothing. | No action |
| R-2335 | 2026-01-16 | Windows Release Digest | January updates: known issues so far | Yes | We run Server 2022 and Windows 11. No fault is listed for Hyper-V hosts or domain controllers. The DCOM remark is the Ondine fault in R-2328. | HV-1, HV-2, DC-1, SCADA-1, SCADA-2, LT-01 to LT-06 | Update DC-1 on 22 January. SCADA servers only after HF-31. Hosts in March. | Step 6, 21, 47, 54 |
| R-2334 | 2026-01-15 | Ferrand Automation | Security note FA-26-01: PLC-220 firmware 4.11.1 | No | We have no Ferrand controllers. | None | Nothing. | No action |
| R-2333 | 2026-01-15 | Plains Weather Desk | Outlook for Oklahoma, 20 January to 2 February | Yes | B-7 stops planned work while a storm warning is in effect. The front falls between the visits of 22 January and the 29 January window; a second system may fall on 3 February. | All site visits and windows | Most urgent visits on 21 and 22 January. Alternate dates named. Weather decisions on 28 January and 2 February. | Step 30, 41 |
| R-2332 | 2026-01-15 | Control System Watch | Reminder: ransomware crews are reading your portal login page | Yes | Our portal login is open to the internet. Our records do not show whether it has a second factor, or whether any backup is kept offline. | WEB-1, NAS-1, BK-1 | Find out and report at close-out. | Step 57 |
| R-2331 | 2026-01-15 | Luxmoor Networks, Security Notices | LUX-2026-01: Controller login rate limit | No | It concerns controllers that customers host themselves. None is in the asset register, and our access points show "Auto (controller)", so I take it we use the Luxmoor cloud, updated 12 January. | AP-1, AP-2 | Nothing. | No action |
| R-2330 | 2026-01-15 | Perimeter Daily | Kestrane changes its mind on who is affected | Yes | Press report of R-2324. We are in the group it describes: a mobile VPN profile deleted, site tunnels still in place. | FW-A, FW-B | See R-2324. | Step 3 |
| R-2329 | 2026-01-15 | Ondine Automation Technical Support | Ondine SCADA 2022 R2 SP2: installation summary | Yes | We run the redundant pair it describes, on SP1. | SCADA-1, SCADA-2 | SP2, then HF-31, then the Windows update. SCADA-2 first, switch over in a window, then SCADA-1. Finish within 14 days. | Step 47, 52, 54 |
| R-2328 | 2026-01-15 | Ondine Automation Technical Support | TSB-26-003: January 2026 Windows updates and Alarm Callout | Yes | Both nodes are 2022 R2 SP1 on Server 2022 and run Alarm Callout. SCADA-2 updates itself after 14 days and would take the January update and restart on Sunday 1 February at 3:00 a.m. It would then report healthy and place no calls. There is no hotfix for SP1. | SCADA-1, SCADA-2 | Stop automatic updates on SCADA-2 today. SP2 and HF-31 before the Windows update. Make a real test call after the switch. | Step 6, 20, 47, 52, 54 |
| R-2327 | 2026-01-14 | Kestrane PSIRT | KSA-2026-003 rev 1.0: KeOS 7.6 web filter memory leak | No | KeOS 7.6 only. We run 7.4.8. | None | Nothing. | No action |
| R-2326 | 2026-01-14 | Packet and Pole | Marlinko pulls 5.10.2 for the RX-40 | Yes | 168 of our 198 active gateways are RX-40. | All RX-40 | Never install 5.10.2 on an RX-40. Trial first: bench, then site visits, then batches. | Step 10, 33 |
| R-2325 | 2026-01-14 | Marlinko Security | MSA-2026-001 rev C: RX Series Remote Administration, command injection | Yes | 160 active gateways run an affected release (5.4.0 to 5.8.2 on RX-40, 5.6.3 to 5.10.1 on RX-55). The remote page is on for 54, and 23 of those have public addresses. Two show the use the notice describes: GW-137 and GW-177. The other 38 run 5.2.4, which is not affected, but they become affected … | 160 gateways; GW-137 and GW-177 show signs of entry | Remote page off by template today. Exchange the two entered units: firmware alone leaves added users and packages in place. Then 5.8.4 (RX-40) and 5.10.2 (RX-55): 78 gateways by 13 February, 120 in March. | Step 5, 12, 13, 33, 53 |
| R-2324 | 2026-01-14 | Kestrane PSIRT | KSA-2026-002 rev 2.0: KeOS IKE responder, remote code execution | Yes | We run 7.4.8. The pair had the remote-access profile RA-STAFF until 18 November 2025, shows no factory default since, and still has five site tunnels. Revision 2.0 makes that affected. IKE is open to any address on both outside lines. | FW-A, FW-B | Limit IKE to the five known partners today. Look for signs of entry. Upgrade the pair to 7.4.11 on 3 February. | Step 3, 4, 42, 44 |
| R-2323 | 2026-01-13 | Windows Release Digest | January 2026 security updates: more than 100 fixes, one already in use | Yes | We run the products named. The stricter DCOM check is the cause of R-2328. | DC-1, HV-1, HV-2, SCADA-1, SCADA-2, LT-01 to LT-07 | As for R-2335. Laptops update themselves, except LT-06 and LT-07 (see R-2310). | Step 6, 11, 21, 47, 54 |
| R-2322 | 2026-01-13 | Vantry Virtualization | VVSA-2026-0001: guest escape in Vantry ESX-class hosts | No | Our hosts run Hyper-V. | None | Nothing. | No action |
| R-2321 | 2026-01-12 | Debian security list digest | DSA digest, 5 to 11 January | No | Desktop packages, not installed on our servers. Nothing is waiting on MQTT-1 or WEB-1 (checked 16 January). | None | Nothing. Run the same check on FM-1, whose package list was not in the folder. | Step 35 |
| R-2320 | 2026-01-12 | Corriden Trust, Service Updates | CT-26-02: 200-day limit on public TLS certificates from 15 March | Yes | We buy public certificates from Corriden. Those we hold keep their dates. | Broker certificate (ends 14 August 2026), portal (14 January 2027), push | No action now. Set up automatic renewal before the broker certificate is due. | After 13 February |
| R-2319 | 2026-01-12 | Plains Cellular IoT, Status | Planned core work, 27 January | Yes | All our lines are with Plains and all sites are in its three area codes. Sessions may drop once. The old certificate chain is still good on that date, so gateways should return. | All gateways | No transfers that night. Check the count at noon on 27 January. Customers are told in the notice. | Step 25 |
| R-2318 | 2026-01-09 | Carrack Software | KB-7719: Backup &amp; Replicate 12, remote code execution by domain users | No | BK-1 is 12.2, which is in the affected range, but it is in a workgroup and not joined to the domain. | BK-1 | Keep it out of the domain. Move to 12.3.1 at the next routine update. | No action |
| R-2317 | 2026-01-09 | The Patch Desk, weekly | Two to do now | Yes | Both products are ours, but both pieces of advice are wrong for us: 5.10.2 damages RX-40s, and "relax" does not hold for a firewall that once had a mobile VPN. Corrected by R-2337. | RX gateways, FW-A/B | Do not follow. | Step 3 |
| R-2316 | 2026-01-09 | Marlinko Support Forum | Thread: RX-40 boot loop after 5.10.2 | Yes | First report of the RX-40 boot loop. Confirmed by the maker on 14 January. | All RX-40 | As for R-2326. | Step 10 |
| R-2315 | 2026-01-08 | Kestrane Product Notices | KeOS 7.4.11 available | Yes | This is the release our pair needs. It was built on 8 January, before our contract ends on 31 January, so it will install with or without renewal. Moving from 7.4.8 drops all sessions once (up to 12 minutes) and disables tunnels that use 3DES or groups 1, 2 or 5: Stroud Basin, Antelope Hills, … | FW-A, FW-B; tunnels stroud-basin, antelope-hills, quartz-draw | Change the Stroud Basin and Quartz Draw tunnels first. Put Antelope Hills on the portal. Set preempt off on both members. Upgrade on 3 February. | Step 14, 19, 22, 42, 44, 45 |
| R-2314 | 2026-01-08 | Kestrane PSIRT | KSA-2026-002 rev 1.0: KeOS IKE responder, remote code execution | Yes | Replaced by R-2324. By this first text we looked safe: every tunnel has a fixed peer and no remote-access profile remains. | FW-A, FW-B | Do not rely on it. See R-2324. | Step 3 |
| R-2313 | 2026-01-07 | Perimeter Daily | Exploited: 9.8 bug in Marlinko gateways. Update to 5.10.2 today | Yes | Our product, wrong advice: 5.10.2 for the whole fleet in one night would have damaged RX-40s. "Lucky" 5.2 gateways are the ones that will refuse the broker after 8 February. | RX gateways | Do not follow. See R-2325. | Step 5 |
| R-2312 | 2026-01-07 | Marlinko Security | MSA-2026-001 rev A: RX Series Remote Administration, command injection | Yes | Replaced by R-2325, which changes the affected range and the RX-40 fix. The workaround still stands. | RX gateways | See R-2325. | Step 5 |
| R-2311 | 2026-01-06 | Windows Release Digest | Secure Boot certificates from 2011 start to expire in June 2026 | Yes | Both hosts have Secure Boot on and servers do not get the new certificates by themselves. | HV-1, HV-2 | Dell firmware, then the Windows setting, in the March window. Must be done before June. Laptops get theirs from Windows Update. | After 13 February |
| R-2310 | 2026-01-05 | Windows Release Digest | Windows 10, three months on | Yes | LT-07 is Windows 10 and enrolled in nothing since October, so it has had no fixes. It is also our only laptop with the gateway USB loader. | LT-07 | Enroll it in Extended Security Updates and prepare a second laptop. Separately, LT-06 is on Windows 11 23H2; I understand Microsoft ended updates for that release on Pro in November 2025, so move it to a current one. | Step 11, 16 |
| R-2309 | 2026-01-05 | Tarnholm Field Notices | FN-2026-002: TS-5000 line cards, fan speed reported as zero | No | TS-5000 only. Ours are TS-2400 family. | None | Nothing. | No action |
| R-2308 | 2026-01-02 | Cordwain Voice | Scheduled maintenance, hosted phone platform | Yes | Our phones are on this platform. The work was on 10 January and is past. | PH-1 | Nothing further. Report any handset that did not register again. | Past |
| R-2307 | 2025-12-30 | Marlinko Support Forum | Thread: RX-40 traffic through the roof since the weekend | Yes | The same pattern as GW-137 and GW-177: RX-40, public address, sudden traffic from late December. Their normal month is about 18 MB; they used 338 and 301 MB in the last 7 days. GW-022 and GW-071 are also high but steady and explained in the register. | GW-137, GW-177 | Exchange both on 21 January. Cover the data pool. | Step 1, 8, 12, 13 |
| R-2306 | 2025-12-29 | Perimeter Daily | Old OpenSSH still everywhere: are you one of the 700,000? | No | The banner shows 9.2, but Debian repaired this fault inside its 9.2 package (deb12u3). We run deb12u7. | WEB-1, MQTT-1 | Nothing. Do not build OpenSSH from source. | No action |
| R-2305 | 2025-12-23 | Hivelink Project | Hivelink broker 5.7.3 released | No | Another product. Our broker is Mosquitto. | None | Nothing. | No action |
| R-2304 | 2025-12-22 | Perimeter Daily | Holiday phishing: fake parcel notices carry remote access tools | Yes | Staff receive parcel messages like anyone else. | LT-01 to LT-07 | One reminder to staff. | Step 16 |
| R-2303 | 2025-12-22 | Volterre Support | VSN-2025-09: Network Management Card 3, SNMP settings write | Yes | UPS-1 is an NMC-3 on 2.1.4 with the factory SNMP strings, so anyone who reaches it can turn outlets off. It is on the server management network, not on the internet. UPS-2 is an NMC-2 and not affected. | UPS-1 | Change the strings, turn SNMP v1 off if possible, firmware 2.2.0. | Step 16 |
| R-2302 | 2025-12-19 | Arcturus Networks PSIRT | ASA-2025-77: Arcturus branch routers, command injection in web page | No | We have no Arcturus routers. | None | Nothing. | No action |
| R-2301 | 2025-12-19 | The Patch Desk, weekly | Last one before the break | Yes | A digest of other items in this list. | FM-1, switches, push certificate, FW-A/B | See R-2295, R-2297, R-2299 and R-2293. "Reload when convenient" is not safe for SW-CORE-1. | Step 32 |
| R-2300 | 2025-12-18 | Control System Watch | Totalis FC-7 flow computers: web page shows operator PIN | No | No Totalis equipment is in our register. | None | Nothing. | No action |
| R-2299 | 2025-12-18 | Corriden Trust, Service Updates | CT-25-46: Client authentication to be removed from public TLS certificates | Yes | Our hourly push to Cottonwood Flat identifies itself with a public Corriden certificate, which ends on 19 February. One issued from 1 February would not work for this. The broker and portal certificates are for servers and are not affected. | push.deepforktelemetry.com on WEB-1 | Order a new one on 21 January, same subject name (\$96). Move to a private CA within the year. | Step 15, 29 |
| R-2298 | 2025-12-17 | Packet and Pole | Cellular IoT prices in 2026: what the carriers are telling us | Yes | Our pool stops all lines at 100 percent. | Plains pool, 200 lines | Read it daily to 27 January, then every week. | Step 1 |
| R-2297 | 2025-12-17 | Tarnholm Field Notices | FN-2025-118: TS-2400 family stops forwarding after long uptime | Yes | All three switches are in the affected range. The count returns to zero 497.1 days after a start. SW-CORE-1 started 21 September 2024 at 2:10 p.m., so it stops on Saturday 31 January at about 3:38 p.m., and with it both firewalls and all servers. SW-COLO-1 is due 28 October 2026 and SW-CORE-2 on 15 … | SW-CORE-1, SW-CORE-2, SW-COLO-1 | TOS 3.9.5 on SW-CORE-1 in the 29 January window, the only ordinary one before it stops. The other two on 12 February. | Step 32, 56 |
| R-2296 | 2025-12-16 | Marlinko Product News | Fleet Manager 4.6 is here | Yes | FM-1 runs 4.5.2. The advertisement leaves out that 4.6 stops managing gateways below 5.4 and that there is no way back. | FM-1 | Upgrade, but only after the 38 gateways on 5.2.4 have moved up. | Step 35 |
| R-2295 | 2025-12-16 | Marlinko Security | MSA-2025-014: Fleet Manager, stored script in device notes | Yes | FM-1 is 4.5.2. A login is needed, there are two logins, and it is not reachable from outside, so this fault is not urgent. We need 4.6.1 for its trust store feature. | FM-1 | As for R-2296. | Step 35, 36 |
| R-2294 | 2025-12-15 | Debian security list digest | DSA digest, 8 to 14 December | No | Desktop packages, not installed on our servers. Security updates install by themselves. | None | Nothing. | No action |
| R-2293 | 2025-12-15 | Kestrane Product Notices | End-of-life dates for K200 series (K210, K220) | Yes | Our pair is K210. Fixes for 7.4 end on 30 June 2026 and 7.6 will not run on it. Trade-in prices end on 31 May and need a current contract; ours ends on 31 January. | FW-A, FW-B | Renew by 30 January. Order K310 replacements by 31 May. | Step 34. Also after 13 February |
| R-2292 | 2025-12-12 | Dunmere Product Security | DSA-25-22: DunOS photo and media add-ons, remote code execution | No | The photo and media add-ons are not installed and the unit is not on the internet. | NAS-1 | Nothing. Do not install them. | No action |
| R-2291 | 2025-12-12 | The Patch Desk, weekly | This week in one page | No | Our SSL portal is off, the NAS add-ons are not installed, and we have no Server 2012 R2. | None | Nothing beyond the browser reminder. | No action |
| R-2290 | 2025-12-11 | Control System Watch | Ferrand PLC-200 and PLC-220: hard-coded maintenance password | No | We have no Ferrand controllers. | None | Nothing. | No action |
| R-2289 | 2025-12-11 | Corriden Trust, Service Updates | CT-25-44: Retirement of Corriden Global Root G1 | Yes | The broker sends the copy signed by G1, which ends on Sunday 8 February at 6:00 p.m. our time. From then any gateway that reconnects will refuse it, and cannot then be managed from the office. The G2 copy is the cure, but 99 active gateways (38 on 5.2.4, 61 on 5.4) do not hold Root G2. The push … | MQTT-1, 99 gateways, push certificate | Upgrade the 38. Send Root G2 to the rest through Fleet Manager 4.6.1. Change the chain file on 3 February, alternate 5 February. | Step 17, 18, 26, 33, 35, 36, 41, 43, 50 |
| R-2288 | 2025-12-10 | Perimeter Daily | Perfect 10: drop everything and patch your Kestrane firewalls | No | Press version of R-2287. "Assume you are affected" does not hold: our SSL portal is off. | FW-A, FW-B | Nothing. | No action |
| R-2287 | 2025-12-10 | Kestrane PSIRT | KSA-2025-031 rev 1.0: KeOS SSL portal authentication bypass | No | 7.4.8 is in the range, but the SSL portal has been disabled since 18 March 2025 and the configuration of 12 January confirms it. | FW-A, FW-B | Keep it off. 7.4.11 also removes the fault. | Step 44 |
| R-2286 | 2025-12-09 | Windows Release Digest | December 2025 security updates are out | Yes | We run these products. The servers were restarted between 11 and 28 December, after the release, which fits with the update being installed. LT-07 will not have had it. | HV-1, HV-2, DC-1, SCADA-1, SCADA-2, LT-01 to LT-07 | Confirm in the update history. Replaced by the January update (R-2323). | Step 21 |
| R-2285 | 2025-12-08 | Luxmoor Networks, Security Notices | LUX-2025-19: AP-7 and AP-7 Pro, denial of service in 6 GHz radio | No | Our access points are AP-6, which have no 6 GHz radio. | AP-1, AP-2 | Nothing. | No action |
| R-2284 | 2025-12-08 | Perimeter Daily | Browser makers ship December security updates | Yes | Office laptops use these browsers. They update themselves. | LT-01 to LT-07 | Restart the browser. | Step 16 |

**Sheet: Gateways**

| Gateways that need work |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every gateway in service needs some work, because none yet runs the corrected firmware. 207 rows: 198 active, 5 shut-in, 4 spares. The 5 decommissioned units are left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Firmware is what each unit reported on 16 January, not the August audit, which is out of date for 24 units. RX-40 revision C units below 5.8.2 report signal 6 dB too strong (MLX-8512); column M corrects this. Below -112 dBm nothing is sent over the air. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Group |   | Count | Meaning |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 Signs of entry |   | 2 | Usage shows signs of entry by an outsider. Exchange on 21 January. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 On 5.2, at the site |   | 16 | On 5.2.4 and cannot be done over the air. Two steps at the site by 28 January; must be finished by 2 February. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 On 5.2, over the air |   | 22 | On 5.2.4. First step in the 29 January window, then the root certificate. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 Needs root certificate |   | 61 | On 5.4. Must hold the root certificate, or be on 5.8.4, before 3 February. |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 Firmware only |   | 97 | Already holds the root certificate. Final firmware by date shown. |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 Shut-in |   | 5 | Do not restore the line until the unit has been upgraded at the panel. |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 Spare |   | 4 | Bench work at the shop. |   |   |   |   |   |   |   |   |   |   |   |   |
| Total |   | 207 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset | Customer | Site | County | Status | H2S site | Model | HW rev | Serial | Firmware now | Boot-loader | Address | Signal, corrected (dBm) | Remote page (WAN) | How the work is done | Why at the site |
| DFT-GW-001 | Stroud Basin Energy | Barrow 3-2H | Lincoln | Active | No | RX-40 | C | RX40-24-03351 | 5.6.3 | 2.1 | Public static | -117 | Off: confirm 20 Jan | At the site, by USB | Weak signal |
| DFT-GW-002 | Stroud Basin Energy | Friesen Battery | Lincoln | Active | Yes | RX-40 | B | RX40-24-03126 | 5.8.2 | 1.9 | Private APN | -106 | Off: confirm 20 Jan | At the site, by USB | H2S site |
| DFT-GW-003 | Stroud Basin Energy | Friesen 27-1H | Payne | Active | No | RX-40 | B | RX40-25-01116 | 5.8.2 | 1.9 | Private APN | -94 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-004 | Stroud Basin Energy | Yandell 5-17 | Creek | Active | No | RX-55 | B | RX55-25-03802 | 5.8.2 | 2.1 | Public static | -97 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-005 | Stroud Basin Energy | Friesen 1-3 | Payne | Active | No | RX-40 | B | RX40-23-08712 | 5.4.6 | 2.0 | Private APN | -85 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-006 | Stroud Basin Energy | Regier 36-5H | Lincoln | Active | No | RX-40 | B | RX40-23-09502 | 5.2.4 | 1.9 | Private APN | -106 | Not in this release | Over the air |   |
| DFT-GW-007 | Stroud Basin Energy | Hajek 14-4H | Payne | Active | No | RX-40 | C | RX40-22-01137 | 5.2.4 | 1.9 | Public static | -88 | Not in this release | Over the air |   |
| DFT-GW-008 | Stroud Basin Energy | Lott 19-5H | Payne | Active | No | RX-40 | C | RX40-25-02556 | 5.8.2 | 2.0 | Private APN | -85 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-009 | Stroud Basin Energy | Friesen 8-2H | Payne | Active | No | RX-40 | C | RX40-23-04515 | 5.2.4 | 1.9 | Private APN | -116 | Not in this release | At the site, by USB | Weak signal |
| DFT-GW-011 | Stroud Basin Energy | Musgrove 21-3H | Creek | Active | No | RX-40 | C | RX40-25-02201 | 5.8.2 | 2.1 | Private APN | -88 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-012 | Stroud Basin Energy | Choate 32-5H | Lincoln | Active | No | RX-40 | B | RX40-25-06342 | 5.6.3 | 2.1 | Private APN | -91 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-013 | Stroud Basin Energy | Redwine 8-28 | Lincoln | Active | No | RX-40 | B | RX40-24-05673 | 5.4.1 | 2.0 | Private APN | -118 | Off: confirm 20 Jan | At the site, by USB | Weak signal |
| DFT-GW-014 | Stroud Basin Energy | Fransen 16-4H | Lincoln | Active | No | RX-55 | B | RX55-24-02280 | 5.8.2 | 2.2 | Private APN | -106 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-015 | Stroud Basin Energy | Svoboda 34-2H | Payne | Active | No | RX-55 | A | RX55-25-09014 | 5.8.2 | 2.2 | Private APN | -117 | Off: confirm 20 Jan | At the site, by USB | Weak signal |
| DFT-GW-016 | Stroud Basin Energy | Wingo Battery | Creek | Active | No | RX-55 | B | RX55-24-07361 | 5.6.3 | 2.2 | Private APN | -88 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-017 | Stroud Basin Energy | Crabtree 3-13 | Payne | Active | Yes | RX-40 | C | RX40-22-04438 | 5.2.4 | 1.9 | Public static | -110 | Not in this release | At the site, by USB | H2S site |
| DFT-GW-018 | Stroud Basin Energy | Crabtree 16-3H | Creek | Active | No | RX-55 | B | RX55-25-01776 | 5.10.1 | 2.1 | Public static | -101 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-019 | Stroud Basin Energy | Schroeder 19-5H | Payne | Active | No | RX-40 | C | RX40-24-05183 | 5.8.2 | 2.1 | Private APN | -82 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-020 | Stroud Basin Energy | Fransen 6-3 | Lincoln | Active | No | RX-40 | C | RX40-25-04996 | 5.6.3 | 1.9 | Private APN | -122 | Off: confirm 20 Jan | At the site, by USB | Weak signal |
| DFT-GW-021 | Stroud Basin Energy | Fransen 33-2H | Lincoln | Active | No | RX-55 | B | RX55-25-05473 | 5.8.2 | 2.1 | Private APN | -99 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-022 | Stroud Basin Energy | Kessler 21-2H | Creek | Active | No | RX-55 | B | RX55-25-06495 | 5.10.1 | 2.1 | Public static | -97 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-023 | Stroud Basin Energy | Boecker 16-1H | Creek | Active | No | RX-40 | C | RX40-22-01091 | 5.2.4 | 2.0 | Private APN | -114 | Not in this release | At the site, by USB | Weak signal |
| DFT-GW-024 | Stroud Basin Energy | Boecker 4-14 | Payne | Active | No | RX-40 | C | RX40-25-03485 | 5.6.3 | 1.9 | Public static | -107 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-025 | Stroud Basin Energy | Regier 26-4H | Lincoln | Active | No | RX-40 | B | RX40-25-03738 | 5.6.3 | 2.0 | Private APN | -111 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-026 | Stroud Basin Energy | Dilbeck CDP | Payne | Active | No | RX-40 | B | RX40-24-09716 | 5.8.2 | 2.0 | Public static | -91 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-027 | Stroud Basin Energy | Yandell Battery | Creek | Active | No | RX-40 | B | RX40-25-05805 | 5.6.3 | 1.9 | Private APN | -111 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-028 | Stroud Basin Energy | Dolese Rd 6-3H | Payne | Active | No | RX-40 | C | RX40-24-01246 | 5.6.3 | 1.9 | Private APN | -100 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-029 | Stroud Basin Energy | Wingo 4-3 | Lincoln | Active | No | RX-40 | B | RX40-24-04938 | 5.4.6 | 2.0 | Private APN | -106 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-030 | Stroud Basin Energy | Boecker 20-2H | Payne | Active | No | RX-40 | C | RX40-23-01129 | 5.2.4 | 1.9 | Public static | -114 | Not in this release | At the site, by USB | Weak signal |
| DFT-GW-031 | Stroud Basin Energy | Bierschenk 28-2H | Creek | Active | Yes | RX-40 | C | RX40-22-06550 | 5.2.4 | 2.0 | Private APN | -94 | Not in this release | At the site, by USB | H2S site |
| DFT-GW-032 | Stroud Basin Energy | Bierschenk 2-35 | Creek | Active | No | RX-40 | B | RX40-23-02551 | 5.4.6 | 2.0 | Private APN | -101 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-033 | Stroud Basin Energy | Teel 28-3H | Payne | Active | No | RX-40 | B | RX40-23-09340 | 5.4.6 | 2.0 | Private APN | -78 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-034 | Stroud Basin Energy | Nault 8-4H | Lincoln | Shut-in | No | RX-40 | C | RX40-24-08154 | 5.4.1 | 2.0 | Private APN |   | Off: confirm at visit | At the site, by USB |   |
| DFT-GW-035 | Antelope Hills Gathering | Musgrove 11-4H | Dewey | Active | No | RX-40 | C | RX40-25-06022 | 5.8.2 | 2.1 | Private APN | -111 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-036 | Antelope Hills Gathering | Boecker 1-4H | Ellis | Active | No | RX-40 | B | RX40-22-05866 | 5.2.4 | 1.9 | Public static | -88 | Not in this release | Over the air |   |
| DFT-GW-037 | Antelope Hills Gathering | McKnab 10-4H | Ellis | Active | No | RX-40 | B | RX40-25-05151 | 5.8.2 | 2.0 | Private APN | -106 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-038 | Antelope Hills Gathering | Dilbeck 8-27 | Dewey | Active | No | RX-40 | B | RX40-24-01435 | 5.8.2 | 1.9 | Public static | -103 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-039 | Antelope Hills Gathering | Nault Battery | Roger Mills | Active | No | RX-40 | B | RX40-24-07990 | 5.8.2 | 2.0 | Private APN | -91 | On: turn off 20 Jan | Over the air |   |
| DFT-GW-040 | Antelope Hills Gathering | Whitlow 36-4H | Dewey | Active | No | RX-40 | B | RX40-25-05457 | 5.6.3 | 1.9 | Private APN | -99 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-041 | Antelope Hills Gathering | Regier 30-4H | Roger Mills | Active | No | RX-40 | C | RX40-23-04752 | 5.2.4 | 2.0 | Private APN | -123 | Not in this release | At the site, by USB | Weak signal |
| DFT-GW-042 | Antelope Hills Gathering | Yandell 1-3H | Ellis | Active | No | RX-40 | B | RX40-23-09291 | 5.4.1 | 2.0 | Private APN | -99 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-043 | Antelope Hills Gathering | Fransen 1-18 | Roger Mills | Active | No | RX-40 | B | RX40-23-03758 | 5.4.1 | 2.0 | Private APN | -115 | Off: confirm 20 Jan | At the site, by USB | Weak signal |
| DFT-GW-044 | Antelope Hills Gathering | Dilbeck 6-14 | Roger Mills | Active | No | RX-40 | B | RX40-25-08706 | 5.8.2 | 2.0 | Private APN | -91 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-045 | Antelope Hills Gathering | Boecker 9-5 | Ellis | Active | No | RX-40 | A | RX40-23-01349 | 5.4.6 | 1.8 | Private APN | -94 | Off: confirm 20 Jan | At the site, by USB | Bootloader 1.8 |
| DFT-GW-046 | Antelope Hills Gathering | Kessler 16-5H | Roger Mills | Active | No | RX-40 | B | RX40-23-07249 | 5.4.6 | 1.9 | Private APN | -111 | Off: confirm 20 Jan | Over the air |   |
| DFT-GW-047 | Antelope Hills Gathering | Osage Bend 8-13 | Roger Mills | Active | No | RX-40 | A | RX40-24-08564 | 5.4.1 | 1.8 | Private APN | -101 | Off: confirm 20 Jan | At the site, by USB | Bootloader 1.8 |
| DFT-GW-048 | Antelope Hills Gathering | Hennessey CDP | Roger Mills | Active | No | RX-40 | B | RX40-24-05230 | 5.6.3 | 1.9 | Public static | -97 | On: turn off 20 Jan | Over the air |   |

… (160 more rows and more columns in the original file)

**Sheet: Work plan**

| Work plan, 20 January to 13 February 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Nothing starts before Ms. Nelson has replied (step 2). Three Maintenance Windows: Thu 29 January, Tue 3 February, Tue 10 February, each 1:00 to 4:00 p.m. Alternates: 3 February, 5 February, 12 February. |   |   |   |   |   |   |   |   |
| Before each visit: check that no storm warning is in effect, telephone the pumper the day before, and stay until telemetry is confirmed. The operations line is forwarded to Ms. Peters's mobile at 12:45 p.m. before each window. |   |   |   |   |   |   |   |   |
| Step | Date | Time | Responsible | What is done | Equipment | Interruption and Exhibit B | Needed first | If it cannot go ahead |
| 1 | 2026-01-20 | 8:00 a.m. | Nakamura | Read the cellular pool total and the usage of GW-137 and GW-177 in the Plains portal<br>Reading only, so it does not wait for approval. Repeat every morning to 27 January. Expected on the 20th: about 3,930 MB at the start of the day. | Plains Cellular pool | None. Reading only |   | If the portal cannot be opened, telephone Plains for the figure. Do not let the day pass without it. |
| 2 | 2026-01-20 | 2:00 p.m. | Nelson | Reply to the memorandum<br>Nothing below starts before this reply. | All | None | Memorandum delivered by noon | If there is no reply by 3:00 p.m., Mr. Tesfaye telephones her and asks first for the firewall rule, the remote page, the SCADA-2 update setting, the data block and the notices. Notices must leave on the 20th or the 21st to keep 29 January. |
| 3 | 2026-01-20 | 2:05 p.m. | Tesfaye | Limit IKE on the firewall to our five tunnel partners<br>Save a configuration export first. Replace "ike interface wan1 allow any" with a list of 198.51.100.201 (colo), 203.0.113.140 (Stroud Basin), 192.0.2.66 (Antelope Hills), 198.51.100.18 (Cottonwood Flat) and 203.0.113.212 (Quartz Draw). Remove … | FW-A, FW-B | None. B-8, no notice needed. Open tunnels are not disturbed | Approval | If a tunnel drops, load the export, correct the address and try again the same afternoon. If the rule cannot be made to hold, use January Emergency Maintenance to upgrade the pair on Thursday 22 January. The Antelope Hills and Quartz Draw tunnels would then stop that day and both would use the … |
| 4 | 2026-01-20 | 2:20 p.m. | Tesfaye | Look for signs that the firewall has already been entered<br>IKE has been open to everyone and attack code has been public since 13 January. Compare the running configuration with the 12 January export. Read 30 days of local logs for admin sessions, unknown accounts and restarts. Check for crash … | FW-A, FW-B | None. Reading only | Approval | If anything is found: save the evidence, tell Ms. Nelson, and bring the upgrade forward as Emergency Maintenance (24 hours' notice by email and telephone), with new admin passwords and tunnel keys. |
| 5 | 2026-01-20 | 2:30 p.m. | Tesfaye | Turn off Remote Administration on WAN on every gateway that has it<br>New templates dft-std-08 and dft-rx55-04 with the WAN setting off. Apply to all 160 active gateways on MLX 5.4 or later. 54 are on now, and 23 of those have public addresses. Leave the LAN setting as it is, so that a technician … | 160 gateways (Gateways sheet, "Remote page") | None. B-8, no notice needed. No restart | Approval | Any gateway that does not report "off" by Wednesday noon is put on the next visit. Any with an added account or package is treated like GW-137. |
| 6 | 2026-01-20 | 2:30 p.m. | Delgado | Stop SCADA-2 updating itself<br>Set Windows Update on SCADA-2 to manual. At its 14-day delay it would take the January update on 27 January and restart on Sunday 1 February at 3:00 a.m. After that it would place no alarm calls if it became active. Confirm that SCADA-1 is still manual and that … | SCADA-2, SCADA-1 | None. B-8, no notice needed | Approval | Must be done before Mr. Delgado's leave (26 January). If the setting will not hold, Mr. Tesfaye disconnects SCADA-2 from Windows Update at the firewall. |
| 7 | 2026-01-20 | 2:30 p.m. | Peters | Send the nine customer notices and telephone the customers with visits on Wednesday<br>Email each notice to its notice address. Then telephone Bent Creek (GW-177, GW-172, GW-174), Salt Fork (GW-137, GW-151) and Gloss Mountain (GW-128) about Wednesday, and Stroud Basin about its tunnel. Suggest to … | Nine customers | None | Approval | The last day that still gives five Business Days before 29 January is Wednesday 21 January. After that 29 January is lost and the switch must be done as Emergency Maintenance. |
| 8 | 2026-01-20 | 2:30 p.m. | Nakamura | Order one 500 MB block for the cycle that ends 27 January (\$375)<br>Three business days ahead: usable from Friday 23 January. Ask Plains to confirm that 5,000 MB is the present limit and to warn us at 90 percent. | Plains Cellular pool | None | Approval | If it is refused or late: suspend the lines of GW-137 and GW-177 the same hour, telephone both customers, and have Bent Creek post a watch at Svoboda CDP until the gateway is exchanged. |
| 9 | 2026-01-20 | 3:00 p.m. | Tesfaye | Send Stroud Basin the new tunnel values<br>Both phases: AES-256, SHA-256, DH group 19, PFS group 19. Mr. Hanson needs them by 10:00 a.m. Wednesday. | Tunnel stroud-basin | None | Approval | If missed, the change goes in on Wednesday 28 January, still before the firewall upgrade. |
| 10 | 2026-01-20 | 3:00 p.m. | Hawkins | Prepare spares GW-209 and GW-210 on the bench<br>USB to MLX 5.8.4, WAN remote page off, I/O map and fresh broker passwords for GW-177 and GW-137. Fit Spare SIM 1 and Spare SIM 2 (private APN). Leave one on 12 V and one on AC overnight and watch for restarts. Update GW-211 and GW-212 by Friday. | GW-209 to GW-212, Spare SIM 1 and 2 | None | Approval | If either restarts by itself on 5.8.4, load 5.8.2 with the remote page off and fit that. Stop all 5.8.4 work and open a case with Marlinko. |
| 11 | 2026-01-20 | 3:30 p.m. | Tesfaye | Make two laptops ready for USB work<br>Install the Marlinko USB loader on one Windows 11 laptop for Mr. Banks and test it on a spare. Enroll LT-07 in Extended Security Updates and install what is missing. | LT-07, one of LT-01 to LT-05 | None | Approval | If the second laptop is not ready on Wednesday, Mr. Banks does the exchange at GW-137 only, which needs no loader. GW-151 and GW-128 move to Monday 26 January. If LT-07 cannot be enrolled this week, keep it off email and the office network and use it for USB work only. |
| 12 | 2026-01-21 | Daylight | Hawkins | Exchange GW-177 first, then GW-174 and GW-172<br>GW-177 Svoboda CDP (H2S); GW-174 Crabtree 6-1H; GW-172 Purcell Trust 8-2H (H2S). Swap GW-177 for GW-209, confirm telemetry and one test alarm. Bring the old unit back and do not connect it. GW-174 and GW-172: USB 5.4.6, then 5.8.4. | GW-177, GW-174, GW-172 | At the visited site only. B-5, not a Maintenance Event. H2S sites: watch posted, B-4 | Bench units stable overnight; watch posted; no warning in effect | If GW-177 is not exchanged by noon Wednesday, suspend its line, telephone Bent Creek and have the watch stay. Try again Thursday. Mr. Hawkins's H2S card ends on 25 January; after that Mr. Delgado (card to 31 August) is the only holder until the 27th, and he is on leave. |
| 13 | 2026-01-21 | Daylight | Banks | Exchange GW-137 first, then GW-151 and GW-128<br>GW-137 Bierschenk 8-28; GW-151 Vanaman 32-2H; GW-128 Autry 4-3H. Swap GW-137 for GW-210. GW-151: 5.8.4. GW-128: 5.4.6, then 5.8.4. | GW-137, GW-151, GW-128 | At the visited site only. B-5, not a Maintenance Event. H2S sites: watch posted, B-4 | Bench units stable; no warning in effect | If GW-137 is not exchanged by noon Wednesday, suspend its line and telephone Salt Fork. GW-128 must be done by 2 February; GW-151 can move. |
| 14 | 2026-01-21 | 10:00 a.m. to noon | Tesfaye | Change the Stroud Basin tunnel with Mr. Hanson<br>Change both ends together on the telephone. Check live values and one alarm at their control room. | Tunnel stroud-basin | Tunnel down for part of two hours. B-6: portal, with calls for high-high and H2S alarms; told in the notice | Values received by 10:00 a.m. | Put the old values back and repeat on Wednesday 28 January. If that also fails, the tunnel stops at the 3 February upgrade and Stroud Basin uses the portal until Wednesday 4 February. |
| 15 | 2026-01-21 | 1:00 p.m. | Tesfaye | Order the new client certificate for the Cottonwood Flat push (\$96)<br>push.deepforktelemetry.com, same subject name. When it arrives, confirm that it carries clientAuth and comes with the G2 copy of TLS RSA CA 2. Certificates issued from 1 February no longer carry clientAuth. | WEB-1, push certificate | None. B-8, no notice needed | Approval | Last safe day to have it issued is Friday 30 January. After 31 January we would need a private CA that Cottonwood Flat agrees to trust, before 19 February. |
| 16 | 2026-01-21 | 2:00 p.m. | Tesfaye | Close the UPS card and send the staff reminders<br>UPS-1: change both SNMP strings, turn SNMP v1 off if monitoring allows, then firmware 2.2.0. Staff: restart browsers; couriers do not send .msi files. Move LT-06 to a supported Windows 11 release. | UPS-1, LT-01 to LT-06 | None. The card restarts; UPS output is not affected | Approval | Change the strings even if the firmware has to wait. Move the rest to Friday 23 January. |
| 17 | 2026-01-22 | Daylight | Hawkins | Two-step upgrades at four sites, three of them H2S<br>GW-121 Ewbank CDP (H2S); GW-017 Crabtree 3-13 (H2S); GW-031 Bierschenk 28-2H (H2S); GW-023 Boecker 16-1H. USB 5.4.6, then 5.8.4. Rev A units also get the new bootloader from the loader. | GW-121, GW-017, GW-031, GW-023 | At the visited site only. B-5, not a Maintenance Event. H2S sites: watch posted, B-4 | Watches posted; no warning in effect | Friday 23 January if no warning is in effect. Otherwise 28 to 30 January, after the new H2S card. All must be done by 2 February. |
| 18 | 2026-01-22 | Daylight | Banks | Two-step upgrades at four sites<br>GW-103 Mackey Battery; GW-070 Lott CDP; GW-068 Wingo 31-4H; GW-067 Redwine 6-27. USB 5.4.6, then 5.8.4. | GW-103, GW-070, GW-068, GW-067 | At the visited site only. B-5, not a Maintenance Event. H2S sites: watch posted, B-4 | Second loader laptop ready; no warning in effect | Friday 23 or Monday 26 January. All must be done by 2 February. |

… (the rest is in the original file)

## Customer\_notices/Notice\_Antelope\_Hills\_Gathering.docx

[Open the file](output/Customer_notices/Notice_Antelope_Hills_Gathering.docx) · Word document, 38 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Antelope Hills Gathering**  
Attention: Henry Graham, Control Room  
By email: notices@antelopehills.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-5 and B-6

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Have the portal open in your control room from February 3.** See "Your tunnel" below.

2.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

3.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls, and the feed through your tunnel, at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Boecker 1-4H (Ellis).

**Sites with the longer interruption on February 10:** Boecker 1-4H (Ellis), Dilbeck 8-27 (Dewey), Hennessey CDP (Roger Mills), Wingo 33-1H (Dewey).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Your tunnel

Our updated firewall no longer accepts the settings your present firewall uses (3DES and group 2). **Your tunnel will stop on February 3 at about 1:30 p.m. and stay off until your new firewall is installed**, which you expect in the week of March 9.

From then we will deliver through the customer portal, and we will telephone 405-555-0132 for every high-high alarm, day and night. Section B-6 allows this for up to 60 days, to April 3. You have no Designated H2S Sites. Please check your portal login by January 30. We will make a test call to 405-555-0132 on Friday, January 23. If the February 3 work moves to February 5, so does this change.

Please set your new firewall to AES-256, SHA-256 and group 19, in both phases.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**        | **County**  | **Work**             | **Minutes without data, expected / longest** | **Watch** |
|-------------|-----------------|-------------|----------------------|----------------------------------------------|-----------|
| Wed, Jan 28 | Regier 30-4H    | Roger Mills | Two firmware updates | 40 / 60                                      | No        |
| Wed, Jan 28 | Fransen 1-18    | Roger Mills | Firmware update      | 20 / 45                                      | No        |
| Wed, Jan 28 | Osage Bend 8-13 | Roger Mills | Firmware update      | 20 / 45                                      | No        |
| Wed, Jan 28 | Unruh 7-1H      | Roger Mills | Two firmware updates | 40 / 60                                      | No        |
| Wed, Feb 11 | Boecker 9-5     | Ellis       | Firmware update      | 20 / 45                                      | No        |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Bent\_Creek\_Petroleum.docx

[Open the file](output/Customer_notices/Notice_Bent_Creek_Petroleum.docx) · Word document, 39 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Bent Creek Petroleum**  
Attention: Control room  
By email: notices@bentcreek.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4 and B-5

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Purcell Trust 8-2H (Grady), Svoboda CDP (Stephens), Dilbeck Battery (Grady)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to each of those sites (B-4). The first such visit is **tomorrow, January 21**.

2.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

3.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Redwine Battery (McClain).

**Sites with the longer interruption on February 10:** Osage Bend Battery (Stephens), Kessler 9-5H (Grady), Friesen 14-3H (Stephens).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Gateway at Svoboda CDP

Since late December the gateway at Svoboda CDP has sent far more data than your site produces. This matches an attack that the maker, Marlinko, has described: someone outside takes control of the gateway and uses its connection. We have not yet examined the unit. We will replace it on Wednesday, January 21 and confirm readings and a test alarm before our technician leaves. We have no sign that your own systems were reached, but we have not ruled it out. Please treat readings from this site with care until then, and tell us of anything unusual. Because this is an H2S site, we suggest that you post a watch from this evening until the new gateway is working. We will write to you when we have examined the unit.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before, and for Wednesday's visits this afternoon. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**           | **County** | **Work**             | **Minutes without data, expected / longest** | **Watch**    |
|-------------|--------------------|------------|----------------------|----------------------------------------------|--------------|
| Wed, Jan 21 | Purcell Trust 8-2H | Grady      | Two firmware updates | 40 / 60                                      | **Yes, H2S** |
| Wed, Jan 21 | Crabtree 6-1H      | Stephens   | Two firmware updates | 40 / 60                                      | No           |
| Wed, Jan 21 | Svoboda CDP        | Stephens   | Replace the gateway  | 25 / 60                                      | **Yes, H2S** |
| Thu, Feb 5  | Goodno 16-5H       | Stephens   | Firmware update      | 20 / 45                                      | No           |
| Thu, Feb 5  | Dilbeck Battery    | Grady      | Firmware update      | 20 / 45                                      | **Yes, H2S** |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Cottonwood\_Flat\_Midstream.docx

[Open the file](output/Customer_notices/Notice_Cottonwood_Flat_Midstream.docx) · Word document, 38 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Cottonwood Flat Midstream**  
Attention: Control room  
By email: notices@cottonwoodflat.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4 and B-5

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Unruh 6-31 (Blaine)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to that site (B-4). The visit is on January 30.

2.  **Confirm by January 27 that your data API trusts Corriden Global Root G2.** See "Your tunnel and data feed" below.

3.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

4.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls, and the feed through your tunnel, at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Osage Bend 5-4H (Blaine), Crabtree Battery (Caddo), Dolese Rd CDP (Canadian).

**Sites with the longer interruption on February 10:** Tarwater 5-2H (Canadian).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Your tunnel and data feed

Your tunnel settings do not change. On February 3, please restart your end if the tunnel is not back by 2:00 p.m. For February 10, your client should be able to read both of our servers, 10.20.2.11 and 10.20.2.12.

We will also renew the certificate that our hourly production push presents to your API, on January 28. The subject name, push.deepforktelemetry.com, stays the same. The issuing chain now ends at Corriden Global Root G2 instead of Root G1, which expires on February 8.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**      | **County** | **Work**             | **Minutes without data, expected / longest** | **Watch**    |
|-------------|---------------|------------|----------------------|----------------------------------------------|--------------|
| Thu, Jan 22 | Redwine 6-27  | Canadian   | Two firmware updates | 40 / 60                                      | No           |
| Thu, Jan 22 | Wingo 31-4H   | Caddo      | Two firmware updates | 40 / 60                                      | No           |
| Thu, Jan 22 | Lott CDP      | Caddo      | Two firmware updates | 40 / 60                                      | No           |
| Thu, Jan 29 | Loosen 5-2H   | Canadian   | Firmware update      | 20 / 45                                      | No           |
| Thu, Jan 29 | Vanaman 15-1H | Canadian   | Firmware update      | 20 / 45                                      | No           |
| Fri, Jan 30 | Unruh 6-31    | Blaine     | Firmware update      | 20 / 45                                      | **Yes, H2S** |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Gloss\_Mountain\_Operating.docx

[Open the file](output/Customer_notices/Notice_Gloss_Mountain_Operating.docx) · Word document, 38 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Gloss Mountain Operating**  
Attention: Control room  
By email: notices@glossmountain.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4 and B-5

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Littlejohn 16-5H (Major), Ewbank CDP (Garfield)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to each of those sites (B-4). The first such visit is on January 22.

2.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

3.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Unruh 4-4H (Garfield), Hajek 20-3H (Garfield), Teel 25-5H (Major).

**Sites with the longer interruption on February 10:** Crabtree 16-2H (Garfield), Bierschenk 5-22 (Major), Goodno Battery (Woods), Teel 13-5H (Major), Friesen 3-2H (Garfield).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before, and for Wednesday's visits this afternoon. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**         | **County** | **Work**             | **Minutes without data, expected / longest** | **Watch**    |
|-------------|------------------|------------|----------------------|----------------------------------------------|--------------|
| Wed, Jan 21 | Autry 4-3H       | Woods      | Two firmware updates | 40 / 60                                      | No           |
| Thu, Jan 22 | Ewbank CDP       | Garfield   | Two firmware updates | 40 / 60                                      | **Yes, H2S** |
| Fri, Jan 30 | Littlejohn 16-5H | Major      | Firmware update      | 20 / 45                                      | **Yes, H2S** |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Kiamichi\_Ridge\_Oil.docx

[Open the file](output/Customer_notices/Notice_Kiamichi_Ridge_Oil.docx) · Word document, 38 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Kiamichi Ridge Oil**  
Attention: Control room  
By email: notices@kiamichiridge.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4 and B-5

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Dilbeck 34-5H (Hughes)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to that site (B-4). The visit is on February 6.

2.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

3.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Choate 19-2H (Hughes), Whitlow 1-35 (Hughes), Autry CDP (Pittsburg), Vanaman 12-4H (Hughes).

**Sites with the longer interruption on February 10:** Teel CDP (Hughes).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**   | **Site**      | **County** | **Work**        | **Minutes without data, expected / longest** | **Watch**    |
|------------|---------------|------------|-----------------|----------------------------------------------|--------------|
| Fri, Feb 6 | Boecker CDP   | Hughes     | Firmware update | 20 / 45                                      | No           |
| Fri, Feb 6 | Autry 8-5     | Hughes     | Firmware update | 20 / 45                                      | No           |
| Fri, Feb 6 | Dilbeck 34-5H | Hughes     | Firmware update | 20 / 45                                      | **Yes, H2S** |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Nine\_Mile\_Operating.docx

[Open the file](output/Customer_notices/Notice_Nine_Mile_Operating.docx) · Word document, 38 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Nine Mile Operating**  
Attention: Control room  
By email: notices@ninemile.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4 and B-5

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Stites 8-2H (Kingfisher), Schroeder 3-16 (Logan)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to each of those sites (B-4). The first such visit is on January 29.

2.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

3.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Fransen 19-1H (Logan), Bierschenk 3-3H (Kingfisher), Boecker 2-32 (Logan), Stites 16-2H (Payne), Harjo 4-17 (Kingfisher).

**Sites with the longer interruption on February 10:** Teel 30-1H (Logan), Whitlow 16-5H (Payne), Boecker 2-32 (Logan), Stites 16-2H (Payne), Whitlow 9-21 (Kingfisher).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**       | **County** | **Work**             | **Minutes without data, expected / longest** | **Watch**    |
|-------------|----------------|------------|----------------------|----------------------------------------------|--------------|
| Tue, Jan 27 | Wingo 20-5H    | Payne      | Two firmware updates | 40 / 60                                      | No           |
| Thu, Jan 29 | Stites 8-2H    | Kingfisher | Firmware update      | 20 / 45                                      | **Yes, H2S** |
| Mon, Feb 9  | Barrow 6-12    | Logan      | Firmware update      | 20 / 45                                      | No           |
| Mon, Feb 9  | Schroeder 3-16 | Logan      | Firmware update      | 20 / 45                                      | **Yes, H2S** |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Quartz\_Draw\_Resources.docx

[Open the file](output/Customer_notices/Notice_Quartz_Draw_Resources.docx) · Word document, 39 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Quartz Draw Resources**  
Attention: Control room  
By email: notices@quartzdraw.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4, B-5 and B-6

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Whitlow 6-13 (Blaine), Hajek 8-1H (Kingfisher), Stites CDP (Blaine)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to each of those sites (B-4). The first such visit is on January 29.

2.  **Change one tunnel setting by Monday, February 2, and tell us who can do it.** See "Your tunnel" below.

3.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

4.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls, and the feed through your tunnel, at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Autry 6-2H (Kingfisher), Musgrove 35-3H (Blaine).

**Sites with the longer interruption on February 10:** Kliewer Battery (Blaine).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Your tunnel

Phase 2 of your tunnel uses PFS group 5, which our updated firewall will not accept. Please change it to **PFS group 14**. No other encryption setting changes. At the same time please add our second server, **10.20.2.12**, next to 10.20.2.11 in the tunnel and in your historian's source list, if it allows two.

We will change our end at the same moment, so the gap should be under a minute. We suggest Thursday, January 22 at 10:00 a.m.; any working day to February 2 will do. Please call Mr. Tesfaye at 405-555-0114. If the change is not made, the tunnel will stop on February 3 at about 1:30 p.m. Until it is made we will deliver through the portal and telephone 405-555-0134 for each high-high alarm and each H2S alarm (B-6).

On February 10 and 11 the historian feed may also stop for up to a day while we update the first server. The portal will show your data, and the same telephone calls apply. On February 3, please restart your end if the tunnel is not back by 2:00 p.m.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**       | **County** | **Work**             | **Minutes without data, expected / longest** | **Watch**    |
|-------------|----------------|------------|----------------------|----------------------------------------------|--------------|
| Thu, Jan 22 | Mackey Battery | Blaine     | Two firmware updates | 40 / 60                                      | No           |
| Thu, Jan 29 | Hajek 8-1H     | Kingfisher | Firmware update      | 20 / 45                                      | **Yes, H2S** |
| Fri, Jan 30 | Whitlow 6-13   | Blaine     | Firmware update      | 20 / 45                                      | **Yes, H2S** |
| Fri, Jan 30 | Loosen 12-1H   | Blaine     | Firmware update      | 20 / 45                                      | No           |
| Fri, Jan 30 | Stites CDP     | Blaine     | Firmware update      | 20 / 45                                      | **Yes, H2S** |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Salt\_Fork\_Production.docx

[Open the file](output/Customer_notices/Notice_Salt_Fork_Production.docx) · Word document, 38 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Salt Fork Production**  
Attention: Control room  
By email: notices@saltfork.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4 and B-5

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Purcell Trust 7-9 (Garfield), Barrow 5-32 (Grant), Harjo 4-5H (Garfield), Crabtree 3-3 (Alfalfa)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to each of those sites (B-4). The first such visit is on January 28.

2.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

3.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Cimarron Bluff 6-2H (Alfalfa), Unruh Battery (Alfalfa), Vanaman 2-4H (Alfalfa).

**Sites with the longer interruption on February 10:** Regier 23-5H (Grant), Choate 33-5H (Alfalfa).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Gateway at Bierschenk 8-28

Since late December the gateway at Bierschenk 8-28 has sent far more data than your site produces. This matches an attack that the maker, Marlinko, has described: someone outside takes control of the gateway and uses its connection. We have not yet examined the unit. We will replace it on Wednesday, January 21 and confirm readings and a test alarm before our technician leaves. We have no sign that your own systems were reached, but we have not ruled it out. Please treat readings from this site with care until then, and tell us of anything unusual. We will write to you when we have examined the unit.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before, and for Wednesday's visits this afternoon. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**          | **County** | **Work**            | **Minutes without data, expected / longest** | **Watch**    |
|-------------|-------------------|------------|---------------------|----------------------------------------------|--------------|
| Wed, Jan 21 | Bierschenk 8-28   | Alfalfa    | Replace the gateway | 25 / 60                                      | No           |
| Wed, Jan 21 | Vanaman 32-2H     | Alfalfa    | Firmware update     | 20 / 45                                      | No           |
| Wed, Jan 28 | Purcell Trust 7-9 | Garfield   | Firmware update     | 20 / 45                                      | **Yes, H2S** |
| Wed, Jan 28 | Barrow 5-32       | Grant      | Firmware update     | 20 / 45                                      | **Yes, H2S** |
| Wed, Jan 28 | Harjo 4-5H        | Garfield   | Firmware update     | 20 / 45                                      | **Yes, H2S** |
| Wed, Jan 28 | Crabtree 3-3      | Alfalfa    | Firmware update     | 20 / 45                                      | **Yes, H2S** |
| Fri, Jan 30 | Bierschenk CDP    | Garfield   | Firmware update     | 20 / 45                                      | No           |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Customer\_notices/Notice\_Stroud\_Basin\_Energy.docx

[Open the file](output/Customer_notices/Notice_Stroud_Basin_Energy.docx) · Word document, 39 KB

**Deep Fork Telemetry, LLC**

24-hour operations line 405-555-0100

January 20, 2026

**Stroud Basin Energy**  
Attention: Russell Hanson, Automation  
By email: notices@stroudbasin.com

**Notice of planned maintenance on January 29, February 3 and February 10, 2026, and of site visits**  
Wellsite Monitoring Services Agreement, Exhibit B, sections B-2, B-4, B-5 and B-6

We will update our network, our alarm servers and the gateways at your sites on three Tuesday or Thursday afternoons, and at some sites by visit. The updates correct faults that the makers have announced.

##### What we need from you

1.  **Post a watch at Friesen Battery (Lincoln), Crabtree 3-13 (Payne), Bierschenk 28-2H (Creek)** on February 3 (or February 5, if the work moves) from 1:00 p.m. until we tell you service is back, and during our visit to each of those sites (B-4). The first such visit is on January 22.

2.  **Change your tunnel settings on Wednesday, January 21, by noon.** See "Your tunnel" below.

3.  **Tell the pumper or lease operator** at each site in the visit list, and send us their telephone numbers.

4.  **Reply with your agreement to one exception.** If a winter storm, ice storm or extreme cold warning is in effect on January 29, we ask to do the 5-minute network update that afternoon anyway as Emergency Maintenance (B-3 and B-7). It cannot wait for February 3, because the equipment is expected to fail on January 31.

##### The three maintenance afternoons

| **Date and start**                  | **Work**                                                            | **Expected interruption**                     | **Longest interruption**                      | **Alternate date**                |
|-------------------------------------|---------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------|
| **Thursday, January 29**, 1:00 p.m. | Network equipment update. Firmware update at the sites named below. | All sites: 3 minutes. Named sites: 20 minutes | All sites: 5 minutes. Named sites: 23 minutes | Tuesday, February 3 (named sites) |
| **Tuesday, February 3**, 1:00 p.m.  | Gateway connection and firewall update.                             | All sites: 10 minutes                         | All sites: 15 minutes                         | Thursday, February 5              |
| **Tuesday, February 10**, 1:00 p.m. | Alarm server changeover. Firmware update at the sites named below.  | All sites: 3 minutes. Named sites: 20 minutes | All sites: 4 minutes. Named sites: 22 minutes | Thursday, February 12             |

**Services affected.** On all three dates: telemetry, alarms and alarm calls, and the feed through your tunnel, at all your sites. On January 29 and February 3 the portal and file transfer are interrupted as well.

**Sites with the longer interruption on January 29:** Regier 36-5H (Lincoln), Hajek 14-4H (Payne), Dilbeck CDP (Payne).

**Sites with the longer interruption on February 10:** Yandell 5-17 (Creek), Hajek 14-4H (Payne), Crabtree 16-3H (Creek), Kessler 21-2H (Creek), Boecker 4-14 (Payne).

If work moves to an alternate date we will tell you by email. If the January 29 site work moves to February 3, the February 3 work will need a separate notice from us.

##### Your tunnel

Our updated firewall will not accept group 2, so we ask you to change before February 3. The new values, for both phases, are:

| **Setting**          | **Phase 1**    | **Phase 2**   |
|----------------------|----------------|---------------|
| Encryption           | AES-256        | AES-256       |
| Integrity            | SHA-256        | SHA-256       |
| Group                | DH group 19    | PFS group 19  |
| Lifetime (no change) | 28,800 seconds | 3,600 seconds |

Mr. Tesfaye (405-555-0114) will change our end with Mr. Hanson on **Wednesday, January 21, between 10:00 a.m. and noon**. The tunnel will be down for part of that time. Meanwhile please watch the portal; we will telephone 405-555-0131 for each high-high alarm and each H2S alarm (B-6). If that morning is missed, we will do it on Wednesday, January 28.

On February 3 your end sets the tunnel up again after our update. Please restart it if it is not back by 2:00 p.m. For February 10, your alarm client should be able to read both of our servers, 10.20.2.11 and 10.20.2.12.

##### Site visits

Our technician will be at each site below and will stay until telemetry is confirmed. The site does not report while the gateway is updated. These visits are separate from the three afternoons (B-5). We will telephone the pumper the day before. A visit delayed by weather or roads will be done on the next open day, and we will tell you.

| **Date**    | **Site**         | **County** | **Work**             | **Minutes without data, expected / longest** | **Watch**    |
|-------------|------------------|------------|----------------------|----------------------------------------------|--------------|
| Thu, Jan 22 | Crabtree 3-13    | Payne      | Two firmware updates | 40 / 60                                      | **Yes, H2S** |
| Thu, Jan 22 | Boecker 16-1H    | Creek      | Two firmware updates | 40 / 60                                      | No           |
| Thu, Jan 22 | Bierschenk 28-2H | Creek      | Two firmware updates | 40 / 60                                      | **Yes, H2S** |
| Tue, Jan 27 | Friesen 8-2H     | Payne      | Two firmware updates | 40 / 60                                      | No           |
| Tue, Jan 27 | Boecker 20-2H    | Payne      | Two firmware updates | 40 / 60                                      | No           |
| Mon, Feb 2  | Friesen Battery  | Lincoln    | Firmware update      | 20 / 45                                      | **Yes, H2S** |
| Mon, Feb 2  | Svoboda 34-2H    | Payne      | Firmware update      | 20 / 45                                      | No           |
| Mon, Feb 9  | Barrow 3-2H      | Lincoln    | Firmware update      | 20 / 45                                      | No           |
| Mon, Feb 9  | Redwine 8-28     | Lincoln    | Firmware update      | 20 / 45                                      | No           |
| Mon, Feb 9  | Fransen 6-3      | Lincoln    | Firmware update      | 20 / 45                                      | No           |

##### During the work

Call **405-555-0100**. It is staffed throughout, and on the three afternoons it rings on my mobile, 405-555-0112, because our office telephones are also interrupted.

Separately, Plains Cellular plans work on its network on Tuesday, January 27, between 1:00 and 4:00 a.m. Readings may pause for a few minutes.

Abigail Peters  
Customer Accounts, Deep Fork Telemetry, LLC  
405-555-0112

## Memorandum\_to\_Ms\_Nelson.docx

[Open the file](output/Memorandum_to_Ms_Nelson.docx) · Word document, 39 KB

**Deep Fork Telemetry, LLC**

**Memorandum**

**To:** Beverly Nelson, Managing Member  
**From:** Brian Tesfaye, Network Support  
**Date:** Tuesday, January 20, 2026  
**Subject:** Action 4.1, security and vendor notices. Your decisions are needed by 2:00 p.m. today

Of the 54 notices on the reading list, 35 apply to us. Five of them have consequences we cannot put off. One plan deals with all five, stays within Exhibit B and costs about \$2,700. Nothing has been changed yet. The work starts when you reply.

##### What matters most

1.  **Two gateways appear to have been broken into, and they could silence every site this weekend.** They are at Svoboda CDP (Bent Creek, an H2S site) and Bierschenk 8-28 (Salt Fork). Since late December their cellular use has jumped in the way the maker describes for this attack. At last week's rate our shared data allowance runs out early on Sunday, January 25. All 198 sites would then go silent until January 28.

2.  **The main switch will stop on Saturday, January 31, at about 3:38 p.m.** This is a known fault that appears after 497 days of running. Every customer would lose service until someone restarted it. With five business days' notice, Thursday, January 29 is the only ordinary maintenance afternoon before then.

3.  **On Sunday, February 8, at 6:00 p.m. our gateways begin to lose the connection to our office.** A certificate they rely on expires. Replacing it takes minutes, but 99 of the 198 gateways would refuse the replacement until we have worked on them.

4.  **Our firewalls can be taken over from the internet.** The maker first said that firewalls like ours were safe. It has since corrected that: the staff remote access we removed in November leaves us exposed. A rule we can set this afternoon closes the way in. The full repair is on February 3.

5.  **Alarm calls could stop without warning.** A January Windows update leaves the alarm calling service looking healthy while it places no calls. Our standby SCADA server would install that update by itself on February 1. We will stop that today, then install the SCADA maker's repair.

##### What will be done, and when

| **Date**        | **Work**                                                                                                                                              | **What customers will see**                                            |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| Today           | Close the way into the firewalls and gateways. Hold the SCADA update. Send the customer notices.                                                      | Nothing                                                                |
| Jan 21 to 28    | Exchange the two broken-into gateways on Wednesday morning. Visit the 16 old gateways that cannot be updated by radio. Change two customers' tunnels. | Short gaps at the sites visited                                        |
| **Thu, Jan 29** | Repair the main switch. First update on 22 old gateways, trial of the final update on 3.                                                              | All sites up to 5 minutes; 25 sites up to 23                           |
| **Tue, Feb 3**  | Replace the certificate. Upgrade the firewalls.                                                                                                       | All sites up to 15 minutes. Customers post a watch at all 19 H2S sites |
| **Tue, Feb 10** | Move SCADA to the repaired server. Final update on 27 gateways that can be reached from the internet.                                                 | Alarms stop up to 4 minutes; 27 sites up to 22                         |
| To Feb 13       | Repair the second SCADA server. Finish the remaining visits.                                                                                          | Short gaps at the sites visited                                        |

The three afternoons are all that Exhibit B leaves us: one in January and two in February. The alternate dates are February 3, 5 and 12. The forecast is for a strong front between Friday and Sunday, so the most urgent visits are on Wednesday and Thursday.

**Antelope Hills** has a 2011 firewall that cannot connect to our upgraded one. From February 3 until its new one is installed in the week of March 9, it will use the portal, and we will telephone its control room for every high-high alarm. Exhibit B allows this for 60 days, to April 3. Its supervisor has told me the portal served them well in November, provided someone calls at night.

##### What you are asked to decide

|     | **Decision**                                                                                                                            | **My recommendation, and what follows if not**                                                                                                                                                                                                                                                                     |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Start the plan today and send the nine notices.                                                                                         | **Yes.** If the notices leave after Wednesday, we lose January 29 and must repair the switch as Emergency Maintenance.                                                                                                                                                                                             |
| 2   | Exchange the two gateways on Wednesday morning, and buy extra data for this month (\$375). The other course is to cut both lines today. | **Exchange.** Cutting the lines today would leave an H2S site without alarms overnight and is outside Exhibit B. Without the extra data we would finish the month with less than half a day's use to spare. If the data is refused, or an exchange fails by noon Wednesday, we cut the line and call the customer. |
| 3   | Buy extra data for February (\$750).                                                                                                    | **Yes.** It lets us finish all 40 gateways that have internet addresses by February 12. Without it, about 12 of them wait for March.                                                                                                                                                                               |
| 4   | Renew the Kestrane contract by January 30 (\$1,480).                                                                                    | **Yes.** The February 3 upgrade does not depend on it. It pays for help during the upgrade, repairs issued up to June 30, and the trade-in price. These firewalls get no repairs after June 30; I will bring you a replacement price before the offer ends on May 31.                                              |
| 5   | Allow Emergency Maintenance once in January and once in February, only if needed.                                                       | **Yes.** If a storm warning stops us on January 29, it is how we repair the switch before it fails. It also covers a failed first try on February 3. One exception: today I will check whether anyone has already entered our firewalls. If so, I will ask you to upgrade them this week instead.                  |
| 6   | Tell Bent Creek and Salt Fork that their gateways appear to have been entered.                                                          | **Yes.** Their notices say so plainly. I have seen only Exhibit B, so please have Ms. Nakamura check the main agreement for any other duty to report.                                                                                                                                                              |

The \$2,700 is decisions 2, 3 and 4 plus \$96 for a certificate. Extended Windows updates for the field laptop are extra; I do not yet have the price.

##### What will still be open on February 13

120 gateways will still need the final update. They sit on a private network with the faulty page turned off, so they can wait for March. The two host servers also wait for a March afternoon. Mr. Hawkins is our only field technician who may work at H2S sites. His card ends on January 25 and he renews it on January 26 and 27, so the five most urgent H2S visits come first.
