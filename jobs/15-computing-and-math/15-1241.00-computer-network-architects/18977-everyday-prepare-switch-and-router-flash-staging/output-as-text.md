# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-1187\_command\_files\_20261215.zip

[Open the file](output/CHG-1187_command_files_20261215.zip) · ZIP archive, 17 KB

```
TUL-CORE-01_20261215.txt  (5,113 bytes)
TUL-ACC-01_20261215.txt  (5,382 bytes)
TUL-ACC-02_20261215.txt  (4,172 bytes)
TUL-ACC-03_20261215.txt  (3,256 bytes)
TUL-SHP-01_20261215.txt  (4,609 bytes)
TUL-SHP-02_20261215.txt  (3,466 bytes)
TUL-RTR-01_20261215.txt  (3,885 bytes)
SAP-RTR-01_20261215.txt  (3,698 bytes)
SAP-ACC-01_20261215.txt  (5,024 bytes)
SAP-SHP-01_20261215.txt  (3,338 bytes)
CAT-RTR-01_20261215.txt  (3,425 bytes)
CAT-ACC-01_20261215.txt  (4,214 bytes)
```

## CHG-1187\_flash\_workbook.xlsx

[Open the file](output/CHG-1187_flash_workbook.xlsx) · Excel workbook, 42 KB

**Sheet: Files**

