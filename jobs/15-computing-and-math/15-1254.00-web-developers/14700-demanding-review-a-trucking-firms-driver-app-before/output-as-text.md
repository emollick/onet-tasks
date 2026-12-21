# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DriverLine-3.9-board-note.docx

[Open the file](output/DriverLine-3.9-board-note.docx) · Word document, 39 KB

**To:** Edward Olson and the change board **From:** Rosa Fowler, web engineering  
**For:** Thursday, March 19, 2026, 10:00 a.m.

#### What I am asking the board to decide

**Approve DriverLine 3.9 for the Sunday, March 29 window, with the fixes below, on the condition that it passes a retest by Wednesday, March 25.** Please do not approve the version that was tested last week. If the retest does not pass, 3.9 moves to the April 12 window. I will give Edward the result that Wednesday, in time for the March 26 board.

The fixes are already written. They are small enough to count as a late change under our standard, so the retest takes four working days. A full retest would take eight and end on March 31, after the window.

#### Why not the version we tested

If we put that version out on March 29, **no driver could file a detention claim.** Phones and tablets that have DriverLine today would stay on the old version, and the release plan shuts off the route the old version uses to send claims. A phone new to DriverLine would show a blank page. Behind that, the review found these:

| **What would happen**                                                                                                                                         | **Who it affects**                                                  |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| **Cannot sign in.** The new version uses features the older cab tablets do not have.                                                                          | 3,418 CT-7 tablets, 61% of those in service, and the oldest iPhones |
| **Paid twice.** If signal drops just after a claim arrives, the app sends it again as a new claim.                                                            | Any driver on weak signal, up to \$176 each time                    |
| **Wrong driver paid.** A claim saved by one driver can be sent by the next one to sign in, and is paid to that driver.                                        | 2,070 tablets shared between shifts                                 |
| **Pay seen by others.** The next driver would see the last driver's trips and pay. Separately, anyone can open any driver's claim receipt without signing in. | The same shared tablets; every driver who files a claim             |
| **Work that does not arrive.** Claims saved with no signal wait for a button that does not work on the live site. Unsent trip sheets are erased at sign-out.  | All 5,601 tablets in service, and iPhones                           |

Testing could not have caught most of this. The test site does not block what the live site blocks, and offline use is turned off there. The CT-7 test tablet was out for repair. The retest covers all three.

#### What the fixes change

They correct everything above and nothing else. Four program files change. The database, the hosting and the way we build the app do not. **One thing drops out:** the settlement screen will need signal, as it does today. Keeping it on a shared tablet is what would show one driver another's pay. Adam asked for it offline, so we will look at a safe way in 3.10. Filing detention with no signal stays in.

#### What has to happen for March 29

| **Who**         | **What**                                                                                                                           | **By**                   |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Josiah Harris   | Apply the fixes and build the new version, plus a step-back version in case we need it                                             | Thu, March 19, night     |
| Anthony Watkins | Lend Priya a spare CT-7 (Knoxville has 11) and find an older iPhone, a 6s or 7                                                     | Fri, March 20            |
| Priya Vasquez   | Retest, including on the CT-7, with the test site set to behave like the live one                                                  | Wed, March 25, 5:00 p.m. |
| Alan Schultz    | Decide how to pay stops before April 1. From March 29 the system prices every claim at the new rate, whatever the date of the stop | Wed, March 25            |
| IT operations   | Keep the old claim route **on**. Check the live site on a phone, a CT-7 and a newer tablet, then go or step back by 4:00 a.m.      | Sun, March 29            |
| Terminals       | Restart every tablet twice, a few minutes apart, where there is signal                                                             | March 29 to 31           |

The restarts matter for April 1. Tablets can run for weeks without reloading. Until a tablet is restarted it stays on the old version, which still files claims but needs signal.

One thing cannot be tested before we are live: opening DriverLine with no signal on a real cab tablet. That is the main reason for the check before 4:00 a.m.

#### If the retest fails, or the board says no

The old version stays up. Drivers can file detention on April 1, but only with signal, and we would need to tell them by Friday, March 27. I have not confirmed what rate the old version applies, so payroll should be ready to check those amounts by hand until April 12.

#### If we have to step back after March 29

The fallback in the release plan does not work, so we have replaced it, and Priya will test the new one. Claims saved but not yet sent would stay on the tablet until 3.9 is back. They would not be lost, but payroll would see them late.

**A limit that remains.** If a driver saves a claim with no signal on a shared tablet and leaves before it sends, it waits there until the same driver signs in on that tablet again. It cannot go to anyone else.

## DriverLine-3.9-findings-log.xlsx

[Open the file](output/DriverLine-3.9-findings-log.xlsx) · Excel workbook, 30 KB

**Sheet: Findings**

