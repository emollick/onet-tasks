# Harden the web server after a failed scan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 21683

> **O\*NET task:** Design and implement Web site security measures, such as firewalls and message encryption.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a small online store's web server, PHP and firewall configuration to fix a failed card security scan, enforce a content policy and limit login attempts. |
|:---|:---|
| Employer (invented) | Cache River Well & Irrigation Supply, Jonesboro, AR |
| To hand over | Zip of four server configuration files and a one-page install note |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 39 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl Romero <cheryl@cacheriverwellsupply.com>  
> **To:** Web desk <web@cacheriverwellsupply.com>  
> **Cc:** Jesse Lopez <jesse@cacheriverwellsupply.com>  
> **Date:** Tuesday, July 21, 2026, 8:52 AM  
> **Subject:** Failed card scan - need new web1 config files by Wednesday
>
> We failed the quarterly card security scan yesterday with 12 items. The report is attached. The rescan is booked for 1 am Friday, and Jesse will load the changes Thursday night after Lauren's QuickBooks sync finishes.
>
> Please rewrite the config files for web1 so that:
>
> 1. All 12 failing items are fixed. Take care of the low and info items too.
> 2. The firewall lets in only what is in the table in Jesse's notes and blocks the rest.
> 3. The content security policy is really on. It has been report-only since July 1. Use the reports to work out what to allow. Checkout, the install videos, the contact map and the analytics all have to keep working.
> 4. Login attempts are limited. Somebody pounded on the login page for almost three hours Thursday night. It doesn't look like they got in. A customer who gets the password wrong three or four times should still be able to sign in, and so should all of us when we start at 7.
> 5. /admin opens only from the shop and over WireGuard.
>
> Send one zip with:
>
> - nginx.conf, cacheriver-shop.conf, shop-pool.conf and nftables.conf, complete and ready to drop in under the same names. If you add a file, say where it goes.
> - A one-page install note for Jesse (.txt or .md): what order to load things, what to check after each step, and how to back out.
>
> Attached are the scan report, the four current files, Jesse's notes on the server, the policy reports for July 1 to 20, and the access log from Thursday 6 pm to Friday 10 am.
>
> I need it by 5 pm Wednesday so Jesse can read it first.
>
> Cheryl

Files that came with it ([all of them as text](inputs-as-text.md)):

- [access-2026-07-16\_17.log](inputs/access-2026-07-16_17.log) · log, 1.8 MB
- [asv-scan-TSS-26Q3-004417.pdf](inputs/asv-scan-TSS-26Q3-004417.pdf) · PDF, 12 KB
- [cacheriver-shop.conf](inputs/cacheriver-shop.conf) · CONF file, 3 KB
- [csp-reports-2026-07-01\_20.csv](inputs/csp-reports-2026-07-01_20.csv) · CSV table, 8 KB
- [nftables.conf](inputs/nftables.conf) · CONF file, 1 KB
- [nginx.conf](inputs/nginx.conf) · CONF file, 1 KB
- [server-notes.md](inputs/server-notes.md) · text, 5 KB
- [shop-pool.conf](inputs/shop-pool.conf) · CONF file, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [web1-config-2026-07-23.zip](output/web1-config-2026-07-23.zip) · ZIP archive, 8 KB

Covering note. The graders had it too.

