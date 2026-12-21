# Update the Nagios website and server monitoring

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14762

> **O\*NET task:** Set up or maintain monitoring tools on Web servers or Web sites.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a court reporting firm's outdated Nagios configuration so it watches the current servers and websites and alerts the right people under a new monitoring standard. |
|:---|:---|
| Employer (invented) | Torrey Mesa Court Reporters, Inc., San Diego, CA |
| To hand over | Zip of five complete Nagios configuration files |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **40 minutes**, so 93.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#web-operations** · Monday, April 20, 2026
>
> **Lars Hall** 9:04 AM  
> Good morning, Alan. Our Nagios configuration has not been touched since before Earl's contract ended. It still watches servers we have since retired, it watches nothing on the new ones, and every alert goes to Earl and me. Please bring it up to date with the current inventory and the new monitoring standard, IT-07.
>
> **Lars Hall** 9:06 AM  
> I have attached the five configuration files as they stand today (templates, commands, contacts, hosts_services and nrpe_tmr), the inventory, the standard, and two weeks of response times that I collected from tmr-mon01 for the limits in section 3. NRPE and the plugins are already installed on tmr-web02, tmr-app02 and tmr-stg01, and the firewall allows tmr-mon01 to reach every port listed.
>
> **Tammy Andrews** 9:15 AM  
> Good morning. If I may add one request: please include Mary Guzman alongside me on the alerts for the client portal and the scheduling site. She covers for me when I am in depositions, and on April 7 we learned that the portal was slow from a client.
>
> **Lars Hall** 9:18 AM  
> Agreed. Alan, please treat Mary as a second business owner for those two sites.
>
> **Lars Hall** 9:21 AM  
> Please send me the five complete files in one .zip by Wednesday afternoon, under the same file names, so that nagios.cfg does not need to change. I will run the syntax check and load them on Thursday morning, then copy nrpe_tmr.cfg to the servers. Kindly take the retired entries out altogether rather than commenting them out; the old files are archived. Thank you.
>
> *Attachments: templates.cfg, commands.cfg, contacts.cfg, hosts_services.cfg, nrpe_tmr.cfg, site_server_inventory.xlsx, IT-07_monitoring_standard.docx, probe_times_2026-04-06_to_04-19.csv*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-07\_monitoring\_standard.docx](inputs/IT-07_monitoring_standard.docx) · Word document, 39 KB
- [commands.cfg](inputs/commands.cfg) · CFG file, 2 KB
- [contacts.cfg](inputs/contacts.cfg) · CFG file, 3 KB
- [hosts\_services.cfg](inputs/hosts_services.cfg) · CFG file, 6 KB
- [nrpe\_tmr.cfg](inputs/nrpe_tmr.cfg) · CFG file, 1 KB
- [probe\_times\_2026-04-06\_to\_04-19.csv](inputs/probe_times_2026-04-06_to_04-19.csv) · CSV table, 627 KB
- [site\_server\_inventory.xlsx](inputs/site_server_inventory.xlsx) · Excel workbook, 12 KB
- [templates.cfg](inputs/templates.cfg) · CFG file, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [nagios\_config\_2026-04-20.zip](output/nagios_config_2026-04-20.zip) · ZIP archive, 9 KB

Covering note. The graders had it too.

