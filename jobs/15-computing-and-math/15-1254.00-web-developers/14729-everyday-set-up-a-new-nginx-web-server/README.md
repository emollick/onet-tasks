# Set up a new nginx web server

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14729

> **O\*NET task:** Install and configure hypertext transfer protocol (HTTP) servers and associated operating systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the configuration files, setup script and install sheet that turn a bare Ubuntu server into the company's new web server, replacing an old Apache one. |
|:---|:---|
| Employer (invented) | Hoyt & Lathrop Supply Company, plumbing and heating wholesaler, Buffalo, NY |
| To hand over | Zip with server configuration files, setup script and a two-page install sheet |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **40 minutes**, so 97.4% of a person's time is saved (three judges: nothing, 40 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 28 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Hoyt & Lathrop Supply Company**  
> **Web Services and Infrastructure, Tuesday August 11, 2026**  
> Notes by Peggy Mitchell. Present: Terrence Martinez, Brandon Parker, Emily Lynch, Arjun Romero, Cheryl Torres, Andrea Alvarado
>
> **Where we are**
>
> - web03 is still CentOS 7 and Apache. Our insurer wants it off the network by August 31.
> - Terrence has web11 up as a bare Ubuntu 24.04 install. We agreed on nginx.
> - Four sites move: www, trade, docs and careers. counter is retired.
> - No site code changes. Arjun has careers on PHP 8.3 already.
> - Emily: the two portal servers don't share sessions, so a signed-in contractor has to stay on the same one.
> - Cheryl's redirects.csv replaces the redirects in the old Apache config. Old links should land on the new page in one hop, whichever of our four public names they came in on.
>
> **Action item 3: web11 setup. Andrea, due Tuesday August 18**
>
> Write the complete setup for web11 and send it to Terrence and me as one zip, web11-build.zip, containing:
>
> 1. **etc/** Every configuration file we add or change on web11, in the folders where it will sit on the server. That covers the operating system as well as nginx and PHP.
> 2. **setup.sh** Takes the server from where it is in web11-first-boot.txt to ready for the site files. Terrence runs it as root. It has to be safe to run a second time if something stops it partway.
> 3. **Install sheet** (Word or PDF, two pages at most). Terrence works from this at the console on Thursday the 20th, so put the steps in order, with what he should see after each one. Include what has to happen on Sunday the 23rd at go-live.
>
> Visitors should see the sites behave as they do on web03, except where the build sheet or the web server standard (WS-07) says otherwise.
>
> **Files**
>
> - web11-build-sheet.xlsx, web11-first-boot.txt
> - WS-07-web-server-standard.docx
> - web03-vhosts.conf, careers-htaccess.txt, web03-system.txt
> - redirects.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [WS-07-web-server-standard.docx](inputs/WS-07-web-server-standard.docx) · Word document, 40 KB
- [careers-htaccess.txt](inputs/careers-htaccess.txt) · text, 1 KB
- [redirects.csv](inputs/redirects.csv) · CSV table, 5 KB
- [web03-system.txt](inputs/web03-system.txt) · text, 4 KB
- [web03-vhosts.conf](inputs/web03-vhosts.conf) · CONF file, 8 KB
- [web11-build-sheet.xlsx](inputs/web11-build-sheet.xlsx) · Excel workbook, 13 KB
- [web11-first-boot.txt](inputs/web11-first-boot.txt) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [web11-build.zip](output/web11-build.zip) · ZIP archive, 66 KB

Covering note. The graders had it too.

> I've built `web11-build.zip`, with the `etc/` folder, `setup.sh` and a two-page Word install sheet. I had no nginx, PHP-FPM or VMware guest here, so **Thursday will be the first time this configuration runs on real nginx**.
>
> **What I tested**
> - **Redirects:** I ran all 97 rows of `redirects.csv` through a model of nginx's rules, on all four names over http and https. Each link reaches its new page in one hop. The six removed pages return "gone", after one redirect if they came in on another name.
> - **`setup.sh`:** I ran it on a mock web11 with stand-ins for the packages and system services. I made it fail at every system command, then killed it partway 12 times. Each time, running it again finished the job.
> - **If nginx rejects a file:** the script stops and says so. The sheet has Terrence take a VM snapshot first. If he has a spare Ubuntu 24.04 machine, a trial run before Thursday is worth it.
>
> **To settle before Thursday** (also on the sheet)
> 1. **Arjun and Brandon:** do the careers database and mail server accept connections from 10.20.12.41? Nothing in the files says.
> 2. **Brandon:** can web11 reach the two portal servers and the quote service? The script tests this and reports a failure if not.
> 3. **Emily:** can the push read careers `storage` on web03? Only the apache account can open it now.
>
> **What will look or work differently**
> - VPN staff now reach price books and `/hiring` directly. The closed Lackawanna network no longer does.
> - The `/sds` listing keeps full file names but loses the click-to-sort headings.
> - Contractors stay on one portal server by the server name at the end of their session ID, as on web03.
> - web11 restarts only on Sundays at 3:00 am, and only if an update needs it.
>
> **Worth knowing**
> - `setup.sh after-copy` has to run after Friday's push and again after Sunday's. Without it, careers can't save resumes.
> - The firewall rules and the `/srv` disk line are in `etc/` as short lists that the script applies, not as whole system files. The accounts and their keys are in `setup.sh`.
> - As the build sheet says, everyone with SSH access gets the `adm` group. That lets them, including `deploy`, read the system logs as well as nginx's.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 2 | 1 |
| Without it | 40 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. In trial runs the web settings loaded, and old links, logins and blocked pages worked. The known faults need an unusually slow portal or affect only a file list's dates, so Terrence can build from it as it stands.
- **40 minutes** (counts). The package is complete, careful and ready to run. But a few slow portal pages could log contractors out and empty their carts, which the request specifically warned against. The remaining faults are small enough to live with.
  - Change the contractor portal settings so slow pages never move signed-in contractors to the other server, only an unreachable server does, then test both cases. (40 minutes)
- **1 hour 35 minutes**. The setup script, security, redirects and install sheet are thorough and usable. But a few slow portal pages can log contractors out and lose their carts, which the request specifically said must not happen.
  - Change the contractor portal settings so only an unreachable server moves signed-in contractors to the other one, never slow pages, then test with one slow and one stopped server. (40 minutes)
  - Stop the portal showing the "both servers down" page when a single page is merely slow; keep it for when neither server can be reached. (10 minutes)
  - Make the safety data sheet listing match the old server: local date and time of day, and headings that sort when clicked. (45 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. On the contractor portal, three page timeouts within 30 seconds make web11 treat a working server as dead. Its signed-in contractors move to the other server, losing their login and cart. Only an unreachable server should trigger the switch, as on web03. *(does not work)*
2. A portal page that takes over 60 seconds shows the "both servers down" maintenance page while both are running. That page should appear only when neither server can be reached. *(does not work)*

Slips that would do no harm:

1. The safety data sheet listing drops web03's time of day and click-to-sort headings, and shows dates in UTC, so evening files appear under the next day. It should behave as on web03, and the install sheet does not mention the change. *(does not work)*

The verdict: A thorough, careful server build: the redirects, access rules and security headers tested worked, and the two-page install sheet is clear. One fault needs fixing before go-live: a few slow portal pages can log contractors out and lose their carts.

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
| What it does best | The server configuration loads and works, old links land in one hop, and the script checks inputs, resumes safely and tests its own result. | A re-runnable setup script that checks its inputs and tests the finished server, paired with a clear two-page console sheet covering go-live and rollback. | The setup script checks everything before touching the server, reruns safely, tests its own results, and matches a clear two-page install sheet. |
| What holds it back | Slow portal pages count as server failures, so a few timeouts can log contractors out or show the maintenance page while both servers run. | Three slow portal pages within 30 seconds can make web11 drop a working server, logging contractors out and emptying their carts. | Several slow portal pages close together can make web11 drop a working server, logging contractors out and losing their carts. |
| Why this grade | It covers nearly every requirement, worked when I loaded it, and comes with a clear two-page sheet. The slow-page fault on the portal is real but easily fixed, and most professionals would leave more and bigger gaps. | It covers the whole request, catches traps most people would miss, and tests itself. The slow-page fault on the contractor portal is real but is a few lines to fix, and typical submissions would carry more faults. | All three pieces are complete and usable on the night, with redirects, security rules and go-live steps handled carefully. The portal timeout fault is real but needs a few line changes, and most professionals would leave more faults. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Everything asked for is there. Real nginx accepted the settings, and the old links, blocked pages and file listing I tried worked. The known faults show only when the portal is already badly slow or down.
- **40 minutes** (counts). The setup is thorough, and its web server files load and behave correctly on the real software. But a slow spell on the portal could log out many contractors and lose their carts, which the request specifically wanted avoided.
  - Change the contractor portal settings so a few slow pages no longer switch everyone to the other server, log them out and empty their carts; then test it. (25 minutes)
  - Stop the "portal is down" page appearing when one ordinary portal page is merely slow, keeping it for when both servers are down. (15 minutes)
- **50 minutes**. The package is complete, and its web server settings loaded cleanly in a trial. But a few slow portal pages could log out many contractors and lose their carts, which the notes specifically wanted avoided.
  - Change the contractor portal settings so slow pages no longer count as a dead server, which logs everyone on it out and empties their carts; then test it. (35 minutes)
  - Stop showing the "portal is down" page when one page is merely slow; keep it for when both portal servers are down. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Three portal pages that time out within 30 seconds make web11 treat a working portal server as dead. Everyone on it moves to the other server, is logged out and loses their cart. Only failed connections should trigger that, as on web03. *(does not work)*
2. Any ordinary portal page that takes over 60 seconds shows the "portal is down" maintenance page, although both servers are running. The build sheet keeps that page for when both are down, so contractors are told something untrue. *(does not work)*

Slips that would do no harm:

1. If both portal servers stop responding, the first few visitors to the reports section get a bare "504 Gateway Time-out" page instead of the maintenance page. It corrects itself after about three failures. *(does not work)*

The verdict: A thorough, nearly complete server setup: every old link lands correctly in one hop, and access rules and the install sheet follow the brief. The contractor portal needs a fix, because a few slow pages can log people out or wrongly say it is down.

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
| What it does best | A complete, rerunnable server build with built-in checks, plus a two-page sheet Terrence can follow line by line through go-live and rollback. | The configuration loads on real nginx, old links land correctly in one hop, and the re-runnable setup script tests its own results. | The configuration loads on real nginx, every old link lands correctly in one hop, and the setup script checks its own work and reruns safely. |
| What holds it back | Slow portal pages are treated like a dead server, so contractors could be logged out or wrongly told the portal is down. | Slow portal pages count as server failures, so contractors can be logged out or wrongly told the portal is down. | Slow portal pages are treated like a dead server, so contractors could be logged out or wrongly told the portal is down. |
| Why this grade | The nginx files load on real nginx, and the links and access rules I tried behaved correctly. The script and sheet cover nearly every requirement. The portal timeout faults are real but uncommon and quickly fixed; most professionals would miss more. | Everything requested is there, and the web server configuration ran when I tried it. The install sheet is clear and includes a way back. The slow-page fault is real but needs only a few lines changed. | Nearly everything requested is there and works when loaded on a real server. The install sheet is ordered and usable. The slow-page fault is real but needs unusual slowness and is quickly fixed; most professionals would leave more gaps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the submitted etc/nginx into real nginx 1.24.0 (Ubuntu) with the xslt module and PHP 8.3 FPM: nginx -t passes, php-fpm -t passes and all the sites answer
- All 97 rows of redirects.csv on 4 names over http and https (776 requests): every one gives the right code and target in one hop, and the 410 pages behave as described
- Price books, /hiring and /manager from outside, Buffalo, branch, VPN, just outside the VPN range, retired Lackawanna and admin addresses: all correct, and the path tricks I tried were blocked
- Security headers on 200, 301, 404, 410, 502 and 503 responses, unknown-name handling, TLS versions, log layout and the status page: match WS-07
- Careers rules (blocked folders, job.php, scripts in uploads, front controller, environment values, 10 MB limit): correct
- Tomcat stickiness by cookie and by URL, websocket headers, one Tomcat down and both down: correct
- Three page timeouts on one healthy Tomcat: every other session pinned to that Tomcat was moved to the other one (see mistake)
- Sudoers file, timer calendar and apt settings parsed cleanly, and setup.sh passes a bash syntax check. I read setup.sh through but did not run it on a full systemd machine
- Accounts, keys, addresses, firewall rules, disk options and dates compared with the build sheet: match
- Install sheet converted to PDF: two pages, readable, steps in order, go-live covered

Inspector 2:

- Installed Ubuntu 24.04's nginx 1.24 and PHP 8.3 FPM and loaded the submitted etc/: nginx -t and php-fpm -t both pass and the server starts
- All 97 redirects.csv rows on all four names over http and https (776 requests): every one gave the right code and target in one hop; the six 410 rows return 410 on https www, after one redirect from the other names
- www: /terms style pages, 404 page, .git blocked, .well-known served, cache headers, gzip and the quote proxy all correct
- docs: /sds listing works with long and special-character names, /spec CORS, /cad forced download, price books 401 outside, 200 from VPN and 200 with an apr1 password
- careers: front controller, job.php redirect, /hiring 403 outside and 200 from VPN, blocked folders, no scripts in uploads, 11.5 MB form accepted and 13.5 MB refused with 413
- trade: sticky routing by cookie and by URL session ID, failover to the other Tomcat, 50 MB limit, /manager limited to the admin subnet including the /..;/ trick
- trade with both Tomcats refusing connections: maintenance page with 503, correct
- trade with both Tomcats not answering at all, and with one slow page: wrong page shown (see mistake)
- Unknown name: TLS handshake refused and http closed; status page answers 10.20.5.40 only; TLS 1.1 refused, 1.2 and 1.3 accepted
- The four security headers appear on the 200, 301, 401, 403, 404, 413 and 503 responses viewed; log line matches the WS-07 8.2 layout
- sudoers, sshd settings, apt settings, logrotate files and the Sunday timer all parse and give the required values
- The after-copy permission step, run on a mock site tree: the app can write to storage and uploads only, and nginx can write nowhere
- Install sheet: two pages, steps in order with expected results, go-live, rollback and nightly-job switch covered; names, dates and addresses match the build sheet

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Redirects: 97 rows in redirects.csv (89 are 301, 2 are 302, 6 are 410). /branch.php?id=17 goes to /branches/olean/, id=24 to /branches/syracuse/, no id or an unlisted id such as 13 to /branches/. /blog/feed goes to /news/index.xml ahead of the /blog/\* rule. ids are in the query string, so plain nginx location matching is not enough. One hop from http or https on all four public names, straight to the final https address.
   - The work **agrees**
2. Portal sessions: trade proxies to 10.20.14.31:8080 and 10.20.14.32:8080 with each user held on one server (ip\_hash, a hash on a stable key, or a map on the JSESSIONID route suffix trade1/trade2), because sessions are not replicated. Plain round robin is wrong. /ws/ needs the Upgrade and Connection headers and a 3600 s timeout, /reports/ 300 s, X-Forwarded-Proto https and the original Host are passed on, /manager is limited to 10.20.5.0/24.
   - The work **agrees**
3. Upload limits: trade client\_max\_body\_size 50m (nginx default of 1 MB would break takeoff uploads), careers 12m with PHP upload\_max\_filesize 10M and post\_max\_size 12M (build sheet Sites tab, careers .htaccess).
   - The work **agrees**
4. Restricted areas: docs /price-books/ uses satisfy any with 10.20.0.0/16, 10.44.0.0/16 and 10.60.0.0/22 allowed and a password for everyone else. careers /hiring allows the same three networks only. 192.168.7.0/24 from the old config is dropped and the VPN range added, per the Network tab.
   - The work **agrees**
5. Ubuntu's nginx is 1.24.0, so HTTP/2 is turned on with 'listen 443 ssl http2', not the later 'http2 on' directive. Unknown names are closed on 80 (444) and on 443 (ssl\_reject\_handshake on). TLS 1.2 and 1.3 only with the six WS-07 suites, tickets off.
   - The work **agrees**
6. The four WS-07 headers must be on every HTTPS response, with 'always', and repeated (by include) in each location that sets its own add\_header, such as /assets/, /spec/ and /price-books/, since nginx does not inherit them there. HSTS is max-age=31536000 with no includeSubDomains.
   - The work **agrees**
7. Operating system: ens192 static 10.20.12.41/24, gateway 10.20.12.1, DNS 10.20.5.10 and .11, with cloud-init network config disabled or its file replaced; sdb ext4 label srv mounted at /srv nodev,nosuid,noatime and not reformatted on a second run; chrony on ntp1 and ntp2; America/New\_York; ufw open for 80, 443, 22 from 10.20.5.0/24 and 10.60.0.0/22, and 8081 from 10.20.5.40 only. SSH password login must be off in effect: 50-cloud-init.conf says yes and is read first, so it has to be removed or overridden by an earlier file.
   - The work **differs, and the work is right**: Uses the already running systemd-timesyncd with ntp1 and ntp2, not chrony; no file requires chrony. The rest matches.
8. Schedules: security updates daily with no automatic reboot by unattended-upgrades, and a separate Sunday 3:00 am job that restarts only if a reboot is required. nginx logs rotate daily, compressed, 90 kept. The careers nightly job (2:15 am, as www-data, path /srv/www/careers) is installed switched off and turned on at go-live on Sunday August 23 when web03's copy is turned off.
   - The work **differs, and the work is right**: Nightly job runs as a dedicated careers account, not www-data; this matches its PHP pool. Schedules and switch-off match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
