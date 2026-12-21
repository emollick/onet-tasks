# Move an acquired company's domain onto our servers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Administrators](../README.md) › everyday assignment for O\*NET task 14736

> **O\*NET task:** Administer internet or intranet infrastructure, including Web, file, and mail servers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the DNS zone, web server redirects and mail routing files that move a newly acquired linen company's domain onto its parent company's servers. |
|:---|:---|
| Employer (invented) | Springwells Linen & Uniform Service, Detroit, MI |
| To hand over | Four server configuration files: DNS zone, nginx site file, Postfix address map, updated main.cf |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6.5, 6.5, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Anita Mendez, Manager, Infrastructure Services <amendez@springwellslinen.com>  
> **To:** Elijah Khoury, Web Administrator <ekhoury@springwellslinen.com>  
> **Date:** Monday, May 11, 2026, 9:12 AM  
> **Subject:** FW: ACQ-2026-02 Maumee Bend: domain cutover, Saturday, May 16
>
> Mr. Khoury,
>
> Please see Mr. Reed's message below. Kindly prepare the server files that bring maumeebendlinen.com onto our name, mail and web servers, following IS-214 and the integration worksheet.
>
> I require four plain text files, complete and ready to load:
>
> 1. `db.maumeebendlinen.com`, the zone file
> 2. `maumeebendlinen.com.conf`, the nginx configuration for web02
> 3. `virtual.d/maumeebendlinen.com`, the Postfix address map
> 4. `main.cf`, our current file with the domain added
>
> I have attached our current main.cf and the Lapeer Towel files from November, which show the customary layout. The certificate for maumeebendlinen.com, www and careers is already installed on web02 under the standard file names.
>
> Please let me have the files by noon on Thursday, May 14. I will load them myself at 6:00 AM on Saturday and change the delegation at the registrar once they are in place.
>
> Respectfully,  
> Anita Mendez
>
> ---
>
> **From:** Duane Reed, Director, Acquisition Integration <dreed@springwellslinen.com>  
> **To:** Anita Mendez  
> **Date:** Friday, May 8, 2026, 4:26 PM  
> **Subject:** ACQ-2026-02 Maumee Bend: domain cutover, Saturday, May 16
>
> Ms. Mendez,
>
> Revision 4 of the worksheet for Maumee Bend Towel & Linen is attached and has been approved by Mr. Rojas in Toledo and by Mr. Cooper for the web pages. I also attach the two exports from their present host, Buckeye Web Host: the DNS records and the mail accounts.
>
> All of the new Toledo mailboxes have been created and tested. Cutover remains set for the morning of Saturday, May 16. I would be grateful if your section would have the domain ready by then.
>
> Sincerely,  
> Duane Reed

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACQ-2026-02\_Integration\_Worksheet\_rev4.xlsx](inputs/ACQ-2026-02_Integration_Worksheet_rev4.xlsx) · Excel workbook, 14 KB
- [IS-214\_Hosting\_of\_Acquired\_Domains\_rev5.pdf](inputs/IS-214_Hosting_of_Acquired_Domains_rev5.pdf) · PDF, 7 KB
- [db.lapeertowel.com](inputs/db.lapeertowel.com) · COM file, 1 KB
- [lapeertowel.com.conf](inputs/lapeertowel.com.conf) · CONF file, 1 KB
- [main.cf](inputs/main.cf) · CF file, 2 KB
- [maumeebendlinen.com\_dns\_export.csv](inputs/maumeebendlinen.com_dns_export.csv) · CSV table, 2 KB
- [maumeebendlinen.com\_mail\_accounts.csv](inputs/maumeebendlinen.com_mail_accounts.csv) · CSV table, 5 KB
- [virtual\_lapeertowel.com](inputs/virtual_lapeertowel.com) · COM file, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [db.maumeebendlinen.com](output/db.maumeebendlinen.com) · COM file, 2 KB
- [main.cf](output/main.cf) · CF file, 2 KB
- [maumeebendlinen.com.conf](output/maumeebendlinen.com.conf) · CONF file, 6 KB
- [virtual.d/maumeebendlinen.com](output/virtual.d/maumeebendlinen.com) · COM file, 9 KB