| DriverLine 3.9.0-rc2: findings log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Candidate 3.9.0-rc2, commit 7be41d09, CI run 8841. Rated under WES-07 rev. F, section 3. For the change board of Thursday, March 19, 2026. |   |   |   |   |   |   |   |   |   |   |
| 14 rated S1: does not ship |   |   |   |   |   |   |   |   |   |   |
| 13 rated S2: ticket now, next release |   |   |   |   |   |   |   |   |   |   |
| 4 rated S3: ticket when convenient |   |   |   |   |   |   |   |   |   |   |
| "Seen" means it was reproduced by running server.js and the app in desktop Chrome at the live address with live settings, a stand-in database, and the missing functions removed to imitate older browsers. No CT-7, iPhone or staging server was used. |   |   |   |   |   |   |   |   |   |   |
| No. | Problem | Where (rc2 file and line) | What happens on the live site | Who it hits | Rating | WES-07 | Fix | Fixed by | Linked | How it was checked |
| F-01 | Live site blocks the start-up settings; blank page | index.html 14-28<br>server.js 41, 55<br>app.js 5-6 | The boot settings are an inline script. The live content policy (enforced only when NODE\_ENV=production) blocks inline scripts, so app.js stops on its first line and no screen appears. Staging only reports the policy, which is why every test case passed. The "yellow lines" in the QA notes and SC-19 … | Anyone who opens 3.9. Today that is people with no 3.8 copy on the device; once F-02 is fixed it is everyone. | S1 | 3(a), 4.3 | The server works out the hash of that one script from the built index.html at start and allows only that. No unsafe-inline. index.html is not edited, and changing a boot setting later cannot leave the hash behind. | Patch | F-02, F-10 | Seen: live policy on, rc2 shows an empty page; patched shows Sign in. |
| F-02 | New service worker cannot install; devices stay on 3.8 | sw.js 29, 39<br>ci-run-8841.log (assets, list) | The worker must save 16 files or it does not install. One, /assets/img/no-signal.svg, is not in the build: the asset check reads index.html, app.js, the CSS and the manifest, not sw.js. The 3.8 worker stays in charge and keeps opening its saved 3.8 pages, however often DriverLine is reopened. No … | Everyone who has used DriverLine since Sept 14: the 5,601 tablets in service and drivers' own phones. | S1 | 3(a) | Take no-signal.svg off the list, and the fallback that used it. | Patch | F-01, F-03, F-12 | Seen: rc2 opened three times over 3.8 and stayed on 3.8; patched moved to 3.9 on the second open. |
| F-03 | Closing the old claim route cuts off every 3.8 page still open | PR-1187.md deploy step 3<br>server.js 22, 325 | With V1\_DETENTION=off, a claim from a 3.8 page is refused: "Update DriverLine to send claims." There is nothing the driver can do to update. The CabLink shell keeps the page open through ignition off and reloads only when the tablet restarts, which can be weeks. Phones also open 3.8 one last time … | All 5,601 tablets until each is restarted; every phone on its first open. | S1 | 3(a), 7.4 | Leave V1\_DETENTION=on, as it is today. No file change. Close it when the server log shows no more calls to it. | Setting | F-02 | Seen: 3.8 page open across the release. Off: refused (410). On: accepted, \$27.50. |
| F-04 | Cab tablets and iOS 15: app uses functions those browsers do not have | app.js 128 (AbortSignal.timeout), 271, 414, 426, 434, 585 (replaceChildren), 277 (at), 322 (structuredClone) | The build target rewrites newer syntax. It does not add missing functions. On Chrome 83 the first server call fails, and the app reads that as no signal: "You need signal to sign in." Nobody gets past Sign in. Behind it, trips, trip sheet, claim lists and settlement each fail on their own. | All 3,418 CT-7 tablets in service (61% of tablets; 20.8% of sessions). AbortSignal.timeout also stops iPhones on iOS 15 (1.2% of sessions). | S1 | 3(a), 2.1 | Replace each with code that works in Chrome 83 and Safari 15.6. | Patch | F-05, F-06, F-07 | Seen: with those functions removed from Chrome, rc2 stops at Sign in; patched completes all five core tasks. Needs the real tablet, see Retest. |
| F-05 | iPhones on iOS 15 and 16.0 to 16.3: one pattern stops the whole app | app.js 12 | The thousands separator uses a lookbehind pattern. Safari before 16.4 rejects it, and that stops app.js from running at all: blank page. SC-11 flagged the line for speed, which is not the problem. iOS 15 is above our line: the browser summary counts Chrome and the Google app on iPhone separately, … | iOS 15: 10,079 sessions. iOS 16.0 to 16.3: 1,850 sessions (Safari 16 as a whole is 2.2%). | S1 | 3(a), 2.2 | Same result from a pattern without lookbehind. | Patch | F-04 | Read in the code; no old Safari here to run it on. Patched pattern gives 1,240 as before. |
| F-06 | iOS 15: Submit trip sheet does nothing | app.js 664 | requestSubmit() arrived in Safari 16. On iOS 15 the button does nothing and shows no message. | iPhones on iOS 15, 1.2% of sessions. | S1 | 3(a) | Run the form's own check, then submit it directly. | Patch | F-04 | Seen: function removed, rc2 button dead; patched submits, and still stops an empty sheet. |
| F-07 | Cab tablets: claims never leave the device | offline-queue.js 107 | crypto.randomUUID() arrived in Chrome 92. On the CT-7 it fails inside the block that handles no signal, so the driver is told "Claim saved. It will send by itself" and it never sends, however good the signal is. | All 3,418 CT-7 tablets in service. | S1 | 3(a), 3(b) | Make the key with a function Chrome 83 has. Same format as before. | Patch | F-04, F-08 | Seen: function removed, rc2 saves and never sends; patched sends. |
| F-08 | A retry is paid twice | offline-queue.js 107 | The PR says a retry is safe because each send carries a key. The key is made new on every send, so the server never sees a repeat. If the claim arrives and the reply is lost, which is what a weak dock signal does, the next try makes a second claim for the same stop. Phones can also send from the … | Every driver who files on weak signal. Up to \$176.00 each time. | S1 | 3(b) | Make the key once, when the claim is saved, and keep it with the claim. | Patch | F-07, F-11 | Seen: reply cut off after the server saved it. rc2: 2 claims. Patched: 1. |
| F-09 | Shared tablet: one driver's claim is filed and paid to the next | offline-queue.js 50-58, 94-110<br>server.js 340 | The queue does not record who saved a claim, and the server (rightly) files it to whoever is signed in. Driver A files with no signal and the sign-in runs out or the tablet restarts. Driver B signs in, sees "1 claim is waiting to send", taps Send now, and is paid for it. B also sees why A's claim … | The 2,070 slip-seat tablets in service (1,368 CT-7, 702 Tab Active3), with two or three drivers a day. | S1 | 3(b), 3(c) | Save the driver with the claim. Only that driver sees it and sends it. The server still files to the signed-in driver and now refuses a claim saved by a different one. | Patch | F-08, F-11, F-27 | Seen: rc2 files A's claim under B. Patched: B does not see it; it goes under A when A signs in. |
| F-10 | Live site blocks the Send now button | index.html 52<br>app.js 558, 700 | The button uses an inline onclick. The live policy blocks those too, so a tap does nothing. SC-17 called it Low, a style rule. It is the only way rc2 sends a saved claim on tablets and iPhones (F-11). | All tablets and all iPhones. | S1 | 3(a), 3(b), 4.3 | Attach the action from app.js. The old attribute stays in index.html and leaves one harmless console line; take it out in 3.10. | Patch | F-01, F-11 | Seen: live policy on, rc2 tap does nothing; patched sends. |
| F-11 | Saved claims do not send by themselves | app.js 183, 647, 697<br>offline-queue.js 85-92 | rc2 took out the send at app open because background sync covers it. Sync is switched off in the CabLink shell, on both tablet models, and iPhones do not have it. The driver is told the claim "will send by itself when you have signal." It does not. QA passed DL-T25 and T26 by tapping Send now. | All 5,601 tablets and all iPhones. | S1 | 3(b) | Send at open, sign-in, sign-out, when signal returns, and once a minute while a claim waits. A send gives up after 20 seconds, so a hung one cannot hold up the rest. If the sign-in has run out, the driver is told to sign in. | Patch | F-08, F-10 | Seen: signal back, nothing tapped. rc2: still waiting. Patched: sent. |
| F-12 | Shared tablet: the next driver sees the last one's trips and pay | sw.js 33, 97-109<br>app.js 151-163, 192-205 | The worker keeps trips and settlement under one name for the whole device and shows the saved copy first. Sign-out does not clear it. "no-store" stops the browser's own cache, not this one. The PR says nothing is kept. QA passed DL-T29 and T30 because the worker does not run on staging. F-02 hides … | The 2,070 slip-seat tablets in service. | S1 | 3(c), 5.1, 5.2 | Stop saving settlement on the device. Keep trips, ask the server first, and clear them at sign-out, at sign-in and when a sign-in runs out. Settlement then needs signal, as it does today; Adam asked for it offline, so plan that for 3.10. | Patch | F-02 | Seen: with the missing picture supplied so the worker runs, rc2 shows driver B driver A's trips and pay. Patched shows B's own, with nothing left after sign-out. |
| F-13 | Anyone can open any driver's claim receipt | server.js 160-177 (sign-in check starts at 183) | The receipt address is set up above the line that requires sign-in, and does not check whose claim it is. Receipt numbers run in order. Counting up gives each driver's name, number, pay, stop and bill of lading. No sign-in needed. | Every driver who files a claim. | S1 | 3(c), 4.5 | Require sign-in and return only the signed-in driver's own receipts. | Patch |   | Seen: rc2 gives it to another driver and to nobody at all. Patched: 404 and 401; the owner still gets it. |
| F-14 | Signing out throws away unsent trip sheets | app.js 201, 337-341 | A trip sheet filled in with no signal is "saved here". Signing out deletes it and says nothing. Sign-out needs signal, so this happens just when the driver could have sent it. It also deletes one left by an earlier driver. | Any driver who signs out before submitting, mostly slip-seat. | S1 | 3(b), 5.3 | Keep drafts by driver and do not delete them at sign-out. Tell the driver what is not sent yet. This also stops a relay driver seeing the other driver's draft. | Patch |   | Seen: rc2 draft gone. Patched: driver is told, draft comes back, the other driver on the trip does not see it. |
| F-15 | The fallback in the PR does not work | PR-1187.md "If it goes wrong"<br>app.js 683<br>sw.js 87-94, 112-114 | offline: false only skips setting the worker up. A worker already on a device stays and keeps serving its saved files. Putting 3.8.4 back is worse at first: the old page loads with the saved 3.9 script and is broken until DriverLine is fully closed, or the tablet restarted. | Everyone, but only if we have to step back. | S2 | 3 | Change the procedure, not the code. Put back 3.8.4 with sw-remove.js as its sw.js. See Deploy and step back. | Before the window | F-03 | Seen: both PR steps fail; the replacement clears 3.9 and reloads once into 3.8.4. |
| F-16 | CT-7: the chosen reason is not marked | driverline.css 398-399 (SC-09) | Chrome 83 does not know :has(), so it drops the whole rule, including the .is-checked half meant for it. The radio dot is hidden, so the driver cannot see which reason is picked until the confirm box names it. | 3,418 CT-7 tablets. | S2 | 3, 2.4 | Split it into two rules. | 3.10 |   | Read in the code |
| F-17 | CT-7: paired buttons touch | driverline.css 303, 308-312 | The fallback for old tablets tests for "gap", which Chrome 83 has for grids but not for this layout. It never applies. Go back sits against Send claim, and Clear against Review claim. | 3,418 CT-7 tablets. | S2 | 3 | Use margins on .actions for everyone in place of gap. | 3.10 |   | Read in the code |
| F-18 | Dark scheme: grey text too faint | driverline.css 50 | #7a8691 is 3.63:1 on cards and 4.39:1 on the page. AA needs 4.5:1. It is the hint, estimate and confirm label text. Tablets go dark at sunset. Lighthouse scored only the sign-in page, in light. | Anyone in the dark scheme. | S2 | 6.1 (WCAG 1.4.3) | #93a0ab gives 5.06 and 6.11. | 3.10 |   | Calculated |
| F-19 | Keyboard focus is hard or impossible to see | driverline.css 109-116, 38, 59 | Chrome 83 has no :focus-visible, so the CT-7 shows no outline at all. Elsewhere the outline is 2.37:1 on the top bar (light) and the same yellow as the banner (dark). It needs 3:1. | Keyboard and switch users; lounge PCs. | S2 | 6.1 (WCAG 2.4.7, 1.4.11) | Remove outline: none. Give the bar and the banner their own focus color. | 3.10 |   | Calculated; CT-7 part read in the code |
| F-20 | Zoom is switched off | index.html 6 (SC-12) | Drivers cannot pinch to enlarge on Android. | Android phones and tablets. | S2 | 6.1 (WCAG 1.4.4) | Drop maximum-scale and user-scalable. | 3.10 |   | Read in the code |
| F-21 | Claim errors are not read out | index.html 178 | The other two forms have role="alert" on the error line. The claim form does not. | Screen reader users. | S2 | 6.1 (WCAG 4.1.3) | Add role="alert". | 3.10 |   | Read in the code |
| F-22 | "Skip to content" jumps to Trips | index.html 33<br>app.js 237-242 | The link changes the address to #main, which the app treats as an unknown screen and opens Trips. | Keyboard users. | S2 | 6.1 (WCAG 2.4.1) | Ignore #main in route(). | 3.10 |   | Seen |
| F-23 | "All claims sent" when payroll turned one down | app.js 558-562 | Send now counts a turned-down claim as dealt with. The message says sent while the banner says not accepted. | Drivers with a turned-down claim. | S2 | 3 | Check result.parked before the message. | 3.10 | DL-1402 | Seen |
| F-24 | New rate applies from release day, not April 1 | server.js 24, 275-282<br>index.html 20-25 | Nothing checks the date of the stop. From March 29 every claim is priced at \$5.50 per 15 minutes, on the old route as well, including stops in March filed late. I could not see the 3.8 rule, so I do not know how different that is. | Drivers filing for stops before April 1. | S2 | 3 | Alan to say how those should pay. If the old rule applies, payroll corrects them at approval; a date check in the code would be a new candidate. | Alan, by Mar 25 |   | Read in the code. Goes to S1 if payroll pays the system amount without looking. |
| F-25 | PIN guessing limit is per server, not overall | server.js 119-124 | The count is kept in each container's memory and there are three, so the real limit is about 24 wrong tries per driver every 15 minutes, not 8, and it clears on restart. | Any driver account; four-digit PINs most. | S2 | 3 (weakness with a control in front) | Keep the count in Postgres, and lock after repeated failures. Check whether 3.8 is the same. | 3.10 |   | Read in the code |
| F-26 | Weak signal: slow to open | sw.js 87-94 | With no signal the saved page opens at once. With signal that hangs, it waits for the network first, with no time limit. | Drivers at the edge of coverage. | S2 | 3 | Give the network a few seconds, then use the saved page. | 3.10 |   | Read in the code |
| F-27 | A claim left on a shared tablet waits for its driver | offline-queue.js (after the patch) | After the F-09 fix, a claim saved with no signal by a driver who never signs out stays on that tablet until the same driver signs in there again. Nothing is lost or misfiled, but nobody else can see it. | Slip-seat drivers who change trucks. | S2 | 5.3 | Show the next driver, or dispatch, that another driver has an unsent claim there, without details. | 3.10 | F-09 | Seen with the patch |
| F-28 | Receipts not tried in the cab shell | app.js 448 | Receipts open in a new tab as a PDF. A WebView often does neither. DL-T23 passed in Chrome on the tablet, not in the CabLink shell, and not with the live policy on. | Tablet users. Not a core task. | S3 | 3 | Try it in the retest. If it fails, hide the link in the shell. | 3.10 | F-13 | Not tested |
| F-29 | Small tap targets | driverline.css 506-509<br>index.html 87, 203 | Receipt, Back to trips and the payroll number are about 25 px high. House rule in the cab is 48. | Tablet users. | S3 | 6.2 | Give them the button height. | 3.10 |   | Read in the code |
| F-30 | One claim the server cannot take blocks the rest | offline-queue.js 125-128 | Any reply other than sent, turned down or another driver's stops the run. If one claim always gets a server error, those after it never go. | Rare. | S3 | 3 | Skip it after a few tries and say so. | 3.10 | F-11 | Read in the code |
| F-31 | Old braces package in the developer tools | package-lock.json (SC-01) | See Scan answers. Not in what we ship. | Nobody on the live site. | S3 | 8.2 | Update lint-staged. | 3.10 |   | CI log: npm audit --omit=dev, 0 |

