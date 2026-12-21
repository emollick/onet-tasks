# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INC-2026-03\_notes.docx

[Open the file](inputs/INC-2026-03_notes.docx) · Word document, 37 KB

#### INC-2026-03: what we found by hand

Cross Timbers Utility Billing. Piotr Cook, 21 September 2026. Log: 16 and 17 September, portal 6.3.

A Blackbear customer called on Friday 18 September about a card she had not added. Theresa and I went through the log for the two days before and found four separate attacks. Times are Central. Counts are from the log, with logins lower-cased and trimmed.

[TABLE]

##### How each one looked

- Attack 1 was plain once we sorted by address. Nearly every try failed, and most of the logins do not exist at Twin Mounds.

- Attack 2 was the hard one. No address made more than 4 tries in four and a half hours, and the browser string kept changing. The JA4 was the same on every line and we could not find it on any real customer.

- Attack 3 was small. We nearly missed it because the Deer Fork front desk signs in about as many customers on a normal day. The difference is that the front desk mostly gets in.

- Attack 4 went after one clerk. They worked through six addresses to get round the lockout. The clerk was signed in from the office that day and was not affected.

##### What we did about the opened accounts

Ended the session, reset the password, put back the old email, removed the added payment method, then Theresa called each customer on the number in billing. No refund requests this time, but if one is made Virginia has to stop it before the 2 pm payment run.

## auth\_log\_fields.md

[Open the file](inputs/auth_log_fields.md) · text, 3 KB

# Portal auth log: fields

Owner: Piotr Cook. Last edited 1 Oct 2026, after the 6.4 release.

One JSON object per line, UTF-8. app1 and app2 both write to the log host, which keeps one file per day, cut at midnight Central, named `portal_auth_YYYY-MM-DD.jsonl`. The two exports on the ticket are several daily files joined together in the same layout.

## Field names by version

6.4 went live 29 Sept 2026 and renamed most of the fields. Files from before that date are still on the log host in the old layout.

| 6.4 | 6.3 | What it is |
|---|---|---|
| `ts` | `time` | 6.4: UTC, milliseconds, `Z`. 6.3: Central local time, whole seconds, no offset |
| `host` | `host` | `app1` or `app2` |
| `ver` | `ver` | Portal version that wrote the line |
| `event` | `event` | See below |
| `result` | `result` + `reason` | 6.4 has the one field. 6.3 has `success`/`fail`, and the detail of a failure in `reason` |
| `user` | `username` | Login as typed. The portal trims it and ignores case when it looks it up |
| `role` | `role` | `customer`, `clerk` (district staff), `admin` (us), `service`. Null if there is no such login |
| `district` | `district` | District code. Comes from the web address, so it is there even when the login is wrong |
| `client_ip` | `src_ip` | Real client address, already taken from behind the load balancer. IPv6 turned on with 6.4 |
| `ja4` | `ja4` | JA4 fingerprint of the TLS client hello, taken at the load balancer |
| `ua` | `user_agent` | Browser string as sent |
| `sid` | `session` | Session ID. Set at a good login, same on everything done in that session, null otherwise |

Logins are unique within a district, not across districts. `jsmith` at Deer Fork and `jsmith` at Twin Mounds are two people.

## Events and results

| `event` | `result` | Notes |
|---|---|---|
| `login` | `ok`, `bad_password`, `unknown_user`, `locked` | Six wrong passwords in a row from one address locks that login for that address for 15 minutes. Other addresses can still try it. Service logins never lock |
| `reset_request` | `sent`, `unknown_user` | Forgot-password form |
| `reset_complete` | `ok` | Link used and new password set |
| `payment` | `ok`, `declined` | |
| `payment_method_add` | `ok` | Card or bank account saved |
| `autopay_change` | `ok` | |
| `email_change` | `ok` | |
| `address_change` | `ok` | Mailing address |
| `refund_request` | `ok` | Deposit or credit balance, paid to the saved payment method |

## Things to know

- app2 can be up to 3 seconds late getting its lines to the log host, so lines are not strictly in time order.
- When the log shipper restarts it can cut a line short. Skip those and count them.
- Page views are not logged.

## District codes