Covering note. The graders had it too.

> Ms. Mendez,
>
> The four files for maumeebendlinen.com are complete and ready to load on Saturday. They follow IS-214 rev. 5 and worksheet rev. 4.
>
> **What I checked**
> - **nginx:** I ran the configuration on nginx 1.24 with a stand-in certificate. I requested every line of the Web tab on the bare domain and www, over http and https, and also tested careers. Every first answer was the listed destination or the 410.
> - **Address map:** It has 95 addresses. I compared it by script with the Mail tab and the Buckeye account export, and there were no differences. The closed addresses and their aliases, 13 in all, are left out and will be refused.
> - **Zone and `main.cf`:** I compared these with the sources, but had no BIND or Postfix here to test them. `acqload` will be their first syntax check.
>
> **Please note when loading**
> - The zone serial is 2026051601. If loading moves from Saturday, the serial and the date in `main.cf` should change to match.
> - In `main.cf` I also updated the "Last change" comment at the top. Otherwise only the two acquired-domain lists changed.
> - Some outside servers may keep using Buckeye's name servers for about two days after you change the delegation. Mail can still arrive in the old mailboxes during that time. Someone should check them through at least Monday, May 18, and again before the account closes on May 30.
>
> **One question for Mr. Reed**
> - Where should `/pay.php` and `/account/` send customers after September 30? Both go to the LinenTrack portal, which is needed only until then, and the worksheet names no later destination.
>
> **Changes due later**
>
> | Date | Change |
> |---|---|
> | May 23 | Raise the 300-second TTLs to 3600. |
> | After June 30 | Remove the three RouteTally names and its SPF include. SPF becomes `v=spf1 -all` and DMARC becomes `p=reject`. |
> | After September 30 | Remove `orders` and the Let's Encrypt CAA record, and redirect the two pages above. |
> | After December 31 | Remove `plantvpn` and `dosing`. |
> | After May 31, 2027 | Remove the Google verification record. |
>
> **One reading of the worksheet**
> - It allows a closing slash only for `/clean`, so I kept to that. Folder names typed without their slash, such as `/account` or `/news`, go to the Toledo page as "anything else".
>
> The files are in `output/`:
> - `db.maumeebendlinen.com`
> - `maumeebendlinen.com.conf`
> - `virtual.d/maumeebendlinen.com`
> - `main.cf`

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