**Sheet: Scan answers**

| Answers to the scan items |   |   |   |   |   |
|---|---|---|---|---|---|
| WES-07 8.2 asks for Critical and High. All 19 are answered here. |   |   |   |   |   |
| Item | Scanner level | What it flagged | Answer | Why | Finding |
| SC-01 | High | braces &lt;3.0.3 | Not a problem on the live site | Only reached through lint-staged, a developer tool. CI ran the audit without developer tools and found 0. Update it when convenient. | F-31 |
| SC-02 | High | app.js 280, innerHTML | Not a problem | Every piece of text in the trip card and stop rows goes through esc(). The rest are numbers, dates or fixed words. Tried with HTML in a stop note: it showed as text. |   |
| SC-03 | High | app.js 440, innerHTML | Not a problem | Same. Facility and status are escaped; the claim number is forced to a number. |   |
| SC-04 | High | server.js 87, hard-coded secret | Not a problem | It reads SESSION\_SECRET from the environment. No secret is in the file. |   |
| SC-05 | High | offline-queue.js 23, ??= | Not a problem | This is syntax, and the build rewrites it for Chrome 83. The real Chrome 83 fault in this file is line 107, which the scan missed. | F-07 |
| SC-06 | High | app.js 625, wakeLock | Not a problem | The line checks for it and carries on without. The screen may sleep; nothing breaks. |   |
| SC-07 | High | driverline.css 366, :has() | Not a problem | Inside an @supports test, so Chrome 83 skips it. Only a red label is lost; the error text still shows. |   |
| SC-08 | High | Login cookie without Secure (staging) | Not a problem on the live site | server.js 92 turns Secure on when NODE\_ENV=production. Staging runs as staging. |   |
| SC-09 | Medium | driverline.css 398, :has() | Confirmed, S2 | Unlike SC-07 this one has no guard, and it takes the fallback down with it. | F-16 |
| SC-10 | Medium | index.html 207, dialog | Not a problem | Needs Safari 15.4. Every iOS 15 session we have is on 15.6 or later. |   |
| SC-11 | Medium | app.js 12, slow pattern | Confirmed, S1, for a different reason | Speed is fine. Safari before 16.4 cannot read the pattern and the app does not start. | F-05 |
| SC-12 | Medium | index.html 6, zoom off | Confirmed, S2 | WCAG 1.4.4. | F-20 |
| SC-13 | Medium | index.html 45, empty alt text | Not a problem | Decorative. Each has its label beside it; alt text would be read twice. |   |
| SC-14 | Medium | HSTS not set (staging) | Not a problem on the live site | server.js 61 sends it when NODE\_ENV=production. |   |
| SC-15 | Low | driverline.css 77, dvh | Not a problem | Line 76 is the fallback. |   |
| SC-16 | Low | No integrity attribute | Not a problem | All files come from our own address (WES-07 4.2). |   |
| SC-17 | Low | index.html 52, inline handler | Confirmed, raised to S1 | On the live site the policy blocks it and Send now does nothing. | F-10 |
| SC-18 | Low | app.js 448, no rel="noopener" | Not a problem | It opens our own PDF. | F-28 |
| SC-19 | Info | Report-only policy found (staging) | Confirmed, S1 behind it | Staging reports what the live site blocks. What it was reporting is the boot script and the button. | F-01, F-10 |

