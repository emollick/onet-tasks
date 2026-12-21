# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-STD-07\_Flash\_Housekeeping\_rev4.docx

[Open the file](inputs/NET-STD-07_Flash_Housekeeping_rev4.docx) · Word document, 38 KB

NET-STD-07, rev 4. Effective September 8, 2026. Owner: Lars Walsh, Network. Applies to all in-service Cisco switches and routers.

#### 1. Scope of a staging night

A staging night backs up each device, clears its flash and loads the approved image so the upgrade can be done later under its own change. Boot statements are not touched. No install add, no activate, no reload.

#### 2. Back up first

Nothing is deleted from a device until its backup and its copy-offs have gone through.

- Every device: running-config, to configs/HOST/HOST_YYYYMMDD_pre.cfg

- Switches: flash:vlan.dat, to configs/HOST/HOST_YYYYMMDD_vlan.dat (one per stack)

- HOST is the hostname in capitals. The date is the night of the work.

#### 3. What stays and what goes

| **File**                                                                                                                                    | **What we do**                                                                                                                      |
|---------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Running image and whatever it boots from                                                                                                    | Stays. It is the fallback after the upgrade.                                                                                        |
| Any file named in the running-config, including every boot system line                                                                      | Stays until the line is taken out.                                                                                                  |
| Files and folders the device writes or ships for itself (nvram, config.text, vlan.dat, logs, certificates, .installer, tracelogs and so on) | Stays.                                                                                                                              |
| The .bin of the running release on an install-mode switch                                                                                   | Goes. The packages are the running image; the .bin is a spare copy.                                                                 |
| Older images and their packages, and ROMMON packages already applied                                                                        | Goes. Old packages come off with the install commands, never by hand.                                                               |
| Part-copied images                                                                                                                          | Goes.                                                                                                                               |
| Saved config copies (.cfg)                                                                                                                  | Copy to archive/HOST/, then goes.                                                                                                   |
| Crash files, cores and system reports                                                                                                       | Copy to crash/HOST/, then goes. If there is an open TAC case on the device, it stays where it is until the case closes.             |
| Packet captures, show tech and debug dumps, leftover .old files                                                                             | Goes once it is more than 30 days old on the night, no copy needed. Newer than that, leave it. Somebody is probably still using it. |

We do not throw away the last copy of an image. If an image (.bin) that is due to go is not in the images folder on the server, copy it there first. Packages do not need a copy.

#### 4. Loading the new image

- Use the file on the current approved images list and check it on the device against the listed MD5.

- 9300 and 9200L stacks: load it on the active switch only. install add sends it to the other members on upgrade night.

- 2960-X stacks: every member needs its own copy.

- The new image goes in the root of flash (bootflash on the routers).

#### 5. Room to leave

- 9300 and 9200L: after the load, every member must have free space of at least the size of the new image plus 100 MB (100,000,000 bytes), so it can unpack.

- 2960-X and ISR: at least 10% of total flash free on every member after the load.

#### 6. File server

tul-files02, 10.20.5.40, by FTP. The account (netxfer) and source interface are already in every device config under ip ftp, so no user name or password goes in a command. Paths start at the FTP root: images/, configs/HOST/, archive/HOST/, crash/HOST/. Files keep their own names except the backups in section 2.

#### 7. Command files

- One plain text file per device, named HOST_YYYYMMDD.txt, in the order it is to be run.

- Comment lines start with an exclamation mark.

- Full file names. No wildcards on a delete.

- Whoever runs it goes line by line and answers the prompts.

- End with a directory listing of every flash so we have the after picture.

## approved\_images\_2026Q4.xlsx

[Open the file](inputs/approved_images_2026Q4.xlsx) · Excel workbook, 6 KB

**Sheet: Approved**

| Platform | Models here | Release | File name | Size (bytes) | MD5 | Approved | By |
|---|---|---|---|---|---|---|---|
| Catalyst 9300 | C9300-24S, C9300-48P | 17.12.06 | cat9k\_iosxe.17.12.06.SPA.bin | 1297702740 | cb8faaf40c4c529b2bde1dbfa8a84fa2 | 2026-11-17 | L. Walsh |
| Catalyst 9200L | C9200L-48P-4G, C9200L-24P-4G | 17.12.06 | cat9k\_lite\_iosxe.17.12.06.SPA.bin | 527013412 | 21eb441950f600daf36c97a90d34ea12 | 2026-11-17 | L. Walsh |
| ISR 4300 | ISR4331, ISR4321 | 17.12.06 | isr4300-universalk9.17.12.06.SPA.bin | 752547428 | 896ecf7d85f2396cf62fc57d95514940 | 2026-11-17 | L. Walsh |
| Catalyst 2960-X | WS-C2960X-48FPD-L, WS-C2960X-24PS-L | 15.2(7)E13 | c2960x-universalk9-mz.152-7.E13.bin | 28010016 | fe03b6007ba3a08f296f3f55dec9ac03 | 2026-11-17 | L. Walsh |

## flash\_capture\_CAT\_2026-12-10.txt

[Open the file](inputs/flash_capture_CAT_2026-12-10.txt) · text, 7 KB

```
=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.12.10 10:03:07 =~=~=~=~=~=~=~=~=~=~=~=

CAT-RTR-01#show clock
10:06:30.566 CST Thu Dec 10 2026
CAT-RTR-01#show version | include image|Version|uptime
Cisco IOS XE Software, Version 17.06.05
Cisco IOS Software [Bengaluru], ISR Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 17.6.5, RELEASE SOFTWARE (fc2)
CAT-RTR-01 uptime is 27 weeks, 4 days, 11 hours, 20 minutes
System image file is "bootflash:isr4300-universalk9.17.06.05.SPA.bin"
CAT-RTR-01#show rom-monitor r0
System Bootstrap, Version 16.12(2r), RELEASE SOFTWARE
Copyright (c) 1994-2019  by cisco Systems, Inc.

CAT-RTR-01#show bootvar
BOOT variable = bootflash:isr4300-universalk9.17.06.05.SPA.bin,12;
CONFIG_FILE variable does not exist
BOOTLDR variable does not exist
Configuration register is 0x2102

Standby not ready to show bootvar

CAT-RTR-01#show running-config | include flash
boot system bootflash:isr4300-universalk9.17.06.05.SPA.bin
CAT-RTR-01#dir bootflash:
Directory of bootflash:/

  577351  -rw-               20109  Mar 15 2022 10:33:11 -05:00  ios_core.p7b
  674803  -rw-                1314  Mar 15 2022 10:47:18 -05:00  trustidrootx3_ca.ca
  485833  drwx                4096  Jun  3 2023 23:38:26 -05:00  .ssh
  224240  drwx                4096  Jun  3 2023 23:14:44 -05:00  .installer
  217617  drwx                4096  Jun  3 2023 23:14:24 -05:00  onep
  587517  drwx                4096  Jun  3 2023 23:20:55 -05:00  lost+found
  317303  drwx                4096  Jun  3 2023 23:03:09 -05:00  pnp-info
  564890  drwx                4096  Jun  3 2023 23:16:32 -05:00  .prst_sync
  421825  drwx                4096  Jun  3 2023 23:17:41 -05:00  license_evlog
   67194  drwx                4096  Jun  3 2023 23:54:34 -05:00  virtual-instance
  354643  -rw-           683542072  Jun  3 2023 22:03:37 -05:00  isr4300-universalk9.17.06.05.SPA.bin
  115736  -rw-                  30  May 30 2026 22:44:40 -05:00  throughput_monitor_params
  230850  -rw-           514321920  Oct 10 2020 21:19:27 -05:00  isr4300-universalk9.16.09.06.SPA.bin
  598945  -rw-                 991  Mar 15 2022 10:29:59 -05:00  cvac.log
  103865  drwx                4096  Jun  3 2023 23:09:41 -05:00  core
  231067  drwx                4096  Jun  3 2023 23:05:27 -05:00  .rollback_timer
   61414  -rw-               15273  Feb 20 2024 11:31:10 -06:00  cat-rtr-lte-backup.cfg
  520892  -rw-                 170  May 30 2026 22:22:00 -05:00  csrlxc-cfg.log
  244027  drwx              151552  Dec 10 2026 06:13:52 -06:00  tracelogs

3249049600 bytes total (1912545280 bytes free)
CAT-RTR-01#dir bootflash:/core
Directory of bootflash:/core/

  563609  drwx                4096  Oct 10 2020 10:53:46 -05:00  modules

3249049600 bytes total (1912545280 bytes free)
CAT-RTR-01#


CAT-ACC-01#show clock
10:08:10.334 CST Thu Dec 10 2026
CAT-ACC-01#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image              Mode
------ ----- -----              ----------        ----------            ----
*    1 28    C9200L-24P-4G      17.09.04a         CAT9K_LITE_IOSXE      INSTALL

Configuration register is 0x102

CAT-ACC-01#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
--------------------------------------------------------------------------------
Type  St   Filename/Version
--------------------------------------------------------------------------------
IMG   C    17.09.04a.0.6

--------------------------------------------------------------------------------
Auto abort timer: inactive
--------------------------------------------------------------------------------

CAT-ACC-01#show running-config | include flash
boot system switch all flash:packages.conf
CAT-ACC-01#dir flash:
Directory of flash:/

  449715  -rw-            16367616  Jun  3 2023 22:15:49 -05:00  cat9k_lite-webui.17.06.05.SPA.pkg
  263457  -rw-                3414  Jun  3 2023 22:07:04 -05:00  cat9k_lite_iosxe.17.06.05.SPA.conf
  436863  -rw-           364623872  Jun  3 2023 22:15:49 -05:00  cat9k_lite-rpbase.17.06.05.SPA.pkg
  130099  -rw-             2097152  Dec  9 2026 22:29:15 -06:00  nvram_config
  183309  -rw-            34894327  Jun  3 2023 22:15:49 -05:00  cat9k_lite-rpboot.17.06.05.SPA.pkg
  251346  -rw-                  30  May 30 2026 22:54:52 -05:00  throughput_monitor_params
  639772  drwx                4096  Dec 10 2026 06:58:54 -06:00  .prst_sync
  630906  -rw-                 739  May  4 2024 22:18:02 -05:00  boothelper.log
  500818  -rw-             8828928  May  4 2024 22:13:22 -05:00  cat9k_lite-srdriver.17.09.04a.SPA.pkg
  685902  -rw-                3415  May  4 2024 22:49:05 -05:00  cat9k_lite_iosxe.17.09.04a.SPA.conf
  106225  drwx                4096  May  4 2024 22:27:25 -05:00  pnp-info
  206359  -rw-            18146304  May  4 2024 22:13:22 -05:00  cat9k_lite-webui.17.09.04a.SPA.pkg
  538328  -rw-              134458  May  4 2024 22:23:49 -05:00  memleak.tcl
  402436  drwx                4096  May  4 2024 22:46:15 -05:00  onep
  453059  drwx                4096  May  4 2024 22:28:10 -05:00  license_evlog
  709458  -rw-                3136  May  4 2024 22:36:12 -05:00  rdope_out.txt
  479428  drwx                4096  May  4 2024 22:42:40 -05:00  gs_script
  538421  -rw-                3415  May  4 2024 22:09:39 -05:00  packages.conf
  674027  drwx                4096  May  4 2024 22:06:40 -05:00  .rollback_timer
  702957  -rw-            38694496  May  4 2024 22:13:22 -05:00  cat9k_lite-rpboot.17.09.04a.SPA.pkg
   76553  -rw-               26238  Apr 21 2026 15:10:08 -05:00  yard_radio_ports.cfg
  656255  drwx                4096  May  4 2024 22:07:15 -05:00  core
  490180  -rw-           404544512  May  4 2024 22:13:22 -05:00  cat9k_lite-rpbase.17.09.04a.SPA.pkg
  671413  -rw-             7966720  Jun  3 2023 22:15:49 -05:00  cat9k_lite-srdriver.17.06.05.SPA.pkg
  122791  -rw-           489722960  May  4 2024 21:35:54 -05:00  cat9k_lite_iosxe.17.09.04a.SPA.bin
   55496  drwx                4096  May  4 2024 22:38:46 -05:00  .installer
  646770  drwx                4096  May  4 2024 22:15:42 -05:00  dc_profile_dir
  587417  drwx               36864  Dec 10 2026 06:39:51 -06:00  tracelogs
   64689  -rw-              117550  May 30 2026 22:02:54 -05:00  bootloader_evt_handle.log
  407415  -rw-             2097152  Dec  9 2026 22:16:25 -06:00  nvram_config_bkup
  669755  -rw-                4352  Nov  3 2026 18:52:41 -06:00  vlan.dat
  611326  -rw-           212860928  Nov 19 2026 16:23:34 -06:00  cat9k_lite_iosxe.17.12.06.SPA.bin

1956839424 bytes total (270221312 bytes free)
CAT-ACC-01#dir flash:/core
Directory of flash:/core/

  305503  drwx                4096  May  4 2024 22:35:41 -05:00  modules

1956839424 bytes total (270221312 bytes free)
CAT-ACC-01#
```