| Code | District | Live |
|---|---|---|
| DFR2 | Deer Fork Rural Water District 2 | Mar 2021 |
| TMWA | Twin Mounds Water Authority | Mar 2021 |
| RBR1 | Redbank Rural Water District 1 | Aug 2021 |
| CPR3 | Coyle Prairie Rural Water District 3 | Dec 2021 |
| BBPW | Blackbear Public Works Authority | Oct 2022 |
| WHR6 | Wildhorse Rural Water District 6 | Apr 2023 |
| CBR5 | Cedar Bluff Rural Water District 5 | Feb 2024 |
| SCR4 | Salt Creek Rural Water District 4 | 8 Oct 2026 |

## helpdesk\_import\_example.csv

[Open the file](inputs/helpdesk_import_example.csv) · CSV table, 1 KB

| external\_id | severity | category | district | login | first\_seen | last\_seen | sources | subject | description |
|---|---|---|---|---|---|---|---|---|---|
| MANUAL-2026-03-01 | P2 | ATTACK | TMWA |   | 2026-09-16 01:42 | 2026-09-16 02:20 | 193.46.217.88 | Password list run against Twin Mounds, 3 accounts opened | One address tried 214 different logins at Twin Mounds in 38 minutes (225 tries). It got into 3 accounts, each on its own ticket. The other logins did not open. Block the address at the load balancer. No customer calls needed beyond the 3. |
| MANUAL-2026-03-02 | P1 | TAKEOVER | TMWA | earlpickett39 | 2026-09-16 01:49 | 2026-09-16 01:52 | 193.46.217.88 | Twin Mounds account earlpickett39 opened, email and card changed | Somebody who is not the customer signed in at 01:49 on 16 Sept, changed the email on the account and saved a new payment method. End the session, reset the password, put the old email back, remove the new payment method, then call the customer on the phone number in billing. Do not use the new … |
| MANUAL-2026-03-03 | P2 | TAKEOVER | TMWA | farrisj1957 | 2026-09-16 01:59 | 2026-09-16 01:59 | 193.46.217.88 | Twin Mounds account farrisj1957 opened, nothing changed | Somebody who is not the customer signed in at 01:59 on 16 Sept. Nothing on the account was changed. End the session, reset the password and call the customer. Ask whether they use the same password anywhere else. |

## helpdesk\_import\_format.md

[Open the file](inputs/helpdesk_import_format.md) · text, 2 KB

# Helpdesk import: security tickets

Owner: Theresa Choi. 5 Oct 2026.

CSV, UTF-8, comma separated, header row, columns in this order. The helpdesk picks up whatever is in the import folder at 02:00. `helpdesk_import_example.csv` has three of the September tickets as I keyed them.

| Column | Rule |
|---|---|
| `external_id` | Up to 64 characters. The import skips an ID it already has, so the same attack or the same break-in must get the same ID if the tool is run again over overlapping days |
| `severity` | `P1`, `P2` or `P3`, see below |
| `category` | `ATTACK` or `TAKEOVER` |
| `district` | District code. `MULTI` if an attack covers more than one |
| `login` | The login, lower case, for a takeover or an attack on one login. Blank otherwise |
| `first_seen` | `YYYY-MM-DD HH:MM`, Central. Takeover: when the attacker signed in |
| `last_seen` | Same format. Takeover: last thing done in that session |
| `sources` | Addresses or ranges, separated by `; `. First 10, then `+N more` |
| `subject` | Up to 80 characters |
| `description` | Up to 1,000 characters, no line breaks. What happened, with the numbers, and what we should do about it. Plain English, we are not engineers |

## One ticket per what

- An attack is one ticket, however long it ran and however many rules it set off.
- Every account somebody got into is its own ticket as well, because I call those customers one at a time.

## Severity

- **P1** Somebody got into an account and changed something: email, mailing address, payment method, autopay or a refund request. Also any staff login they got into.
- **P2** Somebody got into a customer account and changed nothing. Also an attack where they got into at least one account, or an attack aimed at a staff login.
- **P3** Any other attack.

If nothing was found, send the header row on its own so we know the job ran.

## known\_sources.csv

[Open the file](inputs/known_sources.csv) · CSV table, 2 KB