| CHG-1187: files on each flash |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the captures of December 10, 2026. Ages are counted to the night of the work, December 15. Files being deleted are listed first for each flash. Filter on Action to see only those. |   |   |   |   |   |   |   |   |   |   |   |   |
| Device | Switch | Flash | Folder | Name | Kind | Size (bytes) | File date | Action | Type | Why | Copied to (on tul-files02) | Removed with |
| TUL-CORE-01 | 1 (active) | flash: | (root) | vlan60\_uplink.pcap | File | 18878780 | 2026-02-25 | Delete | Capture or dump over 30 days | Packet capture, 293 days old on the night. Over 30 days, no copy needed. |   | delete |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k\_iosxe.17.06.05.SPA.bin | File | 1076356456 | 2023-04-22 | Delete | Old image | Old release 17.06.05, not in a boot line. Same-size copy is in images/ on the server. |   | delete |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-cc\_srdriver.17.06.05.SPA.pkg | File | 20455424 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-espbase.17.06.05.SPA.pkg | File | 97966080 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-guestshell.17.06.05.SPA.pkg | File | 12945408 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-rpbase.17.06.05.SPA.pkg | File | 551115776 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-rpboot.17.06.05.SPA.pkg | File | 43075237 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-sipbase.17.06.05.SPA.pkg | File | 33370112 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-sipspa.17.06.05.SPA.pkg | File | 34478080 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-srdriver.17.06.05.SPA.pkg | File | 25863168 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-webui.17.06.05.SPA.pkg | File | 21537792 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-wlc.17.06.05.SPA.pkg | File | 214204416 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k\_iosxe.17.06.05.SPA.conf | File | 7520 | 2023-04-22 | Delete | Old packages | Package list of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 1 (active) | flash: | (root) | TUL-CORE-01\_before\_vlan60.cfg | File | 43580 | 2026-02-24 | Copy off, then delete | Saved config | Saved config copy. Copied to the archive first. | archive/TUL-CORE-01/TUL-CORE-01\_before\_vlan60.cfg | delete |
| TUL-CORE-01 | 1 (active) | flash: | (root) | core-pre-ospf-cleanup.cfg | File | 41757 | 2025-05-13 | Copy off, then delete | Saved config | Saved config copy. Copied to the archive first. | archive/TUL-CORE-01/core-pre-ospf-cleanup.cfg | delete |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k\_iosxe.17.09.04a.SPA.bin | File | 1235296580 | 2024-03-16 | Delete | Spare .bin of running release | Spare copy of the running release 17.09.04a. The switch runs from the packages. Same-size copy is in images/ on the server. |   | delete |
| TUL-CORE-01 | 1 (active) | flash: | (root) | eem | Folder | 4096 | 2024-08-06 | Keep | Named in config | In the running-config: event manager directory user policy "flash:/eem". |   |   |
| TUL-CORE-01 | 1 (active) | flash: | eem | trunk-flap.tcl | File | 2846 | 2024-08-06 | Keep | Named in config | In the running-config: event manager directory user policy "flash:/eem". |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-cc\_srdriver.17.09.04a.SPA.pkg | File | 23504896 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-espbase.17.09.04a.SPA.pkg | File | 112414720 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-guestshell.17.09.04a.SPA.pkg | File | 14851072 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-rpbase.17.09.04a.SPA.pkg | File | 632474624 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-rpboot.17.09.04a.SPA.pkg | File | 49422139 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-sipbase.17.09.04a.SPA.pkg | File | 38303744 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-sipspa.17.09.04a.SPA.pkg | File | 39539712 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-srdriver.17.09.04a.SPA.pkg | File | 29659136 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-webui.17.09.04a.SPA.pkg | File | 24742912 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k-wlc.17.09.04a.SPA.pkg | File | 245833728 | 2024-03-16 | Keep | Running image | Package of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | cat9k\_iosxe.17.09.04a.SPA.conf | File | 7521 | 2024-03-16 | Keep | Running image | Package list of the running release 17.09.04a. Fallback after the upgrade. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | packages.conf | File | 7521 | 2024-03-16 | Keep | Running image | The switch boots from this file (boot system line). |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | .installer | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | .prst\_sync | Folder | 4096 | 2026-12-10 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | .rollback\_timer | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | boothelper.log | File | 828 | 2024-03-16 | Keep | System | System boot log. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | bootloader\_evt\_handle.log | File | 33171 | 2026-11-21 | Keep | System | System boot log. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | core | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | dc\_profile\_dir | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | gs\_script | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | license\_evlog | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | memleak.tcl | File | 134458 | 2024-03-16 | Keep | System | Script shipped with IOS XE. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | nvram\_config | File | 2097152 | 2026-12-09 | Keep | System | NVRAM copy. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | nvram\_config\_bkup | File | 2097152 | 2026-12-09 | Keep | System | NVRAM copy. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | onep | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | pnp-info | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | rdope\_out.txt | File | 3136 | 2024-03-16 | Keep | System | System output file. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | throughput\_monitor\_params | File | 30 | 2026-11-21 | Keep | System | System settings file. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | tracelogs | Folder | 36864 | 2026-12-10 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 1 (active) | flash: | (root) | vlan.dat | File | 3158 | 2026-11-03 | Keep | System | VLAN database. Backed up first. | configs/TUL-CORE-01/TUL-CORE-01\_20261215\_vlan.dat |   |
| TUL-CORE-01 | 1 (active) | flash: | core | modules | Folder | 4096 | 2024-03-16 | Keep | System | System folder, written by the device. |   |   |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-cc\_srdriver.17.06.05.SPA.pkg | File | 20455424 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-espbase.17.06.05.SPA.pkg | File | 97966080 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-guestshell.17.06.05.SPA.pkg | File | 12945408 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-rpbase.17.06.05.SPA.pkg | File | 551115776 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-rpboot.17.06.05.SPA.pkg | File | 43075237 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-sipbase.17.06.05.SPA.pkg | File | 33370112 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-sipspa.17.06.05.SPA.pkg | File | 34478080 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |
| TUL-CORE-01 | 2 | flash-2: | (root) | cat9k-srdriver.17.06.05.SPA.pkg | File | 25863168 | 2023-04-22 | Delete | Old packages | Package of old release 17.06.05. No copy needed. |   | install remove inactive |

… (446 more rows in the original file)

**Sheet: Space**

