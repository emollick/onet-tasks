**To:** Soo-ah Harvey
**Copy:** Grace Stallworth
**Subject:** SHIP-26.09 rc2 ready for retest Monday 9/14

Soo-ah,

rc2 and the completed defect log are ready. No defect is still Open.

| Status | Count | Defects |
|---|---|---|
| Fixed - retest | 19 | 201–214, 216–219, 221 |
| Referred | 4 | 220, 222, 223, 225 |
| Duplicate | 1 | 215 (same as 214) |
| Won't fix | 1 | 224 (IE mode is not supported) |

**Still needed from others.** I haven't contacted any of these owners. The full request for each is in the log.
- **Ann Reed, SHIP-222:** which limited access price is right, $95.00 or $120.00? Please confirm by noon Wednesday 9/16. I changed neither, so rc2 still shows both.
- **Raul Tucker, SHIP-220:** a LoadLantern ticket for the search box label and text contrast. Our part, the frame title, is fixed.
- **Joseph Lawson, SHIP-223:** the blank terminal name in the confirmation email template.
- **Stephen Zhou, SHIP-225:** the sample hazmat shipping paper. The link is off the page until he supplies the file.

**Grace:** SHIP-220 and SHIP-222 are both High. Referred meets the release rule, but if Ann hasn't answered by Wednesday noon, you would need to decide whether the rates page goes live with two prices.

**For the retest**
- **What I tested:** I used desktop Chrome with a stand-in for the pickup API. I had no axe, NVDA, Firefox, Safari, iPhone or Apache server. Your axe, NVDA and curl runs will be the first real test of those fixes.
- **Cached files:** clear your browser cache first, because the script and style file names haven't changed.
- **Phone extensions, SHIP-203:** submit one request with an extension. rc1 never sent one, so we don't know that the API accepts it.
- **Terminal directory, SHIP-211:** I checked every row. Besides your three, Davenport, Lafayette and Madison had wrong details, and Youngstown was listed though closed. The page now matches all 34 open terminals.
- **Claim form redirect, SHIP-217:** this one wasn't on your fail list, but it broke when the old address had capital letters. It is fixed too.

**Names and dates:** I put "Web Administration" in BUILD.txt and under Resolved by. The standards ask for a name in BUILD.txt, so that needs adding. I dated everything 9/10. On the Referred rows, that is the date I logged the referral, not a fix date.

I left the rc2 result column on the redirect tab blank for you.

Files are in output/:
- SHIP-26.09-rc2.zip
- SHIP-26.09_defect-log.xlsx
