# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 00\_INC-2026-0422\_evidence\_register.xlsx

[Open the file](inputs/00_INC-2026-0422_evidence_register.xlsx) · Excel workbook, 11 KB

**Sheet: Evidence**

| INC-2026-0422 evidence register. External addresses in all exports have been replaced one for one, so the same address is the same host everywhere. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ref | File | What it is | Collected by | Collected | Covers | Time basis | SHA-256 |
| E-01 | 01\_INC-2026-0422\_working\_notes\_dhawkins.docx | Analyst working notes | Dylan Hawkins | May 8, 2026 | to May 8 | Central | 89ae5195ae87a13ac9ed62ee19a5c84d85ff40f6960ed045883656a11252a24e |
| E-02 | 02\_INC-2026-0422\_ticket\_history.pdf | Service desk ticket history | Service desk | May 11, 2026 | Apr 22 to May 8 | Central | 1353c11b9cfad1aa58d0aa9510a150c7a0a597b0d73a7d5238d58735653040e5 |
| E-03 | 03\_vpn01\_sslvpn\_20260401-20260430.log | SSL VPN appliance vpn01, authentication and tunnel log. Appliance keeps 30 days. tx\_bytes is appliance to remote user, rx\_bytes is remote user to appliance | Caleb Harris | May 1, 2026 | Apr 1 to 30 | Device local clock | d990d658d2f2c0d42197156909ca937af0a684829b30c9e3eb75a489a8a51b76 |
| E-04 | 04\_TM-DC01\_security\_export.csv | TM-DC01 Security log, event IDs 4624, 4662, 4724, 4725, 4769, 4776 only. Log is size-capped and had rolled over before Apr 8. TM-DC02 not exported | Caleb Harris | Apr 29, 2026 | Apr 8 to 29 | Central, domain time | 2e55d3e89380e1273e686bd48b2b3dc289b97f4b4a90865daed9595ead8be863 |
| E-05 | 05\_fw01\_sessions\_20260401-20260506.csv | Perimeter firewall fw01, completed sessions. Filtered to server VLAN, inbound to the public VPN address 192.0.2.3, and TM-WS0231 (10.20.10.141). No decryption | Caleb Harris | May 6, 2026 | Apr 1 to May 6 17:30 | Central, start of session | b8f007e7290240990e240008367c7f7f7d4912d18d7032105b3bc65443969508 |
| E-06 | 06\_harrierxdr\_events.csv | HarrierXDR process, logon, network and file events. Passwords on command lines masked in this export | Dylan Hawkins | Apr 29, 2026 | Apr 8 to 29 | UTC | f0440cd1f340c12793a077120f2cef0b93834c4b95af5700bae1f102dd649d94 |
| E-07 | 07\_harrierxdr\_alerts.json | HarrierXDR alerts, all severities | Dylan Hawkins | Apr 29, 2026 | Apr 8 to 29 | UTC | added9a8fa4f71d922dfebfd987918c4042f157b6e0008703f4b3cbd766d9b95 |
| E-08 | 08\_TM-APP02\_mft\_usn\_extract.csv | TM-APP02 disk image, MFT and USN journal extract. C:\\ProgramData, D:\\Temp and the svc\_docimg profile. The image itself is in the IT safe | Dylan Hawkins | Apr 22, 2026, extract Apr 27 | to Apr 22 07:40 | UTC | 7de72cf458c6f373469cd76bdc1bd60bf6da2929c4c9cc82253aa2903740ed04 |
| E-09 | 09\_BDS-26-0177\_owner\_data\_index.xlsx | Vendor index of people and data elements, TM-FS01 folders | Bistineau Discovery Services | May 5, 2026 | copy taken Apr 29 18:30 | Central | 559640cdc68ec3da0859c7592503d7cc88a9f905baefed30613da284fffd39b2 |
| E-10 | 10\_Gulf\_Meridian\_information\_request\_2026-05-07.pdf | Carrier information request | Clyde Alvarado | May 7, 2026 |   |   | fb584092bfb76a269e44abf712d1b2ed9e377b0b85d8337e13175d854a939baf |
| E-11 | 11\_phish\_hcarr\_20260414.eml | Phishing email as delivered to tm0231 | Dylan Hawkins | Apr 22, 2026 | Apr 14 | UTC | b1da355157030a4f3388c8f8ac17f8dace28a53701b7e7395d789ae921c724cd |
| - |   | Microsoft 365 audit and sign-in logs. Not requested |   |   |   |   |   |
| - |   | TM-PRN01, TM-RDS01, TM-FS01, TM-DC01, TM-DC02. No disk or memory image taken |   |   |   |   |   |

**Sheet: Hosts**

| Host | Address | Role | OS | HarrierXDR sensor | Status at May 8 |
|---|---|---|---|---|---|
| TM-DC01 | 10.20.0.10 | Domain controller, RADIUS | Server 2022 | Yes | In service |
| TM-DC02 | 10.20.0.11 | Domain controller | Server 2022 | Yes | In service |
| TM-WSUS01 | 10.20.0.12 | Updates, mail relay | Server 2019 | Yes | In service |
| TM-SYNC01 | 10.20.0.15 | Entra Connect, password hash sync on | Server 2019 | Yes | In service |
| TM-FS01 | 10.20.0.20 | File server | Server 2019 | Yes | In service |
| TM-SQL01 | 10.20.0.22 | Revenue database | Server 2019 | Yes | In service |
| TM-BDR01 | 10.20.0.25 | Backup | Appliance | No, vendor appliance | In service |
| TM-RDS01 | 10.20.0.30 | Remote desktop | Server 2019 | Yes | In service, scanned Apr 23 |
| TM-APP02 | 10.20.0.32 | ImageKeep document imaging | Server 2019 | Yes | Rebuilt, in service Apr 30 |
| TM-PRN01 | 10.20.0.41 | Print server | Server 2012 R2 | No, OS not supported by sensor | In service |
| vpn01 | 10.20.0.5 / 192.0.2.3 | SSL VPN. Pool 10.20.90.0/24 | Appliance | No | In service |
| TM-WS0231 | 10.20.10.141 | Heather Carr, desktop | Windows 11 | Yes | In service |

**Sheet: Accounts**

| Account | Who or what | Notes | Status at May 8 |
|---|---|---|---|
| tm0231 | Heather Carr, Owner Relations | Standard user, VPN group. VPN is password only for all staff | Re-enabled Apr 24, new password |
| tm0118 | Sara Torres, Division Orders | Standard user, VPN group | Active |
| tmNNNN | All other staff, by employee number | 210 staff in total |   |
| charris\_adm | Caleb Harris, admin | Domain Admins | Active |
| svc\_docimg | ImageKeep service account | Domain Admins since the 2021 install. Password last set Jun 14, 2021 | Deleted Apr 30 |
| svc\_backup | Backup service | Backup Operators | Active, password last set Mar 2, 2022 |
| MSOL\_7c41e09b2f6a | Entra Connect directory sync | Runs on TM-SYNC01 | Active |
| krbtgt | Kerberos service account |   | Password last set Jun 14, 2021 |

**Sheet: Clients**

| Twelve Mile holds this data for its clients. Owner records belong to the client named in the owner\_ref prefix. |   |   |   |   |
|---|---|---|---|---|
| Code | Client | What we do for them | Incident notice term in services agreement | Holding notice sent |
| BRO | Bodcau Ridge Operating, LLC | Full owner administration | 72 hours after we confirm their data is involved | May 1, 2026 |
| SFE | Sabine Fork Energy Partners, LP | Full owner administration | 48 hours after discovery | May 1, 2026 |
| RCX | Red Chute Exploration, Inc. | Full owner administration | Without unreasonable delay | May 1, 2026 |
| KGP | Keachi Gas Partners, LLC | Full owner administration | 5 business days after discovery | May 1, 2026 |
| LPM | Logansport Production &amp; Midstream, LLC | Division orders only | 72 hours after we reasonably suspect their data is involved |   |
| CMR | Cypress Mill Resources, LLC | 1099 preparation and filing only | 48 hours after discovery |   |

## 01\_INC-2026-0422\_working\_notes\_dhawkins.docx

[Open the file](inputs/01_INC-2026-0422_working_notes_dhawkins.docx) · Word document, 38 KB

#### INC-2026-0422 working notes

D. Hawkins. Last touched Fri May 8, 2026. Times are Central unless I say otherwise.

##### Short version

Heather Carr (tm0231) opened the owner-portal phish on Tue Apr 14 and typed her password into it. 25 minutes later someone in 203.0.113.61 used it on the VPN. From there to RDS01, found the ImageKeep service account password in an old batch file on Public, went to APP02, zipped up owner data and pushed it out over SSH. Harrier caught them on the HR folder on the 21st. We pulled APP02 off the network on the morning of the 22nd and that was the end of it.

##### Timeline so far

| When (CT)              | What                                                                                                                   | Where from   |
|------------------------|------------------------------------------------------------------------------------------------------------------------|--------------|
| Apr 14 09:44           | "Action required: owner portal password expiry" delivered, 14 recipients                                               | eml          |
| Apr 14 09:52           | Heather clicks. Only one of the 14 who did                                                                             | Harrier, FW  |
| Apr 14 09:53           | Second hit on the same site, 2.6 KB up. That is the password going in                                                  | FW           |
| Apr 14 10:17           | VPN login tm0231 from 203.0.113.61, machine WIN-9KQ2TF (hers is TM-LT0231)                                             | VPN          |
| Apr 14, same morning   | whoami, net group, nltest, net view on RDS01. Looking around                                                           | Harrier      |
| Apr 14 evening         | Back on. findstr for passwords on \\TM-FS01\Public, opens remap_drives_old.bat, then runas svc_docimg and RDP to APP02 | Harrier      |
| Apr 15 01:28           | AnyDesk put on APP02 as a service. Talks to 198.51.100.77                                                              | Harrier, FW  |
| Apr 15 23:49           | wsus_01.cab (really 7z) from Owner\ACH_Enrollment                                                                      | Harrier, MFT |
| Apr 16 00:08           | wsus_01 up to 198.51.100.23 port 22. Clean finish                                                                      | Harrier, FW  |
| Apr 16 00:22           | wsus_02.cab from Owner\W9_TIN                                                                                          | Harrier, MFT |
| Apr 16 00:33           | wsus_02 up. Clean finish                                                                                               | Harrier, FW  |
| Apr 17 00:11           | wsus_03.cab from Owner\DivisionOrders, 8.8 GB, the big one                                                             | Harrier, MFT |
| Apr 17 00:41 and 01:02 | wsus_03 upload tried twice. Reset by the far end both times. Failed                                                    | Harrier, FW  |
| Apr 18 22:58           | wsus_04.cab from ClientRev\1099\TY2025. Deleted 23:49. Never uploaded                                                  | Harrier, MFT |
| Apr 21 23:31           | wsus_05.cab from HR\Personnel                                                                                          | Harrier, MFT |
| Apr 21 23:33           | Harrier high alert HX-20958. First we knew of it                                                                       | Harrier      |
| Apr 22 07:05           | Caleb sees the alert, opens the ticket                                                                                 | Ticket       |
| Apr 22 07:40           | APP02 isolated. 07:52 both accounts disabled. 08:05 three addresses blocked                                            | Ticket       |

##### What went out

Matched the archive sizes from the MFT to sessions from APP02 to 198.51.100.23. SSH overhead comes out just under 3 percent.

| Archive | Folder         | Left?                                                                                                         |
|---------|----------------|---------------------------------------------------------------------------------------------------------------|
| wsus_01 | ACH_Enrollment | Yes, 3.07 GB on the wire                                                                                      |
| wsus_02 | W9_TIN         | Yes, 1.51 GB on the wire                                                                                      |
| wsus_03 | DivisionOrders | No, upload failed                                                                                             |
| wsus_04 | 1099 TY2025    | No. No upload command and nothing on the firewall to .23 that night                                           |
| wsus_05 | HR Personnel   | No. Still on the APP02 image. Opened it with the password off the command line, 462 files, matches the folder |

