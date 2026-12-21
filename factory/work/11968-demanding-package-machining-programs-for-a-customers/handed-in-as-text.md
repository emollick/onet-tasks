# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EHV\_cover\_note.docx

[Open the file](output/EHV_cover_note.docx) · Word document, 38 KB

**Florence Bluff Foundry & Machine Co.**  
To: Andrea Shaw, Elkhorn Hydrant & Valve  
From: Sanjay Perkins  
Date: January 22, 2026  
Subject: Programs for your new machine

Andrea, programs for all 12 parts are ready to load. The five weekly parts go into the machine's memory once. The other seven run straight from the card, which nobody has tried on your machine yet. Please have Eric test it on Friday (item 1). Nothing on the machine now gets deleted or overwritten.

We could not test on your machine. I compared every tool move, speed and feed by computer against our released programs plus the three changes below, and they match. One exception: our released file for pumper flange op 10 stops at the tapping, so I checked the rest against the copy in our machine.

**Please decide**

1.  **Test the card on Friday, January 23.** The dealer never set this feature up, and seven parts wait on it. Have Eric load everything, then run one card job above the part, right to the end, as his sheet shows. If alarm 123 stops it, call me. That one is ours to fix. For anything else, call Tri-Rivers the same day. Until it works, every job but the gate wedge can run from memory, one at a time. Eric's sheet says which of our programs to take out for room and load back after. The wedge is too big.

2.  **Memory.** After loading, about 2 program slots and 3,000 characters are left, based on the dealer's January 12 photos. If Eric writes new jobs he will run out soon. He can clear out old jobs of his own, or you can ask Tri-Rivers about more memory.

3.  **Serial numbers.** The sheet has Eric carry on from our numbers: next bonnet 6419, next valve body 7214. At 26 bonnets a week, our recent run size, bonnets reach 7214 around late August and start repeating valve body numbers. If that matters, or you want other numbers, tell Eric before he sets them. If we machine any more of either for you, we will send new starting numbers.

**What you need to know**

- **Two program numbers are new.** Eric already has jobs of his own under 4134 and 4158, so our 71-4134 is now O5134 and our 71-4158 is O5158. Please have him mark his setup sheets.

- **Three parts include changes made at our machine** after first release. We run them this way now:

&nbsp;

- 71-4120 bonnet: drain holes drilled .06 deeper so they break through clean (November).

- 71-4130 seat ring: seat cut .002 deeper, plus a light finishing pass (November).

- 71-4138 pumper flange: tapped .06 less deep, so the tap does not bottom. The thread still gages full depth per print (December).

&nbsp;

- **One bonnet feed is not the one we ran last.** The rough boring tool on op 20 (T3) comes to you at our released feed, 14 in/min. It chattered on one batch, so we have run it at 9 since December 12. That was never made part of the program. If it chatters for you, Eric's sheet says how to slow it down.

- Other temporary settings are not included. They were for one batch or one fixture. One of them slowed the stuffing box in our last two runs. You have its normal speeds and feeds.

- **The programs could not go over untouched.** Your control reads some commands differently from ours, so I changed how they are written, not what they cut. The load list shows every change.

- **Have the control's manual at the machine.** I wrote Eric's key steps without one. If a screen does not match, he should check the FANUC 21i-MB operator's manual or call me at \[phone number\] first.

- **First parts still need a full check.** The tool lengths, offsets and fixtures are new even though the program is not. On 71-4162, have Eric measure the notch depth before he runs a second part.

- **Valve body 71-4142 is at drawing rev E,** as on your list. Rev F waits on ECN 25-118 and needs a new program.

- **Eric changes two settings and enters two serial numbers.** None of them is on the dealer's warranty list. Keep the dealer's two backup files somewhere safe. The dealer did not keep a copy.

- **The shared helper programs remain our property** and are for use on this machine only. See the load list.

Enclosed: EHV_memory_card.zip (32 programs), EHV_load_list.xlsx, EHV_load_sheet_Eric.pdf

## EHV\_load\_list.xlsx

[Open the file](output/EHV_load_list.xlsx) · Excel workbook, 21 KB

**Sheet: Load list**

