# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Antivirus\_work\_plan\_2026-09-16.xlsx

[Open the file](output/Antivirus_work_plan_2026-09-16.xlsx) · Excel workbook, 38 KB

**Sheet: Start now**

| Start here: Wednesday, September 16 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Alexander: do steps 1 to 4 the moment you open this, whatever the clock says, then carry on in order. If you open this after 10:00 AM, keep the order and let the times slide, but keep SEM-01 and everything with an evening time today. |   |   |   |   |   |   |   |
| Three things not to do: do not wipe TEN-02. Do not free disk space on RLY-LAB before step 12 gives seven yeses. Do not put agent 11.6.0 on anything else. |   |   |   |   |   |   |   |
| All times are local (Eastern). Letters A to E refer to the How to sheet. Later days are on the Later steps sheet. |   |   |   |   |   |   |   |
| Step | Day | Start | Computer or system | Do this | Why, and why here | Who | Done (time, initials) |
| 1 | 2026-09-16 | 10:00 | WS-17 | Pull the network cable and turn Wi-Fi off. Leave it switched ON. Do not restart, scan, update or wipe it. Put a "do not use" note on it. Go by the name WS-17, not by an IP address: addresses moved on Monday and the old one now belongs to WS-09. | Payroll PC, infected since Thu Sep 10, 3:46 PM. Last seen calling out at 6:47 this morning. | A. Montgomery |   |
| 2 | 2026-09-16 | 10:05 | LT-05 (also LT-03, LT-06) | Phone J. Mendez: was MTR\_882134\_signed.zip from hamiltonbar-docs.com opened on the laptop? If yes or not sure: shut it down now and reset the J. Mendez password. Either way, all three field laptops stop reading mail today (phones are fine) and come to the IT bench on Friday before joining our … | J. Mendez was sent the same message as E. Hollis on Sep 10. The laptop is away, so neither the console nor our DNS log can show whether it is infected. Its last antivirus update was Aug 27. | N. Haddad |   |
| 3 | 2026-09-16 | 10:10 | Mail, DNS, firewall | 1. Delete both bad messages from every mailbox (6 copies, list on the Evidence sheet).<br>2. Block the sender domain hamiltonbar-docs.com. The real supplier is hamiltonbar.ca: leave that open.<br>3. On the gateway, change password-protected archives from "deliver" to hold, and release genuine ones … | The message was still being delivered on Monday. Nine genuine locked zips came in between Sep 1 and 16, so releasing by hand is manageable. | N. Haddad, with A. Montgomery |   |
| 4 | 2026-09-16 | 10:10 | SEM-XFER stick (blue) | Collect it from Igor, bag it, label it "infected". It goes in no computer again. Do not use it for the standalones. From now until step 13 nothing is plugged into SEM-01. If a file exists only on this stick, tell me. Do not open it. | It carried the worm to WS-22 on Sep 9, 11 and 14. The clean result Igor got on Monday does not clear it. | A. Montgomery |   |
| 5 | 2026-09-16 | 10:20 | LT-01 | Switch on, take content to 30337 or later, move it from Pilot to the Field policy, confirm the C:\\Program Files exclusion has gone, then run a full scan. If clean, give it to E. Hollis by noon as the payroll computer. | It has the new engine but stopped at content 30331, which has no record for this loader. | A. Montgomery |   |
| 6 | 2026-09-16 | 10:35 | E. Hollis's accounts | From a different PC: reset the Windows, Microsoft 365, LIMS and VPN passwords, sign the account out everywhere, confirm two-step sign-in, and delete any mail rules E. Hollis does not recognize. E. Hollis changes the bank password from LT-01, with the bank on the phone. | Treat every password saved on WS-17 as stolen. | A. Montgomery |   |
| 7 | 2026-09-16 | 10:45 | Instruments policy and RLY-LAB | 1. Instruments policy: change engine\_updates from auto to MANUAL.<br>2. RLY-LAB: take "engine:recommended" and "agent:recommended" out of its channels, leaving "content".<br>DO NOT free any disk space on RLY-LAB yet. | EP-6300 is queued behind the full disk. Free the space first and it installs itself on every instrument, CRP-01 included. It can hold file writes for 90 seconds. After 30 seconds the creep frames unload and the test is void. | A. Montgomery |   |
| 8 | 2026-09-16 | 11:00 | Pilot policy (WS-01, TEN-02) | 1. WS-01: move to Office.<br>2. TEN-02: move to a new policy, "Instruments 11.6". Copy Instruments, then set Device Control OFF, engine MANUAL, removable scan ON, and remove the E: and F: exclusions.<br>3. Delete the C:\\Program Files exclusion. Full scan on WS-01 tonight. | That exclusion leaves Program Files unchecked. Do not put TEN-02 back in the normal Instruments policy: Device Control there blocks its licence key on agent 11.6.0. | A. Montgomery |   |
| 9 | 2026-09-16 | 11:15 | MGW-01 | Install EP-6300. Mail queues for about two minutes. Method A. | Gateway is on 8.2, so it can take the engine now. | A. Montgomery |   |
| 10 | 2026-09-16 | 11:30 | WS-08, WS-09, WS-07, WS-10 | The PCs behind the other mailboxes that got the message. Ask each user if they opened it. If yes, treat as step 1.<br>WS-08, WS-09: method A. WS-07: method B (reboot).<br>WS-10 has been off since Sep 10: switch on, content first, then method A. | Neither these PCs nor any other office PC except WS-17 shows the call-outs, but these users may still have the message. | A. Montgomery |   |
| 11 | 2026-09-16 | 12:15 | Standalone policy, kits, WS-22 | 1. Standalone policy: remove the D: and E: exclusions and turn removable scan ON.<br>2. Build an offline kit with content and policy ONLY. Leave the engine out.<br>3. Put it on a new stick labelled KIT-SEM. Label a second new stick for Igor's images.<br>4. Start a full scan on WS-22. | With the old policy a scan on SEM-01 would skip D: and E:. WS-22 used the stick before it had a record for this worm. | A. Montgomery |   |
| 12 | 2026-09-16 | 12:50 | Seven instruments | In the console, confirm TEN-01, HRD-01, CVN-01, CRP-01, OES-01, ICP-01 and MET-01 have each checked in since 10:45 and show engine updates MANUAL. Write down the seven times. Any missing: wait, and do not do step 16. | Since the relay filled up, the log shows them checking in once a day, around 6:30 AM. If they have not done so by now, force a check-in from the console, or wait for Thursday morning. | A. Montgomery |   |
| 13 | 2026-09-16 | 13:00 | SEM-01 | Luz approves by phone first (QP-14 class E). Method D: kit, full scan of all drives, remove the worm, scan again, compare the scopecon.exe hash. Igor's 2 h check then runs 3:00 to 5:00 PM. NEVER install EP-6300 or agent 11.4.5 here.<br>If it runs late: clean this evening, check Thursday 8:00 AM, … | Free this afternoon, booked all day Thursday and Friday morning for the report going to counsel. | A. Montgomery; check by I. Bell |   |
| 14 | 2026-09-16 | 13:45 | TEN-02 | Luz agrees first (QP-08). Restore TenCtl.exe from quarantine. Confirm its SHA-256 is 630cad15...c5f69c (full value on the Evidence sheet). Confirm content is 30337 or later, then scan the TenCtl folder. It should come up clean. Start TenCtl once to see it finds the key. Do not wipe. | False alarm: the file matches the validated copy exactly, and Halvard withdrew the record on Sep 13. | A. Montgomery |   |
| 15 | 2026-09-16 | 14:00 | All computers | Search every PC and server for the scheduled task "OneDrive Reporting Sync" and for new programs in user profiles. Check MET-01 in person. Review VPN, Microsoft 365, FS-01, LIMS-01 and firewall logs since Sep 10 for E. Hollis's account and the three domains. | The DNS log covers office addresses only. Lab PCs, servers and laptops on the road are not in it. | N. Haddad |   |
| 16 | 2026-09-16 | 15:45 | RLY-LAB | ONLY if step 12 gave seven yeses: clear the old Windows images from D: (3 GB needed, 40 GB available), then run a sync. If step 12 is incomplete, leave it until Thursday morning. | Lab computers have had no new content since Sep 5. | A. Montgomery |   |
| 17 | 2026-09-16 | 16:00 | Seven instruments | Walk round with each section for the 15-minute function check, between samples, and enter it in the IT log. For CRP-01, look only: the logger is running and the last reading is recent. Touch nothing. | The policy change is QP-14 class 1, so the check is due the same day. If it only arrives Thursday morning, do the check Thursday. | A. Montgomery with sections |   |
| 18 | 2026-09-16 | 17:00 | Approvals | Collect from Luz: change request for FS-01 and LIMS-01, the SEM-01 phone approval, and the TEN-02 decision. See the Approvals sheet. | Signed today, the servers can be done Friday evening. Signed later, they slip past the weekend. | N. Haddad |   |
| 19 | 2026-09-16 | 17:15 | WS-02, 03, 05, 06, 12, 16, 22, 27 | Method A. Ask users by 3:00 PM to leave these PCs on. WS-22 only after its full scan is clean. | Payables, managers and front desk first. | A. Montgomery |   |
| 20 | 2026-09-16 | 18:00 | WS-11, 15, 20, 23 | Method B. EP-6300 will not install on these until agent 11.4.5 is on (it stops with code 1638). Ask users by 3:00 PM to leave them on. | Older agents. Each needs one reboot. | A. Montgomery |   |
| 21 | 2026-09-16 | 18:45 | Servers policy | Turn tamper protection ON. Check LIMS-01 and FS-01 for 15 minutes and enter it in the IT log. | Off since the LIMS install in November 2025. The gang behind this loader switches antivirus off first. | A. Montgomery |   |