##### Who is affected

Bistineau index came in on the 5th. ACH_Enrollment plus W9_TIN gives 4,999 owners (distinct owner_ref across the two folders). By client: BRO 1,690, SFE 1,353, RCX 899, KGP 1,057. Nothing for LPM or CMR, they have no files in those two folders. State split still to do, pull it off the Parties tab.

##### Hosts

| Host                          | Finding                                                                                                                                                              |
|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TM-APP02                      | Compromised. Imaged Apr 22, rebuilt, back up Apr 30                                                                                                                  |
| TM-RDS01                      | Used as a stepping stone. Harrier scan clean Apr 23                                                                                                                  |
| TM-FS01                       | Files read over the network. Nothing run on it                                                                                                                       |
| TM-DC01, TM-DC02              | No Harrier detections. The 4662 directory replication events in the DC01 log are the Entra Connect account doing password sync every half hour. Expected. AD is fine |
| TM-PRN01                      | No Harrier detections                                                                                                                                                |
| TM-SQL01, TM-SYNC01, TM-BDR01 | No detections. Encoded PowerShell on SQL01 on the 13th is the maintenance plan                                                                                       |

##### Other things I checked

- No mailbox access seen.

- BDR01 sends 2 to 10 GB at a time to vault04.redriverbackup.net. That is the backup, not them.

- APP02 sends lockbox files to the bank on port 22 (192.0.2.40) twice a day. Also normal.

- The .cab files show a 2023 created date in Explorer. They set that. The \$FILE_NAME dates are the real ones.

- VPN has no MFA. Password only. The MFA project is down for Q3.

- 203.0.113.61 tried the VPN again on the night of the 22nd and was dropped by the block.

##### Left to do

- State counts

- Write it up. I think the facts are settled, it just needs putting into a proper report

- Return the encrypted drive to Amy

## 02\_INC-2026-0422\_ticket\_history.pdf

[Open the file](inputs/02_INC-2026-0422_ticket_history.pdf) · PDF, 4 KB

```
INC-2026-0422 ticket history
Page 1
INC-2026-0422
TM-APP02 malicious archive activity, HR share. Opened Apr 22, 2026 by Caleb Harris. Priority 1. Status: open,
awaiting final report. Printed May 11, 2026. Times Central.
When
Who
Entry
Apr 22 07:05
Caleb Harris
Opened. Harrier has a High on TM-APP02 from 23:33 last night. Renamed 7-Zip
reading the HR share under svc_docimg. Nobody was on overnight.
Apr 22 07:12
Dylan Hawkins
Looking. That is not ImageKeep. There is an AnyDesk session live on the box as
well.
Apr 22 07:40
Caleb Harris
TM-APP02 isolated from the network. Harrier can still talk to it. Imaging stops
until further notice, Sara has been told division orders will be on paper.
Apr 22 07:54
Caleb Harris
tm0231 and svc_docimg disabled and both passwords changed.
Apr 22 08:10
Caleb Harris
Perimeter blocks in for 203.0.113.61, 198.51.100.77 and 198.51.100.23, both
directions. Also in the VPN box itself. Pointed vpn01 at dc01 for time while I was
in there, it was still asking for the old DC we retired in January.
Apr 22 08:55
Dylan Hawkins
Spoke to Heather. She was in the 9:30 huddle on the 14th, came back, saw an
email about the owner portal and put her password in "a bit before ten". Page
went blank. She told her supervisor the next day but nobody logged it. She has
not used the password anywhere else that she remembers. She did not work
from home that day.
Apr 22 10:20
Jeremy Le
You asked about AnyDesk. ImageKeep support only ever comes in on a Teams
call with me sharing my screen. We have never had AnyDesk on that server and
they have never asked for it.
Apr 22 13:30
Caleb Harris
APP02 disk imaged (E-08). VPN back up for staff at 3.
Apr 23 09:15
Caleb Harris
Do we need to reset anybody else? 210 people is a full day for the help desk.
Apr 23 09:31
Dylan Hawkins
No. DCs are clean. Just the two accounts.
Apr 23 16:40
Dylan Hawkins
RDS01 full scan clean.
Apr 24 15:05
Clyde Alvarado
First notice filed with Gulf Meridian. I used Dylan's summary from yesterday.
Apr 29 18:30
Caleb Harris
Copied the Owner, 1099 and HR folders for Bistineau. DC01 log exported this
afternoon.
Apr 30 13:10
Caleb Harris
APP02 rebuilt from clean media and back in service. New service account for
ImageKeep, not a domain admin this time. Old svc_docimg deleted.
May 1 10:00
Amy Stevens
Holding notices sent to Bodcau Ridge, Sabine Fork, Red Chute and Keachi this
morning. Dylan confirms nothing belonging to Logansport or Cypress Mill was
taken, so nothing has gone to them. No owner has been written to yet.
May 5 11:45
Dylan Hawkins
Bistineau index received.
May 6 17:45
Caleb Harris
Fresh firewall export for the file, April 1 to 17:30 today. VPN log was pulled on
the 1st, it only keeps 30 days.
May 8 11:20
Ruth Castillo
Heather's written warning is drafted. HR will hold it until the report is final.
May 8 16:50
Dylan Hawkins
Notes uploaded. I am on Guard orders from tomorrow.
```

## 03\_vpn01\_sslvpn\_20260401-20260430.log

[Open the file](inputs/03_vpn01_sslvpn_20260401-20260430.log) · log, 287 KB