| Load list: Elkhorn Hydrant &amp; Valve programs for Harwell VM-4020, s/n 20519 (FANUC 21i-MB) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Florence Bluff Foundry &amp; Machine Co., January 22, 2026. 32 programs, one file each, all at the top level of the card. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Programs starting with 7 are helpers that the part programs call. Never start one by itself. Helpers O7010, O7011, O7020 and O7100-O7109 are Florence Bluff property, for use on this machine only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Number on your machine | File on card | What it is for | Your P/N | Op | Dwg rev | How often | Number at Florence Bluff | Where it is kept | How it is run | Characters as sent | Calls | Called by | Taken from | Changed? (see Changes tab) |
| O4120 | O4120.NC | Bonnet, 5-1/4 | 71-4120 | 10 | C | Weekly | O4120 | Memory | From memory (MEM) | 2798 | O7010 | - | Vault, prog rev C (2024-03-11). Same as VMC4 memory 1/20/26 | Yes |
| O4121 | O4121.NC | Bonnet, 5-1/4 (engraves serial no.) | 71-4120 | 20 | C | Weekly | O4121 | Memory | From memory (MEM) | 2390 | O7010, O7020 | - | Vault, prog rev C (2024-03-11), plus drain depth accepted 11/19/25 (VMC4 memory) | Yes, and 1 shop edit |
| O4126 | O4126.NC | Stuffing box | 71-4126 | 10 | D | Weekly | O4126 | Memory | From memory (MEM) | 2909 | O7010, O7011 | - | Vault, prog rev D (2024-09-17) | Yes |
| O4127 | O4127.NC | Stuffing box | 71-4126 | 20 | D | Weekly | O4127 | Memory | From memory (MEM) | 2006 | O7010 | - | Vault, prog rev D (2024-09-17). Same as VMC4 memory 1/20/26 | Yes |
| O4138 | O4138.NC | Pumper nozzle flange | 71-4138 | 10 | D | Weekly | O4138 | Memory | From memory (MEM) | 2509 | O7010, O7138 | - | VMC4 memory, punched 1/20/26. Prog rev D with tap depth accepted 12/8/25. Vault file is incomplete from T6 on; character count here matches our register (2,489) | Yes, and 1 shop edit |
| O4139 | O4139.NC | Pumper nozzle flange | 71-4138 | 20 | D | Weekly | O4139 | Memory | From memory (MEM) | 1776 | O7139 | - | Vault, prog rev D (2025-02-24). Same as VMC4 memory 1/20/26 | Yes |
| O4123 | O4123.NC | Weather cover | 71-4123 | 10 | B | Weekly | O4123 | Memory | From memory (MEM) | 1614 | O7010, O7123 | - | Vault, prog rev B (2023-05-02). Same as VMC4 memory 1/20/26 | Yes |
| O5134 | O5134.NC | Lower standpipe flange | 71-4134 | 10 | B | Weekly | O4134 | Memory | From memory (MEM) | 1547 | O7010 | - | Vault, prog rev B (2025-10-06) | Yes |
| O7010 | O7010.NC | Helper: bolt circle | several | - | - | - | O9010 | Memory | Called by other programs | 390 | - | O4120, O4121, O4123, O4126, O4127, O5134, O4138, O4143, O4155, O4162 | Vault shared, rev 3 (2019-02-08) | Yes |
| O7011 | O7011.NC | Helper: internal thread mill | 71-4126, 71-4142 | - | - | - | O9011 | Memory | Called by other programs | 354 | - | O4126, O4142, O4143 | Vault shared, rev 2 (2021-03-29) | Yes |
| O7020 | O7020.NC | Helper: engrave 4-digit serial no. | 71-4120, 71-4142 | - | - | - | O9020 | Memory | Called by other programs | 333 | O7100-O7109 | O4121, O4142 | Vault shared, rev 2 (2022-01-17) | Yes |
| O7100 | O7100.NC | Helper: engrave digit 0 | 71-4120, 71-4142 | - | - | - | O8100 | Memory | Called by other programs | 118 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7101 | O7101.NC | Helper: engrave digit 1 | 71-4120, 71-4142 | - | - | - | O8101 | Memory | Called by other programs | 86 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7102 | O7102.NC | Helper: engrave digit 2 | 71-4120, 71-4142 | - | - | - | O8102 | Memory | Called by other programs | 143 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7103 | O7103.NC | Helper: engrave digit 3 | 71-4120, 71-4142 | - | - | - | O8103 | Memory | Called by other programs | 181 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7104 | O7104.NC | Helper: engrave digit 4 | 71-4120, 71-4142 | - | - | - | O8104 | Memory | Called by other programs | 166 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7105 | O7105.NC | Helper: engrave digit 5 | 71-4120, 71-4142 | - | - | - | O8105 | Memory | Called by other programs | 143 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7106 | O7106.NC | Helper: engrave digit 6 | 71-4120, 71-4142 | - | - | - | O8106 | Memory | Called by other programs | 143 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7107 | O7107.NC | Helper: engrave digit 7 | 71-4120, 71-4142 | - | - | - | O8107 | Memory | Called by other programs | 100 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7108 | O7108.NC | Helper: engrave digit 8 | 71-4120, 71-4142 | - | - | - | O8108 | Memory | Called by other programs | 184 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7109 | O7109.NC | Helper: engrave digit 9 | 71-4120, 71-4142 | - | - | - | O8109 | Memory | Called by other programs | 143 | - | O7020 | Vault shared, rev 1 (2022-01-17). Same as VMC4 memory | Number only |
| O7138 | O7138.NC | Helper: gasket grooves | 71-4138 | 10, 20 | D | Weekly | O8010 | Memory | Called by other programs | 321 | - | O4138, O7139 | Vault, 71-4138 rev D folder (2025-02-24). Same as VMC4 memory | Number only |
| O7139 | O7139.NC | Helper: back face cleanup and grooves | 71-4138 | 20 | D | Weekly | O8012 | Memory | Called by other programs | 251 | O7138 | O4139 | Vault, 71-4138 rev D folder (2025-02-24). Same as VMC4 memory | Yes |
| O7123 | O7123.NC | Helper: spotface | 71-4123 | 10 | B | Weekly | O8010 | Memory | Called by other programs | 181 | - | O4123 | Vault, 71-4123 rev B folder (2023-05-02) | Number only |
| O4130 | O4130.NC | Seat ring, bronze | 71-4130 | 10 | B | Every 2 wks | O4130 | Card | From the card (RMT) | 1680 | - | - | VMC4 memory, punched 1/20/26. Prog rev B with seat edits accepted 11/11/25 | Shop edits only |
| O4142 | O4142.NC | Gate valve body, 6 in (engraves serial no.) | 71-4142 | 10 | E | Monthly | O4142 (with O8020) | Card | From the card (RMT) | 9981 | O7011, O7020 | - | Vault, prog rev E (2024-06-03). Includes our sub O8020 (same date) | Yes |
| O4143 | O4143.NC | Gate valve body, 6 in | 71-4142 | 20 | E | Monthly | O4143 | Card | From the card (RMT) | 5761 | O7010, O7011 | - | Vault, prog rev E (2024-06-03) | Yes |
| O4147 | O4147.NC | Gate wedge, 6 in | 71-4147 | 10 | B | Monthly | O4147 | Card | From the card (RMT) | 24956 | - | - | Vault, prog rev B (2023-11-14) | No |
| O4151 | O4151.NC | Operating nut | 71-4151 | 10 | A | Monthly | O4151 | Card | From the card (RMT) | 1767 | - | - | Vault, prog rev A (1996-11-12) | Yes |
| O4155 | O4155.NC | Inlet shoe, 6 in | 71-4155 | 10 | C | Every 2 mos | O4155 | Card | From the card (RMT) | 3521 | O7010 | - | Vault, prog rev C (1999-07-30) | Yes |
| O4162 | O4162.NC | Breakaway flange | 71-4162 | 10 | C | Every 2 wks | O4162 | Card | From the card (RMT) | 2017 | O7010 | - | Vault, prog rev C (2023-08-08) | Yes |
| O5158 | O5158.NC | Drain valve plate | 71-4158 | 10 | A | Quarterly | O4158 | Card | From the card (RMT) | 1757 | - | - | Vault, prog rev A (2020-10-19) | Yes |
| Orange: number differs from ours and from the setup sheet. Eric already has jobs of his own under O4134 and O4158, so ours are O5134 and O5158. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Characters: each end of line counts as one; the % lines are not counted. This is how the control counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Our sub O8020 (bonnet opening, 272 characters) is not a separate file. It is written out inside O4142. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Changes**

