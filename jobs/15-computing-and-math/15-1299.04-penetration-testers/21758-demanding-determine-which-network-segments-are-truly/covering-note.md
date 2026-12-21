Hannah,

The workbook for Floyd and the two-page memo to Glenda are done. The answer to Glenda is no: she can't tell Harold that two failed and seven were fine.

| Result | Segments |
|---|---|
| Isolated | GUEST |
| Not isolated | CORP, VOICE, FACIL, PRINT, DEV, TRAIN, MAIL |
| Not tested | VPN PARTNER |

**Where this differs from Otis's results**
- **VPN PARTNER:** our test account was in the IT staff group, so Otis scanned approved IT access. The rules look right for partners, but nobody has tested them.
- **DEV:** the firewall blocked the laptop partway through, so "all filtered" was not a real result. An expired rule still lets developers reach the live token servers.
- **FACIL:** the camera recorder is also plugged directly into the payment server network, where a scan can't see it.
- **MAIL:** the rule only opens from 10 PM to 2 AM, and Otis scanned in the afternoon.
- **PRINT, VOICE and TRAIN:** the firewall let traffic through to agent PCs. TRAIN can also open the call recorder.

**Most urgent: call recordings**
- BCPC's change log says calls have been recorded start to finish since November 18. The recorder is therefore almost certainly storing card numbers and security codes.
- I based this on the log; nobody opened a recording.
- You may want to call Glenda before she reads it in the memo.

**The fixes**
I ran the firewall changes through a model of the January 12 rules. All 17 current approved flows still work. The 18th, DEV to the token server, expired September 30, so I close it. The commands have not been run on a real firewall.

**The retest**
A full rescan of all nine would take about 12 hours 40 minutes, and the window is seven. The plan takes 5 hours 55 minutes. It fully scans DEV and VPN PARTNER and targets the changes elsewhere.

**Before you send the memo**
1. It goes out under your name, dated January 14. Change either if you need to.
2. It promises Glenda written results by Wednesday, January 28. That date is my proposal; is it one you can keep?
3. It asks for two things the retest depends on: Harold's agreement to the targeted plan, and Richard Reynolds's signature for three added addresses.

Other assumptions and questions are on the workbook's Open points sheet.

Files are in output/:
- BCPC_segmentation_results_and_fixes.xlsx
- Memo_to_Glenda_Wright_segmentation_results.docx
