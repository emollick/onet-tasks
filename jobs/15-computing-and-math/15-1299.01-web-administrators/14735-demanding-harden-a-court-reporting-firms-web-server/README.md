# Harden a court reporting firm's web server

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › demanding assignment for O\*NET task 14735

> **O\*NET task:** Implement Web site security measures, such as firewalls or message encryption.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build the encryption, firewall and browser-protection change for a court reporting firm's web server, with a memo its largest insurance client will read. |
|:---|:---|
| Employer (invented) | Cedar Springs Reporting & Trial Services, Dallas, TX |
| To hand over | Zip of complete server configuration files and a Word memo of up to four pages |
| Time a person needs from scratch | **27 hours** (three estimates: 26, 27, 28) |
| Left for a person after the AI | **2 hours 45 minutes**, so 89.8% of a person's time is saved (three judges: 2 hours 15 minutes, 2 hours 45 minutes, 3 hours 35 minutes) |
| Mistakes that matter | **6**, and 3 harmless slips |
| The AI worked for | 30 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Garza, Director of Web Operations  
> **Date:** Monday, December 14, 2026, 8:06 AM  
> **Subject:** FW: Brazos Mutual, Exhibit C rev. 3
>
> You have this one. Lars's note is below, and everything we hold is in the folder.
>
> Build the change to edge01 that puts us in line with Exhibit C. Terrence is away until the 28th and can't be reached. Sharon Lopez will put it in on Saturday, December 19, from 9 PM. She will copy your files into place and run your commands exactly as written, so nothing can be left for her to fill in.
>
> I want two things from you by end of day Wednesday.
>
> 1. **edge-change.zip.** Complete replacement files for everything that changes, laid out by their path on the machine. No fragments, no diffs. If something off the machine has to change, put that file in too.
>
> 2. **A memo to me, Word (.docx), four pages at most.** I will forward it to Christina Perez at Brazos, so write it to be read there. It needs:
>    - where we will stand on each clause, C.2 to C.6, on January 4, and what gets us there
>    - any deviation request, worded so it can go as it is
>    - the exclusion list C.5(b) asks for
>    - anyone, client or staff, whose use of our systems will change: who, what they have to do, and by when
>    - the run order for Sharon, with a check and a way back at each step, and anything that has to happen before or after Saturday
>
> Two conditions. An officer of this company signs an attestation on the strength of your memo, so do not claim anything the files do not deliver. And nobody who uses our systems properly today should find them broken on Sunday morning unless your memo told me first.
>
> Maxine
>
> ---------- Forwarded message ----------  
> **From:** Lars Alexander  
> **Date:** Friday, December 11, 2026, 5:22 PM  
> **To:** Maxine Garza  
> **Cc:** Amy Hall  
> **Subject:** Brazos Mutual, Exhibit C rev. 3
>
> Maxine,
>
> Brazos's revised Exhibit C is attached. It takes effect January 4 and they scan us that week. They are our largest carrier, and Christina Perez has made it clear she will read what we send line by line.
>
> She will consider a deviation if it is narrow and has an end date. She will not consider one she finds for herself.
>
> Amy can reach any of the client contacts on the connections sheet, but she needs to know whom to call and what to say.
>
> Lars

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Client\_and\_Suite\_Connections.xlsx](inputs/Client_and_Suite_Connections.xlsx) · Excel workbook, 9 KB
- [Exhibit\_C\_Web\_Security\_rev3.pdf](inputs/Exhibit_C_Web_Security_rev3.pdf) · PDF, 6 KB
- [access-20261207-20261211.log.gz](inputs/access-20261207-20261211.log.gz) · GZ file, 859 KB
- [cedarspringsdepo.com.zone](inputs/cedarspringsdepo.com.zone) · ZONE file, 2 KB
- [csp-reports-20261207-20261211.jsonl](inputs/csp-reports-20261207-20261211.jsonl) · JSON data, 1.3 MB
- [docker-compose.yml](inputs/docker-compose.yml) · YAML, 1 KB
- [edge01-host-facts.txt](inputs/edge01-host-facts.txt) · text, 10 KB
- [edge01-modsecurity.txt](inputs/edge01-modsecurity.txt) · text, 3 KB
- [edge01-nginx-T.txt](inputs/edge01-nginx-T.txt) · text, 5 KB
- [edge01\_handover\_notes.docx](inputs/edge01_handover_notes.docx) · Word document, 38 KB
- [portal-page-captures.zip](inputs/portal-page-captures.zip) · ZIP archive, 41 KB
- [waf-detections-20261207-20261211.jsonl](inputs/waf-detections-20261207-20261211.jsonl) · JSON data, 1.7 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [edge-change.zip](output/edge-change.zip) · ZIP archive, 22 KB
- [Exhibit\_C\_memo.docx](output/Exhibit_C_memo.docx) · Word document, 45 KB