| name | type | cidr | district | status | added | added\_by | note |
|---|---|---|---|---|---|---|---|
| Cross Timbers office | own office | 68.97.210.25/32 |   | active | 2021-03-02 | P Cook | All of us, incl. ctub.\* admin logins |
| Uptime check | monitor | 52.70.14.203/32 | TMWA | active | 2022-06-14 | P Cook | svc.uptime, every 30 min round the clock |
| BillRoute | bill-pay service | 162.219.40.16/28 |   | active | 2023-01-19 | V Thibodeaux | Signs in as customers who pay through BillRoute, about 3 am. Fails when a customer has changed their password and not told BillRoute |
| Deer Fork RWD 2 office | district office | 64.58.12.130/32 | DFR2 | active | 2021-03-02 | P Cook | Front desk signs customers in at the counter and over the phone |
| Deer Fork RWD 2 lobby kiosk | kiosk | 166.198.20.57/32 | DFR2 | active | 2024-05-08 | M Carlson |   |
| Twin Mounds WA office | district office | 24.117.201.66/32 | TMWA | active | 2021-03-02 | P Cook |   |
| Twin Mounds WA lobby kiosk | kiosk | 166.198.20.41/32 | TMWA | active | 2023-09-11 | M Carlson |   |
| Twin Mounds drive-up kiosk | kiosk | 166.198.20.43/32 | TMWA | retired | 2023-09-11 | M Carlson | Pulled Feb 2025, SIM cancelled |
| Redbank RWD 1 office | district office | 208.180.44.18/32 | RBR1 | active | 2021-08-23 | P Cook |   |
| Coyle Prairie RWD 3 office | district office | 74.192.33.90/32 | CPR3 | active | 2022-02-07 | M Carlson | Moved from 70.185.9.114 Feb 2022 |
| Coyle Prairie RWD 3 old office | district office | 70.185.9.114/32 | CPR3 | retired | 2021-12-06 | P Cook |   |
| Blackbear PWA office | district office | 216.183.90.34/32 | BBPW | active | 2022-10-31 | M Carlson |   |
| Blackbear PWA lobby kiosk | kiosk | 166.198.21.88/32 | BBPW | active | 2025-01-15 | M Carlson |   |
| Wildhorse RWD 6 office | district office | 69.154.12.202/32 | WHR6 | active | 2023-04-17 | M Carlson | Meter import (svc.meterimport) also runs from here, 1:30 am. When its password lapses it retries every 10 min until one of us resets it. Ours to fix, not an attack |
| Cedar Bluff RWD 5 office | district office | 24.117.88.14/32 | CBR5 | active | 2024-02-26 | M Carlson |   |
| Salt Creek RWD 4 office | district office | 64.58.61.22/32 | SCR4 | active | 2026-10-01 | M Carlson | Live 8 Oct |

## portal\_auth\_2026-09-16\_to\_09-17.jsonl

[Open the file](inputs/portal_auth_2026-09-16_to_09-17.jsonl) · JSON data, 635 KB