## flash\_capture\_SAP\_2026-12-10.txt

[Open the file](inputs/flash_capture_SAP_2026-12-10.txt) · text, 12 KB

```
=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.12.10 09:22:07 =~=~=~=~=~=~=~=~=~=~=~=

SAP-RTR-01#show clock
09:26:11.850 CST Thu Dec 10 2026
SAP-RTR-01#show version | include image|Version|uptime
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], ISR Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 17.9.4a, RELEASE SOFTWARE (fc3)
SAP-RTR-01 uptime is 24 weeks, 4 days, 10 hours, 20 minutes
System image file is "bootflash:isr4300-universalk9.17.09.04a.SPA.bin"
SAP-RTR-01#show rom-monitor r0
System Bootstrap, Version 16.12(2r), RELEASE SOFTWARE
Copyright (c) 1994-2019  by cisco Systems, Inc.

SAP-RTR-01#show bootvar
BOOT variable = bootflash:isr4300-universalk9.17.09.04a.SPA.bin,12;
CONFIG_FILE variable does not exist
BOOTLDR variable does not exist
Configuration register is 0x2102

Standby not ready to show bootvar

SAP-RTR-01#show running-config | include flash
boot system bootflash:isr4300-universalk9.17.09.04a.SPA.bin
tftp-server bootflash:sip78xx.14-2-1-0101-7.loads
tftp-server bootflash:kern78xx.14-2-1-0101-7.sbn
tftp-server bootflash:rootfs78xx.14-2-1-0101-7.sbn
tftp-server bootflash:sboot78xx.AR-03-091.sbn
SAP-RTR-01#dir bootflash:
Directory of bootflash:/

  202433  -rw-                1332  Mar 15 2022 10:00:35 -05:00  cvac.log
  161829  -rw-               20109  Mar 15 2022 10:13:05 -05:00  ios_core.p7b
  467481  -rw-                1314  Mar 15 2022 10:49:42 -05:00  trustidrootx3_ca.ca
  398143  -rw-           683542072  May 27 2023 22:04:11 -05:00  isr4300-universalk9.17.06.05.SPA.bin
  185044  -rw-              783808  Sep 19 2023 14:25:54 -05:00  sboot78xx.AR-03-091.sbn
  486666  -rw-            54420116  Sep 19 2023 14:40:25 -05:00  rootfs78xx.14-2-1-0101-7.sbn
  104087  -rw-                1398  Sep 19 2023 14:04:14 -05:00  sip78xx.14-2-1-0101-7.loads
  289364  drwx                4096  Apr 27 2024 23:08:10 -05:00  .installer
  581751  -rw-             3411907  Jan 28 2025 21:17:50 -06:00  showtech_saprtr_20250128.txt
  221716  drwx                4096  Apr 27 2024 23:48:11 -05:00  lost+found
  383684  drwx                4096  Apr 27 2024 23:50:23 -05:00  license_evlog
  370197  -rw-                 178  Jun 20 2026 23:18:18 -05:00  csrlxc-cfg.log
  446581  drwx                4096  Apr 27 2024 23:02:29 -05:00  .ssh
  111181  drwx                4096  Apr 27 2024 23:31:41 -05:00  core
  628489  -rw-             3916412  Sep 19 2023 14:54:07 -05:00  kern78xx.14-2-1-0101-7.sbn
  589365  drwx                4096  Apr 27 2024 23:10:14 -05:00  .rollback_timer
   63272  drwx                4096  Apr 27 2024 23:00:21 -05:00  onep
  151928  -rw-           706911780  Apr 27 2024 22:39:12 -05:00  isr4300-universalk9.17.09.04a.SPA.bin
  528912  drwx                4096  Apr 27 2024 23:05:31 -05:00  pnp-info
  160072  -rw-            11534400  Dec  2 2026 15:31:04 -06:00  sap_voice_1202.pcap
   20994  drwx                4096  Apr 27 2024 23:55:16 -05:00  virtual-instance
  536324  drwx                4096  Apr 27 2024 23:56:03 -05:00  .prst_sync
  717217  -rw-               20329  Feb  4 2025 20:08:52 -06:00  sap-rtr-qos-final.cfg
  596342  -rw-               20294  Jan 28 2025 20:34:26 -06:00  sap-rtr-qos-try2.cfg
  508108  -rw-                  30  Jun 20 2026 23:15:50 -05:00  throughput_monitor_params
  158337  drwx              151552  Dec 10 2026 06:54:35 -06:00  tracelogs

3249049600 bytes total (1617809408 bytes free)
SAP-RTR-01#dir bootflash:/core
Directory of bootflash:/core/

  247026  drwx                4096  Apr  5 2022 10:50:08 -05:00  modules

3249049600 bytes total (1617809408 bytes free)
SAP-RTR-01#


SAP-ACC-01#show clock
09:29:22.562 CST Thu Dec 10 2026
SAP-ACC-01#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image              Mode
------ ----- -----              ----------        ----------            ----
*    1 52    C9200L-48P-4G      17.09.04a         CAT9K_LITE_IOSXE      INSTALL
     2 52    C9200L-48P-4G      17.09.04a         CAT9K_LITE_IOSXE      INSTALL

Configuration register is 0x102

SAP-ACC-01#show install summary
[ Switch 1 2 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
--------------------------------------------------------------------------------
Type  St   Filename/Version
--------------------------------------------------------------------------------
IMG   C    17.09.04a.0.6

--------------------------------------------------------------------------------
Auto abort timer: inactive
--------------------------------------------------------------------------------

SAP-ACC-01#show running-config | include flash
boot system switch all flash:packages.conf
SAP-ACC-01#dir flash:
Directory of flash:/

  630142  -rw-            34894327  May 27 2023 23:50:03 -05:00  cat9k_lite-rpboot.17.06.05.SPA.pkg
  306617  -rw-             7966720  May 27 2023 23:50:03 -05:00  cat9k_lite-srdriver.17.06.05.SPA.pkg
  440577  -rw-           364623872  May 27 2023 23:50:03 -05:00  cat9k_lite-rpbase.17.06.05.SPA.pkg
  712125  -rw-                3414  May 27 2023 23:42:27 -05:00  cat9k_lite_iosxe.17.06.05.SPA.conf
  360560  -rw-            16367616  May 27 2023 23:50:03 -05:00  cat9k_lite-webui.17.06.05.SPA.pkg
  527722  drwx                4096  Apr 27 2024 23:14:14 -05:00  onep
  272431  -rw-                3415  Apr 27 2024 23:28:00 -05:00  cat9k_lite_iosxe.17.09.04a.SPA.conf
  348747  drwx                4096  Apr 27 2024 23:25:28 -05:00  .installer
   62683  drwx                4096  Apr 27 2024 23:42:22 -05:00  dc_profile_dir
  486043  -rw-                3136  Apr 27 2024 23:44:55 -05:00  rdope_out.txt
   72184  -rw-           404544512  Apr 27 2024 23:43:20 -05:00  cat9k_lite-rpbase.17.09.04a.SPA.pkg
   78169  -rw-                 556  Apr 27 2024 23:04:36 -05:00  boothelper.log
  303912  -rw-            18146304  Apr 27 2024 23:43:20 -05:00  cat9k_lite-webui.17.09.04a.SPA.pkg
   82893  -rw-            38694496  Apr 27 2024 23:43:20 -05:00  cat9k_lite-rpboot.17.09.04a.SPA.pkg
  427088  drwx               36864  Dec 10 2026 06:22:32 -06:00  tracelogs
  344171  -rw-                  30  Jun 20 2026 23:48:21 -05:00  throughput_monitor_params
  348596  drwx                4096  Apr 27 2024 23:14:46 -05:00  pnp-info
  202148  -rw-           489722960  Apr 27 2024 22:04:52 -05:00  cat9k_lite_iosxe.17.09.04a.SPA.bin
  424682  drwx                4096  Apr 27 2024 23:37:50 -05:00  core
  496252  -rw-                3415  Apr 27 2024 23:37:33 -05:00  packages.conf
   98271  drwx                4096  Apr 27 2024 23:15:48 -05:00  license_evlog
  141765  -rw-              134458  Apr 27 2024 23:11:55 -05:00  memleak.tcl
  363921  drwx                4096  Apr 27 2024 23:05:25 -05:00  .rollback_timer
  576197  drwx                4096  Apr 27 2024 23:44:25 -05:00  gs_script
  202376  -rw-             8828928  Apr 27 2024 23:43:20 -05:00  cat9k_lite-srdriver.17.09.04a.SPA.pkg
  505147  drwx                4096  Dec 10 2026 06:14:54 -06:00  .prst_sync
  194679  -rw-             2097152  Dec  9 2026 22:19:11 -06:00  nvram_config_bkup
  152074  -rw-              118365  Jun 20 2026 23:21:52 -05:00  bootloader_evt_handle.log
  640820  -rw-             2097152  Dec  9 2026 22:12:47 -06:00  nvram_config
  370492  -rw-                5126  Nov  3 2026 18:41:45 -06:00  vlan.dat

1956839424 bytes total (478097408 bytes free)
SAP-ACC-01#dir flash:/core
Directory of flash:/core/

   53426  drwx                4096  Apr 27 2024 23:04:18 -05:00  modules

1956839424 bytes total (478097408 bytes free)
SAP-ACC-01#dir flash-2:
Directory of flash-2:/

  571126  -rw-                3414  Jun  8 2021 11:20:31 -05:00  cat9k_lite_iosxe.16.12.04.SPA.conf
  116974  -rw-            30915524  Jun  8 2021 11:48:32 -05:00  cat9k_lite-rpboot.16.12.04.SPA.pkg
  589678  -rw-           391075088  Jun  8 2021 11:32:35 -05:00  cat9k_lite_iosxe.16.12.04.SPA.bin
  228348  -rw-           323044352  Jun  8 2021 11:48:32 -05:00  cat9k_lite-rpbase.16.12.04.SPA.pkg
  604932  -rw-             7040000  Jun  8 2021 11:48:32 -05:00  cat9k_lite-srdriver.16.12.04.SPA.pkg
  465796  -rw-                9770  Oct 18 2022 14:52:34 -05:00  spare_bench.cfg
  117630  -rw-                  30  Sep 15 2026 17:31:43 -05:00  throughput_monitor_params
  365524  drwx               36864  Dec 10 2026 06:00:46 -06:00  tracelogs
  130757  drwx                4096  Sep 15 2026 17:55:40 -05:00  .rollback_timer
  540018  drwx                4096  Sep 15 2026 17:37:12 -05:00  license_evlog
  376185  -rw-            14473216  Jun  8 2021 11:48:32 -05:00  cat9k_lite-webui.16.12.04.SPA.pkg
   39725  -rw-           404544512  Sep 15 2026 17:37:15 -05:00  cat9k_lite-rpbase.17.09.04a.SPA.pkg
  377314  -rw-             8828928  Sep 15 2026 17:37:15 -05:00  cat9k_lite-srdriver.17.09.04a.SPA.pkg
  492831  -rw-             2097152  Dec  9 2026 22:10:27 -06:00  nvram_config_bkup
  614107  -rw-                 628  Sep 15 2026 17:11:22 -05:00  boothelper.log
  320973  drwx                4096  Sep 15 2026 17:25:56 -05:00  .installer
  265785  drwx                4096  Sep 15 2026 17:36:29 -05:00  core
  434399  -rw-                3136  Sep 15 2026 17:32:33 -05:00  rdope_out.txt
  391794  -rw-                4295  Nov  3 2026 18:48:03 -06:00  stby-vlan.dat
  408256  -rw-              134458  Sep 15 2026 17:12:21 -05:00  memleak.tcl
  115669  drwx                4096  Sep 15 2026 17:27:39 -05:00  dc_profile_dir
  368475  -rw-                3415  Sep 15 2026 17:45:07 -05:00  cat9k_lite_iosxe.17.09.04a.SPA.conf
  619876  -rw-               65489  Sep 15 2026 17:58:31 -05:00  bootloader_evt_handle.log
  637267  drwx                4096  Sep 15 2026 17:49:42 -05:00  onep
  564590  -rw-                3415  Sep 15 2026 17:44:04 -05:00  packages.conf
  166013  drwx                4096  Dec 10 2026 06:40:38 -06:00  .prst_sync
  124938  -rw-            38694496  Sep 15 2026 17:37:15 -05:00  cat9k_lite-rpboot.17.09.04a.SPA.pkg
  245816  -rw-            18146304  Sep 15 2026 17:37:15 -05:00  cat9k_lite-webui.17.09.04a.SPA.pkg
  403563  drwx                4096  Sep 15 2026 17:11:53 -05:00  pnp-info
  372661  -rw-             2097152  Dec  9 2026 22:43:00 -06:00  nvram_config
  128447  drwx                4096  Sep 15 2026 17:24:03 -05:00  gs_script

1956839424 bytes total (596185088 bytes free)
SAP-ACC-01#dir flash-2:/core
Directory of flash-2:/core/

  682008  drwx                4096  Sep 15 2026 17:32:29 -05:00  modules

1956839424 bytes total (596185088 bytes free)
SAP-ACC-01#


SAP-SHP-01#show clock
09:32:56.407 CST Thu Dec 10 2026
SAP-SHP-01#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image
------ ----- -----              ----------        ----------
*    1 52    WS-C2960X-48FPD-L  15.2(7)E7         C2960X-UNIVERSALK9-M

Configuration register is 0xF

SAP-SHP-01#show boot
BOOT path-list      : flash:/c2960x-universalk9-mz.152-7.E7.bin
Config file         : flash:/config.text
Private Config file : flash:/private-config.text
Enable Break        : no
Manual Boot         : no
HELPER path-list    :
Auto upgrade        : yes
Auto upgrade path   :

SAP-SHP-01#show running-config | include flash
boot system flash:/c2960x-universalk9-mz.152-7.E7.bin
SAP-SHP-01#dir flash:
Directory of flash:/

    2  -rwx                5120  Dec  9 2026 22:59:31 -06:00  multiple-fs
    3  -rwx                3103  Dec  9 2026 22:28:05 -06:00  private-config.text
    4  -rwx               32667  Dec  9 2026 22:55:33 -06:00  config.text
    5  -rwx                2470  Nov  3 2026 18:52:01 -06:00  vlan.dat
    6  -rwx                 916  Mar  1 1993 00:51:30 -06:00  express_setup.debug
    7  drwx                 512  Jun 17 2023 23:47:56 -05:00  dc_profile_dir
    8  drwx                 512  Jun 17 2023 23:59:31 -05:00  crashinfo_ext
   10  -rwx            26653524  Jun 17 2023 22:40:46 -05:00  c2960x-universalk9-mz.152-7.E7.bin
   11  -rwx            25893348  Feb 27 2021 22:46:10 -06:00  c2960x-universalk9-mz.152-7.E3.bin
   12  -rwx               22142  Nov 12 2024 17:59:13 -06:00  sapshp-trunk-old.cfg

122185728 bytes total (68444672 bytes free)
SAP-SHP-01#dir flash:/crashinfo_ext
Directory of flash:/crashinfo_ext/

    2  -rwx              527316  Nov 18 2026 13:22:56 -06:00  crashinfo_ext_1

122185728 bytes total (68444672 bytes free)
SAP-SHP-01#
```

