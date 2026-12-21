# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## site\_settings.json

[Open the file](output/site_settings.json) · JSON data, 1 KB

```
{
  "default_language": "en",
  "form_token": "on_submit",
  "partner_codes": ["LIB26", "PARKS26"],
  "publish_hook": {
    "address": "http://127.0.0.1:8088",
    "request": "PURGE {path}*"
  }
}
```

## stillroom.ini

[Open the file](output/stillroom.ini) · INI file, 2 KB

```
; Stillroom 2.4.1
; Nokomis School of Handcraft, registration site
; Acceptance settings, Schedule NSH-HRS-2026-09. Install as /etc/stillroom/stillroom.ini
; or wherever the systemd unit points.
;
; Goes together with site_settings.json, form_token = on_submit. Do not run one
; without the other: with form_token = inline, visitors are sent each other's
; form tokens and cannot register.
;
; After any change to this file: stop Stillroom, delete pages.db, pages.db-wal
; and pages.db-shm in /var/lib/stillroom, start Stillroom.

[server]
listen = 127.0.0.1:8088
origin = http://127.0.0.1:8000
workers = 4
origin_timeout = 30

[cache]
; One store for all four workers. With store = memory each worker fetches its
; own copy and the application receives well over 800 requests in the first minute.
store = shared
store_path = /var/lib/stillroom/pages.db
max_entries = 5000
; Pages not covered by a rule below follow the application's own header.
default_ttl = 0
; grace and ttl_jitter both add to the age of a page. Seats left are already up
; to 15 seconds old when the page is made: 42 + 15 = 57 of the 60 seconds allowed.
grace = 0
ttl_jitter = 0
negative_ttl = 42
; Has no effect with store = shared in 2.4.1 (requirement A9). Left at the
; maker's value for the day it is corrected.
stale_if_error = 1800
; A page that sets a cookie is never stored.
strip_set_cookie = no
; Browsers ask every time. The application's own headers let a browser keep an
; information page for an hour and a studio page for ten minutes.
browser_ttl = 0

[key]
languages = en, es, so, hmn
; Hmong phones and browsers also send mww and hnj.
language_aliases = mww:hmn, hnj:hmn
forward_language = normalized
; Chosen language, member price, number in the basket.
cookies = nsh_lang, nsh_tier, nsh_cart
; The built-in list is off because it drops ref, which carries the partner price.
builtin_ignore_query = no
ignore_query = utm_*, gclid, fbclid, msclkid, mc_cid, mc_eid

[bypass]
paths = /cart*, /checkout*, /account*, /register*, /api/*, /_staff/*
; Signed-in visitors always go to the application; their pages are never stored.
cookies = nsh_auth

; Every page that shows seats: 42 seconds.
[rule:/]
ttl = 42

[rule:/classes*]
ttl = 42

[rule:/studios/*]
ttl = 42

; Information pages: 90 seconds, inside the two minutes allowed for corrections
; even if the publish hook does not arrive.
[rule:/visit]
ttl = 90

[rule:/policies]
ttl = 90

[rule:/scholarships]
ttl = 90

[rule:/about]
ttl = 90

[rule:/gift-certificates]
ttl = 90
```

## stillroom\_board\_report.docx

[Open the file](output/stillroom_board_report.docx) · Word document, 41 KB

Report to the Board of Nokomis School of Handcraft, for its meeting of Thursday, October 22, 2026  
Minh Gilbert, Web Administrator, Headrace Registration Services. Schedule of Acceptance NSH-HRS-2026-09.

#### 1. Recommendation

**Headrace recommends that Stillroom be in service when the winter catalogue opens on November 10, with the settings we enclose, provided the Board grants the three waivers below and approves the licence.**

Stillroom keeps a copy of each page for a short time, so that repeat views do not each make work for the registration application. In the first minute after the opening on August 11, the site was sent 2,836 requests. The old server began refusing visitors at about 520 a minute. The present server has been tried up to 900. With Stillroom in front, 775 requests reached the application when we replayed that morning, and 769 when we replayed it at true speed.

Stillroom meets eight of the eleven requirements. It does not meet A4 (language), A7 (registration) or A9 (application outage), and we found no settings that meet all eleven. The first two shortfalls would touch about 21 visitors on a morning like August 11. The third matters only if the application itself fails, and then leaves visitors as they are today, with an error page.

**The settings Quarry Hill sent on September 29 should not be used.** They meet two of the eleven requirements. Section 5 explains.

#### 2. What the Board is asked to decide

|     | **Decision**                                                              | **Effect**                                                                                                                            |
|-----|---------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| 1   | Waive **A9** until Quarry Hill supplies a corrected version of Stillroom. | If the application stops, pages stay readable for about 40 seconds (90 for the information pages), not 15 minutes.                    |
| 2   | Waive **A4** for visitors whose browser lists its languages out of order. | About 14 visitors see English at first in place of Spanish, Somali or Hmong. The language links at the foot of the page put it right. |
| 3   | Waive **A7** for visitors whose browser does not run JavaScript.          | About 7 visitors, of whom perhaps one would try to register, must telephone the registrar's desk.                                     |
| 4   | Approve the Stillroom site licence, \$1,140 a year.                       | The test copy may not be used for the live site.                                                                                      |

If the Board declines any of the waivers, Stillroom does not satisfy the Schedule and should not go into service. The catalogue would then open on the new server alone. It has been tried to 900 requests a minute. August brought 2,836, some of them people trying again after a refusal. We would expect visitors to be refused once more.

#### 3. Result for each requirement