**Sheet: Retest**

| Targeted retest of rc3 |   |   |   |   |   |
|---|---|---|---|---|---|
| Four working days from the day after the board: Fri Mar 20, Mon 23, Tue 24, Wed 25 (WES-07 7.4). Full regression would be eight and end Tue Mar 31, after the window. |   |   |   |   |   |
| Type | No. | What to do | What should happen, or why | Who or which device | Finding |
| Set-up | A | Staging set to NODE\_ENV=production and V1\_DETENTION=on | So the content policy blocks as it does live, and the old route is open. Both are settings the app already reads. The QA recorder will not run; do these cases by hand. | Ops | F-01, F-03 |
| Set-up | B | A spare CT-7, in the CabLink shell | The bench unit is away until Mon Mar 23. Anthony's list shows 11 spare CT-7s in Knoxville. Run tablet cases in the shell, not in Chrome. | Anthony, Priya | F-04, F-07 |
| Set-up | C | An iPhone on iOS 15 | None in the drawer. An iPhone 6s or 7 stops at iOS 15. | Anthony, Priya | F-04 to F-06 |
| Set-up | D | A laptop that treats staging as the live address | The offline worker runs only at the live address. Start Chrome with an empty profile and: --host-resolver-rules="MAP driverline.clinchridgefreight.com driverline-stg.clinchridgefreight.com" --ignore-certificate-errors. Staging's load balancer must accept the live name. | Josiah | F-02, F-12 |
| Set-up | E | Do not clear site data between drivers or between versions | Leftovers are what these cases test. Clear it once first on any device that ran rc2. | Priya | F-02, F-09, F-12 |
| Case | R-01 | Five core tasks: sign in, trips, trip sheet, claim, settlement | All finish. No blank page. | CT-7, Tab Active3 in shell; iPhone iOS 15, 18 and 26; lounge PC | F-01, F-04 to F-07 |
| Case | R-02 | Open 3.8.4, then release rc3 and open again twice | Second open shows 3.9. | Laptop (D) | F-02 |
| Case | R-03 | Claim from a 3.8.4 page left open across the release | Accepted. | Laptop (D) | F-03 |
| Case | R-04 | Claim with no signal; signal back; touch nothing | Sends within about a minute. One claim in payroll. | CT-7, Tab Active3, iPhone | F-07, F-11 |
| Case | R-05 | Claim with no signal; tap Send now several times as signal returns | One claim in payroll. | CT-7, iPhone, Pixel 8 | F-08, F-10 |
| Case | R-06 | Send a claim and cut signal as it goes, ten times | Never more than one claim in payroll for each. | CT-7, Pixel 8 | F-08 |
| Case | R-07 | 90001 files with no signal, sign-in runs out, 90002 signs in, then 90001 signs in again | 90002 sees nothing. The claim goes under 90001. | CT-7 | F-09 |
| Case | R-08 | 90001 opens Trips and Settlement, signs out; 90002 signs in. Repeat with sign-in running out | 90002 sees only own trips and pay. No settlement stored on the device. | Laptop (D) | F-12 |
| Case | R-09 | Open with no signal after using Trips | Opens; trips show. Settlement says no signal. | Laptop (D) | F-02, F-12 (was DL-T27, T28) |
| Case | R-10 | Receipt: own, another driver's number, and signed out | Opens; not found; sign in first. | Laptop; own receipt also in the CabLink shell | F-13, F-28 |
| Case | R-11 | Part-filled trip sheet, sign out, sign in again | Driver is told it is not sent. It comes back. | CT-7 | F-14 |
| Case | R-12 | File after the sign-in has run out | Told to sign in. Sends after signing in. | Tab Active3 | F-11 |
| Case | R-13 | Step back: 3.8.4 with sw-remove.js, over rc3 | 3.8.4 works after one reload. | Laptop (D) | F-15 |

**Sheet: Deploy and step back**