**Sheet: All computers**

| Every computer: what to do and when |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 52 computers in the asset register, in the order to work. The day and time are for the main update; anything needed before that is written in "What to do". Agent, engine and content are from the console at 7:30 AM on September 16. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Do not rely on "Up to date" in the console. It only compares a computer with our own relay. A computer can stop this week's loader only with engine 6300 AND content 30337 or later. Today that is WS-01 and TEN-02. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Count by type of work |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Engine only |   |   | 38 |   |   |   |   |   |   |   |   |   |   |   |   |
| Agent 11.4.5, then engine |   |   | 7 |   |   |   |   |   |   |   |   |   |   |   |   |
| New install |   |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| No engine change |   |   | 5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Total |   |   | 52 |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Computer | User or place | QP-14 cat. | Agent now | Engine now | Content now | Stops the new loader today? | Type of work | What to do | Restart | Day | Start | Finish | Section check (hours) | Approval needed |
| 1 | WS-17 | E. Hollis | C | 11.4.5 | 6210 | 30341 | No: old engine | New install | TODAY: take off the network, leave on (step 1). Fri Sep 18, 9:00 AM: disk image. Mon Sep 21, 11:00 AM: wipe, clean Windows, agent 11.4.5, content, EP-6300. | Full rebuild Mon Sep 21 | 2026-09-16 | 10:00 | 10:05 |   | Frances: counsel and insurer agree before the wipe |
| 2 | LT-05 | J. Mendez | C | 11.4.2 | 6210 | 30245 | No: old engine | Agent 11.4.5, then engine | PHONE TODAY (step 2). At the bench, off the network: check for infection, content by offline kit, full scan, then method B. | One reboot | 2026-09-18 | 16:00 | 18:00 |   | None |
| 3 | LT-01 | IT loaner | C | 11.4.5 | 6300 | 30331 | No: old content | No engine change | Engine already done. Content to 30337 or later, move to Field policy, full scan. Then lend to E. Hollis for payroll. | No | 2026-09-16 | 10:20 | 12:00 |   | None |
| 4 | WS-01 | A. Montgomery | C | 11.4.5 | 6300 | 30341 | Yes, but not in Program Files | No engine change | Engine already done. Move to Office policy, drop the Program Files exclusion, full scan tonight. | No | 2026-09-16 | 11:00 | 11:15 |   | None |
| 5 | MGW-01 | Server closet | C | n/a | 6210 | 30341 | No: old engine | Engine only | EP-6300. Hold password-protected archives. | Service only, mail queues 2 min | 2026-09-16 | 11:15 | 11:30 |   | None |
| 6 | WS-07 | Receiving bench | C | 11.4.2 | 6210 | 30341 | No: old engine | Agent 11.4.5, then engine | Ask if the bad message was opened. Agent 11.4.5, reboot, content, then EP-6300. Method B. | One reboot | 2026-09-16 | 11:30 | 12:15 |   | None |
| 7 | WS-08 | Estimating 1 | C | 11.4.5 | 6210 | 30338 | No: old engine | Engine only | Ask if the bad message was opened. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 11:30 | 12:15 |   | None |
| 8 | WS-09 | Sales 1 | C | 11.4.4 | 6210 | 30338 | No: old engine | Engine only | Ask if the bad message was opened. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 11:30 | 12:15 |   | None |
| 9 | WS-10 | Sales 2 | C | 11.4.5 | 6210 | 30314 | No: old engine | Engine only | Off since Sep 10. Switch on. Ask if the bad message was opened. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 11:30 | 12:15 |   | None |
| 10 | SEM-01 | Metallography lab | A | 11.4.3 | 6210 | 30217 | No: old engine | No engine change | Almost certainly has the USB worm. Content and policy kit, full scan, clean, hash. Method D. NEVER EP-6300 or 11.4.5: its Windows 7 cannot load the new drivers, and antivirus would stop working silently. | No | 2026-09-16 | 13:00 | 17:00 | 2 | Luz: by phone (class E), in writing by Thu |
| 11 | TEN-02 | Mechanical lab | A | 11.6.0 | 6300 | 30341 | Yes, but not in Program Files | No engine change | Not infected. Restore TenCtl.exe, new policy, scan. Stays on 11.6.0 with Device Control off until 11.6.1. | No | 2026-09-16 | 13:45 | 14:45 | 1.5 | Luz: QP-08 record. 1.5 h check Thu 8:00 AM, in use about 9:30 AM |
| 12 | WS-02 | F. Evans | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 13 | WS-03 | L. Ortiz | C | 11.4.5 | 6210 | 30338 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 14 | WS-05 | N. Haddad | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 15 | WS-06 | D. Oliver | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 16 | WS-12 | Drafting / CAD | C | 11.4.5 | 6210 | 30338 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. Stays on 11.4.5: the SolidWorks licence key would stop on 11.6.0. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 17 | WS-16 | Accounts 2 | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 18 | WS-22 | Metallography desk (I. Bell) | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Full scan today from 12:15 PM. When clean: Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 19 | WS-27 | Reception | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-16 | 17:15 | 18:00 |   | None |
| 20 | WS-11 | Machine shop | C | 11.4.1 | 6210 | 30338 | No: old engine | Agent 11.4.5, then engine | Agent 11.4.5, reboot, content, then EP-6300. Method B. | One reboot | 2026-09-16 | 18:00 | 18:45 |   | None |
| 21 | WS-15 | Sample prep | C | 11.4.2 | 6210 | 30341 | No: old engine | Agent 11.4.5, then engine | Agent 11.4.5, reboot, content, then EP-6300. Method B. | One reboot | 2026-09-16 | 18:00 | 18:45 |   | None |
| 22 | WS-20 | Shipping | C | 11.4.1 | 6210 | 30341 | No: old engine | Agent 11.4.5, then engine | Agent 11.4.5, reboot, content, then EP-6300. Method B. | One reboot | 2026-09-16 | 18:00 | 18:45 |   | None |
| 23 | WS-23 | Records / archive | C | 11.4.2 | 6210 | 30338 | No: old engine | Agent 11.4.5, then engine | Agent 11.4.5, reboot, content, then EP-6300. Method B. | One reboot | 2026-09-16 | 18:00 | 18:45 |   | None |
| 24 | WS-13 | Report typing 1 | C | 11.4.4 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 08:30 | 09:30 |   | None |
| 25 | WS-14 | Report typing 2 | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 08:30 | 09:30 |   | None |
| 26 | WS-18 | Mechanical desk | C | 11.4.3 | 6210 | 30338 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 08:30 | 09:30 |   | None |
| 27 | WS-21 | Chemistry desk | C | 11.4.5 | 6210 | 30338 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 08:30 | 09:30 |   | None |
| 28 | WS-24 | Quality desk | C | 11.4.4 | 6210 | 30338 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 08:30 | 09:30 |   | None |
| 29 | WS-25 | Field scheduling | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 08:30 | 09:30 |   | None |
| 30 | LT-02 | F. Evans (travel) | C | 11.4.5 | 6210 | 30338 | No: old engine | Engine only | Owner brings it to the bench. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 09:30 | 11:30 |   | None |
| 31 | LT-04 | Sales 1 (travel) | C | 11.4.4 | 6210 | 30333 | No: old engine | Engine only | Bring to the bench. Ask if the bad message was opened. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 09:30 | 11:30 |   | None |
| 32 | LT-07 | L. Ortiz (travel) | C | 11.4.5 | 6210 | 30338 | No: old engine | Engine only | Owner brings it to the bench. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 09:30 | 11:30 |   | None |
| 33 | LT-08 | Spare | C | 11.4.3 | 6210 | 30337 | No: old engine | Engine only | Switch on at the bench. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 09:30 | 11:30 |   | None |
| 34 | WS-19 | Conference room | C | 11.4.5 | 6210 | 30336 | No: old engine | Engine only | Switch on at the bench. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 09:30 | 11:30 |   | None |
| 35 | WS-26 | Training bench | C | 11.4.3 | 6210 | 30318 | No: old engine | Engine only | Off since Sep 11, at content 30318, the build with the false alarm in it. Content FIRST, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 09:30 | 11:30 |   | None |
| 36 | DC-01 | Server closet | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 18:00 | 19:00 |   | None |
| 37 | RLY-LAB | Server closet | C | 11.4.5 | 6210 | 30286 | No: old engine | Engine only | TODAY: free disk space, but only in step 16. Thursday: Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 18:00 | 19:00 |   | None |
| 38 | RLY-OFC | Server closet | C | 11.4.5 | 6210 | 30341 | No: old engine | Engine only | Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-17 | 18:00 | 19:00 |   | None |
| 39 | LT-03 | Field crew A | C | 11.4.5 | 6210 | 30274 | No: old engine | Engine only | No mail on it until then. At the bench, off the network: check for infection, content by offline kit, full scan, EP-6300. Method A. | No reboot (short pause) | 2026-09-18 | 16:00 | 18:00 |   | None |
| 40 | LT-06 | Field crew B | C | 11.4.4 | 6210 | 30307 | No: old engine | Engine only | No mail on it until then. At the bench, off the network: check for infection, content by offline kit, full scan, EP-6300. Method A. | No reboot (short pause) | 2026-09-18 | 16:00 | 18:00 |   | None |
| 41 | FS-01 | Server closet | B | 11.4.4 | 6210 | 30341 | No: old engine | Engine only | Tamper protection on today. Content 30337 or later first, then EP-6300. Method A. | No reboot (short pause) | 2026-09-18 | 18:15 | 18:45 |   | Luz: change request signed TODAY; backup checked Friday |
| 42 | LIMS-01 | Server closet | B | 11.4.4 | 6210 | 30341 | No: old engine | Engine only | Tamper protection on today. Stop LIMS, EP-6300, start LIMS, print a report. Method A. | No reboot (short pause) | 2026-09-18 | 18:45 | 19:30 |   | Luz: change request signed TODAY; backup checked Friday |
| 43 | WS-04 | (Reception, old) | C | 11.3.7 | 6210 | 30094 | n/a | No engine change | Nothing to update: retired and wiped. Remove it from the console and confirm the recycler has it. | No | 2026-09-19 | 08:00 |   |   | None |
| 44 | ICP-01 | Chemistry lab | A | 11.4.5 | 6210 | 30286 | No: old engine | Engine only | EP-6300, scan the program folder, compare the program hash. Method C. | No reboot (short pause) | 2026-09-25 | 08:00 | 11:30 | 3 | Luz: change request signed by Mon Sep 21 |
| 45 | XRD-01 | Metallography lab | A | 11.4.3 | 6210 | 30217 | No: old engine | Engine only | Mon Sep 21, 8:30 AM: KIT-XRD stick, content and policy, full scan. Sep 25: EP-6300 from the same stick. Method C. | No reboot (short pause) | 2026-09-25 | 08:30 | 11:00 | 2 | Luz: change request signed by Mon Sep 21; written agreement for Sep 21 settings |
| 46 | CVN-01 | Mechanical lab | A | 11.4.3 | 6210 | 30286 | No: old engine | Engine only | EP-6300, scan the program folder, compare the program hash. Method C. | No reboot (short pause) | 2026-09-25 | 09:00 | 10:20 | 1 | Luz: change request signed by Mon Sep 21 |
| 47 | HRD-01 | Mechanical lab | A | 11.4.5 | 6210 | 30286 | No: old engine | Engine only | EP-6300, scan the program folder, compare the program hash. Method C. | No reboot (short pause) | 2026-09-25 | 10:30 | 11:50 | 1 | Luz: change request signed by Mon Sep 21 |
| 48 | TEN-01 | Mechanical lab | A | 11.4.3 | 6210 | 30286 | No: old engine | Engine only | EP-6300, scan the program folder, compare the program hash. Method C. | No reboot (short pause) | 2026-09-25 | 13:00 | 14:50 | 1.5 | Luz: change request signed by Mon Sep 21 |
| 49 | MET-01 | Metallography lab | A | 11.4.5 | 6210 | 30286 | No: old engine | Engine only | TODAY: no Outlook or browser on this PC, and block its internet at the firewall. Sep 25: EP-6300, scan, hash. Method C. | No reboot (short pause) | 2026-09-25 | 13:30 | 14:50 | 1 | Luz: change request signed by Mon Sep 21 |
| 50 | OES-01 | Chemistry lab | A | 11.4.1 | 6210 | 30286 | No: old engine | Agent 11.4.5, then engine | Agent 11.4.5, reboot, content, EP-6300 (method B), then scan and hash as in method C. | One reboot | 2026-09-30 | 08:00 | 11:00 | 2 | Luz: change request signed by Mon Sep 21 |