| **No.** | **Requirement**                      | **Result**  | **What we found with the enclosed settings**                                                                                                                                                                       |
|---------|--------------------------------------|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A1      | Privacy                              | **Met**     | No visitor was shown another's member number, basket or sign-in. Pages of signed-in members are never stored.                                                                                                      |
| A2      | Seats left, within 60 seconds        | **Met**     | The oldest figure we could produce was 57 seconds old, on any page that shows seats. It would pass 60 if the application took more than 3 seconds to answer.                                                       |
| A3      | Load, 800 requests a minute or fewer | **Met**     | 775 in the busiest minute; 769 at true speed. See section 6 for the winter catalogue.                                                                                                                              |
| A4      | Language                             | **Not met** | Correct for all but about 14 of 2,420 visitors. Waiver asked.                                                                                                                                                      |
| A5      | Price                                | **Met**     | Standard, member and partner prices were correct on every page.                                                                                                                                                    |
| A6      | Opening                              | **Met**     | Pages said "not open" or "not found" for at most 42 seconds after 10:00. Nothing was wrong from 10:01.                                                                                                             |
| A7      | Registration                         | **Not met** | New and returning visitors could register, signed in or not. Visitors without JavaScript could not. Waiver asked.                                                                                                  |
| A8      | Corrections within two minutes       | **Met**     | Notices and cancellations reached every visitor in time, including those who had the page open earlier.                                                                                                            |
| A9      | Application outage, 15 minutes       | **Not met** | Pages lasted about 40 seconds. Waiver asked.                                                                                                                                                                       |
| A10     | Continuity                           | **Met**     | We stopped each Stillroom process in turn. A visitor whose page was in that process's hands had to ask again, or wait up to 13 seconds; everyone else was served as usual. To be checked again on the live server. |
| A11     | Fit                                  | **Met**     | Runs on the present server as it stands. Only the licence has to be bought.                                                                                                                                        |

#### 4. The three waivers

##### A9: when the application stops answering

**What visitors would see.** The class list and class pages could be read for about 40 seconds. After that they would see an error page until the application was working again. That is what happens today at once. No one can register during such a failure, with or without Stillroom.

**How many.** Everyone on the site at the time: 123 people in an ordinary quarter of an hour in the August log, and 1,860 in the quarter hour from 10:00.

**Why it cannot be avoided by settings.** Four Stillroom processes must share one set of copies, or the load on the application rises to about 1,300 requests a minute and A3 fails. In this version the shared set deletes a copy as soon as its time is up, so nothing is left to show. A single process would keep most pages up, but if that process stopped the whole site would go down, registration included, and A10 would fail. We judge that the worse risk on opening morning. The fault lies in Stillroom's program, and Quarry Hill could correct it after the opening; we suggest the waiver end when they do.

**Suggested resolution.** That requirement A9 be waived for Stillroom 2.4.1, until Quarry Hill supplies a version that meets it and Headrace has tested it.

##### A4: languages listed out of order

**What visitors would see.** A browser tells the site which languages its owner reads and which is preferred. A few list English first but mark another language as preferred. The site reads the mark; Stillroom reads only the order. These visitors get English until they choose their language at the foot of the page. After that every page is right, for a year.

**How many.** 14 of 2,420 visitors on August 11: eight Somali, three Spanish, three Hmong. Meeting A4 in full would double the load on the application, to 1,661 requests in the busiest minute.

**Suggested resolution.** That requirement A4 be waived for visitors whose browser lists a language before one it ranks higher, so long as the language links on every page put it right.

##### A7: browsers without JavaScript

**What visitors would see.** The class page as usual, with a line asking them to call the registrar's desk. If they press Register all the same, they are told the form has expired. In the replica that line is in English whatever the language of the page, and gives no telephone number; we will check the live page.

**Why it cannot be avoided by settings.** At present the site puts a code for each visitor into the class page, so the page cannot be shared. We have to move that code to the moment Register is pressed, which needs JavaScript. Keeping the present method would send about 1,900 requests to the application in the busiest minute. The new method has run on two other Headrace sites since spring.

**How many.** Headrace counted 7 such visitors in 2,310 in July. That is about 7 on a morning like August 11, when one visitor in eleven tried to register.

**Suggested resolution.** That requirement A7 be waived for visitors whose browser does not run JavaScript, who may register by telephone.

#### 5. Quarry Hill's settings

Quarry Hill reported 455 requests in the busiest minute. We found the same, but only with one Stillroom process; with the four they propose it was 816 to 848. The letter does not mention the more serious faults. In our replay of August 11 their settings:

- showed another person's member number to 264 visitors;

- showed the wrong price to 733 visitors;

- told 889 visitors, after 10:01, that a class was missing or registration had not opened;

- refused 168 of 268 registrations.

Every one of these is cured by the enclosed settings. The software is the same.

#### 6. What remains uncertain

**The margin is narrow, and winter is larger.** A3 is set on the August traffic. With 168 classes instead of 140, we estimate 833 to 852 requests in the first minute: above 800, below the 900 the server has been shown to hold. Headrace should try the server beyond 900, with Stillroom running, before November 2.

**What the tests could not include.** We used the site replica, as the Schedule requires. The web server in front of Stillroom, the way the live server starts and restarts programs, and the small script that runs when a visitor presses Register were not part of it. Each needs a check at installation.

**The clock on the pages.** This does not concern Stillroom. In the replica, the line "Seats as of" will read one hour fast once daylight saving time ends on November 1. If the live site does the same, the line would read 11:00 when the catalogue opens at 10:00. Correcting it means a change to the site's program, which the Schedule does not allow before the opening unless the School agrees. Headrace will confirm whether the live site is affected; the Board may wish to say now that it would agree.

#### 7. If the Board agrees

| **By**                  | **Step**                                                                                                                    | **Who**                    |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------|----------------------------|
| October 22              | Waivers and licence decided; Quarry Hill then told of the outcome                                                           | Board, School              |
| October 30              | Licence bought; settings and Stillroom installed; a registration made in an ordinary browser; server tried beyond 900       | School (licence), Headrace |
| November 2              | No further changes to the site                                                                                              | Headrace, School           |
| November 10, 10:00 a.m. | Winter catalogue opens. Stillroom can be taken out of the path with one line in the web server's settings if it misbehaves. | Headrace                   |

