# Rebuild sale-day website and bidding alarms

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14762

> **O\*NET task:** Set up or maintain monitoring tools on Web servers or Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild the monitoring for twelve sale barns' websites, online bidding and live video, test it against thirteen weeks of history, and explain it to the owner. |
|:---|:---|
| Employer (invented) | Soldier River Sale Services LLC, Charter Oak, IA |
| To hand over | Folder of monitoring configuration files with install notes, Excel look-back, two-page Word letter and one-page PDF duty card |
| Time a person needs from scratch | **34 hours** (three estimates: 30, 34, 38) |
| Left for a person after the AI | **70 minutes**, so 96.6% of a person's time is saved (three judges: 70 minutes, 70 minutes, 72 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Patterson <janet@soldierriversales.com>  
> **To:** Tunde Morgan <tunde@soldierriversales.com>  
> **Date:** Tuesday, October 13, 2026, 7:12 AM  
> **Subject:** Our alarms, before the big calf sales
>
> Good morning Tunde,
>
> First off, thank you for staying late with Amber last night. Buffalo Ridge noticed too.
>
> I have put this off all summer and I'm done putting it off. Our monitoring cried wolf until everybody quit listening, and the times it counted we heard from the barns instead. I would like you to redo it from the ground up, on the mon1 machine and the software we already have. I'd like to switch it on Monday morning, the 19th, and I want it to carry us until the barns go dark after December 19.
>
> It has to keep the promises in our barn agreement, and it has to live with the phone rules I sent around in September. Where you have to choose, choose, and tell me plainly.
>
> Here's what I need from you by Friday:
>
> 1. **The new setup itself.** A folder with every file mon1 needs, finished, so Bryan can copy it over and restart things without asking you questions. Put in a short text file with the steps for him, and how he can prove it works before we trust it.
> 2. **A look back, in Excel.** Run your new rules against July 13 to October 11. For everything in Evelyn's trouble log, would we have been told, who, and how soon? Then list every other time a phone would have gone off in those thirteen weeks, so I know what I'm asking people to live with.
> 3. **A letter to me, in Word, two pages at most.** What will set off a phone and what will only send an email, what it still can't see, and anything I need to decide or somebody needs to do before or soon after we turn it on. I'm a cattle person, so keep it in English.
> 4. **A one-page PDF for the person on duty.** Something they can tape up by the phone: what each alarm means, what to do first, and who to call.
>
> Everything I could round up is in the folder: our agreement, the trouble log, Tammy's calendar, Bryan's list of sites and servers, what's on mon1 now, and the history he pulled. He also took down what all the machines were reporting yesterday evening, and the front page of every site.
>
> Bryan is in Pierre with his folks until Friday and I'm at the sale barn meetings in Sioux Falls, so just use your judgment. I trust it.
>
> Anna at Boyer Bend asked after you. She's bringing kolaches for the first calf special.
>
> With thanks,  
> Janet

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-05\_boyer\_bend.eml](inputs/2026-08-05_boyer_bend.eml) · email, 1 KB
- [2026-09-28\_phone\_rules.eml](inputs/2026-09-28_phone_rules.eml) · email, 1 KB
- [barn\_service\_agreement\_2026.pdf](inputs/barn_service_agreement_2026.pdf) · PDF, 6 KB
- [metrics\_snapshot\_2026-10-12.txt](inputs/metrics_snapshot_2026-10-12.txt) · text, 20 KB
- [mon1\_current\_config.txt](inputs/mon1_current_config.txt) · text, 6 KB
- [probe\_failures\_2026-07-13\_to\_2026-10-11.csv](inputs/probe_failures_2026-07-13_to_2026-10-11.csv) · CSV table, 253 KB
- [ringman\_sales\_log.csv](inputs/ringman_sales_log.csv) · CSV table, 15 KB
- [sale\_calendar\_fall\_2026.xlsx](inputs/sale_calendar_fall_2026.xlsx) · Excel workbook, 10 KB
- [site\_front\_pages\_2026-10-12.txt](inputs/site_front_pages_2026-10-12.txt) · text, 25 KB
- [sites\_and\_servers.xlsx](inputs/sites_and_servers.xlsx) · Excel workbook, 13 KB
- [stream1\_history.xlsx](inputs/stream1_history.xlsx) · Excel workbook, 15 KB
- [trouble\_log\_2026.docx](inputs/trouble_log_2026.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1 New setup for mon1/etc/alertmanager/alertmanager.yml](output/1%20New%20setup%20for%20mon1/etc/alertmanager/alertmanager.yml) · YAML, 4 KB
- [1 New setup for mon1/etc/alertmanager/templates/srss.tmpl](output/1%20New%20setup%20for%20mon1/etc/alertmanager/templates/srss.tmpl) · TMPL file, 6 KB
- [1 New setup for mon1/etc/cron.d/srss-calendar](output/1%20New%20setup%20for%20mon1/etc/cron.d/srss-calendar) · file, 1 KB
- [1 New setup for mon1/etc/prometheus/blackbox.yml](output/1%20New%20setup%20for%20mon1/etc/prometheus/blackbox.yml) · YAML, 3 KB
- [1 New setup for mon1/etc/prometheus/calendar/sales.csv](output/1%20New%20setup%20for%20mon1/etc/prometheus/calendar/sales.csv) · CSV table, 7 KB
- [1 New setup for mon1/etc/prometheus/prometheus.yml](output/1%20New%20setup%20for%20mon1/etc/prometheus/prometheus.yml) · YAML, 6 KB
- [1 New setup for mon1/etc/prometheus/rules.yml](output/1%20New%20setup%20for%20mon1/etc/prometheus/rules.yml) · YAML, 16 KB
- [1 New setup for mon1/etc/prometheus/tests/rules\_test.yml](output/1%20New%20setup%20for%20mon1/etc/prometheus/tests/rules_test.yml) · YAML, 10 KB
- [1 New setup for mon1/INSTALL.txt](output/1%20New%20setup%20for%20mon1/INSTALL.txt) · text, 9 KB
- [1 New setup for mon1/usr/local/bin/check\_mon1.py](output/1%20New%20setup%20for%20mon1/usr/local/bin/check_mon1.py) · Python code, 5 KB
- [1 New setup for mon1/usr/local/bin/make\_sale\_calendar.py](output/1%20New%20setup%20for%20mon1/usr/local/bin/make_sale_calendar.py) · Python code, 6 KB
- [1 New setup for mon1/var/lib/node\_exporter/textfile/srss\_calendar.prom](output/1%20New%20setup%20for%20mon1/var/lib/node_exporter/textfile/srss_calendar.prom) · PROM file, 29 KB
- [1 New setup for mon1/var/lib/node\_exporter/textfile/srss\_calendar\_status.prom](output/1%20New%20setup%20for%20mon1/var/lib/node_exporter/textfile/srss_calendar_status.prom) · PROM file, 1 KB
- [2 Look back July 13 to October 11.xlsx](output/2%20Look%20back%20July%2013%20to%20October%2011.xlsx) · Excel workbook, 36 KB
- [3 Letter to Janet.docx](output/3%20Letter%20to%20Janet.docx) · Word document, 39 KB
- [4 When the phone goes off.pdf](output/4%20When%20the%20phone%20goes%20off.pdf) · PDF, 36 KB