## flash\_capture\_TUL\_2026-12-10.txt

[Open the file](inputs/flash_capture_TUL_2026-12-10.txt) · text, 40 KB

```
=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.12.10 08:12:07 =~=~=~=~=~=~=~=~=~=~=~=

TUL-CORE-01#show clock
08:15:53.511 CST Thu Dec 10 2026
TUL-CORE-01#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image              Mode
------ ----- -----              ----------        ----------            ----
*    1 41    C9300-24S          17.09.04a         CAT9K_IOSXE           INSTALL
     2 41    C9300-24S          17.09.04a         CAT9K_IOSXE           INSTALL

Configuration register is 0x102

TUL-CORE-01#show install summary
[ Switch 1 2 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
--------------------------------------------------------------------------------
Type  St   Filename/Version
--------------------------------------------------------------------------------
IMG   C    17.09.04a.0.6

--------------------------------------------------------------------------------
Auto abort timer: inactive
--------------------------------------------------------------------------------

TUL-CORE-01#show running-config | include flash
boot system switch all flash:packages.conf
event manager directory user policy "flash:/eem"
TUL-CORE-01#dir flash:
Directory of flash:/

  138022  -rw-            97966080  Apr 22 2023 23:33:20 -05:00  cat9k-espbase.17.06.05.SPA.pkg
  258136  -rw-            21537792  Apr 22 2023 23:33:20 -05:00  cat9k-webui.17.06.05.SPA.pkg
  483288  -rw-            25863168  Apr 22 2023 23:33:20 -05:00  cat9k-srdriver.17.06.05.SPA.pkg
  267873  -rw-           214204416  Apr 22 2023 23:33:20 -05:00  cat9k-wlc.17.06.05.SPA.pkg
  411365  -rw-            12945408  Apr 22 2023 23:33:20 -05:00  cat9k-guestshell.17.06.05.SPA.pkg
  269461  -rw-            43075237  Apr 22 2023 23:33:20 -05:00  cat9k-rpboot.17.06.05.SPA.pkg
  645696  -rw-                7520  Apr 22 2023 23:23:49 -05:00  cat9k_iosxe.17.06.05.SPA.conf
  539752  -rw-            33370112  Apr 22 2023 23:33:20 -05:00  cat9k-sipbase.17.06.05.SPA.pkg
  583082  -rw-          1076356456  Apr 22 2023 22:50:27 -05:00  cat9k_iosxe.17.06.05.SPA.bin
  404205  -rw-           551115776  Apr 22 2023 23:33:20 -05:00  cat9k-rpbase.17.06.05.SPA.pkg
  217675  -rw-            29659136  Mar 16 2024 23:29:25 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
  254315  -rw-          1235296580  Mar 16 2024 22:21:58 -05:00  cat9k_iosxe.17.09.04a.SPA.bin
  536356  drwx                4096  Aug  6 2024 15:01:18 -05:00  eem
  435382  -rw-                7521  Mar 16 2024 23:23:44 -05:00  packages.conf
  427926  drwx                4096  Mar 16 2024 23:08:35 -05:00  core
   92022  -rw-            14851072  Mar 16 2024 23:29:25 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
  102466  -rw-           245833728  Mar 16 2024 23:29:25 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
  608638  -rw-           632474624  Mar 16 2024 23:29:25 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
  658153  -rw-            24742912  Mar 16 2024 23:29:25 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  564932  -rw-           112414720  Mar 16 2024 23:29:25 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
  502825  -rw-            49422139  Mar 16 2024 23:29:25 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
   34754  -rw-            23504896  Mar 16 2024 23:29:25 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
  444168  drwx                4096  Mar 16 2024 23:15:46 -05:00  .installer
  499392  -rw-                3158  Nov  3 2026 18:58:41 -06:00  vlan.dat
  187466  drwx                4096  Mar 16 2024 23:32:04 -05:00  onep
  361427  -rw-              134458  Mar 16 2024 23:53:16 -05:00  memleak.tcl
  374662  drwx                4096  Mar 16 2024 23:11:21 -05:00  license_evlog
  301671  -rw-                7521  Mar 16 2024 23:59:13 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
  162024  -rw-            39539712  Mar 16 2024 23:29:25 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
  306498  -rw-            20455424  Apr 22 2023 23:33:20 -05:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
  413470  drwx                4096  Mar 16 2024 23:41:02 -05:00  .rollback_timer
  461595  drwx                4096  Mar 16 2024 23:13:45 -05:00  pnp-info
  639682  -rw-                3136  Mar 16 2024 23:51:26 -05:00  rdope_out.txt
  699476  -rw-                 828  Mar 16 2024 23:28:46 -05:00  boothelper.log
  390252  drwx                4096  Mar 16 2024 23:06:33 -05:00  dc_profile_dir
  575271  drwx                4096  Mar 16 2024 23:17:13 -05:00  gs_script
   16530  drwx               36864  Dec 10 2026 06:43:22 -06:00  tracelogs
  578444  -rw-            34478080  Apr 22 2023 23:33:20 -05:00  cat9k-sipspa.17.06.05.SPA.pkg
  196860  -rw-            38303744  Mar 16 2024 23:29:25 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
  711552  -rw-               41757  May 13 2025 19:09:55 -05:00  core-pre-ospf-cleanup.cfg
  161531  -rw-             2097152  Dec  9 2026 22:39:56 -06:00  nvram_config_bkup
   68948  -rw-               43580  Feb 24 2026 20:13:51 -06:00  TUL-CORE-01_before_vlan60.cfg
  586625  -rw-                  30  Nov 21 2026 02:45:15 -06:00  throughput_monitor_params
  349831  -rw-             2097152  Dec  9 2026 22:36:51 -06:00  nvram_config
   32649  -rw-               33171  Nov 21 2026 02:27:24 -06:00  bootloader_evt_handle.log
  443581  drwx                4096  Dec 10 2026 06:31:30 -06:00  .prst_sync
  679116  -rw-            18878780  Feb 25 2026 09:08:27 -06:00  vlan60_uplink.pcap

11353194496 bytes total (6333800448 bytes free)
TUL-CORE-01#dir flash:/eem
Directory of flash:/eem/

   23130  -rw-                2846  Aug  6 2024 15:11:09 -05:00  trunk-flap.tcl

11353194496 bytes total (6333800448 bytes free)
TUL-CORE-01#dir flash:/core
Directory of flash:/core/

  554708  drwx                4096  Mar 16 2024 23:34:57 -05:00  modules

11353194496 bytes total (6333800448 bytes free)
TUL-CORE-01#dir flash-2:
Directory of flash-2:/

  663094  -rw-            21537792  Apr 22 2023 23:43:27 -05:00  cat9k-webui.17.06.05.SPA.pkg
  361049  -rw-            12945408  Apr 22 2023 23:43:27 -05:00  cat9k-guestshell.17.06.05.SPA.pkg
  503155  -rw-           551115776  Apr 22 2023 23:43:27 -05:00  cat9k-rpbase.17.06.05.SPA.pkg
  538544  -rw-            43075237  Apr 22 2023 23:43:27 -05:00  cat9k-rpboot.17.06.05.SPA.pkg
  709384  -rw-            34478080  Apr 22 2023 23:43:27 -05:00  cat9k-sipspa.17.06.05.SPA.pkg
  653788  -rw-            33370112  Apr 22 2023 23:43:27 -05:00  cat9k-sipbase.17.06.05.SPA.pkg
  530929  -rw-            97966080  Apr 22 2023 23:43:27 -05:00  cat9k-espbase.17.06.05.SPA.pkg
  312510  -rw-            20455424  Apr 22 2023 23:43:27 -05:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
  537638  -rw-            25863168  Apr 22 2023 23:43:27 -05:00  cat9k-srdriver.17.06.05.SPA.pkg
  532450  drwx                4096  Mar 16 2024 23:47:10 -05:00  .installer
  668515  drwx                4096  Mar 16 2024 23:29:51 -05:00  onep
  554970  drwx                4096  Mar 16 2024 23:45:07 -05:00  license_evlog
  123005  -rw-            49422139  Mar 16 2024 23:49:39 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
  571871  -rw-                3136  Mar 16 2024 23:12:15 -05:00  rdope_out.txt
  707156  drwx                4096  Mar 16 2024 23:54:18 -05:00  dc_profile_dir
  135021  -rw-           214204416  Apr 22 2023 23:43:27 -05:00  cat9k-wlc.17.06.05.SPA.pkg
  170450  -rw-            14851072  Mar 16 2024 23:49:39 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
   87522  -rw-                4047  Nov  3 2026 18:25:04 -06:00  stby-vlan.dat
   36697  -rw-                7520  Apr 22 2023 23:17:45 -05:00  cat9k_iosxe.17.06.05.SPA.conf
  696846  -rw-           245833728  Mar 16 2024 23:49:39 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
  609697  -rw-            24742912  Mar 16 2024 23:49:39 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  247878  -rw-              134458  Mar 16 2024 23:06:47 -05:00  memleak.tcl
  415956  -rw-           632474624  Mar 16 2024 23:49:39 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
  261438  drwx                4096  Mar 16 2024 23:16:25 -05:00  gs_script
  451344  drwx                4096  Dec 10 2026 06:58:10 -06:00  .prst_sync
  441784  -rw-            38303744  Mar 16 2024 23:49:39 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
  671304  drwx                4096  Mar 16 2024 23:48:57 -05:00  pnp-info
  355494  drwx                4096  Mar 16 2024 23:53:54 -05:00  .rollback_timer
  449280  -rw-                7521  Mar 16 2024 23:32:02 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
  212331  -rw-            23504896  Mar 16 2024 23:49:39 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
  210748  -rw-           112414720  Mar 16 2024 23:49:39 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
  160041  -rw-            39539712  Mar 16 2024 23:49:39 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
  619882  -rw-                 606  Mar 16 2024 23:51:13 -05:00  boothelper.log
  366713  drwx                4096  Mar 16 2024 23:02:02 -05:00  core
  608762  -rw-                7521  Mar 16 2024 23:11:26 -05:00  packages.conf
   39147  -rw-            29659136  Mar 16 2024 23:49:39 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
  319230  -rw-             2097152  Dec  9 2026 22:34:34 -06:00  nvram_config
  189239  -rw-             2097152  Dec  9 2026 22:24:24 -06:00  nvram_config_bkup
  624053  -rw-                  30  Nov 21 2026 02:03:50 -06:00  throughput_monitor_params
  593853  drwx               36864  Dec 10 2026 06:55:45 -06:00  tracelogs
  333260  -rw-               51746  Nov 21 2026 02:00:05 -06:00  bootloader_evt_handle.log

11353194496 bytes total (8710328320 bytes free)
TUL-CORE-01#dir flash-2:/core
Directory of flash-2:/core/

  576520  drwx                4096  Mar 16 2024 23:59:18 -05:00  modules

11353194496 bytes total (8710328320 bytes free)
TUL-CORE-01#


TUL-ACC-01#show clock
08:18:56.499 CST Thu Dec 10 2026
TUL-ACC-01#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image              Mode
------ ----- -----              ----------        ----------            ----
     1 65    C9300-48P          17.09.04a         CAT9K_IOSXE           INSTALL
*    2 65    C9300-48P          17.09.04a         CAT9K_IOSXE           INSTALL
     3 65    C9300-48P          17.09.04a         CAT9K_IOSXE           INSTALL

Configuration register is 0x102

TUL-ACC-01#show install summary
[ Switch 1 2 3 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
--------------------------------------------------------------------------------
Type  St   Filename/Version
--------------------------------------------------------------------------------
IMG   C    17.09.04a.0.6

--------------------------------------------------------------------------------
Auto abort timer: inactive
--------------------------------------------------------------------------------

TUL-ACC-01#show running-config | include flash
boot system switch all flash:packages.conf
ip dhcp snooping database flash:dhcpsnoop.db
TUL-ACC-01#dir flash:
Directory of flash:/

  107903  -rw-                7520  Apr 22 2023 23:41:01 -05:00  cat9k_iosxe.17.06.05.SPA.conf
   63072  -rw-            43075237  Apr 22 2023 23:12:06 -05:00  cat9k-rpboot.17.06.05.SPA.pkg
  719538  -rw-            12945408  Apr 22 2023 23:12:06 -05:00  cat9k-guestshell.17.06.05.SPA.pkg
  493635  -rw-           214204416  Apr 22 2023 23:12:06 -05:00  cat9k-wlc.17.06.05.SPA.pkg
  368272  -rw-            33370112  Apr 22 2023 23:12:06 -05:00  cat9k-sipbase.17.06.05.SPA.pkg
  326319  -rw-            25863168  Apr 22 2023 23:12:06 -05:00  cat9k-srdriver.17.06.05.SPA.pkg
  232520  -rw-            34478080  Apr 22 2023 23:12:06 -05:00  cat9k-sipspa.17.06.05.SPA.pkg
  677454  -rw-            97966080  Apr 22 2023 23:12:06 -05:00  cat9k-espbase.17.06.05.SPA.pkg
  649516  drwx                4096  Mar 16 2024 23:09:54 -05:00  core
   61152  -rw-            14851072  Mar 16 2024 23:33:34 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
  457184  -rw-                7521  Mar 16 2024 23:09:24 -05:00  packages.conf
  147609  -rw-           551115776  Apr 22 2023 23:12:06 -05:00  cat9k-rpbase.17.06.05.SPA.pkg
  229780  drwx                4096  Dec 10 2026 06:59:40 -06:00  .prst_sync
  601647  -rw-                3136  Mar 16 2024 23:55:17 -05:00  rdope_out.txt
  215503  -rw-               49542  Nov 21 2026 02:20:24 -06:00  bootloader_evt_handle.log
  135416  drwx                4096  Mar 16 2024 23:40:02 -05:00  onep
  124129  -rw-            21537792  Apr 22 2023 23:12:06 -05:00  cat9k-webui.17.06.05.SPA.pkg
  675492  -rw-           245833728  Mar 16 2024 23:33:34 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
  544625  -rw-            23504896  Mar 16 2024 23:33:34 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
  489302  -rw-                7521  Mar 16 2024 23:47:33 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
  305315  -rw-            29659136  Mar 16 2024 23:33:34 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
  584609  -rw-              134458  Mar 16 2024 23:50:10 -05:00  memleak.tcl
  699207  drwx                4096  Mar 16 2024 23:52:08 -05:00  dc_profile_dir
  454771  -rw-           632474624  Mar 16 2024 23:33:34 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
  144865  -rw-            39539712  Mar 16 2024 23:33:34 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
  370675  -rw-           112414720  Mar 16 2024 23:33:34 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
  666384  drwx                4096  Mar 16 2024 23:42:20 -05:00  .installer
  592675  drwx                4096  Mar 16 2024 23:08:03 -05:00  pnp-info
  164427  -rw-            49422139  Mar 16 2024 23:33:34 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
  181488  -rw-             2097152  Dec  9 2026 22:06:47 -06:00  nvram_config_bkup
  249327  drwx                4096  Mar 16 2024 23:31:47 -05:00  .rollback_timer
  415620  -rw-            20455424  Apr 22 2023 23:12:06 -05:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
  588828  drwx                4096  Mar 16 2024 23:25:42 -05:00  gs_script
  650977  drwx                4096  Mar 16 2024 23:37:55 -05:00  license_evlog
  567472  -rw-            24742912  Mar 16 2024 23:33:34 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  402263  -rw-            38303744  Mar 16 2024 23:33:34 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
  242972  -rw-                 555  Mar 16 2024 23:42:03 -05:00  boothelper.log
   64614  drwx               36864  Dec 10 2026 06:18:29 -06:00  tracelogs
  480733  -rw-             2097152  Dec  9 2026 22:34:18 -06:00  nvram_config
  713606  -rw-            48113627  Jul 22 2026 09:04:38 -05:00  system-report_2_20260722-093318-CDT.tar.gz
  235060  -rw-                8931  Dec 10 2026 08:07:51 -06:00  dhcpsnoop.db
  218663  -rw-                  30  Nov 21 2026 02:16:22 -06:00  throughput_monitor_params
  100142  -rw-                4191  Nov  3 2026 18:31:25 -06:00  vlan.dat

11353194496 bytes total (8620269568 bytes free)
TUL-ACC-01#dir flash:/core
Directory of flash:/core/

  614102  drwx                4096  Mar 16 2024 23:41:10 -05:00  modules

11353194496 bytes total (8620269568 bytes free)
TUL-ACC-01#dir flash-1:
Directory of flash-1:/

  515028  -rw-           886457424  Nov 13 2021 21:25:56 -06:00  cat9k_iosxe.16.12.05b.SPA.bin
  108779  -rw-            33370112  Apr 22 2023 23:04:14 -05:00  cat9k-sipbase.17.06.05.SPA.pkg
  307952  -rw-            21537792  Apr 22 2023 23:04:14 -05:00  cat9k-webui.17.06.05.SPA.pkg
  504527  -rw-            97966080  Apr 22 2023 23:04:14 -05:00  cat9k-espbase.17.06.05.SPA.pkg
  480511  -rw-                7520  Apr 22 2023 23:15:01 -05:00  cat9k_iosxe.17.06.05.SPA.conf
  472336  -rw-           551115776  Apr 22 2023 23:04:14 -05:00  cat9k-rpbase.17.06.05.SPA.pkg
  330042  -rw-            12945408  Apr 22 2023 23:04:14 -05:00  cat9k-guestshell.17.06.05.SPA.pkg
   19143  -rw-            43075237  Apr 22 2023 23:04:14 -05:00  cat9k-rpboot.17.06.05.SPA.pkg
  629634  -rw-           214204416  Apr 22 2023 23:04:14 -05:00  cat9k-wlc.17.06.05.SPA.pkg
   15778  -rw-            25863168  Apr 22 2023 23:04:14 -05:00  cat9k-srdriver.17.06.05.SPA.pkg
  603791  -rw-                7521  Mar 16 2024 23:48:37 -05:00  packages.conf
  631637  drwx                4096  Mar 16 2024 23:14:30 -05:00  license_evlog
  665012  -rw-           112414720  Mar 16 2024 23:14:56 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
  593481  -rw-           632474624  Mar 16 2024 23:14:56 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
  376001  -rw-                3136  Mar 16 2024 23:39:47 -05:00  rdope_out.txt
  583965  -rw-           245833728  Mar 16 2024 23:14:56 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
  199001  drwx                4096  Mar 16 2024 23:52:00 -05:00  .rollback_timer
  391498  -rw-                7521  Mar 16 2024 23:08:49 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
  551501  drwx                4096  Mar 16 2024 23:45:17 -05:00  .installer
   75389  -rw-            14851072  Mar 16 2024 23:14:56 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
  641650  drwx                4096  Mar 16 2024 23:48:31 -05:00  gs_script
  194698  drwx                4096  Mar 16 2024 23:58:15 -05:00  onep
  485168  drwx                4096  Mar 16 2024 23:53:37 -05:00  core
  482835  drwx                4096  Mar 16 2024 23:28:02 -05:00  pnp-info
   35180  -rw-            24742912  Mar 16 2024 23:14:56 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  101501  -rw-            23504896  Mar 16 2024 23:14:56 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
  258566  -rw-             2097152  Dec  9 2026 22:12:18 -06:00  nvram_config_bkup
  491041  -rw-                  30  Nov 21 2026 02:49:39 -06:00  throughput_monitor_params
  227397  -rw-            34478080  Apr 22 2023 23:04:14 -05:00  cat9k-sipspa.17.06.05.SPA.pkg
  229646  -rw-                 567  Mar 16 2024 23:51:22 -05:00  boothelper.log
  255624  -rw-            38303744  Mar 16 2024 23:14:56 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
  505852  -rw-            39539712  Mar 16 2024 23:14:56 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
  212940  drwx                4096  Mar 16 2024 23:56:47 -05:00  dc_profile_dir
  405117  -rw-            20455424  Apr 22 2023 23:04:14 -05:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
  386592  -rw-          1235296580  Mar 16 2024 22:48:56 -05:00  cat9k_iosxe.17.09.04a.SPA.bin
  230236  -rw-            29659136  Mar 16 2024 23:14:56 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
  570083  -rw-             2097152  Dec  9 2026 22:58:48 -06:00  nvram_config
  322777  -rw-            49422139  Mar 16 2024 23:14:56 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
  219226  -rw-              134458  Mar 16 2024 23:27:58 -05:00  memleak.tcl
  247297  -rw-               59805  Sep  9 2025 16:28:01 -05:00  acc01_dot1x_test.cfg
  157904  -rw-             9240118  Jul 22 2026 10:19:27 -05:00  showtech_acc01_20260722.txt
  400529  -rw-               31382  Nov 21 2026 02:27:23 -06:00  bootloader_evt_handle.log
  540463  drwx                4096  Dec 10 2026 06:30:47 -06:00  .prst_sync
  674621  -rw-                5194  Nov  3 2026 18:42:25 -06:00  stby-vlan.dat
  692571  drwx               36864  Dec 10 2026 06:50:22 -06:00  tracelogs
  684067  -rw-                6120  May 11 2026 08:37:00 -05:00  dhcpsnoop.old

11353194496 bytes total (6622474240 bytes free)
TUL-ACC-01#dir flash-1:/core
Directory of flash-1:/core/

  712681  drwx                4096  Mar 16 2024 23:57:49 -05:00  modules

11353194496 bytes total (6622474240 bytes free)
TUL-ACC-01#dir flash-3:
Directory of flash-3:/

  444622  -rw-            12945408  Apr 22 2023 23:30:17 -05:00  cat9k-guestshell.17.06.05.SPA.pkg
   46808  -rw-            21537792  Apr 22 2023 23:30:17 -05:00  cat9k-webui.17.06.05.SPA.pkg
  319037  -rw-           214204416  Apr 22 2023 23:30:17 -05:00  cat9k-wlc.17.06.05.SPA.pkg
  529214  -rw-           551115776  Apr 22 2023 23:30:17 -05:00  cat9k-rpbase.17.06.05.SPA.pkg
  115962  -rw-            97966080  Apr 22 2023 23:30:17 -05:00  cat9k-espbase.17.06.05.SPA.pkg
  448860  -rw-            34478080  Apr 22 2023 23:30:17 -05:00  cat9k-sipspa.17.06.05.SPA.pkg
  391060  drwx                4096  Mar 16 2024 23:35:30 -05:00  dc_profile_dir
  273494  drwx                4096  Mar 16 2024 23:10:28 -05:00  .rollback_timer
   96340  -rw-                7521  Mar 16 2024 23:41:18 -05:00  packages.conf
  603290  -rw-            33370112  Apr 22 2023 23:30:17 -05:00  cat9k-sipbase.17.06.05.SPA.pkg
  105483  -rw-            43075237  Apr 22 2023 23:30:17 -05:00  cat9k-rpboot.17.06.05.SPA.pkg
  125846  -rw-                7521  Mar 16 2024 23:19:59 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
  355019  -rw-             2097152  Dec  9 2026 22:20:11 -06:00  nvram_config
  645663  -rw-            14851072  Mar 16 2024 23:31:34 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
  281475  -rw-            49422139  Mar 16 2024 23:31:34 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
  113753  drwx                4096  Mar 16 2024 23:49:50 -05:00  license_evlog
  502057  drwx                4096  Mar 16 2024 23:03:29 -05:00  onep
  657244  -rw-              134458  Mar 16 2024 23:23:46 -05:00  memleak.tcl
  485976  drwx                4096  Mar 16 2024 23:27:07 -05:00  .installer
  212189  -rw-            25863168  Apr 22 2023 23:30:17 -05:00  cat9k-srdriver.17.06.05.SPA.pkg
  168623  -rw-           245833728  Mar 16 2024 23:31:34 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
   56385  -rw-                 652  Mar 16 2024 23:05:39 -05:00  boothelper.log
  544993  -rw-                3136  Mar 16 2024 23:53:36 -05:00  rdope_out.txt
  556199  -rw-            23504896  Mar 16 2024 23:31:34 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
  358544  -rw-                7520  Apr 22 2023 23:59:41 -05:00  cat9k_iosxe.17.06.05.SPA.conf
  201047  drwx               36864  Dec 10 2026 06:09:16 -06:00  tracelogs
  506014  -rw-            20455424  Apr 22 2023 23:30:17 -05:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
  229979  -rw-           112414720  Mar 16 2024 23:31:34 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
  643012  -rw-            24742912  Mar 16 2024 23:31:34 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  653977  -rw-           632474624  Mar 16 2024 23:31:34 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
   27914  drwx                4096  Mar 16 2024 23:51:18 -05:00  gs_script
  299277  drwx                4096  Mar 16 2024 23:29:34 -05:00  core
  353169  drwx                4096  Mar 16 2024 23:29:46 -05:00  pnp-info
  519585  -rw-            29659136  Mar 16 2024 23:31:34 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
  195011  -rw-            39539712  Mar 16 2024 23:31:34 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
  493828  -rw-            38303744  Mar 16 2024 23:31:34 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
  340334  -rw-                4612  Nov  3 2026 18:00:26 -06:00  stby-vlan.dat
  655042  -rw-             2097152  Dec  9 2026 22:39:57 -06:00  nvram_config_bkup
  188077  -rw-                  30  Nov 21 2026 02:10:29 -06:00  throughput_monitor_params
  392067  drwx                4096  Dec 10 2026 06:08:52 -06:00  .prst_sync
  563239  -rw-               64570  Nov 21 2026 02:06:43 -06:00  bootloader_evt_handle.log

11353194496 bytes total (8705527808 bytes free)
TUL-ACC-01#dir flash-3:/core
Directory of flash-3:/core/

  303320  drwx                4096  Mar 16 2024 23:48:10 -05:00  modules

11353194496 bytes total (8705527808 bytes free)
TUL-ACC-01#


TUL-ACC-02#show clock
08:22:38.768 CST Thu Dec 10 2026
TUL-ACC-02#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image              Mode
------ ----- -----              ----------        ----------            ----
*    1 52    C9200L-48P-4G      17.09.04a         CAT9K_LITE_IOSXE      INSTALL

Configuration register is 0x102

TUL-ACC-02#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
--------------------------------------------------------------------------------
Type  St   Filename/Version
--------------------------------------------------------------------------------
IMG   C    17.09.04a.0.6

--------------------------------------------------------------------------------
Auto abort timer: inactive
--------------------------------------------------------------------------------

TUL-ACC-02#show running-config | include flash
boot system switch all flash:packages.conf
ip dhcp snooping database flash:dhcpsnoop.db
TUL-ACC-02#dir flash:
Directory of flash:/

  115788  -rw-           364623872  May  6 2023 22:07:24 -05:00  cat9k_lite-rpbase.17.06.05.SPA.pkg
  490300  -rw-                3414  May  6 2023 22:13:56 -05:00  cat9k_lite_iosxe.17.06.05.SPA.conf
  421582  -rw-            16367616  May  6 2023 22:07:24 -05:00  cat9k_lite-webui.17.06.05.SPA.pkg
  641879  -rw-            34894327  May  6 2023 22:07:24 -05:00  cat9k_lite-rpboot.17.06.05.SPA.pkg
  178222  drwx                4096  Apr  6 2024 22:34:26 -05:00  onep
   62720  -rw-           489722960  Apr  6 2024 21:23:56 -05:00  cat9k_lite_iosxe.17.09.04a.SPA.bin
  183845  drwx                4096  Apr  6 2024 22:30:33 -05:00  core
  440864  drwx                4096  Apr  6 2024 22:24:49 -05:00  dc_profile_dir
  505871  -rw-                3415  Apr  6 2024 22:27:14 -05:00  packages.conf
  283357  -rw-             7966720  May  6 2023 22:07:24 -05:00  cat9k_lite-srdriver.17.06.05.SPA.pkg
  382559  drwx                4096  Apr  6 2024 22:07:49 -05:00  license_evlog
  310561  drwx                4096  Apr  6 2024 22:47:25 -05:00  pnp-info
  708648  -rw-            38694496  Apr  6 2024 22:38:59 -05:00  cat9k_lite-rpboot.17.09.04a.SPA.pkg
   95821  drwx                4096  Apr  6 2024 22:13:55 -05:00  .installer
  524265  -rw-                3136  Apr  6 2024 22:25:19 -05:00  rdope_out.txt
  433182  -rw-            18146304  Apr  6 2024 22:38:59 -05:00  cat9k_lite-webui.17.09.04a.SPA.pkg
  665131  -rw-                 714  Apr  6 2024 22:38:18 -05:00  boothelper.log
  266335  -rw-                2288  Nov  3 2026 18:44:03 -06:00  vlan.dat
  600955  -rw-               31804  Jun 16 2026 17:09:09 -05:00  plotter_vlan.cfg
  347649  -rw-              134458  Apr  6 2024 22:05:06 -05:00  memleak.tcl
  574211  -rw-              125322  Nov 21 2026 02:53:50 -06:00  bootloader_evt_handle.log
  353938  drwx                4096  Apr  6 2024 22:07:03 -05:00  gs_script
  229713  -rw-           404544512  Apr  6 2024 22:38:59 -05:00  cat9k_lite-rpbase.17.09.04a.SPA.pkg
  705828  -rw-             8828928  Apr  6 2024 22:38:59 -05:00  cat9k_lite-srdriver.17.09.04a.SPA.pkg
  410515  -rw-                3415  Apr  6 2024 22:42:10 -05:00  cat9k_lite_iosxe.17.09.04a.SPA.conf
  364165  drwx                4096  Apr  6 2024 22:42:09 -05:00  .rollback_timer
  536135  -rw-             2097152  Dec  9 2026 22:35:57 -06:00  nvram_config_bkup
  457011  drwx                4096  Dec 10 2026 06:48:12 -06:00  .prst_sync
  394026  drwx               36864  Dec 10 2026 06:35:20 -06:00  tracelogs
   87622  -rw-                  30  Nov 21 2026 02:27:17 -06:00  throughput_monitor_params
  558004  -rw-                4127  Dec 10 2026 08:55:11 -06:00  dhcpsnoop.db
  606618  -rw-             2097152  Dec  9 2026 22:00:17 -06:00  nvram_config

1956839424 bytes total (483139584 bytes free)
TUL-ACC-02#dir flash:/core
Directory of flash:/core/

  153207  drwx                4096  Apr  6 2024 22:06:12 -05:00  modules

1956839424 bytes total (483139584 bytes free)
TUL-ACC-02#


TUL-ACC-03#show clock
08:25:30.447 CST Thu Dec 10 2026
TUL-ACC-03#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image              Mode
------ ----- -----              ----------        ----------            ----
*    1 52    C9200L-48P-4G      17.09.05          CAT9K_LITE_IOSXE      INSTALL

Configuration register is 0x102

TUL-ACC-03#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
--------------------------------------------------------------------------------
Type  St   Filename/Version
--------------------------------------------------------------------------------
IMG   C    17.09.05.0.11

--------------------------------------------------------------------------------
Auto abort timer: inactive
--------------------------------------------------------------------------------

TUL-ACC-03#show running-config | include flash
boot system switch all flash:packages.conf
TUL-ACC-03#dir flash:
Directory of flash:/

  133018  -rw-             1184302  Aug 20 2024 11:48:12 -05:00  poe_debug_aug.txt
  370230  drwx                4096  Aug 24 2024 22:17:31 -05:00  core
  350342  drwx                4096  Dec 10 2026 06:43:01 -06:00  .prst_sync
  637950  -rw-                 707  Aug 24 2024 22:18:25 -05:00  boothelper.log
  639161  drwx                4096  Aug 24 2024 22:12:53 -05:00  license_evlog
  130605  drwx                4096  Aug 24 2024 22:21:54 -05:00  dc_profile_dir
  459723  -rw-                4611  Nov  3 2026 18:43:47 -06:00  vlan.dat
  175900  -rw-            18177024  Aug 24 2024 22:33:45 -05:00  cat9k_lite-webui.17.09.05.SPA.pkg
  638446  drwx                4096  Aug 24 2024 22:41:26 -05:00  .installer
  644334  drwx                4096  Aug 24 2024 22:44:18 -05:00  onep
  244510  -rw-              134458  Aug 24 2024 22:45:17 -05:00  memleak.tcl
  348925  -rw-            38804015  Aug 24 2024 22:33:45 -05:00  cat9k_lite-rpboot.17.09.05.SPA.pkg
  492318  -rw-            26215271  Dec  3 2026 14:25:55 -06:00  guardshack_cam.pcap
   54906  -rw-                3414  Aug 24 2024 22:42:57 -05:00  packages.conf
   64649  drwx                4096  Aug 24 2024 22:23:07 -05:00  gs_script
  604981  -rw-             8844288  Aug 24 2024 22:33:45 -05:00  cat9k_lite-srdriver.17.09.05.SPA.pkg
  136343  -rw-           441408236  May  6 2023 21:32:53 -05:00  cat9k_lite_iosxe.17.06.05.SPA.bin
  624644  -rw-                3136  Aug 24 2024 22:52:13 -05:00  rdope_out.txt
  267212  drwx                4096  Aug 24 2024 22:09:48 -05:00  .rollback_timer
  426950  -rw-           405456896  Aug 24 2024 22:33:45 -05:00  cat9k_lite-rpbase.17.09.05.SPA.pkg
   77169  drwx                4096  Aug 24 2024 22:19:22 -05:00  pnp-info
  421327  -rw-           490843052  Aug 24 2024 21:24:01 -05:00  cat9k_lite_iosxe.17.09.05.SPA.bin
  515864  -rw-             2097152  Dec  9 2026 22:34:11 -06:00  nvram_config_bkup
   29380  -rw-                3414  Aug 24 2024 22:46:00 -05:00  cat9k_lite_iosxe.17.09.05.SPA.conf
  466675  -rw-                  30  Nov 21 2026 02:36:46 -06:00  throughput_monitor_params
  452662  -rw-             2097152  Dec  9 2026 22:39:05 -06:00  nvram_config
   24113  -rw-               81005  Nov 21 2026 02:44:43 -06:00  bootloader_evt_handle.log
  295088  drwx               36864  Dec 10 2026 06:44:08 -06:00  tracelogs

1956839424 bytes total (434143232 bytes free)
TUL-ACC-03#dir flash:/core
Directory of flash:/core/

  446638  drwx                4096  Aug 24 2024 22:37:00 -05:00  modules

1956839424 bytes total (434143232 bytes free)
TUL-ACC-03#


TUL-SHP-01#show clock
08:29:42.783 CST Thu Dec 10 2026
TUL-SHP-01#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image
------ ----- -----              ----------        ----------
*    1 52    WS-C2960X-48FPD-L  15.2(7)E7         C2960X-UNIVERSALK9-M
     2 52    WS-C2960X-48FPD-L  15.2(7)E7         C2960X-UNIVERSALK9-M

Configuration register is 0xF

TUL-SHP-01#show boot
BOOT path-list      : flash:/c2960x-universalk9-mz.152-7.E7.bin
Config file         : flash:/config.text
Private Config file : flash:/private-config.text
Enable Break        : no
Manual Boot         : no
HELPER path-list    :
Auto upgrade        : yes
Auto upgrade path   :
-------------------
Switch 2
-------------------
BOOT path-list      : flash:/c2960x-universalk9-mz.152-7.E7.bin
Config file         : flash:/config.text
Private Config file : flash:/private-config.text
Enable Break        : no
Manual Boot         : no
HELPER path-list    :
Auto upgrade        : yes

TUL-SHP-01#show running-config | include flash
boot system flash:/c2960x-universalk9-mz.152-7.E7.bin
TUL-SHP-01#dir flash1:
Directory of flash1:/

    2  -rwx                5120  Dec  9 2026 22:37:46 -06:00  multiple-fs
    3  -rwx                3003  Dec  9 2026 22:41:25 -06:00  private-config.text
    4  -rwx               19110  Dec  9 2026 22:01:21 -06:00  config.text
    6  -rwx                3222  Nov  3 2026 18:46:13 -06:00  vlan.dat
    7  -rwx                 916  Mar  1 1993 00:22:33 -06:00  express_setup.debug
    8  drwx                 512  Jun 10 2023 23:01:57 -05:00  dc_profile_dir
    9  drwx                 512  Jun 10 2023 23:32:02 -05:00  crashinfo_ext
   11  -rwx            26653524  Jun 10 2023 22:37:05 -05:00  c2960x-universalk9-mz.152-7.E7.bin
   12  -rwx            25893348  Feb 20 2021 22:17:38 -06:00  c2960x-universalk9-mz.152-7.E3.bin
   15  -rwx               23275  Oct  7 2025 18:51:02 -05:00  shp01_weldcell_ports.cfg

122185728 bytes total (68772352 bytes free)
TUL-SHP-01#dir flash1:/crashinfo_ext
Directory of flash1:/crashinfo_ext/

No files in directory

122185728 bytes total (68772352 bytes free)
TUL-SHP-01#dir flash2:
Directory of flash2:/

    2  -rwx                5120  Dec  9 2026 22:34:35 -06:00  multiple-fs
    3  -rwx                3353  Dec  9 2026 22:52:01 -06:00  private-config.text
    4  -rwx               33553  Dec  9 2026 22:32:19 -06:00  config.text
    5  -rwx                3371  Nov  3 2026 18:05:03 -06:00  vlan.dat
    6  -rwx                 916  Mar  1 1993 00:03:56 -06:00  express_setup.debug
    8  drwx                 512  Jun 10 2023 23:11:22 -05:00  dc_profile_dir
   11  drwx                 512  Jun 10 2023 23:06:34 -05:00  crashinfo_ext
   12  -rwx            26653524  Jun 10 2023 22:01:51 -05:00  c2960x-universalk9-mz.152-7.E7.bin
   15  -rwx            25893348  Feb 20 2021 22:10:59 -06:00  c2960x-universalk9-mz.152-7.E3.bin
   16  -rwx            23586024  Sep 14 2019 21:59:00 -05:00  c2960x-universalk9-mz.152-4.E8.bin
   17  -rwx            21438720  Aug 11 2018 21:20:49 -05:00  c2960x-universalk9-mz.152-2.E9.bin

122185728 bytes total (22888960 bytes free)
TUL-SHP-01#dir flash2:/crashinfo_ext
Directory of flash2:/crashinfo_ext/

    2  -rwx              512844  Mar 19 2025 04:09:18 -05:00  crashinfo_ext_3
    4  -rwx              498127  Mar 19 2025 05:01:45 -05:00  crashinfo_ext_4

122185728 bytes total (22888960 bytes free)
TUL-SHP-01#


TUL-SHP-02#show clock
08:33:45.752 CST Thu Dec 10 2026
TUL-SHP-02#show version | begin Switch Ports
Switch Ports Model              SW Version        SW Image
------ ----- -----              ----------        ----------
*    1 28    WS-C2960X-24PS-L   15.2(7)E7         C2960X-UNIVERSALK9-M

Configuration register is 0xF

TUL-SHP-02#show boot
BOOT path-list      : flash:/c2960x-universalk9-mz.152-7.E7/c2960x-universalk9-mz.152-7.E7.bin
Config file         : flash:/config.text
Private Config file : flash:/private-config.text
Enable Break        : no
Manual Boot         : no
HELPER path-list    :
Auto upgrade        : yes
Auto upgrade path   :

TUL-SHP-02#show running-config | include flash
boot system flash:/c2960x-universalk9-mz.152-7.E7/c2960x-universalk9-mz.152-7.E7.bin
TUL-SHP-02#dir flash:
Directory of flash:/

    2  -rwx                5120  Dec  9 2026 22:10:36 -06:00  multiple-fs
    3  -rwx                3326  Dec  9 2026 22:56:54 -06:00  private-config.text
    6  -rwx               32089  Dec  9 2026 22:38:23 -06:00  config.text
    7  -rwx                3888  Nov  3 2026 18:22:43 -06:00  vlan.dat
    8  -rwx                 916  Mar  1 1993 00:14:05 -06:00  express_setup.debug
   11  drwx                 512  Jun 10 2023 23:31:33 -05:00  dc_profile_dir
   12  drwx                 512  Jun 10 2023 23:07:21 -05:00  crashinfo_ext
   13  drwx                 512  Jun 10 2023 23:26:53 -05:00  c2960x-universalk9-mz.152-7.E7
   16  drwx                 512  Sep 14 2019 22:54:20 -05:00  c2960x-universalk9-mz.152-4.E8
   17  -rwx             6291676  Dec 11 2025 13:18:48 -06:00  hydro_test_span.pcap

122185728 bytes total (64590336 bytes free)
TUL-SHP-02#dir flash:/c2960x-universalk9-mz.152-7.E7
Directory of flash:/c2960x-universalk9-mz.152-7.E7/

    2  -rwx            26653524  Jun 10 2023 23:24:02 -05:00  c2960x-universalk9-mz.152-7.E7.bin
    3  -rwx                 501  Jun 10 2023 23:45:39 -05:00  info
    4  -rwx              122840  Jun 10 2023 23:57:52 -05:00  dc_default_profiles.txt

122185728 bytes total (64590336 bytes free)
TUL-SHP-02#dir flash:/c2960x-universalk9-mz.152-4.E8
Directory of flash:/c2960x-universalk9-mz.152-4.E8/

    2  -rwx            23586024  Sep 14 2019 22:18:20 -05:00  c2960x-universalk9-mz.152-4.E8.bin
    3  -rwx                 499  Sep 14 2019 22:52:15 -05:00  info
    4  -rwx              118016  Sep 14 2019 22:44:54 -05:00  dc_default_profiles.txt

122185728 bytes total (64590336 bytes free)
TUL-SHP-02#dir flash:/crashinfo_ext
Directory of flash:/crashinfo_ext/

No files in directory

122185728 bytes total (64590336 bytes free)
TUL-SHP-02#


TUL-RTR-01#show clock
08:35:22.268 CST Thu Dec 10 2026
TUL-RTR-01#show version | include image|Version|uptime
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], ISR Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 17.9.4a, RELEASE SOFTWARE (fc3)
TUL-RTR-01 uptime is 2 weeks, 5 days, 7 hours, 20 minutes
System image file is "bootflash:isr4300-universalk9.17.09.04a.SPA.bin"
TUL-RTR-01#show rom-monitor r0
System Bootstrap, Version 16.12(2r), RELEASE SOFTWARE
Copyright (c) 1994-2019  by cisco Systems, Inc.

TUL-RTR-01#show bootvar
BOOT variable = bootflash:isr4300-universalk9.17.09.04a.SPA.bin,12;bootflash:isr4300-universalk9.17.06.05.SPA.bin,12;
CONFIG_FILE variable does not exist
BOOTLDR variable does not exist
Configuration register is 0x2102

Standby not ready to show bootvar

TUL-RTR-01#show running-config | include flash
boot system bootflash:isr4300-universalk9.17.09.04a.SPA.bin
boot system bootflash:isr4300-universalk9.17.06.05.SPA.bin
TUL-RTR-01#dir bootflash:
Directory of bootflash:/

   65190  -rw-             5429532  Dec  4 2021 21:58:45 -06:00  isr4200_4300_rommon_1612_2r_SPA.pkg
  275642  -rw-                1193  Mar 15 2022 10:47:12 -05:00  cvac.log
  664671  -rw-                1314  Mar 15 2022 10:10:04 -05:00  trustidrootx3_ca.ca
  220531  -rw-           683542072  May 20 2023 22:33:49 -05:00  isr4300-universalk9.17.06.05.SPA.bin
  162414  drwx                4096  Apr 20 2024 23:11:10 -05:00  .rollback_timer
  296324  drwx                4096  Apr 20 2024 23:12:02 -05:00  .ssh
  657234  drwx                4096  Apr 20 2024 23:39:51 -05:00  pnp-info
  433154  drwx                4096  Apr 20 2024 23:12:03 -05:00  .prst_sync
  225832  drwx                4096  Apr 20 2024 23:33:30 -05:00  license_evlog
  673416  drwx                4096  Apr 20 2024 23:23:04 -05:00  core
  113951  drwx                4096  Apr 20 2024 23:54:30 -05:00  virtual-instance
  324061  drwx              151552  Dec 10 2026 06:55:13 -06:00  tracelogs

… (the rest is in the original file)
```