## stillroom\_test\_record.xlsx

[Open the file](output/stillroom_test_record.xlsx) · Excel workbook, 28 KB

**Sheet: Results**

| Stillroom 2.4.1: result for each requirement |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Schedule of Acceptance NSH-HRS-2026-09. "Proposed" is the stillroom.ini and site\_settings.json handed over with this workbook. "Quarry Hill" is the stillroom.ini of 29 September with the site settings then in force, and four workers. Both were put through the same tests; the test numbers refer to … |   |   |   |   |   |   |   |
| No. | Subject | Requirement (shortened) | Proposed | What was found | Tests | Quarry Hill | What was found |
| A1 | Privacy | No visitor is shown anything that belongs to another visitor | Met | No member number, basket or form token of another visitor on any page. | R1, C1, C2, C3, H1 | Not met | Members' pages, baskets and form tokens are stored and sent to others. The bypass list names cookies this site does not use. |
| A2 | Seats left | A seats-left figure is no more than 60 seconds behind the registration records when the page is opened | Met | Oldest figure 57 s on the test clock at the worst moment (C5), 57 s in the live replay. Holds while the application makes a page in 3 s or less. | R2, C4, C5, H2 | Not met | Oldest 1198 s, on a studio page. |
| A3 | Load | Opening log at recorded times: no more than 800 requests to the application in any clock minute | Met | 775 on the test clock, 769 in the live replay, token requests included. | R3, H3 | Not met | 816 to 848 with 4 workers; 455 with 1 worker. |
| A4 | Language | Every visitor gets the language the site would have chosen | Not met | 3 of the 65 language headers in the log put English first but rank it below another language. Stillroom reads the order, the site reads the ranking. 14 visitors in the log. Right for everyone who picks a language in the page footer. | R4, C6, C7, H4 | Not met | The footer choice and the Hmong codes mww and hnj are not told apart, so pages are mixed. |
| A5 | Price | Every visitor sees the price that applies to that visitor | Met | Standard, member and partner prices right in every case. | R5, C8, H5 | Not met | nsh\_tier is not in the key and ref is dropped from it, so prices are mixed. |
| A6 | Opening | From 10:01:00 no visitor is told a class is missing or registration has not opened | Met | Last wrong page at 10:00:23 on the test clock. | R6, C9, C10, H6 | Not met | "Not found" is kept for 600 s and "opens at 10:00" for up to 600 s. |
| A7 | Registration | A visitor can complete a registration starting from a class page | Not met | Met for new and returning visitors, signed in or not. Not met for a browser without JavaScript, because the form token has to be fetched by the page script. | R7, C11, C12, H7 | Not met | Visitors are sent another visitor's form token and the form is refused. |
| A8 | Corrections | Two minutes after a change every visitor who opens an affected page sees it | Met | Every visitor sees the change within two minutes, even if the publish hook is lost. | C13, C14, C15, L7 | Not met | The hook clears one English entry in one worker. Browsers may keep /visit for an hour. |
| A9 | Application outage | Pages visitors have been using stay available for at least 15 minutes | Not met | Pages last until their 42 seconds are up, then errors. The shared store deletes a page once lifetime and grace are over (store.py, SharedStore.get), so stale\_if\_error never applies. | O1, L8, L9 | Not met | Mostly served: 367 of 3086 requests refused in the 10:05 case. |
| A10 | Continuity | If any one Stillroom process stops, visitors continue to be served | Met | Workers killed one at a time, then the parent: visitors still served. A request in the killed worker's hands is lost, and others wanting the same page may wait 10 s (L5). Not tried under systemd. | L3, L4, L5 | Met | As for the proposed settings. |
| A11 | Fit | Runs on the present server with no other software to buy or install | Met | Python 3.11 only. A production licence is needed. | L1, L2 | Met | As for the proposed settings. |
| How the tests were made |   |   |   |   |   |   |   |
| Site: the replica supplied by Headrace, fall catalogue, 140 classes. Traffic: opening\_2026-08-11.log.gz, 20,600 requests, 9:30 to 10:45 a.m. The live site was not touched. |   |   |   |   |   |   |   |
| Python 3.11. Stillroom and the replica were run as supplied, with no change to their code. R, C and O tests run Stillroom engines on a test clock. L and H tests run "stillroom serve" with its worker processes, over HTTP. |   |   |   |   |   |   |   |
| Each registration in the log is sent as one token request and one form, because the proposed settings fetch the token on submit. Both count towards A3. |   |   |   |   |   |   |   |
| Not in the tests: nginx, systemd, the live server's hardware, and the page script that fetches the token (its work is imitated). The log holds only what browsers asked for on 11 August, when 8,264 requests were refused; on a working site people would click differently. |   |   |   |   |   |   |   |

**Sheet: Tests**

