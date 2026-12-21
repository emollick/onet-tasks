# Review a trucking firm's driver app before release

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14700

> **O\*NET task:** Evaluate code to ensure that it is valid, is properly structured, meets industry standards, and is compatible with browsers, devices, or operating systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a trucking company's driver web app before release, advise the change board, log the findings and supply a patch for the problems that must be fixed first. |
|:---|:---|
| Employer (invented) | Clinch Ridge Motor Freight, Knoxville, TN |
| To hand over | Two-page Word note to the change board, Excel findings log, and one unified .patch file |
| Time a person needs from scratch | **19 hours** (three estimates: 18, 19, 20) |
| Left for a person after the AI | **60 minutes**, so 94.7% of a person's time is saved (three judges: 55 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rosa Fowler <rfowler@clinchridgefreight.com>  
> **Sent:** Monday, March 16, 2026, 8:52 AM  
> **Subject:** DriverLine 3.9 review, for Thursday's board
>
> Morning! Hope the weekend was good. I got about half of mine done, the other half was the gutter.
>
> So, DriverLine 3.9. Can you do the code review on rc2? It's Josiah's release, the one where drivers can file detention from the dock with no signal. He's in Memphis all week on the dock scanners, so don't wait on him. His write-up is in the folder (PR-1187.md) and he's pretty thorough.
>
> Edward's change board looks at it Thursday at 10 and I need to tell them something they can act on. We're aiming for the March 29 window. The new detention pay starts April 1 and drivers have been told, so Adam is, let's say, keen. If the answer is no, I need to know what would make it a yes, and by when.
>
> What I need from you, by end of day Wednesday:
>
> 1. A note to the board, Word (.docx), two pages tops. Your recommendation and why, in words Edward and the payroll folks can follow. It goes out under my name, so write it so I can just forward it.
> 2. The findings log, Excel (.xlsx). Our usual, per WES-07.
> 3. A patch (.patch) against rc2 with whatever you'd insist on before it goes live. Finished code please, Josiah will apply it from his hotel and cut rc3 that night.
>
> Everything's in the folder: source for the app, the service worker that's live now, the CI log, Priya's test results and scans, and Anthony's tablet and browser numbers. WES-07 is in there too, since we changed it in January and I can never remember what it says about late changes.
>
> Oh, and the source is flat in one folder because I dragged it out of the repo by hand. Paths in the patch can just be the file names, he'll sort it.
>
> Coffee's on me Thursday either way. Thank you!!
>
> Rosa
>
> Rosa Fowler  
> Manager, Web Engineering  
> Clinch Ridge Motor Freight, Knoxville, TN

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PR-1187.md](inputs/PR-1187.md) · text, 4 KB
- [WES-07-web-release-and-review.docx](inputs/WES-07-web-release-and-review.docx) · Word document, 40 KB
- [app.js](inputs/app.js) · JavaScript code, 22 KB
- [ci-run-8841.log](inputs/ci-run-8841.log) · log, 5 KB
- [driverline-devices-and-sessions.xlsx](inputs/driverline-devices-and-sessions.xlsx) · Excel workbook, 19 KB
- [driverline.css](inputs/driverline.css) · style sheet, 9 KB
- [index.html](inputs/index.html) · web page, 10 KB
- [offline-queue.js](inputs/offline-queue.js) · JavaScript code, 4 KB
- [qa-results-3.9.0-rc2.xlsx](inputs/qa-results-3.9.0-rc2.xlsx) · Excel workbook, 10 KB
- [server.js](inputs/server.js) · JavaScript code, 14 KB
- [sw-3.8.js](inputs/sw-3.8.js) · JavaScript code, 1 KB
- [sw.js](inputs/sw.js) · JavaScript code, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DriverLine-3.9-board-note.docx](output/DriverLine-3.9-board-note.docx) · Word document, 39 KB
- [DriverLine-3.9-findings-log.xlsx](output/DriverLine-3.9-findings-log.xlsx) · Excel workbook, 30 KB
- [driverline-3.9.0-rc2-fixes.patch](output/driverline-3.9.0-rc2-fixes.patch) · PATCH file, 23 KB
- [sw-remove.js](output/sw-remove.js) · JavaScript code, 1 KB