| Deploy and step back |   |   |   |   |
|---|---|---|---|---|
| Replaces the deploy and "If it goes wrong" sections of PR-1187. |   |   |   |   |
| Part | Step | When | What | Against PR-1187 |
| Release | 1 | Before Mar 29 | Josiah builds two images: rc3, and 3.8.4 with sw-remove.js in place of its sw.js. Both go through the retest. | New |
| Release | 2 | Sun Mar 29, 2:00 a.m. | Put the rc3 image on all three containers. NODE\_ENV=production, no change. Restart them all, since the boot-script hash is read at start. | As PR |
| Release | 3 | Same | Leave V1\_DETENTION=on on all three. Do not do the PR's step 3. | Changed (F-03) |
| Release | 4 | By 4:00 a.m. | Check with driver 90001 on: a phone that never had DriverLine; a phone that had 3.8 (it shows 3.8 the first time and 3.9 the second); a CT-7 and a Tab Active3 in the shell. Open each tab, then open it with no signal. The offline worker has never run on a real tablet before this point. Tell Alan … | Changed: the PR's one phone could have been looking at 3.8 |
| Release | 5 | 4:00 a.m. | Go or step back. The window closes at 5:00. | New |
| Release | 6 | Mar 29 to 31 | Restart each tablet twice, a few minutes apart, where there is signal. Until then it runs 3.8, which works but needs signal to file. Phones: open DriverLine twice. | New (F-02, F-03) |
| Release | 7 | Later | Close the old claim route once the log shows no calls to POST /api/v1/detention. | Changed |
| Step back | 1 | If needed | Put the 3.8.4 image with sw-remove.js on all three containers. V1\_DETENTION stays on. | Replaces the PR's steps (F-15) |
| Step back | 2 | Same | Each device clears 3.9 the next time it contacts the site, and reloads once. Text being typed at that moment is lost. | Tested here in Chrome |
| Step back | 3 | Same | Claims saved but not sent stay on the device and 3.8 cannot show or send them. They go when a fixed 3.9 is out. Payroll should expect them, and drivers should be told not to file them again. | New |
| Step back | 4 | Do not | Do not rely on offline: false. It does not remove the worker. | F-15 |

**Sheet: Browser share**

| Sessions by rendering engine |   |   |   |   |
|---|---|---|---|---|
| WES-07 2.2. From the Sessions sheet, Dec 14, 2025 to Mar 13, 2026. Every browser on an iPhone uses Safari's engine, so each is counted under its iOS version. |   |   |   |   |
| Tablets in service: CT-7 3,418 (2,050 assigned, 1,368 slip seat); Tab Active3 2,183 (1,481 assigned, 702 slip seat); total 5,601. |   |   |   |   |
| Engine and major version | Sessions | Share | Supported at 1.0%? | Note |
| Chromium 83 | 171204 | 0.2075 | Yes | CT-7 tablets |
| Safari 26 | 140755 | 0.1706 | Yes |   |
| Safari 18 | 116744 | 0.1415 | Yes |   |
| Chromium 144 | 116235 | 0.1409 | Yes |   |
| Chromium 145 | 104905 | 0.1272 | Yes |   |
| Chromium 143 | 58230 | 0.0706 | Yes |   |
| Safari 17 | 33065 | 0.0401 | Yes |   |
| Safari 16 | 17824 | 0.0216 | Yes | 1,850 of these are 16.0 to 16.3 |
| Chromium 141 | 12422 | 0.0151 | Yes |   |
| Chromium 136 | 11527 | 0.014 | Yes | Mostly Samsung Internet 29 |
| Safari 15 | 10079 | 0.0122 | Yes | Safari 5,800; Chrome on iPhone 3,060; Google app 1,219 |
| Chromium 142 | 9120 | 0.0111 | Yes |   |
| Chromium 130 | 6210 | 0.0075 | No | Samsung Internet 28 |
| All others, each under 0.5% | 16596 | 0.0201 |   |   |
| Total | 824916 | 1 |   | Without 25,920 monitor sessions |

## driverline-3.9.0-rc2-fixes.patch

[Open the file](output/driverline-3.9.0-rc2-fixes.patch) · PATCH file, 23 KB

```
DriverLine 3.9.0-rc2: changes required before release (WES-07, 7.4 and 8.4)

Against the 3.9.0-rc2 tag. Four files: app.js, offline-queue.js, server.js, sw.js.
Nothing else changes: no dependencies, build, pipeline, database or hosting.
F numbers are lines in the findings log.

  app.js            F-04 F-05 F-06 F-09 F-10 F-11 F-12 F-14
  offline-queue.js  F-07 F-08 F-09 F-11
  server.js         F-01 F-09 F-13
  sw.js             F-02 F-12

F-03 is a setting, not code: leave V1_DETENTION=on on all three containers.

File names have no folders. From the repo root, server.js is in place and the
other three are in src/:
  git apply --include=server.js <this file>
  git apply --directory=src --exclude=src/server.js <this file>

diff --git a/app.js b/app.js
index 67791b4..a712ba3 100644
--- a/app.js
+++ b/app.js
@@ -8,8 +8,10 @@ const LIVE_HOST = 'driverline.clinchridgefreight.com';
 
 const DRIVER_KEY = 'dl.driver';
 const DRAFT_PREFIX = 'dl.draft.';
+const OFFLINE_DATA = 'dl-data-v1'; // DATA in sw.js
 
-const THOUSANDS = /(?<=\d)(?=(?:\d{3})+(?!\d))/g;
+// No lookbehind: Safari before 16.4 refuses the whole file over it.
+const THOUSANDS = /\B(?=(?:\d{3})+(?!\d))/g;
 const BOL = /^(?<scac>[A-Z]{4})-(?<serial>(?!0+$)\d{7,10})$/;
 
 const REASONS = {
@@ -108,6 +110,26 @@ function hoursMinutes(total) {
   return h ? `${h} hr ${m} min` : `${m} min`;
 }
 
+/* ------------------------------------------------------------------ */
+/* Older browsers                                                      */
+/* ------------------------------------------------------------------ */
+
+/*
+ * The CT-7 tablets have Chrome 83 and iOS 15 has Safari 15.6. The build rewrites
+ * new syntax for them but does not add missing functions, so these two stand in
+ * for AbortSignal.timeout() and replaceChildren().
+ */
+function timeoutSignal(ms) {
+  const stop = new AbortController();
+  setTimeout(() => stop.abort(), ms);
+  return stop.signal;
+}
+
+function refill(node, children) {
+  node.textContent = '';
+  node.append(...children);
+}
+
 /* ------------------------------------------------------------------ */
 /* Server calls                                                        */
 /* ------------------------------------------------------------------ */
@@ -125,7 +147,7 @@ async function api(path, { method = 'GET', body } = {}) {
     credentials: 'same-origin',
     headers: body ? { 'Content-Type': 'application/json' } : {},
     body: body ? JSON.stringify(body) : undefined,
-    signal: AbortSignal.timeout(15000),
+    signal: timeoutSignal(15000),
   });
 
   if (res.status === 401 && path !== '/login') {
@@ -160,6 +182,13 @@ function forgetDriver() {
   });
   el.sheetForm.reset();
   el.claimForm.reset();
+  el.banner.hidden = true;
+  forgetOfflineData();
+}
+
+/* Trips the service worker kept for the last driver. 'no-store' does not reach it. */
+async function forgetOfflineData() {
+  if ('caches' in window) await caches.delete(OFFLINE_DATA).catch(() => undefined);
 }
 
 async function signIn(event) {
@@ -177,10 +206,11 @@ async function signIn(event) {
     const driver = await api('/login', { method: 'POST', body: { number, pin } });
     el.signinForm.reset();
     showError(el.signinError, '');
+    await forgetOfflineData();
     rememberDriver(driver);
     paintDriver();
     go('trips');
-    refreshBanner();
+    sendWaiting();
   } catch (err) {
     showError(
       el.signinError,
@@ -190,6 +220,9 @@ async function signIn(event) {
 }
 
 async function signOut() {
+  // Signing out needs signal, so this is the moment to send what is waiting.
+  await sendWaiting();
+  const unsent = await unsentWork();
   try {
     await api('/logout', { method: 'POST' });
   } catch (err) {
@@ -198,10 +231,23 @@ async function signOut() {
       return;
     }
   }
-  clearDrafts();
   forgetDriver();
   paintDriver();
   go('signin');
+  if (unsent) toast(`Not sent yet: ${unsent}. Saved here for when you sign in again.`);
+}
+
+/* What this driver has saved here that the office does not have, in words. */
+async function unsentWork() {
+  if (!state.driver) return '';
+  const { waiting } = await DLQueue.count(state.driver.id).catch(() => ({ waiting: 0 }));
+  const sheets = Object.keys(localStorage).filter((key) => key.startsWith(draftKey(''))).length;
+  return [
+    waiting && `${waiting} detention claim${waiting === 1 ? '' : 's'}`,
+    sheets && `${sheets} trip sheet${sheets === 1 ? '' : 's'}`,
+  ]
+    .filter(Boolean)
+    .join(' and ');
 }
 
 /* The cookie lasts one shift. Drafts stay so the driver gets them back. */
@@ -268,13 +314,13 @@ function show(view) {
 async function loadTrips() {
   const data = await api('/trips');
   state.trips = data.trips;
-  el.tripList.replaceChildren(...state.trips.map(tripCard));
+  refill(el.tripList, state.trips.map(tripCard));
   el.tripsEmpty.hidden = state.trips.length > 0;
   el.tripsStamp.textContent = `As of ${dayTime.format(new Date(data.asOf))}`;
 }
 
 function tripCard(trip) {
-  const last = trip.stops.at(-1);
+  const last = trip.stops[trip.stops.length - 1];
   const li = document.createElement('li');
   li.className = 'trip card';
   li.innerHTML = `