| Changes, program by program |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Positions, depths, speeds, feeds and order of cuts are those of our released programs plus the shop edits below. Temporary settings for one batch or one fixture are not included. |   |   |   |   |   |   |   |
| "Shop edit" = made at our machine, accepted for the job, included here. "For your control" = needed so it loads and runs on your machine. "Left as released" = we have lately run it differently, but that edit was not accepted for the job. |   |   |   |   |   |   |   |
| Number on your machine | Number at Florence Bluff | Kind | How many | What changed | First example: ours | First example: yours | Why |
| O4120 | O4120 | For your control | 1 | Line M29 S\_\_\_ added ahead of each tapping cycle | G84G98X-4.1Y4.1Z-.56R.2F20. | M29S400  then  G84G98X-4.1Y4.1Z-.56R.2F20. | Your control needs M29 for rigid tapping. Ours is always rigid. Same speed and feed. |
| O4120 | O4120 | For your control | 2 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R6.A22.5H8. | G65P7010X0.Y0.R6.A22.5H8. | G181 is not assigned on your control. |
| O4121 | O4121 | Shop edit | 2 | T5 drain holes drilled .06 deeper: Z-1.15 to Z-1.21 (2 holes) | G83G98X4.25Y1.1Z-1.15R.1Q.25F4.5 | G83G98X4.25Y1.1Z-1.21R.1Q.25F4.5 | Drains were not breaking through clean. Made 11/18/25, accepted 11/19/25. |
| O4121 | O4121 | Left as released | - | T3 rough boring feed stays at the released 14 in/min (21 down, 28 back). We have run it at 9 (13.5 down, 18 back) since 12/12/25 | G01X.79F9. (in our machine since 12/12/25) | G01X.79F14. (as released) | Slowed for chatter on one batch. Not accepted as a change to the program. If it chatters for you, turn the feed override down. Eric's load sheet says how. |
| O4121 | O4121 | For your control | 1 | Serial number call M88 is now a direct call to O7020, with the counter named at the end | M88X-.4Y-2.6Z-.012R.1F12. | G65P7020X-.4Y-2.6Z-.012R.1F12.A530. | M88 is not assigned on your control. |
| O4121 | O4121 | For your control | 1 | Line M29 S\_\_\_ added ahead of each tapping cycle | G84G98Z-.98R.2F23.077K0 | M29S300  then  G84G98Z-.98R.2F23.077K0 | Your control needs M29 for rigid tapping. Ours is always rigid. Same speed and feed. |
| O4121 | O4121 | For your control | 3 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R1.75A45.H4. | G65P7010X0.Y0.R1.75A45.H4. | G181 is not assigned on your control. |
| O4126 | O4126 | For your control | 2 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R4.6A30.H6. | G65P7010X0.Y0.R4.6A30.H6. | G181 is not assigned on your control. |
| O4126 | O4126 | For your control | 1 | Thread mill call G182 is now a direct call to O7011 | G182X0.Y0.Z-.8R.1D3.5Q.125E1.F11. | G65P7011X0.Y0.Z-.8R.1D3.5Q.125E1.F11. | G182 is not assigned on your control. |
| O4127 | O4127 | For your control | 2 | Line M29 S\_\_\_ added ahead of each tapping cycle | G84G98Z-.9R.2F23.077K0 | M29S300  then  G84G98Z-.9R.2F23.077K0 | Your control needs M29 for rigid tapping. Ours is always rigid. Same speed and feed. |
| O4127 | O4127 | For your control | 4 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R2.6A0.H4. | G65P7010X0.Y0.R2.6A0.H4. | G181 is not assigned on your control. |
| O4138 | O4138 | Shop edit | 1 | T6 tap depth .06 shallower: Z-1.06 to Z-1.00 (8 holes) | Z-1.06 | G84G98Z-1.00R.2F21.818K0 | Tap was bottoming on heavy castings. Thread gage goes full depth per print. Made 12/5/25, accepted 12/8/25. |
| O4138 | O4138 | For your control | 1 | Line M29 S\_\_\_ added ahead of each tapping cycle | G84G98Z-1.00R.2F21.818K0 | M29S240  then  G84G98Z-1.00R.2F21.818K0 | Your control needs M29 for rigid tapping. Ours is always rigid. Same speed and feed. |
| O4138 | O4138 | For your control | 3 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R4.75A22.5H8. | G65P7010X0.Y0.R4.75A22.5H8. | G181 is not assigned on your control. |
| O4138 | O4138 | For your control | 1 | Sub call uses the new helper number | M98P8010 | M98P7138 | Helper was renumbered. |
| O4139 | O4139 | For your control | 1 | Line M29 S\_\_\_ added ahead of each tapping cycle | G84G98X2.62Y2.62Z-.62R.2F10. | M29S180  then  G84G98X2.62Y2.62Z-.62R.2F10. | Your control needs M29 for rigid tapping. Ours is always rigid. Same speed and feed. |
| O4139 | O4139 | For your control | 1 | Sub call uses the new helper number | M98P8012 | M98P7139 | Helper was renumbered. |
| O4123 | O4123 | For your control | 2 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R4.5A0.H6. | G65P7010X0.Y0.R4.5A0.H6. | G181 is not assigned on your control. |
| O4123 | O4123 | For your control | 6 | Sub call uses the new helper number | M98P8010 | M98P7123 | Helper was renumbered. |
| O5134 | O4134 | For your control | 1 | Program number O4134 is now O5134 | O4134(LOWER STANDPIPE FLANGE) | O5134(LOWER STANDPIPE FLANGE) | Eric's STANDPIPE FLG REWORK is already O4134. |
| O5134 | O4134 | For your control | 30 | Decimal point added to whole-number values | G00G90G54X8Y0S380M03 | G00G90G54X8.Y0S380M03 | Without the point your control reads Z1 as .0001 in., not 1 in. |
| O5134 | O4134 | For your control | 2 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R4.875A22.5H8. | G65P7010X0.Y0.R4.875A22.5H8. | G181 is not assigned on your control. |
| O7010 | O9010 | For your control | 1 | Program number O9010 is now O7010 | O9010(BOLT CIRCLE - G181) | O7010(BOLT CIRCLE) | O9010 on your machine is the dealer's TABLE PARK. |
| O7010 | O9010 | For your control | 2 | Title and how-to-use comments updated | (G181 X Y R A H - USE WITH CYCLE K0) | (G65 P7010 X Y R A H - USE WITH CYCLE K0) | Matches the new way it is called. Comment only. |
| O7011 | O9011 | For your control | 1 | Program number O9011 is now O7011 | O9011(INT THREAD MILL RH - G182) | O7011(INT THREAD MILL RH) | O9011 on your machine is the dealer's TABLE PARK SUB. |
| O7011 | O9011 | For your control | 3 | Title and how-to-use comments updated; one internal comment line removed | (G182 X Y Z R D Q E F) | (G65 P7011 X Y Z R D Q E F) | Matches the new way it is called. Comment only. |
| O7011 | O9011 | For your control | 8 | Work variables #150-#153 are now #30-#33 | N10#150=\[#7-#8\]/2(ORBIT RAD) | N10#30=\[#7-#8\]/2(ORBIT RAD) | Your control has no #150-#153 (it has #100-#149). The first use would alarm. |
| O7020 | O9020 | For your control | 1 | Program number O9020 is now O7020 | O9020(ENGRAVE 4 DIGIT SERIAL - M88) | O7020(ENGRAVE 4 DIGIT SERIAL) | The 9000 series on your machine is locked and stays locked. |
| O7020 | O9020 | For your control | 5 | Serial number counter #551 is now whichever counter the part program names: #530 bonnets, #531 valve bodies. Comments updated to match | #4=#551 | #4=#\[#1\] | Your control has no #551. Bonnets and valve bodies have separate number blocks; we keep them apart by running them on two machines. |
| O7020 | O9020 | For your control | 1 | Calls the digits by their new numbers | M98P\[8100+#6\] | M98P\[7100+#6\] | Digits are O7100-O7109 on your machine. |
| O7100 | O8100 | For your control | 1 | Program number O8100 is now O7100 | O8100(DIGIT 0) | O7100(DIGIT 0) | Eric's VISE STOP L is already O8100. The 8000 series is also edit-locked on your machine. |
| O7101 | O8101 | For your control | 1 | Program number O8101 is now O7101 | O8101(DIGIT 1) | O7101(DIGIT 1) | Eric's VISE STOP R is already O8101. The 8000 series is also edit-locked on your machine. |
| O7102 | O8102 | For your control | 1 | Program number O8102 is now O7102 | O8102(DIGIT 2) | O7102(DIGIT 2) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7103 | O8103 | For your control | 1 | Program number O8103 is now O7103 | O8103(DIGIT 3) | O7103(DIGIT 3) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7104 | O8104 | For your control | 1 | Program number O8104 is now O7104 | O8104(DIGIT 4) | O7104(DIGIT 4) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7105 | O8105 | For your control | 1 | Program number O8105 is now O7105 | O8105(DIGIT 5) | O7105(DIGIT 5) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7106 | O8106 | For your control | 1 | Program number O8106 is now O7106 | O8106(DIGIT 6) | O7106(DIGIT 6) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7107 | O8107 | For your control | 1 | Program number O8107 is now O7107 | O8107(DIGIT 7) | O7107(DIGIT 7) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7108 | O8108 | For your control | 1 | Program number O8108 is now O7108 | O8108(DIGIT 8) | O7108(DIGIT 8) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7109 | O8109 | For your control | 1 | Program number O8109 is now O7109 | O8109(DIGIT 9) | O7109(DIGIT 9) | Kept together with the other digits. The 8000 series is also edit-locked on your machine. |
| O7138 | O8010 | For your control | 1 | Program number O8010 is now O7138 | O8010(GASKET GROOVES FINISH - PUMPER FLG) | O7138(GASKET GROOVES FINISH - PUMPER FLG) | We have two different programs called O8010, one for 71-4123 and one for 71-4138, and load the right one for each job. Yours now have separate numbers and both stay loaded. The 8000 series is also edit-locked on your machine. |
| O7139 | O8012 | For your control | 1 | Program number O8012 is now O7139 | O8012(FACE CLEANUP + GROOVES - PUMPER FLG BACK) | O7139(FACE CLEANUP + GROOVES - PUMPER FLG BACK) | The 8000 series is edit-locked on your machine. |
| O7139 | O8012 | For your control | 1 | Sub call uses the new helper number | M98P8010 | M98P7138 | Helper was renumbered. |
| O7123 | O8010 | For your control | 1 | Program number O8010 is now O7123 | O8010(SPOTFACE 1.06 DIA X .09 DP - 4123) | O7123(SPOTFACE 1.06 DIA X .09 DP - 4123) | We have two different programs called O8010, one for 71-4123 and one for 71-4138, and load the right one for each job. Yours now have separate numbers and both stay loaded. The 8000 series is also edit-locked on your machine. |
| O4130 | O4130 | Shop edit | 1 | T4 seat depth .002 deeper: Z-.880 to Z-.882 | G01Z-.880F20. | G01Z-.882F20. | Seat band was measuring .002 shallow. Made 11/10/25, accepted 11/11/25. |
| O4130 | O4130 | Shop edit | 1 | T4 spring pass added at 6 in/min on the seat | (none) | G03I-1.94F6.(SPRING PASS) | Cleans up chatter. Made 11/10/25, accepted 11/11/25. |
| O4142 | O4142 | For your control | 1 | Sub O8020, called 7 times, is written out 7 times in the program | M98P8020L7 | (BONNET OPENING ROUGH - 7 LEVELS .35 DP) + 7 x 19 lines | This job runs from the card, and a card job cannot call a sub that is on the card. Written out, it takes no room in memory. |
| O4142 | O4142 | For your control | 1 | Serial number call M88 is now a direct call to O7020, with the counter named at the end | M88X-.4Y-5.1Z-.012R.1F12. | G65P7020X-.4Y-5.1Z-.012R.1F12.A531. | M88 is not assigned on your control. |
| O4142 | O4142 | For your control | 1 | Line M29 S\_\_\_ added ahead of each tapping cycle | G84G98X6.1Y4.45Z-1.3R.2F20. | M29S200  then  G84G98X6.1Y4.45Z-1.3R.2F20. | Your control needs M29 for rigid tapping. Ours is always rigid. Same speed and feed. |
| O4142 | O4142 | For your control | 1 | Thread mill call G182 is now a direct call to O7011 | G182X0.Y0.Z-2.45R.1D2.25Q.125E1.F9. | G65P7011X0.Y0.Z-2.45R.1D2.25Q.125E1.F9. | G182 is not assigned on your control. |
| O4143 | O4143 | For your control | 4 | Four repeat loops written out pass by pass: waterway rough (14 levels, both ends) and seat pocket step-out (6 steps, both ends). One comment removed | WHILE\[#501GT#503\]DO1 ... END1 | G01Z-.3F30. ... G01Z-4.15F30. | The job is too big for the memory that is left, so it runs from the card, and the control does not allow loops from the card (alarm 123). Restart after a stop is from the top. |
| O4143 | O4143 | For your control | 1 | Variables #501, #502 and #503 are no longer used | #501=#501-#502 | (gone) | On your machine these three hold the probe calibration. Our original would have overwritten it. |
| O4143 | O4143 | For your control | 4 | Bolt circle call G181 is now a direct call to O7010 | G181X0.Y0.R4.75A22.5H8. | G65P7010X0.Y0.R4.75A22.5H8. | G181 is not assigned on your control. |
| O4143 | O4143 | For your control | 2 | Thread mill call G182 is now a direct call to O7011 | G182X0.Y0.Z-3.7R.1D6.25Q.125E1.5F10. | G65P7011X0.Y0.Z-3.7R.1D6.25Q.125E1.5F10. | G182 is not assigned on your control. |
| O4147 | O4147 | None | - | No change | - | - | - |
| O4151 | O4151 | For your control | 39 | Decimal point added to whole-number values | G00G90G54X4Y0S500M03 | G00G90G54X4.Y0S500M03 | Without the point your control reads Z1 as .0001 in., not 1 in. |

… (9 more rows in the original file)

**Sheet: Memory and settings**

| Room in memory |   |   |   |
|---|---|---|---|
|   | Programs | Characters | Note |
| Machine total | 63 | 64000 | Commissioning record CR-0619 (160 m, 63 programs); characters are used plus free in the photos |
| In use at hand-over | 37 | 40140 | Program directory photos, 1/12/26. Anything Eric has added since is not in this figure |
| Free at hand-over | 26 | 23860 |   |
| Going into memory | 24 | 20786 | 8 weekly part programs and 16 helpers |
| Left after loading | 2 | 3074 | The control allots memory in blocks, so its own figure may read a little lower |
| Stays on the card | 8 | 51440 | O4147 alone is more than the memory that was free before loading. If the card will not run, the other seven can run from memory one at a time: see section D of the load sheet |
| Settings Eric changes (once) |   |   |   |
| Setting | Now (1/12/26) | Change to | Why |
| I/O CHANNEL on the setting page (same as parameter 20) | 0 | 4 | Points the control at the memory card instead of the RS-232 connector |
| Parameter 138 | 00000000 | 10000000 | Turns on running a job straight from the card (DNC operation with memory card) |
| Macro variable 530 | blank | 6419 | Next bonnet serial number (71-4120). Counts up by itself |
| Macro variable 531 | blank | 7214 | Next valve body serial number (71-4142). Counts up by itself |
| No other parameter or variable changes. Work offset EXT Z is raised only for a run above the part, then set back to 0. The 8000 and 9000 series locks stay on. Probe calibration (#500-#509) and the dealer's counters (#520, #521) are not touched. |   |   |   |

## EHV\_load\_sheet\_Eric.pdf

[Open the file](output/EHV_load_sheet_Eric.pdf) · PDF, 16 KB

```
--- page 1 of 3 ---
Elkhorn load sheet, January 22, 2026     Page 1 of 3
Load sheet: Elkhorn programs, VM-4020 (FANUC 21i-MB)
For Eric Espinoza. From Florence Bluff Foundry & Machine, January 22, 2026. Keys are in bold, soft keys in
[brackets].
Read first
•
Two numbers do not match your setup sheets. The sheets for 71-4134 and 71-4158 say O4134 and
O4158. Those numbers on this machine are your own jobs (standpipe rework, drain plate deburr). Ours are
O5134 and O5158.
•
Delete nothing and replace nothing. If the control says a number is already in use, stop and leave that one
out. The one exception is at the end of section D: if the card will not run, you may take out the Florence Bluff
part programs named there and load them back later.
•
Leave the 8000 and 9000 locks on. You never need them off.
•
Programs that start with 7 are helpers. The part programs call them. Never start one yourself.
•
These key steps were written without the manual for your machine. If a key or screen does not match, stop.
Look it up in the FANUC operator's manual before you go on.
•
Stuck? Call Sanjay Perkins at Florence Bluff:
A. Check the room (once)
1.
Copy all 32 files from the zip to the top level of the memory card, not in a folder. Do not format the card, and
leave the dealer's CNC-PARA and MACRO files on it.
2.
Put the card in the slot left of the screen. Mode to EDIT, program protect key open. Press PROG, [LIB] (some
screens say [DIR]).
3.
Read the FREE line. You need 24 programs and 20,786 characters. On January 12 it was 26 and 23,860. Write
yours here: programs ______ characters ________
4.
Page through the list. None of the 24 numbers in the table in section C should be there yet. If one is, do not load
that file. Tell Andrea.
5.
If you are short of room, delete nothing. Leave out files from the bottom of the table, O5134 first, then O4123,
then O4139. Those three also run straight from the card (section D).
B. Settings (once)
What
Now
Change to
Where
I/O CHANNEL
0
4
Setting page (step 2)
Parameter 138
00000000
10000000
Parameter page (step 3)
Macro variable 530 (next bonnet serial no.)
blank
6419
Macro page (step 5)
Macro variable 531 (next valve body serial no.)
blank
7214
Macro page (step 5)
1.
Mode to MDI. Press OFFSET SETTING, [SETTING]. Set PARAMETER WRITE to 1, press INPUT. Alarm 100
comes up. That is normal.
2.
Same page: set I/O CHANNEL to 4, press INPUT.
3.
Press SYSTEM, [PARAM]. Type 138, press [NO.SRH]. It should read 00000000. If it does, type 10000000 (a
one and seven zeros), press INPUT. If it does not, leave it as it is, do step 4, and tell Andrea.
4.
Back to the setting page. Set PARAMETER WRITE to 0. Hold CAN and press RESET to clear alarm 100. If the
control asks for power off, turn it off and on.
5.
Press OFFSET SETTING, the right arrow soft key, [MACRO]. Type 530, press [NO.SRH]. It should be blank.
Type 6419, press INPUT. Do the same for 531 with 7214. If either one is not blank, stop: something else is
using it.
6.
Do not change 500 to 509 (probe calibration) or 520 and 521 (dealer).
The serial numbers count up by themselves after each part. A practice run of O4121 or O4142 uses up a number
too. To redo one, or after a practice run, type the number you want next into 530 or 531.

--- page 2 of 3 ---
Elkhorn load sheet, January 22, 2026     Page 2 of 3
C. Load the 24 memory programs (once)
1.
Mode EDIT, protect key open. Press PROG. Press the right arrow soft key until [CARD] shows. Press [CARD].
The list of files on the card comes up.
2.
Press [(OPRT)], then [F READ].
3.
Find the file name in the list. Type the file number shown beside it on the screen (not the O number). Press [F
SET]. Every file name ends in .NC.
4.
Skip [O SET]. The program already has its number inside.
5.
Press [EXEC]. Tick it off below. Do the next one, in this order: down the first column, then the next.
6.
When done, press PROG, [LIB]. All 24 should be there. If nothing was added since January 12, it now reads 61
used, 2 free. Close the protect key.
File
Helper
Chars Done
File
Helper
Chars Done
File
Part program
Chars Done
O7010
Bolt circle
390
O7105
Digit 5
143
O4120
71-4120 Bonnet op 10
2,798
O7011
Thread mill
354
O7106
Digit 6
143
O4121
71-4120 Bonnet op 20
2,390
O7020
Serial number
333
O7107
Digit 7
100
O4126
71-4126 Stuffing op 10
2,909
O7100
Digit 0
118
O7108
Digit 8
184
O4127
71-4126 Stuffing op 20
2,006
O7101
Digit 1
86
O7109
Digit 9
143
O4138
71-4138 Pumper op 10
2,509
O7102
Digit 2
143
O7138
Gasket grooves 321
O4139
71-4138 Pumper op 20
1,776
O7103
Digit 3
181
O7139
Back face
251
O4123
71-4123 Weather cover
1,614
O7104
Digit 4
166
O7123
Spotface
181
O5134
71-4134 Standpipe fl.
1,547
D. Run a job straight from the card
These eight stay on the card. O4142, O4143, O4155 and O4162 use the helpers in memory, so do section C first.
1.
Card in the slot. It stays in until the part is finished.
2.
Mode to RMT (some panels say TAPE or DNC). Press PROG, the right arrow soft key, [DNC-CD].
3.
Type the file number shown beside the file. Press [(OPRT)], then [DNC-ST]. The name shows at DNC FILE
NAME. Check it is the right one.
4.
Press CYCLE START.
5.
For the next part, check DNC FILE NAME still shows the right file. If it does not, do step 3 again.
6.
If you stop part way, press RESET, retract by hand, and start again from the top. You cannot pick up in the
middle.
Test this on Friday, January 23. Running from the card has not been tried on this machine. Run O4162 above the
part (page 3 says how). Let it run right through to the end, past T5, T6 and T7. It does not call a helper until the
T5 holes, so a good start does not prove it. Tell Andrea the same day if there is no [DNC-CD], if the file will not start,
or if any alarm comes up, 123 included. Give her the alarm, program and line. Set EXT Z back to 0 after.
If the card will not run, every job except O4147 can still run from memory, one at a time:
To run this
Take out these first
[LIB] must then show at least
O4130, O4151, O4162 or O5158
Nothing
1 program, 2,100 characters free
O4155
O5134
1 program, 3,700 characters free
O4143
O4126, O4127
1 program, 6,000 characters free
O4142
O4126, O4127, O4138, O4139
1 program, 10,300 characters free
1.
Take out only the numbers named here. They are ours and they are on the card. Never take out a helper, one
of your own jobs, or a dealer or probe program.
2.
Mode EDIT, protect key open, PROG. Type one number, such as O4126. Check it, then press DELETE. If it
asks, press [EXEC]. Still short of room? Take out O4123 too.
3.
Load the job as in section C. Run it in MEM.
4.
Afterward, take the job out the same way and load back from the card what you took out. They come back as we
sent them, so make any change of your own again (such as #101 in O4127).

--- page 3 of 3 ---
Elkhorn load sheet, January 22, 2026     Page 3 of 3
E. What to run for each part
From memory: mode MEM, press PROG, type the O number, [O SRH], CYCLE START. Card jobs: section D.
Part
Op Setup
sheet
Run
this
From
Offset:
radius
Lift
Watch for
71-4120 Bonnet
10
O4120
O4120
Memory
33: .375
3.0
20
O4121
O4121
Memory
34: .375
4.5
Engraves the serial no. from 530. T3 roughs at F14. If it
chatters, turn feed override to 60 or 70% for T3 only. T5
drains go to Z-1.21. That clears our fixture plate #2 by .09,
so check yours. T5 comes down to .10 above the face at
X4.25 and X-4.25, Y1.1. Clamps there must sit lower.
71-4123 Weather cover
10
O4123
O4123
Memory
33: .3125
2.0
71-4126 Stuffing box
10
O4126
O4126
Memory
33: .500
5.5
20
O4127
O4127
Memory
33: .375
2.5
Cuts two boxes, G54 and G55. For one box, change #101=2
to #101=1 near the top. Keep centers within 27 in.
71-4134 Standpipe fl.
10
O4134
O5134
Memory
33: .500
3.0
Not O4134. That is your rework job.
71-4138 Pumper flange
10
O4138
O4138
Memory
33: .500
3.5
20
O4139
O4139
Memory
33: .500
2.5
71-4130 Seat ring
10
O4130
O4130
Card
33: .375
2.0
71-4142 Valve body
10
O4142
O4142
Card
-
3.5
Engraves the serial no. from 531.
20
O4143
O4143
Card
33: .500
5.5
Two ends, G54 and G55. Centers within 25 in.
71-4147 Gate wedge
10
O4147
O4147
Card
-
3.5
Long file. Will not fit in memory.
71-4151 Operating nut
10
O4151
O4151
Card
-
4.0
71-4155 Inlet shoe
10
O4155
O4155
Card
33: .500
4.0
71-4158 Drain plate
10
O4158
O5158
Card
-
2.0
Not O4158. That is your deburr job. Three plates, G54,
G55, G56, within 32 in. end to end.
71-4162 Breakaway fl.
10
O4162
O4162
Card
33: .375
2.5
T4 notches go to Z-.310. Measure notch depth on the first
part before you run a second.
First part on each program
None of these has run on your machine. The cuts are our released ones, but tool lengths, offsets and fixtures are
new. Run it once above the part (steps 1 to 4), then single block with rapid turned down. Watch the first tapped hole.
Measure everything before the second part.
1.
Press OFFSET SETTING, [WORK]. Put the cursor on Z under No. 00 (EXT). It should read 0. If not, stop and ask
before you go on.
2.
Type the Lift from the table with its decimal point (O4162: 2.5), press INPUT. Every tool now stays at least 1 in.
above the part face, on G54, G55 and G56. Do not change those.
3.
Run the program. If a Z over travel alarm (500) comes up, the lift does not fit. Press RESET, do step 4, then go to
single block.
4.
Set EXT Z back to 0 and check it before you cut, set a tool or run any other job.
Finish end mill radius: before each job, put the cutter's measured radius (not diameter) in the GEOM (D) column of
the offset number in the table. The table shows the radius of a new cutter. The offset number is not the tool number,
and 33 changes from job to job. If it is blank, the bore cuts oversize by the cutter's full diameter. A run above the part
will not show it.
If an alarm comes up
Alarm
What it means here
What to do
073
Number already in memory. Nothing was
overwritten.
Skip that file. Do not delete the old one. Tell Andrea.
070 or 072
Memory is full, or too many programs.
Stop loading. See section A, step 5.
085, 086 or 087
Control is looking at the cable, not the card.
I/O CHANNEL must be 4 (section B, step 2).
078
A helper is missing.
Check the list in section C. Load the one not ticked.
100
PARAMETER WRITE is still 1.
Set it to 0. Hold CAN, press RESET.
123
Something in this job will not run from the card.
RESET, retract by hand. Tell Andrea the same day. Then
see the end of section D. O4127 always runs from memory.
Anything else
Stop. Write down the alarm, program and line.
Call us (number on page 1) or tell Andrea.
```

## EHV\_memory\_card.zip

[Open the file](output/EHV_memory_card.zip) · ZIP archive, 21 KB

```
O4120.NC  (2,802 bytes)
O4121.NC  (2,394 bytes)
O4123.NC  (1,618 bytes)
O4126.NC  (2,913 bytes)
O4127.NC  (2,010 bytes)
O4130.NC  (1,684 bytes)
O4138.NC  (2,513 bytes)
O4139.NC  (1,780 bytes)
O4142.NC  (9,985 bytes)
O4143.NC  (5,765 bytes)
O4147.NC  (24,960 bytes)
O4151.NC  (1,771 bytes)
O4155.NC  (3,525 bytes)
O4162.NC  (2,021 bytes)
O5134.NC  (1,551 bytes)
O5158.NC  (1,761 bytes)
O7010.NC  (394 bytes)
O7011.NC  (358 bytes)
O7020.NC  (337 bytes)
O7100.NC  (122 bytes)
O7101.NC  (90 bytes)
O7102.NC  (147 bytes)
O7103.NC  (185 bytes)
O7104.NC  (170 bytes)
O7105.NC  (147 bytes)
O7106.NC  (147 bytes)
O7107.NC  (104 bytes)
O7108.NC  (188 bytes)
O7109.NC  (147 bytes)
O7123.NC  (185 bytes)
O7138.NC  (325 bytes)
O7139.NC  (255 bytes)
```