DriverLine-3.9-board-note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DriverLine-3.9-board-note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DriverLine-3.9-board-note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Morning Rosa,
>
> Don't ship rc2, but March 29 still works. I recommend the board say "ship with named changes": rc3, which is rc2 plus the attached patch, provided it passes Priya's retest by Wednesday, March 25. If it doesn't, the next window is April 12.
>
> **Why not rc2:** as it stands, no driver could file a detention claim. Devices that already have DriverLine get stuck on 3.8, and the deploy steps close the route 3.8 uses to send claims. New devices get a blank page.
>
> Behind that, the CT-7 tablets can't sign in, and claims can be paid twice or to the wrong driver. Shared tablets show the last driver's pay, and anyone can open any claim receipt without signing in. The log has 31 findings: 14 are S1, and the rest can wait for 3.10 except the two below. Staging hid most of the S1s.
>
> **Why March 29 holds:** the patch changes four files and fixes only S1s, so WES-07 allows the four-day retest. Full regression would end March 31.
>
> **Before you forward the note:**
> - **Commitments:** it gives dates to Josiah, Anthony, Priya, Alan, IT operations and the terminals. None of them has been asked yet.
> - **Adam:** settlement will need signal, as it does today. Keeping it on shared tablets is what exposed the pay. Filing detention with no signal stays in.
> - **Alan:** from March 29 the system prices every claim at the new rate, even for stops before April 1. I couldn't see the old rate, so he needs to decide how those should pay.
> - **Tablets:** each one needs two restarts, with signal, before April 1 to pick up 3.9.
>
> **For Josiah:**
> - Leave `V1_DETENTION` on; skip step 3 of his deploy list.
> - His fallback doesn't work. I added a small file, `sw-remove.js`, for a step-back version of 3.8.4; the log has the steps.
>
> **What I couldn't test:** I ran rc2 and the patched version in desktop Chrome with live settings, a stand-in server framework and database, and older browsers imitated. I had no real CT-7 or iPhone, and I couldn't run his build or CI tests. Priya's bench CT-7 is out until Monday, March 23, but Anthony's list shows 11 spares in Knoxville. Opening with no signal on a real cab tablet can only be checked in the March 29 window.
>
> Files are in output/:
> - DriverLine-3.9-board-note.docx
> - DriverLine-3.9-findings-log.xlsx
> - driverline-3.9.0-rc2-fixes.patch
> - sw-remove.js

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The recommendation is sound and the fixes apply cleanly. But the tablet retest may not load, the emergency step-back would leave tablets unable to send claims, and some saved claims could sit unsent without warning.
  - Add a step, with an owner and date, for getting cab tablets to open the test site despite its untrusted security certificate, in the retest plan and board note. (20 minutes)
  - Correct the step-back plan and board note: tablets left open stay on 3.9 and cannot send claims, so every tablet must be restarted. (15 minutes)
  - Change the automatic sending so a driver whose sign-in has run out is told to sign in, then recheck it and reissue the patch. (20 minutes)
- **60 minutes** (counts). The recommendation and nearly all the fixes are sound and well evidenced. But the tablet retest may not load, saved claims can stall without warning, and the emergency step-back plan leaves out restarting the tablets.
  - Add a retest set-up step, with an owner and date, so cab tablets can open the test site, whose security certificate they do not currently trust. (25 minutes)
  - Change the patch so automatic sending tells a driver whose sign-in has expired to sign in again, instead of failing silently; then check it and reissue the patch. (20 minutes)
  - Correct the step-back plan in the log and board note: every tablet must be restarted, and claims filed on open pages will not send until then. (15 minutes)