```
2026-04-01 07:01:05 vpn01 sslvpnd[1182]: user="tm0118" src=192.0.2.13 action=auth-fail method=mschapv2 server=10.20.0.10 err=691
2026-04-01 07:01:25 vpn01 sslvpnd[1182]: sess=40A11 user="tm0118" src=192.0.2.13 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0118"
2026-04-01 07:01:27 vpn01 sslvpnd[1182]: sess=40A11 user="tm0118" src=192.0.2.13 action=tunnel-up tunnel_ip=10.20.90.25 client="NetConnect 7.2.1"
2026-04-01 07:53:25 vpn01 sslvpnd[1182]: sess=40A11 user="tm0118" action=rekey
2026-04-01 08:17:57 vpn01 sslvpnd[1182]: sess=40A15 user="tm0129" src=192.0.2.17 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0129"
2026-04-01 08:17:59 vpn01 sslvpnd[1182]: sess=40A15 user="tm0129" src=192.0.2.17 action=tunnel-up tunnel_ip=10.20.90.23 client="NetConnect 7.2.1"
2026-04-01 08:33:10 vpn01 sslvpnd[1182]: user="tm0219" src=192.0.2.46 action=auth-fail method=mschapv2 server=10.20.0.10 err=691
2026-04-01 08:33:30 vpn01 sslvpnd[1182]: sess=40A18 user="tm0219" src=192.0.2.46 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0219"
2026-04-01 08:33:32 vpn01 sslvpnd[1182]: sess=40A18 user="tm0219" src=192.0.2.46 action=tunnel-up tunnel_ip=10.20.90.15 client="NetConnect 7.2.1"
2026-04-01 08:53:25 vpn01 sslvpnd[1182]: sess=40A11 user="tm0118" action=rekey
2026-04-01 09:00:24 vpn01 sslvpnd[1182]: sess=40A1C user="tm0160" src=192.0.2.27 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0160"
2026-04-01 09:00:26 vpn01 sslvpnd[1182]: sess=40A1C user="tm0160" src=192.0.2.27 action=tunnel-up tunnel_ip=10.20.90.20 client="NetConnect 7.2.1"
2026-04-01 09:10:33 vpn01 sslvpnd[1182]: user="tm0250" src=192.0.2.54 action=auth-fail method=mschapv2 server=10.20.0.10 err=691
2026-04-01 09:10:53 vpn01 sslvpnd[1182]: sess=40A20 user="tm0250" src=192.0.2.54 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0250"
2026-04-01 09:10:55 vpn01 sslvpnd[1182]: sess=40A20 user="tm0250" src=192.0.2.54 action=tunnel-up tunnel_ip=10.20.90.17 client="NetConnect 7.2.1"
2026-04-01 09:18:57 vpn01 sslvpnd[1182]: sess=40A15 user="tm0129" action=rekey
2026-04-01 09:19:08 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" src=192.0.2.39 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0188"
2026-04-01 09:19:10 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" src=192.0.2.39 action=tunnel-up tunnel_ip=10.20.90.16 client="NetConnect 7.2.1"
2026-04-01 09:23:30 vpn01 sslvpnd[1182]: sess=40A18 user="tm0219" action=rekey
2026-04-01 09:39:19 vpn01 sslvpnd[1182]: sess=40A11 user="tm0118" src=192.0.2.13 action=tunnel-down duration=9474 tx_bytes=157982171 rx_bytes=17663929 reason=user-logout
2026-04-01 09:58:17 vpn01 sslvpnd[1182]: sess=40A25 user="tm0161" src=192.0.2.28 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0161"
2026-04-01 09:58:19 vpn01 sslvpnd[1182]: sess=40A25 user="tm0161" src=192.0.2.28 action=tunnel-up tunnel_ip=10.20.90.28 client="NetConnect 7.2.1"
2026-04-01 10:02:24 vpn01 sslvpnd[1182]: sess=40A1C user="tm0160" action=rekey
2026-04-01 10:04:53 vpn01 sslvpnd[1182]: sess=40A20 user="tm0250" action=rekey
2026-04-01 10:18:57 vpn01 sslvpnd[1182]: sess=40A15 user="tm0129" action=rekey
2026-04-01 10:23:30 vpn01 sslvpnd[1182]: sess=40A18 user="tm0219" action=rekey
2026-04-01 10:24:08 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" action=rekey
2026-04-01 10:53:17 vpn01 sslvpnd[1182]: sess=40A25 user="tm0161" action=rekey
2026-04-01 11:02:24 vpn01 sslvpnd[1182]: sess=40A1C user="tm0160" action=rekey
2026-04-01 11:04:53 vpn01 sslvpnd[1182]: sess=40A20 user="tm0250" action=rekey
2026-04-01 11:09:09 vpn01 sslvpnd[1182]: sess=40A20 user="tm0250" src=192.0.2.54 action=tunnel-down duration=7096 tx_bytes=8620585 rx_bytes=32074186 reason=user-logout
2026-04-01 11:11:19 vpn01 sslvpnd[1182]: sess=40A18 user="tm0219" src=192.0.2.46 action=tunnel-down duration=9469 tx_bytes=57809425 rx_bytes=6169370 reason=user-logout
2026-04-01 11:18:57 vpn01 sslvpnd[1182]: sess=40A15 user="tm0129" action=rekey
2026-04-01 11:24:08 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" action=rekey
2026-04-01 11:53:17 vpn01 sslvpnd[1182]: sess=40A25 user="tm0161" action=rekey
2026-04-01 12:02:24 vpn01 sslvpnd[1182]: sess=40A1C user="tm0160" action=rekey
2026-04-01 12:18:57 vpn01 sslvpnd[1182]: sess=40A15 user="tm0129" action=rekey
2026-04-01 12:24:08 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" action=rekey
2026-04-01 12:53:17 vpn01 sslvpnd[1182]: sess=40A25 user="tm0161" action=rekey
2026-04-01 13:02:24 vpn01 sslvpnd[1182]: sess=40A1C user="tm0160" action=rekey
2026-04-01 13:14:33 vpn01 sslvpnd[1182]: sess=40A15 user="tm0129" src=192.0.2.17 action=tunnel-down duration=17796 tx_bytes=153395216 rx_bytes=6922473 reason=user-logout
2026-04-01 13:24:08 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" action=rekey
2026-04-01 13:36:29 vpn01 sslvpnd[1182]: sess=40A1C user="tm0160" src=192.0.2.27 action=tunnel-down duration=16565 tx_bytes=138413011 rx_bytes=33560450 reason=user-logout
2026-04-01 13:46:24 vpn01 sslvpnd[1182]: sess=40A28 user="tm0128" src=192.0.2.16 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0128"
2026-04-01 13:46:26 vpn01 sslvpnd[1182]: sess=40A28 user="tm0128" src=192.0.2.16 action=tunnel-up tunnel_ip=10.20.90.14 client="NetConnect 7.2.1"
2026-04-01 13:53:17 vpn01 sslvpnd[1182]: sess=40A25 user="tm0161" action=rekey
2026-04-01 14:13:03 vpn01 sslvpnd[1182]: sess=40A2A user="tm0175" src=192.0.2.34 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0175"
2026-04-01 14:13:05 vpn01 sslvpnd[1182]: sess=40A2A user="tm0175" src=192.0.2.34 action=tunnel-up tunnel_ip=10.20.90.27 client="NetConnect 7.2.1"
2026-04-01 14:15:59 vpn01 sslvpnd[1182]: sess=40A28 user="tm0128" src=192.0.2.16 action=tunnel-down duration=1775 tx_bytes=6251559 rx_bytes=6698935 reason=user-logout
2026-04-01 14:24:08 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" action=rekey
2026-04-01 14:48:03 vpn01 sslvpnd[1182]: sess=40A25 user="tm0161" src=192.0.2.28 action=tunnel-down duration=17386 tx_bytes=132370481 rx_bytes=14266565 reason=user-logout
2026-04-01 14:49:00 vpn01 sslvpnd[1182]: sess=40A24 user="tm0188" src=192.0.2.39 action=tunnel-down duration=19792 tx_bytes=157437588 rx_bytes=32530988 reason=user-logout
2026-04-01 15:12:03 vpn01 sslvpnd[1182]: sess=40A2A user="tm0175" action=rekey
2026-04-01 16:12:04 vpn01 sslvpnd[1182]: sess=40A2A user="tm0175" action=rekey
2026-04-01 17:12:04 vpn01 sslvpnd[1182]: sess=40A2A user="tm0175" action=rekey
2026-04-01 17:59:13 vpn01 sslvpnd[1182]: sess=40A2A user="tm0175" src=192.0.2.34 action=tunnel-down duration=13569 tx_bytes=146821713 rx_bytes=13421435 reason=user-logout
2026-04-01 18:21:29 vpn01 sslvpnd[1182]: sess=40A2C user="tm0247" src=192.0.2.53 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0247"
2026-04-01 18:21:31 vpn01 sslvpnd[1182]: sess=40A2C user="tm0247" src=192.0.2.53 action=tunnel-up tunnel_ip=10.20.90.19 client="NetConnect 7.2.1"
2026-04-01 18:30:22 vpn01 sslvpnd[1182]: sess=40A2E user="tm0187" src=192.0.2.38 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0187"
2026-04-01 18:30:24 vpn01 sslvpnd[1182]: sess=40A2E user="tm0187" src=192.0.2.38 action=tunnel-up tunnel_ip=10.20.90.21 client="NetConnect 7.2.1"
2026-04-01 19:09:32 vpn01 sslvpnd[1182]: user="tm0152" src=192.0.2.23 action=auth-fail method=mschapv2 server=10.20.0.10 err=691
2026-04-01 19:09:52 vpn01 sslvpnd[1182]: sess=40A32 user="tm0152" src=192.0.2.23 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0152"
2026-04-01 19:09:54 vpn01 sslvpnd[1182]: sess=40A32 user="tm0152" src=192.0.2.23 action=tunnel-up tunnel_ip=10.20.90.11 client="NetConnect 7.2.1"
2026-04-01 19:16:12 vpn01 sslvpnd[1182]: sess=40A38 user="tm0212" src=192.0.2.45 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0212"
2026-04-01 19:16:14 vpn01 sslvpnd[1182]: sess=40A38 user="tm0212" src=192.0.2.45 action=tunnel-up tunnel_ip=10.20.90.22 client="NetConnect 7.2.1"
2026-04-01 19:21:22 vpn01 sslvpnd[1182]: sess=40A2E user="tm0187" action=rekey
2026-04-01 19:21:29 vpn01 sslvpnd[1182]: sess=40A2C user="tm0247" action=rekey
2026-04-01 19:24:11 vpn01 sslvpnd[1182]: user="tm0170" src=192.0.2.32 action=auth-fail method=mschapv2 server=10.20.0.10 err=691
2026-04-01 19:24:31 vpn01 sslvpnd[1182]: sess=40A3C user="tm0170" src=192.0.2.32 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0170"
2026-04-01 19:24:33 vpn01 sslvpnd[1182]: sess=40A3C user="tm0170" src=192.0.2.32 action=tunnel-up tunnel_ip=10.20.90.24 client="NetConnect 7.2.1"
2026-04-01 19:28:27 vpn01 sslvpnd[1182]: sess=40A2E user="tm0187" src=192.0.2.38 action=tunnel-down duration=3485 tx_bytes=74707933 rx_bytes=7152082 reason=user-logout
2026-04-01 19:39:24 vpn01 sslvpnd[1182]: sess=40A3D user="tm0168" src=192.0.2.31 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0168"
2026-04-01 19:39:26 vpn01 sslvpnd[1182]: sess=40A3D user="tm0168" src=192.0.2.31 action=tunnel-up tunnel_ip=10.20.90.12 client="NetConnect 7.2.1"
2026-04-01 20:00:52 vpn01 sslvpnd[1182]: sess=40A32 user="tm0152" action=rekey
2026-04-01 20:10:12 vpn01 sslvpnd[1182]: sess=40A38 user="tm0212" action=rekey
2026-04-01 20:21:29 vpn01 sslvpnd[1182]: sess=40A2C user="tm0247" action=rekey
2026-04-01 20:22:25 vpn01 sslvpnd[1182]: sess=40A2C user="tm0247" src=192.0.2.53 action=tunnel-down duration=7256 tx_bytes=113886513 rx_bytes=17297289 reason=user-logout
2026-04-01 20:27:31 vpn01 sslvpnd[1182]: sess=40A3C user="tm0170" action=rekey
2026-04-01 20:30:24 vpn01 sslvpnd[1182]: sess=40A3D user="tm0168" action=rekey
2026-04-01 20:32:43 vpn01 sslvpnd[1182]: sess=40A41 user="tm0211" src=192.0.2.44 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0211"
2026-04-01 20:32:45 vpn01 sslvpnd[1182]: sess=40A41 user="tm0211" src=192.0.2.44 action=tunnel-up tunnel_ip=10.20.90.18 client="NetConnect 7.2.1"
2026-04-01 21:00:52 vpn01 sslvpnd[1182]: sess=40A32 user="tm0152" action=rekey
2026-04-01 21:01:09 vpn01 sslvpnd[1182]: sess=40A46 user="tm0178" src=192.0.2.35 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0178"
2026-04-01 21:01:11 vpn01 sslvpnd[1182]: sess=40A46 user="tm0178" src=192.0.2.35 action=tunnel-up tunnel_ip=10.20.90.26 client="NetConnect 7.2.1"
2026-04-01 21:10:12 vpn01 sslvpnd[1182]: sess=40A38 user="tm0212" action=rekey
2026-04-01 21:17:23 vpn01 sslvpnd[1182]: user="tm0126" src=192.0.2.15 action=auth-fail method=mschapv2 server=10.20.0.10 err=691
2026-04-01 21:17:43 vpn01 sslvpnd[1182]: sess=40A4A user="tm0126" src=192.0.2.15 action=auth-ok method=mschapv2 server=10.20.0.10 host="TM-LT0126"
2026-04-01 21:17:45 vpn01 sslvpnd[1182]: sess=40A4A user="tm0126" src=192.0.2.15 action=tunnel-up tunnel_ip=10.20.90.13 client="NetConnect 7.2.1"
2026-04-01 21:27:31 vpn01 sslvpnd[1182]: sess=40A3C user="tm0170" action=rekey
2026-04-01 21:30:24 vpn01 sslvpnd[1182]: sess=40A3D user="tm0168" action=rekey
2026-04-01 21:33:05 vpn01 sslvpnd[1182]: sess=40A41 user="tm0211" src=192.0.2.44 action=tunnel-down duration=3622 tx_bytes=112173380 rx_bytes=7997558 reason=user-logout
2026-04-01 22:00:52 vpn01 sslvpnd[1182]: sess=40A32 user="tm0152" action=rekey
2026-04-01 22:06:09 vpn01 sslvpnd[1182]: sess=40A46 user="tm0178" action=rekey
2026-04-01 22:07:43 vpn01 sslvpnd[1182]: sess=40A4A user="tm0126" action=rekey
2026-04-01 22:10:12 vpn01 sslvpnd[1182]: sess=40A38 user="tm0212" action=rekey
2026-04-01 22:27:31 vpn01 sslvpnd[1182]: sess=40A3C user="tm0170" action=rekey
2026-04-01 22:30:24 vpn01 sslvpnd[1182]: sess=40A3D user="tm0168" action=rekey
2026-04-01 22:53:33 vpn01 sslvpnd[1182]: sess=40A46 user="tm0178" src=192.0.2.35 action=tunnel-down duration=6744 tx_bytes=127213903 rx_bytes=35595387 reason=user-logout
2026-04-01 23:00:52 vpn01 sslvpnd[1182]: sess=40A32 user="tm0152" action=rekey
2026-04-01 23:07:43 vpn01 sslvpnd[1182]: sess=40A4A user="tm0126" action=rekey
2026-04-01 23:10:12 vpn01 sslvpnd[1182]: sess=40A38 user="tm0212" action=rekey
2026-04-01 23:27:31 vpn01 sslvpnd[1182]: sess=40A3C user="tm0170" action=rekey

… (the rest is in the original file)
```

## 04\_TM-DC01\_security\_export.csv

[Open the file](inputs/04_TM-DC01_security_export.csv) · CSV table, 1,000 KB