@@ -319,27 +365,28 @@ async function openSheet(id) {
     return go('trips');
   }
   state.trip = trip;
-  state.draft = { ...structuredClone(BLANK_SHEET), ...readDraft(trip.id) };
+  state.draft = { ...BLANK_SHEET, ...readDraft(trip.id) };
   $('sheet-trip').textContent = trip.number;
   showError(el.sheetError, '');
   fillSheet(state.draft);
   return show('sheet');
 }
 
+/* Drafts are kept per driver, so signing out does not have to throw them away. */
+function draftKey(id) {
+  return `${DRAFT_PREFIX}${state.driver.id}.${id}`;
+}
+
 function readDraft(id) {
   try {
-    return JSON.parse(localStorage.getItem(DRAFT_PREFIX + id)) || {};
+    // The second one is a draft from before 3.9, which had no driver in its name.
+    const saved = localStorage.getItem(draftKey(id)) || localStorage.getItem(DRAFT_PREFIX + id);
+    return JSON.parse(saved) || {};
   } catch (err) {
     return {};
   }
 }
 
-function clearDrafts() {
-  Object.keys(localStorage)
-    .filter((key) => key.startsWith(DRAFT_PREFIX))
-    .forEach((key) => localStorage.removeItem(key));
-}
-
 function fillSheet(draft) {
   for (const [name, value] of Object.entries(draft)) {
     const input = el.sheetForm.elements[name];
@@ -360,7 +407,7 @@ function sheetChanged(event) {
   const input = event.target;
   if (!input.name || !state.trip) return;
   state.draft[input.name] = input.type === 'checkbox' ? input.checked : input.value;
-  localStorage.setItem(DRAFT_PREFIX + state.trip.id, JSON.stringify(state.draft));
+  localStorage.setItem(draftKey(state.trip.id), JSON.stringify(state.draft));
   paintMiles();
 }
 
@@ -388,6 +435,7 @@ async function submitSheet(event) {
         notes: draft.notes.trim(),
       },
     });
+    localStorage.removeItem(draftKey(trip.id));
     localStorage.removeItem(DRAFT_PREFIX + trip.id);
     toast(`Trip sheet ${trip.number} is in.`);
     go('trips');
