# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Network\_Log\_2026.xlsx

[Open the file](output/Network_Log_2026.xlsx) · Excel workbook, 31 KB

**Sheet: How we log**

| Network log 2026: how we log |   |
|---|---|
| General | All times are Chicago time, 24 hour. The monitor export is already local. The syslog box stamps in UTC. |
|   | Months close at midnight local. A row belongs to the month it started in. |
|   | Numbers run straight through the year, oldest first: E26-nnn for Events, M26-nnn for Maintenance. |
|   | Helpdesk work (passwords, handhelds, PCs, printers) does not go in this book. |
| Events | One row per incident, not per alert. Anything down 5 minutes or more gets a row, planned or not. |
|   | Under 5 minutes gets no row, unless the same device drops 3 or more times in a day. Then it is one row: start = first drop, end = last recovery, Min down = the down minutes added up (typed over the formula). |
|   | If one fault takes out several devices, the row goes under the one nearest the core and the rest go in Also affected. Start, end and minutes are that device's own. |
|   | Start and end come from our monitor, not from the vendor or from memory. Vendor ticket number goes in Ref. |
|   | Planned = Y if we scheduled it. Our window is Saturday 16:00 to 22:00, other times by arrangement. |
|   | Sev 1 = whole building off the network or off the internet. Sev 2 = one area, or something everyone shares (server, NAS, the fiber even if LTE carried it). Sev 3 = one device. Planned rows get a Sev too. |
|   | Status stays Open until whatever caused it is dealt with. |
| Maintenance | Repair, Replace, Upgrade, Config: one row per asset per date. PM rounds: one row per round, list the assets and the P number. |
|   | A restart, reset or plugging something back in is not maintenance. It lives in the Events row. |
|   | A fault that caused no downtime goes here only. |
|   | Cost = what we paid outside for that job, before tax and freight. Our own time and drawer stock = 0. Things bought for the drawer are not logged. |
|   | Give the Event number where there is one, and put the Maintenance number on the Events row. |
|   | When a job finishes something left Open, log the new work as its own row, then set the old row to Closed with the date. |
| Register | Shows what is in place today. The ID belongs to the spot, the serial belongs to the box. Swap the box: change serial, in-service date and firmware on the same row. |
|   | Old boxes and drives go on Retired. Batteries and cables do not. |
|   | When a spare is used for good, take its SPR row off. If it was only on loan, leave it and make a note. |
| PM schedule | Update Last done when a round is done. Next due works itself out. If a round is missed, leave Last done alone and say so in Notes. |
| Month summary | Copy the formulas down to the new month once the rows are in. |
| Initials | DL = Deepa Lindqvist, CW = Caleb West. Contractors by name and company. |

**Sheet: Events**