| TimeCreated | EventID | Computer | SubjectUserName | TargetUserName | LogonId | LogonType | IpAddress | Workstation | ServiceName | Status | Detail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-08 00:00:00 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x4641157d | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 00:00:00 | 4624 | TM-DC01.tm.local |   | svc\_docimg | 0x32e2cef4 | 3 | 10.20.0.32 |   |   | 0x0 |   |
| 2026-04-08 00:00:01 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x4641157d |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 00:00:01 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x4641157d |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 00:00:01 | 4769 | TM-DC01.tm.local | svc\_docimg |   |   |   | 10.20.0.32 |   | TM-FS01\$ | 0x0 |   |
| 2026-04-08 00:29:59 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x13ad022b | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 00:30:00 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x13ad022b |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 00:30:00 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x13ad022b |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 00:59:55 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x5b4fc531 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 00:59:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x5b4fc531 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 00:59:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x5b4fc531 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 01:02:47 | 4624 | TM-DC01.tm.local |   | tm0156 | 0x472717f3 | 3 | 10.20.10.66 |   |   | 0x0 |   |
| 2026-04-08 01:29:59 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x49f2fbbe | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 01:30:00 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x49f2fbbe |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 01:30:00 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x49f2fbbe |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 01:38:17 | 4624 | TM-DC01.tm.local |   | tm0144 | 0x4b881527 | 3 | 10.20.10.54 |   |   | 0x0 |   |
| 2026-04-08 01:59:56 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x30dcb489 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 01:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x30dcb489 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 01:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x30dcb489 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 02:29:55 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x123e9a57 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 02:29:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x123e9a57 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 02:29:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x123e9a57 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 02:59:56 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x2935e2d6 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 02:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x2935e2d6 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 02:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x2935e2d6 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 03:09:00 | 4624 | TM-DC01.tm.local |   | svc\_backup | 0x54a3abf1 | 3 | 10.20.0.25 |   |   | 0x0 |   |
| 2026-04-08 03:29:54 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x4c060436 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 03:29:55 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x4c060436 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 03:29:55 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x4c060436 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 03:59:54 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x193dd857 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 03:59:55 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x193dd857 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 03:59:55 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x193dd857 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 04:11:16 | 4624 | TM-DC01.tm.local |   | tm0251 | 0x4e55c344 | 3 | 10.20.10.161 |   |   | 0x0 |   |
| 2026-04-08 04:29:57 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x14c66d84 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 04:29:58 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x14c66d84 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 04:29:58 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x14c66d84 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 04:59:56 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x4bb425a6 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 04:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x4bb425a6 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 04:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x4bb425a6 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 05:26:33 | 4624 | TM-DC01.tm.local |   | tm0160 | 0x5c7d81a2 | 3 | 10.20.10.70 |   |   | 0x0 |   |
| 2026-04-08 05:29:55 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x27169ef5 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 05:29:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x27169ef5 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 05:29:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x27169ef5 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 05:59:57 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x54e12153 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 05:59:58 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x54e12153 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 05:59:58 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x54e12153 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 06:00:23 | 4624 | TM-DC01.tm.local |   | tm0145 | 0xd8c8b3c | 3 | 10.20.10.55 |   |   | 0x0 |   |
| 2026-04-08 06:09:44 | 4776 | TM-DC01.tm.local |   | tm0178 |   |   |   | VPN01 |   | 0x0 |   |
| 2026-04-08 06:26:39 | 4776 | TM-DC01.tm.local |   | tm0211 |   |   |   | VPN01 |   | 0x0 |   |
| 2026-04-08 06:29:55 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0xcb84cb6 | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 06:29:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0xcb84cb6 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 06:29:56 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0xcb84cb6 |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 06:59:56 | 4624 | TM-DC01.tm.local |   | MSOL\_7c41e09b2f6a | 0x39837cdb | 3 | 10.20.0.15 |   |   | 0x0 |   |
| 2026-04-08 06:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x39837cdb |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6aa-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 06:59:57 | 4662 | TM-DC01.tm.local | MSOL\_7c41e09b2f6a |   | 0x39837cdb |   |   |   |   | 0x0 | ObjectServer=DS; ObjectName=DC=tm,DC=local; AccessMask=0x100; Properties=%%7688 {1131f6ad-9c07-11d1-f79f-00c04fc2dcd2} {19195a5b-6da0-11d0-afd3-00c04fd930c9} |
| 2026-04-08 07:12:37 | 4776 | TM-DC01.tm.local |   | tm0105 |   |   |   | TM-WS0105 |   | 0x0 |   |
| 2026-04-08 07:16:22 | 4769 | TM-DC01.tm.local | tm0111 |   |   |   | 10.20.10.21 |   | TM-FS01\$ | 0x0 |   |
| 2026-04-08 07:18:12 | 4776 | TM-DC01.tm.local |   | tm0214 |   |   |   | TM-WS0214 |   | 0x0 |   |
| 2026-04-08 07:21:58 | 4624 | TM-DC01.tm.local |   | tm0209 | 0x17f801eb | 3 | 10.20.10.119 |   |   | 0x0 |   |

… (8,408 more rows in the original file)

## 05\_fw01\_sessions\_20260401-20260506.csv

[Open the file](inputs/05_fw01_sessions_20260401-20260506.csv) · CSV table, 1.1 MB

| start\_time | duration\_s | src\_ip | dst\_ip | dst\_port | proto | app | sni | action | bytes\_from\_src | bytes\_to\_src | end\_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-01 00:06:26 | 53 | 10.20.0.32 | 192.0.2.40 | 22 | tcp | ssh |   | allow | 120643344 | 594112 | tcp-fin |
| 2026-04-01 00:10:22 | 82 | 10.20.0.12 | 192.0.2.135 | 443 | tcp | ms-update | windowsupdate.microsoft.com | allow | 23356 | 78512800 | tcp-fin |
| 2026-04-01 00:15:44 | 22 | 10.20.0.10 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 35288 | 21992 | aged-out |
| 2026-04-01 00:17:20 | 61 | 10.20.0.30 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 297954 | 6329 | tcp-fin |
| 2026-04-01 00:17:59 | 88 | 10.20.0.20 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 253153 | 19897 | tcp-fin |
| 2026-04-01 00:18:55 | 182 | 10.20.0.32 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 285585 | 28972 | tcp-fin |
| 2026-04-01 00:23:20 | 152 | 10.20.0.22 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 200657 | 28306 | tcp-fin |
| 2026-04-01 00:33:31 | 214 | 10.20.0.25 | 192.0.2.160 | 443 | tcp | ssl | vault04.redriverbackup.net | allow | 4995145371 | 3246609 | aged-out |
| 2026-04-01 00:34:08 | 142 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | aged-out |
| 2026-04-01 00:38:19 | 36 | 10.20.0.15 | 192.0.2.130 | 443 | tcp | ms-entra-sync | login.microsoftonline.com | allow | 83658 | 40332 | tcp-fin |
| 2026-04-01 00:47:39 | 190 | 10.20.0.32 | 192.0.2.171 | 443 | tcp | ssl | license.imagekeep.com | allow | 7970 | 3153 | tcp-fin |
| 2026-04-01 01:01:17 | 60 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 72887 | 50506 | tcp-fin |
| 2026-04-01 01:15:23 | 13 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | aged-out |
| 2026-04-01 01:22:14 | 98 | 10.20.0.30 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 168837 | 9990 | tcp-fin |
| 2026-04-01 01:25:54 | 237 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 30531 | 28793 | tcp-fin |
| 2026-04-01 01:46:52 | 227 | 10.20.0.20 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 153310 | 22865 | tcp-fin |
| 2026-04-01 01:50:46 | 76 | 10.20.0.10 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 341809 | 13037 | tcp-fin |
| 2026-04-01 01:55:49 | 163 | 10.20.0.32 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 353554 | 17341 | tcp-fin |
| 2026-04-01 01:56:31 | 65 | 10.20.0.15 | 192.0.2.130 | 443 | tcp | ms-entra-sync | login.microsoftonline.com | allow | 77125 | 43150 | tcp-fin |
| 2026-04-01 01:56:32 | 212 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | aged-out |
| 2026-04-01 02:10:59 | 222 | 10.20.0.22 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 134118 | 27754 | tcp-fin |
| 2026-04-01 02:24:37 | 167 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 59170 | 59284 | aged-out |
| 2026-04-01 02:31:17 | 83 | 10.20.0.12 | 192.0.2.135 | 443 | tcp | ms-update | windowsupdate.microsoft.com | allow | 7882 | 71509966 | tcp-fin |
| 2026-04-01 02:37:31 | 9 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | aged-out |
| 2026-04-01 02:48:48 | 80 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 42306 | 26438 | tcp-fin |
| 2026-04-01 03:02:52 | 0 | 192.0.2.222 | 192.0.2.3 | 8443 | tcp | incomplete |   | deny | 45 | 0 | policy-deny |
| 2026-04-01 03:07:03 | 55 | 10.20.0.32 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 305664 | 7042 | tcp-fin |
| 2026-04-01 03:08:04 | 192 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 89563 | 20367 | aged-out |
| 2026-04-01 03:12:27 | 0 | 192.0.2.245 | 192.0.2.3 | 445 | tcp | incomplete |   | deny | 119 | 0 | policy-deny |
| 2026-04-01 03:16:01 | 225 | 10.20.0.30 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 343347 | 12830 | tcp-fin |
| 2026-04-01 03:23:07 | 187 | 10.20.0.22 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 91906 | 28486 | aged-out |
| 2026-04-01 03:34:27 | 48 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | aged-out |
| 2026-04-01 03:36:11 | 144 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 36708 | 38807 | tcp-fin |
| 2026-04-01 03:38:03 | 84 | 10.20.0.20 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 218256 | 23865 | aged-out |
| 2026-04-01 03:41:32 | 147 | 10.20.0.10 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 74939 | 18538 | tcp-fin |
| 2026-04-01 04:09:28 | 109 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 71119 | 44149 | tcp-fin |
| 2026-04-01 04:16:15 | 101 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | tcp-rst-from-client |
| 2026-04-01 04:24:35 | 113 | 10.20.0.15 | 192.0.2.130 | 443 | tcp | ms-entra-sync | login.microsoftonline.com | allow | 38377 | 58765 | tcp-rst-from-client |
| 2026-04-01 04:36:36 | 41 | 10.20.0.22 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 275517 | 26161 | tcp-fin |
| 2026-04-01 04:42:39 | 151 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 14360 | 15261 | tcp-fin |
| 2026-04-01 04:55:00 | 154 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | tcp-rst-from-client |
| 2026-04-01 04:58:51 | 181 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 80239 | 38664 | tcp-fin |
| 2026-04-01 05:07:08 | 60 | 10.20.0.25 | 192.0.2.160 | 443 | tcp | ssl | vault04.redriverbackup.net | allow | 8916341833 | 923502 | tcp-fin |
| 2026-04-01 05:07:39 | 0 | 192.0.2.201 | 192.0.2.3 | 445 | tcp | incomplete |   | deny | 96 | 0 | policy-deny |
| 2026-04-01 05:12:07 | 170 | 10.20.0.32 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 87214 | 8452 | tcp-fin |
| 2026-04-01 05:25:03 | 74 | 10.20.0.30 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 378932 | 15865 | tcp-fin |
| 2026-04-01 05:30:08 | 218 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 83715 | 38088 | tcp-fin |
| 2026-04-01 05:36:48 | 209 | 10.20.0.10 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 122235 | 20434 | tcp-fin |
| 2026-04-01 05:39:53 | 174 | 10.20.0.20 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 222908 | 13872 | tcp-fin |
| 2026-04-01 05:55:15 | 18 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 87799 | 34504 | tcp-fin |
| 2026-04-01 05:59:21 | 235 | 10.20.0.10 | 192.0.2.150 | 123 | udp | ntp |   | allow | 90 | 90 | aged-out |
| 2026-04-01 06:00:45 | 155 | 10.20.0.12 | 192.0.2.135 | 443 | tcp | ms-update | windowsupdate.microsoft.com | allow | 17326 | 49684612 | tcp-fin |
| 2026-04-01 06:12:02 | 0 | 192.0.2.247 | 192.0.2.3 | 23 | tcp | incomplete |   | deny | 99 | 0 | policy-deny |
| 2026-04-01 06:24:48 | 9476 | 192.0.2.13 | 192.0.2.3 | 443 | tcp | ssl-vpn |   | allow | 18423477 | 164143475 | tcp-fin |
| 2026-04-01 06:28:30 | 132 | 10.20.0.15 | 192.0.2.130 | 443 | tcp | ms-entra-sync | login.microsoftonline.com | allow | 86368 | 52031 | tcp-fin |
| 2026-04-01 06:44:11 | 122 | 10.20.0.22 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 21811 | 13067 | tcp-rst-from-client |
| 2026-04-01 06:51:21 | 200 | 10.20.0.15 | 192.0.2.131 | 443 | tcp | ms-entra-sync | adminwebservice.microsoftonline.com | allow | 32665 | 53355 | tcp-fin |
| 2026-04-01 06:51:34 | 168 | 10.20.0.32 | 192.0.2.140 | 443 | tcp | ssl | ingest.harrierxdr.com | allow | 204362 | 17567 | tcp-fin |
| 2026-04-01 07:03:52 | 62 | 10.20.0.30 | 192.0.2.180 | 443 | tcp | web-browsing | www.sec.state.la.us | allow | 18413 | 1992955 | tcp-fin |

… (10,189 more rows in the original file)

## 06\_harrierxdr\_events.csv

[Open the file](inputs/06_harrierxdr_events.csv) · CSV table, 621 KB