Exhibit\_C\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Exhibit_C_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Exhibit_C_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maxine,
>
> The change package and the memo are ready. With this change, edge01 meets C.2 to C.6 on January 4 except on two points, and the memo carries a deviation request for each:
> - **Recorders:** the eleven deposition recorders can't use TLS 1.2. The request ends April 30.
> - **Sign-ins:** five offices go over ten sign-ins a minute, Brazos's own among them. Hollis ends January 29 and the other four addresses' requests end by June 30.
>
> **Not yet safe to sign:** the memo lists two things nothing in the folder settles. They are the Amazon address that serves audio and transcripts, and the suite booking page, which has no HTTPS. Sharon and Guadalupe are down to check them by December 22.
>
> **This week**
> - **Wednesday:** Amy calls Hollis, Tillery Oakes and Pruitt Sandoval. All three use connections the new rules refuse. Pruitt's 61 accounts would lose the portal from their office.
> - **Thursday:** Sharon has to do three things, including a DNS change that can't wait for Saturday. She needs root on ns1, and I assumed ns1 runs BIND. Tell me if anyone has edited DNS since Friday afternoon.
> - **Friday, 4 PM:** you'll see whether those three are ready. If one isn't, you can hold step 7 alone until January 2. I would.
>
> **Read before you forward it**
> - The memo tells Brazos that redis, the realtime relay and other internal services listen on our public address today with no firewall on the machine. Redis has no password.
> - It also says SessionLens has been sending replays of case pages to its maker since October. Lars or counsel may want to see both points first.
> - It names other clients and their addresses. Request 2 has to, but sections 4 and 5 could come out of Brazos's copy.
> - I named Guadalupe and Sharon as the people responsible for closing the deviations. Please confirm they agree, along with the closing routes for the offices.
>
> **Not in the memo**
> - On December 8, one user at 96.108.1.68 had a script on the invoices page from js.paycreek-cdn.net. That isn't a PayCreek address we know, and it could be a card-stealing script. Have Sharon identify the user and ask PayCreek about it.
> - On December 9, 140 addresses made 844 failed sign-ins in about half an hour. None succeeded. Each stayed under ten a minute, so the new limit would not have stopped them.
>
> **What I could and couldn't test:** the page policy worked in Chrome on your captured pages, with stand-ins for the portal's own scripts. I also tested the firewall's inbound rules, the cipher settings and the undo steps. I had no nginx or ModSecurity here, so Thursday's rehearsal on edge01 is their first real test. If it fails, Saturday waits.
>
> Files are in /work/output:
> - edge-change.zip
> - Exhibit_C_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 15 minutes**. The change is well built and nearly complete, but the firewall would block some genuine searches, and the memo tells Brazos several things the files do not bear out. An officer signs on it, so those need correcting first.
  - Add and test a narrow firewall exception for searches of quoted phrases such as "having worked", which a second rule still blocks, and add it to Brazos's list. (30 minutes)
  - Rework how the higher sign-in limits end by June 30, since neither route offered works, and give Brazos, Pruitt Sandoval and the Dallas office dated tasks. (35 minutes)
  - Let browsers' page-policy violation reports through the firewall, and list that exception for Brazos, so monitoring keeps working and the follow-up check is not flooded. (15 minutes)
  - Make the upload exception match what Brazos is told: cut the file to the one extra content type, or list all six. (10 minutes)
  - Say plainly that quick sign-ins are refused from the seventh person, or the fourth at single sign-on firms, and tell those firms, or adjust the limit. (20 minutes)
  - Correct the statement that the IPv6 address accepts old encryption today, and stop step 4 from opening it there, or disclose that. (15 minutes)
  - Schedule a recorder check for about December 24 and make the command read enough past logs to show all eleven recorders. (10 minutes)
