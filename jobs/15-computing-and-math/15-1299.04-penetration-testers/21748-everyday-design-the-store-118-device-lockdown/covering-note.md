Emily, the switch change file for Sergio and the design document (6 pages) for Kathryn's board and the owners are ready. I checked the access lists by script against the owners' emails and the flow export. Everything they asked for gets through, and the route we took from the camera in March is blocked. I had no 3850 to test on, so Sergio should read the change file before Thursday.

**How it works**
- 26 devices move into six new segments, VLANs 210 to 215. The refrigeration controller keeps its address and has VLAN 20 to itself.
- The cameras, printers, UPS cards and switch get patched.
- The scales move first. If they don't work by 12:30 AM they go back, and nobody touches anything from 1:45 to 2:15.

**Needs an answer before Thursday**
1. **Sergio:** who owns `lm-store`? It is a second full-admin account on the switch that the standard doesn't allow. The D-09 web page flaw is used to create accounts like this. If nobody recognises it, look into a possible break-in before going ahead.
2. **Sergio:** is there a DHCP reservation for Janice Vargas's PC? The camera rule depends on it staying at 10.118.10.21.
3. **Kathryn:** does the 20-minute switch restart need its own PCI-07 change? It takes the registers offline, but we don't touch their settings.
4. **Janet:** how will the integrator load the door firmware on 5 May? A laptop plugged in at the store will no longer reach the controller.
5. **Samuel:** can he put the five new scale addresses on the Nessus skip list before the 3 May scan?

**Still vulnerable afterwards, but boxed in**
- Door controller: until 5 May.
- Refrigeration controller: until October 2026.
- Scales: until February 2027.

**Two things beyond store 118**
- The other 40 stores probably have the same switch web page and Smart Install turned on. Turning them off takes three commands and no outage, so I suggest a separate change now rather than waiting for the rollout.
- Any switch password, SNMP string or camera password shared with other stores should be changed there too.

The times are my estimates, apart from Sergio's 20 minutes and Keisha's 5 minutes per scale. The passwords and keys in the change file are markers for Sergio to fill in from the vault.

Files are in output/:
- SW-118-01_change_2026-04-23.txt
- Store_118_fix_design.docx