| event\_time\_utc | host | user | event\_type | image | parent\_image | detail |
|---|---|---|---|---|---|---|
| 2026-04-08T05:00:00.604Z | TM-SYNC01 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T05:06:51.796Z | TM-SYNC01 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T05:17:33.325Z | TM-RDS01 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T05:24:09.572Z | TM-SQL01 | SYSTEM | process | conhost.exe | cmd.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff |
| 2026-04-08T05:31:28.527Z | TM-APP02 | SYSTEM | process | conhost.exe | cmd.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff |
| 2026-04-08T05:37:13.717Z | TM-DC01 | SYSTEM | process | wsqmcons.exe | taskeng.exe | C:\\Windows\\System32\\wsqmcons.exe |
| 2026-04-08T05:42:39.360Z | TM-RDS01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T05:49:45.705Z | TM-SYNC01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T05:57:41.033Z | TM-APP02 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T06:07:52.718Z | TM-DC01 | SYSTEM | process | wsqmcons.exe | taskeng.exe | C:\\Windows\\System32\\wsqmcons.exe |
| 2026-04-08T06:13:56.217Z | TM-RDS01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T06:20:15.555Z | TM-SYNC01 | SYSTEM | process | taskhostw.exe | svchost.exe | taskhostw.exe |
| 2026-04-08T06:25:06.293Z | TM-FS01 | SYSTEM | process | conhost.exe | cmd.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff |
| 2026-04-08T06:39:42.651Z | TM-DC01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T06:52:43.821Z | TM-SQL01 | SYSTEM | process | wsqmcons.exe | taskeng.exe | C:\\Windows\\System32\\wsqmcons.exe |
| 2026-04-08T07:06:39.899Z | TM-DC01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T07:20:36.519Z | TM-FS01 | SYSTEM | process | taskhostw.exe | svchost.exe | taskhostw.exe |
| 2026-04-08T07:31:28.991Z | TM-RDS01 | SYSTEM | process | taskhostw.exe | svchost.exe | taskhostw.exe |
| 2026-04-08T07:44:22.357Z | TM-SYNC01 | SYSTEM | process | wsqmcons.exe | taskeng.exe | C:\\Windows\\System32\\wsqmcons.exe |
| 2026-04-08T07:49:06.614Z | TM-SQL01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T08:02:42.499Z | TM-APP02 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T08:14:20.744Z | TM-SYNC01 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T08:23:00.486Z | TM-DC01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T08:31:45.830Z | TM-APP02 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T08:37:14.277Z | TM-RDS01 | SYSTEM | process | conhost.exe | cmd.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff |
| 2026-04-08T08:49:37.026Z | TM-SYNC01 | SYSTEM | process | taskhostw.exe | svchost.exe | taskhostw.exe |
| 2026-04-08T09:03:31.229Z | TM-SYNC01 | SYSTEM | process | conhost.exe | cmd.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff |
| 2026-04-08T09:14:22.474Z | TM-DC01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T09:19:46.711Z | TM-SQL01 | SYSTEM | process | taskhostw.exe | svchost.exe | taskhostw.exe |
| 2026-04-08T09:27:05.668Z | TM-SYNC01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T09:37:52.717Z | TM-RDS01 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T09:51:32.244Z | TM-APP02 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T10:01:35.604Z | TM-RDS01 | SYSTEM | process | wsqmcons.exe | taskeng.exe | C:\\Windows\\System32\\wsqmcons.exe |
| 2026-04-08T10:10:30.399Z | TM-APP02 | svc\_docimg | process | IKIngest.exe | IKService.exe | "C:\\Program Files\\ImageKeep\\IKIngest.exe" /queue ownerdocs |
| 2026-04-08T10:15:28.310Z | TM-SQL01 | SYSTEM | process | conhost.exe | cmd.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff |
| 2026-04-08T10:16:09.431Z | TM-APP02 | svc\_docimg | process | 7z.exe | IKService.exe | "C:\\Program Files\\ImageKeep\\bin\\7z.exe" a -tzip D:\\ImageKeep\\out\\lockbox\_20260408.zip D:\\ImageKeep\\out\\20260408\\\*.tif |
| 2026-04-08T10:21:48.415Z | TM-APP02 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T10:22:03.984Z | TM-APP02 | svc\_docimg | process | psftp.exe | IKService.exe | psftp.exe -b D:\\ImageKeep\\bat\\lockbox\_put.txt 192.0.2.40 |
| 2026-04-08T10:32:05.395Z | TM-SYNC01 | SYSTEM | process | taskhostw.exe | svchost.exe | taskhostw.exe |
| 2026-04-08T10:36:06.943Z | TM-APP02 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T10:50:27.767Z | TM-SQL01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T11:01:16.022Z | TM-SYNC01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T11:13:50.605Z | TM-DC01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T11:18:30.707Z | TM-SQL01 | SYSTEM | process | conhost.exe | cmd.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff |
| 2026-04-08T11:25:07.010Z | TM-FS01 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T11:38:56.438Z | TM-RDS01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T11:45:55.812Z | TM-SYNC01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T11:58:57.306Z | TM-RDS01 | SYSTEM | process | svchost.exe | services.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p |
| 2026-04-08T12:11:27.119Z | TM-RDS01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T12:13:48.191Z | TM-WS0231 | tm0231 | process | EXCEL.EXE | explorer.exe | "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE" /dde |
| 2026-04-08T12:15:56.973Z | TM-RDS01 | tm0156 | process | OUTLOOK.EXE | explorer.exe | "C:\\Program Files\\Microsoft Office\\root\\Office16\\OUTLOOK.EXE" |
| 2026-04-08T12:21:00.823Z | TM-RDS01 | SYSTEM | process | wsqmcons.exe | taskeng.exe | C:\\Windows\\System32\\wsqmcons.exe |
| 2026-04-08T12:21:22.173Z | TM-RDS01 | tm0229 | process | OUTLOOK.EXE | explorer.exe | "C:\\Program Files\\Microsoft Office\\root\\Office16\\OUTLOOK.EXE" |
| 2026-04-08T12:24:24.556Z | TM-RDS01 | tm0134 | process | chrome.exe | explorer.exe | "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" |
| 2026-04-08T12:34:00.022Z | TM-SYNC01 | SYSTEM | process | powershell.exe | taskeng.exe | powershell.exe -NoProfile -File C:\\Scripts\\disk\_check.ps1 |
| 2026-04-08T12:36:49.688Z | TM-RDS01 | tm0124 | process | AcroRd32.exe | explorer.exe | "C:\\Program Files\\Adobe\\AcroRd32.exe" |
| 2026-04-08T12:38:24.575Z | TM-WS0231 | tm0231 | process | OUTLOOK.EXE | explorer.exe | "C:\\Program Files\\Microsoft Office\\root\\Office16\\OUTLOOK.EXE" |
| 2026-04-08T12:39:50.302Z | TM-RDS01 | SYSTEM | process | MpCmdRun.exe | svchost.exe | MpCmdRun.exe SignatureUpdate |
| 2026-04-08T12:41:03.788Z | TM-RDS01 | tm0181 | process | EXCEL.EXE | explorer.exe | "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE" /dde |

… (5,171 more rows in the original file)

## 07\_harrierxdr\_alerts.json

[Open the file](inputs/07_harrierxdr_alerts.json) · JSON data, 3 KB

```
{
 "tenant": "twelvemile",
 "exported": "2026-04-29T20:41:07Z",
 "exported_by": "dhawkins",
 "filter": "created >= 2026-04-08",
 "alerts": [
  {
   "alert_id": "HX-20871",
   "created_utc": "2026-04-08T15:22:09Z",
   "host": "TM-WS0231",
   "user": "tm0231",
   "severity": "Low",
   "rule": "Browser extension installed outside policy",
   "description": "Chrome extension sideloaded",
   "status": "Closed - Benign",
   "closed_by": "dhawkins",
   "closed_utc": "2026-04-08T16:03:00Z",
   "analyst_comment": "PDF toolbar, removed"
  },
  {
   "alert_id": "HX-20884",
   "created_utc": "2026-04-10T10:17:02Z",
   "host": "TM-APP02",
   "user": "svc_docimg",
   "severity": "Low",
   "rule": "Archive utility run by service account",
   "description": "7z.exe spawned by IKService.exe",
   "status": "Closed - Benign",
   "closed_by": "dhawkins",
   "closed_utc": "2026-04-10T13:30:00Z",
   "analyst_comment": "ImageKeep lockbox job, normal"
  },
  {
   "alert_id": "HX-20902",
   "created_utc": "2026-04-13T20:40:51Z",
   "host": "TM-SQL01",
   "user": "SYSTEM",
   "severity": "Medium",
   "rule": "PowerShell with encoded command",
   "description": "Encoded command launched by SQL Agent",
   "status": "Closed - Benign",
   "closed_by": "dhawkins",
   "closed_utc": "2026-04-13T21:25:00Z",
   "analyst_comment": "SQL maintenance plan"
  },
  {
   "alert_id": "HX-20917",
   "created_utc": "2026-04-15T06:29:03Z",
   "host": "TM-APP02",
   "user": "svc_docimg",
   "severity": "Medium",
   "rule": "Remote access tool installed as service",
   "description": "AnyDesk.exe installed silently with autostart by svc_docimg",
   "status": "Closed - Benign",
   "closed_by": "dhawkins",
   "closed_utc": "2026-04-15T13:12:40Z",
   "analyst_comment": "AnyDesk = ImageKeep vendor support. Known. Closing."
  },
  {
   "alert_id": "HX-20931",
   "created_utc": "2026-04-16T22:16:40Z",
   "host": "TM-APP02",
   "user": "svc_docimg",
   "severity": "Low",
   "rule": "Archive utility run by service account",
   "description": "7z.exe spawned by IKService.exe",
   "status": "Closed - Benign",
   "closed_by": "dhawkins",
   "closed_utc": "2026-04-17T13:05:00Z",
   "analyst_comment": "ImageKeep lockbox job, normal"
  },
  {
   "alert_id": "HX-20940",
   "created_utc": "2026-04-20T16:02:15Z",
   "host": "TM-RDS01",
   "user": "tm0187",
   "severity": "Low",
   "rule": "Macro-enabled document opened from internet zone",
   "description": "XLSM from client portal",
   "status": "Closed - Benign",
   "closed_by": "dhawkins",
   "closed_utc": "2026-04-20T16:40:00Z",
   "analyst_comment": "Client JIB template"
  },
  {
   "alert_id": "HX-20958",
   "created_utc": "2026-04-22T04:33:12Z",
   "host": "TM-APP02",
   "user": "svc_docimg",
   "severity": "High",
   "rule": "Renamed archive utility, bulk read of remote share",
   "description": "dism.exe (original name 7z.exe) read 462 files from \\\\TM-FS01\\HR",
   "status": "Closed - Confirmed malicious",
   "closed_by": "dhawkins",
   "closed_utc": "2026-04-22T12:44:00Z",
   "analyst_comment": "Incident. See INC-2026-0422"
  }
 ]
}
```

## 08\_TM-APP02\_mft\_usn\_extract.csv

[Open the file](inputs/08_TM-APP02_mft_usn_extract.csv) · CSV table, 28 KB

