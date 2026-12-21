# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DE-11\_Technical\_Summary\_Template.docx

[Open the file](inputs/DE-11_Technical_Summary_Template.docx) · Word document, 38 KB

**Technical Summary of Findings**

| Report no.         | \[EFE file no.\]-DE1     |
|--------------------|--------------------------|
| Date               | \[ \]                    |
| Client             | \[ \]                    |
| Matter             | \[ \]                    |
| Evidence item      | \[ \]                    |
| Examined by        | \[ \]                    |
| Report prepared by | \[ \]                    |
| Technical review   | \[Name\]. Review pending |

#### 1. Summary of findings

*\[Answer the client's questions here, in plain language, before any method. Must stand alone on page one.\]*

#### 2. Request and scope

*\[Who asked, what was asked, limits on the examination or on reporting.\]*

#### 3. Evidence examined

*\[Device and records relied on. Identifiers, dates received, condition, custody in a sentence or two.\]*

#### 4. Examination

*\[Extraction, tools and versions, hash verification, how results were checked. Enough for another examiner to repeat the work.\]*

#### 5. Findings

*\[In the order of the questions asked. Cite the source record for each fact. Keep what the data record apart from what we conclude from them. Local time in the text, UTC in Exhibit A.\]*

#### 6. Limitations

*\[Specific to this examination. No stock paragraphs.\]*

#### Signatures

[TABLE]

This report is based on the information available on its date. Eastbench will supplement it if further information is received.

#### Exhibit A. Timeline of device activity

*\[Events that bear on the findings, not the full export.\]*

| **Local time** | **UTC** | **Event** | **Source record** |
|----------------|---------|-----------|-------------------|
|                |         |           |                   |

## EFE-26-0417\_E01\_Exam\_Notes\_MT.docx

[Open the file](inputs/EFE-26-0417_E01_Exam_Notes_MT.docx) · Word document, 38 KB

#### Examination notes: EFE-26-0417, item E-01

Examiner: M. Thompson (MT). 06/11/2026 to 07/10/2026. Device times below are UTC (Z) as the tools show them. MDT = Z minus 6. TL numbers are items in the timeline export.

| **Date** | **Note**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 06/11    | Collected from J. Griffin at Tri-Basin yard. See intake form. Clock checked vs time.gov, no offset.                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 06/12    | FFS extraction, AFU with passcode. Completed. Hash verified on copy. See log.                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 06/15    | Processed in PA and iLEAPP. Hash good before start. PA does not parse all Biome streams on this iOS, so backlight, lock, in-focus, text input and notification records are from iLEAPP. Calls, messages, photos, audio route from PA.                                                                                                                                                                                                                                                                                             |
| 06/16    | Retention OK. Biome streams go back to 05/16. routined Cache.sqlite back to 06/05. Full coverage of window in both, no gaps in any stream used.                                                                                                                                                                                                                                                                                                                                                                                   |
| 06/17    | sms.db, CallHistory.storedata opened by hand in DB Browser. All 6 messages and 4 calls in window match PA field for field. Spot checked 12 backlight and lock records against raw SEGB in hex, all match iLEAPP.                                                                                                                                                                                                                                                                                                                  |
| 06/17    | Deletions. message ROWID 48211 to 48216 run without a gap across the window, 48210 and 48217 are the records either side and both present. Call Z_PK 2207 to 2210 same, 2206 and 2211 present. Recently Deleted empty. WAL and freelist checked: 3 old message fragments recovered, all dated before 05/01, none in window. No deleted call records recovered.                                                                                                                                                                    |
| 06/18    | Other ways to message. WhatsApp and Facebook installed. Neither in focus at any time in window, no WhatsApp messages or calls in window. No Safari or other browser history in window. No FaceTime. Facebook network entries in window are background refresh, not a person.                                                                                                                                                                                                                                                      |
| 06/18    | Settings. Set Automatically on. Auto-Lock 1 minute. Lock screen notifications on, previews "When Unlocked". Raise to Wake on. Driving Focus not set up. Siri enabled but no Siri or CarPlay records in window.                                                                                                                                                                                                                                                                                                                    |
| 06/22    | Session before the crash: backlight on TL-073, unlock, notification opened, Messages up, keyboard session, iMessage out, then over to Podcasts, item changed, lock. TL-073 to TL-083. Lock comes 10 s after the Podcasts change and Auto-Lock is 1 min, so it was not a timeout. No dictation or Siri record. Keyboard session means the keyboard was up in a text field; it does not log keys, and the dictation key on the keyboard would sit inside the same session. No record either way of face or passcode for the unlock. |
| 06/24    | Got impact time from Thuy, 20:52:36Z +/- 1 s. Message in at 20:52:29 (TL-091), screen lights same second (TL-089), off at 20:52:39. Phone locked all through. No unlock, no app in focus, no notification action or dismissal, no text input. Message not marked read until 20:59:02 (TL-120).                                                                                                                                                                                                                                    |
| 06/24    | Backlight on again 20:52:43 for 10 s (TL-093). No notification with it, still locked. Phone already stationary. Cause not recorded.                                                                                                                                                                                                                                                                                                                                                                                               |
| 06/25    | Bench test, lab iPhone 13 on 18.7.1, locked, lying flat, nobody touching it. Sent 5 iMessages. 5 of 5 lit the screen in the same second and it went off at 10 s. Backlight records look the same as 20:52:29. Then lifted the phone by hand, locked, no message: 3 of 3 gave a backlight on with no notification, off at 10 s.                                                                                                                                                                                                    |
| 06/25    | Dispatch call at 20:31:05. Phone locked before, during, after. Audio went to truck Bluetooth when it connected. Cannot tell whether it was answered on the steering wheel or by sliding on the lock screen. Nothing records that.                                                                                                                                                                                                                                                                                                 |
| 06/26    | Clock. com.apple.timed: automatic time on, no manual set. No clock change entries in unified logs for 06/09. Phone location points slow down hard from 20:52:34 and reach 0 at 20:52:42, lines up with Thuy's table. Location timestamps come from GPS, so treat as support only.                                                                                                                                                                                                                                                 |
| 07/02    | Carrier records in from Ruth. 14:31, 14:53, 14:56 and 15:00 calls and the 14:41 text are all there. Rest of the messages in window are iMessage.                                                                                                                                                                                                                                                                                                                                                                                  |
| 07/08    | Pulled phone, confirmed settings on screen match extraction. Back to locker.                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 07/10    | Timeline export made, filtered to window. Final hash good. Exam closed. Contact A = number ending 0187. Short code 72855 is an automated pharmacy text. No incidental findings to raise.                                                                                                                                                                                                                                                                                                                                          |

## EFE-26-0417\_E01\_Extraction\_Log.txt

[Open the file](inputs/EFE-26-0417_E01_Extraction_Log.txt) · text, 2 KB

```
EXTRACTION AND VERIFICATION LOG
================================================================
Case number            : EFE-26-0417
Evidence item          : E-01
Examiner               : M. Thompson
Workstation            : DE-LAB2-03 (Windows 11 Pro, write access to evidence share logged)
Acquisition tool       : Cellebrite Inseyets UFED 10.7
Device                 : Apple iPhone 13 (iPhone14,5)  Model A2482
Serial                 : H7Q4X9M2LK
OS version             : iOS 18.7.1 (22H31)
Device state           : After First Unlock (AFU), passcode supplied
Extraction type        : Full file system + keychain
Network isolation      : Airplane mode; shielded enclosure
----------------------------------------------------------------
Start                  : 2026-06-12 08:41:17 (UTC-6)
End                    : 2026-06-12 10:26:03 (UTC-6)
Result                 : Completed, 0 errors, 2 warnings
  Warning              : 3 files changed during read (system caches) - re-read OK
  Warning              : Mail attachment store skipped by examiner setting
Output                 : EFE-26-0417_E01_FFS.zip
Size                   : 71,846,305,792 bytes
MD5                    : 26a68e4146639309767e0ad824272982
SHA-256                : 949b031205d9c16c7ccafed519e800b892f5e38b3b0c936101eb71917f81d703
----------------------------------------------------------------
VERIFICATION
2026-06-12 10:58  After copy to evidence share  SHA-256 949b031205d9c16c7ccafed519e800b892f5e38b3b0c936101eb71917f81d703  MATCH
2026-06-15 08:22  Before processing             SHA-256 949b031205d9c16c7ccafed519e800b892f5e38b3b0c936101eb71917f81d703  MATCH
2026-07-10 15:47  At close of examination       SHA-256 949b031205d9c16c7ccafed519e800b892f5e38b3b0c936101eb71917f81d703  MATCH
----------------------------------------------------------------
PROCESSING
2026-06-15 08:31  Cellebrite Inseyets PA 10.7   project EFE-26-0417_E01.pas
2026-06-15 13:05  iLEAPP 2.3.1                  report  E01_iLEAPP_20260615
2026-06-17 09:20  DB Browser for SQLite 3.13    manual review of sms.db, CallHistory.storedata,
                                                Cache.sqlite (working copies)
================================================================
```

## EFE-26-0417\_E01\_Intake\_and\_Custody.pdf

[Open the file](inputs/EFE-26-0417_E01_Intake_and_Custody.pdf) · PDF, 4 KB

```
EFE-26-0417  E-01  |  Form DE-02
Page 1
EVIDENCE INTAKE AND CHAIN OF CUSTODY
Eastbench Forensic Engineering, Inc. | Digital Evidence Group | Form DE-02 rev. 7
File no.
EFE-26-0417
Item no.
E-01 (one item)
Client
Harker Dunmore PLLC for Tri-Basin Freight Lines, LLC
Received from
Jorge Griffin, owner and user
Received at
Tri-Basin yard, 3915 W California Ave, Salt Lake City. 06/11/2026, 10:40 MDT
Authority
Consent to Examination, signed 06/10/2026 (copy in file)
Item description
Device
Apple iPhone 13, 128 GB, midnight. Model A2482
Serial / IMEI
H7Q4X9M2LK / 35 609211 418730 2
Number / carrier
+1 801-555-0158 / High Uinta Wireless
OS on receipt
iOS 18.7.1 (22H31)
Condition
Cracked glass, upper left corner; touch works. Black silicone case. No SIM tray card
(eSIM).
State on receipt
Powered on, locked, 63% battery. Passcode supplied by owner and confirmed.
Clock check
Phone 10:42:10 MDT, time.gov 10:42:10 MDT. No visible offset. Set Automatically: On.
Isolation
Airplane mode on, Wi-Fi and Bluetooth off at 10:43. Faraday bag at 10:46. Not powered
down.
Owner information
Sole user. Says phone is normally in a dash mount and paired to the truck. Says he has
not deleted anything since the collision. Asked no further questions about the collision.
Chain of custody
Date / time (MDT)
Released by
Received by
Purpose
Seal no.
06/11/2026 10:40
J. Griffin
M. Thompson
Collection
DE-55120
06/11/2026 11:52
M. Thompson
D. Thibodeaux,
evidence custodian
Storage, Locker 14
(charged, shielded)
DE-55120 intact
06/12/2026 08:15
D. Thibodeaux
M. Thompson
Extraction, Lab 2
DE-55120 cut;
intact on release
06/12/2026 13:30
M. Thompson
D. Thibodeaux
Storage, Locker 14
DE-55127
07/08/2026 09:05
D. Thibodeaux
M. Thompson
Settings check against
extraction
DE-55127 cut;
intact on release
07/08/2026 09:50
M. Thompson
D. Thibodeaux
Storage, Locker 14. Held
pending release by counsel
DE-55161
Signatures for each transfer are on the original form, held by the evidence custodian.
```

## EFE-26-0417\_E01\_Timeline\_Export.xlsx

[Open the file](inputs/EFE-26-0417_E01_Timeline_Export.xlsx) · Excel workbook, 84 KB

**Sheet: Report Info**

| Export | Examination timeline export - reporting window only |
|---|---|
| Matter | EFE-26-0417 |
| Evidence item | E-01 (Apple iPhone 13) |
| Source extraction | EFE-26-0417\_E01\_FFS.zip |
| Exported by | M. Thompson |
| Export date | 2026-07-10 |
| Parsers | Cellebrite Inseyets PA 10.7; iLEAPP 2.3.1 |
| Time zone of all timestamps | UTC+0 (as stored; Mountain Daylight Time = UTC-6) |
| Date/time filter | 2026-06-09 20:20:00 to 2026-06-09 21:10:00 UTC |
| Content filter | Message bodies, e-mail, image content and media titles withheld per examination protocol |
| Location speed units | metres per second, as stored |
| State at start of window | Last prior entries: lock state 1 (Locked) 19:44:51; backlight 0 (Off) 20:11:07; Bluetooth connected TBF-2218 CAB 19:41:07; power adapter 1 (Plugged in) 19:40:32; Now playing: Playing, com.apple.podcasts 20:08:22; audio route BluetoothA2DP 20:08:22 |

**Sheet: Timeline**

| Item | Start (UTC) | End (UTC) | Category | Value | App / bundle ID | Source file | Parser |
|---|---|---|---|---|---|---|---|
| TL-001 | 2026-06-09 20:20 |   | Process network usage | WWAN in 1570 KB / out 12 KB (background process) | com.apple.podcasts | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-002 | 2026-06-09 20:20 |   | Process network usage | WWAN in 2 KB / out 13 KB (background process) | com.apple.geod | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-003 | 2026-06-09 20:20 |   | Process network usage | WWAN in 102 KB / out 12 KB (background process) | com.apple.cloudd | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-004 | 2026-06-09 20:21 |   | Battery level | 88% |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-005 | 2026-06-09 20:21 |   | Process network usage | WWAN in 97 KB / out 23 KB (background process) | com.apple.geod | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-006 | 2026-06-09 20:22 |   | Process network usage | WWAN in 153 KB / out 11 KB (background process) | com.apple.apsd | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-007 | 2026-06-09 20:22 |   | Cell registration | LTE/NR serving cell change, eNB 41211 |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-008 | 2026-06-09 20:23 |   | Process network usage | WWAN in 97 KB / out 19 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-009 | 2026-06-09 20:23 |   | Process network usage | WWAN in 4578 KB / out 7 KB (background process) | com.apple.podcasts | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-010 | 2026-06-09 20:24 |   | Display backlight | 1 (On) |   | /private/var/mobile/Library/Biome/streams/restricted/Device.Display.Backlight/local | iLEAPP |
| TL-011 | 2026-06-09 20:24 |   | Notification | Receive | com.google.Gmail | /private/var/mobile/Library/Biome/streams/restricted/Notification.Usage/local | iLEAPP |
| TL-012 | 2026-06-09 20:24 |   | Display backlight | 0 (Off) |   | /private/var/mobile/Library/Biome/streams/restricted/Device.Display.Backlight/local | iLEAPP |
| TL-013 | 2026-06-09 20:25 |   | Process network usage | WWAN in 1558 KB / out 11 KB (background process) | com.apple.podcasts | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-014 | 2026-06-09 20:25 |   | Process network usage | WWAN in 83 KB / out 13 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-015 | 2026-06-09 20:26 |   | Process network usage | WWAN in 134 KB / out 24 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-016 | 2026-06-09 20:26 |   | Cell registration | LTE/NR serving cell change, eNB 41211 |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-017 | 2026-06-09 20:26 |   | Process network usage | WWAN in 172 KB / out 15 KB (background process) | com.apple.cloudd | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-018 | 2026-06-09 20:26 |   | Battery level | 89% |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-019 | 2026-06-09 20:26 |   | Process network usage | WWAN in 175 KB / out 20 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-020 | 2026-06-09 20:27 |   | Process network usage | WWAN in 128 KB / out 1 KB (background process) | com.apple.geod | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-021 | 2026-06-09 20:27 |   | Process network usage | WWAN in 5179 KB / out 16 KB (background process) | com.apple.podcasts | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-022 | 2026-06-09 20:27 |   | Process network usage | WWAN in 54 KB / out 22 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-023 | 2026-06-09 20:28 |   | Process network usage | WWAN in 169 KB / out 13 KB (background process) | com.apple.weather | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-024 | 2026-06-09 20:28 |   | Process network usage | WWAN in 164 KB / out 6 KB (background process) | com.apple.geod | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-025 | 2026-06-09 20:28 |   | Process network usage | WWAN in 183 KB / out 12 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-026 | 2026-06-09 20:28 |   | Process network usage | WWAN in 68 KB / out 4 KB (background process) | com.google.Gmail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-027 | 2026-06-09 20:28 |   | Process network usage | WWAN in 69 KB / out 14 KB (background process) | com.apple.apsd | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-028 | 2026-06-09 20:29 |   | Process network usage | WWAN in 158 KB / out 7 KB (background process) | com.google.Gmail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-029 | 2026-06-09 20:30 |   | Cell registration | LTE/NR serving cell change, eNB 41230 |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-030 | 2026-06-09 20:30 |   | Process network usage | WWAN in 22 KB / out 1 KB (background process) | com.apple.cloudd | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-031 | 2026-06-09 20:31 |   | Display backlight | 1 (On) |   | /private/var/mobile/Library/Biome/streams/restricted/Device.Display.Backlight/local | iLEAPP |
| TL-032 | 2026-06-09 20:31 | 2026-06-09 20:35 | Call | Incoming; answered: Yes; duration 00:04:12; +1 801-555-0142 | com.apple.mobilephone | /private/var/mobile/Library/CallHistoryDB/CallHistory.storedata | Inseyets PA |
| TL-033 | 2026-06-09 20:31 | 2026-06-09 20:31 | App in focus | Foreground | com.apple.InCallService | /private/var/mobile/Library/Biome/streams/restricted/App.InFocus/local | iLEAPP |
| TL-034 | 2026-06-09 20:31 |   | Now playing | Paused | com.apple.podcasts | /private/var/mobile/Library/Biome/streams/restricted/Media.NowPlaying/local | iLEAPP |
| TL-035 | 2026-06-09 20:31 |   | Battery level | 90% |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-036 | 2026-06-09 20:31 |   | Audio route | Route change: BluetoothHFP |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-037 | 2026-06-09 20:31 |   | Display backlight | 0 (Off) |   | /private/var/mobile/Library/Biome/streams/restricted/Device.Display.Backlight/local | iLEAPP |
| TL-038 | 2026-06-09 20:31 |   | Process network usage | WWAN in 31 KB / out 24 KB (background process) | com.google.Gmail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-039 | 2026-06-09 20:31 |   | Process network usage | WWAN in 119 KB / out 15 KB (background process) | com.apple.weather | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-040 | 2026-06-09 20:33 |   | Process network usage | WWAN in 16 KB / out 17 KB (background process) | com.apple.apsd | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-041 | 2026-06-09 20:34 |   | Cell registration | LTE/NR serving cell change, eNB 41211 |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-042 | 2026-06-09 20:35 |   | Process network usage | WWAN in 102 KB / out 5 KB (background process) | com.apple.weather | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-043 | 2026-06-09 20:35 |   | Display backlight | 1 (On) |   | /private/var/mobile/Library/Biome/streams/restricted/Device.Display.Backlight/local | iLEAPP |
| TL-044 | 2026-06-09 20:35 |   | Now playing | Playing | com.apple.podcasts | /private/var/mobile/Library/Biome/streams/restricted/Media.NowPlaying/local | iLEAPP |
| TL-045 | 2026-06-09 20:35 |   | Audio route | Route change: BluetoothA2DP |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-046 | 2026-06-09 20:35 |   | Display backlight | 0 (Off) |   | /private/var/mobile/Library/Biome/streams/restricted/Device.Display.Backlight/local | iLEAPP |
| TL-047 | 2026-06-09 20:36 |   | Battery level | 91% |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-048 | 2026-06-09 20:36 |   | Process network usage | WWAN in 2254 KB / out 4 KB (background process) | com.apple.podcasts | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-049 | 2026-06-09 20:37 |   | Process network usage | WWAN in 87 KB / out 14 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-050 | 2026-06-09 20:38 |   | Process network usage | WWAN in 98 KB / out 16 KB (background process) | com.apple.weather | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-051 | 2026-06-09 20:38 |   | Cell registration | LTE/NR serving cell change, eNB 41225 |   | /private/var/containers/Shared/SystemGroup/\[GUID\]/Library/BatteryLife/CurrentPowerlog.PLSQL | Inseyets PA |
| TL-052 | 2026-06-09 20:38 |   | Process network usage | WWAN in 82 KB / out 2 KB (background process) | com.apple.weather | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-053 | 2026-06-09 20:38 |   | Process network usage | WWAN in 183 KB / out 13 KB (background process) | com.apple.geod | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-054 | 2026-06-09 20:38 |   | Process network usage | WWAN in 17 KB / out 6 KB (background process) | com.apple.mobilemail | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-055 | 2026-06-09 20:39 |   | Process network usage | WWAN in 89 KB / out 7 KB (background process) | com.facebook.Facebook | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-056 | 2026-06-09 20:40 |   | Process network usage | WWAN in 101 KB / out 14 KB (background process) | com.apple.weather | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-057 | 2026-06-09 20:40 |   | Process network usage | WWAN in 2608 KB / out 7 KB (background process) | com.apple.podcasts | /private/var/wireless/Library/Databases/DataUsage.sqlite | Inseyets PA |
| TL-058 | 2026-06-09 20:41 |   | Display backlight | 1 (On) |   | /private/var/mobile/Library/Biome/streams/restricted/Device.Display.Backlight/local | iLEAPP |
| TL-059 | 2026-06-09 20:41 |   | Notification | Receive | com.apple.MobileSMS | /private/var/mobile/Library/Biome/streams/restricted/Notification.Usage/local | iLEAPP |

… (103 more rows in the original file)

**Sheet: Calls**

| Z\_PK | Start (UTC) | Direction | Other party | Answered | Connected (UTC) | Ended (UTC) | Duration (s) | Source |
|---|---|---|---|---|---|---|---|---|
| 2207 | 2026-06-09 20:31 | Incoming | +1 801-555-0142 | Yes | 2026-06-09 20:31 | 2026-06-09 20:35 | 252 | /private/var/mobile/Library/CallHistoryDB/CallHistory.storedata |
| 2208 | 2026-06-09 20:53 | Outgoing | 911 | Yes | 2026-06-09 20:53 | 2026-06-09 20:58 | 273 | /private/var/mobile/Library/CallHistoryDB/CallHistory.storedata |
| 2209 | 2026-06-09 20:56 | Incoming | +1 435-555-0187 | No |   |   | 0 | /private/var/mobile/Library/CallHistoryDB/CallHistory.storedata |
| 2210 | 2026-06-09 21:00 | Outgoing | +1 801-555-0142 | Yes | 2026-06-09 21:00 | 2026-06-09 21:06 | 401 | /private/var/mobile/Library/CallHistoryDB/CallHistory.storedata |

**Sheet: Messages**

| ROWID | Date (UTC) | Direction | Service | Other party | Date read (UTC) | Body length (chars) | Body | Attachments | Source |
|---|---|---|---|---|---|---|---|---|---|
| 48211 | 2026-06-09 20:41 | Incoming | SMS | 72855 |   | 118 | \[withheld\] | 0 | /private/var/mobile/Library/SMS/sms.db |
| 48212 | 2026-06-09 20:47 | Incoming | iMessage | +1 435-555-0187 | 2026-06-09 20:48 | 54 | \[withheld\] | 0 | /private/var/mobile/Library/SMS/sms.db |
| 48213 | 2026-06-09 20:49 | Outgoing | iMessage | +1 435-555-0187 |   | 41 | \[withheld\] | 0 | /private/var/mobile/Library/SMS/sms.db |
| 48214 | 2026-06-09 20:52 | Incoming | iMessage | +1 435-555-0187 | 2026-06-09 20:59 | 22 | \[withheld\] | 0 | /private/var/mobile/Library/SMS/sms.db |
| 48215 | 2026-06-09 20:59 | Outgoing | iMessage | +1 435-555-0187 |   | 63 | \[withheld\] | 0 | /private/var/mobile/Library/SMS/sms.db |
| 48216 | 2026-06-09 21:02 | Incoming | iMessage | +1 435-555-0187 | 2026-06-09 21:07 | 37 | \[withheld\] | 0 | /private/var/mobile/Library/SMS/sms.db |

**Sheet: Locations**

| Timestamp (UTC) | Latitude | Longitude | Horizontal accuracy (m) | Speed (m/s) | Course (deg) | Source |
|---|---|---|---|---|---|---|
| 2026-06-09 20:20 | 40.7527 | -112.814 | 7.3 | 29.1 | 67.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7528 | -112.814 | 4.2 | 29.1 | 66.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7529 | -112.813 | 5.2 | 29 | 67.4 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.753 | -112.813 | 5.4 | 29.1 | 66 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7532 | -112.812 | 7.1 | 29.1 | 68.1 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7533 | -112.812 | 4.1 | 29.1 | 66.2 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7534 | -112.812 | 6.9 | 29.2 | 67.4 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7535 | -112.811 | 7.5 | 29.2 | 68.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7536 | -112.811 | 5.9 | 29.1 | 66.4 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7537 | -112.811 | 7.7 | 29 | 67.1 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7538 | -112.81 | 7.8 | 29.1 | 67.2 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7539 | -112.81 | 3.8 | 29.1 | 66.4 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.754 | -112.81 | 6.6 | 29.1 | 67.1 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7541 | -112.809 | 4.1 | 29 | 67.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7542 | -112.809 | 6.1 | 29.1 | 66.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7543 | -112.809 | 5.5 | 29.1 | 66.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7544 | -112.808 | 5.1 | 29.1 | 67.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7545 | -112.808 | 7.4 | 29 | 67.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7546 | -112.808 | 7.2 | 28.9 | 67.4 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7547 | -112.808 | 5.3 | 28.9 | 66.2 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7548 | -112.807 | 5.9 | 28.8 | 66.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7549 | -112.807 | 8.5 | 28.8 | 66.2 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7552 | -112.806 | 8.3 | 28.8 | 68 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7553 | -112.806 | 8 | 28.8 | 66.5 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7554 | -112.805 | 4.4 | 28.9 | 66.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7555 | -112.805 | 3.8 | 28.8 | 66.8 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7556 | -112.805 | 7.1 | 28.8 | 67.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7558 | -112.805 | 5 | 28.9 | 68 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7558 | -112.804 | 7 | 28.8 | 66 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.756 | -112.804 | 4 | 28.9 | 66.7 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7561 | -112.803 | 6.1 | 28.9 | 68 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7561 | -112.803 | 6.6 | 28.9 | 66.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7564 | -112.803 | 7.1 | 28.9 | 66.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7565 | -112.802 | 7.9 | 28.8 | 66.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7566 | -112.802 | 4.8 | 28.9 | 68.1 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7568 | -112.801 | 6.1 | 28.9 | 67.4 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7569 | -112.801 | 5.3 | 28.9 | 65.8 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7571 | -112.8 | 7.2 | 29 | 68 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7573 | -112.8 | 7.9 | 28.9 | 67.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7574 | -112.799 | 8.5 | 29 | 67.7 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7575 | -112.799 | 6 | 29 | 65.5 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7577 | -112.799 | 4.8 | 29 | 65.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7578 | -112.798 | 6.7 | 28.8 | 66.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7579 | -112.798 | 5.5 | 28.9 | 66.1 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.758 | -112.797 | 7.7 | 28.9 | 66.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7581 | -112.797 | 7.6 | 28.8 | 66.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7583 | -112.797 | 4.9 | 28.8 | 65.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7584 | -112.796 | 6.1 | 28.7 | 66.8 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:20 | 40.7585 | -112.796 | 7.8 | 28.8 | 67.1 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7588 | -112.795 | 6.3 | 28.9 | 66.7 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7589 | -112.795 | 6.1 | 28.8 | 67 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.759 | -112.794 | 3.5 | 28.8 | 66 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7592 | -112.794 | 5.1 | 28.9 | 66.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7595 | -112.793 | 5.1 | 28.8 | 67.1 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7596 | -112.793 | 6.8 | 28.8 | 65.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7597 | -112.792 | 3.6 | 28.7 | 67 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7598 | -112.792 | 7.3 | 28.6 | 67.3 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.7599 | -112.792 | 4.7 | 28.6 | 66.9 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |
| 2026-06-09 20:21 | 40.76 | -112.791 | 3.5 | 28.6 | 67.6 | com.apple.routined/Cache.sqlite, ZRTCLLOCATIONMO |

… (1,666 more rows in the original file)

## EFE-26-0417\_Scope\_Letter\_Harker\_Dunmore.pdf

[Open the file](inputs/EFE-26-0417_Scope_Letter_Harker_Dunmore.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Harker Dunmore PLLC  |  OMC-26-00871  |  Privileged and confidential
Page 1
HARKER DUNMORE PLLC
Attorneys at Law  |  136 South Regent Street, Suite 900, Salt Lake City, Utah 84111
June 10, 2026
Melissa Greene, Manager, Digital Evidence Group
Eastbench Forensic Engineering, Inc.
2280 South Technology Drive, Salt Lake City, Utah 84119
Re: Tri-Basin Freight Lines, LLC / Jorge Griffin. Collision of June 9, 2026, I-80 eastbound, Salt
Lake County
Overland Mutual Casualty claim OMC-26-00871. UHP incident 26-0609-1187
Your file EFE-26-0417
Privileged and confidential. Prepared in anticipation of litigation.
Dear Ms. Greene:
This confirms that we have retained Eastbench on behalf of Tri-Basin Freight Lines and its driver, Jorge
Griffin. On the afternoon of June 9 a Tri-Basin tractor-trailer (Unit 2218) driven by Mr. Griffin struck the
rear of a 2019 Subaru Outback driven by Amanda Brown near milepost 103.8. Ms. Brown was seriously
injured and we expect a claim. Thuy Contreras of your office is handling the reconstruction under the
same file number. This letter covers the examination of Mr. Griffin's cell phone.
The phone is Mr. Griffin's own. He has signed the enclosed consent, has given us the passcode, and will
hand the phone to your examiner at the Tri-Basin yard on June 11. He will also authorize release of his
carrier records, which we will send on when we have them.
Questions
Please examine the phone and report in writing on the following:
1.  In the ten minutes before impact, was the phone being used? For each use, state what it was, when it
was, and whether the data show it was done by hand or hands-free.
2.  What was the phone doing at the moment of impact and in the 60 seconds before it: screen, lock
state, open app, calls, messages and audio?
3.  What was the last recorded action by a user before impact, and how long before impact was it?
4.  Do the carrier's call and text records agree with the phone? If they differ, explain why.
5.  Is there any sign that calls or messages from the reporting window were deleted, or that the phone's
clock was changed?
Examination protocol
Mr. Griffin's consent is limited. Please hold your report to these terms:
(a)  Reporting window. Report activity from 2:20 p.m. to 3:10 p.m. Mountain time on June 9, 2026
only. Nothing from outside the window is to be described, except as needed to state a setting or
condition already in effect when it opened.
(b)  No content. Report the type, direction, time and status of calls and messages. Do not report
message text, email, photographs or media titles.

--- page 2 of 2 ---
Harker Dunmore PLLC  |  OMC-26-00871  |  Privileged and confidential
Page 2
(c)  Other parties. Identify Tri-Basin's dispatch line (ending 0142) as "Dispatch." Identify any private
individual as "Contact A," "Contact B" and so on, with the last four digits of the number only.
(d)  Incidental findings. Anything of concern outside these terms is to be raised with me by telephone,
not in the report.
The report will be read first by me, then by Shirley Garcia, the adjuster at Overland Mutual, and it may
later be produced and tested by an opposing expert. Neither of us is technical. Please tell us what the
phone shows whether or not it helps our client. Questions of attention, reaction time and cause belong to
Ms. Contreras's reconstruction and should not be taken up in the phone report.
Sincerely,
Ruth Robertson
Ruth Robertson
Harker Dunmore PLLC
Enclosure: Consent to Examination of Mobile Device, J. Griffin, signed June 10, 2026
```

## EFE-26-0417\_Time\_of\_Impact\_Memo\_TC.pdf

[Open the file](inputs/EFE-26-0417_Time_of_Impact_Memo_TC.pdf) · PDF, 43 KB

```
Eastbench Forensic Engineering, Inc.  |  EFE-26-0417  |  Privileged and confidential
Page 1
MEMORANDUM
To
Digital Evidence Group (M. Greene, M. Thompson)
From
Thuy Contreras, P.E., Collision Reconstruction
Date
June 24, 2026
File
EFE-26-0417, Tri-Basin Unit 2218
Subject
Time of impact for use in the phone examination
Use 14:52:36 MDT on June 9, 2026 as the time of impact (20:52:36 UTC), plus or minus one
second.
The time comes from the forward-facing dash camera in Unit 2218. The camera stamps each frame from
its GPS receiver. First contact is visible between frames stamped 14:52:35.9 and 14:52:36.0. The
tolerance allows for the one-second GPS update and any lag in writing the stamp.
The engine control module (ECM) recorded a last-stop event with the same speed profile. The ECM
clock was 4 min 11 s slow when we downloaded it on June 11, so I used the ECM for speed and braking
only, and lined it up to the camera at first contact. The service brake came on 1.8 s before impact.
Seconds from
impact
-5
-4
-3
-2
-1
0
+1
+2
+3
+4
+5
+6
ECM speed (mph)
65
65
64.5
63.5
55.5
44.5
33.5
22.5
13
5
1
0
Service brake
No
No
No
No
Yes
Yes
Yes
Yes
Yes
Yes
Yes
Yes
The camera faces forward only. There is no cab-facing camera, and cab audio recording was turned off.
At our June 11 inspection there was an empty phone mount on the dash to the right of the steering wheel
and a charging cable beside it. The truck's head unit is a Bluetooth unit with hands-free buttons on the
steering wheel; its paired name is TBF-2218 CAB. It has no CarPlay. The head unit keeps no usable
history.
Driver attention, perception-response time and cause will be covered in my reconstruction report. Please
leave those to me.
```

## HUW-SRC-2026-30418\_Carrier\_Records.csv

[Open the file](inputs/HUW-SRC-2026-30418_Carrier_Records.csv) · CSV table, 4 KB

| High Uinta Wireless - Subscriber Records Compliance |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Production ref: HUW-SRC-2026-30418  (subscriber authorization signed 06/15/2026) |   |   |   |   |   |   |   |   |   |   |
| Subscriber number: +1 801-555-0158   IMSI: 310990155500158 |   |   |   |   |   |   |   |   |   |   |
| Period: 06/09/2026 00:00:00 to 06/09/2026 23:59:59   Produced: 07/02/2026 |   |   |   |   |   |   |   |   |   |   |
| Times are local time at the serving cell (column UTC\_OFFSET). Voice start = call set-up at switch. Duration = seconds from answer. |   |   |   |   |   |   |   |   |   |   |
| MO = originated by subscriber; MT = received by subscriber. NA = not answered; CW = call waiting; VM = leg routed to voicemail platform (duration is time on platform); ES = emergency services. |   |   |   |   |   |   |   |   |   |   |
| Internet-based messages and calls (iMessage, FaceTime, WhatsApp, RCS and similar) are carried as data and are not itemized. Data rows are usage sessions, not user actions. |   |   |   |   |   |   |   |   |   |   |
| REC | TYPE | DIR | DATE | START | UTC\_OFFSET | OTHER\_PARTY | DURATION\_S | FEATURE | CELL\_SECTOR | DATA\_KB |
| 1 | DATA |   | 06/09/2026 | 06:07:00 | -06:00 |   | 3148 |   | SLC0440-1 | 47517 |
| 2 | DATA |   | 06/09/2026 | 06:59:29 | -06:00 |   | 2019 |   | SLC0440-1 | 65722 |
| 3 | VOICE | MO | 06/09/2026 | 07:12:40 | -06:00 | +1 801-555-0142 | 96 |   | SLC0211-3 |   |
| 4 | DATA |   | 06/09/2026 | 07:33:09 | -06:00 |   | 3285 |   | SLC0440-1 | 13097 |
| 5 | DATA |   | 06/09/2026 | 08:27:55 | -06:00 |   | 1110 |   | SLC0440-1 | 65370 |
| 6 | DATA |   | 06/09/2026 | 08:46:26 | -06:00 |   | 1620 |   | SLC0440-1 | 72671 |
| 7 | VOICE | MT | 06/09/2026 | 08:47:19 | -06:00 | +1 801-555-0142 | 141 |   | SLC0440-1 |   |
| 8 | SMS | MT | 06/09/2026 | 09:05:02 | -06:00 | 72855 |   |   | SLC0440-1 |   |
| 9 | DATA |   | 06/09/2026 | 09:13:27 | -06:00 |   | 936 |   | SLC0440-1 | 16825 |
| 10 | DATA |   | 06/09/2026 | 09:29:04 | -06:00 |   | 1994 |   | TOO1108-2 | 82206 |
| 11 | VOICE | MO | 06/09/2026 | 09:58:33 | -06:00 | +1 435-555-0163 | 318 |   | TOO1108-2 |   |
| 12 | DATA |   | 06/09/2026 | 10:02:19 | -06:00 |   | 2040 |   | TOO1108-2 | 60305 |
| 13 | DATA |   | 06/09/2026 | 10:36:20 | -06:00 |   | 1465 |   | WEN1302-1 | 2952 |
| 14 | DATA |   | 06/09/2026 | 11:00:46 | -06:00 |   | 3397 |   | WEN1302-1 | 41196 |
| 15 | VOICE | MT | 06/09/2026 | 11:20:45 | -06:00 | +1 435-555-0187 | 0 | NA | WEN1302-1 |   |
| 16 | VOICE | MT | 06/09/2026 | 11:20:45 | -06:00 | +1 435-555-0187 | 27 | VM | WEN1302-1 |   |
| 17 | VOICE | MO | 06/09/2026 | 11:41:10 | -06:00 | +1 435-555-0187 | 502 |   | WEN1302-1 |   |
| 18 | DATA |   | 06/09/2026 | 11:57:24 | -06:00 |   | 3447 |   | WEN1302-1 | 37595 |
| 19 | VOICE | MO | 06/09/2026 | 12:26:54 | -06:00 | +1 775-555-0119 | 204 |   | WEN1301-3 |   |
| 20 | SMS | MT | 06/09/2026 | 12:40:08 | -06:00 | +1 775-555-0119 |   |   | WEN1301-3 |   |
| 21 | SMS | MO | 06/09/2026 | 12:43:31 | -06:00 | +1 775-555-0119 |   |   | WEN1301-3 |   |
| 22 | DATA |   | 06/09/2026 | 12:54:52 | -06:00 |   | 2678 |   | WEN1302-1 | 67608 |
| 23 | VOICE | MO | 06/09/2026 | 13:36:22 | -06:00 | +1 801-555-0142 | 73 |   | WEN1302-2 |   |
| 24 | DATA |   | 06/09/2026 | 13:39:31 | -06:00 |   | 3445 |   | WEN1302-1 | 47723 |
| 25 | VOICE | MT | 06/09/2026 | 14:31:04 | -06:00 | +1 801-555-0142 | 252 |   | TOO1115-2 |   |
| 26 | DATA |   | 06/09/2026 | 14:36:57 | -06:00 |   | 1077 |   | TOO1115-2 | 54364 |
| 27 | SMS | MT | 06/09/2026 | 14:41:49 | -06:00 | 72855 |   |   | TOO1121-1 |   |
| 28 | VOICE | MO | 06/09/2026 | 14:53:59 | -06:00 | 911 | 274 | ES | SLC0307-2 |   |
| 29 | DATA |   | 06/09/2026 | 14:54:55 | -06:00 |   | 1915 |   | SLC0307-2 | 65903 |
| 30 | VOICE | MT | 06/09/2026 | 14:56:09 | -06:00 | +1 435-555-0187 | 0 | CW/NA | SLC0307-2 |   |
| 31 | VOICE | MT | 06/09/2026 | 14:56:37 | -06:00 | +1 435-555-0187 | 11 | VM | SLC0307-2 |   |
| 32 | VOICE | MO | 06/09/2026 | 15:00:13 | -06:00 | +1 801-555-0142 | 401 |   | SLC0307-2 |   |
| 33 | VOICE | MT | 06/09/2026 | 15:22:48 | -06:00 | +1 801-555-0142 | 188 |   | SLC0307-2 |   |
| 34 | DATA |   | 06/09/2026 | 15:26:51 | -06:00 |   | 1107 |   | SLC0307-2 | 75598 |
| 35 | DATA |   | 06/09/2026 | 15:45:19 | -06:00 |   | 1542 |   | SLC0307-2 | 18332 |
| 36 | VOICE | MO | 06/09/2026 | 15:51:06 | -06:00 | +1 435-555-0187 | 914 |   | SLC0307-1 |   |
| 37 | DATA |   | 06/09/2026 | 16:11:02 | -06:00 |   | 1242 |   | SLC0307-2 | 89770 |
| 38 | DATA |   | 06/09/2026 | 16:31:45 | -06:00 |   | 2917 |   | SLC0307-2 | 61506 |
| 39 | VOICE | MT | 06/09/2026 | 16:33:57 | -06:00 | +1 801-555-0176 | 266 |   | SLC0307-1 |   |
| 40 | SMS | MT | 06/09/2026 | 17:08:12 | -06:00 | 72855 |   |   | SLC0214-2 |   |
| 41 | DATA |   | 06/09/2026 | 17:20:23 | -06:00 |   | 1553 |   | SLC0214-2 | 81761 |
| 42 | VOICE | MO | 06/09/2026 | 17:44:30 | -06:00 | +1 801-555-0142 | 355 |   | SLC0214-2 |   |
| 43 | DATA |   | 06/09/2026 | 17:46:17 | -06:00 |   | 1078 |   | SLC0214-2 | 34888 |