… (3 more rows and more columns in the original file)

**Sheet: Later steps**

| Later steps: Thursday, September 17 onward |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Numbering carries on from Start now. Lab slots are free on Danielle's booking sheet today. Ask her to hold them (list on the Approvals sheet). |   |   |   |   |   |   |   |
| Step | Day | Start | Computer or system | Do this | Why, and why here | Who | Done (time, initials) |
| 22 | 2026-09-17 | 08:00 | TEN-02 | Load cell and extensometer check, one reference bar (1.5 h). Form F-14-2 signed, frame released at about 9:30 AM. | Frame back in service. Nothing was tested on it since Friday, so there are no results to review. | D. Oliver's section |   |
| 23 | 2026-09-17 | 08:00 | RLY-LAB, lab PCs | Confirm RLY-LAB is on current content and TEN-01, HRD-01, CVN-01, CRP-01, OES-01, ICP-01 and MET-01 have followed, all still on engine 6210. Then scan MET-01, including drive E:. | If any lab PC shows 6300, stop and call me. | A. Montgomery |   |
| 24 | 2026-09-17 | 08:30 | WS-13, 14, 18, 21, 24, 25 | Method A. One short pause for the user, no reboot. | Rest of the office. | A. Montgomery |   |
| 25 | 2026-09-17 | 09:30 | WS-19, WS-26, LT-08, LT-02, LT-07, LT-04 | Hands-on at the bench: switch on, content to 30337 or later FIRST, then method A. Ask Sales 1 if the message was opened on LT-04. | WS-26 stopped at content 30318. With the new engine, that build would raise the same false alarm TEN-02 had. | A. Montgomery |   |
| 26 | 2026-09-17 | 10:00 | NAS-01 | Copy last night's backups to a SECOND USB disk, open a few files to test it, unplug it, give it to Frances for the safe. Keep the Aug 31 disk as it is. | The offline copy is 17 days old and would be what we rebuild from. Finish before Friday evening. | A. Montgomery |   |
| 27 | 2026-09-17 | 10:30 | Halvard case 88391 | Send Sergio George the list on the Approvals sheet. Deadline: noon Eastern, Friday Sep 18. Ask for written confirmation. | After that the list is closed. | N. Haddad |   |
| 28 | 2026-09-17 | 12:00 | LT-01 | Payroll goes to the bank from LT-01 by noon. Compare every direct-deposit account with a list that did not come from WS-17. | If the payroll software exists only on WS-17, ask the bank for another route. Do not reconnect WS-17. | E. Hollis |   |
| 29 | 2026-09-17 | 13:00 | Office | Finish any office PC missed so far. All office desktops done by 5:00 PM, except WS-17. | In the cases reported, most encryption started on a Friday night or weekend. | A. Montgomery |   |
| 30 | 2026-09-17 | 17:00 | Category A computers | Last moment for settings changes without Luz's written agreement. The restricted period runs Friday Sep 18 to close of Thursday Sep 24. | QP-14 section 4. | A. Montgomery |   |
| 31 | 2026-09-17 | 18:00 | RLY-OFC, RLY-LAB, DC-01 | Method A, one at a time. Check sign-in, DNS and DHCP after DC-01. No reboot. | Category C, so no change request. | A. Montgomery |   |
| 32 | 2026-09-18 | 09:00 | WS-17, FS-01, LIMS-01 | 1. Take a full disk image of WS-17 and store it offline.<br>2. Check that Thursday night's backups of FS-01 and LIMS-01 open, and write it down for QP-14.<br>3. Ask Danielle to confirm RuptLog writes to CRP-01's own disk, not FS-01. If it uses FS-01, postpone FS-01. | The image is the evidence. The checked backup is a condition for tonight. | A. Montgomery |   |
| 33 | 2026-09-18 | 16:00 | LT-03, LT-05, LT-06 | At the bench, network and Wi-Fi off. Look for the scheduled task in step 15. Then content by offline kit, full scan, and only then connect.<br>LT-03, LT-06: method A. LT-05: method B.<br>Any sign of infection: treat as step 1. | Crew due about 4:00 PM. LT-05 is the one that was sent the message. | A. Montgomery |   |
| 34 | 2026-09-18 | 18:15 | FS-01 | Method A. File writes may pause for up to 90 seconds. Check shares open. Needs Luz's signature from Wednesday. | Outside 7:00 AM to 6:00 PM, as QP-14 requires for category B. | A. Montgomery |   |
| 35 | 2026-09-18 | 18:45 | LIMS-01 | Method A. Stop the LIMS service first and start it afterwards. Open a job and print one report. Finish before the 10:00 PM backup. | Same. | A. Montgomery |   |
| 36 | 2026-09-18 | 20:00 | All | Check the console, VPN, firewall and mail logs at 8:00 PM, then morning and evening on Saturday and Sunday.<br>If files start to lock: pull the network cables of FS-01, LIMS-01 and NAS-01 and phone me. | Five to nine days from Sep 10 is Sep 15 to 19. | N. Haddad |   |
| 37 | 2026-09-19 | 08:00 | Spare morning | Any category C computer not finished. No lab computers. |   | A. Montgomery |   |
| 38 | 2026-09-21 | 08:30 | XRD-01 | First start after the tube work. New stick labelled KIT-XRD, content and policy only. Full scan of all drives, then a 15-minute function check. Back to Igor at about 11:00 AM. | Content may be loaded at any time. The policy change needs Luz's written agreement because it falls in the restricted period. | A. Montgomery |   |
| 39 | 2026-09-21 | 11:00 | WS-17 | Only after the image is checked and Frances confirms counsel and the insurer agree: wipe, clean Windows, agent 11.4.5, content, EP-6300. Restore documents only, no programs. Then back to E. Hollis. | Updating an infected PC does not undo the infection. | A. Montgomery |   |
| 40 | 2026-09-21 | 17:00 | Approvals | Luz's signatures on the change requests for the nine lab computers below. | Must be at least two working days ahead, and the assessors are here from Tuesday. | N. Haddad |   |
| 41 | 2026-09-22 | 08:00 | Lab | Sep 22 to 24: no changes to any lab computer. Check the console each morning. | A2LA assessment. | A. Montgomery, N. Haddad |   |
| 42 | 2026-09-25 | 07:30 | RLY-LAB, Instruments policy | 1. Confirm all seven still say engine updates MANUAL.<br>2. Put "engine:recommended" back on RLY-LAB and sync.<br>3. Make a policy "Instruments USB": copy of Instruments, removable scan ON, no E: or F: exclusion. Move each instrument into it as you update it. CRP-01 stays where it is. | Needed before the instruments can be updated one by one. | A. Montgomery |   |
| 43 | 2026-09-25 | 08:00 | ICP-01 | Method C. Check 8:30 to 11:30 AM (3 h). | Morning free on the booking sheet. | A. Montgomery; Chemistry |   |
| 44 | 2026-09-25 | 08:30 | XRD-01 | Method C, with the engine on the KIT-XRD stick. Check 9:00 to 11:00 AM (2 h). | Morning free. | A. Montgomery; I. Bell |   |
| 45 | 2026-09-25 | 09:00 | CVN-01 | Method C. Check 9:20 to 10:20 AM (1 h). | Morning free. | A. Montgomery; Mechanical |   |
| 46 | 2026-09-25 | 10:30 | HRD-01 | Method C. Check 10:50 to 11:50 AM (1 h). | All day free. | A. Montgomery; Mechanical |   |
| 47 | 2026-09-25 | 13:00 | TEN-01 | Method C. Check 1:20 to 2:50 PM (1.5 h). | Afternoon free. | A. Montgomery; Mechanical |   |
| 48 | 2026-09-25 | 13:30 | MET-01 | Method C. Check 1:50 to 2:50 PM (1 h). Mail and web may be used again after this. | Afternoon free. | A. Montgomery; Metallography |   |
| 49 | 2026-09-26 | 08:00 | SEM-01; spare | SEM-01: fresh content kit (no engine). After this, the last Friday of each month. Spare slot for MET-01 if Friday ran over. | Microscope free this morning. You are away Monday and Tuesday. | A. Montgomery |   |
| 50 | 2026-09-30 | 08:00 | OES-01 | Method B, then the scan and hash check from method C. Check 9:00 to 11:00 AM (2 h). | First free morning when Chemistry and you are both here. Old-engine content ends tonight, by 7:59 PM our time. | A. Montgomery; Chemistry |   |
| 51 | 2026-09-30 | 13:00 | FAT-01 | Method E. Only after 26-2198 is off the frame. Check 2:15 to 4:15 PM (2 h). Spare: Thursday Oct 1, morning. | The fatigue run ends Tuesday morning. The next one loads Thursday afternoon. | A. Montgomery; Mechanical |   |
| 52 | 2026-10-01 | 09:00 | CRP-01, SEM-01 | Confirm both still receive content: CRP-01 in the console, SEM-01 when you build its next kit. | First day on the extended stream. The console will say "Up to date" either way, so look at the build number. | A. Montgomery |   |
| 53 | 2026-10-05 | 13:00 | CRP-01 | Method C, after 26-2207 is unloaded and its data is copied off. Check 1:15 to 5:15 PM (4 h, all frames). Spare: Tuesday Oct 6, 8:00 AM to noon. | The only gap. The next 1,000-hour test loads on Tuesday afternoon and would block this until mid-November. | A. Montgomery; Mechanical |   |
| 54 | 2026-10-30 | 09:00 | Agent 11.6.x | Review whether to move to 11.6.1. Only if Halvard has fixed the licence key problem and a test on TEN-02 passes (change request and check needed). | 11.6.1 is expected mid-October. | N. Haddad |   |
| 55 | 2026-11-13 | 09:00 | SEM-01 | Plan for after Dec 31: agree how to protect it when Halvard stops supporting Windows 7, with the column maker's advice. | Windows 7 support and the extended stream both end Dec 31, 2026. | N. Haddad, I. Bell, L. Ortiz |   |