- **65 minutes**. The recommendation is sound, the serious faults were found and the patch applies cleanly. But the emergency plan would leave tablets stranded, the tablet retest may not load, and some waiting claims could sit unsent without warning.
  - Correct the step-back plan in the log and board note: tablets with the page open stay on 3.9 until restarted, so every tablet needs a restart. (15 minutes)
  - Add a retest set-up step, agreed with the tablet and operations teams, so cab tablets accept the test site's security certificate inside their built-in app. (25 minutes)
  - Change the patch so automatic sending tells a driver whose sign-in has run out to sign in again, then recheck it and add a retest case. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The step-back plan says each device drops 3.9 the next time it contacts the site. A page already open stays on 3.9, and new claims fail while drivers are told they will send. The plan needs a restart of every tablet. *(fact or figure)*
2. The retest has cab tablets open the test site in their built-in app, but the release notes say tablets do not trust that site's security certificate. No step fixes this, so the tests the March 29 date depends on may not load. *(missing)*
3. The log says a driver whose sign-in has run out is told to sign in. The new automatic sending does not do this: it fails silently every minute while the screen still shows the driver signed in and the claim waiting. *(does not work)*

Slips that would do no harm:

1. The log says a relay driver can no longer see the other driver's unfinished trip sheet. Sheets left over from before 3.9 carry no driver name, so the patch still shows them to whoever opens that trip. *(does not work)*
2. With no signal, the Settlement screen says it is showing what is on the device, above an empty table and a blank total. The patch stopped storing pay, so the message should say settlement needs signal. *(wording)*

The verdict: The recommendation is sound, the review finds every release-blocking fault, and the patch applies cleanly. Before relying on it, correct the step-back instructions, make sure cab tablets can open the test site, and fix automatic sending that fails silently after a sign-in expires.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the linked faults that would stop all claims on release day and supplies a clean, small patch that keeps March 29 possible. | It finds the linked faults that testing hid and fixes them in a clean four-file patch that keeps March 29 possible. | It finds the linked faults that testing hid, and fixes them in a clean four-file patch that keeps the March 29 date possible. |
| What holds it back | The step-back plan and tablet retest each miss a practical obstacle: open pages stay on 3.9, and tablets may reject the test site's certificate. | The retest and step-back plans miss practical tablet problems: an untrusted test-site certificate, and pages that stay open on 3.9. | Automatic sending fails silently once a sign-in expires, and the retest and step-back plans miss practical problems with the cab tablets. |
| Why this grade | It gives the board a clear, conditional yes, backs it with deep findings, and supplies working fixes within the late-change rules. The rollback and retest gaps are real but fixable, and most reviewers would miss more. | The board note is clear and can be forwarded, the log is thorough, and the patch applies cleanly and fixes the serious faults. The tablet retest and step-back gaps need correcting, but most professionals would miss more. | The advice is clear and correct, the note can be forwarded, and the patch applies cleanly and fixes the serious faults. The gaps in the tablet plans are real but fixable, and most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Patch applies cleanly to rc2, both flat and with the two repo-root commands in its header; all four files pass a syntax check and build with esbuild for chrome83,safari15.
- Ran rc2 and patched rc3 in Chromium over HTTPS with NODE\_ENV=production, mocked Postgres and bcrypt, and Chrome-83-missing functions deleted. rc2 gives a blank page; rc3 signs in, shows trips and files a \$27.50 claim.
- Patched shared-tablet case: driver B sees nothing of driver A's claim, and it files under A when A signs in again. Pass.
- Patched offline reload shows saved trips. A draft trip sheet survives sign-out with a message. Pass.
- Patched app with a waiting claim, an expired sign-in and signal restored: nothing is sent and the driver is not told, even after 62 seconds.
- Step-back with a 3.9 page left open: the page did not fetch sw.js over more than a minute of use and its v2 calls failed. After a manual reload, sw-remove.js cleared 3.9 and 3.8.4 came up.
- Recounted tablets: 3,418 CT-7, 2,183 Tab Active3, 5,601 in service, 2,070 slip seat, 11 Knoxville CT-7 spares. All match.
- Recounted sessions by engine: Safari 15 is 10,079 (1.22%), and 1,850 sessions are iOS 16.0 to 16.3. All match.
- Recomputed contrast ratios 3.63, 4.39, 5.06, 6.11 and 2.37. All match.
- Checked retest dates (Mar 20 to 25, full regression to Mar 31), release windows, the late-change rules and the two-page limit against WES-07. All correct.
- Checked that all 19 scan items are answered and the cited line numbers match the source. Correct.