- **Nothing**. All four files are complete and follow the company standard and the worksheet. Every mail address matched the source lists, sampled web redirects landed correctly in a live test, and the existing mail settings were otherwise untouched.
- **Nothing** (counts). All four files are complete and follow the company standard and the worksheet. The web redirects worked when tested, every kept mail address is covered, closed ones are left out, and only the needed lines changed in the existing mail file.
- **Nothing**. All four files are complete and follow the standard and worksheet. Every mail address matched the approved list, the web file loaded, and a sample of old web addresses went to the right place. She can load them as they are.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All four server files are complete and ready to load. The domain records, all 95 mail addresses and every web redirect match the company standard and the approved worksheet, and the files passed loading and redirect tests. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All four files follow the standard and worksheet exactly, including the awkward exceptions for aliases, groups, route renumbering, withdrawn documents and truck links. | Every redirect and all 95 mail addresses match the worksheet and standard when tested, including the awkward exceptions, so the files can be loaded as they stand. | All four files follow the hosting standard and worksheet exactly, including the easily missed exceptions, and the web configuration loads and redirects correctly when run. |
| What holds it back | It comes without a short handover note listing checks made or the later dates when records must be changed, though comments cover most of these. | No cover note points the manager to follow-up dates or small choices; these appear only as comments inside the files. | It comes without a short covering note on checks made or the dated follow-ups, though comments in the files cover most of that. |
| Why this grade | The web file loaded and every old address I tried went to the right place. Mail and name records match the instructions with no errors found. Most professionals would slip on at least one detail here. | All four files are complete and follow the company standard. I ran the web rules and checked every mail address without finding an error. Most professionals would miss at least one of the many small exceptions here. | The manager can load these files as they stand. Scattered traps, such as truck links, renumbered routes, closed mailboxes and the outside certificate issuer, are all handled correctly; most professionals would miss at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All four files match the approved worksheet and the company standard: every web page, mail address and name record goes where it should. They can be loaded as they are, and the message is honest about what was not tested.
- **Nothing** (counts). All four files are complete and match the approved worksheet and the company's hosting standard. Mail addresses, web redirects and domain records checked out, and the existing mail settings were otherwise left alone. They can be loaded on Saturday.
- **Nothing**. All four files are complete and match the company standard, the approved worksheet and the old host's records. The message says plainly what was not tested, and the loading tool checks those files anyway.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All four files are ready to load: the zone file passes a syntax check, every listed web address redirects correctly, and all 95 mail addresses match the worksheet. The covering message is accurate and flags later changes. Nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | All four files load cleanly and follow the standard and worksheet exactly, including the easily missed mail, certificate and redirect exceptions. | All four files match the worksheet and standard exactly, including the tricky aliases, groups, page redirects and kept services. | All four files match the standard and worksheet exactly, including the awkward exceptions for aliases, groups, routes, withdrawn documents and the truck short link. |
| What holds it back | The zone file and mail settings were not syntax-tested before hand-in, though the message says so openly. | The zone file and mail configuration were not syntax-tested before handover, though the message says so plainly. | The zone file and Postfix files were never run through a syntax checker, though the message says so openly. |
| Why this grade | The files can be loaded as they are. My checks of the zone, web redirects and address map found no errors, where most professionals would miss an exception or two. The note adds useful cutover warnings and later dates. | The files can be loaded as they stand. My checks of the addresses, web redirects and zone found no errors, where most professionals would miss a detail or two. The note also flags mail stragglers and later clean-up dates. | The files can be loaded as they stand, with no errors found across about 95 mail addresses and nearly 50 page redirects. The message adds useful warnings and dated follow-up changes that many professionals would leave out. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Zone file: named-checkzone (BIND 9.18) loads it as serial 2026051601. All records, TTLs, SPF, DMARC and CAA were compared with IS-214 section 4, the Services tab and the Buckeye DNS export, and all match. Retired names are absent.
- Address map: an expected map was built by script from the Mail tab, account export and IS-214 5.3-5.5. It has 95 addresses, the submission has 95, and there are no differences. The 13 closed addresses and aliases are absent.
- Address map: postmap built it without error with 95 keys. Multi-line groups (drivers, managers) and exceptions (emergency, route16, 2ndshift) look up correctly, and soilroom returns nothing.
- main.cf: the diff against the current file shows only the two acquired-domain lists and the 'Last change' comment changed. postconf parses both lists correctly.
- nginx: the configuration passes nginx -t on 1.24.
- nginx: 552 requests covered every Web tab line plus query strings, subpaths, /clean/, unknown categories and dead pages. They ran over http and https on the bare domain, www and careers. Every first answer was the right 301 destination or 410.
- message.md: the counts, dates, weekdays, later-change table and description of the main.cf changes were checked against the files and sources, and all are correct.
- Completeness: all four requested files are present, plain ASCII, correctly named and free of placeholders.

Inspector 2:

- Zone file: named-checkzone loads it cleanly. The SOA, NS, A, CNAME, MX, TTL, SPF, DMARC and CAA values match IS-214 section 4. The kept records match the Buckeye export, and every name marked Retire is absent.
- nginx: the file passes the syntax check on nginx 1.24 with a stand-in certificate and the Lapeer file loaded beside it.
- Redirects: 432 requests covered every Web tab line on the bare domain and www, over http and https, with extra query strings and deeper folder paths. All gave the listed destination, or 410, in a single hop.
- careers.maumeebendlinen.com: every path tried, over http and https, goes to /careers/toledo.
- Address map: rebuilt independently from the Mail tab, the account export and IS-214 section 5. It has 95 addresses with no differences, and the 13 closed addresses and aliases are absent.
- Address map: postmap builds it with 95 entries. Multi-line groups and two-mailbox addresses look up correctly, and the closed addresses tried (allstaff, qb) return nothing.
- main.cf: a diff against the current file shows only the two acquired-domain lists and the 'Last change' comment changed. postconf reads both lists correctly.
- Message: the counts, dates, weekdays, later-change table and the note on folder names without a slash agree with the files and the sources.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Zone basics: SOA ns1/hostmaster.springwellslinen.com with serial 2026051601 and timers 7200/1800/1209600/900; NS ns1 and ns2 at TTL 86400; apex A 203.0.113.40, www and careers CNAME to the apex, MX 10 mx1 and 20 mx2, all at TTL 300; everything else at 3600. External targets need trailing dots (the export omits them).
   - The work **agrees**
2. Zone policy records: SPF is exactly 'v=spf1 include:\_spf.routetally.net -all' (RouteTally is the only remaining sender); DMARC is p=quarantine with rua=mailto:dmarc@springwellslinen.com (p=none was the old value, p=reject is Lapeer's); CAA issue for both digicert.com and letsencrypt.org (LinenTrack renews orders. through Let's Encrypt).
   - The work **agrees**
3. Records kept with present values and commented with reference and end date: orders CNAME (S-04, 30 Sep 2026); rt1.\_domainkey, rt2.\_domainkey, em412 CNAMEs and the SPF include (S-05, 30 Jun 2026); plantvpn 192.0.2.77 (S-06) and dosing 192.0.2.78 (S-07), 31 Dec 2026; google-site-verification TXT (S-08, 31 May 2027). Left out: mail, webmail, cpanel, ftp, autodiscover, autoconfig, \_autodiscover.\_tcp, default.\_domainkey, phones, quotes, dev, MS= and facebook TXT.
   - The work **agrees**
4. Mail map has 95 addresses: all open mailboxes with their aliases, 5 groups plus hospitals@, and 4 role addresses. Exceptions: emergency@ to tol-dispatch and marcus.yang; jobs@ and careers@ to recruiting; safety@ and osha@ to safety and jorge.rojas; postmaster@, abuse@, hostmaster@ to hostmaster; webmaster@ to webmaster (all at springwellslinen.com).
   - The work **agrees**
5. Group expansion, each mailbox once: drivers@ = 15 mailboxes (tol-route601 to 613, tol-dispatch, marcus.yang); managers@ = 4 (jorge.rojas, kelly.mensah, marcus.yang, leilani.smith); healthcare@ and hospitals@ = 4 (tol-service, leilani.smith, tol-route604, tol-route607); plantfloor@ = 2 (tol-production, tol-maintenance); oncall@ = 3 (tol-maintenance, tol-dispatch, jorge.rojas). Expansion through old-domain addresses that resolves to the same sets also works.
   - The work **agrees**
6. Thirteen closed addresses must be absent so they are refused: soilroom, scanner, copier, voicemail, noreply, donotreply, training, test, test1, quickbooks, qb, allstaff, everyone. No catch-all @maumeebendlinen.com entry.
   - The work **agrees**
7. nginx: apex and www on 80 and 443 give a single-hop 301 to every Web tab destination with no old query string carried over; products.php is chosen by cat (1 to 12, so cat=1 must not catch 10 to 12, and &page= is ignored), otherwise /rental; services.php by id, otherwise /industries; /clean and /clean/ both go to /contact/toledo?src=truck; 410 for W-9.pdf and Price List 2019 and 2023; file names with spaces match; all else to /locations/toledo. careers. host sends every path to /careers/toledo.
   - The work **agrees**
8. main.cf: only two settings change. maumeebendlinen.com is added to virtual\_alias\_domains and hash:/etc/postfix/virtual.d/maumeebendlinen.com to virtual\_alias\_maps, keeping bluewatercoverall.com and lapeertowel.com; the domain is not put in mydestination or relay\_domains.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