| Events: outages and planned downtime, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Asset | Start | End | Min down | Planned (Y/N) | Sev | Also affected | What happened | Cause | Fix | Ref / ticket | Maint. No. | Status |
| E26-001 | FW-01 | 2026-01-10 17:04 | 2026-01-10 17:10 | 6 | Y | 1 | WAN-1, LTE-01 | Internet off for firewall reboot | FortiOS upgrade | Came back clean, VPN and policies checked |   | M26-002 | Closed |
| E26-002 | SW-01 | 2026-01-10 17:36 | 2026-01-10 17:47 | 11 | Y | 1 | Everything behind the core | Whole LAN off for core reload | IOS XE upgrade | All uplinks and APs back by 17:51 |   | M26-003 | Closed |
| E26-003 | AP-09 | 2026-01-14 02:40 | 2026-01-14 08:15 | 335 | N | 3 |   | Yard AP down overnight | Ice in the weather boot, connector shorted | New end and boot |   | M26-005 | Closed |
| E26-004 | WAN-1 | 2026-01-17 16:15 | 2026-01-17 16:25 | 10 | Y | 2 |   | Fiber pulled for quarterly failover test | LTE failover test | LTE took over in under a minute, plugged fiber back in |   | M26-006 | Closed |
| E26-005 | SRV-01 | 2026-01-17 16:45 | 2026-01-17 17:04 | 19 | Y | 2 |   | Server reboot | Monthly patching | VMs up, order entry checked |   | M26-007 | Closed |
| E26-006 | WAN-1 | 2026-02-03 11:08 | 2026-02-03 12:10 | 62 | N | 2 |   | Fiber circuit down, LTE carried the building | Carrier line card failure at their hub | Carrier replaced card | LMF-2602-01187 |   | Closed |
| E26-007 | AP-05 | 2026-02-12 00:32 | 2026-02-12 04:19 | 13 | N | 3 |   | Dropped 4 times on the night shift | Bad patch cord at the dock IDF | New patch cord |   | M26-012 | Closed |
| E26-008 | SRV-01 | 2026-02-21 16:40 | 2026-02-21 16:57 | 17 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-015 | Closed |
| E26-009 | AP-02 | 2026-03-05 09:20 | 2026-03-05 15:42 | 382 | N | 3 |   | Front office AP dead, no PoE draw | Radio board failed | Replaced with new U6-Pro |   | M26-017 | Closed |
| E26-010 | SRV-01 | 2026-03-21 16:42 | 2026-03-21 17:01 | 19 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-021 | Closed |
| E26-011 | SW-05 | 2026-03-24 06:10 | 2026-03-24 06:38 | 28 | N | 2 | AP-08, RRC-01 | Ripening rooms offline | Plug knocked out by a pallet jack | Plugged back in, cord rerouted behind the post |   |   | Closed |
| E26-012 | TGW-01 | 2026-04-08 04:55 | 2026-04-08 05:49 | 54 | N | 3 |   | Temp gateway stopped answering | Gateway hung | Power cycled, readings backfilled |   |   | Closed |
| E26-013 | WAN-1 | 2026-04-18 16:18 | 2026-04-18 16:30 | 12 | Y | 2 |   | Fiber pulled for quarterly failover test | LTE failover test | LTE took over, plugged fiber back in |   | M26-025 | Closed |
| E26-014 | SRV-01 | 2026-04-18 16:50 | 2026-04-18 17:08 | 18 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-026 | Closed |
| E26-015 | AP-03 | 2026-05-06 22:48 | 2026-05-06 23:51 | 63 | N | 3 |   | Dock door 2 AP down | Water in the jack after washdown | New shielded end, boot added |   | M26-030 | Closed |
| E26-016 | SRV-01 | 2026-05-16 16:41 | 2026-05-16 16:58 | 17 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-033 | Closed |
| E26-017 | WAN-1 | 2026-05-21 03:14 | 2026-05-21 03:49 | 35 | N | 2 |   | Fiber circuit down, LTE carried the building | Carrier maintenance ran past its window | Came back by itself | LMF-2605-03302 |   | Closed |
| E26-018 | SW-04 | 2026-06-04 01:25 | 2026-06-04 02:02 | 37 | N | 2 | AP-06, AP-07, TGW-01, UPS-03 | Mezz IDF cut off from the core | Fiber jumper to SW-01 pinched in the rack door | New LC jumper, moved to the side channel |   | M26-036 | Closed |
| E26-019 | AP-07 | 2026-06-17 05:22 | 2026-06-17 06:10 | 48 | N | 3 |   | AP fell off the wall and pulled its cable out | Mounting bracket cracked | Zip-tied to the unistrut and plugged back in |   | M26-039 | Closed |
| E26-020 | SRV-01 | 2026-06-20 16:39 | 2026-06-20 16:56 | 17 | Y | 2 |   | Server reboot | Monthly patching | VMs up |   | M26-040 | Closed |
| E26-021 | AP-06 | 2026-07-02 03:12 | 2026-07-02 03:58 | 46 | N | 3 |   | Cooler A AP down | Water ran down the cable into the jack | Cut back cable, new shielded end and boot, drip loop added |   | M26-042 | Closed |
| E26-022 | SW-04 | 2026-07-05 21:47 | 2026-07-05 22:31 | 44 | N | 2 | AP-06, AP-07, TGW-01, UPS-03 | Mezz IDF and both coolers offline after a power blink in a storm | UPS-03 battery worn out, dropped its load and stayed off | UPS-03 turned back on by hand, all back by 22:34. Temp logger filled in its own gap. New battery in UPS-03 07/09 |   | M26-043 | Closed |
| E26-023 | WAN-1 | 2026-07-07 04:36 | 2026-07-07 09:14 | 278 | N | 2 |   | Fiber circuit down, LTE carried the building | Water main contractor cut the carrier's cable near Cermak and Ashland | Carrier spliced the cable, traffic went back to fiber by itself | LMF-2607-04418 |   | Closed |
| E26-024 | AP-04 | 2026-07-10 01:14 | 2026-07-10 04:44 | 16 | N | 3 |   | Dock door 6 AP dropped 5 times overnight | Cable D-12 crushed behind the dock bumper, likely by a forklift | Moved to spare drop D-19 the same morning. New cable D-12A pulled 07/17 |   | M26-044, M26-051 | Closed |
| E26-025 | FW-01 | 2026-07-11 17:05 | 2026-07-11 17:12 | 7 | Y | 1 | WAN-1, LTE-01 | Internet off for firewall reboot | FortiOS upgrade | Came back clean, VPN and policies checked |   | M26-047 | Closed |
| E26-026 | SW-01 | 2026-07-11 17:40 | 2026-07-11 17:52 | 12 | Y | 1 | Everything behind the core | Whole LAN off for core reload | IOS XE upgrade | All uplinks and APs back by 17:57, VLANs checked |   | M26-048 | Closed |
| E26-027 | SW-03 | 2026-07-14 23:20 | 2026-07-15 01:47 | 147 | N | 2 | AP-03, AP-04, AP-05, AP-09, UPS-02 | Dock and yard offline, shipping ran on paper tickets | SW-03 failed, stuck restarting (stack\_mgr process crash). Outlet and power supply ruled out | Spare SPR-01 put in with the saved config, all back by 01:50. Replacement from Cisco in 07/25 | Cisco SR 699482117, RMA 803114962 | M26-050, M26-058 | Closed |
| E26-028 | TGW-01 | 2026-07-16 06:30 | 2026-07-16 07:05 | 35 | N | 3 |   | Cooler temp gateway offline | Cleaning crew unplugged it to run the floor machine | Plugged back in, cord zip-tied, crew told |   |   | Closed |
| E26-029 | AP-04 | 2026-07-17 10:20 | 2026-07-17 11:50 | 90 | Y | 3 |   | Dock door 6 AP off the wall for new cable | Replacing crushed cable D-12 (E26-024) | New cable D-12A tested, AP back up | Wentworth 7731 | M26-051 | Closed |
| E26-030 | WAN-1 | 2026-07-18 16:20 | 2026-07-18 16:31 | 11 | Y | 2 |   | Fiber pulled for quarterly failover test | LTE failover test | LTE took over in 35 sec, plugged fiber back in |   | M26-052 | Closed |
| E26-031 | SRV-01 | 2026-07-18 16:40 | 2026-07-18 16:58 | 18 | Y | 2 |   | Server reboot | Monthly patching | VMs up, order entry checked |   | M26-053 | Closed |
| E26-032 | SW-03 | 2026-07-25 17:30 | 2026-07-25 17:48 | 18 | Y | 2 | AP-03, AP-04, AP-05, AP-09, UPS-02 | Dock and yard off to swap the switch | Loaned spare SPR-01 out, Cisco replacement in (E26-027) | Config loaded, all back by 17:51 | RMA 803114962 | M26-058 | Closed |
| E26-033 | AP-09 | 2026-07-29 13:05 | 2026-07-30 08:40 | 1175 | N | 3 |   | Yard AP dead after rain, port showed a power fault. Too wet to climb until morning | Water inside the AP case | Replaced with spare SPR-02, new gasket and boot |   | M26-059 | Closed |
| E26-034 | SW-05 | 2026-07-31 20:15 | 2026-07-31 20:37 | 22 | N | 2 | AP-08, RRC-01 | Ripening rooms offline | Breaker 12 in panel R tripped, floor heater plugged in on the switch's circuit | Heater unplugged, breaker reset, all back by 20:40. Open until the switch has its own circuit: Earl Stone, building electrician, booked 08/06 |   |   | Open |