**Sheet: How to**

| How to do each type of update |   |   |
|---|---|---|
| Golden rule for all of them: content first, engine second. Check the engine and build numbers afterwards, not the green status. |   |   |
| Method | Use for | Steps |
| A | Engine only. Agent 11.4.3, 11.4.4 or 11.4.5, and MGW-01 | 1. Confirm content is 30337 or later. Builds 30318 to 30325 carry the false alarm, and 30326 to 30336 carry nothing for this loader.<br>2. Push EP-6300. The Halvard service restarts; no reboot. File saves can pause for up to 90 seconds.<br>3. Confirm engine 6300, content 30337 or later, real-time … |
| B | Agent 11.4.2 or older: WS-07, 11, 15, 20, 23, LT-05, OES-01 | 1. Update content.<br>2. Pick the 11.4.5 maintenance package by name and reboot. Do not pick "recommended" or "latest": that is 11.6.0.<br>3. Update content again and confirm 30337 or later.<br>4. Continue with method A from step 2. |
| C | Lab instruments on engine only | 1. Change request signed. Instrument idle, results saved and copied. Section told it is out of service.<br>2. Confirm content is 30337 or later.<br>3. Install EP-6300 on this one computer (method A, or the stick for XRD-01).<br>4. Scan the control program folder straight away. The next full scan is … |
| D | SEM-01 | 1. Offline kit on KIT-SEM: content and policy only, no engine, no agent.<br>2. Copy the image folders to the new image stick before cleaning. The worm hides folders, so show hidden files.<br>3. Load the kit. Confirm content is 30301 or later and D: and E: are no longer excluded.<br>4. Full scan of … |
| E | FAT-01 | 1. Fatigue run 26-2198 finished and its data copied.<br>2. Read the maker and ID of its USB licence key and add it to the Device Control allow list. Do this first or CycleMaster may not start.<br>3. Install agent 11.4.5, reboot, join the "Instruments USB" policy.<br>4. Content to 30337 or later, … |