## network\_device\_list.xlsx

[Open the file](inputs/network_device_list.xlsx) · Excel workbook, 7 KB

**Sheet: Devices**

| Hostname | Site | Role | Model | Stack members | Mgmt IP | Running release | Last upgraded | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|
| TUL-CORE-01 | Tulsa - Southwest Blvd | Core / distribution | C9300-24S | 2 | 10.20.5.1 | 17.09.04a | 2024-03-16 | In service |   |
| TUL-ACC-01 | Tulsa - Southwest Blvd | Office access, 1st and 2nd floor | C9300-48P | 3 | 10.20.5.11 | 17.09.04a | 2024-03-16 | In service | Switch 2 is active since the 11/21 power work |
| TUL-ACC-02 | Tulsa - Southwest Blvd | Engineering / drafting access | C9200L-48P-4G | 1 | 10.20.5.12 | 17.09.04a | 2024-04-06 | In service |   |
| TUL-ACC-03 | Tulsa - Southwest Blvd | Shipping office and guard shack access | C9200L-48P-4G | 1 | 10.20.5.13 | 17.09.05 | 2024-08-24 | In service | One release ahead of the other 9200Ls (PoE bug) |
| TUL-ACC-04 | Tulsa - Southwest Blvd | Old front office access | WS-C3750X-48P-S | 1 | 10.20.5.14 | 15.2(4)E10 | 2020-01-18 | Retired | Pulled 10/9/26, ports moved to TUL-ACC-01 |
| TUL-SHP-01 | Tulsa - Southwest Blvd | Shop floor, bays 1-4 | WS-C2960X-48FPD-L | 2 | 10.20.5.21 | 15.2(7)E7 | 2023-06-10 | In service |   |
| TUL-SHP-02 | Tulsa - Southwest Blvd | Shop floor, bays 5-7 and hydro test | WS-C2960X-24PS-L | 1 | 10.20.5.22 | 15.2(7)E7 | 2023-06-10 | In service | Upgraded with archive download-sw, so images sit in folders |
| TUL-RTR-01 | Tulsa - Southwest Blvd | WAN edge, Tulsa | ISR4331/K9 |   | 10.20.5.254 | 17.09.04a | 2024-04-20 | In service |   |
| SAP-RTR-01 | Sapulpa - Plant 2 | WAN edge and phone file server, Sapulpa | ISR4331/K9 |   | 10.30.5.254 | 17.09.04a | 2024-04-27 | In service | Serves phone loads to the plant 2 handsets |
| SAP-ACC-01 | Sapulpa - Plant 2 | Office and QC lab access | C9200L-48P-4G | 2 | 10.30.5.11 | 17.09.04a | 2024-04-27 | In service | Switch 2 swapped from spares 9/15/26, never cleaned |
| SAP-SHP-01 | Sapulpa - Plant 2 | Shop floor, tube bundle line | WS-C2960X-48FPD-L | 1 | 10.30.5.21 | 15.2(7)E7 | 2023-06-17 | In service | TAC SR 698214377 open, reload on 11/18 (J. Robertson) |
| CAT-RTR-01 | Catoosa - Port yard | WAN edge, Catoosa | ISR4321/K9 |   | 10.40.5.254 | 17.06.05 | 2023-06-03 | In service | Missed the 2024 round, still on 17.06.05 |
| CAT-ACC-01 | Catoosa - Port yard | Yard office and crane access | C9200L-24P-4G | 1 | 10.40.5.11 | 17.09.04a | 2024-05-04 | In service | 17.12.06 copy on 11/19 dropped part way when the circuit went down |