```
{"time":"2026-09-16 00:00:00","host":"app1","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"svc.uptime","role":"service","district":"TMWA","src_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","user_agent":"DistrictDesk-Uptime/1.4","session":"d4b7479acd"}
{"time":"2026-09-16 00:22:01","host":"app1","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"Sheilamoseley1962","role":"customer","district":"BBPW","src_ip":"68.12.11.126","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36","session":"79cb36eb39"}
{"time":"2026-09-16 00:24:38","host":"app2","ver":"6.3.8","event":"payment","result":"success","reason":null,"username":"sheilamoseley1962","role":"customer","district":"BBPW","src_ip":"68.12.11.126","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36","session":"79cb36eb39"}
{"time":"2026-09-16 00:30:01","host":"app1","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"svc.uptime","role":"service","district":"TMWA","src_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","user_agent":"DistrictDesk-Uptime/1.4","session":"f801f61421"}
{"time":"2026-09-16 00:40:52","host":"app2","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"kesslerr45","role":"customer","district":"DFR2","src_ip":"172.58.101.36","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Mobile/15E148 Safari/604.1","session":"781959ce6e"}
{"time":"2026-09-16 00:41:33","host":"app2","ver":"6.3.8","event":"payment","result":"success","reason":null,"username":"kesslerr45","role":"customer","district":"DFR2","src_ip":"172.58.101.36","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Mobile/15E148 Safari/604.1","session":"781959ce6e"}
{"time":"2026-09-16 00:49:37","host":"app2","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"paul.casteel","role":"customer","district":"BBPW","src_ip":"23.116.2.165","ja4":"t13d1717h2_5b57614c22b0_3cbfd9057e0d","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:155.0) Gecko/20100101 Firefox/155.0","session":"d9a4071dbe"}
{"time":"2026-09-16 00:51:39","host":"app1","ver":"6.3.8","event":"payment","result":"success","reason":null,"username":"paul.casteel","role":"customer","district":"BBPW","src_ip":"23.116.2.165","ja4":"t13d1717h2_5b57614c22b0_3cbfd9057e0d","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:155.0) Gecko/20100101 Firefox/155.0","session":"d9a4071dbe"}
{"time":"2026-09-16 00:59:43","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"bad_password","username":"EDTATUM81","role":"customer","district":"WHR6","src_ip":"23.116.170.57","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15","session":null}
{"time":"2026-09-16 01:00:00","host":"app1","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"svc.uptime","role":"service","district":"TMWA","src_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","user_agent":"DistrictDesk-Uptime/1.4","session":"dcf1c13852"}
{"time":"2026-09-16 01:00:13","host":"app2","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"edtatuum81","role":null,"district":"WHR6","src_ip":"23.116.170.57","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15","session":null}
{"time":"2026-09-16 01:00:50","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"bad_password","username":"edtatum81","role":"customer","district":"WHR6","src_ip":"23.116.170.57","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15","session":null}
{"time":"2026-09-16 01:01:25","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"bad_password","username":"edtatum81","role":"customer","district":"WHR6","src_ip":"23.116.170.57","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15","session":null}
{"time":"2026-09-16 01:02:03","host":"app2","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"edtatum81","role":"customer","district":"WHR6","src_ip":"23.116.170.57","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15","session":"571dfd51a3"}
{"time":"2026-09-16 01:04:32","host":"app1","ver":"6.3.8","event":"payment","result":"success","reason":null,"username":"edtatum81","role":"customer","district":"WHR6","src_ip":"23.116.170.57","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","user_agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Safari/605.1.15","session":"571dfd51a3"}
{"time":"2026-09-16 01:13:38","host":"app1","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"russ.weems89","role":"customer","district":"RBR1","src_ip":"166.198.46.47","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36","session":"bc65636b4f"}
{"time":"2026-09-16 01:15:25","host":"app2","ver":"6.3.8","event":"payment","result":"success","reason":null,"username":"russ.weems89","role":"customer","district":"RBR1","src_ip":"166.198.46.47","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36","session":"bc65636b4f"}
{"time":"2026-09-16 01:30:00","host":"app1","ver":"6.3.8","event":"login","result":"success","reason":null,"username":"svc.uptime","role":"service","district":"TMWA","src_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","user_agent":"DistrictDesk-Uptime/1.4","session":"b1961e20dc"}
{"time":"2026-09-16 01:42:08","host":"app2","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"ncasteel49","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:42:35","host":"app2","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"tkessler89","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:42:46","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"amy.driskill90","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:42:47","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"gary.teague80","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:43:01","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"earl52dobb","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:43:10","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"rhonda63aker","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:43:13","host":"app2","ver":"6.3.8","event":"login","result":"fail","reason":"bad_password","username":"kyle1995odom","role":"customer","district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:43:13","host":"app2","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"kstallings","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:43:30","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"heather53hane","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:43:39","host":"app2","ver":"6.3.8","event":"login","result":"fail","reason":"bad_password","username":"carldahl70","role":"customer","district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:44:09","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"bad_password","username":"rob96moff","role":"customer","district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:44:25","host":"app2","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"troycope2001","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}
{"time":"2026-09-16 01:44:32","host":"app1","ver":"6.3.8","event":"login","result":"fail","reason":"unknown_user","username":"ruckerl1986","role":null,"district":"TMWA","src_ip":"193.46.217.88","ja4":"t13d1812h1_85036bcba153_9e7b1c40f2aa","user_agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36","session":null}

… (the rest is in the original file)
```

## portal\_auth\_2026-10-05\_to\_10-11.jsonl

[Open the file](inputs/portal_auth_2026-10-05_to_10-11.jsonl) · JSON data, 2.1 MB