**Sheet: Approvals**

| Approvals, bookings and the Halvard list |   |   |   |   |
|---|---|---|---|---|
| Nothing here has been approved, booked or sent yet. |   |   |   |   |
| 1. Approvals |   |   |   |   |
| Who | Computers | What | Needed by | Received (date, initials) |
| Luz Ortiz, by phone | SEM-01 | QP-14 class E: remove the worm, Wed Sep 16 from 1:00 PM. Written record by end of Thursday. | Today, before 1:00 PM |   |
| Luz Ortiz | TEN-02 | QP-08 nonconforming work record for Friday's 11.6.0 install (no change request). Agree that restoring TenCtl.exe is its correction, and that 11.6.0 stays until 11.6.1. If she wants a separate change request, the first allowed day is Fri Sep 25. | Today, before 1:45 PM |   |
| Luz Ortiz | FS-01, LIMS-01 | Change request F-14-1: EP-6300, Fri Sep 18 from 6:15 PM | Today, end of day |   |
| Luz Ortiz | XRD-01 | Written agreement for a settings change in the restricted period, Mon Sep 21, 8:30 AM | Fri Sep 18 |   |
| Luz Ortiz | ICP-01, XRD-01, CVN-01, HRD-01, TEN-01, MET-01 | Change requests F-14-1: EP-6300, Fri Sep 25 | Mon Sep 21 (latest allowed Wed Sep 23) |   |
| Luz Ortiz | OES-01, FAT-01 | Change requests F-14-1: agent 11.4.5 and EP-6300, Wed Sep 30 | Mon Sep 21 (latest allowed Mon Sep 28) |   |
| Luz Ortiz | CRP-01 | Change request F-14-1: EP-6300, Mon Oct 5 | Mon Sep 21 (latest allowed Thu Oct 1) |   |
| Frances Evans | WS-17 | Agree with counsel and the insurer before the disk is wiped | Mon Sep 21, 11:00 AM |   |
| 2. Slots to hold with Danielle (all free on the booking sheet today) |   |   |   |   |
| Day and time | Computer | Out of service for | Check | Held (initials) |
| Wed Sep 16, 1:00 to 5:00 PM | SEM-01 | Cleaning and check | 2 h, I. Bell |   |
| Thu Sep 17, 8:00 to 9:30 AM | TEN-02 | Check only, then back in use | 1.5 h, Mechanical |   |
| Mon Sep 21, 8:30 to 11:00 AM | XRD-01 | Content, scan and function check | 15 min, I. Bell |   |
| Fri Sep 25, 8:00 to 11:30 AM | ICP-01 | Engine and check | 3 h, Chemistry |   |
| Fri Sep 25, 8:30 to 11:00 AM | XRD-01 | Engine and check | 2 h, I. Bell |   |
| Fri Sep 25, 9:00 to 10:20 AM | CVN-01 | Engine and check | 1 h, Mechanical |   |
| Fri Sep 25, 10:30 to 11:50 AM | HRD-01 | Engine and check | 1 h, Mechanical |   |
| Fri Sep 25, 1:00 to 2:50 PM | TEN-01 | Engine and check | 1.5 h, Mechanical |   |
| Fri Sep 25, 1:30 to 2:50 PM | MET-01 | Engine and check | 1 h, Metallography |   |
| Wed Sep 30, 8:00 to 11:00 AM | OES-01 | Agent, engine and check | 2 h, Chemistry |   |
| Wed Sep 30, 1:00 to 4:15 PM | FAT-01 | Antivirus install and check | 2 h, Mechanical |   |
| Mon Oct 5, 1:00 to 5:15 PM | CRP-01 | Engine and check. Spare: Tue Oct 6 morning | 4 h, Mechanical |   |
| 3. Message to send to Halvard (Sergio George, case 88391) before noon Eastern, Friday September 18 |   |   |   |   |
| Please add these computers to the extended content stream for Engine 6210 until December 31, 2026, and confirm in writing when it is on: |   |   |   |   |
| CRP-01, SEM-01 (these two will still be on 6210 after September 30) |   |   |   |   |
| TEN-01, HRD-01, CVN-01, OES-01, ICP-01, MET-01, XRD-01 (planned for Engine 6300 by September 30; listed in case one slips) |   |   |   |   |
| Please also tell us: (1) does SEM-01, which is offline, get the stream through the offline kit? (2) is Trojan.Pewterkey.C!emu2 in build 30337 tested against TenCtl 7.2.1? (3) HTA-2026-118 still says build 30318 protects against variant C. Will you correct it? |   |   |   |   |