**Sheet: Maintenance**

| Maintenance and repair, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No. | Date | Asset(s) | Type | Work done | Done by | Parts / serials | Vendor and ref | Cost | Event No. | Status | Closed |
| M26-001 | 2026-01-09 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 40/28/33 min | DL |   |   | 0 |   | Closed | 2026-01-09 |
| M26-002 | 2026-01-10 | FW-01 | Upgrade | FortiOS 7.4.8 to 7.4.9. Config saved first. (P-08) | DL |   |   | 0 | E26-001 | Closed | 2026-01-10 |
| M26-003 | 2026-01-10 | SW-01 | Upgrade | IOS XE 17.12.3 to 17.12.4. Config saved first. (P-08) | DL |   |   | 0 | E26-002 | Closed | 2026-01-10 |
| M26-004 | 2026-01-10 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-01-10 |
| M26-005 | 2026-01-14 | AP-09 | Repair | Cut back iced connector, new shielded end and weather boot | CW | Stock |   | 0 | E26-003 | Closed | 2026-01-14 |
| M26-006 | 2026-01-17 | LTE-01, FW-01 | PM | P-05 failover test. Pass, 40 sec to LTE, VPN re-formed | DL |   |   | 0 | E26-004 | Closed | 2026-01-17 |
| M26-007 | 2026-01-17 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-005 | Closed | 2026-01-17 |
| M26-008 | 2026-01-20 | AP-06, AP-07, AP-09 | PM | P-07 cooler and yard AP check. Boots, mounts and seals OK | CW |   |   | 0 |   | Closed | 2026-01-20 |
| M26-009 | 2026-01-21 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-01-21 |
| M26-010 | 2026-01-22 | NAS-01 | PM | P-06 restore test. AR folder and one VM file restored, opened OK | DL |   |   | 0 |   | Closed | 2026-01-22 |
| M26-011 | 2026-02-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 40/28/32 min | CW |   |   | 0 |   | Closed | 2026-02-10 |
| M26-012 | 2026-02-12 | AP-05 | Repair | Replaced patch cord, dock IDF panel to SW-03 Gi1/0/6 | CW | Stock |   | 0 | E26-007 | Closed | 2026-02-12 |
| M26-013 | 2026-02-14 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-02-14 |
| M26-014 | 2026-02-18 | SW-02 | Config | Gi1/0/14 moved to VLAN 20 (office) for new AR desk | DL |   |   | 0 |   | Closed | 2026-02-18 |
| M26-015 | 2026-02-21 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-008 | Closed | 2026-02-21 |
| M26-016 | 2026-02-24 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-02-24 |
| M26-017 | 2026-03-05 | AP-02 | Replace | Failed AP out, new U6-Pro in, adopted and set to fw 6.6.77 | DL | Out 28704E1A77C2, in 28704E9D31B4 | Kinzie Network Supply inv 48812 | 159 | E26-009 | Closed | 2026-03-05 |
| M26-018 | 2026-03-10 | NVR-01 | Repair | Bay 2 drive throwing SMART errors, replaced. No recording lost | DL | Out ZR50H8TX, in ZR52C1KV | Kinzie Network Supply inv 48871 | 208 |   | Closed | 2026-03-10 |
| M26-019 | 2026-03-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 39/28/32 min | DL |   |   | 0 |   | Closed | 2026-03-10 |
| M26-020 | 2026-03-14 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-03-14 |
| M26-021 | 2026-03-21 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-010 | Closed | 2026-03-21 |
| M26-022 | 2026-03-25 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-03-25 |
| M26-023 | 2026-04-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 39/27/31 min | CW |   |   | 0 |   | Closed | 2026-04-10 |
| M26-024 | 2026-04-11 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-04-11 |
| M26-025 | 2026-04-18 | LTE-01, FW-01 | PM | P-05 failover test. Pass, 35 sec to LTE | DL |   |   | 0 | E26-013 | Closed | 2026-04-18 |
| M26-026 | 2026-04-18 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-014 | Closed | 2026-04-18 |
| M26-027 | 2026-04-20 | AP-06, AP-07, AP-09 | PM | P-07 cooler and yard AP check. AP-06 boot reseated, others OK | CW |   |   | 0 |   | Closed | 2026-04-20 |
| M26-028 | 2026-04-22 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-04-22 |
| M26-029 | 2026-04-23 | NAS-01 | PM | P-06 restore test. Pricing share and order-entry DB restored OK | DL |   |   | 0 |   | Closed | 2026-04-23 |
| M26-030 | 2026-05-06 | AP-03 | Repair | New shielded end, strain relief and boot | CW | Stock |   | 0 | E26-015 | Closed | 2026-05-06 |
| M26-031 | 2026-05-09 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-05-09 |
| M26-032 | 2026-05-11 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 39/27/31 min | DL |   |   | 0 |   | Closed | 2026-05-11 |
| M26-033 | 2026-05-16 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-016 | Closed | 2026-05-16 |
| M26-034 | 2026-05-19 | SW-03 | Config | Spare dock drop D-19 tested and patched to Gi1/0/19, left shut | CW |   |   | 0 |   | Closed | 2026-05-19 |
| M26-035 | 2026-05-26 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-05-26 |
| M26-036 | 2026-06-04 | SW-04 | Repair | Replaced LC-LC jumper on uplink Te1/1/1 | CW | Stock |   | 0 | E26-018 | Closed | 2026-06-04 |
| M26-037 | 2026-06-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 38/27/30 min | CW |   |   | 0 |   | Closed | 2026-06-10 |
| M26-038 | 2026-06-13 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-06-13 |
| M26-039 | 2026-06-17 | AP-07 | Repair | Bracket cracked. Zip-tied for now, new bracket to be ordered | CW |   |   | 0 | E26-019 | Closed | 2026-07-22 |
| M26-040 | 2026-06-20 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-020 | Closed | 2026-06-20 |
| M26-041 | 2026-06-24 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-06-24 |
| M26-042 | 2026-07-02 | AP-06 | Repair | Cut back about 6 in of wet cable, new shielded end, grease and boot. Made a drip loop | CW | Stock |   | 0 | E26-021 | Closed | 2026-07-02 |
| M26-043 | 2026-07-09 | UPS-03 | Repair | Worn-out battery replaced with the unit running, nothing dropped. Battery date reset on the card. (P-09c) | DL | RBC132 battery pack | Kinzie Network Supply inv 49630 | 219 | E26-022 | Closed | 2026-07-09 |
| M26-044 | 2026-07-10 | AP-04 | Repair | Cable D-12 crushed. AP moved to spare drop D-19 (SW-03 Gi1/0/19) until a new cable could be pulled. Finished in M26-051 | CW |   |   | 0 | E26-024 | Closed | 2026-07-17 |
| M26-045 | 2026-07-10 | UPS-01, UPS-02, UPS-03 | PM | P-01 self-test. All pass, est. runtime 38/27/34 min (UPS-03 on its new battery) | DL |   |   | 0 |   | Closed | 2026-07-10 |
| M26-046 | 2026-07-11 | FW-01, SW-01 to SW-05 | PM | P-02 config backup to NAS-01 \\netcfg. 6 of 6 saved | DL |   |   | 0 |   | Closed | 2026-07-11 |
| M26-047 | 2026-07-11 | FW-01 | Upgrade | FortiOS 7.4.9 to 7.4.11. Config saved first. (P-08) | DL |   |   | 0 | E26-025 | Closed | 2026-07-11 |
| M26-048 | 2026-07-11 | SW-01 | Upgrade | IOS XE 17.12.4 to 17.12.5. Config saved first. (P-08) | DL |   |   | 0 | E26-026 | Closed | 2026-07-11 |
| M26-049 | 2026-07-13 | SW-02 | Config | Gi1/0/31 moved from VLAN 20 (office) to VLAN 40 (scales and labels) for new pallet label printer | DL |   |   | 0 |   | Closed | 2026-07-13 |
| M26-050 | 2026-07-15 | SW-03 | Replace | Failed switch out, spare SPR-01 in on loan with last saved config, same ports. Finished in M26-058 | CW | Out JAE26512C7K, in JAE27090HW2 (SPR-01) | Cisco SR 699482117 via Kinzie Network Supply | 0 | E26-027 | Closed | 2026-07-25 |
| M26-051 | 2026-07-17 | AP-04 | Repair | Pulled new cable D-12A from dock IDF panel to AP, routed above the door track with a steel guard. Tested OK. AP back on SW-03 Gi1/0/5, spare drop D-19 shut again. Finishes M26-044 | Brian Fields, Wentworth Low Voltage | Cable D-12A, 168 ft | Wentworth Low Voltage ticket 7731 | 563.6 | E26-024,<br>E26-029 | Closed | 2026-07-17 |
| M26-052 | 2026-07-18 | LTE-01, FW-01 | PM | P-05 failover test. Pass, 35 sec to LTE, VPN re-formed | DL |   |   | 0 | E26-030 | Closed | 2026-07-18 |
| M26-053 | 2026-07-18 | SRV-01 | PM | P-04 Windows updates on host and VMs, rebooted | DL |   |   | 0 | E26-031 | Closed | 2026-07-18 |
| M26-054 | 2026-07-21 | NAS-01 | Repair | Bay 3 drive failed 07/19, replaced with spare SPR-03. NAS stayed up and nightly backups kept running. Rebuild finished 07/22, healthy | DL | Out ZR51VZ8N, in ZR53M7JE (SPR-03) |   | 0 |   | Closed | 2026-07-22 |
| M26-055 | 2026-07-22 | SW-03, SW-04, UPS-02, UPS-03 | PM | P-03 cleaned filters and fans, dock and mezz IDF | CW |   |   | 0 |   | Closed | 2026-07-22 |
| M26-056 | 2026-07-22 | AP-07 | Repair | New wall bracket fitted, zip ties removed. Finishes M26-039 | CW | U6-PRO-MNT bracket | Kinzie Network Supply inv 49630 | 24 | E26-019 | Closed | 2026-07-22 |
| M26-057 | 2026-07-23 | NAS-01 | PM | P-06 restore test. July price sheets and one VM disk restored, opened OK | DL |   |   | 0 |   | Closed | 2026-07-23 |
| M26-058 | 2026-07-25 | SW-03 | Replace | Cisco replacement in for good, set to 17.12.4, config loaded and fresh copy saved to \\netcfg. SPR-01 wiped, back on the shelf. Failed switch sent back to Cisco 07/27. Finishes M26-050 | DL | Out JAE27090HW2 (SPR-01), in JAE29180KQ4 | Cisco RMA 803114962 via Kinzie Network Supply | 0 | E26-027,<br>E26-032 | Closed | 2026-07-25 |