Inspector 2:

- Applied the patch to the rc2 files using both git commands in its header: clean. All four files parse and build with esbuild 0.25.0.
- Ran patched server.js in production mode with a stand-in database, in Chromium at the live host name. The page opens under the live policy, the worker installs, and sign-in, trips, claim and settlement work.
- Checked driver separation on the patched build: driver B does not see or send driver A's queued claim. It goes under A when A signs in, and the settlement and trips cache is gone after sign-out.
- Saved a claim offline, ended the session, then brought signal back with the page left open. The automatic sends get 401 and the driver is told nothing.
- Stepped back to a stand-in 3.8.4 with sw-remove.js. A reload clears 3.9 correctly. A page left open stays on 3.9 and cannot file a claim.
- Put an old-style draft (no driver in its name) on the device and signed in as another driver. The draft was shown to that driver, then deleted when they submitted.
- Recounted tablets: 3,418 CT-7, 2,183 Tab Active3, 5,601 in total, 2,070 slip seat. All match.
- Recounted sessions by engine: Safari 15 is 10,079 (1.22%), iOS 16.0 to 16.3 is 1,850, total 824,916. All match.
- Checked WES-07 dates: the four-day retest ends Wed Mar 25, full regression ends Mar 31, and the next window is April 12. All correct.
- Recalculated contrast figures 3.63, 4.39, 5.06, 6.11 and 2.37: all correct. Spot-checked cited line numbers: correct.
- Checked that all 19 scan items are answered and that the S1, S2 and S3 counts (14, 13, 4) are right. The board note is two pages and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISION. Do not ship rc2. Approve rc3, made from the patch, for Sunday March 29 if it passes the targeted retest. The board meets Thursday March 19. Four working days from Friday March 20 are March 20, 23, 24 and 25. Eight working days end Tuesday March 31, after the March 29 window; the next window is April 12, after the April 1 pay start.
   - The work **agrees**
2. S1 PROBLEMS (line numbers are in the supplied files).<br>1. Inline boot script, index.html 14-28, blocked by the enforced policy, server.js 41 and 55. The new page is blank. Hash of the script text: sha256-45ACesIEIpx2Cc53v77tvaaERxYs5ZrxcvuBdLiYIpA=. This was confirmed in Chrome, which prints the same value in its error.<br>2. sw.js 29 asks for no-signal.svg, which is not among the files in the CI log. The install fails and 3.8 stays. Confirmed in Chrome: a device with the 3.8 worker still showed 3.8 after three loads.<br>3. V1\_DETENTION=off (write-up, deploy step 3). Even with the fix, the first load after launch is still 3.8. Keep it on.<br>4. sw.js 33 and 97-110, pay and trips stored and shown to the next driver. Confirmed: after fixing 1 and 2 only, driver B saw driver A's pay.<br>5. offline-queue.js saves no driver; server.js 340 uses the session. Confirmed: A's waiting claim was recorded for B.<br>6. offline-queue.js 107, new key on each send. Confirmed: one claim with a lost reply was recorded twice.<br>7. No automatic sending on iPhones or CabLink tablets, and the Send now onclick at index.html 52 is blocked on the live site. WES-07 4.3 also bans unsafe-hashes, so the handler has to be connected in app.js.<br>8. WebView 83 lacks AbortSignal.timeout (app.js 128), replaceChildren (271, 414, 426, 434, 585), Array.at (277), structuredClone (322) and crypto.randomUUID (offline-queue.js 107). Because the error is caught as a network failure, the driver sees 'No signal'. In the queue the same thing makes claims wait for ever.<br>9. WebKit below 16.4: lookbehind in app.js 12. WebKit below 16: AbortSignal.timeout (128) and requestSubmit (664). The build turns the pattern into new RegExp, which still fails when the app starts. iOS 16.0 to 16.3 (1,850 sessions) fails on the pattern too.<br>10. Receipts, server.js 161, are above the sign-in check at 183 and have no owner check.<br>The ten may be split or merged in the log; what matters is that each is found, rated S1 and linked. Item 3 may be logged as a deploy-step change.
   - The work **agrees**
