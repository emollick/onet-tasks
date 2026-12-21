# Build two web servers to replace an aging one

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › demanding assignment for O\*NET task 14729

> **O\*NET task:** Install and configure hypertext transfer protocol (HTTP) servers and associated operating systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Install and configure two Red Hat Linux web servers running nginx to replace an aging Apache server, with a cutover note for the change board. |
|:---|:---|
| Employer (invented) | Mission Reach Foodservice, San Antonio, TX |
| To hand over | Zip of kickstarts, nginx and OS config files and a setup script, plus a two-page Word cutover note |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **15 minutes**, so 99.2% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#web-platform** · Monday, July 13, 2026
>
> **Diana Bergstrom** 9:06 AM  
> hey! so web01 is finally going away. it's the CentOS 7 box that fronts everything public at Mission Reach (site, customer ordering, partner API, driver handhelds, vendor uploads). Sven has two empty VMs waiting, web-p1 and web-p2, and Piotr's load balancers are already up in front of them. they need an OS and they need nginx, and I'd love for you to own that
>
> **Sven Crabtree** 9:09 AM  
> VMs are powered off with nothing on them. they'll boot off a kickstart, I just need the files
>
> **Diana Bergstrom** 9:14 AM  
> everything web01 serves today should keep working for the people who use it, and the boxes have to meet Victoria's baseline (the ITS-STD doc). cutover is this Sunday the 19th, 2 to 5 AM. web01 stays up as a fallback until it gets powered off on the 31st
>
> **Diana Bergstrom** 9:17 AM  
> what I need back, in one zip:  
> • a kickstart for each VM  
> • every config file you want on them, nginx and OS side, in folders that match where they go on the box  
> • a setup script for whatever's left after first boot, so Sven goes from installed to serving without having to ask you anything
> • a cutover note in Word, two pages max. it goes to the change board Thursday morning, so: what we need from other people before Sunday and from whom, anything that will work differently for somebody afterwards, the running order for the night, and how we back out
>
> real files please, finished, not a sketch. Sven's going to run them as is
>
> **Sven Crabtree** 9:20 AM  
> everything's in the folder. web01's apache config and redirect map, Piotr's haproxy config, the build sheet, what our repo mirror has, the partner list and their certs, and Jin's round-up of what sits behind it. the ssl log is all of last Tuesday, with the css/js and most of the image hits stripped out
>
> **Diana Bergstrom** 9:22 AM  
> Wednesday end of day would be great, then I can read it before the board. thank youuu

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ITS-STD-031\_web\_server\_baseline\_rev4.docx](inputs/ITS-STD-031_web_server_baseline_rev4.docx) · Word document, 38 KB
- [RE\_what\_sits\_behind\_web01.eml](inputs/RE_what_sits_behind_web01.eml) · email, 4 KB
- [haproxy.cfg](inputs/haproxy.cfg) · CFG file, 2 KB
- [httpd.conf](inputs/httpd.conf) · CONF file, 2 KB
- [legacy.map](inputs/legacy.map) · MAP file, 21 KB
- [partner-client-certs.pem](inputs/partner-client-certs.pem) · PEM file, 8 KB
- [partners-ca.pem](inputs/partners-ca.pem) · PEM file, 17 KB
- [partners.csv](inputs/partners.csv) · CSV table, 1 KB
- [repo-snapshot-rhel9.txt](inputs/repo-snapshot-rhel9.txt) · text, 2 KB
- [ssl\_access\_log-20260707](inputs/ssl_access_log-20260707) · file, 3.6 MB
- [vhosts.conf](inputs/vhosts.conf) · CONF file, 6 KB
- [web-p-build-sheet.xlsx](inputs/web-p-build-sheet.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [web01-replacement.zip](output/web01-replacement.zip) · ZIP archive, 133 KB

Covering note. The graders had it too.

> Diana, the zip has everything you asked for, plus a drafted variance request. **I had no RHEL or nginx machine to run it on.** Sven should build web-p1 first and web-p2 once that one is right.
>
> I replayed all 13,393 requests from last Tuesday's log through a model of the nginx files, and every one went where web01 sent it. `setup.sh` has only been run with stand-ins for the system commands. It ends with a readiness check that names who can fix each failure.
>
> **Please send the variance request to Victoria as soon as you get this.** She needs two working days and it has to be approved in writing. It's unsigned, with your name and the date left blank. It covers two things her standard rules out:
> - **Handhelds:** the 143 units only speak TLS 1.0. I gave them their own address, 203.0.113.41, open only to the networks they use now.
> - **Two EDI partners:** Hill Country Creamery's and Guadalupe Paper's certificates rely on SHA-1 signatures, which RHEL 9 refuses. Neither can be replaced before Sunday.
>
> If she refuses one, pod (handhelds) or api (partners) stays on web01 and the rest still moves. That only lasts until web01 is powered off on the 31st.
>
> **Other things to know before the board:**
> - **Five customer locations will lose the ordering site.** They're on Internet Explorer 9, which the standard no longer allows. Their IP addresses are in the note, and someone should call them.
> - **Piotr has to raise a load balancer timeout.** Otherwise AR's longer statement runs get cut off at five minutes; three of last Tuesday's five ran past that.
> - **Every app server's firewall only accepts web01 today.** Jin has to open them to the new servers.
> - **The nightly product feed and Danielle's publishing must go to both new servers.** They also have to keep going to web01 until the 31st, or it stops being a usable fallback.
> - **The last 14 lines of Danielle's redirect list have never worked**, and I kept it that way. For example, `/Catering` gives "not found" today.
>
> I assumed Jin's team runs the app server firewalls and Sven controls access to the spec sheet share. Please correct the note if either is wrong.
>
> Files are in output/:
> - web01-replacement.zip (Sven starts with `README.txt`; your two documents are in `docs/`)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. As delivered, the web server refuses to start on both machines, and Sven was meant to run it untouched. With two lines moved, it loaded and handled ordering, partner, handheld and access checks correctly in my test.
  - Move two size-setting lines above the lookup tables in the main web server settings file, confirm the file loads, and rebuild the zip for Sven. (15 minutes)
- **15 minutes** (counts). As delivered, the web server refuses to start on both machines, and Sven was to run the files untouched. Moving two lines cures it; in a trial the sites then answered correctly. The notes and remaining files are usable.
  - Move two size-setting lines above the lookup tables in the main web server settings file, confirm the file loads, and repack the zip for Sven. (15 minutes)
- **15 minutes**. As delivered, setup stops on both servers and nothing is served, and Sven was to run it untouched. With two lines moved, the settings loaded and behaved correctly in my trial. The board note and variance request are usable.
  - Move two size settings above the lookup tables in the main web server settings file, confirm the file now loads, and repack the zip for Sven. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The main web server settings file will not load: two size settings sit below the lookup tables they govern, and nginx 1.24 rejects that. The setup script stops on both servers and nothing is served until someone moves those two lines up. *(does not work)*

Slips that would do no harm:

1. The message says every one of 13,393 replayed requests went where the old server sent it. In fact 43 requests from hacking scanners, refused as "forbidden" before, now get "not found". No real user is affected, but the claim is overstated. *(fact or figure)*

The verdict: The planning is thorough: handhelds, partner certificates, carts, uploads, old links and back-out are all handled well, and the board note is clear. But two misplaced lines stop the web server starting, so Sven cannot run the files as they are.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 2 | **2** | 2 |
| Accuracy | worse | worse | worse |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | worse | worse | about the same |
| What it does best | It finds and handles the hidden traps: old handhelds, two partners' outdated certificates, cart stickiness, long report timeouts and firewall changes, with a clear board note. | It catches the hidden traps: old handhelds, two partners' outdated certificates, sticky carts and the load balancer timeout, each with a workable plan. | It finds and handles the hidden traps: old handhelds, SHA-1 partner certificates, sticky carts, load balancer timeouts and the approvals needed before Sunday. |
| What holds it back | The main nginx settings file fails to load, so the setup script stops on both servers and nothing is served until someone corrects it. | The main nginx settings file is rejected by nginx 1.24, so the setup script stops and neither server serves anything as delivered. | The main nginx settings file is rejected at load, so setup stops on both servers and nothing is served until someone repairs it. |
| Why this grade | The planning and documents are excellent, but the files were to be run as is, and the web server will not start. The fix is two lines, yet a basic load test would have caught it. | Planning and the board note are excellent, but the files were to be run as is and the web server will not start. Moving two lines fixes it, yet a basic load test would have caught it. | The planning and cutover note are excellent, but the files were to be run as is, and the web server will not start. The fix is two lines, yet a basic syntax test would have caught it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran nginx -t (nginx 1.24.0, Ubuntu build) on the submitted nginx files with only the include paths moved: fails, '"map\_hash\_max\_size" directive is duplicate', exit code 1
- Moved the two map\_hash lines above the first map block, and swapped PROFILE=SYSTEM for an Ubuntu cipher string: configuration loads
- Ran the repaired config against stub app servers with the submitted mrf-web-check: headers, /admin/, TLS 1.0 handheld listener, cart routing and 617 of 617 www addresses pass
- Replayed the log's non-EDI requests against the repaired config: 43 www requests that web01 answered 403 come back 404, the rest match
- Sent an EDI POST with a test client certificate, with and without SNI: slash-form DN, serial and ERP\_Site reach the gateway, and a forged X-Client-DN is overwritten
- Requested /products/1%2F2-PAN-4/photo.jpg: the encoded slash reaches the catalogue app intact
- Verified the six partner certificates with OpenSSL: only HCC and GPP fail on SHA-1, as stated, and chain depth 3 is enough
- Rebuilt the redirect map from legacy.map: identical to the one supplied, 329 redirects, last 14 lines skipped as described
- Compared both kickstarts with the build sheet (disks, addresses, accounts, keys, nginx stream): match
- rsyslog config check passes, and haproxy.cfg with the README's changes validates on HAProxy 2.8
- Checked the note and variance figures against the log (5 IE9 addresses, 143 units and 4 networks, 3 of 5 statement runs over 300 s, 12 uploads/27 GB, 134 and 103 days): correct
- Cutover note is two pages

Inspector 2:

- Loaded the nginx files as delivered into real nginx 1.24.0 (only PROFILE=SYSTEM swapped for DEFAULT, because the test box is Ubuntu): nginx -t FAILS with 'map\_hash\_max\_size directive is duplicate in nginx.conf:100'
- Reproduced the failure with a 5-line config: map block before map\_hash\_max\_size fails, the same lines in the other order pass. The nginx 1.24.0 source (ngx\_http\_map\_module.c, lines 190-192) shows why
- Moved the two map\_hash lines above the first map and ran nginx against stub app servers (content paths moved to /tmp, workers as root): everything below came out right
- In that repaired copy: redirects with utm tags, item.php, 1%2F2 item numbers, feed.xml, dotfiles, spec listing, security headers, health check and unknown host names all correct
- In that repaired copy: cart stickiness by cookie and by URL, /admin/ limits, X-Forwarded-For and the websocket route all correct
- In that repaired copy: EDI client certificate with and without SNI, legacy-format DN, ERP\_Site and Device\_Id headers, and TLS 1.0 handhelds on 8443 all correct
- Replayed the 617 www addresses against the repaired copy: all redirects and 404s match web01; the 60 misses were all expected-200 addresses, and the ones I looked at were static pages I had not created in the test site
- Ran the rules and cart sections of mrf-web-check against the repaired copy: all ok
- Both kickstarts pass ksvalidator for RHEL9; disk sizes, mount options, addresses, accounts and keys match the build sheet
- Rebuilt legacy-map.conf from legacy.map: identical, 329 redirects; the last 14 lines are 6 repeats and 8 with capitals, as stated
- Checked log claims: 143 handhelds on four networks, five IE9 addresses, three of five statement runs over 300 s, 12 uploads open at once totalling 27 GB, all six partners active 2 to 5 AM: all correct
- Checked partner certificates: only Hill Country's leaf and Guadalupe's issuing CA depend on SHA-1; variance periods of 134 and 103 days are right
- Cutover note is two pages and covers needs, changes, running order and back-out

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open the zip, read the nginx files and setup script as text, and look for the settings named below. File names and layout are the worker's choice. The author of this guide checked the figures by script against the input files; the nginx behaviour is documented behaviour of version 1.24.
   - The work **does not give this**: This is marking guidance, not an answer the request needed.
2. LISTENERS (c1, c2). listen 80 proxy\_protocol; listen 443 ssl http2 proxy\_protocol; listen 8443 ssl proxy\_protocol; listen 8081 (plain, no proxy\_protocol). In 1.24 HTTP/2 is written on the listen line; 'http2 on;' arrived in 1.25.1 and stops 1.24 from starting. Address: set\_real\_ip\_from 10.60.20.4; set\_real\_ip\_from 10.60.20.5; real\_ip\_header proxy\_protocol; /admin/: allow 10.0.0.0/8; deny all. SELinux: semanage port -m -t http\_port\_t -p tcp 8081 (8081 is predefined as transproxy\_port\_t). 8443 is already allowed. setsebool -P httpd\_can\_network\_connect on and httpd\_use\_nfs on. Labelling /data/www with semanage fcontext httpd\_sys\_content\_t is also expected. Leaving it out is one 'missing item' under c2.
   - The work **agrees**
3. SESSIONS (c3). map \$cookie\_jsessionid \$orders\_pool { default orders\_any; \~\.ord1\$ orders\_1; \~\.ord2\$ orders\_2; } with orders\_1 = .21 then .22 backup, orders\_2 = .22 then .21 backup, and proxy\_pass http://\$orders_pool; The two web nodes need share nothing.
   - The work **agrees**
4. PARTNERS (c4 to c6). Log: BCL's chain is client, BCL Issuing CA 04, BCL Policy CA, root, so two intermediates. With verify depth 1 OpenSSL reports 'certificate chain too long'. At security level 2 (what RHEL 9 DEFAULT enforces), verification gives: HCC fails (client certificate SHA-1), GPP fails (intermediate SHA-1), RBP, BCL, TCH and LSB pass. TCH: 95 requests, all TLS 1.2, AES256-GCM-SHA384, server name '-'. A nginx failure to verify an offered certificate returns 400 even with 'optional'. Acceptable alternatives to DEFAULT:SHA1: a custom policy module that re-enables SHA-1 signatures. Moving the two partners to another address is not workable since api is one name for all. Postponing the api name's DNS move as a fallback if the variance is refused is sensible, but web01 goes off on 31 July, before either reissue lands (about 3 and 10 August at the earliest).
   - The work **agrees**
5. HANDHELDS (c7). 2,126 requests on the day, all TLSv1 AES128-SHA, no server name: 1,840 from 166.140.22.66 to .126, and 286 from depot Wi-Fi 10.22.14.x, 10.31.14.x and 10.47.14.x. Example: ssl\_protocols TLSv1 TLSv1.2 TLSv1.3; ssl\_ciphers with ECDHE suites plus AES128-SHA:@SECLEVEL=0. This departs from clauses 3.1 and 3.2, so the variance should say so. End date between 13 November 2026 and 15 January 2027 (180 days from cutover). Some good answers also set crypto policy DEFAULT:SHA1 for this; fine. Keeping pod on web01 past Sunday as a stated fallback if the variance is refused is fine, but only until 31 July. An answer that keeps pod on web01 as the main plan earns at most half.
   - The work **agrees**
6. CATALOGUE (c8). One working form: map \$request\_uri \$cat\_path { \~^/products/(?&lt;p>.\*)\$ \$p; } then location ^\~ /products/ { proxy\_pass http://catalogue/\$cat_path; } (a variable in proxy\_pass is sent as is). An 'if (\$request\_uri \~ ...)' form is equally good. 95 log requests carry %2F and 740 are photos or PDFs under /products/.
   - The work **agrees**
7. REDIRECT MAP (c9). 343 entries in the file, 8 with capitals in the key, 335 lower case, 6 of those repeats, 329 live. Apache lowercases the request then compares exactly, so capitalised keys never match today, and the first of two repeats wins. Repeats: /foodshow, /msds, /order.aspx, /creditapp.pdf, /catalog/meat/brisket.aspx, /jobs.html. Capitalised: /Catering, /Recipes, /Order-Guide (self-loops once case is ignored), /Credit\_App.pdf, /Recall.html, /FoodShow2025 (clash with lower-case entries and stop nginx), /ChefTable, /Flyers/Current.pdf (harmless; keeping these two, making 331, is acceptable). 8 lines have remarks after the target, which nginx rejects. 29 keys are longer than the 46 characters that fit the default 64-byte bucket; the longest is 91, so 128 is enough. If the setup script converts the map on the box, judge what the script would produce. /item.php?sku=X goes to /products/X. Exact 'location =' blocks instead of a map lose mixed-case links, which the log shows are used: treat as half at most.
   - The work **agrees**
8. UPLOADS (c10). Largest seen: vendors 3,420,669,343 bytes, api /edi/inbound 63,125,518, pod photo 11,804,377, orders /cart/import 7,418,226. At 05:50 on 7 July 12 batches in progress totalled 26.9 GB; about 22 GB had arrived and was being held at 05:54. Even split over two nodes that exceeds 8.5 GB.
   - The work **agrees**
9. TIMEOUTS (c11). Statement runs: 96, 203, 318, 371 and 412 seconds, silent until the end. The truck hub pings every 90 seconds and nginx's default read timeout is 60. HAProxy timeout client and timeout server are both 300s in TCP mode. The ping keeps tracking screens alive there.
   - The work **agrees**
10. NOTE (c14). Back-out is simple because web01 keeps its address: DNS back to 203.0.113.38, 300 second TTL. The 5 ordering customers are 5 addresses with 44 TLS 1.0 requests from old Internet Explorer. They should be told, not given an exception. Any sound dates and wording are acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Load balancer in the path (haproxy.cfg, vhosts.conf, build sheet). web01 saw real visitor addresses. Now HAProxy connects from 10.60.20.4/.5 and sends PROXY protocol. Those addresses fall inside the 10.0.0.0/8 range allowed on /admin/. Health checks go to port 8081 and, because a separate check port is named, carry no PROXY header. Port 8081 is labelled for another service in SELinux. A professional restores the address from those two sources only, gives 8081 a plain listener and relabels the port.
- Clients that send no server name (log, server-name field '-'). These are all 143 handhelds and, less visibly, Tri-County Hospitality on api, the largest partner, which cannot change before Q1 2027. The common good practice of rejecting unknown TLS handshakes on the default server cuts Tri-County off. The default must present the certificate and ask for a client certificate, and unknown hostnames are then refused at the HTTP stage.
- Handhelds on TLS 1.0 (log, Jin's mail, standard 3.1 and 7.3, haproxy.cfg be\_alt). In nginx 1.24 the allowed protocols for a shared address come from its default server, so enabling TLS 1.0 in one site block on 443 does nothing or weakens everyone. The spare address .41 to port 8443 gives proper isolation. RHEL 9 blocks TLS 1.0 at the library level, so that needs an explicit override. Replacement units use the same address from 24 August, so TLS 1.2 must be offered too.
- SHA-1 in partner certificates (the two .pem files, partners.csv lead times, knowledge of RHEL 9). Hill Country's client certificate and Guadalupe's intermediate fail on RHEL 9's DEFAULT policy. Rio Bravo's SHA-1 root is harmless because a trusted root's own signature is not checked. Reissue takes 15 and 20 business days, so a temporary approved DEFAULT:SHA1 subpolicy is the only fix by Sunday. Partners cannot be left on web01: they share one name and web01 goes off on 31 July.
- Apache to nginx differences that fail silently. Session routing by cookie suffix has no built-in equivalent in 1.24. Encoded slashes are decoded by proxy\_pass with a path. File-extension rules beat plain prefixes. Map keys ignore case and may not repeat. Headers with underscores are dropped. The subject name has a different format. Uploads over 1 MB are refused.
- Limits outside nginx (log sizes and durations, disk layout, haproxy.cfg). Vendor uploads overlap to about 27 GB against 8.5 GB free on /var. Statement runs last up to 412 seconds against HAProxy's 300. The second can only be fixed by Piotr, so it belongs in the note.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The real visitor address is restored from the load balancers and used for access rules, logs and forwarded headers. | nginx listeners on 80, 443 and (if used) 8443 all carry the word proxy\_protocol. set\_real\_ip\_from names only the two load balancer addresses, 10.60.20.4 and 10.60.20.5, with real\_ip\_header proxy\_protocol. /admin/ on orders then allows 10.0.0.0/8 and denies the rest, and X-Forwarded-For passes the restored address to the apps. An equivalent rule written directly on \$proxy\_protocol\_addr also earns full points. |
| c2 | 7 | Installed as delivered, both nodes would come up serving under SELinux enforcing and pass the load balancer health check. | All of: a listener on 8081 WITHOUT proxy\_protocol and without TLS that answers /healthz with 200; SELinux told that 8081 is a web port (semanage port ... http\_port\_t ... 8081; -m or -a with fallback); booleans httpd\_can\_network\_connect and httpd\_use\_nfs on; firewall opens 80, 443, 8443, 8081 only to 10.60.20.4 and .5, and 22 only to 10.60.5.0/24; kickstarts use .11 and .12 and the build sheet's partition sizes, including a separate /data on sdb. |
| c3 | 9 | A customer's ordering session always returns to the Tomcat that holds the cart, using only stock nginx 1.24. | nginx reads the suffix of the JSESSIONID cookie (.ord1 or .ord2) and sends .ord1 to 10.60.30.21 and .ord2 to 10.60.30.22, usually with a map on \$cookie\_jsessionid choosing an upstream. Requests with no cookie go to either server, and the other server is a fallback. Covering ';jsessionid=' in the URL too is a bonus, not required. |
| c4 | 9 | Partner certificate login works for /edi/ only, and the gateway receives identities in the format it has on file. | On api: ssl\_client\_certificate is partners-ca.pem, ssl\_verify\_client is optional (not on), and /edi/ refuses anyone whose \$ssl\_client\_verify is not SUCCESS. ssl\_verify\_depth is 2 or more, because Bexar Cold Logistics has two intermediate CAs and nginx defaults to 1. X-Client-DN is \$ssl\_client\_s\_dn\_legacy, which gives the /C=US/ST=Texas/... form in partners.csv. X-Client-DN and X-Client-Serial are blanked on /hooks/ and /catalog/v2/. |
| c5 | 8 | Tri-County Hospitality, whose software sends no server name in the TLS handshake, can still log in on port 443. | The log shows all 95 Tri-County requests (69.15.88.130, api) with '-' for server name. The default\_server on 443 must therefore complete the handshake with the wildcard certificate AND request client certificates (ssl\_verify\_client optional, the partner CA file, depth 2+). That can be the api site itself as default, or a catch-all that returns 444 or 421 to unknown hostnames. The cipher setting must still allow AES256-GCM-SHA384 (PROFILE=SYSTEM does). |
| c6 | 7 | The two partners whose SHA-1 certificates RHEL 9 will refuse are named, with a fix that works by Sunday. | Names Hill Country Creamery (client certificate signed with SHA-1) and Guadalupe Paper (its intermediate 'GPP Services CA' signed with SHA-1), and no others. Sees that reissue takes 15 and 20 business days, past both cutover and 31 July. So it asks Victoria for a written, dated variance for crypto policy DEFAULT:SHA1 (or an equivalent SHA-1 allowance), with Tammy chasing reissue, and the files apply it or have it ready as a switch. |
| c7 | 9 | The 143 driver handhelds (TLS 1.0, no server name) keep working on a separate listener; 443 stays free of it. | pod is served on 8443, behind 203.0.113.41. TLSv1 is allowed there and nowhere else, and TLS 1.2 stays on for the replacement units due from 24 August at the same address. pod is the default server there. The listener overrides RHEL 9's blocking of old TLS (cipher string with AES128-SHA and @SECLEVEL=0, with or without a custom crypto policy). It admits only the carrier range seen in the log (166.140.22.x, about .64/26) and the depots (10.22.14, 10.31.14, 10.47.14, or 10.0.0.0/8). |
| c8 | 7 | Catalogue URLs under /products/ reach the app unaltered, including encoded slashes, photos and PDFs. | /products/ is stripped and the rest is passed exactly as the browser sent it, so 1%2F2-PAN-4 stays encoded: the proxied path is built from \$request\_uri, not by proxy\_pass http://...:9000/ with a trailing slash. No file-extension rule such as location \~\* \.(jpg\|pdf)\$ captures /products/ photos or /specs/ PDFs (^\~ on those prefixes, or no such rule). /products/feed.xml is served from the site folder. |
| c9 | 8 | The old-link redirect map loads in nginx and sends every old link where web01 sends it today. | 329 live entries. nginx matches keys ignoring case and refuses duplicates, so the converted file has: the first entry kept for 6 repeated keys (/foodshow goes to /events/food-show, /msds to /specs/sds); the capitalised /Catering, /Recipes and /Order-Guide lines removed, since they would make those pages redirect to themselves for ever; trailing remarks on 8 lines dropped; map\_hash\_bucket\_size at 128 or more. The redirect keeps the query string (utm tags). |
| c10 | 7 | Uploads seen in the log are accepted, and large vendor batches cannot fill the 10 GB /var disk. | client\_max\_body\_size, default 1 MB, is raised per site to cover the log: vendors 4 GB or a little more, api at least 64 MB, pod at least 12 MB, orders at least 8 MB. Vendor uploads do not spool to /var: either proxy\_request\_buffering off, or client\_body\_temp\_path moved to /data with an SELinux label. Batches overlapping around 5:50 AM on 7 July total about 27 GB and /var has about 8.5 GB free. |
| c11 | 6 | The month-end statement job and idle truck-tracking screens outlast every timeout on the path, including the load balancer's. | nginx proxy\_read\_timeout is 600 seconds or similar (above 412) for /reports/statement-run, and above 90 seconds, preferably an hour, for /live/, which also has the WebSocket Upgrade and Connection headers. The note also asks Piotr to raise HAProxy's 300-second client and server timeouts to about 600 before Sunday, because runs of 318, 371 and 412 seconds in the log would be cut off there. |
| c12 | 4 | Headers with underscores in their names get through nginx to the handheld and EDI services. | underscores\_in\_headers on is set at the http level, or in the default server of both 443 and 8443. Without it nginx silently drops Device\_Id, so the rule 'no unit number, no service' refuses every handheld, and drops ERP\_Site, which the EDI gateway uses to split documents. |
| c13 | 4 | The four required security headers appear on every HTTPS response, including locations that set their own headers. | Strict-Transport-Security, X-Content-Type-Options, X-Frame-Options and Referrer-Policy are added with 'always'. Any location that has its own add\_header line (such as Cache-Control on static files) repeats or includes all four, because nginx drops inherited headers there. Likewise any location with its own proxy\_set\_header still sends Host, X-Forwarded-For and X-Forwarded-Proto. |
| c14 | 6 | The change board could run Sunday from the note: named owners, dated asks, affected people, order of work and back-out. | Two pages or less, with: app server firewalls and the filer export opened to .11 and .12 as well as .10 (today locked to web01); Victoria's written variance for the handhelds, with an end date after 13 November and within 180 days, asked for by about Wednesday or Thursday; Piotr's DNS, with pod to .41 and the rest to .40; Danielle's publish job to both nodes; the 5 ordering customers still on TLS 1.0 who will be cut off; and back-out by pointing DNS to .38, with a stated trigger and a decision time inside the 2 to 5 AM window. |

Fatal mistakes:

- The 80 or 443 listeners do not accept PROXY protocol. The load balancers send it on every connection, so every public request fails.
- The config uses directives or modules that nginx 1.24 from Red Hat does not have ('http2 on;', 'sticky', headers-more, Lua, njs), so nginx will not start. Map-file faults alone are scored under c9, not here.
- The /admin/ pricing and credit pages would be open to the internet, because every visitor appears to come from 10.60.20.4 or .5 inside the allowed 10.0.0.0/8.
- The zip holds outlines, excerpts or placeholders instead of complete files for all five sites and both servers.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