**Sheet: Reports sorted**

| How I sorted this week's reports |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Sources: NMSE bulletin 2026-37 (Sep 15), Halvard advisory HTA-2026-118 (Sep 11), Halvard content log 30190 to 30341, console events Sep 1 to 16. Matched by file fingerprint (SHA-256), because each source uses its own names. |   |   |   |   |   |   |   |   |
| "Who has it" counts the 50 working computers in the console at 7:30 AM Sep 16 (WS-04 is retired, FAT-01 has no antivirus). Bulletin ratings are for all members, so ours can differ. |   |   |   |   |   |   |   |   |
| No. | Report | Bulletin rating | Halvard name and build | Engine needed | Do we have what it attacks? | Seen here? | Our rating | Decision |
| 6 | GRAYLATCH loader, third generation | Medium | Trojan.Pewterkey.C!emu2, build 30337 | 6300. Who has it: 2 of 50 (WS-01, TEN-02) | Yes: Windows with mail | YES. WS-17 calling out since Sep 10, 3:46 PM. Six copies of the mail delivered | ACT NOW | Isolate WS-17, find LT-05, then engine 6300 everywhere it can go. |
| 12 | CERTSHIM | Medium | Same file as item 6: same fingerprint, 979c008c... | 6300 | As item 6 | As item 6 | ACT NOW | Not a separate threat. Handled with item 6. |
| H | Halvard advisory HTA-2026-118, Pewterkey | none | Variant A 30262, B 30279, C 30318 | A and B: 6210. C: 6300 | As item 6. Same family, vendor's name | As item 6 | ACT NOW | Out of date. It says build 30318 is enough. It is not: the record needs engine 6300, was withdrawn in 30326 and replaced in 30337. |
| T | MARLSTONE ransomware (Table A and item 6) | none | Ransom.Marlstone.D, build 30312 | 6210. Who has it: 37 of 50 | Yes | No sign | ACT NOW | What follows item 6. Relay fix, field laptops, extra offline backup. |
| 11 | QUILLDROP antivirus killer | Medium | HackTool.Drvquill.A, build 30333 | 6210. Who has it: 34 of 50 | Yes. Tamper protection is OFF on our servers | No sign | ACT NOW | Tamper protection on today. Content to the 16 that lack it. |
| 9 | RIMEFALL USB worm | Low | Worm.Sowbug.B, build 30301 | 6210. Who has it: 38 of 50. Not SEM-01 | Yes: USB sticks between lab and office | YES. On the SEM-XFER stick Sep 9, 11 and 14, stopped at WS-22. Almost certainly on SEM-01 | ACT TODAY | Retire the stick, clean SEM-01 today, check XRD-01 and WS-22. Rated Low by the bulletin, but it is here. |
| 5 | SILTSCRIPT fake browser updates | Medium | JS.Siltdrop.F, build 30290 | 6210. Who has it: 38 of 50. Not MET-01 | Yes: Windows with a browser | Yes. Blocked and deleted on WS-13, Sep 9 | Routine | Covered in the office. MET-01 browses without it, so no web there until updated. |
| 7 | OLDHAND document macros | Low | W97M.Oldhand.K, build 30203 | 6210. Who has it: 50 of 50 | Yes: Office on Windows | Yes. Blocked and deleted on WS-08, Sep 10 | Routine | Covered. No action. |
| 8 | COPPERTIDE coin miner | Medium | Coinminer.Coppertide.B, build 30248 | 6210. Who has it: 47 of 50 | LIMS database, but nothing is open to the internet | No | Not exposed | No action beyond normal updates. |
| 1 | HALITE, ransomware for VMware | Critical | Linux.Ransom.Halite.A, build 30329 | 6300 | No. We have no virtual machines. It has a Linux build too, but nothing of ours is open to the internet | No | Does not apply | No action. Critical for others, not for us. |
| 2 | Mail server web shells | High | Not looked up | n/a | No. Our mail is Microsoft 365 | No | Does not apply | No action. |
| 3 | APPLECART infostealer | High | OSX.Applecart.C, build 30307 | 6210 | No. No Macs | No | Does not apply | No action. |
| 4 | QNAP storage encryptor | High | Not looked up | n/a | No. NAS-01 is a Synology | No | Does not apply | No action. When next on the firewall, confirm UPnP is off. |
| 10 | Android delivery trojan | Low | Not looked up | n/a | No. Company phones are iPhones | No | Does not apply | No action. |
| 13 | SSH password guessing | Low | Not looked up | n/a | No. Nothing published to the internet | No | Does not apply | No action. |
| 14 | WordPress plugin backdoor | Medium | Not looked up | n/a | Our website is WordPress, hosted by Elmwood, with no link to our network | Not known | Ask the host | One email to Elmwood Web Studio: do we use either abandoned gallery plugin? By Sep 25. |
| What our own antivirus reported, September 1 to 16 |   |   |   |   |   |   |   |   |
|   | When | Computer | What it found | Result | What it means |   |   | Decision |
|   | Sep 12, 2:14 AM | TEN-02 | Trojan.Pewterkey.C!emu in TenCtl.exe | Quarantined | FALSE ALARM. Fingerprint matches our validated copy. Halvard withdrew the record on Sep 13 for this kind of software |   |   | Restore the file. |
|   | Sep 9, 11 and 14 | WS-22 | Worm.Sowbug.B on stick SEM-XFER | Deleted each time | REAL. The worm comes back each time the stick returns from the microscope |   |   | Clean SEM-01. |
|   | Sep 9 | WS-13 | JS.Siltdrop.F, Update.js | Deleted | Real, stopped |   |   | None. |
|   | Sep 10 | WS-08 | W97M.Oldhand.K, RFQ\_11873.docm | Deleted | Real, stopped |   |   | None. |
|   | Sep 2 and 15 | WS-10, WS-16 | PUA.Tamdell.C, pdfmerge\_setup.exe | Deleted | Unwanted software, not a virus |   |   | Remind users to ask IT for a PDF tool. |
|   | Sep 8 | WS-25 | PUA.Corvane.A, maptoolbar.exe | Deleted | Unwanted software, not a virus |   |   | None. |
|   | Sep 3 | WS-01 | EICAR test file | Deleted | A harmless test file |   |   | None. |