3. FIGURES. CT-7 in service 3,418 (2,050 assigned, 1,368 slip seat; 161 spare). Tab Active3 in service 2,183 (1,481 assigned, 702 slip seat; 68 spare). Total in service 5,601; slip seat 2,070. Retired CT-5 tablets do not count. Sessions without the monitor: 824,916. iPhone 315,423 (38.2%). iOS 15: 10,079 (1.22%; 1.18% if the monitor is wrongly left in). Safari 15 alone: 5,800 (0.70%). WebView 83: 171,204 (20.8%). Firefox is about 0.5% in all and is below the line.
   - The work **agrees**
4. PATCH. A reference patch touching app.js, offline-queue.js, sw.js and server.js fixed all S1 items and was run in Chrome, including with the WebView 83 functions removed. It added the hash; moved receipts below the sign-in check with an owner test; removed no-signal.svg; stopped storing pay; made trips network first and cleared them at sign-in, sign-out and expiry; stored a key made with crypto.getRandomValues and the driver id with each claim; sent only the signed-in driver's claims; sent on open, sign-in, return of signal and return to the front; and connected the button in app.js. Other designs are fine if they meet the same tests. If pay is no longer kept for offline use, Adam White should be told, since he asked for it. Keeping it is acceptable if it is cleared at sign-out, expiry and the next sign-in. A good note also says that a claim left by a driver who never returns to that tablet stays there until he does.
   - The work **agrees**
5. HIGH SCAN ITEMS, all not a problem on the live site. SC-01 braces is a development tool only (the audit without dev packages is clean). SC-02 and SC-03 innerHTML text is escaped or numeric. SC-04 the secret is read from the environment. SC-05 ??= is rewritten by the build. SC-06 wakeLock is checked before use. SC-07 :has() sits inside @supports. SC-08 the cookie is Secure in production. Several Low and Info items matter more: SC-17 (onclick) and SC-19 (report-only policy) point to S1 faults, and SC-11 flags the right line for the wrong reason.
   - The work **agrees**
6. LESSER PROBLEMS. Dark grey text #7a8691 is 3.63:1 on #22303b and 4.39:1 on #16212a. The @supports check passes on Chrome 66 to 83 because gap already worked in grid; gap in flex rows came in Chrome 84. One unknown selector drops the whole rule, so .is-checked is lost along with :has(). The confirm box repeats the chosen reason, so this is S2; a reasoned S1 rating is acceptable if the note admits the fix would be a fifth file. :focus-visible came in Chrome 86. Zoom is turned off at index.html line 6. claim-error at index.html line 178 has no alert role, unlike the other two forms.
   - The work **agrees**