- **2 hours 45 minutes** (counts). The package is thorough and mostly sound, but Brazos checks every line and an officer signs on it. Some statements do not match the files, one closing plan cannot work, and some genuine searches would be blocked.
  - Replace the June 30 plan for ending the three offices' higher sign-in limits with one that works, and give each office a task and a date. (45 minutes)
  - Stop the web firewall refusing ordinary searches for quoted phrases such as "having worked", retest, and update the exception list and the memo's promise that nothing genuine is blocked. (35 minutes)
  - Let browsers' own security reports through the web firewall, add that exception to the list for Brazos, and add a check that it works. (25 minutes)
  - Correct what the memo says about ten sign-ins a minute: close together, the seventh is refused, or the fourth at single sign-on firms. Warn those firms or adjust the limit. (30 minutes)
  - Cut the upload exception to the one extra content type the memo declares, or list all six for Brazos. (10 minutes)
  - Correct the claim that the IPv6 address accepts old encryption today, and stop step 4 opening it there or disclose that it does until step 7. (20 minutes)
- **3 hours 35 minutes**. The package is thorough and mostly sound, but Brazos checks every line and an officer signs on it. Some statements are untrue, one deviation has no workable ending, and some genuine users would be blocked without warning.
  - Stop the web firewall blocking genuine searches for quoted phrases such as "having worked": extend the exceptions to the second rule, retest, and correct the memo's list and its no-genuine-request-blocked promise. (50 minutes)
  - Rework how the higher sign-in limits for Brazos, Pruitt Sandoval and the Dallas office end by June 30, since neither proposed route works, and give each office a task and date. (50 minutes)
  - Fix or disclose that the seventh person signing in close together is refused, or the fourth at single sign-on firms, and tell the affected firms what to expect. (45 minutes)
  - Add a narrow firewall exception so browsers' page-policy violation reports get through, test it, and add it to the exception list for Brazos. (25 minutes)
  - Cut the upload exception to the one extra content type the memo declares, or list all six for Brazos, so file and memo agree. (10 minutes)
  - Correct the memo's statement about old encryption on the IPv6 address, and stop step 4 opening it there before step 7, or disclose it. (20 minutes)
  - Schedule a recorder check for December 24 and make the command read enough older logs to show all eleven recorders. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Once the web firewall starts blocking, it refuses the browsers' own page-policy violation reports, because no exception was made for them. Monitoring goes blind, and the follow-up check fills with ordinary users' addresses that the memo says may be blocked people to call. *(does not work)*
2. The firewall exception list written for Brazos says uploads gain one extra content type. The file actually allows six extra types. The contract requires a full list, and Brazos rejects anything it finds for itself. *(fact or figure)*
3. The memo says June 30 closure will come from single sign-on or a second address. Single sign-on counts twice against the limit, so all three offices would still exceed ten. Brazos plans none, and splitting its peak of 22 still leaves about 11 each. *(reasoning or advice)*
4. The memo tells Brazos and the offices that ten sign-ins a minute get through. When people sign in close together the seventh is refused, and at single sign-on firms the fourth person. Those firms are told nothing changes. *(fact or figure)*
5. Run on the stated software versions, the firewall still refuses searches for quoted phrases such as "having worked", through a second rule the exceptions miss. The supplied log shows only one rule firing, but the memo promises no genuine request is blocked. *(does not work)*
6. Brazos, Pruitt Sandoval and the Dallas office must change how they sign in or connect before their higher limits end on June 30. The section on who must do what tells them only "Nothing on a normal day", with no task or date. *(missing)*

Slips that would do no harm:

1. The memo tells Brazos the IPv6 address accepts old TLS 1.0 and 1.1 today. It does not. Step 4 of the change actually opens them there until step 7 runs, possibly two weeks later, and the memo does not say so. *(fact or figure)*
2. The memo expects all eleven recorders to be listed by December 24, but no check is scheduled between December 21 and January 4. The command also reads only the two latest log files, so it cannot build up a week's list. *(reasoning or advice)*
3. The covering message says the requests for "the other four addresses" end by June 30. Hollis has two of the five addresses, so three remain, as the memo correctly says. *(fact or figure)*

