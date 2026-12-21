Janice,

The build is done, including a two-page Word note with the full day-by-day plan. Nothing has been loaded or syntax-checked, because I had no nginx, BIND or Postfix here. Instead I replayed two weeks of St. Croix web traffic and 30 days of their mail against the new rules, and it all came out as intended. George still has to run the checks written in each file before he loads it.

**These can't wait for the weekend:**
- **Friday, March 13, morning:** Dwight files a Downeast ticket so their spare mail server passes mail on to us, not to MAIL1.
- **Friday, March 13, 18:00:** Arthur starts copying. There are 3,369 GB to move, and the line carries only 2,160 GB over the weekend.
- **Monday, March 16, 09:00:** George loads an interim zone, then Dwight switches the name servers. After Tuesday 06:00 it is too late, and some customers would still reach the old servers on Saturday.

**Where people wanted opposite things:**
- **Gloria and Bradley:** four of Gloria's addresses don't exist on our site, so I used the nearest real page. Tracking, fuel, the trailer decals and eight other pages go to their own pages, not our home page.
- **George and Bradley:** there is no wildcard. I listed the ten unlisted addresses that get real mail.
- **Lisa and Bradley:** K. Theriault's mail bounces, as Lisa asked.
- **Dwight and Grace:** the dash-cam video is not safe to leave behind. Unit 417 is under the legal hold, so it is copied first.

**Questions for you:**
1. Can the rack go Friday, March 27 instead of Sunday night? I planned for Sunday as you told Downeast, but I recommend the 27th. The contract is paid to the 31st, and once the rack is gone there is no way back. Please answer by Friday the 13th.
2. Can Fundy Paper and Quoddy Seafoods keep sending EDI on port 80 until June 30? I recommend yes and built it that way; without it their EDI stops. Please answer by Wednesday the 18th.
3. Should we keep the disks from SCX-FS1 until counsel agrees in writing to what was left behind? I recommend yes. This has to be settled before the rack goes.
4. Should we buy another DigiCert certificate? The current one ends June 14 and EDI runs to September 30. I recommend yes, by May 1.

I added two files you didn't ask for. 1a is the interim zone. 2a is a new web.config for APP1; without it every EDI partner would be refused on Saturday.

Files are in output/:
- 1a-zone-stcroixexpress.com-INTERIM-load-Mon-Mar-16.txt
- 1b-zone-stcroixexpress.com-CUTOVER-load-Sat-Mar-21.txt
- 2-edge01-30-stcroix.conf
- 2a-SCX-APP1-web.config
- 3-mx1-postfix-changes.txt
- 4-SCX-FS1-share-plan.xlsx
- 5-cover-note-St-Croix-cutover.docx