| CHG-1187: space on each flash |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All sizes in bytes. Free now is from the December 10 captures. Space cleared adds up the files marked for deletion on the Files sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Device | Model | Switch | Flash | Total flash | Free now | Space cleared | New image | Size of new image | Loaded on this flash? | Free after | Minimum free (NET-STD-07, section 5) | Over the minimum by | Meets the standard? |
| TUL-CORE-01 | C9300-24S | 1 (active) | flash: | 11353194496 | 6333800448 | 3385636166 | cat9k\_iosxe.17.12.06.SPA.bin | 1297702740 | Yes | 8421733874 | 1397702740 | 7024031134 | Yes |
| TUL-CORE-01 | C9300-24S | 2 | flash-2: | 11353194496 | 8710328320 | 1055019013 | cat9k\_iosxe.17.12.06.SPA.bin | 1297702740 | No, active switch only | 9765347333 | 1397702740 | 8367644593 | Yes |
| TUL-ACC-01 | C9300-48P | 1 | flash-1: | 11353194496 | 6622474240 | 3186079060 | cat9k\_iosxe.17.12.06.SPA.bin | 1297702740 | No, active switch only | 9808553300 | 1397702740 | 8410850560 | Yes |
| TUL-ACC-01 | C9300-48P | 2 (active) | flash: | 11353194496 | 8620269568 | 1103132640 | cat9k\_iosxe.17.12.06.SPA.bin | 1297702740 | Yes | 8425699468 | 1397702740 | 7027996728 | Yes |
| TUL-ACC-01 | C9300-48P | 3 | flash-3: | 11353194496 | 8705527808 | 1055019013 | cat9k\_iosxe.17.12.06.SPA.bin | 1297702740 | No, active switch only | 9760546821 | 1397702740 | 8362844081 | Yes |
| TUL-ACC-02 | C9200L-48P-4G | 1 | flash: | 1956839424 | 483139584 | 913610713 | cat9k\_lite\_iosxe.17.12.06.SPA.bin | 527013412 | Yes | 869736885 | 627013412 | 242723473 | Yes |
| TUL-ACC-03 | C9200L-48P-4G | 1 | flash: | 1956839424 | 434143232 | 933435590 | cat9k\_lite\_iosxe.17.12.06.SPA.bin | 527013412 | Yes | 840565410 | 627013412 | 213551998 | Yes |
| TUL-SHP-01 | WS-C2960X-48FPD-L | 1 (active) | flash1: | 122185728 | 68772352 | 25916623 | c2960x-universalk9-mz.152-7.E13.bin | 28010016 | Yes | 66678959 | 12218573 | 54460386 | Yes |
| TUL-SHP-01 | WS-C2960X-48FPD-L | 2 | flash2: | 122185728 | 22888960 | 71929063 | c2960x-universalk9-mz.152-7.E13.bin | 28010016 | Yes | 66808007 | 12218573 | 54589434 | Yes |
| TUL-SHP-02 | WS-C2960X-24PS-L | 1 | flash: | 122185728 | 64590336 | 29996215 | c2960x-universalk9-mz.152-7.E13.bin | 28010016 | Yes | 66576535 | 12218573 | 54357962 | Yes |
| TUL-RTR-01 | ISR4331/K9 | n/a | bootflash: | 3249049600 | 953425920 | 736816544 | isr4300-universalk9.17.12.06.SPA.bin | 752547428 | Yes | 937695036 | 324904960 | 612790076 | Yes |
| SAP-RTR-01 | ISR4331/K9 | n/a | bootflash: | 3249049600 | 1617809408 | 686994602 | isr4300-universalk9.17.12.06.SPA.bin | 752547428 | Yes | 1552256582 | 324904960 | 1227351622 | Yes |
| SAP-ACC-01 | C9200L-48P-4G | 1 (active) | flash: | 1956839424 | 478097408 | 913578909 | cat9k\_lite\_iosxe.17.12.06.SPA.bin | 527013412 | Yes | 864662905 | 627013412 | 237649493 | Yes |
| SAP-ACC-01 | C9200L-48P-4G | 2 | flash-2: | 1956839424 | 596185088 | 766561364 | cat9k\_lite\_iosxe.17.12.06.SPA.bin | 527013412 | No, active switch only | 1362746452 | 627013412 | 735733040 | Yes |
| SAP-SHP-01 | WS-C2960X-48FPD-L | 1 | flash: | 122185728 | 68444672 | 25915490 | c2960x-universalk9-mz.152-7.E13.bin | 28010016 | Yes | 66350146 | 12218573 | 54131573 | Yes |
| CAT-RTR-01 | ISR4321/K9 | n/a | bootflash: | 3249049600 | 1912545280 | 514337193 | isr4300-universalk9.17.12.06.SPA.bin | 752547428 | Yes | 1674335045 | 324904960 | 1349430085 | Yes |
| CAT-ACC-01 | C9200L-24P-4G | 1 | flash: | 1956839424 | 270221312 | 1126466075 | cat9k\_lite\_iosxe.17.12.06.SPA.bin | 527013412 | Yes | 869673975 | 627013412 | 242660563 | Yes |
| Minimum free, 9300 and 9200L: size of the new image plus 100,000,000 bytes on every stack member, including members the image is not loaded on. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum free, 2960-X and ISR: 10% of total flash. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Folder sizes are not counted in space cleared. Logs keep growing, so the figures on the night will differ slightly. |   |   |   |   |   |   |   |   |   |   |   |   |   |
