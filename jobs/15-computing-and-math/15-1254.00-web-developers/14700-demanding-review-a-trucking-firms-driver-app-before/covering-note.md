Morning Rosa,

Don't ship rc2, but March 29 still works. I recommend the board say "ship with named changes": rc3, which is rc2 plus the attached patch, provided it passes Priya's retest by Wednesday, March 25. If it doesn't, the next window is April 12.

**Why not rc2:** as it stands, no driver could file a detention claim. Devices that already have DriverLine get stuck on 3.8, and the deploy steps close the route 3.8 uses to send claims. New devices get a blank page.

Behind that, the CT-7 tablets can't sign in, and claims can be paid twice or to the wrong driver. Shared tablets show the last driver's pay, and anyone can open any claim receipt without signing in. The log has 31 findings: 14 are S1, and the rest can wait for 3.10 except the two below. Staging hid most of the S1s.

**Why March 29 holds:** the patch changes four files and fixes only S1s, so WES-07 allows the four-day retest. Full regression would end March 31.

**Before you forward the note:**
- **Commitments:** it gives dates to Josiah, Anthony, Priya, Alan, IT operations and the terminals. None of them has been asked yet.
- **Adam:** settlement will need signal, as it does today. Keeping it on shared tablets is what exposed the pay. Filing detention with no signal stays in.
- **Alan:** from March 29 the system prices every claim at the new rate, even for stops before April 1. I couldn't see the old rate, so he needs to decide how those should pay.
- **Tablets:** each one needs two restarts, with signal, before April 1 to pick up 3.9.

**For Josiah:**
- Leave `V1_DETENTION` on; skip step 3 of his deploy list.
- His fallback doesn't work. I added a small file, `sw-remove.js`, for a step-back version of 3.8.4; the log has the steps.

**What I couldn't test:** I ran rc2 and the patched version in desktop Chrome with live settings, a stand-in server framework and database, and older browsers imitated. I had no real CT-7 or iPhone, and I couldn't run his build or CI tests. Priya's bench CT-7 is out until Monday, March 23, but Anthony's list shows 11 spares in Knoxville. Opening with no signal on a real cab tablet can only be checked in the March 29 window.

Files are in output/:
- DriverLine-3.9-board-note.docx
- DriverLine-3.9-findings-log.xlsx
- driverline-3.9.0-rc2-fixes.patch
- sw-remove.js