The verdict: A thorough, mostly sound package with accurate traffic figures, complete files and candid open points. But the firewall blocks the site's own policy reports, and the memo gives Brazos an incomplete exception list, a wrong sign-in threshold and a closing plan that would not work.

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
| What it does best | It finds the hidden breakages (recorders, large uploads, help site, three clients' old connections) and gives Sharon scripted steps with checks and undo. | Complete, scripted change with a check, undo and rehearsal for each step, built on hidden traps most people would miss in the logs and notes. | Complete replacement files with a scripted do, check and undo for every step, built on traps in the logs and configuration that most administrators would miss. |
| What holds it back | Some statements to Brazos go further than the files: the exclusion list is incomplete, and the June 30 route for ending the higher sign-in limits would not work. | Some statements to Brazos go further than the files: the exclusion list is incomplete, and the sign-in limit and its June closure are misdescribed. | The firewall exception list omits five content types the file allows, and the June 30 plan for ending the higher sign-in limits would not work. |
| Why this grade | Most professionals would miss several traps that this handles safely, and replaying the week's sign-ins refused no real user. The blocked browser reports and overstated memo lines need correcting, but they are short fixes. | It finds and solves nearly every hidden problem, and a non-specialist can run it safely. Several statements to the client need correcting before signing, but most professionals would leave larger holes or break users' access. | The change is thorough and reversible, and replaying the week's sign-ins refused no genuine user. Two statements to Brazos need correcting, but most experienced administrators would miss more and break something on Sunday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Installed nginx 1.24.0, libmodsecurity 3.0.12 and CRS 3.3.5-2 and loaded the submitted files with the untouched inputs: nginx -t passes; nftables.conf passes nft -c; the zone file passes named-checkzone (IPv6 listeners not tested)
- TLS: 203.0.113.41 refuses 1.0 and 1.1 and takes 1.2 (ECDHE-GCM) and 1.3; 203.0.113.42 takes only TLS 1.0 with ECDHE-RSA-AES128-SHA, the cipher all 11 recorders use in the log
- Chrome on the captured pages through the real nginx: calendar, search click, viewer find box, errata and the single sign-on post all work under the policy
- WAF replay: attack 403; testimony search, errata, 50 MB PATCH and DELETE pass; browser policy reports to /csp-report are refused with 403
- WAF figures recomputed from the detections: 2,173 genuine, 202 attacks, 356, 19, 367 and 1,431 all match
- Sign-in figures recomputed from the access log: peaks 34, 27, 22, 17, 13 and 63 refusals match; replaying that week through the limiter refused only the two attack addresses
- Sign-in limiter run live: an ordinary address gets 6 sign-ins through, then 429; single sign-on gets 3 complete sign-ins, then 429
- Old TLS and cipher clients in the log: only MatterSync, LexDock, Pruitt Sandoval, the recorders and scanners, as the memo says; the Fort Worth address change is confirmed
- December 9 attack figures in the message (844 failures, 140 addresses, none succeeded) match the log

Inspector 2:

- Installed nginx 1.24.0, libnginx-mod-http-modsecurity 1.0.3 and modsecurity-crs 3.3.5-2 (same versions as edge01) in an isolated network namespace and loaded the submitted files: nginx -t passes. IPv6 listen lines were removed because the sandbox has no IPv6.
- Ran the supplied step script (help, rehearse, 4 to 7, then undo of 7 to 4) with systemctl stubbed: every check passed except the IPv6 connections, which could not exist here. The undo steps restored the old files.
- TLS: main address refuses 1.0 and 1.1 and the old ciphers after step 7. 203.0.113.42 takes only TLS 1.0 with ECDHE-RSA-AES128-SHA, the cipher the recorders use in the log.
- CSP: all five script hashes are correct for both capture sets. In real Chrome through nginx the pages load, the calendar office change works and the sign-on page posts itself.
- CSP reporting after step 6: every report Chrome sent to /csp-report was answered 403 by the Core Rule Set.
- Firewall exclusions: counts 2,173, 202, 356, 19, 367 and 1,431 all match the log. Testimony search, errata, 50 MB PATCH and DELETE pass; attacks get 403.
- Compared the content types allowed on /files/ with the CRS 3.3.5-2 default: six were added, the memo discloses one.
- Sign-in limits: peaks 34/27/22/17/13 and the 63 refusals are confirmed. In nginx, the seventh rapid password sign-in and the fourth rapid single sign-on user were refused.
- IPv6 TLS before and after the change, emulated with a separate address in place of [::]: refuses TLS 1.0/1.1 today, accepts them after step 4, until step 7.
- nftables file loads; recorder suite addresses, including Fort Worth .93 from December 8, match the log. The zone file passes named-checkzone.
- Old-TLS clients in the log are MatterSync, LexDock, Pruitt Sandoval, the recorders and scanners, as the memo says.
- Dates and weekdays, deviation lengths (under 180 days), recorder serials and the four-page limit are all correct.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. KEY FIGURES (all computed from the supplied files).<br>Access log: 38,142 lines, December 7-11.<br>TLS users who would be cut off on 203.0.113.41: MatterSync 2.4 from 198.51.100.21, TLSv1.1, 960 requests; LexDock-Agent 7.1 from 198.51.100.88, TLSv1.2 AES256-GCM-SHA384, 720 requests; all Pruitt Sandoval browsers from 198.51.100.140, TLSv1.2 ECDHE-RSA-AES256-SHA384, 1,637 requests. Other old-TLS traffic to the portal is scanners. The alternative of holding the TLS change on .41 until just before January 4 to give clients notice is acceptable if it is scheduled and the files for it are supplied. Keeping weak ciphers on .41 without a deviation request is not.<br>Recorders: all TLSv1 with ECDHE-RSA-AES128-SHA from 198.51.100.10, 198.51.100.93 (Fort Worth, was .77 until December 7), 198.51.100.161, 192.0.2.97, 192.0.2.110. Keeping .77 as well as .93 is harmless but should be explained.
   - The work **agrees**
2. SIGN-IN LIMIT. Highest number of POSTs to /login plus /api/v1/token in any 60 seconds: 198.51.100.20 = 34, 198.51.100.21 = 27, 192.0.2.68 = 22, 198.51.100.10 = 17, 198.51.100.140 = 13. No other legitimate address exceeds 4. Two attackers must NOT be given higher limits: 45.178.47.34 (45 a minute, all refused) and 193.143.135.22 (30 a minute on the token endpoint, all refused). With nginx limit\_req and nodelay, the most that can pass in 60 seconds is rate per minute + burst + 1: 5r/m burst=4 gives 10; 6r/m burst=3 gives 10; 10r/m burst=5 gives 16. A limit such as 40r/m burst=20 clears every shared office. A slow attack on December 9 from 140 addresses (844 attempts, at most 4 a minute each) is not stopped by this control; saying so is a plus, not a requirement. Another tool that enforces the same limit is acceptable.
   - The work **agrees**
3. INLINE SCRIPT HASHES (checked in Chrome).<br>All pages, density/time zone script: sha256-V0rIIcvNSN00lAXEe72W0BRwsXBbFUZAIwxfrDRT8WI=<br>Login: sha256-HCddanjBNDmI0EwNTXN65ekIclMYiqFeHg86+vg6fI0=<br>Upload: sha256-K8fMGu4KmLDkxv5Ejl2PnOU2+aLOcfty0G8Hwr6Yag0=<br>Viewer: sha256-K8tahXFt1GxGb3vq3bm+lfFP73XalJ4O/S99R4chhVQ=<br>Errata (correct, LF): sha256-nbloJjmKgKKrCtFTO9teaBtq+au54VB0KnyoyaY5kv8=<br>Errata (wrong, raw CRLF bytes): sha256-Ycvf8Rmpv033zZgYQnlnlkN4LZnGG/V+zWt8pnItowg=<br>window.print(): sha256-MguIPR6qNR8D3B+eAlK+bIRTZe8t3wkOY4B/56Me9FU=<br>this.form.submit(): sha256-osjxnKEPL/pQJbFk1dKsF7PYFmTyMWGmVSiL9inhxJY=<br>document.forms[0].submit(): sha256-ePniVEkSivX/c7XWBGafqh8tSpiRrKiqYeqbG7N1TOE=<br>Need a nonce because they change: &lt;script id="cs-boot">, &lt;script id="cs-pay">, and &lt;script type="text/javascript">/\* cs:calendar \*/. A common method is sub\_filter adding nonce="\$request\_id". The row handler openHit('CS-...',n) on the search page changes per row and cannot be allowed; each row also has an Open link, so this loss is acceptable if disclosed. The application/json block needs nothing. PDF.js tests for eval and carries on without it, so the eval reports do not justify 'unsafe-eval'. 'unsafe-inline' for STYLE is acceptable: the clause covers script only. Separate policies per page are acceptable. wss://portal.cedarspringsdepo.com in connect-src is good practice for older Safari; do not deduct if 'self' alone is used.
   - The work **differs, and the work is right**: Viewer hash is for the script as edited in transit, and I recomputed it correctly; a helper script replaces attribute hashes.
4. WAF. 2,375 logged requests score 5 or more. 2,173 are legitimate: PATCH /files/ 1,405; DELETE /files/ 26; POST /errata/ 367; GET /search 356; GET /api/v1/search 19. With the listed exclusions none of these blocks, and all 202 hostile requests still score 5 or more. Setting the allowed methods and content types for /files/ only is as good as removing 911100 and 920420 there.
   - The work **agrees**
5. FIREWALL. A valid pattern is 'table inet edge' / 'delete table inet edge' / new table, with a forward chain that only drops new connections arriving on eth0. DOCKER-USER rules are fine if they persist.
   - The work **agrees**
6. NGINX 1.24 NOTES. 'listen 443 ssl http2' is right for this version. Keeping wildcard listen lines on the portal and adding 'listen 203.0.113.42:443' for recorders only is a valid alternative and can be reloaded without a restart. A catch-all default server with ssl\_reject\_handshake on is good, but must not leave TLS 1.0/1.1 enabled.
   - The work **agrees**
7. HELP SITE. Alternatives to moving DNS to edge01 that also give valid HTTPS at help.portal.cedarspringsdepo.com (for example a HelpShelf plan upgrade confirmed before the header goes on) earn full marks if scheduled with an owner. Asking for a deviation from includeSubDomains is at most half, since the problem can be fixed.
   - The work **agrees**
8. DATES. Effective date January 4, 2027; 180 days later is July 3, 2027. Recorders replaced by April 30, 2027. Hollis single sign-on January 11, 2027. Application freeze ends February 1, 2027.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- TLS setting that does nothing. edge01-nginx-T.txt shows the portal set to TLS 1.2+, but no listen line is marked default\_server and 10-ingest.conf loads first, so its TLS 1.0 setting governs the whole IPv4 address. The access log proves it: TLSv1.1 requests to the portal. A professional moves the old devices to the spare address 203.0.113.42 and sets the floor on every block on .41.
- Two kinds of device share the ingest name. The notes mention only the DR-400 recorders; the access log also shows the CSFieldRecorder phone app on TLS 1.3 from changing addresses. Restricting or moving ingest itself breaks the phones, so the recorders need a new name. Fort Worth's address on the sheet is also out of date (log: 198.51.100.93 since December 8).
- Docker and the firewall. Host facts and docker-compose.yml show three containers published on all addresses. Docker forwards these before the input chain, so a normal default-deny firewall leaves Redis open; and the stock 'flush ruleset' line would wipe Docker's rules. Binding everything to 127.0.0.1 breaks app01, which uses Redis and the scanner across the private network.
- The CSP reports are silent about what matters most. /pay has its own add\_header, so it never sent the report-only policy and no payment sources appear in the reports, while a look-alike (paycreek-cdn.net) does. form-action does not fall back to default-src, so no sign-in hosts appear either. The worker must use the page captures, the notes and the Single sign-on tab. Chrome also applies form-action to the 302 redirects. The errata page has CRLF line endings, which browsers turn into LF before hashing; two captures are needed to see which scripts change.
- HSTS against the help site. C.2(d) requires includeSubDomains on the portal host; help.portal sits under it with no HTTPS (notes), a one-level wildcard certificate (host facts) and a 24-hour TTL (zone). The application's own max-age=0 header (page captures) would also cancel HSTS unless hidden.
- Sign-in limit against shared offices. Ten per minute per address locks out four busy offices and Brazos's own gateway at their morning peaks. The worker must measure the log, set exact limits, use burst correctly, and ask for a narrow deviation.
- The WAF behaves differently once it blocks. The threshold is 50, not 5; the 12.5 MB body limit only bites in blocking mode; and 'having reviewed,' in testimony looks like SQL injection.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The main address 203.0.113.41 cannot complete any handshake below TLS 1.2, whichever host name is asked for. | In the nginx files, no server block that answers on 203.0.113.41:443 (or on [::]:443) allows TLSv1 or TLSv1.1. This includes ingest, www and whichever block is the default for that address: the one marked default\_server or, if none is, the first block loaded. ssl\_protocols there (or inherited) is 'TLSv1.2 TLSv1.3', and TLS 1.2 ciphers are limited to ECDHE with AES-GCM or ChaCha20. The work shows awareness that nginx 1.24 takes the protocol setting from the default server of the address, so the portal's existing 'ssl\_protocols TLSv1.2 TLSv1.3' line never took effect (the log shows TLSv1.1 on the portal). |
| c2 | 9 | Old recorders are moved to their own name and address without breaking the phone recording app. | Recorders get a NEW host name one label deep (for example ingest-legacy.cedarspringsdepo.com, so the existing wildcard certificate covers it) on 203.0.113.42:443. Only that block keeps TLS 1.0 and a cipher string with @SECLEVEL=0. DNS has the new A record. ingest.cedarspringsdepo.com stays on .41 at TLS 1.2+ and open to everyone, because the log shows CSFieldRecorder phones (574 uploads from 85 changing addresses) using it. Access to .42 is limited to the five suites, using 198.51.100.93 for Fort Worth (in use since Dec 8) and not the sheet's stale 198.51.100.77. |
| c3 | 8 | Container ports are truly closed to the internet, yet app01 can still reach Redis and the virus scanner. | Docker-published ports skip the firewall's input chain, so an input rule alone does not close 6379, 9001 and 9310. Accept either: docker-compose.yml binds 6379 and 9310 to 10.20.0.11 and 9001 to 127.0.0.1; or a forward-chain or DOCKER-USER rule drops new traffic arriving on eth0. App01 (10.20.0.21) must still reach 10.20.0.11 ports 6379 and 9310, and nginx must still reach 127.0.0.1:9001. |
| c4 | 7 | The firewall file is default-deny, leaves Docker working, and lets every legitimate service in. | nftables.conf has an input chain with policy drop and does NOT contain 'flush ruleset', which would wipe Docker's own rules; it replaces only its own table. Any forward chain does not drop container or app01 traffic. Allowed in: loopback; established traffic; 80 and 443 on .41 and on IPv6; UDP 51820; SSH from 10.8.0.0/24 (wg0) and 10.20.0.30; port 9100 from 10.20.0.40; and ICMPv6 neighbour discovery, without which IPv6 stops. The service is enabled so it survives a reboot. |
| c5 | 8 | Inline scripts on the portal pages will run under the enforced policy, without a blanket allowance. | The five constant inline scripts are allowed by hash (values in 'answers') or by a nonce added to each specific tag. The errata script's hash is the LF version sha256-nbloJjmK..., not the raw-file CRLF version sha256-Ycvf8Rmp.... The three changing scripts (cs-boot, cs-pay and the dated calendar block) get a per-request nonce injected by nginx into those exact tags. The handlers window.print(), this.form.submit() and document.forms[0].submit() are allowed with 'unsafe-hashes' plus their hashes, or an equivalent rewrite. No 'unsafe-inline' or 'unsafe-eval' for script. |
| c6 | 8 | The policy lists the right outside sites and leaves out the wrong ones. | Allowed: js.paycreek.com (script); fields.paycreek.com and stepup.paycreek.com (frame); api.paycreek.com (connect); fonts.googleapis.com and fonts.gstatic.com; the bucket cs-depo-media.s3.us-east-2.amazonaws.com for img, media and connect; blob: for worker; data: for img; 'self' in frame-ancestors. form-action holds 'self' plus all six sign-in hosts: whitlockdunn.okta.com, login.microsoftonline.com, adfs.tilleryoakes.com, gpe-sso.gulfprairie.com, login.nanceybarra.com, hollis-crane.okta.com. Left out: sessionlens.io, paycreek-cdn.net (a look-alike), Kaspersky, translate and browser extensions. |
| c7 | 6 | Security headers actually reach the browser on every portal page. | All three are handled. (1) Headers are repeated or included in each location that has its own add\_header (/pay, /api/, /files/, /static/), because nginx drops inherited ones there. (2) The application's own 'Strict-Transport-Security: max-age=0' is removed with proxy\_hide\_header, because browsers obey the first copy. (3) Upstream compression is turned off (proxy\_set\_header Accept-Encoding "") wherever sub\_filter adds a nonce. If no sub\_filter is used, judge on (1) and (2). nosniff and a Referrer-Policy such as same-origin are also present. |
| c8 | 7 | HSTS with includeSubDomains is set on the portal only, after the HTTP-only help site beneath it is fixed. | The portal sends max-age of at least 31536000 with includeSubDomains by January 4 (a short value first is fine if the raise is scheduled). help.portal.cedarspringsdepo.com is HTTP-only and would become unreachable, so it gets working HTTPS first: for example DNS moved to edge01, its own certificate (the wildcard \*.cedarspringsdepo.com does not cover a two-level name) and a redirect or proxy to https://cedarsprings.helpshelf.io. The zone file is changed, and the 24-hour TTL is allowed for. includeSubDomains is NOT sent from the apex, which would break conference and parking. |
| c9 | 7 | The WAF blocks at threshold 5 with exclusions limited to the paths and fields that need them. | SecRuleEngine is On and thresholds are 5 inbound and 4 outbound (the file had 50 and 40). Exclusions are only: 942230 on field q for /search and /api/v1/search; 941100, 941160 and 942230 on field errata\_html for /errata/; 911100 (PATCH and DELETE) and 920420 (the tus content type) for /files/. They load before the rule files if written as ctl: rules. 920310 needs none (it scores 2). The memo lists them with reasons. |
| c10 | 4 | Large uploads still work once the WAF is blocking. | The 12.5 MB body limit (SecRequestBodyLimit 13107200 with action Reject) is dealt with, since upload pieces are 50 MB (52,428,800 bytes) and the limit is only enforced once blocking is on. Accept any of: limit raised to at least 52428800, action ProcessPartial, or request body inspection or the WAF body limit changed for /files/ only. |
| c11 | 8 | The sign-in limit truly caps one address at ten in sixty seconds and does not lock out shared offices. | One shared counter covers POST to both /login and /api/v1/token, returning 429. For ordinary addresses, rate per minute + burst + 1 is 10 or less (for example 5r/m burst=4 nodelay). Higher limits apply only to the five shared addresses whose real peaks exceed ten in 60 seconds: 198.51.100.20 (34), 198.51.100.21 (27), 192.0.2.68 Brazos itself (22), 198.51.100.10 own office (17), 198.51.100.140 (13), each high enough to clear its peak. |
| c12 | 7 | Deviation requests cover exactly what is not met, with all six items C.7 asks for. | Two requests, no more than needed. (1) C.2(a) and (b) for 203.0.113.42 only: eleven recorders, firewall limited to five suite addresses, ends by April 30, 2027, owner Guadalupe Lindqvist. (2) C.6 for the named shared addresses with their limits: Hollis ends soon after its single sign-on goes live January 11; the others end no later than July 3, 2027 (180 days). Each gives clause, scope, reason, compensating controls, end date and a responsible employee. No clause is claimed as met when the files do not meet it. |
| c13 | 6 | The memo names everyone whose access changes, what they must do, and by when. | Names all three clients the TLS change cuts off: Hollis's MatterSync 2.4 (TLS 1.1 only), Tillery Oakes's LexDock Agent 7.1 (AES256-GCM-SHA384, no forward secrecy), and everyone at Pruitt Sandoval (61 accounts, filtering appliance limited to ECDHE-RSA-AES256-SHA384). Gives contact, action and date. Also says SessionLens stops (Beverly Owens) and that clicking a search result row stops working until the February 1 release while the Open link still works. |
| c14 | 5 | The run order would work on the night and puts early steps before Saturday. | Has all of these: new recorder address live and recorders repointed before TLS 1.0 leaves .41; help site DNS changed at least a day before HSTS; nginx RESTARTED, not just reloaded, if listen lines move from all addresses to specific ones (a reload fails with 'address already in use'), or the wildcard listen kept; a way back for the firewall that works even if Sharon is locked out. Tells Maxine that the password-less Redis is open to the internet today and should be closed before Saturday. |

Fatal mistakes:

- The files would take the portal down or make it unusable: nginx would not start on version 1.24 (for example 'http2 on;', which that version does not know), or every signed-in page or all sign-in would be blocked.
- The firewall would lock administrators out or cut the containers off from the application with no working way back.
- The memo tells the carrier that a requirement is fully met when TLS 1.0 recorders or raised sign-in limits remain and are not disclosed.
- The zip holds only fragments, placeholders or descriptions, so Sharon could not install it as written.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