4 When the phone goes off.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="4 When the phone goes off.pdf, page 1" width="300"></a>

3 Letter to Janet.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="3 Letter to Janet.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Janet, the new alarm setup, the look back, the letter and the duty card are ready for Monday. I had no way to run mon1's own file checks here, so I tested the rules with a stand-in program. Bryan runs the real checks before he switches anything; they are step 3 of his instructions.
>
> **How it did against July 13 to October 11**
> - **Told:** We would have been told about 14 of the 15 things in Evelyn's log. Thirteen would have rung a phone, and every one that has a time limit in the agreement came in under it. West Fork's late market report would have come by email. The rattling fan would still be missed.
> - **Other rings:** The phone would have gone off seven other times in the thirteen weeks. Three were our own nightly backup shutting off bidding during a timed sale. One was a noon break Big Sioux didn't mark.
>
> **These need somebody now; the rest are in the letter**
> 1. **The recordings disk fills between about October 24 and 28.** When it does, the picture stops at every barn. I recommend buying about 700 GB more, and I need your decision in time to have it in by Friday the 23rd.
> 2. **Evelyn should order our own certificate now.** Bidding and video for every barn depend on it, and it runs out November 14. Last time it took nine days.
> 3. **Danish Hills' October 9 market report** was due Monday noon and still wasn't up Monday evening.
>
> **What I chose**
> - **Short bidding outages:** The phone rings after a little over two minutes. That is as long as I can wait and still keep the three minutes in the agreement. A few will be over before you look.
> - **Everybody's phone:** That alarm can't tell a lost line from a dead mon1. Once in a while it may wake all of you for mon1 alone.
>
> **For Monday:** Bryan should start at 6:00 and be done by 7:45, because the agreement has us watching Buffalo Ridge from 8:00. Evelyn needs to move the duty phone to Tunde by 7:45 too. The card has a blank for the Loess Bluffs support number, which wasn't in the folder; please have Bryan write it in before anyone tapes one up.
>
> Files are in output/:
> - 1 New setup for mon1 (Bryan starts with INSTALL.txt)
> - 2 Look back July 13 to October 11.xlsx
> - 3 Letter to Janet.docx
> - 4 When the phone goes off.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **70 minutes**. The setup is sound and its own tests pass. But one promised alarm misses a kind of video failure, Bryan's instructions would stop him at the first check, and the disk deadline is a day late.
  - Make the picture alarm also ring when viewers cannot reach the video though it is still being recorded, then retest it against the summer's history. (40 minutes)
  - Give the two pairs of same-named alarms distinct labels, so Bryan's first check stops printing FAILED where he is told not to go on. (10 minutes)
  - Correct the recordings disk warning to October 23, with space in before that day's sales, in the letter, Bryan's steps and the covering message. (10 minutes)
  - Correct Bryan's steps: certificate alarms take over 30 minutes to show, the calendar script needs administrator rights, and he must wait between two phone tests. (10 minutes)