**Sheet: Evidence**

| Evidence behind the main findings |   |   |   |   |
|---|---|---|---|---|
| Kept so the decisions can be checked later. Times are local (Eastern). The DNS log itself is in UTC, four hours ahead. |   |   |   |   |
| 1. WS-17 is the infected computer |   |   |   |   |
| What | From | To | Count | Reading |
| Bad mail delivered to e.hollis | Thu Sep 10, 3:22 PM |   | 1 | certs@hamiltonbar-docs.com, MTR\_882134\_signed.zip, "Delivered, archive encrypted". |
| Call-outs from 10.20.4.37 | Thu Sep 10, 3:46 PM | Mon Sep 14, 6:30 AM | 112 | First call 24 minutes after the mail. Address held by WS-17 until DC-01 was restarted on Monday. |
| Call-outs from 10.20.4.52 | Mon Sep 14, 7:12 AM | Wed Sep 16, 6:47 AM | 62 | Address held by WS-17 since Monday. Same pattern, no gap. Spacing is 42 to 52 minutes, day and night, as the bulletin describes. |
| Who has those addresses otherwise |   |   |   | WS-09 has .37 now and WS-14 had .52 last week. Neither shows call-outs while holding them. |
| One look-up from 10.20.4.49 | Tue Sep 15, 2:05 PM |   | 1 | WS-01, certtrace-portal.net. This is Alexander's own test. Not an infection. |
| What the log cannot show |   |   |   | It covers office addresses 10.20.4.x only. Not lab PCs, servers, or laptops away from the office. |
| 2. Who was sent the bad mail (delete all six copies) |   |   |   |   |
| Mailbox | Delivered | Attachment | Computer | Status |
| e.hollis | Thu Sep 10, 3:22 PM | MTR\_882134\_signed.zip | WS-17 | Infected |
| receiving | Thu Sep 10, 3:22 PM | MTR\_882134\_signed.zip | WS-07 | No call-outs seen |
| estimating | Thu Sep 10, 3:22 PM | MTR\_882134\_signed.zip | WS-08 | No call-outs seen |
| j.mendez | Thu Sep 10, 3:22 PM | MTR\_882134\_signed.zip | LT-05 | UNKNOWN. Away from our network |
| sales | Mon Sep 14, 9:48 AM | MTR\_907716\_signed.zip | WS-09, WS-10, LT-04 | No call-outs seen. WS-10 off since Sep 10. LT-04 not seen since Monday 4:44 PM |
| estimating | Mon Sep 14, 9:48 AM | MTR\_907716\_signed.zip | WS-08 | No call-outs seen |
| 3. TEN-02 is a false alarm |   |   |   |   |
| Item | Value |   |   | Reading |
| Quarantined TenCtl.exe | 630cad156bcdb6a117ccbd51ac412c787c8ae0b5c462ee39aa83701637c5f69c |   |   | From the console event, Sep 12, 2:14 AM, content 30321. |
| Validated TenCtl.exe 7.2.1 | 630cad156bcdb6a117ccbd51ac412c787c8ae0b5c462ee39aa83701637c5f69c |   |   | From the asset register. Identical. |
| Real variant C | 979c008cc6cfcb0a19a31731b9a13f710042a4dfe58897a6a02f70f3366593cf |   |   | Different file. |
| Halvard content log, build 30326 (Sep 13) | Record withdrawn, case 88214 |   |   | "FP on VM-protected executables (instrument / test-frame / CNC control software)". Replaced in 30337 after a clean re-run. |
| Why the frame stopped on Friday | Licence key blocked 5:34, 5:41 and 5:52 PM |   |   | Agent 11.6.0, known issue HES-20455. A separate fault, before the false alarm. Adding the key to the allow list does not help on 11.6.0. |
| 4. Why "Up to date" misleads, and the deadlines |   |   |   |   |
| Finding | Source |   |   | Detail |
| Lab relay RLY-LAB has been full since Sep 5 | Console events |   |   | Last good sync Sat Sep 5, 12:10 AM, build 30286. 55 builds and EP-6300 are queued. The lab computers match the relay, so they show green. |
| Engine 6210 skips records marked 6300 | Release notes section 3 |   |   | The build number and status look the same either way. |
| SEM-01 cannot take EP-6300 or agent 11.4.5 | Release notes section 5; asset register |   |   | New drivers are signed with SHA-256 only. The Windows 7 updates that add support for that (KB4490628 and KB4474419) are not on its list. The agent would start without real-time scanning. |
| Engine 6210 content ends Sep 30, 7:59 PM our time | Release notes section 7 |   |   | After that, computers on 6210 stop getting new records but stay green. |
| Extended stream for engine 6210 | Halvard email, Sep 14 |   |   | Free to Dec 31, 2026. Hostnames by noon Eastern, Fri Sep 18. Does not include 6300 records. |
| CRP-01 and content updates | Console events |   |   | It took content builds without trouble during this test, Aug 24 to Sep 5. The engine package is the danger, not the content. |
| USB licence keys | Asset register |   |   | TEN-01, TEN-02, FAT-01, OES-01, XRD-01 and WS-12. These are why 11.6.0 is off the table for now. |