```
{"ts":"2026-10-05T05:00:01.477Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"svc.uptime","role":"service","district":"TMWA","client_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","ua":"DistrictDesk-Uptime/1.4","sid":"1d7cac1c46"}
{"ts":"2026-10-05T05:30:00.350Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"svc.uptime","role":"service","district":"TMWA","client_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","ua":"DistrictDesk-Uptime/1.4","sid":"864c6aee2d"}
{"ts":"2026-10-05T05:39:23.039Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"Wshipley97","role":"customer","district":"DFR2","client_ip":"208.180.72.203","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","ua":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36","sid":"2ae6eba90f"}
{"ts":"2026-10-05T06:00:01.282Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"svc.uptime","role":"service","district":"TMWA","client_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","ua":"DistrictDesk-Uptime/1.4","sid":"181245974f"}
{"ts":"2026-10-05T06:30:01.687Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"svc.uptime","role":"service","district":"TMWA","client_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","ua":"DistrictDesk-Uptime/1.4","sid":"a493edccab"}
{"ts":"2026-10-05T06:30:02.000Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"svc.meterimport","role":"service","district":"WHR6","client_ip":"69.154.12.202","ja4":"t13d4907h2_0d8feac7bc37_7395dae3b2f3","ua":"meterimport/3.1 (Java 17)","sid":"7e8a3a0020"}
{"ts":"2026-10-05T06:30:11.379Z","host":"app2","ver":"6.4.1","event":"login","result":"bad_password","user":"wandastovall","role":"customer","district":"CBR5","client_ip":"166.198.247.191","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","ua":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Mobile/15E148 Safari/604.1","sid":null}
{"ts":"2026-10-05T06:30:34.250Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"wandastovall","role":"customer","district":"CBR5","client_ip":"166.198.247.191","ja4":"t13d2014h2_a09f3c656075_e42f34c56612","ua":"Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.5 Mobile/15E148 Safari/604.1","sid":"d76177898a"}
{"ts":"2026-10-05T07:00:00.547Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"svc.uptime","role":"service","district":"TMWA","client_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","ua":"DistrictDesk-Uptime/1.4","sid":"5da5adf403"}
{"ts":"2026-10-05T07:03:01.749Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"marlanance92","role":"customer","district":"CBR5","client_ip":"166.198.38.197","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","ua":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36","sid":"762d3da88a"}
{"ts":"2026-10-05T07:30:01.231Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"svc.uptime","role":"service","district":"TMWA","client_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","ua":"DistrictDesk-Uptime/1.4","sid":"5f2164ca40"}
{"ts":"2026-10-05T07:44:17.790Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"nan_rainey","role":"customer","district":"WHR6","client_ip":"216.183.240.118","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","ua":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 Edg/153.0.0.0","sid":"253fb0af91"}
{"ts":"2026-10-05T07:47:21.657Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"nan_rainey","role":"customer","district":"WHR6","client_ip":"216.183.240.118","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","ua":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36 Edg/153.0.0.0","sid":"253fb0af91"}
{"ts":"2026-10-05T08:00:01.454Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"svc.uptime","role":"service","district":"TMWA","client_ip":"52.70.14.203","ja4":"t13d1813h1_85036bcba153_375ca2c5e164","ua":"DistrictDesk-Uptime/1.4","sid":"7a39d7df8d"}
{"ts":"2026-10-05T08:06:36.706Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"klusk1981","role":"customer","district":"CBR5","client_ip":"162.219.40.22","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"9edd1f044a"}
{"ts":"2026-10-05T08:06:43.007Z","host":"app2","ver":"6.4.1","event":"payment","result":"ok","user":"klusk1981","role":"customer","district":"CBR5","client_ip":"162.219.40.22","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"9edd1f044a"}
{"ts":"2026-10-05T08:07:18.409Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"lmcbride","role":"customer","district":"TMWA","client_ip":"162.219.40.25","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"1f3777fc75"}
{"ts":"2026-10-05T08:07:26.703Z","host":"app2","ver":"6.4.1","event":"payment","result":"ok","user":"lmcbride","role":"customer","district":"TMWA","client_ip":"162.219.40.25","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"1f3777fc75"}
{"ts":"2026-10-05T08:08:21.375Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"sherry90hobb","role":"customer","district":"DFR2","client_ip":"162.219.40.19","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"f648aa1368"}
{"ts":"2026-10-05T08:08:24.401Z","host":"app2","ver":"6.4.1","event":"payment","result":"ok","user":"sherry90hobb","role":"customer","district":"DFR2","client_ip":"162.219.40.19","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"f648aa1368"}
{"ts":"2026-10-05T08:10:05.996Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"kim.womack1961","role":"customer","district":"WHR6","client_ip":"162.219.40.28","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"d03fcf87a8"}
{"ts":"2026-10-05T08:10:13.960Z","host":"app2","ver":"6.4.1","event":"payment","result":"ok","user":"kim.womack1961","role":"customer","district":"WHR6","client_ip":"162.219.40.28","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"d03fcf87a8"}
{"ts":"2026-10-05T08:11:38.008Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"soverstreet1994","role":"customer","district":"BBPW","client_ip":"162.219.40.18","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"462af2a074"}
{"ts":"2026-10-05T08:11:42.871Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"soverstreet1994","role":"customer","district":"BBPW","client_ip":"162.219.40.18","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"462af2a074"}
{"ts":"2026-10-05T08:15:03.600Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"hobbst89","role":"customer","district":"CBR5","client_ip":"162.219.40.21","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"f6b130745b"}
{"ts":"2026-10-05T08:15:10.818Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"hobbst89","role":"customer","district":"CBR5","client_ip":"162.219.40.21","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"f6b130745b"}
{"ts":"2026-10-05T08:16:35.461Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"abbottt51","role":"customer","district":"BBPW","client_ip":"162.219.40.23","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"9dcf2e1d38"}
{"ts":"2026-10-05T08:16:40.160Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"sutterk86","role":"customer","district":"CBR5","client_ip":"162.219.40.23","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"2c55102ffa"}
{"ts":"2026-10-05T08:16:43.110Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"abbottt51","role":"customer","district":"BBPW","client_ip":"162.219.40.23","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"9dcf2e1d38"}
{"ts":"2026-10-05T08:16:46.571Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"sutterk86","role":"customer","district":"CBR5","client_ip":"162.219.40.23","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"2c55102ffa"}
{"ts":"2026-10-05T08:18:14.321Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"wesraga","role":"customer","district":"DFR2","client_ip":"162.219.40.23","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"35de094798"}
{"ts":"2026-10-05T08:18:22.595Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"wesraga","role":"customer","district":"DFR2","client_ip":"162.219.40.23","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"35de094798"}
{"ts":"2026-10-05T08:20:05.529Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"scott_ingram1971","role":"customer","district":"RBR1","client_ip":"162.219.40.17","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"56dd0ca4ca"}
{"ts":"2026-10-05T08:20:11.276Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"scott_ingram1971","role":"customer","district":"RBR1","client_ip":"162.219.40.17","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"56dd0ca4ca"}
{"ts":"2026-10-05T08:23:37.675Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"royfent72","role":"customer","district":"CBR5","client_ip":"162.219.40.25","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"7fcb0844d8"}
{"ts":"2026-10-05T08:23:40.799Z","host":"app2","ver":"6.4.1","event":"payment","result":"ok","user":"royfent72","role":"customer","district":"CBR5","client_ip":"162.219.40.25","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"7fcb0844d8"}
{"ts":"2026-10-05T08:26:13.144Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"dana_mcalister13","role":"customer","district":"RBR1","client_ip":"162.219.40.19","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"70dc04971d"}
{"ts":"2026-10-05T08:26:17.315Z","host":"app1","ver":"6.4.1","event":"payment","result":"ok","user":"dana_mcalister13","role":"customer","district":"RBR1","client_ip":"162.219.40.19","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"70dc04971d"}
{"ts":"2026-10-05T08:27:12.971Z","host":"app2","ver":"6.4.1","event":"login","result":"ok","user":"kyleyocum","role":"customer","district":"BBPW","client_ip":"162.219.40.21","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"f98730ef26"}
{"ts":"2026-10-05T08:27:16.959Z","host":"app2","ver":"6.4.1","event":"payment","result":"ok","user":"kyleyocum","role":"customer","district":"BBPW","client_ip":"162.219.40.21","ja4":"t13d1311h2_f57a46bbacb6_e7c285222651","ua":"BillRoute-Agent/5.2","sid":"f98730ef26"}
{"ts":"2026-10-05T08:28:20.917Z","host":"app1","ver":"6.4.1","event":"login","result":"ok","user":"Scottmcal","role":"customer","district":"BBPW","client_ip":"72.198.216.52","ja4":"t13d1516h2_8daaf6152771_d8a2da3f94cd","ua":"Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/153.0.0.0 Mobile Safari/537.36","sid":"5e53615194"}

… (the rest is in the original file)
```