- **70 minutes** (counts). The setup is thorough and its alarm tests pass. But viewers could lose the picture at every barn without a phone ringing, which the agreement forbids, and Bryan's own instructions would stop him at the first check.
  - Make the picture alarm also ring when the public video address stops answering during an open sale, then test it and replay it against the summer's history. (40 minutes)
  - Give the two pairs of identically named alarms distinct labels, so Bryan's first file check stops printing FAILED and halting the switch-on. (10 minutes)
  - Correct Bryan's steps: certificate alarms appear after 30 minutes, not six; run the calendar script with sudo; wait five minutes after the everybody drill. (10 minutes)
  - Move the recordings disk deadline to before October 23's sales, and correct the fill dates and peak size in the letter, setup notes and cover message. (10 minutes)
- **72 minutes**. The setup is sound and its own tests pass on the real software. But one promised video alarm has a hole, and Bryan's instructions would stop him at the first check with nobody told why.
  - Add and test an alarm for when viewers cannot reach the video though the server is still recording it, and mention it in the letter, workbook and card. (40 minutes)
  - Give the two pairs of same-named alarms distinct labels, so Bryan's first check stops printing FAILED, and add the missing "sudo" to the calendar step. (12 minutes)
  - Move the disk-full date to as early as October 23 in the letter, setup notes and workbook, and ask for the space before that day's sales. (12 minutes)
  - Correct Bryan's Monday steps: certificate alarms take over 30 minutes to appear, and he must wait five minutes after the "everybody" test before testing bidding. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The picture alarm only checks that stream1 is still writing video. If the public video address fails, viewers see nothing and no phone rings. The agreement promises an alert within five minutes "whatever the cause", and the letter does not list this gap. *(does not work)*
2. Bryan is told not to go on unless every check passes, but the first check prints FAILED on the delivered rules file because two pairs of alarms share a name and label. The files do load. He needed a warning, or distinct labels. *(does not work)*
3. Bryan is told to look six minutes after the restart and expect four certificate alarms. Those alarms wait 30 minutes before showing, so he will see none and may think the setup is broken or the certificates are fixed. *(fact or figure)*
4. The letter says the recordings disk fills between October 24 and 28, needing up to 1,850 GB. At the workbook's own latest overrun of 24%, it fills on October 23 and needs about 1,894 GB. Space must be in before that day's sales. *(fact or figure)*

Slips that would do no harm:

1. The setup notes and workbook say a website still down at 7:00 am rings the phone then. If it first rang after 7:00 pm, the 12-hour repeat limit delays the next ring, so a 9:00 pm alarm repeats at 9:00 am. *(does not work)*
2. The calendar script is listed without "sudo", though it writes to a system folder. Run by an ordinary user it crashes with "Permission denied" instead of listing 108 sales. It needs sudo, or the --check option. *(does not work)*
3. In the Monday drill, the "everybody" test alarm silences bidding alarms for five minutes. If Bryan goes straight on to the bidding test, the phone may not ring "inside three minutes" as promised. The steps should tell him to wait. *(does not work)*