## tul-files02\_listing\_2026-12-10.txt

[Open the file](inputs/tul-files02_listing_2026-12-10.txt) · text, 3 KB

```
netxfer@tul-files02:~$ date
Thu Dec 10 10:31:44 CST 2026
netxfer@tul-files02:~$ df -h /srv/netfiles
Filesystem      Size  Used Avail Use% Mounted on
/dev/sdb1       492G  131G  336G  29% /srv/netfiles
netxfer@tul-files02:~$ ls -l --time-style=long-iso /srv/netfiles/images
total 9128218
-rw-r--r-- 1 netxfer netops   23586024 2019-09-11 09:47 c2960x-universalk9-mz.152-4.E8.bin
-rw-r--r-- 1 netxfer netops   28010016 2026-11-17 09:56 c2960x-universalk9-mz.152-7.E13.bin
-rw-r--r-- 1 netxfer netops   25893348 2021-02-17 10:57 c2960x-universalk9-mz.152-7.E3.bin
-rw-r--r-- 1 netxfer netops   26653524 2023-06-07 09:36 c2960x-universalk9-mz.152-7.E7.bin
-rw-r--r-- 1 netxfer netops  886457424 2021-11-10 14:11 cat9k_iosxe.16.12.05b.SPA.bin
-rw-r--r-- 1 netxfer netops 1076356456 2023-04-18 10:19 cat9k_iosxe.17.06.05.SPA.bin
-rw-r--r-- 1 netxfer netops 1235296580 2024-03-12 13:45 cat9k_iosxe.17.09.04a.SPA.bin
-rw-r--r-- 1 netxfer netops 1297702740 2026-11-17 09:09 cat9k_iosxe.17.12.06.SPA.bin
-rw-r--r-- 1 netxfer netops  441408236 2023-04-18 10:27 cat9k_lite_iosxe.17.06.05.SPA.bin
-rw-r--r-- 1 netxfer netops  489722960 2024-03-12 13:11 cat9k_lite_iosxe.17.09.04a.SPA.bin
-rw-r--r-- 1 netxfer netops  490843052 2024-08-22 15:22 cat9k_lite_iosxe.17.09.05.SPA.bin
-rw-r--r-- 1 netxfer netops  527013412 2026-11-17 09:23 cat9k_lite_iosxe.17.12.06.SPA.bin
-rw-r--r-- 1 netxfer netops    5429532 2021-11-30 16:25 isr4200_4300_rommon_1612_2r_SPA.pkg
-rw-r--r-- 1 netxfer netops  590725076 2021-11-10 14:27 isr4300-universalk9.16.12.05.SPA.bin
-rw-r--r-- 1 netxfer netops  683542072 2023-04-18 10:44 isr4300-universalk9.17.06.05.SPA.bin
-rw-r--r-- 1 netxfer netops  706911780 2024-03-12 13:38 isr4300-universalk9.17.09.04a.SPA.bin
-rw-r--r-- 1 netxfer netops  752547428 2026-11-17 09:19 isr4300-universalk9.17.12.06.SPA.bin
-rw-r--r-- 1 netxfer netops        412 2021-11-10 15:39 README.txt
-rw-r--r-- 1 netxfer netops   59133842 2023-09-19 11:31 sip78xx.14-2-1-0101-7.zip
netxfer@tul-files02:~$ ls /srv/netfiles/archive
CAT-ACC-01  CAT-RTR-01  SAP-ACC-01  SAP-RTR-01  SAP-SHP-01  TUL-ACC-01
TUL-ACC-02  TUL-ACC-03  TUL-CORE-01  TUL-RTR-01  TUL-SHP-01  TUL-SHP-02  TUL-ACC-04
netxfer@tul-files02:~$ ls /srv/netfiles/configs
CAT-ACC-01  CAT-RTR-01  SAP-ACC-01  SAP-RTR-01  SAP-SHP-01  TUL-ACC-01
TUL-ACC-02  TUL-ACC-03  TUL-CORE-01  TUL-RTR-01  TUL-SHP-01  TUL-SHP-02  TUL-ACC-04
netxfer@tul-files02:~$ ls /srv/netfiles/crash
CAT-ACC-01  CAT-RTR-01  SAP-ACC-01  SAP-RTR-01  SAP-SHP-01  TUL-ACC-01
TUL-ACC-02  TUL-ACC-03  TUL-CORE-01  TUL-RTR-01  TUL-SHP-01  TUL-SHP-02
netxfer@tul-files02:~$ ls /srv/netfiles/configs/SAP-ACC-01 | tail -4
SAP-ACC-01_20260915_pre.cfg
SAP-ACC-01_20260915_vlan.dat
SAP-ACC-01_20261103_pre.cfg
SAP-ACC-01_20261103_vlan.dat
netxfer@tul-files02:~$ exit
```