> Cheryl,
>
> The zip has the four config files, ready to drop in under the same names, and a one-page install note for Jesse (INSTALL.txt). No other files were added.
>
> I tested the files on a copy of web1 with the same nginx version, stand-in pages, and PHP 8.3 instead of 8.2. I couldn't test real Stripe payments. Jesse's note has him place one small real order Thursday night and refund it.
>
> **What you asked for**
> 1. **Scan:** All 12 failing items, plus the low and info items, are covered. I expect the rescan to pass. For the OpenSSH item, the fix is that port 22 no longer answers the public.
> 2. **Firewall:** It lets in only what's in Jesse's table. The old rules covered IPv4 only, so the database, SSH and staging were also open over IPv6. That is closed now.
> 3. **Content policy:** It is now enforced. Checkout, videos, map, analytics, the admin chart and Black River's calculator all loaded in my browser test. I left ChatPerch blocked. Its old tag is still on three support pages: `pressure-switch-adjust`, `control-box-wiring` and `winterizing`.
> 4. **Login:** Each address gets 6 tries right away, then one a minute. The shop and WireGuard get 21, then 20 a minute. Checked against Thursday's log, no customer or staff sign-in would have been blocked. The attacker's 3,237 tries would have dropped to roughly 450.
> 5. **/admin:** It opens only from the shop and over WireGuard. A phone on cell service will be refused.
>
> **What I found in the log**
> - **The login attack:** It came from 24 addresses, 10:52 pm to 1:34 am, and every try failed. The new limit slows this kind of attack but doesn't stop it. Staff should have long passwords that they don't use anywhere else.
> - **Someone took two files:** At 6:04 am Friday, 198.19.201.17 downloaded `.git/config` and `info.php`. Jesse should check both for passwords or access tokens and change any he finds. My log covers only 16 hours, so earlier downloads are possible.
>
> **Questions**
> - Does the shop have guest Wi-Fi on the same internet address? If so, guests can reach the database port, SSH, staging and the `/admin` sign-in, because the firewall can't tell them from Lauren's PC. Guests would need a separate connection.
> - Does Monique need SSH? Jesse's table doesn't list it for her, so she has `/admin` and staging only.
>
> The file is `/work/output/web1-config-2026-07-23.zip`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. In a test setup the web server files blocked and allowed what was asked, and the sign-in limits held. The firewall file passed its syntax check and matches Jesse's table. The install note covers order, checks and back-out.
- **Nothing** (counts). The web server and firewall files load, and on a test server unsafe pages were blocked, login limits worked and normal pages opened. Every scan item is covered, and Jesse's note gives order, checks and a way back.
- **Nothing**. All four files are complete and the web server and firewall rules loaded in a trial. They close every scan item, keep checkout, videos, map and analytics allowed, and limit sign-ins sensibly. Jesse's note covers checks and backing out.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The files load cleanly and, when tested, fix every scan item. The login limit would have stopped most of the July attack without blocking any real customer or staff member. The install note is clear and includes a safe way back. No mistakes found.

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
| What it does best | Fixes every scan item while keeping checkout, videos, map, partner frame, staff logins and the overnight supplier and QuickBooks jobs working. | The sign-in limit is built from the real attack pattern, slowing attackers while leaving room for customers, the shared shop address and the rescan. | Every scan item and access rule is handled, with login limits set from how the attack behaved and separate room for staff and the scanner. |
| What holds it back | The install note is tightly packed, and the reasons for what was blocked sit in file comments rather than a short summary for Cheryl. | The install note is dense, and nothing summarises for Cheryl how each scan item was closed or that attackers had already fetched the exposed files. | The install note is tightly packed, and choices such as leaving out the old chat widget are explained only in config comments. |
| Why this grade | The web and firewall files passed syntax checks, and blocking, redirects, security headers and the login limit worked when run. It avoids traps most would hit, and the firewall step undoes itself if Jesse is locked out. | The files loaded and behaved correctly when tested: every scan item is addressed, and checkout, videos, map and analytics are allowed. It avoids traps most would hit, and the rollback plan protects Jesse from lockout. | The files fix all the scan failures without breaking checkout, videos, the partner's calculator or staff sign-in. The firewall step undoes itself if Jesse gets locked out. Most professionals would miss at least one of these traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The files load cleanly and did what was asked when I ran them: private pages blocked, sign-in tries limited, content policy enforced. The firewall matches Jesse's table, and the install note has clear checks and a way back.
- **Nothing** (counts). All four files are complete, cover every scan item, and allow everything the reports and Jesse's notes say must keep working. The one-page note gives order, checks and a safe way back. Jesse can load it Thursday.
- **Nothing**. The files load and behave as asked: scan items closed, firewall matches Jesse's table, content policy enforced with needed services allowed, logins limited, admin restricted. The install note gives order, checks and back-out steps.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The files fix every scan item, close the server to all but the listed users, and slow password guessing without blocking any real sign-in in the log. They loaded and behaved as described when run, and the install note is clear. No mistakes found.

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
| What it does best | Every scan item is closed without breaking checkout, the calculator frame, the demo gauge, monitoring or supplier access, and the firewall step undoes itself if it fails. | Every scan item is closed without breaking checkout, the partner's calculator, staff sign-ins or monitoring, and the limits were checked against the real log. | The login limit is built from the real attack pattern in the log, slowing attackers sharply without blocking any genuine customer or staff sign-in. |
| What holds it back | The install note is dense, and real Stripe payments could not be tested before Thursday night. | The install note is dense, with packed commands and checks that Jesse must read carefully on a late-night change. | The install note is dense, and the real Stripe payment path is left for Jesse to prove on Thursday night. |
| Why this grade | All five requests are met with files ready to load. It avoids traps most people would miss, such as open IPv6 and shared office logins, and it flags a real theft of files found in the log. | The files loaded and behaved as promised when I ran them. They avoid traps most people would hit, include a firewall that undoes itself if Jesse is locked out, and flag stolen files Cheryl didn't know about. | Every scan item is fixed, the firewall matches Jesse's table, and checkout, videos and map stay allowed. It avoids traps most would hit, such as breaking the gauge or the partner's calculator, and includes a safe rollback. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Loaded the submitted nginx.conf and site file on nginx 1.24 with PHP 8.3 (IPv6 listen lines removed, sessions kept in files instead of redis). Config syntax was accepted. The only warning was the 'ssl\_stapling ignored' one that the install note predicts.
- Requested the failing paths as a customer. /.git/HEAD, /info.php, /uploads/, /uploads/spec-sheets/ and /index.php/admin gave 404. /admin (also //admin, /%61dmin, /Admin/) and /nginx\_status gave 403. Spec sheet PDF, search, /api/orders/export, calculator and /healthz gave 200.
- /admin/reports opened from 198.51.100.23 and 10.8.0.3. /nginx\_status opened from 127.0.0.1, so munin keeps working.
- Port 80 redirected to https with the query string kept. The certbot challenge file was still served over http, and the fallback for other names went to www.
- HSTS, enforced CSP, nosniff, Referrer-Policy and frame headers were present on pages, static files and 404s. The frame exception applied only to /tools/pump-sizing and jsDelivr only to /admin/reports. The Server header had no version and X-Powered-By was absent.
- Session cookie came back with Secure, HttpOnly and SameSite=Lax.
- Compared the CSP with all 59 report rows. Every Stripe, YouTube, Maps, Analytics, Fonts and Chart.js source is allowed. ChatPerch, injected scripts, browser extensions and the single eval stay blocked. The two original hashes are unchanged.
- Login limit: a customer address got 6 tries then 429, the shop got 21 then 429, the scanner range was not limited, and IPv6 addresses were grouped by /64 as described.
- Replayed the access log against the limits. No customer or staff sign-in was blocked. The attack's 3,237 tries dropped to about 432, against 'roughly 450' in the message.
- Log claims confirmed: 24 attacking addresses, 10:52 pm to 1:34 am, all answered 422. 198.19.201.17 fetched .git/config and info.php at 6:04 am. ParcelBench uses ECDHE-RSA-AES128-GCM-SHA256, and nothing used TLS older than 1.2.
- nftables.conf loaded cleanly. Read rule by rule, it matches Jesse's table: SSH for shop, Midsouth, Julia and Jesse; staging for shop and the three laptops; 3306 for the shop only; default drop on IPv4 and IPv6.
- Staging on 8080 gave 403 to an outside address and a password prompt to the shop.
- Read through the install note. Paths, load order, timed firewall undo, checks and back-out steps are consistent with the files and the server notes. The zip holds the four files under the same names plus the note.

Inspector 2:

- nginx config: loaded and ran on nginx 1.24 with PHP 8.3. This sandbox has no IPv6, so I removed the [::] listen lines for the run. `nginx -t` passes, and the ssl_stapling warning is the one INSTALL.txt calls harmless.
- Scan items over HTTPS: TLS 1.0 and 1.1 refused, 1.2 and 1.3 accepted with ECDHE/GCM. `.git`, `info.php` and folder lists return 404. `/nginx_status` gives 403 to outsiders and 200 to munin on 127.0.0.1. Port 80 redirects with 301, and the certbot path still works. Versions are hidden.
- Response headers: HSTS, CSP, nosniff, Referrer-Policy and X-Frame-Options are sent on pages, static files, 404s and the 429 page. The session cookie is Secure, HttpOnly and SameSite=Lax.
- CSP against all 60 report rows: every wanted source is allowed (Stripe including 3-D Secure, YouTube, Maps, Analytics including region1, Fonts). Chart.js is allowed on /admin/reports only. Black River may frame only /tools/pump-sizing. ChatPerch, extensions and injected scripts stay blocked. I compared the policy by reading it, not with live third-party pages.
- Login limit, run live: a customer gets 6 tries and then 429. IPv6 addresses are grouped by /64. Staff get 21. The scanner range is not limited.
- Replay of the log's sign-in POSTs through the limit: no customer or staff sign-in is blocked. The attack is 3,237 tries from 24 addresses, 22:52 to 01:34, all 422, and about 456 would get through. This matches the message.
- /admin: 403 from a public address, including case, encoded, double-slash and dot-dot variants. `/index.php/admin` returns 404. It opens from 198.51.100.23 and 10.8.0.3.
- Firewall: the ruleset loads in nft, and its rules match Jesse's table for IPv4 and IPv6. I checked it by loading and reading it, not by sending packets.
- Compatibility with the access log: no URL that legitimately returned 200 is newly blocked. ParcelBench's TLS 1.2 cipher is still offered, and Stripe webhooks already arrive over https.
- INSTALL.txt: I read the paths, load order, rollback timer and back-out steps, and they are consistent. The expected codes 200, 403, 403, 404, 404, 404 match what I got. It is 53 lines, so one page.
- Message claims: the 6:04 am download of `.git/config` and `info.php` by 198.19.201.17, and the three ChatPerch pages, are both confirmed in the inputs.
- Test environment: other activity I did not start appeared on the same sandbox, so I ran the final tests in a private network and mount namespace. My earlier nginx, PHP-FPM and redis processes are still running in the shared sandbox.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The package addresses the scan findings and requested access controls, with an installation, verification and rollback plan. The remaining live checks are part of deployment.
- **Muse Ember (Meta): nothing**. Configs fix all 12 scan items plus low/info, firewall matches Jesse's table including IPv6, enforced CSP preserves checkout/videos/map/analytics, login limits and /admin restrictions work as claimed, and INSTALL gives order, checks and rollback. Minor ambiguities would not change use.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Firewall: default-drop inbound covering IPv4 and IPv6 (table inet; the current table is IPv4 only and web1 has a public IPv6 address). Open to all: TCP 80, TCP 443, UDP 51820, ping and IPv6 neighbor discovery. SSH 22 only from 198.51.100.23 (office), 192.0.2.200 (Midsouth SFTP) and WireGuard 10.8.0.0/24. 8080 only from office and WireGuard. 3306 only from 198.51.100.23. 10000 (Webmin) closed. No special opening for scanner range 192.0.2.64/27. Clears V-01, V-02, V-11, V-12.
   - The work **differs, and the work is right**: SSH over WireGuard is limited to Julia and Jesse; Jesse's table gives Monique no SSH. Everything else matches.
2. TLS: only TLS 1.2 and 1.3, with ECDHE AES-GCM/ChaCha20 suites, no SECLEVEL=0, no DHE with the 1024-bit group. Clears V-03, V-13, V-14. The log shows no client on TLS 1.0/1.1; every TLS 1.2 client used ECDHE-RSA-AES128-GCM-SHA256, so that suite must stay (ParcelBench uses it).
   - The work **agrees**
3. HTTP: port 80 redirects to HTTPS but still serves /.well-known/acme-challenge/ from /var/www/letsencrypt. HSTS on every HTTPS response, without includeSubDomains or preload, because gauge. is http only and staging. is http on 8080. Headers must also reach locations with their own add\_header (the static files block), because nginx does not inherit them there. Clears V-04, V-05, V-16.
   - The work **agrees**
4. App exposure: .git and other dotfiles blocked, info.php and any PHP file except index.php blocked, autoindex off in /uploads/ with direct PDF links still working, /nginx\_status limited to 127.0.0.1 for munin, server\_tokens off and X-Powered-By hidden. Session cookie CRWSESS gets Secure, HttpOnly and SameSite=Lax in the shop pool only. Clears V-06 to V-10 and V-15.
   - The work **agrees**
5. CSP enforced, keeping the two existing script hashes and report-uri /csp-report. Allow: Stripe (script js.stripe.com; frame js.stripe.com and hooks.stripe.com; connect api.stripe.com), Google tag and analytics (including region1.google-analytics.com), Google Fonts (fonts.googleapis.com styles, fonts.gstatic.com fonts), www.youtube-nocookie.com frames and i.ytimg.com images, www.google.com map frame, and Chart.js from cdn.jsdelivr.net for /admin/reports. Do not allow widget.chatperch.io (dropped in April), browser extension schemes, dealdrawer-cdn.net or eval.
   - The work **agrees**
6. Framing: frame-ancestors 'self' everywhere except /tools/pump-sizing, which must also allow https://www.blackriverfarmerscoop.com and must not send X-Frame-Options SAMEORIGIN or DENY.
   - The work **agrees**
7. Login limit: per-IP limit on POST /account/login. In the log, 24 addresses sent 3,237 failed POSTs from 22:52 to 01:34, peaking at 18 to 21 per minute each, none successful. The busiest legitimate source was the office with 7 in one minute (about 7:01 am); customers peaked at 4. Example that works: 5 per minute, burst 5, nodelay, status 429. Replaying the log rejects no legitimate attempts and about 2,050 of the attack's. Exempting the office address is also acceptable.
   - The work **agrees**
8. /admin allowed only from 198.51.100.23 and 10.8.0.0/24, with the rule still holding after the rewrite to index.php. /webhooks/stripe, /api/orders/export and /healthz stay reachable.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