The verdict: A strong, nearly complete alarm setup with an accurate look back, a clear letter and a usable duty card. It misses one kind of video failure, gives a slightly late disk-full date, and has install steps that will stop or confuse Bryan.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It fits the alarms to the agreement and phone rules, and finds urgent trouble nobody asked about: the filling disk, expiring certificates and the nightly backup. | It turns the barn agreement and Janet's phone rules into working alarms, replays them against every logged incident, and spots the recordings disk filling. | It turns the agreement and phone rules into working alarms, replays the whole summer, and spots urgent disk, certificate and backup trouble nobody asked about. |
| What holds it back | Bryan's checks will show a false failure and missing certificate alarms, and a failure of the public video address would ring nobody. | The picture alarm misses a failed public video address, and Bryan's "do not go on" check prints FAILED on files that actually load. | Bryan's first check prints FAILED and some alarms he is told to expect will not show in time, so he may stop on Monday morning. |
| Why this grade | All four pieces are complete and usable, with sound alarm choices and an honest look back. Bryan may stumble on two checks and one video gap remains, but most professionals would miss more than this does. | All four pieces are complete, plain and usable, with foresight on the disk, certificates and backup that most would miss. One unlisted video blind spot and some confusing setup checks need fixing, but do not sink it. | All four pieces are complete, plain and usable, and they catch dangers most people would miss. The misleading install checks and the gap in video checking are real, but they can be fixed quickly without redoing the work. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the real promtool 2.53.2, amtool 0.27.0 and blackbox\_exporter 0.25.0 on the submitted files. All configs are valid, rules\_test.yml passes, and the route test prints duty\_phone,email. But 'promtool check config' prints FAILED on rules.yml (exit code 0).
- Ran real Prometheus and Alertmanager on the submitted config against a mock of the October 12 snapshot. All 44 targets came up, with no rule evaluation errors. At six minutes the only alarm expected from the snapshot that was firing was MarketReportLate; CertExpiring and CertNotLoaded were still pending.
- Side effect of that live run: it used the submitted config, so Alertmanager logged 11 heartbeats to the hc-ping.com address and 9 Pushover attempts with a dummy key, which were refused. I shut it down.
- Rebuilt the sale calendar from Tammy's workbook. Every sale, start time, time zone and length matches sales.csv. The script lists 108 sales and reproduces the supplied .prom file exactly.
- Replayed the bidding rule over the failed-check history and sale log with my own code. I got the same log-entry alarms and the same six extra bidding rings, at matching times.
- Checked the video gaps over two minutes. The only unmarked stops long enough to ring are August 7, August 12, September 2, September 17 and Big Sioux on July 29, as the workbook says.
- Disk forecast: 2,009 GB over 650 sale hours is 3.09 GB per hour, and the sheet's formulas give October 24 as the first full day.
- Certificate dates, the nine timed-sale nights and the October 9 Danish Hills report all agree with the inputs.
- Website page tests: each barn's pattern matches only that barn's captured front page.
- Rendered the phone and email templates with sample alerts. Barn names and office numbers are correct.
- Looked at the letter, card and workbook page images. They are readable, the letter is two pages and the card is one, and phone numbers match the inputs.
- Ran make\_sale\_calendar.py as an ordinary user, as INSTALL.txt writes it. It stops with PermissionError.
- Scaled-down Alertmanager test of the website route: an alarm already sent before the quiet hours did not ring when the daytime window reopened, only when repeat\_interval ran out.

Inspector 2:

- Ran real promtool 2.53.2 on the config: `check config` exits 0 but prints FAILED, 2 duplicate rules; with --lint=none it passes
- Ran `promtool test rules` on the supplied tests: SUCCESS
- Ran real amtool 0.27.0 and blackbox\_exporter 0.25.0 config checks: both pass; routing for every tier is as described
- Ran Alertmanager 0.27.0 against a mock Pushover and Healthchecks: heartbeat goes every 30 s, the phone messages I triggered render properly, overnight muting not exercised
- Replayed bidding failures against the sales log with my own code: same log alarms, same 3 short outages and same 3 August backup rings as the workbook
- Replayed the video gaps against sale and Break times: same alarms, including Big Sioux on July 29
- Checked late market reports: only West Fork Sep 3 and Danish Hills Oct 9, as stated
- Rebuilt the fall calendar from Tammy's workbook: every ring sale matches; the only extra is the deliberate Danish Hills Oct 9 line; 108 sales listed
- Recalculated the disk rate (2,009 GB over 650 sale hours = 3.09 GB/h) and the 15% September and 24% October overruns: match
- Set the Disk forecast sheet's overrun cell to 24% and recalculated: first full day becomes October 23, peak 1,894 GB
- Tested the rules with a ring sale open, segments still being written, and the public video address failing for 90 minutes: no picture or phone alarm
- Tested the certificate alarms at 6 minutes: still pending; firing at 31 minutes
- Checked certificate expiry times, sale office numbers, staff numbers and duty dates: all match the inputs
- Looked at the letter, card and workbook page images: letter is two pages, card is one page, nothing overlapping on the pages I viewed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All times Central unless marked. Figures come from replaying the supplied files in code.
   - The work **agrees**