… (1 more rows in the original file)

**Sheet: Register**

| Equipment register: what is in place now |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ID | What / where | Make and model | Serial (APs: MAC) | Mgmt IP | Firmware | In service | Support ends | Connects to | Battery date | Notes |
| FW-01 | Firewall, MDF | Fortinet FortiGate 80F | FGT80FTK22031847 | 10.24.1.1 | 7.4.11 | 2023-02-18 | 2027-02-17 | SW-01 Gi1/0/1, wan1 fiber, wan2 LTE |   | On UPS-01 |
| WAN-1 | Fiber internet, MDF wall | Lakeshore Metro Fiber 200/200 | Ckt 60/LXGS/204417 | 203.0.113.41 |   | 2023-02-18 |   | FW-01 wan1 |   | Carrier NOC 312-555-0144 |
| LTE-01 | Backup internet, MDF | Cradlepoint E300 | WA231900417729 | 10.24.1.9 | 7.24.40 | 2023-06-03 | 2028-06-02 | FW-01 wan2 |   | On UPS-01 |
| SW-01 | Core switch, MDF | Cisco C9200L-24T-4X-E | JAE26480T5M | 10.24.1.2 | 17.12.5 | 2023-02-18 | 2028-02-17 | Core |   | On UPS-01 |
| SW-02 | Office switch, MDF | Cisco C9200L-48P-4X-E | JAE26480T91 | 10.24.1.3 | 17.12.4 | 2023-02-18 | 2028-02-17 | SW-01 Te1/1/1 |   | On UPS-01 |
| SW-03 | Dock switch, dock IDF | Cisco C9200L-24P-4X-E | JAE29180KQ4 | 10.24.1.4 | 17.12.4 | 2026-07-25 | 2028-02-24 | SW-01 Te1/1/2 |   | On UPS-02 |
| SW-04 | Cooler switch, mezz IDF | Cisco C9200L-24P-4X-E | JAE26512CA3 | 10.24.1.5 | 17.12.4 | 2023-02-25 | 2028-02-24 | SW-01 Te1/1/3 |   | On UPS-03 |
| SW-05 | Ripening room switch | Cisco C1000-8FP-2G-L | PSZ27141F8R | 10.24.1.6 | 15.2(7)E9 | 2023-10-07 | 2028-10-06 | SW-01 Te1/1/4 |   | No UPS. Wall outlet, panel R ckt 12 |
| SRV-01 | Hyper-V host, MDF | Dell PowerEdge T350 | 7XK2LT3 | 10.24.1.10 | BIOS 1.10.2 | 2023-03-11 | 2028-03-10 | SW-01 Gi1/0/5, 6 |   | VMs: order entry, DC, file |
| NAS-01 | Backup NAS, MDF | Synology RS1221+ | 2230SBR7K41TE | 10.24.1.11 | DSM 7.2.2 | 2023-03-11 | 2028-03-10 | SW-01 Gi1/0/7 |   | 8 TB ST8000NE001. Bay 1 ZR51W0PD, bay 2 ZR51W0QA, bay 3 ZR53M7JE, bay 4 ZR51W1C6 |
| NVR-01 | Camera recorder, MDF | Synology DVA1622 | 2280TQR93XY0B | 10.24.1.12 | DSM 7.2.2 | 2024-04-20 | 2027-04-19 | SW-01 Gi1/0/8 |   | Bay 2 drive replaced 03/10/2026 |
| MON-01 | Monitor and syslog box, MDF | Lenovo ThinkCentre M75q | PF4HL2ZK | 10.24.1.15 | Debian 12 | 2024-01-13 |   | SW-01 Gi1/0/10 |   | On UPS-01 |
| UPS-01 | MDF UPS | APC SMT2200RM2U, AP9640 card | AS2249170836 | 10.24.1.21 | NMC 2.5.2 | 2023-02-18 |   | SW-01 Gi1/0/11 | 2025-02-12 | Takes RBC43 |
| UPS-02 | Dock IDF UPS | APC SMT1000RM2U, AP9640 card | AS2251284417 | 10.24.1.22 | NMC 2.5.2 | 2023-02-25 |   | SW-03 Gi1/0/22 | 2025-02-19 | Takes RBC132 |
| UPS-03 | Mezz IDF UPS | APC SMT1000RM2U, AP9640 card | AS2251284460 | 10.24.1.23 | NMC 2.5.2 | 2023-02-25 |   | SW-04 Gi1/0/22 | 2026-07-09 | Takes RBC132 |
| AP-01 | Office, sales | Ubiquiti U6-Pro | 28704E1A7702 | 10.24.1.31 | 6.6.77 | 2023-03-04 |   | SW-02 Gi1/0/41 |   |   |
| AP-02 | Office, front | Ubiquiti U6-Pro | 28704E9D31B4 | 10.24.1.32 | 6.6.77 | 2026-03-05 |   | SW-02 Gi1/0/42 |   |   |
| AP-03 | Dock door 2 | Ubiquiti U6-Pro | 28704E1A7718 | 10.24.1.33 | 6.6.77 | 2023-03-04 |   | SW-03 Gi1/0/4, cable D-11 |   |   |
| AP-04 | Dock door 6 | Ubiquiti U6-Pro | 28704E1A772B | 10.24.1.34 | 6.6.77 | 2023-03-04 |   | SW-03 Gi1/0/5, cable D-12A |   |   |
| AP-05 | Dock door 10 | Ubiquiti U6-Pro | 28704E1A7731 | 10.24.1.35 | 6.6.77 | 2023-03-04 |   | SW-03 Gi1/0/6, cable D-13 |   |   |
| AP-06 | Cooler A | Ubiquiti U6-Pro | 28704E1A7749 | 10.24.1.36 | 6.6.77 | 2023-03-04 |   | SW-04 Gi1/0/4, cable M-04 |   |   |
| AP-07 | Cooler B | Ubiquiti U6-Pro | 28704E1A7750 | 10.24.1.37 | 6.6.77 | 2023-03-04 |   | SW-04 Gi1/0/5, cable M-05 |   |   |
| AP-08 | Ripening rooms | Ubiquiti U6-Pro | 28704E1A7766 | 10.24.1.38 | 6.6.77 | 2023-10-07 |   | SW-05 Gi1/0/2 |   |   |
| AP-09 | Yard pole | Ubiquiti U6-Mesh | E43883D7419A | 10.24.1.39 | 6.6.77 | 2026-07-30 |   | SW-03 Gi1/0/11, cable D-21 |   |   |
| TGW-01 | Cooler temperature gateway, mezz | Monnit EGW4 | 981204 | 10.24.1.41 | 4.5.1 | 2024-08-10 |   | SW-04 Gi1/0/8 |   | Food safety reads from this |
| RRC-01 | Ripening room controller | Controls panel, room vendor's | RR-3350-07 | 10.24.1.42 |   | 2023-10-07 |   | SW-05 Gi1/0/4 |   | Vendor maintains the panel, we own the port |
| SPR-01 | Spare switch, MDF shelf | Cisco C9200L-24P-4X-E | JAE27090HW2 |   | 17.12.4 | 2023-10-07 | 2028-10-06 |   |   | Cold spare for SW-03 or SW-04. On loan as SW-03 07/15 to 07/25/2026, then wiped and put back |