> Lars, the five updated files are in `nagios_config_2026-04-20.zip`, under their existing names. They cover the 8 live servers, the LedgerLane payment site and 58 checks. Earl and the retired servers, sites and checks are out.
>
> I had no Nagios here, so your syntax check on Thursday will be the first real run. I did compare every server, site, process, port, file system and contact against the inventory and IT-07 with a script, and they all match.
>
> **On Thursday**
> 1. **Please copy `nrpe_tmr.cfg` to the servers and restart NRPE before you load Nagios.** The other way round, the new checks fail and send alerts. The current setup still works with the new file.
> 2. **Please confirm that NRPE is on tmr-db01.** It was rebuilt in March and is not on your list of servers with NRPE installed.
> 3. Certificate checks stay "pending" until their first slot. They run at about 9:00 and 15:00, because notices can only go out in office hours.
>
> **Response limits (seconds)**
>
> | Site | WARNING | CRITICAL |
> |---|---|---|
> | schedule | 1.0 | 2.0 |
> | reporters | 1.0 | 2.0 |
> | www | 1.5 | 3.0 |
> | exhibits | 2.0 | 4.0 |
> | portal | 2.5 | 5.0 |
> | pay | 3.0 | 6.0 |
> | transcripts | 3.5 | 7.0 |
>
> **Tammy:** you and Mary are both on the portal and scheduling alerts. IT-07 sends owners an email only at CRITICAL, in office hours. On April 7 the portal took 7.6 seconds or more from 9:45 to 11:15, so you would both have been told that morning.
>
> **My choices, where IT-07 is silent**
> - **Payment site:** it has no separate up/down check. If Nagios marked the vendor's server down, it would hold back Bernice's alert. The site check covers an outage.
> - **Flap detection:** this is off. It holds back alerts and recoveries when something goes up and down repeatedly.
>
> **Questions for Lars**
> 1. Is it acceptable that a recovery outside a tier's alert hours is not sent? IT-07 says recovery is always reported, but Nagios drops it. For example, a Tier 2 fault reported at 18:45 and fixed at 19:30 sends no recovery notice. I kept the alert hours.
> 2. Should owners hear when a whole server is down? Under IT-07 only the server alert goes out, and owners do not receive those. If tmr-app01 fails completely, Tammy and Mary get nothing from Nagios. I followed the standard, so for now I would have to tell them myself.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 0 |
| Without it | 2 hours | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All five files are complete, pass Nagios's own syntax check, and match the inventory, standard and response limits. The missed late "recovered" notice is how Nagios itself behaves; nobody would hold back loading for it.
- **Nothing** (the middle answer). The files load without errors and match the inventory, alert rules and measured time limits. The missing after-hours "recovered" notice is how the monitoring program normally behaves; the status page still shows the recovery.
- **Nothing**. The files load without errors and match the inventory, contacts, limits and alert rules. The one gap, a missing "recovered" notice when a fault clears after hours, comes from how Nagios works and delays no fault alert.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 30 minutes**. Add a step that catches recoveries outside alert hours and sends them, immediately or when hours reopen, to everyone told of the fault, then test it for every tier.
- **2 hours** (counts). Add a small routine that holds recovery notices falling outside alert hours, sends them when hours reopen to everyone told of the fault, and test it for each tier.
- **2 hours**. Add a step that sends after-hours "recovered" notices, or holds business owners' until office hours, only to people told of the fault; apply it to every tier and test it.

**Confirmed mistakes**

Mistakes that matter:

1. If a fault is reported during alert hours but clears after them, the "recovered" notice is never sent, not even later. The monitoring standard says recovery is always reported to whoever was told. The files do not warn of this. *(does not work)*

The verdict: A complete, accurate rebuild that passes the Nagios syntax check: every live server, site and certificate is watched with the right limits and recipients. Its one real fault is that recovery notices are lost when a problem clears outside alert hours.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every server, site, time limit and alert rule matches the inventory and standard, and the files load in Nagios without configuration errors. | All five files load without errors and turn nearly every rule, limit and recipient in the new standard into working settings. | Five complete files pass the Nagios syntax check and turn nearly every rule, limit and recipient in the standard into working settings. |
| What holds it back | Recovery notices are lost when a fault clears outside alert hours, which the standard forbids, and nothing warns Lars of it. | Faults that clear outside alert hours never produce a recovery notice, which breaks the standard, and nothing in the files warns Lars. | Recovery notices are lost when a fault clears after alert hours, which breaks the standard, and nothing in the files warns Lars. |
| Why this grade | Lars can load these five files as they are. They avoid traps most administrators would miss, such as shared-address certificates and the vendor site that ignores ping. The lost after-hours recovery notice is a real but limited gap. | It passed a syntax check cleanly, its response limits matched my recalculation, and it avoids traps most people would miss. The lost after-hours recovery notice is a real gap, but most professionals would leave it too. | The files load without errors, and the response limits match my own recalculation. Subtle traps such as shared addresses, vendor ping and escalation recipients are handled. The lost after-hours recovery notice is real, but most professionals would miss it too. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The five files load with no errors or warnings in Nagios, and they match the inventory, the standard and the recalculated limits. The delayed early-morning owner notice on three lesser sites is small; the administrator is still alerted on time.
- **Nothing** (the middle answer). The files load without errors in a real Nagios check and match the inventory, standard and measured limits. The late owner email for early-morning faults is small, because the administrator is still alerted from 07:00.
- **Nothing**. The files pass Nagios's own syntax check without errors, match the inventory and standard, and the response limits recalculate correctly. The early-morning owner delay is minor, because the administrator is still alerted at once from 07:00.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Give the three sites separate owner-only alerts that start at 08:00, remove owners from the existing all-day alerts, test an early-morning failure, and update the message.
- **40 minutes** (counts). Give the owners of the three Tier 2 sites their own alert, separate from the administrator's two-hourly repeats, so it goes out at 08:00; then test it and update the message.
- **40 minutes**. Give owners of the three Tier 2 sites their own office-hours alert, separate from the administrator's, so overnight faults reach them at 08:00 and recovery emails only follow a fault email.