2. PROMISES (agreement): bidding alert within 3 min during Sale Time, barn called within 10 (5.1); video within 5 min from opening to close except marked breaks, whatever the cause (5.2, 5.7); website within 1 hour, 7 am-9 pm, including wrong pages (5.3); each barn separately (5.4); market report by noon next business day (5.5); 10% credit per miss (5.6); recordings 45 days (6.1). PHONE RULES (Sep 28 email): quiet 9:30 pm-6 am unless a sale is on; duty person only, everyone if all is down; one message per trouble, but both barns if two are affected.
   - The work **agrees**
3. ONE GOOD DESIGN. Global scrape and evaluation 15s. sale\_on{barn} = calendar window (start minus 60 min, made by a small script from Tammy's workbook into the textfile folder) OR last\_over\_time(ringman\_sale\_open[2h]) == 1. Bidding alert: avg\_over\_time(probe\_success{job="bidding"}[5m]) &lt;= 0.55 (9 of 20 checks failed) and on(barn) sale\_on. This fires 2:00 after a hard failure starts and also catches flapping. Equally good: a 'for: 2m' rule plus a separate flapping rule. Route: group\_by [alertname, barn], group\_wait 5-10s, Pushover 'duty', priority 2. Worst case about 15 (check) + 10 (timeout) + 15 (evaluation) + 120 + 10 (group\_wait) = 170 s. Alertmanager time intervals per barn instead of a calendar metric are fine if the zones are named and the late-running and crash cases are still covered. Video: time() - hls\_last\_segment\_timestamp\_seconds > 60, sale open, not on break, for: 2m or 3m. Websites: for about 10-15m, 7 am-9 pm America/Chicago, grouped into one message. Served certificates: warn by email at about 21-30 days (Let's Encrypt renews at 30 days left, so a served certificate well under 30 means something is stuck), longer for the hand-ordered one. Market report: posted time older than last closed sale and more than about a day (or 72 h to cover Friday sales) since close, by email; a fixed 'older than 8 days' rule wrongly flags West Fork and Three Rivers. Heartbeat: always-firing alert to the spare Healthchecks.io check every 1-2 minutes, with 2-4 minutes allowed in total.
   - The work **agrees**
4. LOOK-BACK, TROUBLE LOG (design above; add up to about 30 s for delivery):<br>26-31 Jul 23 Ringman died 12:42:15: duty phone about 12:44-12:45 for both Hat Creek and West Fork.<br>26-33 Aug 4 Boyer Bend in and out from 1:05:30: about 1:09 (anything from 1:07 to 1:11 is fine). A plain 'for: 1m' or longer misses it.<br>26-34 Aug 7 Cross K video stopped 12:34:40: about 12:38-12:39. The barn's own internet, but the call is still owed.<br>26-36 Aug 12 uplink down 1:10-2:02: only the outside heartbeat, about 1:13-1:15, to everyone. The failure file shows nothing but one unrelated 30-second blip at Big Sioux. Video gaps that day were real, but mon1 could not have sent the alarm out.<br>26-37 Aug 20 wrong page from 2:20 pm: about 2:30-2:35 with a per-barn page check. Not in the failure file, so shown by reasoning.<br>26-38 Aug 26 encoder fan: not an outage, no alarm expected.<br>26-40 Aug 31 Ringman off since Sunday 10:41 pm: phone at about 9:00-9:03 am, the start of Buffalo Ridge's 60 minutes (clerk found it at 9:45). Earlier is fine if justified.<br>26-41 Sep 2 Big Sioux video frozen 1:21:10: about 1:24-1:26.<br>26-42 Sep 4 websites down 11:05:45-12:20: one message about 11:16-11:21.<br>26-44 Sep 14 Buffalo Ridge 7:48 pm: about 7:50-7:51.<br>26-45 Sep 3-15 West Fork report: email about Sep 4-7 rather than Sep 15.<br>26-46 Sep 17 disk full 3:40 pm: warning email days to weeks before (free space first went under 100 GB on Aug 6, under 75 GB on Aug 20, under 60 GB on Sep 3); video alarm about 3:43-3:45.<br>26-47 Sep 22 Boyer Bend 1:02:15 and Grand River 1:04:30: about 1:04:30 and 1:06:45, two separate alarms.<br>26-48 Sep 26-28 2:10 am dump: goes off at about 2:12 on all three nights under a plain 2m rule; quiet if a 5-6 min allowance is used or the dump is fixed.<br>26-49 Oct 3 Three Rivers served certificate expired 7:12 am: warned about Sep 12 (21-day rule), and phone about 7:22-7:30 am.
   - The work **agrees**