| entry | path | size\_bytes | fn\_created\_utc | si\_created\_utc | last\_write\_utc | usn\_delete\_utc | in\_use |
|---|---|---|---|---|---|---|---|
| 41200 | C:\\ProgramData\\Package Cache\\2ac678\\setup.log | 603327 | 2021-06-15 20:02:00 | 2021-06-15 20:02:00 | 2021-06-15 20:02:00 |   | Y |
| 41203 | C:\\ProgramData\\ImageKeep\\4deaf7\\state.dat | 848837 | 2021-06-19 00:02:00 | 2021-06-19 00:02:00 | 2021-06-19 00:02:00 |   | Y |
| 41206 | C:\\ProgramData\\ImageKeep\\152c3b\\cfg.xml | 387195 | 2021-07-13 09:02:00 | 2021-07-13 09:02:00 | 2021-07-13 09:02:00 |   | Y |
| 41209 | C:\\ProgramData\\HarrierXDR\\6b88ba\\index.db | 644343 | 2021-07-22 00:02:00 | 2021-07-22 00:02:00 | 2021-07-22 00:02:00 |   | Y |
| 41212 | C:\\ProgramData\\HarrierXDR\\449e1e\\cfg.xml | 824782 | 2021-08-23 12:02:00 | 2021-08-23 12:02:00 | 2021-08-23 12:02:00 |   | Y |
| 41215 | C:\\ProgramData\\ImageKeep\\205afe\\cfg.xml | 570125 | 2021-08-24 06:02:00 | 2021-08-24 06:02:00 | 2021-08-24 06:02:00 |   | Y |
| 41218 | C:\\ProgramData\\Package Cache\\8b75e9\\state.dat | 607844 | 2021-09-03 05:02:00 | 2021-09-03 05:02:00 | 2021-09-03 05:02:00 |   | Y |
| 41221 | C:\\ProgramData\\Package Cache\\29cda3\\cfg.xml | 293312 | 2021-09-15 19:02:00 | 2021-09-15 19:02:00 | 2021-09-15 19:02:00 |   | Y |
| 41224 | C:\\ProgramData\\ImageKeep\\759baf\\setup.log | 477594 | 2021-10-05 00:02:00 | 2021-10-05 00:02:00 | 2021-10-05 00:02:00 |   | Y |
| 41227 | C:\\ProgramData\\Package Cache\\77eb89\\state.dat | 503087 | 2021-10-28 01:02:00 | 2021-10-28 01:02:00 | 2021-10-28 01:02:00 |   | Y |
| 41230 | C:\\ProgramData\\Package Cache\\2a9cbf\\setup.log | 167431 | 2021-11-21 23:02:00 | 2021-11-21 23:02:00 | 2021-11-21 23:02:00 |   | Y |
| 41233 | C:\\ProgramData\\HarrierXDR\\2d9f1c\\index.db | 398004 | 2021-11-22 18:02:00 | 2021-11-22 18:02:00 | 2021-11-22 18:02:00 |   | Y |
| 41236 | C:\\ProgramData\\Microsoft\\4eeb06\\index.db | 175044 | 2021-11-24 03:02:00 | 2021-11-24 03:02:00 | 2021-11-24 03:02:00 |   | Y |
| 41239 | C:\\ProgramData\\ImageKeep\\3e60ca\\setup.log | 11513 | 2022-01-25 19:02:00 | 2022-01-25 19:02:00 | 2022-01-25 19:02:00 |   | Y |
| 41242 | C:\\ProgramData\\Package Cache\\1f7f2e\\setup.log | 51009 | 2022-01-26 15:02:00 | 2022-01-26 15:02:00 | 2022-01-26 15:02:00 |   | Y |
| 41245 | C:\\ProgramData\\ImageKeep\\86b48e\\state.dat | 507137 | 2022-01-28 22:02:00 | 2022-01-28 22:02:00 | 2022-01-28 22:02:00 |   | Y |
| 41248 | C:\\ProgramData\\Microsoft\\453390\\setup.log | 545020 | 2022-02-01 18:02:00 | 2022-02-01 18:02:00 | 2022-02-01 18:02:00 |   | Y |
| 41251 | C:\\ProgramData\\HarrierXDR\\88e872\\cfg.xml | 465420 | 2022-02-11 02:02:00 | 2022-02-11 02:02:00 | 2022-02-11 02:02:00 |   | Y |
| 41254 | C:\\ProgramData\\ImageKeep\\7e080a\\index.db | 276264 | 2022-03-23 03:02:00 | 2022-03-23 03:02:00 | 2022-03-23 03:02:00 |   | Y |
| 41257 | C:\\ProgramData\\HarrierXDR\\47bfcc\\setup.log | 129810 | 2022-04-10 04:02:00 | 2022-04-10 04:02:00 | 2022-04-10 04:02:00 |   | Y |
| 41260 | C:\\ProgramData\\ImageKeep\\2f6e0e\\setup.log | 862987 | 2022-04-19 01:02:00 | 2022-04-19 01:02:00 | 2022-04-19 01:02:00 |   | Y |
| 41263 | C:\\ProgramData\\HarrierXDR\\421d1f\\cfg.xml | 360979 | 2022-04-25 02:02:00 | 2022-04-25 02:02:00 | 2022-04-25 02:02:00 |   | Y |
| 41266 | C:\\ProgramData\\HarrierXDR\\29f76b\\state.dat | 65125 | 2022-05-12 05:02:00 | 2022-05-12 05:02:00 | 2022-05-12 05:02:00 |   | Y |
| 41269 | C:\\ProgramData\\Package Cache\\265ae0\\state.dat | 33901 | 2022-05-15 21:02:00 | 2022-05-15 21:02:00 | 2022-05-15 21:02:00 |   | Y |
| 41272 | C:\\ProgramData\\Microsoft\\506b05\\index.db | 440467 | 2022-05-18 00:02:00 | 2022-05-18 00:02:00 | 2022-05-18 00:02:00 |   | Y |
| 41275 | C:\\ProgramData\\ImageKeep\\7275d3\\setup.log | 186041 | 2022-06-05 11:02:00 | 2022-06-05 11:02:00 | 2022-06-05 11:02:00 |   | Y |
| 41278 | C:\\ProgramData\\ImageKeep\\4f72f8\\state.dat | 859057 | 2022-06-11 21:02:00 | 2022-06-11 21:02:00 | 2022-06-11 21:02:00 |   | Y |
| 41281 | C:\\ProgramData\\Microsoft\\7db31b\\cfg.xml | 115474 | 2022-06-22 21:02:00 | 2022-06-22 21:02:00 | 2022-06-22 21:02:00 |   | Y |
| 41284 | C:\\ProgramData\\Package Cache\\21a466\\state.dat | 790552 | 2022-06-29 21:02:00 | 2022-06-29 21:02:00 | 2022-06-29 21:02:00 |   | Y |
| 41287 | C:\\ProgramData\\Package Cache\\6e398a\\state.dat | 329345 | 2022-07-20 09:02:00 | 2022-07-20 09:02:00 | 2022-07-20 09:02:00 |   | Y |
| 41290 | C:\\ProgramData\\Microsoft\\764e6a\\cfg.xml | 842554 | 2022-08-31 06:02:00 | 2022-08-31 06:02:00 | 2022-08-31 06:02:00 |   | Y |
| 41293 | C:\\ProgramData\\ImageKeep\\435e76\\setup.log | 295919 | 2022-09-07 23:02:00 | 2022-09-07 23:02:00 | 2022-09-07 23:02:00 |   | Y |
| 41296 | C:\\ProgramData\\ImageKeep\\16a3eb\\cfg.xml | 896401 | 2022-09-08 09:02:00 | 2022-09-08 09:02:00 | 2022-09-08 09:02:00 |   | Y |
| 41299 | C:\\ProgramData\\HarrierXDR\\55d3fc\\index.db | 865172 | 2022-09-09 22:02:00 | 2022-09-09 22:02:00 | 2022-09-09 22:02:00 |   | Y |
| 41302 | C:\\ProgramData\\Microsoft\\927cd0\\index.db | 325644 | 2022-10-15 01:02:00 | 2022-10-15 01:02:00 | 2022-10-15 01:02:00 |   | Y |
| 41305 | C:\\ProgramData\\Package Cache\\5e16ba\\state.dat | 68974 | 2022-11-17 15:02:00 | 2022-11-17 15:02:00 | 2022-11-17 15:02:00 |   | Y |
| 41308 | C:\\ProgramData\\HarrierXDR\\7ecc99\\index.db | 268109 | 2022-11-20 02:02:00 | 2022-11-20 02:02:00 | 2022-11-20 02:02:00 |   | Y |
| 41311 | C:\\ProgramData\\HarrierXDR\\307531\\state.dat | 204049 | 2022-11-26 05:02:00 | 2022-11-26 05:02:00 | 2022-11-26 05:02:00 |   | Y |
| 41314 | C:\\ProgramData\\Package Cache\\12c5b4\\state.dat | 276985 | 2022-12-02 18:02:00 | 2022-12-02 18:02:00 | 2022-12-02 18:02:00 |   | Y |
| 41317 | C:\\ProgramData\\ImageKeep\\6b5584\\setup.log | 371184 | 2022-12-20 08:02:00 | 2022-12-20 08:02:00 | 2022-12-20 08:02:00 |   | Y |
| 41320 | C:\\ProgramData\\Microsoft\\67cc0a\\index.db | 117068 | 2022-12-22 02:02:00 | 2022-12-22 02:02:00 | 2022-12-22 02:02:00 |   | Y |
| 41323 | C:\\ProgramData\\Package Cache\\7433a6\\index.db | 731691 | 2022-12-23 14:02:00 | 2022-12-23 14:02:00 | 2022-12-23 14:02:00 |   | Y |
| 41326 | C:\\ProgramData\\ImageKeep\\7bf3b3\\cfg.xml | 550621 | 2023-01-03 14:02:00 | 2023-01-03 14:02:00 | 2023-01-03 14:02:00 |   | Y |
| 41329 | C:\\ProgramData\\HarrierXDR\\9738e2\\index.db | 278042 | 2023-01-07 07:02:00 | 2023-01-07 07:02:00 | 2023-01-07 07:02:00 |   | Y |
| 41332 | C:\\ProgramData\\HarrierXDR\\115080\\index.db | 60638 | 2023-01-09 20:02:00 | 2023-01-09 20:02:00 | 2023-01-09 20:02:00 |   | Y |
| 41335 | C:\\ProgramData\\Microsoft\\4cd261\\cfg.xml | 421500 | 2023-02-18 01:02:00 | 2023-02-18 01:02:00 | 2023-02-18 01:02:00 |   | Y |
| 41338 | C:\\ProgramData\\Microsoft\\7e0d7f\\state.dat | 100183 | 2023-02-23 00:02:00 | 2023-02-23 00:02:00 | 2023-02-23 00:02:00 |   | Y |
| 41341 | C:\\ProgramData\\ImageKeep\\137ae5\\index.db | 720455 | 2023-02-24 21:02:00 | 2023-02-24 21:02:00 | 2023-02-24 21:02:00 |   | Y |
| 41344 | C:\\ProgramData\\Microsoft\\93a6ac\\state.dat | 662729 | 2023-02-27 16:02:00 | 2023-02-27 16:02:00 | 2023-02-27 16:02:00 |   | Y |
| 41347 | C:\\ProgramData\\HarrierXDR\\911939\\index.db | 685454 | 2023-03-02 05:02:00 | 2023-03-02 05:02:00 | 2023-03-02 05:02:00 |   | Y |
| 41350 | C:\\ProgramData\\Microsoft\\76fd22\\cfg.xml | 761713 | 2023-03-22 07:02:00 | 2023-03-22 07:02:00 | 2023-03-22 07:02:00 |   | Y |
| 41353 | C:\\ProgramData\\ImageKeep\\4b9ab8\\cfg.xml | 341073 | 2023-03-29 16:02:00 | 2023-03-29 16:02:00 | 2023-03-29 16:02:00 |   | Y |
| 41356 | C:\\ProgramData\\Package Cache\\102e42\\cfg.xml | 648918 | 2023-03-30 03:02:00 | 2023-03-30 03:02:00 | 2023-03-30 03:02:00 |   | Y |
| 41359 | C:\\ProgramData\\ImageKeep\\21d4e1\\index.db | 660866 | 2023-04-14 23:02:00 | 2023-04-14 23:02:00 | 2023-04-14 23:02:00 |   | Y |
| 41362 | C:\\ProgramData\\Package Cache\\7f28f7\\setup.log | 639851 | 2023-04-18 00:02:00 | 2023-04-18 00:02:00 | 2023-04-18 00:02:00 |   | Y |
| 41365 | C:\\ProgramData\\Microsoft\\9697ad\\state.dat | 743331 | 2023-04-20 02:02:00 | 2023-04-20 02:02:00 | 2023-04-20 02:02:00 |   | Y |
| 41368 | C:\\ProgramData\\Microsoft\\51d759\\setup.log | 598677 | 2023-04-23 23:02:00 | 2023-04-23 23:02:00 | 2023-04-23 23:02:00 |   | Y |
| 41371 | C:\\ProgramData\\HarrierXDR\\49bcf0\\index.db | 435608 | 2023-05-01 03:02:00 | 2023-05-01 03:02:00 | 2023-05-01 03:02:00 |   | Y |
| 41374 | C:\\ProgramData\\ImageKeep\\9602f2\\state.dat | 572427 | 2023-05-15 19:02:00 | 2023-05-15 19:02:00 | 2023-05-15 19:02:00 |   | Y |