**Sheet: Retired**

| Retired equipment |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Serial | Was | Make and model | In service | Out | Why | Where it went |
| FGT60ETK19008812 | FW-01 | Fortinet FortiGate 60E | 2019-04-13 | 2023-02-18 | End of life | E-waste, Kinzie pickup 03/2023 |
| FDO1842B0QX | SW-01 | Cisco WS-C2960X-24TS-L | 2015-01-24 | 2023-02-18 | Replaced in refresh | E-waste, Kinzie pickup 03/2023 |
| FDO1842B1C4 | SW-03 | Cisco WS-C2960X-24PS-L | 2015-01-31 | 2023-02-25 | Replaced in refresh | E-waste, Kinzie pickup 03/2023 |
| 28704E1A77C2 | AP-02 | Ubiquiti U6-Pro | 2023-03-04 | 2026-03-05 | Radio board failed (M26-017) | E-waste, Kinzie pickup 04/2026 |
| ZR50H8TX | NVR-01 bay 2 | Seagate ST8000NE001 8 TB | 2024-04-20 | 2026-03-10 | SMART errors (M26-018) | Shredded 04/14/2026 |
| JAE26512C7K | SW-03 | Cisco C9200L-24P-4X-E | 2023-02-25 | 2026-07-15 | Failed, stuck restarting (M26-050) | Returned to Cisco 07/27/2026, RMA 803114962 |
| ZR51VZ8N | NAS-01 bay 3 | Seagate ST8000NE001 8 TB | 2023-03-11 | 2026-07-21 | Drive failed (M26-054) | Locked drawer, waiting for next shred run |
| E43883B20C15 | AP-09 | Ubiquiti U6-Mesh | 2023-05-20 | 2026-07-30 | Water inside the case (M26-059) | E-waste shelf |