| Record of tests |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Proposed settings: 38 tests, 31 passed, 7 failed. Quarry Hill's settings of 29 September (numbers beginning Q-): 31 tests, 5 passed, 26 failed. R = whole log on a test clock, C = staged case, O = outage on a test clock, L = real processes, H = whole log over HTTP in real time. Filter on any column. |   |   |   |   |   |   |   |
| Test | Req. | Settings | What was done | Expected | Observed | Result | Script |
| R1 | A1 | Proposed | Opening log: pages with another visitor's member number, basket or form token | 0 pages | member number on 0 pages (0 visitors), basket on 0, form token on 0; 0 more pages left out the visitor's own number or basket | Pass | test\_replay.py |
| C1 | A1 | Proposed | Member M-1001 with 2 classes in the basket opens each of 17 pages; four other visitors open the same page straight after | 0 of 68 visits show M-1001 or the basket | 0 of 68 visits | Pass | test\_cases.py |
| C2 | A1 | Proposed | Two visitors open one class page; compare the form tokens they are sent | no token shared | no token in the page | Pass | test\_cases.py |
| C3 | A1 | Proposed | A member opens 13 pages, signs out, and opens them again in the same browser | 0 pages still show the member number | 0 pages | Pass | test\_cases.py |
| H1 | A1 | Proposed | The whole log played over HTTP at its recorded times, 75 minutes, through four worker processes; member number and basket on every page compared | 0 pages wrong | 0 pages wrong | Pass | live\_replay.py |
| R2 | A2 | Proposed | Opening log: age of every seats-left figure | 60 seconds or less | oldest 56.2 s; 0 pages over 60 s | Pass | test\_replay.py |
| C4 | A2 | Proposed | Eight pages that show seats, opened every few seconds for 30 minutes by new visitors and by one returning browser | no figure older than 60 s | oldest 54 s, on /; oldest of home 54, class list 54, studio 54, class 54 | Pass | test\_cases.py |
| C5 | A2 | Proposed | Quiet hours: one page view, then nobody for 1 to 400 seconds, then a visitor | no figure older than 60 s | oldest 57 s, on / | Pass | test\_cases.py |
| H2 | A2 | Proposed | The whole log played over HTTP at its recorded times, 75 minutes, through four worker processes; age of every seats-left figure | 60 s or less | oldest 56.9 s; 0 over 60 s | Pass | live\_replay.py |
| R3 | A3 | Proposed | Opening log: requests reaching the application in the busiest clock minute | 800 or fewer | 775 in the minute from 10:00; 8986 over the log, 268 of them token requests | Pass | test\_replay.py |
| H3 | A3 | Proposed | The whole log played over HTTP at its recorded times, 75 minutes, through four worker processes; requests counted by the application | 800 or fewer in any clock minute | 769 in the minute from 10:00; 8975 in all | Pass | live\_replay.py |
| R4 | A4 | Proposed | Opening log: language of every page | 0 pages in the wrong language | 95 pages, 14 visitors | Fail | test\_replay.py |
| C6 | A4 | Proposed | All 65 language headers in the log, on 4 pages in 6 random orders, with no language chosen on the site | 0 visits in the wrong language | 72 of 1560 visits, from 3 of the 65 headers | Fail | test\_cases.py |
| C7 | A4 | Proposed | All 65 language headers in the log, on 4 pages in 6 random orders, with each language chosen in the page footer | 0 visits in the wrong language | 0 of 6240 visits, from 0 of the 65 headers | Pass | test\_cases.py |
| H4 | A4 | Proposed | The whole log played over HTTP at its recorded times, 75 minutes, through four worker processes; language of every page | 0 pages wrong | 95 pages wrong | Fail | live\_replay.py |
| R5 | A5 | Proposed | Opening log: price on every page | 0 pages with the wrong price | 0 pages, 0 visitors | Pass | test\_replay.py |
| C8 | A5 | Proposed | Standard, member and partner visitors (6 kinds of link, with and without membership) on 4 pages, in 20 random orders | 0 visits with the wrong price | 0 of 960 visits | Pass | test\_cases.py |
| H5 | A5 | Proposed | The whole log played over HTTP at its recorded times, 75 minutes, through four worker processes; price on every page | 0 pages wrong | 0 pages wrong | Pass | live\_replay.py |
| R6 | A6 | Proposed | Opening log from 10:01:00: pages saying missing or not open | 0 pages | 0 pages, 0 visitors | Pass | test\_replay.py |
| C9 | A6 | Proposed | Seven pages opened every second from 9:45:00 to 10:15:00 in four languages, by browsers that had them open before | nothing missing or not open from 10:01:00 | last wrong page at 10:00:23, on / | Pass | test\_cases.py |
| C10 | A6 | Proposed | Same pages opened at 9:59:59 and next at exactly 10:01:00 | 0 pages wrong | 0 of 7 pages | Pass | test\_cases.py |
| H6 | A6 | Proposed | The whole log played over HTTP at its recorded times, 75 minutes, through four worker processes; pages from 10:01:00 saying missing or not open | 0 pages | 0 pages. (114 requests were for four class numbers that are not in the catalogue; the site itself answers 404.) | Pass | live\_replay.py |
| R7 | A7 | Proposed | Opening log: the 268 registrations sent, each with a token as the settings require | 268 accepted | 268 answered 303 | Pass | test\_replay.py |
| C11 | A7 | Proposed | Registration from a class page: new or returning, signed in or not, basket or none, page already stored or not, four languages | 64 of 64 accepted | 64 of 64 accepted | Pass | test\_cases.py |
| C12 | A7 | Proposed | Registration from a browser without JavaScript, after others have opened the page | accepted | form refused (403). The page says: "To register without JavaScript, call the registrar's desk." | Fail | test\_cases.py |
| H7 | A7 | Proposed | The whole log played over HTTP at its recorded times, 75 minutes, through four worker processes; 268 registrations | 268 accepted | 268 accepted; 0 requests of any kind failed. Median answer 6 ms, slowest 0.5 s | Pass | live\_replay.py |
| C13 | A8 | Proposed | Notice posted on /visit, publish hook delivered. 16 visitors had opened it up to 2 minutes before; all open it again 2 minutes after | 64 of 64 visits see the notice | 64 of 64 visits | Pass | test\_cases.py |
| C14 | A8 | Proposed | Notice posted on /visit, publish hook lost. 16 visitors had opened it up to 2 minutes before; all open it again 2 minutes after | 64 of 64 visits see the notice | 64 of 64 visits | Pass | test\_cases.py |
| C15 | A8 | Proposed | Class 3143 cancelled. 12 visitors had its class page, list, studio page and home page open; all open them again 2 minutes after | 144 of 144 visits show the cancellation | 144 of 144 visits | Pass | test\_cases.py |
| L7 | A8 | Proposed | Notice posted through the site, which sends its own hook to Stillroom over HTTP; 12 kinds of visitor open /visit straight after | 12 of 12 see it (two minutes are allowed) | 12 of 12 visits | Pass | test\_live.py |
| O1 | A9 | Proposed | Application answers 503 for 15 minutes from 10:05, 10:15 and 10:30 in the opening log; requests for home, class list and class pages that visitors had been using | all still served | 10:05: 2959 of 3097 refused, last page served 39 s after the failure; 10:15: 746 of 754 refused, last page served 36 s after the failure; 10:30: 688 of 693 refused, last page served 24 s after the failure | Fail | test\_outage.py |
| L8 | A9 | Proposed | Application process stopped; a visitor opens one class page once a second for 75 seconds | page still served | 42 of 75 served; first refused after 42 s | Fail | test\_live.py |
| L9 | A9 | Proposed | Application process hanging; a visitor opens one class page once a second for 75 seconds | page still served | 42 of 44 served; first refused after 42 s, after a wait of 30 s | Fail | test\_live.py |
| L3 | A10 | Proposed | Each of the 4 workers killed in turn (SIGKILL), 3 seconds apart, with 12 visitors busy | visitors go on being served; each worker replaced | 1 of 1717 requests cut off (those in the killed worker's hands); longest answer 0.2 s; 4 new workers | Pass | test\_live.py |
| L4 | A10 | Proposed | The parent process killed (SIGKILL) | visitors go on being served | 0 of 816 requests failed; 4 workers still answering, but none would now be replaced | Pass | test\_live.py |
| L5 | A10 | Proposed | Worker killed while it is fetching a page (application slowed to 3 s); six more visitors ask for the same page | others served | 5 of 7 served, 2 cut off with the worker; longest wait 13 s (in the shared store a lost fetch blocks its page for 10 s) | Pass | test\_live.py |
| L1 | A11 | Proposed | Installation check and check-config on Python 3.11.18; list every package Stillroom imports | both succeed; nothing beyond Python itself | 14 checks, 0 failed; configuration is valid; other packages: none | Pass | test\_live.py |
| L2 | A11 | Proposed | Stillroom started 10 times on an empty store, with visitors arriving at once | 4 workers each time, no refused request | 4 workers each time, 0 refused; 111 MB of memory for all five processes | Pass | test\_live.py |
| Q-R1 | A1 | Quarry Hill | Opening log: pages with another visitor's member number, basket or form token | 0 pages | member number on 357 pages (264 visitors), basket on 107, form token on 2427; 574 more pages left out the visitor's own number or basket | Fail | test\_replay.py |
| Q-C1 | A1 | Quarry Hill | Member M-1001 with 2 classes in the basket opens each of 17 pages; four other visitors open the same page straight after | 0 of 68 visits show M-1001 or the basket | 41 of 68 visits | Fail | test\_cases.py |
| Q-C2 | A1 | Quarry Hill | Two visitors open one class page; compare the form tokens they are sent | no token shared | second visitor was sent the first visitor's token | Fail | test\_cases.py |
| Q-C3 | A1 | Quarry Hill | A member opens 13 pages, signs out, and opens them again in the same browser | 0 pages still show the member number | 1 pages | Fail | test\_cases.py |
| Q-R2 | A2 | Quarry Hill | Opening log: age of every seats-left figure | 60 seconds or less | oldest 563.9 s; 3051 pages over 60 s | Fail | test\_replay.py |
| Q-C4 | A2 | Quarry Hill | Eight pages that show seats, opened every few seconds for 30 minutes by new visitors and by one returning browser | no figure older than 60 s | oldest 1198 s, on /studios/forge; oldest of home 378, class list 178, studio 1198, class 198 | Fail | test\_cases.py |
| Q-C5 | A2 | Quarry Hill | Quiet hours: one page view, then nobody for 1 to 400 seconds, then a visitor | no figure older than 60 s | oldest 415 s, on /studios/forge | Fail | test\_cases.py |
| Q-R3 | A3 | Quarry Hill | Opening log: requests reaching the application in the busiest clock minute | 800 or fewer | 816 to 848 in the minute from 10:00; 7459 over the log, 0 of them token requests | Fail | test\_replay.py |
| Q-R4 | A4 | Quarry Hill | Opening log: language of every page | 0 pages in the wrong language | 877 pages, 443 visitors | Fail | test\_replay.py |
| Q-C6 | A4 | Quarry Hill | All 65 language headers in the log, on 4 pages in 6 random orders, with no language chosen on the site | 0 visits in the wrong language | 279 of 1560 visits, from 47 of the 65 headers | Fail | test\_cases.py |
| Q-C7 | A4 | Quarry Hill | All 65 language headers in the log, on 4 pages in 6 random orders, with each language chosen in the page footer | 0 visits in the wrong language | 4448 of 6240 visits, from 65 of the 65 headers | Fail | test\_cases.py |
| Q-R5 | A5 | Quarry Hill | Opening log: price on every page | 0 pages with the wrong price | 1484 pages, 733 visitors | Fail | test\_replay.py |
| Q-C8 | A5 | Quarry Hill | Standard, member and partner visitors (6 kinds of link, with and without membership) on 4 pages, in 20 random orders | 0 visits with the wrong price | 383 of 960 visits | Fail | test\_cases.py |
| Q-R6 | A6 | Quarry Hill | Opening log from 10:01:00: pages saying missing or not open | 0 pages | 1990 pages, 889 visitors | Fail | test\_replay.py |
| Q-C9 | A6 | Quarry Hill | Seven pages opened every second from 9:45:00 to 10:15:00 in four languages, by browsers that had them open before | nothing missing or not open from 10:01:00 | last wrong page at 10:14:59, on /studios/kitchen | Fail | test\_cases.py |
| Q-C10 | A6 | Quarry Hill | Same pages opened at 9:59:59 and next at exactly 10:01:00 | 0 pages wrong | 4 of 7 pages | Fail | test\_cases.py |
| Q-R7 | A7 | Quarry Hill | Opening log: the 268 registrations sent, each with a token as the settings require | 268 accepted | 100 answered 303; 168 answered 403 | Fail | test\_replay.py |
| Q-C11 | A7 | Quarry Hill | Registration from a class page: new or returning, signed in or not, basket or none, page already stored or not, four languages | 64 of 64 accepted | 32 of 64 accepted | Fail | test\_cases.py |
| Q-C12 | A7 | Quarry Hill | Registration from a browser without JavaScript, after others have opened the page | accepted | form refused (403). No notice on the page. | Fail | test\_cases.py |

… (12 more rows in the original file)

**Sheet: Load by minute**

| Requests to the application, minute by minute (A3) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 11 August log, 9:30 to 10:45 a.m. Without Stillroom every request goes to the application. The Quarry Hill column is one of ten runs with four workers (range of the busiest minute 816 to 848). |   |   |   |   |   |   |
| Minute from | In the log | Refused on 11 August | Proposed, test clock (R3) | Proposed, live replay (H3) | Quarry Hill, test clock (Q-R3) | Limit |
| 9:30 | 20 | 0 | 16 | 16 | 19 | 800 |
| 9:31 | 42 | 0 | 38 | 38 | 38 | 800 |
| 9:32 | 66 | 0 | 51 | 51 | 49 | 800 |
| 9:33 | 58 | 0 | 43 | 43 | 39 | 800 |
| 9:34 | 61 | 0 | 46 | 46 | 49 | 800 |
| 9:35 | 90 | 0 | 64 | 64 | 53 | 800 |
| 9:36 | 111 | 0 | 77 | 77 | 73 | 800 |
| 9:37 | 101 | 0 | 63 | 63 | 54 | 800 |
| 9:38 | 91 | 0 | 69 | 69 | 46 | 800 |
| 9:39 | 109 | 0 | 77 | 77 | 56 | 800 |
| 9:40 | 118 | 0 | 83 | 83 | 59 | 800 |
| 9:41 | 87 | 0 | 57 | 57 | 39 | 800 |
| 9:42 | 106 | 0 | 60 | 60 | 48 | 800 |
| 9:43 | 100 | 0 | 70 | 70 | 51 | 800 |
| 9:44 | 116 | 0 | 75 | 75 | 56 | 800 |
| 9:45 | 110 | 0 | 77 | 77 | 56 | 800 |
| 9:46 | 155 | 0 | 95 | 94 | 92 | 800 |
| 9:47 | 208 | 0 | 124 | 124 | 93 | 800 |
| 9:48 | 212 | 0 | 117 | 117 | 96 | 800 |
| 9:49 | 203 | 0 | 111 | 111 | 92 | 800 |
| 9:50 | 177 | 0 | 97 | 97 | 72 | 800 |
| 9:51 | 150 | 0 | 87 | 86 | 52 | 800 |
| 9:52 | 135 | 0 | 67 | 67 | 40 | 800 |
| 9:53 | 142 | 0 | 73 | 73 | 67 | 800 |
| 9:54 | 137 | 0 | 63 | 63 | 49 | 800 |
| 9:55 | 193 | 0 | 95 | 95 | 90 | 800 |
| 9:56 | 572 | 136 | 137 | 136 | 159 | 800 |
| 9:57 | 1019 | 502 | 203 | 204 | 223 | 800 |
| 9:58 | 1128 | 609 | 207 | 207 | 237 | 800 |
| 9:59 | 1131 | 616 | 254 | 254 | 207 | 800 |
| 10:00 | 2836 | 2314 | 775 | 769 | 844 | 800 |
| 10:01 | 2225 | 1704 | 712 | 714 | 440 | 800 |
| 10:02 | 1575 | 1058 | 587 | 587 | 397 | 800 |
| 10:03 | 1079 | 558 | 462 | 462 | 336 | 800 |
| 10:04 | 941 | 427 | 435 | 435 | 297 | 800 |
| 10:05 | 738 | 227 | 339 | 338 | 245 | 800 |
| 10:06 | 596 | 94 | 298 | 299 | 223 | 800 |
| 10:07 | 481 | 19 | 287 | 286 | 213 | 800 |
| 10:08 | 360 | 0 | 227 | 227 | 168 | 800 |
| 10:09 | 279 | 0 | 186 | 185 | 146 | 800 |
| 10:10 | 223 | 0 | 151 | 150 | 121 | 800 |
| 10:11 | 190 | 0 | 132 | 132 | 113 | 800 |
| 10:12 | 145 | 0 | 105 | 104 | 89 | 800 |
| 10:13 | 121 | 0 | 94 | 94 | 78 | 800 |
| 10:14 | 122 | 0 | 88 | 88 | 80 | 800 |
| 10:15 | 95 | 0 | 80 | 80 | 77 | 800 |
| 10:16 | 92 | 0 | 76 | 76 | 63 | 800 |
| 10:17 | 71 | 0 | 57 | 57 | 59 | 800 |
| 10:18 | 67 | 0 | 54 | 54 | 53 | 800 |
| 10:19 | 42 | 0 | 37 | 37 | 33 | 800 |
| 10:20 | 45 | 0 | 38 | 38 | 38 | 800 |
| 10:21 | 47 | 0 | 42 | 42 | 36 | 800 |
| 10:22 | 50 | 0 | 44 | 44 | 41 | 800 |
| 10:23 | 53 | 0 | 42 | 42 | 38 | 800 |
| 10:24 | 65 | 0 | 52 | 51 | 46 | 800 |
| 10:25 | 57 | 0 | 45 | 45 | 43 | 800 |
| 10:26 | 48 | 0 | 37 | 37 | 33 | 800 |

… (20 more rows in the original file)

(1 chart on this sheet)

**Sheet: Other settings**

| Other settings tried on the same log |   |   |   |   |
|---|---|---|---|---|
| Why the proposed settings are what they are. Each line changes only what it names. Script: compare\_arrangements.py. "Refused in an outage": requests for home, class list and class pages that visitors had been using, application failing for 15 minutes from the time shown. |   |   |   |   |
| Settings | Busiest minute (A3 limit 800) | Oldest seats figure, s | Refused in an outage (A9) | Remark |
| Proposed (store = shared, 4 workers) | 775 | 56.2 | 10:05: 2959 of 3097; 10:15: 746 of 754; 10:30: 688 of 693 | Meets A3 and A10, not A9. |
| Proposed, store = memory, 4 workers | 1298 to 1326 | 56.6 | 10:05: 627 of 3097; 10:15: 169 of 754; 10:30: 253 of 693 | Fails A3: each worker fetches its own copy. Serves most pages in an outage, unless the request falls to a worker that lacks the page. A purge reaches one worker. |
| Proposed, store = memory, 2 workers | 1022 to 1030 | 56.3 | 10:05: 513 of 3097; 10:15: 138 of 754; 10:30: 180 of 693 | Fails A3. |
| Proposed, store = memory, 1 worker | 775 | 56.2 | 10:05: 435 of 3097; 10:15: 125 of 754; 10:30: 126 of 693 | Meets A3. Fails A10: when the process was killed, 709 of the 925 requests sent in the 8 seconds failed and nothing answers until something outside Stillroom restarts it (test L6). In an outage it still refuses signed-in visitors and pages not yet stored in the visitor's language or price. |
| Proposed, Accept-Language header kept whole | 1661 | 55.6 | Not run | Would meet A4 in full. Fails A3 by a factor of two: 65 versions of each page. |
| Proposed, visitor's own language header forwarded | 775 | 56.2 | Not run | Worse on A4: the wrong language is stored and sent to other visitors. |
| Proposed, 30 s lifetime and 12 s grace | 862 | 56.2 | Not run | Same greatest age as proposed; fails A3. Grace uses up seconds that lifetime uses better. |
| Proposed, 45 s lifetime | 750 | 59.8 | Not run | Lower load, but 45 + 15 s leaves nothing for the time the application takes to answer. |
| Proposed, signed-in visitors' pages stored under member number | 735 | 56.2 | Not run | 40 fewer requests. Not chosen: members' pages would be kept in the store. |
| Proposed, form\_token = inline and nsh\_sid in the key | 1891 | 56.6 | Not run | Would meet A7 without JavaScript. Fails A3. |
| Proposed, form\_token = inline and class pages bypassed | 1911 | 55.9 | Not run | Would meet A7 without JavaScript. Fails A3. |
| Proposed, form\_token = inline, nothing else changed | 907 | 56.2 | Not run | Fails A1, A3 and A7: form tokens reach other visitors. |
| Quarry Hill's settings, 1 worker | 455 | 678.8 | 10:05: 258 of 3063; 10:15: 78 of 754; 10:30: 77 of 693 | Reproduces the 455 in the letter of 29 September. Fails A1, A2 and A4 to A10. |
| Quarry Hill's settings, 4 workers | 816 to 848 | 563.9 | 10:05: 367 of 3086; 10:15: 99 of 754; 10:30: 139 of 693 | As proposed in the letter. Fails A1 to A9. |
| Estimate for the winter catalogue: August traffic spread over 168 classes instead of 140, proposed settings, 10 random spreads. Busiest minute 833 to 852 requests. This is an estimate, not part of A3, which is set on the August log. |   |   |   |   |

**Sheet: Settings**

| Settings compared |   |   |   |   |
|---|---|---|---|---|
| stillroom.ini and site\_settings.json. Times in seconds. Settings not listed are the same in both. |   |   |   |   |
| Setting | Quarry Hill, 29 September | Proposed | Reason | Req. |
| store | memory | shared | One copy for all four workers. With memory the application receives 1,298 to 1,326 in the busiest minute, and a purge reaches one worker in four. | A3, A8 |
| store\_path | (not set) | /var/lib/stillroom/pages.db | The folder in the site notes. | A11 |
| workers | 4 | 4 | One worker can stop without visitors noticing. | A10 |
| rule / , /classes\* , /studios/\* | 300, 120, 600 | 42 | Seats are up to 15 s old when the page is made: 42 + 15 = 57 s at most. | A2, A6 |
| grace | 30 | 0 | Grace adds to the age of a page in quiet hours. | A2 |
| ttl\_jitter | 10 (percent) | 0 | Adds up to a tenth to each lifetime. | A2 |
| negative\_ttl | 600 | 42 | Class pages answer 404 until 10:00; a 404 must be gone by 10:01. | A6 |
| information pages | no rule; the site allows 3600 | 90 | A notice shows within two minutes even if the publish hook is lost. | A8 |
| default\_ttl | 300 | 0 | A page nobody listed is stored only if the application says so. | A1 |
| browser\_ttl | pass | 0 | pass lets browsers keep /visit for an hour and studio pages for ten minutes. | A2, A8 |
| strip\_set\_cookie | yes | no | A page that sets a cookie belongs to one visitor and is not stored. | A1, A7 |
| stale\_if\_error | 1800 | 1800 | No effect with the shared store in 2.4.1. | A9 |
| language\_aliases | (not set) | mww:hmn, hnj:hmn | Phones and browsers send three codes for Hmong. | A4 |
| forward\_language | original (default) | normalized | Makes sure the page stored under a language is in that language. | A4 |
| key cookies | (none) | nsh\_lang, nsh\_tier, nsh\_cart | Footer language, member price, number in the basket. | A1, A4, A5 |
| ignore\_query | mc\_cid | utm\_\*, gclid, fbclid, msclkid, mc\_cid, mc\_eid | mc\_eid is different for each person on the mailing list. | A3 |
| builtin\_ignore\_query | yes (default) | no | The built-in list drops ref, which carries the partner price. | A5 |
| bypass cookies | session\*, auth\*, wordpress\_logged\_in\* | nsh\_auth | The site's own sign-in cookie. Signed-in visitors' pages are never stored. | A1 |
| bypass paths | /cart\*, /checkout\*, /account\*, /register, /api/\* | the same, with /register\* and /\_staff/\* |   |   |
| site: form\_token | inline | on\_submit | An inline token ties a class page to one visitor, so the page cannot be shared. | A1, A3, A7 |
| site: publish\_hook | PURGE {path} | PURGE {path}\* | Without the asterisk only one version of the page is removed. | A8 |
| site: partner\_codes, default\_language | LIB26, PARKS26; en | unchanged |   |   |

**Sheet: Quarry Hill letter**

| Results in Quarry Hill's letter of 29 September, checked |   |   |
|---|---|---|
| The letter says the log was run on a bench machine with one worker. |   |   |
| Letter | Found here | Tests |
| Busiest minute: 455 requests reached the application, against 2,836 in the log | Reproduced, with one worker. With the four workers the settings call for: 816 to 848. | Q-R3 |
| 79 percent answered from the store | Reproduced with one worker: 79 percent of 20,600 requests did not reach the application. With four: 64 percent. | Q-R3 |
| Account, basket and checkout always passed to the application | Confirmed. But the header of every other page also shows member number and basket, and those pages are stored. | Q-C1 |
| Class pages kept for 120 seconds, plus 30 of grace | Confirmed, plus up to 12 s of jitter and 15 s in the site's own snapshot. Home is kept 300 s and studio pages 600 s, and they show seats too. Oldest figure: 1198 s. | Q-C4, Q-C5 |
| English, Spanish, Somali and Hmong are kept apart | Only by the first language in the browser's header. The choice made in the page footer, and the Hmong codes mww and hnj, are not. | Q-C6, Q-C7 |
| PURGE removes the page; the next request fetches the new one | True of the English, standard-price entry in the one worker that receives the PURGE. Other versions, other workers and visitors' browsers keep the old page. 4 of 64 visits saw the notice two minutes later. | Q-C13 |
| Application stopped: pages served for 30 minutes | Largely so. With one worker 258 of 3063 requests in the 10:05 case were refused; with four, 367 of 3086. This depends on the memory store; with store = shared, pages go after their lifetime. | Q-O1, O1 |
| Installation check: 14 checks, none failed | Confirmed. The check does not use the site's pages, cookies or settings. | L1 |

**Sheet: Visitor counts**

| Visitors behind the requirements not met |   |   |
|---|---|---|
| Counted from the August log. The monitor and the search-engine robot are left out. |   |   |
| Count | Number | Basis |
| Visitors in the log | 2420 | Different \$visitor\_key values, 9:30 to 10:45 |
| Visitors who sent a registration | 219 | POST /register; 144 of them were accepted at least once |
| A4: visitors whose header lists English first but ranks another language above it | 14 | 8 Somali (en-US;q=0.7,so;q=0.9), 3 Spanish (en;q=0.6,es-MX;q=0.9,es;q=0.8), 3 Hmong (en-US;q=0.8,hmn;q=1.0). None had picked a language in the footer. 3 of the 14 sent a registration. |
| A7: visitors without JavaScript, expected in 2,420 | 7.3 | 7 in 2,310 visitors, Headrace count of July. The log does not show who has JavaScript. |
| A7: of these, expected to try to register | 0.7 | 219 of 2,420 visitors tried |
| A9: visitors in the 15 minutes from 10:00 | 1860 | Upper case: application fails at the opening |
| A9: visitors in the 15 minutes from 10:05 | 586 |   |
| A9: visitors in the 15 minutes from 10:30 | 123 | An ordinary quarter of an hour |

## stillroom\_test\_scripts.zip

[Open the file](output/stillroom_test_scripts.zip) · ZIP archive, 43 KB

```
stillroom_tests/live_replay.py  (4,836 bytes)
stillroom_tests/live_site.py  (2,587 bytes)
stillroom_tests/harness.py  (9,746 bytes)
stillroom_tests/test_replay.py  (6,096 bytes)
stillroom_tests/check_winter_clock.py  (1,189 bytes)
stillroom_tests/live.py  (3,842 bytes)
stillroom_tests/test_outage.py  (2,968 bytes)
stillroom_tests/README.txt  (2,799 bytes)
stillroom_tests/INSTALL_NOTES.txt  (3,569 bytes)
stillroom_tests/test_cases.py  (12,795 bytes)
stillroom_tests/run_all.sh  (1,269 bytes)
stillroom_tests/compare_arrangements.py  (4,622 bytes)
stillroom_tests/test_live.py  (9,982 bytes)
stillroom_tests/configs/quarry_hill_site_settings.json  (193 bytes)
stillroom_tests/configs/stillroom.ini  (2,515 bytes)
stillroom_tests/configs/site_settings.json  (197 bytes)
stillroom_tests/configs/quarry_hill_stillroom.ini  (673 bytes)
stillroom_tests/results/quarry_hill_outage.json  (978 bytes)
stillroom_tests/results/live_replay.json  (1,944 bytes)
stillroom_tests/results/replay.json  (3,868 bytes)
stillroom_tests/results/arrangements.json  (6,442 bytes)
stillroom_tests/results/outage.json  (978 bytes)
stillroom_tests/results/quarry_hill_replay.json  (10,058 bytes)
stillroom_tests/results/live.json  (2,894 bytes)
stillroom_tests/results/quarry_hill_cases.json  (11,047 bytes)
stillroom_tests/results/cases.json  (5,520 bytes)
stillroom_tests/results/quarry_hill_live.json  (2,888 bytes)
```