… (179 more rows in the original file)

## 09\_BDS-26-0177\_owner\_data\_index.xlsx

[Open the file](inputs/09_BDS-26-0177_owner_data_index.xlsx) · Excel workbook, 1.2 MB

**Sheet: Read me**

- Bistineau Discovery Services - Data mining results
- Project BDS-26-0177   Client: Twelve Mile Owner Services, LLC   Delivered May 5, 2026
- Source: live copy of TM-FS01 D:\\Shares\\Owner, D:\\Shares\\ClientRev\\1099 and D:\\Shares\\HR\\Personnel taken April 29, 2026, 18:30. Other folders were not in scope.
- Files: one row per file. created\_ct is the file-system created time on TM-FS01, Central time.
- Parties: one row per owner\_ref (or employee number). An owner\_ref belongs to one client. The same person can hold several.
- subject\_key: our resolved identity. One key is one real person or entity, matched on TIN, or on name and address where the TIN is cut to four digits.
- Hits: one row per party per file. tin\_form and bank\_form give what is legible in that file: Full, Last4 or None. bank\_form Full means routing and account number together.
- tin\_type: SSN or EIN, resolved from the party record. Some trusts and estates report under a person's SSN.
- Exceptions: files we could not read. They have no rows in Files or Hits.
- Names, addresses and the numbers themselves are withheld from this copy. The full set is on the encrypted drive held by the General Counsel.

**Sheet: Files**

| file\_id | path | ext | size\_kb | created\_ct |
|---|---|---|---|---|
| F19263 | ClientRev\\1099\\TY2023\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2023\_01.csv | csv | 95 | 2024-01-19 11:46 |
| F19264 | ClientRev\\1099\\TY2023\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2023\_02.csv | csv | 119 | 2024-02-05 17:40 |
| F19265 | ClientRev\\1099\\TY2023\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2023\_03.csv | csv | 115 | 2024-01-25 12:36 |
| F19266 | ClientRev\\1099\\TY2023\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2023\_04.csv | csv | 134 | 2024-01-19 09:50 |
| F19267 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch01.pdf | pdf | 54870 | 2024-01-17 09:17 |
| F19268 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch02.pdf | pdf | 54565 | 2024-01-23 07:58 |
| F19269 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch03.pdf | pdf | 62739 | 2024-01-17 12:29 |
| F19270 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch04.pdf | pdf | 53299 | 2024-01-30 11:51 |
| F19271 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch05.pdf | pdf | 63999 | 2024-02-02 17:37 |
| F19272 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch06.pdf | pdf | 67159 | 2024-01-19 13:15 |
| F19273 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch07.pdf | pdf | 75827 | 2024-02-09 10:58 |
| F19274 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch08.pdf | pdf | 58592 | 2024-01-17 07:21 |
| F19275 | ClientRev\\1099\\TY2023\\CMR\\recipient\_copies\\CMR\_CopyB\_batch09.pdf | pdf | 58867 | 2024-01-15 12:05 |
| F19276 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch01.pdf | pdf | 74456 | 2024-01-16 15:31 |
| F19277 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch02.pdf | pdf | 54282 | 2024-02-02 17:29 |
| F19278 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch03.pdf | pdf | 50927 | 2024-01-15 10:24 |
| F19279 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch04.pdf | pdf | 85750 | 2024-01-26 13:01 |
| F19280 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch05.pdf | pdf | 62559 | 2024-01-23 10:23 |
| F19281 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch06.pdf | pdf | 63849 | 2024-01-31 12:33 |
| F19282 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch07.pdf | pdf | 56865 | 2024-01-17 09:32 |
| F19283 | ClientRev\\1099\\TY2023\\SFE\\recipient\_copies\\SFE\_CopyB\_batch08.pdf | pdf | 59243 | 2024-01-19 16:39 |
| F19284 | ClientRev\\1099\\TY2024\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2024\_01.csv | csv | 124 | 2025-01-24 08:56 |
| F19285 | ClientRev\\1099\\TY2024\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2024\_02.csv | csv | 150 | 2025-01-31 08:37 |
| F19286 | ClientRev\\1099\\TY2024\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2024\_03.csv | csv | 107 | 2025-02-04 11:41 |
| F19287 | ClientRev\\1099\\TY2024\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2024\_04.csv | csv | 145 | 2025-01-17 10:12 |
| F19288 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch01.pdf | pdf | 71645 | 2025-01-16 10:12 |
| F19289 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch02.pdf | pdf | 57194 | 2025-02-07 12:16 |
| F19290 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch03.pdf | pdf | 61566 | 2025-01-23 12:31 |
| F19291 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch04.pdf | pdf | 69500 | 2025-01-17 09:49 |
| F19292 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch05.pdf | pdf | 63491 | 2025-01-24 15:56 |
| F19293 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch06.pdf | pdf | 40297 | 2025-01-27 08:09 |
| F19294 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch07.pdf | pdf | 66092 | 2025-01-17 09:06 |
| F19295 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch08.pdf | pdf | 56020 | 2025-01-17 09:32 |
| F19296 | ClientRev\\1099\\TY2024\\CMR\\recipient\_copies\\CMR\_CopyB\_batch09.pdf | pdf | 55859 | 2025-01-31 12:40 |
| F19297 | ClientRev\\1099\\TY2024\\RCX\\IRS\_upload\\RCX\_1099MISC\_TY2024\_01.csv | csv | 100 | 2025-01-17 09:31 |
| F19298 | ClientRev\\1099\\TY2024\\RCX\\IRS\_upload\\RCX\_1099MISC\_TY2024\_02.csv | csv | 150 | 2025-01-24 08:09 |
| F19299 | ClientRev\\1099\\TY2024\\RCX\\IRS\_upload\\RCX\_1099MISC\_TY2024\_03.csv | csv | 151 | 2025-02-07 15:06 |
| F19300 | ClientRev\\1099\\TY2024\\RCX\\IRS\_upload\\RCX\_1099MISC\_TY2024\_04.csv | csv | 155 | 2025-01-24 14:59 |
| F19301 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch01.pdf | pdf | 72365 | 2025-01-23 08:52 |
| F19302 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch02.pdf | pdf | 51952 | 2025-01-31 09:56 |
| F19303 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch03.pdf | pdf | 59137 | 2025-01-28 10:51 |
| F19304 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch04.pdf | pdf | 56612 | 2025-01-31 10:43 |
| F19305 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch05.pdf | pdf | 69687 | 2025-01-15 12:13 |
| F19306 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch06.pdf | pdf | 54098 | 2025-01-31 16:49 |
| F19307 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch07.pdf | pdf | 55325 | 2025-01-28 11:31 |
| F19308 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch08.pdf | pdf | 50225 | 2025-01-31 16:40 |
| F19309 | ClientRev\\1099\\TY2024\\RCX\\recipient\_copies\\RCX\_CopyB\_batch09.pdf | pdf | 67623 | 2025-01-20 15:13 |
| F19310 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch01.pdf | pdf | 47817 | 2025-01-29 10:33 |
| F19311 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch02.pdf | pdf | 64026 | 2025-01-16 13:00 |
| F19312 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch03.pdf | pdf | 72352 | 2025-02-07 16:58 |
| F19313 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch04.pdf | pdf | 55051 | 2025-01-24 09:14 |
| F19314 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch05.pdf | pdf | 56207 | 2025-01-24 17:53 |
| F19315 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch06.pdf | pdf | 69990 | 2025-01-24 12:13 |
| F19316 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch07.pdf | pdf | 64815 | 2025-01-16 07:03 |
| F19317 | ClientRev\\1099\\TY2024\\SFE\\recipient\_copies\\SFE\_CopyB\_batch08.pdf | pdf | 73703 | 2025-02-03 12:25 |
| F19318 | ClientRev\\1099\\TY2025\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2025\_01.csv | csv | 136 | 2026-02-04 07:57 |
| F19319 | ClientRev\\1099\\TY2025\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2025\_02.csv | csv | 100 | 2026-02-04 09:43 |
| F19320 | ClientRev\\1099\\TY2025\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2025\_03.csv | csv | 111 | 2026-01-15 15:46 |
| F19321 | ClientRev\\1099\\TY2025\\CMR\\IRS\_upload\\CMR\_1099MISC\_TY2025\_04.csv | csv | 135 | 2026-01-26 07:42 |

… (9,748 more rows in the original file)

**Sheet: Parties**

| owner\_ref | subject\_key | subject\_type | client | state |
|---|---|---|---|---|
| BRO-100250 | K94WXJG | Individual | BRO | LA |
| BRO-100268 | KF644JD | Individual | BRO | LA |
| BRO-100291 | CGXCK5Q | Individual | BRO | TX |
| BRO-100395 | 768TRXH | Individual | BRO | LA |
| BRO-100404 | NDYZBJZ | Individual | BRO | LA |
| BRO-100417 | E7H7BAM | Individual | BRO | LA |
| BRO-100457 | 375TD7S | Individual | BRO | TX |
| BRO-100471 | JGK5GJA | Individual | BRO | LA |
| BRO-100475 | TQ994KA | Company | BRO | LA |
| BRO-100532 | HXTPD9T | Individual | BRO | TX |
| BRO-100545 | MN7XMTC | Company | BRO | LA |
| BRO-100605 | VBQXQX3 | Individual | BRO | AR |
| BRO-100661 | MSDYYED | Individual | BRO | TX |
| BRO-100736 | AQD6Y3T | Individual | BRO | NM |
| BRO-100764 | BF2WABH | Individual | BRO | LA |
| BRO-100816 | N536Y47 | Individual | BRO | LA |
| BRO-100842 | QSRPJNY | Company | BRO | MS |
| BRO-100853 | 7TCRJZM | Individual | BRO | LA |
| BRO-100933 | X46G36P | Individual | BRO | TX |
| BRO-101034 | REJM6VM | Company | BRO | LA |
| BRO-101049 | 9YKRE8P | Individual | BRO | TX |
| BRO-101123 | KP3CKPQ | Individual | BRO | LA |
| BRO-101137 | SE2R4Q5 | Individual | BRO | AR |
| BRO-101155 | 2VZEHQ2 | Individual | BRO | LA |
| BRO-101226 | HGYEHMQ | Individual | BRO | MS |
| BRO-101257 | 2SVMWC7 | Individual | BRO | OK |
| BRO-101277 | SNNCETT | Individual | BRO | LA |
| BRO-101352 | M3RKAAB | Company | BRO | LA |
| BRO-101370 | 2MRZSCD | Individual | BRO | LA |
| BRO-101371 | FGAX97C | Individual | BRO | TX |
| BRO-101507 | ZY657W3 | Individual | BRO | CO |
| BRO-101574 | AZZBYR5 | Individual | BRO | LA |
| BRO-101584 | 2YA6636 | Company | BRO | TX |
| BRO-101629 | 2YB4P7K | Individual | BRO | LA |
| BRO-101745 | SMQ4FAV | Individual | BRO | CA |
| BRO-101747 | 6R52KRS | Individual | BRO | LA |
| BRO-101775 | 266TNWW | Company | BRO | LA |
| BRO-101829 | A879DR9 | Individual | BRO | TX |
| BRO-101880 | FA3ZY4J | Individual | BRO | AR |
| BRO-101932 | 5Z8ET96 | Individual | BRO | TX |
| BRO-101949 | Q4A7CGF | Individual | BRO | LA |
| BRO-101994 | WQB24M7 | Individual | BRO | CO |
| BRO-102017 | Q57FG8C | Individual | BRO | LA |
| BRO-102225 | 9SY3SDF | Individual | BRO | TX |
| BRO-102262 | F7K2H2E | Trust | BRO | LA |
| BRO-102310 | E9F6DCM | Individual | BRO | LA |
| BRO-102346 | 2NB2CNH | Individual | BRO | LA |
| BRO-102350 | CQ2MMVJ | Individual | BRO | MS |
| BRO-102416 | GPPFSHY | Trust | BRO | LA |
| BRO-102441 | 8GR8QYY | Individual | BRO | TX |
| BRO-102504 | M2M3GDV | Individual | BRO | LA |
| BRO-102553 | EGE933K | Individual | BRO | LA |
| BRO-102565 | 8VYW3QQ | Individual | BRO | LA |
| BRO-102575 | 6YMYDG6 | Individual | BRO | TX |
| BRO-102627 | EPKGA9J | Individual | BRO | LA |
| BRO-102635 | XNV8WSJ | Individual | BRO | MS |
| BRO-102677 | 878X5AP | Individual | BRO | MS |
| BRO-102683 | VR5YFYT | Individual | BRO | LA |
| BRO-102713 | ZPF7DKZ | Individual | BRO | TX |