### Confirmed mistakes

Mistakes that matter:

1. If a Tier 2 site (www, reporters, pay) fails before 08:00, its business owner hears nothing until about 09:00, not 08:00. If it is fixed before then, the owner gets only a recovery email. The message does not disclose this. *(does not work)*

The verdict: The five files load without errors and correctly cover every live server, site and certificate, with the right limits and recipients. One gap: owners of the three Tier 2 sites can learn of an overnight failure an hour late, or only when it is fixed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All five files load together without object errors and match the inventory and standard, including per-site limits, tiers, escalation and certificate checks. | All five files load without errors and match the inventory and standard, including response limits, certificate rules, escalation and Mary's added alerts. | All five files load without errors and carry the inventory, alert tiers, response limits, owners and escalations through correctly. |
| What holds it back | Owners of Tier 2 sites that fail between 07:00 and 08:00 hear about an hour late, and the message does not say so. | If a Tier 2 site fails before 08:00, its business owner hears only around 09:00, and the message does not say so. | Owners of Tier 2 sites that fail between 07:00 and 08:00 hear about it an hour late, and the message does not say so. |
| Why this grade | The files passed a real Nagios object check, the limits recompute correctly, and subtle traps are handled. The message gives the right rollout order and honest questions. One early-morning owner delay is undisclosed, but the administrator is still alerted. | The configuration passed a real Nagios syntax check, and the response limits matched my recalculation. It avoids traps most people would miss and gives safe loading steps. The late morning notice to some owners is a narrow, fixable gap. | The files passed a real Nagios syntax check and the response limits recalculated correctly. It handles traps many would miss and gives a safe loading order. The late early-morning owner alert is a narrow gap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built Nagios Core 4.4.14 (the version named in commands.cfg) and ran its syntax check on the four object files: 58 services, 9 hosts, 0 warnings, 0 errors.
- Compared servers, addresses, parents, sites, paths, required texts, processes, ports, file systems, contacts and owners with the inventory: all match. Mary is on portal and schedule. Retired entries are gone.
- Recalculated the response limits from the CSV, 200 answers only, without Sunday 02:00-04:00, using three percentile methods: all seven WARNING/CRITICAL pairs are right.
- Checked the April 7 portal claim: every probe from 9:45 to 11:15 took 7.6 s or more, so it is true.
- Compared tiers, intervals, alert hours, repeats, holidays, certificate limits and server limits with IT-07: all match.
- Ran the site, redirect and certificate commands with Nagios Plugins 2.4.6 against a local TLS server with SNI: slow page, 404, missing text, wrong redirect and near expiry all gave the right state.
- Ran the nrpe\_tmr.cfg commands with the Ubuntu 24.04 monitoring-plugins: the options are accepted, load is scaled per core, and an unmounted volume gives CRITICAL.
- Simulated a portal CRITICAL in Nagios with shortened intervals: Alan, Tammy and Mary were told at once, Lars by email and text from the third notice, and all of them on recovery.
- Simulated a whole server down and the firewall down: one host alert each, with nothing sent for the sites and servers behind.
- Simulated a holiday, a staging fault, and a Tier 3 fault starting before 08:00: Tier 2, Tier 3, owner and certificate notices were held on the holiday, staging stayed silent, and the Tier 3 notice went out once after 08:00.
- Simulated a long portal WARNING: five notices went to Alan by email only, none to owners or Lars. The run was stopped before the recovery step, which I checked only in the Nagios source.
- Read the Nagios 4.4.14 scheduling source for the certificate checks: two checks a day inside office hours, and the daily repeat works. I did not run this over several days.
- Checked the message: 8 live servers, 58 checks, tmr-db01 missing from the NRPE list, and recoveries outside alert hours being dropped are all correct and disclosed.

Inspector 2:

- Built Nagios Core 4.4.14 from source and ran -v on the submitted files: 58 services, 9 hosts, 0 warnings, 0 errors.
- Compared servers, addresses, tiers, parents, processes, ports, file systems, site paths, required text, certificate types, owners and contacts with the inventory and IT-07: all match. Retired items and Earl are gone.
- Recalculated the 95th percentiles from the probe CSV (200 answers only, maintenance window excluded): all seven WARNING and CRITICAL limits are right.
- Checked the April 7 portal claim: every probe from 9:45 to 11:15 took 7.6 s or more, as stated.
- Simulated a failed server and a failed firewall: one DOWN alert and one UP alert each, with nothing sent for the services or servers behind them.
- Simulated a long Tier 1 site fault: Lars joins by email and text from the third notice, the normal recipients continue, and recovery reaches all of them. The run was outside office hours, so owner emails were not exercised in it.
- Simulated certificate faults from Thursday to Monday in accelerated time: a notice on the first failure, then once per working day, to Alan and Lars by email. A first attempt at a faster clock speed timed out and was discarded.
- Ran the check\_http options (monitoring-plugins 2.3.5, not the 2.4.6 plugins on tmr-mon01) against a test HTTPS server with wrong text, slow answer, 503, 301, 302 and certificate days: all returned the right state.
- Ran the load, swap, disk and some process commands with the real plugins: check\_load -r and check\_disk -u GB work, and -E reports an unmounted path as CRITICAL, as the comment says.
- Simulated an overnight Tier 2 payment site fault, 06:00 to 08:42: the owner got no CRITICAL email, only a recovery.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Response limits in seconds, WARNING/CRITICAL (2 x p95 of 200-status probes outside Sunday 02:00-04:00, rounded up to next 0.5, floor 1.0; CRITICAL doubles it): www 1.5/3 (p95 0.589); schedule 1/2 (0.366, floor applies); portal 2.5/5 (1.096); transcripts 3.5/7 (1.556); exhibits 2/4 (0.823); reporters 1/2 (0.296, floor applies); pay 3/6 (1.298). cabrillodepo.com has none.
   - The work **agrees**
2. Hosts: 8 live inventory servers (tmr-fw01, web02, app01, app02, db01, file01, stg01, mon01) plus one for the vendor-hosted pay site, addressed by name and checked on TCP 443 or HTTPS rather than ping. tmr-web01, tmr-wiki01, blog, wiki and Earl Ivanova are removed. tmr-fw01 is parent of the six other data center servers, not of tmr-mon01.
   - The work **differs, and the work is right**: Only the pay host differs: no up/down check, so owner alerts are not suppressed. The HTTPS check covers outages; disclosed.
3. 58 service checks in all if each is separate: 8 site checks, 8 certificate checks, 7 load, 7 swap, 11 file systems, 14 processes, 3 ports (5432 on db01; 2222 and 2049 on file01).
   - The work **agrees**
4. Site checks use each inventory path, with SNI, and test both the 200 answer and required text (-e / -s); cabrillodepo.com is tested for 301 with Location https://www.torreymesareporters.com/cabrillo. Transcripts moves from tmr-app01 to tmr-app02.
   - The work **agrees**
5. Certificate days WARNING/CRITICAL: 20/10 for the six Let's Encrypt names (www, schedule, reporters, transcripts, exhibits, cabrillodepo), 45/15 for portal, 14/7 for pay; checked every 720 minutes, one attempt, notices repeated every 1440 minutes in office hours by email to Alan Choi and Lars Hall.
   - The work **differs, and the work is right**: Limits and recipients match. Checks run in two office-hours slots, repeating after 1380 minutes; simulation showed daily notices arriving.
6. Tier settings: site checks every 1/5/15 minutes for Tiers 1/2/3; 3 attempts at 1-minute retry; repeats 30/120/0 minutes. Periods: Tier 1 always except Sunday 02:00-04:00; Tier 2 Mon-Fri 07:00-19:00; Tier 3 Mon-Fri 08:00-17:30, email only. Tiers 2 and 3 skip the IT-07 holidays (remaining 2026: 25 May, 3 July, 7 Sept, 26-27 Nov, 24-25 Dec; then 1 Jan 2027). Staging never notifies.
   - The work **agrees**
7. Recipients: Alan by email for all alerts and by text for CRITICAL/DOWN and recovery only. Host and service escalations for Tier 1 start at notification 3, every 30 minutes, CRITICAL/DOWN, adding Lars by email and text while keeping existing recipients. Owners get CRITICAL and recovery email in office hours: Tammy Andrews and Mary Guzman (portal, schedule), Mary (reporters), Andrea Hussain (transcripts), Melissa Bradley (exhibits), Bernice Hunter (pay), Amanda Sims (www, cabrillodepo).
   - The work **agrees**
8. nrpe\_tmr.cfg defines every command the services call: per-core load (-r, 2.0,1.5,1.0 / 4.0,3.0,2.0), swap 50%/20%, disks 20%/10% except /srv/transcripts and /srv/media on tmr-file01 at 400/200 GB free because both exceed 2 TB, and processes nginx, php-fpm8.3, java (catalina), gunicorn, postgres, sshd, nfsd, nagios, apache2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