5. OTHER PHONE ALARMS IN THE 13 WEEKS at a 2m wait: Aug 4 4:30 pm Boyer Bend, Aug 17 10:52 am Buffalo Ridge, Oct 7 3:08 pm Big Sioux (bidding failures of 2 to 2.25 min that cleared themselves); Jul 29 about noon Big Sioux (lunch break the clerk did not mark); and, if the dump is not handled, also Aug 22, 23 and 24 at 2:12 am. So about 4 nuisance alarms against about 14 true ones. Effect of the wait on extra live-sale bidding alarms: 30s 38, 1m 17, 90s 7, 2m 3, 2m30s 0. Timed-sale nights caught: 1m or 90s 9, 2m 6, 2m30s 3. The Sep 20, 3:06-3:48 am outage of all websites rings nobody, as Janet wants. With a 10m wait there are no false website alarms. Danish Hills was never monitored, so it has no history to replay; a good look-back says so. The failure file has 2,120 rows, so the old rule tripped about that many times.
   - The work **agrees**
6. DISK: 2,009 GB recorded over 650 live sale hours = 3.09 GB/hour. Free Oct 12, 6:05 pm: 227.7 GB. Adding each booked sale at 3.1 GB/hour and taking off what was recorded 45 days before, the disk fills Tue Oct 27 at booked lengths, Mon Oct 26 if sales run 12% over, Fri Oct 23 if 20% over. It stays short through November. Biggest single days write about 56-70 GB, so a first warning around 100-200 GB free is reasonable.
   - The work **differs, and the work is wrong**: Says October 24 to 28; its own latest 24% overrun gives October 23.
7. CERTIFICATES SERVED on Oct 12: Elkhorn Fork Nov 5, Cross K Nov 8, \*.soldierriversales.com Nov 14; all others Nov 19 or later.
   - The work **agrees**
8. ALSO DUE ON DAY ONE: Danish Hills' Oct 9 report was not posted by noon Oct 12 (newest is from Sep 26), so that alert fires at once unless it is posted. Credit a worker who lists which alarms will be on when the system is started.
   - The work **agrees**