… (9,322 more rows in the original file)

**Sheet: Hits**

| file\_id | owner\_ref | tin\_type | tin\_form | bank\_form |
|---|---|---|---|---|
| F10001 | KGP-123242 | SSN | Full | Full |
| F10002 | SFE-184687 | SSN | Full | Full |
| F10003 | RCX-116885 | EIN | Full | Full |
| F10004 | BRO-136948 | SSN | Full | Full |
| F10005 | SFE-166040 | SSN | Full | Full |
| F10006 | SFE-179820 | SSN | Full | Full |
| F10007 | SFE-158491 | SSN | Full | Full |
| F10008 | RCX-163703 | SSN | Full | Full |
| F10009 | SFE-156891 | SSN | Full | Full |
| F10010 | SFE-118341 | SSN | Full | Full |
| F10011 | SFE-102064 | SSN | Full | Full |
| F10012 | KGP-186058 | SSN | Full | Full |
| F10013 | BRO-149565 | SSN | Full | Full |
| F10014 | BRO-137372 | SSN | Full | Full |
| F10015 | SFE-163704 | EIN | Full | Full |
| F10016 | SFE-141467 | SSN | Full | Full |
| F10017 | KGP-141896 | EIN | Full | Full |
| F10018 | SFE-152623 | SSN | Full | Full |
| F10019 | SFE-157567 | SSN | Full | Full |
| F10020 | SFE-161139 | SSN | Full | Full |
| F10021 | RCX-136420 | EIN | Full | Full |
| F10022 | SFE-178010 | SSN | Full | Full |
| F10023 | RCX-118515 | SSN | Last4 | Full |
| F10024 | KGP-158220 | SSN | Full | Full |
| F10025 | BRO-157175 | EIN | Full | Full |
| F10026 | SFE-145728 | SSN | Full | Full |
| F10027 | BRO-175430 | SSN | Full | Full |
| F10028 | SFE-165332 | SSN | Full | Full |
| F10029 | SFE-106440 | SSN | Full | Full |
| F10030 | BRO-132341 | SSN | Full | Full |
| F10031 | SFE-169573 | SSN | Full | Full |
| F10032 | KGP-115940 | SSN | Full | Full |
| F10033 | RCX-132613 | SSN | Full | Full |
| F10034 | RCX-171329 | SSN | Full | Full |
| F10035 | SFE-159648 | SSN | Last4 | Full |
| F10036 | SFE-102231 | SSN | Full | Full |
| F10037 | SFE-108839 | SSN | Full | Full |
| F10038 | SFE-161044 | SSN | Full | Full |
| F10039 | KGP-156875 | SSN | Full | Full |
| F10040 | RCX-124042 | SSN | Last4 | Full |
| F10041 | BRO-178147 | EIN | Full | Full |
| F10042 | KGP-171877 | SSN | Last4 | Full |
| F10043 | KGP-132325 | SSN | Last4 | Full |
| F10044 | BRO-142935 | SSN | Full | Full |
| F10045 | RCX-185536 | SSN | Full | Full |
| F10046 | SFE-179053 | SSN | Full | Full |
| F10047 | RCX-108142 | EIN | Full | Full |
| F10048 | KGP-150468 | SSN | Last4 | Full |
| F10049 | RCX-160857 | SSN | Last4 | Full |
| F10050 | BRO-142797 | SSN | Full | Full |
| F10051 | RCX-128043 | EIN | Full | Full |
| F10052 | BRO-118754 | SSN | Full | Full |
| F10053 | RCX-139604 | SSN | Full | Full |
| F10054 | KGP-141926 | SSN | Full | Full |
| F10055 | SFE-116055 | SSN | Full | Full |
| F10056 | KGP-173398 | SSN | Full | Full |
| F10057 | BRO-144541 | SSN | Last4 | Full |
| F10058 | BRO-144455 | SSN | Full | Full |
| F10059 | BRO-151769 | SSN | Full | Full |

… (24,159 more rows in the original file)

**Sheet: Exceptions**

| path | size\_kb | created\_ct | reason |
|---|---|---|---|
| Owner\\ACH\_Enrollment\\BRO\\scan9519\_BRO.pdf | 466 | 2024-08-15 11:46 | Corrupt, will not render |
| Owner\\ACH\_Enrollment\\KGP\\scan9636\_KGP.pdf | 1858 | 2025-12-17 07:49 | Corrupt, will not render |
| Owner\\ACH\_Enrollment\\BRO\\scan3450\_BRO.pdf | 1749 | 2022-09-13 16:40 | Password-protected PDF, not opened |
| Owner\\ACH\_Enrollment\\SFE\\scan1294\_SFE.pdf | 1414 | 2020-10-02 12:41 | Password-protected PDF, not opened |
| Owner\\ACH\_Enrollment\\RCX\\scan8512\_RCX.pdf | 2098 | 2022-03-15 09:51 | Corrupt, will not render |
| Owner\\ACH\_Enrollment\\RCX\\scan5784\_RCX.pdf | 1120 | 2023-11-10 11:30 | Image quality too low to read TIN |
| Owner\\W9\_TIN\\BRO\\scan2206\_BRO.pdf | 1770 | 2021-11-03 13:36 | Password-protected PDF, not opened |
| Owner\\W9\_TIN\\RCX\\scan8011\_RCX.pdf | 2483 | 2022-05-13 17:38 | Corrupt, will not render |
| Owner\\W9\_TIN\\BRO\\scan2067\_BRO.pdf | 1621 | 2020-06-19 10:09 | Corrupt, will not render |
| Owner\\W9\_TIN\\SFE\\scan3475\_SFE.pdf | 2143 | 2021-07-16 12:03 | Corrupt, will not render |
| Owner\\W9\_TIN\\BRO\\scan6652\_BRO.pdf | 2119 | 2022-02-10 14:20 | Corrupt, will not render |
| Owner\\W9\_TIN\\BRO\\scan1245\_BRO.pdf | 1705 | 2021-10-15 17:27 | Corrupt, will not render |
| Owner\\W9\_TIN\\BRO\\scan7327\_BRO.pdf | 1494 | 2023-10-24 17:48 | Password-protected PDF, not opened |
| Owner\\W9\_TIN\\BRO\\scan2590\_BRO.pdf | 2033 | 2025-09-17 09:50 | Corrupt, will not render |
| Owner\\W9\_TIN\\SFE\\scan5544\_SFE.pdf | 2585 | 2020-01-17 10:48 | Image quality too low to read TIN |
| Owner\\DivisionOrders\\KGP\\scan2456\_KGP.pdf | 1205 | 2019-05-15 09:54 | Corrupt, will not render |
| Owner\\DivisionOrders\\SFE\\scan8398\_SFE.pdf | 1698 | 2025-05-30 16:32 | Corrupt, will not render |
| Owner\\DivisionOrders\\RCX\\scan4142\_RCX.pdf | 804 | 2024-11-04 12:28 | Corrupt, will not render |
| Owner\\DivisionOrders\\RCX\\scan1546\_RCX.pdf | 759 | 2020-07-10 17:02 | Password-protected PDF, not opened |
| Owner\\DivisionOrders\\SFE\\scan4793\_SFE.pdf | 1730 | 2022-08-12 08:01 | Image quality too low to read TIN |
| Owner\\DivisionOrders\\RCX\\scan9773\_RCX.pdf | 2029 | 2025-06-06 10:41 | Image quality too low to read TIN |
| Owner\\DivisionOrders\\BRO\\scan6882\_BRO.pdf | 1276 | 2023-04-21 09:03 | Corrupt, will not render |
| Owner\\DivisionOrders\\BRO\\scan8382\_BRO.pdf | 1378 | 2024-04-23 11:16 | Password-protected PDF, not opened |
| Owner\\DivisionOrders\\BRO\\scan4448\_BRO.pdf | 1338 | 2025-12-05 07:46 | Corrupt, will not render |
| Owner\\DivisionOrders\\KGP\\scan8159\_KGP.pdf | 1672 | 2023-02-17 12:01 | Corrupt, will not render |
| Owner\\DivisionOrders\\BRO\\scan2360\_BRO.pdf | 1508 | 2021-07-12 11:00 | Password-protected PDF, not opened |
| ClientRev\\1099\\TY2025\\KGP\\KGP\_TY2025\_ExtAcct\_transfer.zip | 48120 | 2026-02-03 10:41 | AES-256 encrypted archive, password not supplied. Contents unknown |

## 10\_Gulf\_Meridian\_information\_request\_2026-05-07.pdf

[Open the file](inputs/10_Gulf_Meridian_information_request_2026-05-07.pdf) · PDF, 3 KB

```
Claim GMS-CY-26-03381 information request
Page 1
Gulf Meridian Specialty Insurance Company
Cyber Claims, P.O. Box 5120, Baton Rouge, LA 70821
May 7, 2026
Twelve Mile Owner Services, LLC
Attn: Clyde Alvarado, Chief Financial Officer
P.O. Box 7716, Shreveport, LA 71137
Claim GMS-CY-26-03381. Policy CYB-7714092. Reported April 24, 2026.
We acknowledge your first notice. To complete our review we need your final investigation report by May 15, 2026.
The report will be read by our coverage team and by an independent forensic reviewer, who will compare it with the
exported evidence. Please make sure it answers the following.
1. When did unauthorized access first occur, and what is that date based on?
2. How was access obtained? Please separate what the evidence establishes from what is inferred.
3. Which systems and accounts were accessed or controlled by the intruder?
4. What data left the Insured's network, by what route, and how was that determined? Where the position is uncertain
for a data set, please say so and say why.
5. How many natural persons are affected, by state of residence and by the Insured's client, and what data elements
were exposed for each group?
6. When did the Insured, or any system or person acting for it, first have an indication of the intrusion?
7. Is the intrusion over? State the evidence and the date it runs to.
8. What evidence was not available or not examined?
Statements in the first notice
The first notice told us the following. Please confirm or correct each one in the report.
(a) An employee opened a phishing email on April 14, 2026 and the intruder used the password she entered to
connect to the VPN.
(b) The Insured first became aware of the intrusion on April 22, 2026.
(c) The intrusion was contained on April 22, 2026.
(d) Direct deposit and W-9 information for about 1,500 royalty owners was taken. Data of other kinds was not.
(e) Domain controllers were not affected.
Nothing in this letter waives any right under the policy.
Cyber Claims
Gulf Meridian Specialty Insurance Company
```

## 11\_phish\_hcarr\_20260414.eml

[Open the file](inputs/11_phish_hcarr_20260414.eml) · email, 1 KB

```
From: Owner Portal Support <support@twelvemile-ownerportal.com>
To: Heather Carr <hcarr@twelvemile-owner.com>
Date: Tue, 14 Apr 2026 14:43:58 +0000
Subject: Action required: owner portal password expiry

Your Owner Portal password expires today.

To keep access to division order and payment records, confirm your current network password before 5:00 PM.

Confirm now: https://twelvemile-ownerportal.com/renew?u=hcarr

Owner Portal Support
This mailbox is not monitored.
```