## Memo\_antivirus\_decisions\_2026-09-16.docx

[Open the file](output/Memo_antivirus_decisions_2026-09-16.docx) · Word document, 39 KB

**Memo**

**To:** Luz Ortiz, Quality Manager; Frances Evans, General Manager

**From:** Nadia Haddad, Information Security Analyst

**Date:** Wednesday, September 16, 2026

**Subject:** One infected computer, and when each computer is updated

#### What I found

**E. Hollis's payroll computer is infected and must come off the network now.** Last Thursday, September 10, at 3:22 PM, E. Hollis was sent a fake mill certificate. Since 3:46 PM that day the computer has been contacting the criminals' server about every 47 minutes, day and night. In similar cases, files were locked for ransom five to nine days after the first contact. For us that is yesterday to Saturday. Treat the passwords saved on it as stolen. I have no evidence that HR files were taken, but I cannot rule it out.

**J. Mendez was sent the same message.** The laptop is in Dunkirk, where I cannot see it, so this needs a phone call today. No other office computer shows the same contacts.

**The electron microscope almost certainly has a different, milder virus.** Our antivirus caught it three times on the USB stick Igor uses. It hides folders, and I have seen no report of it altering files. It should be cleaned this afternoon, before he takes the images for counsel.

**Danielle's tensile frame does not have a virus.** The antivirus mistook the frame's own program for one, and Halvard withdrew that error on Sunday. The file matches our validated copy exactly. With Luz's agreement, Danielle can have frame 2 back **tomorrow at about 9:30 AM**, after its load check.

**The green "up to date" lights cannot be trusted this week.** The networked lab computers have had no updates since September 5 and still show green. Only two of our computers can recognize the new virus today.

#### What I have decided

Nearly every computer needs a small update that lets our present antivirus recognize this virus. It is not Halvard's full new version. We do the office now, and the lab after the assessors leave.

| **When**                       | **Which computers**                                                                                | **What, and why then**                                                                                                                                                          |
|--------------------------------|----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Today and tomorrow**         | All other office computers, the mail filter, three servers, and the travel laptops that are here   | Small update. A short pause for most; five office computers restart.                                                                                                            |
| **Friday, Sept 18**            | File and results servers, after 6:15 PM. The three field laptops, when the crew is back at 4:00 PM | Luz's procedure asks for two working days' notice on the servers. The laptops are checked before they rejoin our network.                                                       |
| **Friday, Sept 25**            | Tensile frame 1, hardness, Charpy, ICP, image-analysis microscope, diffractometer                  | Can wait: five have no mail or web. The image-analysis microscope does, so mail and web stop on it today.                                                                       |
| **Wednesday, Sept 30**         | Optical emission spectrometer, fatigue frame                                                       | First free time with staff and Alexander here. The fatigue frame has had no antivirus since November, but its test runs to the 29th.                                            |
| **Monday, Oct 5**              | Creep logger                                                                                       | Not touched until the 1,000 hours are done. The update could pause it long enough to void the test.                                                                             |
| **Today, then by December 31** | Electron microscope                                                                                | Cleaned this afternoon. Its old Windows cannot take the new update. It keeps the older one, which Halvard will extend free. I will bring you a longer-term plan by November 13. |
| **Review October 30**          | Halvard's full new version, all computers                                                          | Nothing is lost by waiting. Frame 2 already has it and stays on it.                                                                                                             |

#### Why not one of the three answers you were given

- **Halvard's new version everywhere.** It blocks the USB licence keys that five instruments and the drafting computer need. That is what first stopped frame 2. A fix is expected in mid-October.

- **Everything this weekend.** It would put the creep and fatigue tests at risk and break Luz's rule against instrument changes just before an assessment.

- **Everything in October, or nothing at all.** The office would stay open to a virus that is already here. New updates for our older antivirus also stop on September 30, and the lights would stay green.

#### What I need from Luz

- **Today, before 1:00 PM, by phone:** approve the emergency cleaning of the electron microscope. Igor then needs two hours for its check. A written record is due tomorrow.

- **Today:** agree to frame 2 going back into use. The new version went on last Friday without a change request, so it needs a nonconforming work record. I suggest we count restoring the file as its correction. If you want a separate change request, the first day allowed is September 25. Danielle says no results have gone out since the update.

- **Today:** sign the change request for the two servers, so they can be done on Friday evening.

- **By Friday:** agree in writing to a settings change on the diffractometer on Monday the 21st at 8:30 AM, before it is used again.

- **By Monday the 21st:** sign the change requests for the nine lab computers due September 25, September 30 and October 5.

- **Your judgment:** whether recent electron microscope results need a note on file.

#### What I need from Frances

- **Now:** ask E. Hollis to stop using that computer. Alexander will hand over a clean laptop by noon today, for tomorrow's noon payroll deadline.

- **Today:** have E. Hollis phone the bank, ask them to watch the account, and change the password from the clean laptop. Before payroll goes, someone should compare the direct-deposit details with a list that did not come from the infected computer.

- **Today:** call our lawyer, and our cyber insurer if we have one. Ask whether we must notify employees, and by when. The computer holds Social Security numbers. Please also get their agreement before we wipe it on Monday.

- **Tomorrow:** approve a second backup disk for your safe. The copy there is from August 31.

- **Please tell staff:** password-locked zip files sent by email will be held until Alexander or I have checked them. Nine genuine ones came in this month, so expect a short wait.

#### What remains uncertain

I can see the office computers' internet contacts, but not those of the lab, the servers or laptops that are away. Those checks are planned for today. Until their dates, the lab computers will get ordinary updates but will not recognize this one virus. I accept that because they have almost no way to receive it. If anything else turns up, I will call you both straight away.