@@ -411,7 +459,7 @@ async function loadDetention() {
   if (!state.trips.length) await loadTrips();
   paintTripChoices();
   const { claims } = await api('/detention');
-  el.claimList.replaceChildren(...claims.map(claimRow));
+  refill(el.claimList, claims.map(claimRow));
 }
 
 function option(value, label) {
@@ -423,7 +471,10 @@ function option(value, label) {
 
 function paintTripChoices() {
   const keep = el.claimTrip.value || String(state.trip ? state.trip.id : '');
-  el.claimTrip.replaceChildren(...state.trips.map((t) => option(t.id, t.number)));
+  refill(
+    el.claimTrip,
+    state.trips.map((t) => option(t.id, t.number))
+  );
   if (keep && state.trips.some((t) => String(t.id) === keep)) el.claimTrip.value = keep;
   paintStopChoices();
 }
@@ -431,7 +482,10 @@ function paintTripChoices() {
 function paintStopChoices() {
   const trip = state.trips.find((t) => String(t.id) === el.claimTrip.value);
   const stops = trip ? trip.stops : [];
-  el.claimStop.replaceChildren(...stops.map((s) => option(s.id, `${s.facility}, ${s.city}`)));
+  refill(
+    el.claimStop,
+    stops.map((s) => option(s.id, `${s.facility}, ${s.city}`))
+  );
 }
 
 function claimRow(claim) {
@@ -528,16 +582,22 @@ async function submitClaim(event) {
   event.preventDefault();
   if (state.busy) return;
 
+  const driverId = state.driver.id;
   const claim = readClaim();
   if (!claim || !(await confirmClaim(claim))) return;
 
   setBusy(el.claimSubmit, true);
   try {
-    await DLQueue.add(claim);
+    await DLQueue.add(claim, driverId);
     el.claimForm.reset();
 
-    const result = navigator.onLine ? await DLQueue.flush() : { sent: 0, parked: 0, left: 1 };
-    if (result.left > 0) {
+    const result = navigator.onLine
+      ? await DLQueue.flush(driverId)
+      : { sent: 0, parked: 0, left: 1 };
+    if (result.signedOut) {
+      sessionExpired();
+      toast('Claim saved. Sign in again to send it.');
+    } else if (result.left > 0) {
       await DLQueue.requestSync();
       toast('Claim saved. It will send by itself when you have signal.');
     } else if (result.parked > 0) {
@@ -554,21 +614,48 @@ async function submitClaim(event) {
   }
 }
 
-/* The banner button. iPhones have no background sync, so they need this one. */
+/* The banner button, for a driver who does not want to wait for sendWaiting(). */
 async function sendNow() {
-  const result = await DLQueue.flush();
+  const result = await DLQueue.flush(state.driver.id);
+  if (result.signedOut) {
+    sessionExpired();
+    toast('Your claims are saved. Sign in again to send them.');
+    return;
+  }
   toast(result.left > 0 ? 'Still no luck. Try again when you have signal.' : 'All claims sent.');
   await refreshBanner();
 }
 
+/*
+ * The cab tablets and iPhones have no background sync, so the page sends the
+ * queue itself: at start, at sign-in, at sign-out, when signal comes back, and
+ * once a minute for the tablets, which keep the page open for weeks.
+ */
+async function sendWaiting() {
+  if (!state.driver) return;
+  try {
+    const driverId = state.driver.id;
+    const { waiting } = await DLQueue.count(driverId);
+    if (waiting) {
+      const { sent } = await DLQueue.flush(driverId);
+      if (sent) toast(sent === 1 ? 'Your saved claim is sent.' : `${sent} saved claims are sent.`);
+    }
+    await refreshBanner();
+  } catch (err) {
+    console.warn('queue', err);
+  }
+}
+
 async function refreshBanner() {
-  const { waiting, parked } = await DLQueue.count();
+  if (!state.driver) return;
+  const driverId = state.driver.id;
+  const { waiting, parked } = await DLQueue.count(driverId);
   el.banner.hidden = !state.driver || waiting + parked === 0;
   if (waiting) {
     el.bannerText.textContent =
       waiting === 1 ? '1 claim is waiting to send.' : `${waiting} claims are waiting to send.`;
   } else if (parked) {
-    const [first] = await DLQueue.list('parked');
+    const [first] = await DLQueue.list('parked', driverId);
     el.bannerText.textContent = `A claim was not accepted: ${first.note}`;
   }
 }
@@ -582,8 +669,9 @@ async function loadSettlement() {
   $('settlement-period').textContent =
     `${calendarDay(data.from)} to ${calendarDay(data.to)}, pays ${calendarDay(data.paysOn)}`;
   $('settlement-total').textContent = dollars.format(data.total);
-  $('settlement-lines').replaceChildren(
-    ...data.lines.map((line) => {
+  refill(
+    $('settlement-lines'),
+    data.lines.map((line) => {
       const row = document.createElement('tr');
       [calendarDay(line.day), line.item, dollars.format(line.amount)].forEach((text, i) => {
         const cell = document.createElement('td');
@@ -644,9 +732,12 @@ async function holdScreen() {
 function listen() {
   window.addEventListener('hashchange', route);
   window.addEventListener('hashchange', holdScreen);
-  window.addEventListener('online', refreshBanner);
+  window.addEventListener('online', sendWaiting);
   window.addEventListener('offline', refreshBanner);
   document.addEventListener('visibilitychange', holdScreen);
+  setInterval(sendWaiting, 60000);
+  // A property, so it replaces the onclick in index.html, which the live policy blocks.
+  $('send-now').onclick = sendNow;
 
   el.signinForm.addEventListener('submit', signIn);
   $('sign-out').addEventListener('click', signOut);
@@ -661,7 +752,10 @@ function listen() {
 
   el.sheetForm.addEventListener('input', sheetChanged);
   el.sheetForm.addEventListener('submit', submitSheet);
-  el.sheetSubmit.addEventListener('click', () => el.sheetForm.requestSubmit());
+  // requestSubmit() needs Safari 16.
+  el.sheetSubmit.addEventListener('click', (event) => {
+    if (el.sheetForm.reportValidity()) submitSheet(event);
+  });
 
   el.claimTrip.addEventListener('change', paintStopChoices);
   el.claimForm.addEventListener('input', paintEstimate);
@@ -694,8 +788,7 @@ async function start() {
   }
   paintDriver();
   route();
-  refreshBanner();
+  sendWaiting();
 }
 
-window.DL = { sendNow };
 start();
diff --git a/offline-queue.js b/offline-queue.js
index a466e48..fc7d5e6 100644
--- a/offline-queue.js
+++ b/offline-queue.js
@@ -15,9 +15,10 @@
   const STORE = 'claims';
   const ENDPOINT = '/api/v2/detention';
   const SYNC_TAG = 'dl-claims';
+  const SEND_TIMEOUT = 20000;
 
   let dbPromise = null;
-  let running = null;
+  let running = Promise.resolve();
 
   function openDb() {
     dbPromise ??= new Promise((resolve, reject) => {
@@ -46,11 +47,29 @@
     });
   }
 
-  /* Save a claim on the device. Resolves with the local id. */
-  function add(payload) {
+  /*
+   * A random v4 UUID. crypto.randomUUID() needs Chrome 92, and the CT-7 tablets
+   * have 83. The build rewrites new syntax but does not add missing functions.
+   */
+  function newKey() {
+    const bytes = crypto.getRandomValues(new Uint8Array(16));
+    bytes[6] = (bytes[6] & 0x0f) | 0x40;
+    bytes[8] = (bytes[8] & 0x3f) | 0x80;
+    const hex = Array.from(bytes, (n) => n.toString(16).padStart(2, '0')).join('');
+    return hex.replace(/^(.{8})(.{4})(.{4})(.{4})(.{12})$/, '$1-$2-$3-$4-$5');
+  }
+
+  /*
+   * Save a claim on the device. Resolves with the local id. The key is made once,
+   * here, so every attempt to send this claim carries the same one. The driver is
+   * kept with it because the next person on a shared tablet is somebody else.
+   */
+  function add(payload, driverId) {
     return withStore('readwrite', (store) =>
       store.add({
         payload,
+        driverId,
+        key: newKey(),
         state: 'waiting',
         savedAt: new Date().toISOString(),
         note: null,
@@ -58,8 +77,10 @@
     );
   }
 
-  function list(state) {
-    return withStore('readonly', (store) => store.index('state').getAll(state));
+  /* One driver's claims, or everybody's when no driver is given (the worker). */
+  async function list(state, driverId) {
+    const items = await withStore('readonly', (store) => store.index('state').getAll(state));
+    return driverId === undefined ? items : items.filter((item) => item.driverId === driverId);
   }
 
   function remove(id) {
@@ -71,32 +92,31 @@
     return withStore('readwrite', (store) => store.put({ ...item, state: 'parked', note }));
   }
 
-  async function count() {
-    const waiting = await list('waiting');
-    const parked = await list('parked');
+  async function count(driverId) {
+    const waiting = await list('waiting', driverId);
+    const parked = await list('parked', driverId);
     return { waiting: waiting.length, parked: parked.length };
   }
 
   /*
-   * Send everything that is waiting, oldest first. Stops at the first sign of
-   * no signal and leaves the rest for next time. Safe to call twice: a second
-   * call while one is running gets the same promise.
+   * Send what is waiting, oldest first. Stops at the first sign of no signal and
+   * leaves the rest for next time. Safe to call twice: calls run one after the
+   * other, so a claim added during a run is picked up by the next one.
    */
-  function flush() {
-    if (!running) {
-      running = sendAll().finally(() => {
-        running = null;
-      });
-    }
+  function flush(driverId) {
+    const run = () => sendAll(driverId);
+    running = running.then(run, run);
     return running;
   }
 
-  async function sendAll() {
-    const items = await list('waiting');
-    const result = { sent: 0, parked: 0, left: items.length };
+  async function sendAll(driverId) {
+    const items = await list('waiting', driverId);
+    const result = { sent: 0, parked: 0, left: items.length, signedOut: false };
 
     for (const item of items) {
       let res;
+      const stop = new AbortController();
+      const timer = setTimeout(() => stop.abort(), SEND_TIMEOUT);
       try {
         res = await fetch(ENDPOINT, {
           method: 'POST',
@@ -104,13 +124,17 @@
           headers: {
             'Content-Type': 'application/json',
             // Server drops repeats with the same key, so a retry is harmless.
-            'Idempotency-Key': crypto.randomUUID(),
+            'Idempotency-Key': item.key,
           },
-          body: JSON.stringify(item.payload),
+          // The server refuses the claim if somebody else is signed in by now.
+          body: JSON.stringify({ ...item.payload, driverId: item.driverId }),
+          signal: stop.signal,
         });
       } catch (err) {
         // No signal, or it dropped mid-request. Try again next time.
         break;
+      } finally {
+        clearTimeout(timer);
       }
 
       if (res.ok) {
@@ -122,8 +146,12 @@
         await park(item, body.message || 'Payroll could not accept this claim.');
         result.parked += 1;
         result.left -= 1;
+      } else if (res.status === 409) {
+        // Another driver's claim. Keep it for them and carry on.
+        continue;
       } else {
         // Signed out, or the server is having a moment.
+        result.signedOut = res.status === 401;
         break;
       }
     }
diff --git a/server.js b/server.js
index 826e5aa..96b2373 100644
--- a/server.js
+++ b/server.js
@@ -5,6 +5,8 @@
  */
 'use strict';
 
+const crypto = require('crypto');
+const fs = require('fs');
 const path = require('path');
 const bcrypt = require('bcrypt');
 const express = require('express');
@@ -36,9 +38,19 @@ app.set('trust proxy', 1);
 /* Headers                                                             */
 /* ------------------------------------------------------------------ */
 
+// index.html carries its boot settings in an inline script, which the policy
+// would block. Allow that exact script by its hash, worked out from the built
+// file at start so a change to the settings cannot leave the two out of step.
+// There is no dist/ when the tests run ahead of the build.
+const INDEX = path.join(DIST, 'index.html');
+const INDEX_HTML = fs.existsSync(INDEX) ? fs.readFileSync(INDEX, 'utf8') : '';
+const BOOT_HASHES = [...INDEX_HTML.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(
+  ([, code]) => `'sha256-${crypto.createHash('sha256').update(code).digest('base64')}'`
+);
+
 const CSP = [
   "default-src 'self'",
-  "script-src 'self'",
+  ["script-src 'self'", ...BOOT_HASHES].join(' '),
   "style-src 'self'",
   "img-src 'self' data:",
   "font-src 'self'",
@@ -159,6 +171,7 @@ app.post(['/api/v1/logout', '/api/v2/logout'], (req, res, next) => {
 
 app.get(
   '/api/v2/receipts/:id(\\d+)',
+  requireSession,
   wrap(async (req, res) => {
     const { rows } = await pool.query(
       `SELECT c.id, c.amount, c.minutes, c.arrived, c.departed, c.bol, c.created_at,
@@ -166,8 +179,8 @@ app.get(
          FROM detention_claim c
          JOIN stop s ON s.id = c.stop_id
          JOIN driver d ON d.id = c.driver_id
-        WHERE c.id = $1`,
-      [req.params.id]
+        WHERE c.id = $1 AND c.driver_id = $2`,
+      [req.params.id, req.session.driverId]
     );
     if (!rows.length) return res.status(404).json({ message: 'No such receipt.' });
     res.type('application/pdf');
@@ -335,6 +348,12 @@ app.post(
   wrap(async (req, res) => {
     const key = req.get('Idempotency-Key');
     if (!key || key.length > 64) return res.status(400).json({ message: 'Missing idempotency key.' });
+    // The claim still goes to whoever is signed in, never to a name in the body.
+    // This only refuses one that a different driver saved on a shared tablet.
+    const savedBy = req.body.driverId;
+    if (savedBy !== undefined && String(savedBy) !== String(req.session.driverId)) {
+      return res.status(409).json({ message: 'Another driver saved this claim.' });
+    }
     const problem = claimProblem(req.body);
     if (problem) return res.status(422).json({ message: problem });
     const { status, claim } = await saveClaim(req.session.driverId, req.body, key);
diff --git a/sw.js b/sw.js
index 3151e9f..3c97c07 100644
--- a/sw.js
+++ b/sw.js
@@ -2,7 +2,7 @@
  * DriverLine service worker, 3.9
  *
  * - keeps the app shell on the device so DriverLine opens with no signal
- * - keeps the last trips and settlement on the device for the same reason
+ * - keeps the last trips on the device for the same reason; never pay
  * - sends queued detention claims when the browser says signal is back
  */
 importScripts('/assets/offline-queue.js');
@@ -26,11 +26,12 @@ const PRECACHE = [
   '/assets/img/tab-pay.svg',
   '/assets/img/stop-pickup.svg',
   '/assets/img/stop-drop.svg',
-  '/assets/img/no-signal.svg',
 ];
 
-// Screens a driver needs in a dead zone.
-const OFFLINE_DATA = ['/api/v2/trips', '/api/v2/settlement'];
+// Screens a driver needs in a dead zone. No pay information here (WES-07, 5.1).
+// app.js deletes this cache at sign-in, at sign-out and when a sign-in runs out.
+const OFFLINE_DATA = ['/api/v2/trips'];
+const DATA_WAIT = 6000;
 
 self.addEventListener('install', (event) => {
   event.waitUntil(
@@ -93,32 +94,29 @@ async function page(request) {
   }
 }
 
-/* Trips and settlement: show what we have at once, refresh behind it. */
+/*
+ * Trips: ask the server first, so the answer belongs to whoever is signed in and
+ * a sign-in that ran out is noticed. The copy on the device is for no signal, or
+ * for signal too weak to answer in a few seconds.
+ */
 async function data(event) {
   const cache = await caches.open(DATA);
-  const cached = await cache.match(event.request);
   const fresh = fetch(event.request).then(async (res) => {
     if (res.ok) await cache.put(event.request, res.clone());
     return res;
   });
-  if (cached) {
-    event.waitUntil(fresh.catch(() => undefined));
-    return cached;
-  }
-  return fresh;
+  const slow = new Promise((resolve) => setTimeout(resolve, DATA_WAIT));
+  const first = await Promise.race([fresh, slow]).catch(() => undefined);
+  if (first) return first;
+
+  const cached = await cache.match(event.request);
+  if (!cached) return fresh;
+  event.waitUntil(fresh.catch(() => undefined));
+  return cached;
 }
 
-/* Static files: cache first, and a placeholder for pictures we do not have. */
+/* Static files: cache first. */
 async function asset(request) {
   const cached = await caches.match(request, { cacheName: SHELL });
-  if (cached) return cached;
-  try {
-    return await fetch(request);
-  } catch (err) {
-    if (request.destination === 'image') {
-      const blank = await caches.match('/assets/img/no-signal.svg', { cacheName: SHELL });
-      if (blank) return blank;
-    }
-    return Response.error();
-  }
+  return cached || fetch(request);
 }
```

## sw-remove.js

[Open the file](output/sw-remove.js) · JavaScript code, 1 KB

```
/* DriverLine: takes the 3.9 service worker off a device. Serve at /sw.js when going back to 3.8.4. */
self.addEventListener('install', () => self.skipWaiting());

self.addEventListener('activate', (event) => {
  event.waitUntil(removeAll());
});

async function removeAll() {
  await self.clients.claim();
  const names = await caches.keys();
  await Promise.all(names.filter((n) => n.startsWith('dl-')).map((n) => caches.delete(n)));
  await self.registration.unregister();
  // 3.8 registers this file again on every load, so reload open pages only when 3.9 was really here.
  // Claims waiting in the 3.9 queue stay on the device.
  if (!names.some((n) => n.startsWith('dl-shell-3.9'))) return;
  const pages = await self.clients.matchAll({ type: 'window' });
  await Promise.all(pages.map((page) => page.navigate(page.url)));
}
```