**Sheet: PM schedule**

| Preventive maintenance schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| PM | Job | Assets | Every (months) | Last done | Next due | Notes |
| P-01 | UPS self-test | UPS-01, UPS-02, UPS-03 | 1 | 2026-07-10 | 2026-08-10 |   |
| P-02 | Switch and firewall config backup | FW-01, SW-01 to SW-05 | 1 | 2026-07-11 | 2026-08-11 | To NAS-01 \\netcfg |
| P-03 | Clean filters and fans | Dock IDF, mezz IDF | 1 | 2026-07-22 | 2026-08-22 |   |
| P-04 | Server patching and reboot | SRV-01 | 1 | 2026-07-18 | 2026-08-18 | Saturday window |
| P-05 | LTE failover test | LTE-01, FW-01 | 3 | 2026-07-18 | 2026-10-18 |   |
| P-06 | Backup restore test | NAS-01 | 3 | 2026-07-23 | 2026-10-23 |   |
| P-07 | Cooler and yard AP check (boots, mounts, seals) | AP-06, AP-07, AP-09 | 3 | 2026-04-20 | 2026-07-20 | July round missed. Set for Sat 08/08/2026 |
| P-08 | Firewall and core firmware | FW-01, SW-01 | 6 | 2026-07-11 | 2027-01-11 |   |
| P-09a | UPS battery replacement | UPS-01 | 36 | 2025-02-12 | 2028-02-12 |   |
| P-09b | UPS battery replacement | UPS-02 | 36 | 2025-02-19 | 2028-02-19 |   |
| P-09c | UPS battery replacement | UPS-03 | 36 | 2026-07-09 | 2029-07-09 |   |