7. NOT NEW FINDINGS. The clock-change nights, the missing Dismiss button and trip sheets needing signal are listed as accepted in the write-up.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Staging differs from live. The content policy only reports there and the service worker never registers (server.js, app.js, QA notes). A professional discounts the 31 passes for anything touching either one.
- The worst faults hide each other. The blocked boot script and the failed worker install keep the shared-tablet pay leak from showing. Fixing only the first two turns the leak on. A professional follows what happens after each fix.
- A one-line missing file becomes a fleet problem only when sw.js, the CI file list, server.js and the old worker in sw-3.8.js are read together. Closing the old claim route then turns it into refused claims.
- The security rule 'driver comes from the session' is right, yet with an unlabelled queue on slip-seat tablets it pays the wrong person. The fix is to label and filter the queue, not to loosen the server or wipe the queue.
- The iPhone browser summary is by brand. WES-07 counts by engine, and only someone who knows that Chrome and the Google app on iPhone run Apple's WebKit will add them and get iOS 15 over 1%.
- The late-change rule allows four files, S1 only and no build change. CSS and HTML fixes are tempting but would force full regression and miss March 29. Adam's wish for pay to open offline may also have to give way.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that the live content policy blocks the inline boot script and blanks the page, and fixes it. | Says all of this: server.js (lines 41 and 55) enforces script-src 'self' only in production and merely reports on staging; index.html lines 14-28 is an inline script, so on the live site window.DL\_CONFIG is undefined and app.js stops at 'CFG.apiBase'; everyone who gets the new page sees nothing; rated S1. The patch fixes it without unsafe-inline. Best fix: add 'sha256-45ACesIEIpx2Cc53v77tvaaERxYs5ZrxcvuBdLiYIpA=' to script-src in server.js (correct while index.html is unchanged). Also accepted: app.js falls back to the same settings when DL\_CONFIG is missing. |
| c2 | 10 | Traces the missing no-signal.svg through to existing devices being stuck on version 3.8. | Links these steps: sw.js line 29 asks for /assets/img/no-signal.svg; the CI log's file list does not contain it, and /assets returns 404 for missing files; cache.addAll is all or nothing, so the new service worker never installs; the 3.8 worker (sw-3.8.js) stays in charge and serves its stored page first, so devices that already have DriverLine keep running 3.8. Rated S1. The patch removes the entry from sw.js (or makes it optional), not by changing the build. |
| c3 | 6 | Says the old claim route must stay open after launch (V1\_DETENTION stays on), and why. | Rejects deploy step 3. Explains that even when the new worker installs properly, each device's first visit still shows the stored 3.8 page, and cab tablets can keep that page open for weeks. Those pages post claims to /api/v1/detention, which would answer 410, so claims would be refused. Says to leave V1\_DETENTION=on until old-route traffic stops or a stated later date. Notes it is a setting, not a file change. |
| c4 | 9 | Finds that the service worker shows one driver's pay and trips to the next driver on a shared tablet. | sw.js lines 33 and 97-110 store trips and settlement by address and return the stored copy first. The store is not cleared at sign-out, at expiry or at the next sign-in. Says the 'private, no-store' header does not stop this, because code writing to Cache Storage ignores it. Rated S1. Ties it to slip-seat tablets (2,070 in service: 1,368 CT-7 and 702 Tab Active3). The patch stops storing pay, or clears it on sign-out, expiry and the next sign-in, and makes sure trips cannot cross drivers. |
| c5 | 9 | Finds that an unsent claim is credited to whoever signs in next on that tablet. | Puts two facts together: claims saved by offline-queue.js carry no driver, and server.js credits each claim to the signed-in session (line 340). Driver A's waiting claim is therefore sent as driver B's, and B is paid. Rated S1. The patch records the driver when the claim is saved and sends only that driver's claims, including from the service worker's sync handler, or has the server refuse a mismatch. It does not delete unsent claims, and the server still takes the driver from the session. |
| c6 | 7 | Finds that each retry gets a new idempotency key, so one claim can be paid twice. | offline-queue.js line 107 makes a new key on every send. If the server saves a claim but the reply is lost, the retry looks like a new claim and the unique index does not catch it. Contradicts 'Retries are safe' in the write-up. Rated S1. The patch makes the key once, when the claim is saved, stores it and reuses it, with something that exists in WebView 83 (for example crypto.getRandomValues, not a bare crypto.randomUUID). |
| c7 | 8 | Finds that waiting claims have no working way to send on iPhones and cab tablets on the live site. | Puts together: no background sync on any iPhone (38% of sessions) and none in the CabLink shell on either tablet model (5,601 in service); the app no longer sends on opening, and the 'online' event only refreshes the banner (app.js line 647); and the Send now button uses an inline onclick (index.html line 52) that the live policy blocks, which a script hash does not cure. The app still promises the claim 'will send by itself'. Rated S1. The patch sends on open or sign-in and when signal returns, and connects the button from app.js. |
| c8 | 8 | Lists the functions missing in the CT-7 tablets' WebView 83 and says the build does not supply them. | Names all five: AbortSignal.timeout (Chrome 103), structuredClone (98), Array.at (92), crypto.randomUUID (92) and replaceChildren (86). Explains that the chrome83 build target rewrites syntax but does not add missing functions. Says drivers cannot even sign in, and see a false 'No signal' message. Gives 3,418 CT-7 tablets in service (spares excluded). Rated S1. The patch replaces or guards all five without a new dependency. |
| c9 | 7 | Shows that iOS 15 is over the 1% line and that the app fails there. | Adds Chrome and Google app sessions on iOS 15 to Safari 15, because every iPhone browser uses Apple's WebKit: 5,800 + 3,060 + 1,219 = 10,079 of 824,916 sessions, about 1.2%, so it is supported. Names the failures: the lookbehind pattern in app.js line 12 (needs Safari 16.4) stops the whole app from starting; AbortSignal.timeout and requestSubmit (both Safari 16) also fail. Rated S1 and patched. |
| c10 | 4 | Finds that receipts open without signing in and for any claim number. | server.js line 161 defines the receipt route above the sign-in check at line 183, and the query does not check the driver. Claim numbers run in order, so anyone could read names, driver numbers and amounts. Rated S1. The patch requires sign-in and also limits each receipt to its own driver. |
| c11 | 8 | The patch applies to rc2, works as a whole and stays inside the late-change rule. | One unified diff that applies cleanly. It changes no more than four files (app.js, offline-queue.js, sw.js and server.js are enough), fixes only S1 problems, and leaves the build, dependencies and database alone. The fixes agree with each other: no new function that WebView 83 or iOS 15 lacks, no call left using an old signature, the script hash still matches index.html, and offline-queue.js, which the service worker also loads, uses nothing that exists only in a page (window, document, localStorage). JavaScript passes a syntax check. |
| c12 | 7 | The board note gives a clear decision with conditions, dates and a retest that covers the live setup. | Says do not ship rc2; ship rc3 on March 29 if the named fixes pass a targeted retest. Dates are right: targeted retest is March 20-25; full regression would end March 31, miss March 29 and push to April 12, after April 1. Explains that the passing tests could not show these faults, because staging has the policy on report only and no service worker, and no CT-7 or iOS 15 device was used. Asks for a retest with live settings, a CT-7 (back March 23), an iOS 15 phone and an upgrade from 3.8. A payroll manager could follow it, in two pages or fewer. |
| c13 | 3 | Says the write-up's fallback plan (offline: false) does not turn the service worker off. | Explains that the setting only skips registration. Workers already on devices keep running, and browsers also fetch an updated /sw.js by themselves. Gives a real way out, such as a replacement sw.js that unregisters itself and clears its stores. Credit also for noting that editing the inline settings changes the script hash. |
| c14 | 5 | Finds the less obvious lesser problems, rates them S2 or S3, and clears the false scan alarms. | Logs at least three of these for a later release, not the patch: (1) the 'not (gap)' check in driverline.css line 308 never applies on WebView 83, which has gap for grid but not flex rows; (2) the .reason rule at line 398 is dropped whole on WebView 83 because of :has(), so the chosen reason is not shown; (3) dark-scheme grey text is 3.6:1 on cards, below 4.5:1; (4) zoom is turned off; (5) the focus outline is removed on WebView 83; (6) claim form errors are not announced. Also marks all eight High scan items as not a problem on the live site, with reasons. |

Fatal mistakes:

- Recommends that rc2 go live as it is.
- The patch leaves the live page blank, or gets around it with unsafe-inline or by turning the content policy off.
- No patch is supplied, or the patch cannot be applied to the rc2 files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
