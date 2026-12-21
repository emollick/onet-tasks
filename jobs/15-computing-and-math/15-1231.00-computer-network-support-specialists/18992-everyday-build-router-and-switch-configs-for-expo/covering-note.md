**Subject:** RE: SWIE26 configs, due Thursday noon

Agnieszka,

The four configs and the patch workbook are ready. The configs are complete files for Homer to load Friday.

I checked the workbook against the configs on every port, and both against the orders and Homer's drop list. Everything agrees, and nothing from October's show is left. I checked the files on my computer, not on the kit, so Friday's bench load is the first real test.

**The WAN is different from October**
- The handoff is single-mode fiber on tagged VLAN 3412, so the WAN address sits on router Gi0/0/0.3412. CDP and LLDP are off toward the venue, as Keith asks.
- The WAN is shaped to 500 Mbps. Our caps add up to 465 each way.

**Dedicated orders**

| VLAN | Order | Exhibitor | Down / up (Mbps) | Addresses |
|---|---|---|---|---|
| 201 | SO-7106 | Sonoran Flow Controls | 25 / 25 | 203.0.113.74–.78 |
| 202 | SO-7111 | Agave Pump & Motor | 20 / 20 | DHCP |
| 203 | SO-7114 | HydroLogic Telemetry | 50 / 50 | 203.0.113.82–.91 |
| 204 | SO-7119 | Ballroom webcast | 10 / 50 | DHCP |
| 205 | SO-7123 | Verde Valley, booths 418 and 517 | 30 / 30 for both | DHCP |
| 206 | SO-7131 | Copper State SCADA | 10 / 10 | 203.0.113.98–.100 |
| 207 | SO-7137 | Gila Basin Aerial Survey | 50 / 10 | DHCP |
| 208 | SO-7140 | Palo Brea Water Analytics | 25 / 25 | 203.0.113.106–.110 |
| 209 | SO-7144 | Superstition Tank & Liner | 20 / 20 | DHCP |

**Order notes**
- **PoE:** It is on for HydroLogic's camera at A-27 and off at A-26.
- **Fixed speed:** B-14, Copper State SCADA, is set to 100/full.
- **Badge printers:** They are reserved at 10.2.20.11 to .13.
- **Dark ports:** The two cancelled drops (A-21, B-08) and the two spares (A-13, B-20) are shut down.

**For Homer**
1. **Pack the optics.** We need five 1000BASE-LX SFPs: one for the router and two for each closet uplink. We also need single-mode LC patch cords. October's WAN was copper.
2. **Check IDF-B on the bench.** It sat out October, and an old VLAN database could override the new file. After the reload, run `show vlan brief` and look for 10, 50, 103, 205, 206, 207, 209 and 999. If they differ, delete `vlan.dat` and reload.
3. **Test SSH to all four devices,** since the hostnames changed and the keys stay on the boxes.
4. **Test the WAN on site.** The circuit is not live until Monday 11/16 at 06:00, the same time move-in starts.

**My choices where the standard is silent**
- The NOC test ports keep October's setup, with PoE on.
- I added rates and order notes to the workbook's Notes column so Tamika's desk can answer from one row.

Tariq