**Sheet: Month summary**

| Month summary 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Month | Unplanned incidents | Sev 1 | Sev 2 | Sev 3 | Unplanned min down | Planned events | Planned min down | Fiber (WAN-1) availability | Maintenance rows | Outside cost |
| 2026-01-01 | 1 | 0 | 0 | 1 | 335 | 4 | 46 | 1 | 10 | 0 |
| 2026-02-01 | 2 | 0 | 1 | 1 | 75 | 1 | 17 | 0.9985 | 6 | 0 |
| 2026-03-01 | 2 | 0 | 1 | 1 | 410 | 1 | 19 | 1 | 6 | 367 |
| 2026-04-01 | 1 | 0 | 0 | 1 | 54 | 2 | 30 | 1 | 7 | 0 |
| 2026-05-01 | 2 | 0 | 1 | 1 | 98 | 1 | 17 | 0.9992 | 6 | 0 |
| 2026-06-01 | 2 | 0 | 1 | 1 | 85 | 1 | 17 | 1 | 6 | 0 |
| 2026-07-01 | 8 | 0 | 4 | 4 | 1763 | 6 | 156 | 0.9938 | 18 | 806.6 |
| 2026-08-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-09-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-10-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-11-01 |   |   |   |   |   |   |   |   |   |   |
| 2026-12-01 |   |   |   |   |   |   |   |   |   |   |
| Sev counts are unplanned incidents only. Fiber availability leaves out planned work. |   |   |   |   |   |   |   |   |   |   |