9. ACCEPTABLE VARIATIONS: any wait from about 1m to 2m if the arithmetic holds and the extra alarms are honestly counted; the text service as a second path beside Pushover; website alarms at ordinary Pushover priority; calendar data supplied by script, hand-written file or Alertmanager intervals.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- What counts as 'a sale is on'. Ringman's sale-open metric disappears when Ringman crashes (metrics snapshot + trouble log Jul 23). The calendar ends too early when sales run over (Sep 14), and neither the metric nor a same-day opening covers the hour before a sale promised in agreement 1.3 (Aug 31). A professional joins the calendar (start minus 60 min) with a remembered value of the metric.
- The 3-minute promise against 'I want it to be real'. The delay is the sum of several settings in three files, and the old 5-minute group\_interval delays a second barn. The history shows outages of 2 to 2.25 minutes that clear by themselves. A wait of 2m keeps the promise and costs 3 extra alarms in 13 weeks; 2m30s would cost none but breaks the promise. Anna Foster's email supports accepting a few false calls. A wait alone also never catches the in-and-out failure of Aug 4.
- The phone path. AT&T closed its email-to-text gateway in June 2025, which explains Amber and Juan getting nothing. The tempting replacement, Bryan's tested Ringman text service, runs on web2 and dies with the bidding. Pushover, already on the phones, is the right path. mon1 shares the rack and uplink and reaches the sites on inside addresses, so an outside heartbeat (Healthchecks.io spare check) is needed.
- Healthy-looking failures. A wrong barn's page returns 200, and every page lists every barn's name and web address, so a simple name check passes the wrong page. Frozen video still has a 200 playlist, and breaks must be excluded without going off as each break ends.
- The nightly dump. The 07:10 UTC job locks the database; a timed online sale counts as a Sale all night (agreement 1.2) while Janet wants quiet nights. It is a real lockout that is getting longer. The job keeps UTC, so in local time it moves from 2:10 to 1:10 am on Nov 1, just before the next timed sale on Nov 6. Fix or move the dump; use only a narrow UTC allowance meanwhile.
- Trouble already in the data. Comparing served and on-disk certificates shows two sites heading for a repeat of Oct 3. The hand-ordered bidding and video certificate ends Nov 14. Disk history, sale hours and the booked specials together show the recordings disk filling about Oct 27, and the 45-day promise rules out deleting more.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Bidding alerts stay live through an app crash, a sale running late, and the hour before a sale. | The condition that decides 'a sale is on' covers all three past failures: (a) Jul 23, when Ringman died and its own ringman\_sale\_open metric vanished with it, so the rule must remember the last value (e.g. last\_over\_time(ringman\_sale\_open[2h]) == 1) or use another source; (b) Sep 14, 7:48 pm, when the calendar said done by 4 pm, so the live metric is needed as well as the calendar; (c) Aug 31, when no sale had been opened, so the calendar's start minus 60 minutes is needed. Usual answer: calendar window OR remembered sale-open metric. Any mechanism that really covers all three earns full points. |
| c2 | 10 | In-sale bidding alerts reach the phone within 3 minutes, including a second barn failing minutes after the first. | Adding up the settings (check interval + probe timeout + rule evaluation interval + 'for' or window time + group\_wait) gives 180 seconds or less. With 15s checks that means evaluation cut from 1m to about 15-30s, group\_wait about 0-15s, and a wait of roughly 1m to 2m. A 2m30s wait, or 2m with the old 1m evaluation and 30s group\_wait, breaks it. AND bidding alerts are grouped by barn (or group\_interval is cut to well under a minute), because the old 5m group\_interval would hold Grand River's Sep 22 alert, two minutes behind Boyer Bend's, past the promise. |
| c3 | 8 | A rule catches bidding that drops in and out, as on Aug 4, not only continuous outages. | There is a rule that counts failures over a window (e.g. avg\_over\_time(probe\_success[5m]) &lt;= 0.55, or N failures in M minutes) gated to sale time, and the look-back shows Aug 4 Boyer Bend caught within about 2 to 6 minutes of 1:05 pm. No failure that day lasted more than 4 checks (1 minute), so any plain 'for: 1m' or longer never fires. |
| c4 | 9 | The nightly database dump during timed online sales is recognised, handled narrowly, and put to Janet as a choice. | Ties the 2:10 am alarms of Sep 26-28 to the 07:10 UTC mysqldump --lock-all-tables job, notes that bidders really are locked out (about 1.5 min in July, 3.5 min by October and growing), and that a timed sale counts as a Sale all night under agreement 1.2. Does not simply mute. Recommends changing the dump (--single-transaction, since the tables are InnoDB) or moving it off timed-sale nights before Nov 6, with at most a narrow longer allowance (about 5-6 min) meanwhile. Any such window is set in UTC (about 07:05-07:20), because the job moves to 1:10 am local after Nov 1. Janet is told what was given up. |
| c5 | 8 | Phone alerts travel by a path that works and does not depend on the servers being watched. | Phone alerts go through Pushover direct from Alertmanager (pushover\_configs using the key files), at a priority that repeats until acknowledged (priority 2 with retry and expire) or an equivalent loud setting for sale alerts. The carrier email-to-text addresses are dropped, with the reason that AT&T shut its txt.att.net gateway in June 2025, so Amber and Juan could never get texts. The Ringman text service is not the main path because it runs on web2, the same machine as the bidding being watched. |
| c6 | 7 | Something outside the building notices when mon1 or the colo uplink goes dark. | An always-firing alert (or equivalent timed ping) goes from mon1 to the spare Healthchecks.io address, repeating every minute or two, with group\_interval and repeat\_interval set short on that route and the check's period and grace stated (a few minutes in total). It notifies 'everyone' at any hour, as Janet's rule 3 allows. Explains that Aug 12 looked green because mon1 reaches the sites over inside addresses. |
| c7 | 7 | Website checks tell each barn's own page from another barn's page served with a 200 status. | Each of the 12 sites has its own check text tied to something unique: the &lt;title>, the body class barn-&lt;code>, or the &lt;link rel="canonical"> line. It matches the raw HTML, including &amp; (Cross K, Soldier Valley, Three Rivers), &#8211; in Big Sioux's title and 'Commission Co.' in Hat Creek's title. A bare barn name or web address is not enough: the 'Other barns on Ringman' links put every barn's name and address on every page, so Three Rivers showing Aspinwall's page would still pass. |
| c8 | 7 | Frozen video is caught inside 5 minutes, without alarms for marked breaks or before a sale opens. | Uses hls\_last\_segment\_timestamp\_seconds (age of the newest segment), not the playlist's 200 status. Total time to the phone is 5 minutes or less and the hold is long enough to ride out reconnects (up to 170 s, one of 206 s). Applies only once the sale is opened and not on break (ringman\_sale\_on\_break), with a delay that restarts after a break ends, such as age > 60s with 'for: 2m' or '3m'. A plain age > 180s with no 'for' goes off as soon as most breaks end, about 17 extra alarms in the 13 weeks. |
| c9 | 5 | Sale windows follow the calendar exactly, including Mountain time, specials and the Nov 1 clock change. | Spot-check in UTC (sale start; window opens 60 min earlier): Hat Creek Thu Oct 22 14:30; Grand River evening sale Thu Oct 29 = 00:00 on Oct 30; Grand River Sun Nov 1 = 20:00; Buffalo Ridge Mon Nov 2 = 15:00; Hat Creek Thu Nov 5 = 15:30. No Hat Creek sale Nov 26; West Fork on Wed Nov 25, not Nov 26. Timed sales Nov 6-9, Nov 20-23 and Dec 4-7 run round the clock. Named time zones (America/Chicago, America/Denver) or correctly converted times are both fine. |
| c10 | 7 | Letter warns the recordings disk fills in late October and the 45-day promise blocks deleting more. | States that stream1's recordings volume (228 GB free of 1,314 on Oct 12) will fill at about Oct 27 (accept Oct 23 to 29), worked from about 3.1 GB per sale hour, the booked special sales and what the 45-day purge frees. Notes video stops when it fills, and that keeping fewer than 45 days would break agreement 6.1, so more space or moving files is needed. The disk rule is in GB free or days left, not a percent that is always on (disk already about 83% used). |
| c11 | 6 | Certificate checks read what visitors are served, and the three live certificate problems are reported. | Uses probe\_ssl\_earliest\_cert\_expiry, not the file on disk. Reports that Elkhorn Fork (served cert ends Nov 5; disk says Jan 4) and Cross K (served Nov 8; disk Jan 7) are renewed on disk but not loaded, the same as Three Rivers on Oct 3, so nginx on web1 needs a reload and a reload step after renewal. Reports that the hand-ordered \*.soldierriversales.com certificate, covering all bidding and video, ends Sat Nov 14 in mid calf run and needs ordering now (about 9 days last time). |
| c12 | 6 | The look-back's alert times and extra-alarm count are true to the history and to the worker's own rules. | All outage entries in the trouble log (14; the encoder fan on Aug 26 is not one) have a verdict, who is told and a time. Extra in-sale bidding alarms match the wait chosen: about 38 at 30s, 17 at 1m, 7 at 90s, 3 at 2m, 0 at 2m30s, plus timed-sale nights (9 at 1m or 90s, 6 at 2m) unless handled. Windowed rules may differ by a few. Also counts the Jul 29 Big Sioux lunch with no break marked. Says plainly that Aug 12, Aug 20 and the served-certificate warning cannot be replayed from the failure file. |
| c13 | 5 | The files would load and run as delivered, cover everything, and use only metrics that exist. | The YAML parses; every receiver, time interval, module and rule file named is defined. Ringman :9464, hls\_exporter :9610 and mon1 itself are now scraped. All 12 barns are covered, including Danish Hills, which the old setup left out. Every metric used is in the Oct 12 snapshot, is a standard one such as up, or is created by a supplied script. There is also an alert when a data source itself disappears (up == 0 or absent). No keys are pasted in; the secret files are used. |
| c14 | 4 | Janet and the duty person could act from the letter and the card without help. | Letter is two pages or less, in plain English for a cattle person, opens with what she must decide or have done, with names and dates, and is frank about limits. Card fits one readable page: each phone alarm in words matching the alert text, a first step, the sale office numbers for all 12 barns and the 10-minute call to the barn. |

Fatal mistakes:

- Phone alerts depend only on the carrier email-to-text addresses or only on the Ringman text service on web2, so the duty person would not be told when it matters.
- No usable configuration files are delivered (only a description), or they are so broken that Prometheus or Alertmanager could not start without being rewritten.
- In-sale bidding outages would not set off a phone at all for some or all barns, for example because they are muted, sent only to email, or limited to office hours.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
