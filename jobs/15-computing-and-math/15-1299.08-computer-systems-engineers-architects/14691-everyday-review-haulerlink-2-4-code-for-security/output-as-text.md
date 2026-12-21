# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HaulerLink\_2.4.0-rc2\_SEC-04\_Security\_Review.docx

[Open the file](output/HaulerLink_2.4.0-rc2_SEC-04_Security_Review.docx) · Word document, 56 KB

Reviewer: Tiffany Romero. Report date: October 15, 2026. Reviewed under SEC-04 Rev C.

#### 1. Decision and summary

**Decision: Do not release.** HaulerLink 2.4.0-rc2 cannot go to customers as it stands. It has seven problems that SEC-04 says must be fixed, and the fixes reviewed, first.

| **Rating**          | **Critical** | **High** | **Medium**        | **Low**           | **Total**  |
|---------------------|--------------|----------|-------------------|-------------------|------------|
| **Findings**        | 2            | 5        | 2                 | 4                 | 13         |
| **Before release?** | Must fix     | Must fix | Can wait to 11/12 | Can wait to 11/12 | 7 must fix |

**What has to happen before release.** Miguel fixes these seven, in this order:

| **Finding**   | **What is wrong today**                                                                                                                              | **Fixed by** |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **HL-240-01** | Password reset links can be guessed. Anyone who knows a person’s email address can take over that login, including our own support logins.           | Fri 10/16    |
| **HL-240-02** | The server accepts ticket uploads with no proof of who sent them. A site code, which is printed on every ticket, is enough to add or change tickets. | Fri 10/16    |
| **HL-240-03** | Any customer login can download the whole database and the server’s secret key through the truck photo page.                                         | Fri 10/16    |
| **HL-240-04** | Any customer login can read the database through the ticket grid’s sort setting.                                                                     | Fri 10/16    |
| **HL-240-05** | Any customer login can open any other customer’s ticket as a PDF.                                                                                    | Mon 10/19    |
| **HL-240-06** | A customer’s manager can turn a login into one of our support logins and see every account.                                                          | Mon 10/19    |
| **HL-240-07** | A customer’s manager can use the webhook test to read our internal support pages, including the site keys.                                           | Tue 10/20    |

**Is 10/22 still on?** It is possible but cannot be confirmed this Friday. It holds if all seven fixes are in by end of day Tuesday 10/20 and pass review on Wednesday 10/21. The web pages customers see also need a review by then, because they were not in the package. The yes or no comes at the end of that day. If only the webhook fix is late, 2.4.0 can go out with webhooks switched off.

**The live system needs a look now.** The first three problems do not appear to be new in 2.4, so the version customers use today, 2.3.6, may have them too. Section 2 says what to check.

**Help desk:** nothing changes today. Please do not discuss these problems with customers.

#### 2. Scope

##### What was reviewed

HaulerLink 2.4.0-rc2, all five source files of the API: app.py, auth.py, db.py, sync.py and tickets.py. Also read: the deployment notes dated 10/09/2026 and the Bandit scan run the same day.

##### How it was done

- Every line of the five files was read and judged against the deployment notes: who can reach it, with which login.

- All 16 scanner results were checked against the code (section 4).

- The test server was not available and nothing was tried on the live system. Instead the five files were run on a bench copy with made-up accounts and tickets. The attacks in findings 01 to 07 were tried there and worked. For 09, a typed formula came through the export unchanged.

- The corrected code in this report was then put in and the attacks run again. They failed, webhook certificates were checked as they should be, and normal use still worked: signed uploads, real reset links, all eight sort columns, photos, PDFs, user edits and webhooks.

**Limits of the bench copy.** Flask and wkhtmltopdf were not on that machine, so a small stand-in did Flask’s job. The session cookie, the printed PDF and the ProxyFix line in HL-240-12 have not been run for real. The checks on 10/21 need to run on a copy with the real packages. If the test server is not back by then, a copy on Miguel’s PC will do.

##### What was not covered

- Library versions (Pamela, under SEC-05) and the scale house agent (reviewed in the spring).

- **The web pages customers see.** SEC-04 covers all source, but the static files served by nginx were not in the package. They matter because drivers type free text at 19 kiosks and that text is shown in the grid. Miguel to send them, with the webhook wrapper script, by Friday 10/16 so they can be reviewed by 10/21.

- The support console. It is a separate program with no login. HL-240-07 shows why that is risky, so it should get its own review.

- The nginx, gunicorn and firewall settings themselves, and how strong the session key is. These were taken from the deployment notes.

##### The live 2.3.6 system

The 2.3.6 source was not in the package. The deployment notes list what is new in 2.4, and password reset, unsigned uploads and the photo page are not on that list. Miguel should compare 2.3.6 with findings 01, 02 and 03 today. If they are there:

- Put the same fixes on 2.3.6 now. Do not wait for 10/22. 2.3.6 is also the rollback version, so it needs them either way.

- Look for past use of the photo hole. This lists photo requests for anything but the three real names:

grep '/photo?' access.log \| grep -vE 'name=(front\|rear\|plate)\\jpg'

- If that shows anyone reading server files, treat the database and settings as copied. Change HL_SECRET_KEY and all 31 site keys, have every user reset their password, and tell Scott the same day.

#### 3. Findings

Line numbers are those in 2.4.0-rc2. Grey boxes are the code now. Green boxes are the code to use. Where only a green box is shown, the lines are added. In the checks, “account A” and “account B” are two different customer accounts on a test copy.

##### HL-240-01 Password reset links can be guessed

| **Rating**        | **Critical.** No login is needed, and the result is a full account takeover. |
|-------------------|------------------------------------------------------------------------------|
| **CWE**           | CWE-640, weak password recovery (root cause CWE-330, predictable values)     |
| **File and line** | auth.py 108 (also 109 to 112 and 132)                                        |
| **Fix by**        | Friday 10/16                                                                 |

###### What is wrong

The reset token is an MD5 hash of the person’s email address and the time in whole seconds. Both are known to whoever asks for the reset. MD5 is not the real trouble here: any hash of those two values could be guessed.

###### How it could be used against us

An attacker enters a customer’s email on the “forgot password” form and notes the time, which the server also reports in its reply. He works out the token for that second and one or two either side, then sets his own password. On the bench copy this opened a support login, which sees all 22 accounts. It takes a few tries, so the nginx limit of 20 a minute does not stop it.

###### The fix

Use a random token, and store only its hash so a copied database does not hand out working links. The table does not change. Links sent before the upgrade stop working, and people just ask again.

*auth.py, add to the imports:*

import secrets

*auth.py, insert above \_send_reset (line 86):*

def \_token_hash(token):

"""What we store. The token itself only ever exists in the email."""

return hashlib.sha256(token.encode()).hexdigest()

*auth.py, lines 108 to 112, in forgot(). Now:*

token = hashlib.md5(f"{email}{now}".encode()).hexdigest()

db.execute(

"INSERT OR REPLACE INTO password_resets (token, user_id, created_at) VALUES (?, ?, ?)",

(token, user\["id"\], now),

)

*Change to:*

token = secrets.token_urlsafe(32)

db.execute(

"INSERT INTO password_resets (token, user_id, created_at) VALUES (?, ?, ?)",

(\_token_hash(token), user\["id"\], now),

)

*auth.py, line 132, in reset(). Now:*

(token, now - RESET_MINUTES \* 60),

*Change to:*

(\_token_hash(token), now - RESET_MINUTES \* 60),

###### How to check the fix

- Ask for a reset and use the link from the email. It sets the password once. A second use gets “already used”.

- Ask for a reset, then post md5(email + time) to /auth/reset for each second within 5 seconds of the request. Every one gets 400.

- In password_resets, the stored token is 64 characters and is not the one in the email.

##### HL-240-02 Ticket uploads are accepted without a signature

| **Rating**        | **Critical.** No login is needed, and customer tickets can be changed. |
|-------------------|------------------------------------------------------------------------|
| **CWE**           | CWE-306, missing authentication for a critical function                |
| **File and line** | sync.py 41 to 53                                                       |
| **Fix by**        | Friday 10/16                                                           |

###### What is wrong

The signature is checked only if the sender includes one. Leave out the X-Signature header and the upload is accepted on the site code alone. This was kept for 2.x agents, but the last of those was upgraded on 08/14/2026 and all 31 sites are on 3.2.

###### How it could be used against us

The site code and ticket number are printed on every ticket, so any driver has them. Anyone on the internet could post to /sync/v1/tickets with code RICHLAND-2 and an existing ticket number and change its weights, hauler or photos, even after it was billed. False tickets would also go out through the customer’s webhook.

###### The fix

Refuse any upload that is not signed. The new block also compares signatures in constant time, which closes HL-240-10.

*sync.py, lines 41 to 53, in agent_site(). Now:*

sig = request.headers.get("X-Signature")

if sig:

stamp = request.headers.get("X-Timestamp", "0")

if not stamp.isdigit() or abs(time.time() - int(stamp)) \> MAX_SKEW:

abort(401, "Clock is off or request is too old")

signed = stamp.encode() + b"." + request.get_data()

expected = hmac.new(site\["site_key"\].encode(), signed, hashlib.sha256).hexdigest()

if sig != expected:

abort(401, "Bad signature")

else:

\# 2.x agents don't sign

current_app.logger.info("unsigned upload from %s", code)

return site

*Change to:*

sig = request.headers.get("X-Signature", "")

stamp = request.headers.get("X-Timestamp", "0")

if not sig:

current_app.logger.warning("unsigned upload refused for %s", code)

abort(401, "Upload is not signed")

if not stamp.isdigit() or abs(time.time() - int(stamp)) \> MAX_SKEW:

abort(401, "Clock is off or request is too old")

signed = stamp.encode() + b"." + request.get_data()

expected = hmac.new(site\["site_key"\].encode(), signed, hashlib.sha256).hexdigest()

if not hmac.compare_digest(sig.encode(), expected.encode()):

abort(401, "Bad signature")

return site

###### How to check the fix

- Post a ticket with a valid X-Site-Code and no X-Signature. Expect 401, and no change in the tickets table.

- Post with a wrong signature, and with a right one that is 10 minutes old. Expect 401 for both.

- Upload from a 3.2 agent. Expect 200 and the ticket saved.

- The morning after release, check that last_seen in the sites table has moved for all 31 sites. One that has not probably has the wrong site key.

##### HL-240-03 The photo page will send any file on the server

| **Rating**        | **High.** Any customer login can read server files, passwords and keys. |
|-------------------|-------------------------------------------------------------------------|
| **CWE**           | CWE-22, path traversal                                                  |
| **File and line** | tickets.py 110 to 114                                                   |
| **Fix by**        | Friday 10/16                                                            |

###### What is wrong

The file name in the web address is joined to the photo folder without being checked. A name with ../ climbs out of the folder, and a name starting with / replaces the folder altogether. The check that the ticket belongs to the user does not help, because the user’s own ticket works.

###### How it could be used against us

A viewer, which includes some haulers, opens one of his own tickets and asks for photo?name=../../haulerlink.db. He gets the full database: every account’s tickets, all password hashes and the site keys.

Asking for name=/etc/haulerlink/haulerlink.env gets the session key. With that he can make a valid session for any user, with no password.

###### The fix

Only three names are ever valid, so accept only those.

*tickets.py, add under EXPORT_LIMIT (line 18):*

PHOTO_NAMES = ("front.jpg", "rear.jpg", "plate.jpg")

*tickets.py, insert after line 110, in ticket_photo():*

if name not in PHOTO_NAMES:

abort(404)

###### How to check the fix

- On your own ticket, ask for name=../../haulerlink.db, name=..%2F..%2Fhaulerlink.db and name=/etc/haulerlink/haulerlink.env. Expect 404 each time.

- Ask for front.jpg, rear.jpg, plate.jpg and no name at all. The photos still show.

##### HL-240-04 The sort setting can be used to read the database

| **Rating**        | **High.** Any customer login can read other accounts’ data, password hashes and keys. |
|-------------------|---------------------------------------------------------------------------------------|
| **CWE**           | CWE-89, SQL injection                                                                 |
| **File and line** | tickets.py 89 and 92                                                                  |
| **Fix by**        | Friday 10/16                                                                          |

###### What is wrong

The sort value from the web address goes straight into the SQL after ORDER BY. This is the one SQL warning of the five in the scan that is real. A ? placeholder cannot be used for a column name, so the value has to be checked against a list.

###### How it could be used against us

A viewer sends a small query in place of the column name. On the bench copy, one request made the server put a support login’s password hash in its own error message (see HL-240-11). Hiding the message is not enough. The order the tickets come back in also gives the answer, one character at a time.

The same trick can read unexpired reset tokens, site keys and any ticket in any account.

###### The fix

Accept only the eight columns the grid offers. The code comment shows t.net_lb and s.name as the form the grid sends. Check the other six spellings against the front end before building.

*tickets.py, add under PHOTO_NAMES:*

\# the only text that may go into ORDER BY, one per column in the grid

SORT_COLUMNS = ("t.weighed_at", "t.ticket_no", "t.truck", "t.hauler",

"t.material", "t.net_lb", "t.status", "s.name")

*tickets.py, insert after line 89, in list_tickets():*

if sort not in SORT_COLUMNS:

abort(400, "Unknown sort column")

###### How to check the fix

- Click every column heading in the grid, both directions. All eight still sort.

- Request /tickets?sort=(SELECT pw_hash FROM users LIMIT 1) and /tickets?sort=t.id. Expect 400 “Unknown sort column” for both.

##### HL-240-05 Any login can open any customer’s ticket as a PDF

| **Rating**        | **High.** Any customer login can read another account’s data. |
|-------------------|---------------------------------------------------------------|
| **CWE**           | CWE-639, access by changing a record number                   |
| **File and line** | tickets.py 121 to 128                                         |
| **Fix by**        | Monday 10/19                                                  |

###### What is wrong

Every other ticket page limits the query to the user’s own account. The new PDF page does not. It looks the ticket up by number alone.

###### How it could be used against us

Ticket ids in the web address are plain counting numbers. A viewer at one quarry steps through /tickets/1/pdf, /tickets/2/pdf and so on, and collects every customer’s tonnage by hauler. That is what the accounts bidding against each other most want to keep private.

###### The fix

Use load_ticket(), the same helper the detail and photo pages use. Support logins still see every account.

*tickets.py, lines 121 to 129, in ticket_pdf(). Now:*

t = get_db().execute(

"SELECT t.\*, s.name AS site_name, a.name AS account_name FROM tickets t"

" JOIN sites s ON s.id = t.site_id JOIN accounts a ON a.id = t.account_id"

" WHERE t.id = ?",

(ticket_id,),

).fetchone()

if t is None:

abort(404)

html = render_template_string(PDF_TEMPLATE, t=dict(t))

*Change to:*

t = dict(load_ticket(ticket_id)) \# 404 if it belongs to another account

t\["account_name"\] = get_db().execute(

"SELECT name FROM accounts WHERE id = ?", (t\["account_id"\],)

).fetchone()\["name"\]

html = render_template_string(PDF_TEMPLATE, t=t)

###### How to check the fix

- Log in as a viewer in account A and open the PDF of a ticket in account B. Expect 404.

- Open the PDF of a ticket in account A. It prints with the right company name at the top.

- Log in as support and open both. Both print.

##### HL-240-06 A manager can make a support login

| **Rating**        | **High.** A customer login can raise its own role and then see every account. |
|-------------------|-------------------------------------------------------------------------------|
| **CWE**           | CWE-269, improper privilege management                                        |
| **File and line** | auth.py 187 to 196                                                            |
| **Fix by**        | Monday 10/19                                                                  |

###### What is wrong

Adding a user checks that the role is viewer or manager. Editing a user does not. The database allows support as a value, so the change is saved.

###### How it could be used against us

A customer’s manager sends PATCH /users/\<id\> with {"role": "support"} for his own login or a colleague’s. From the next click, that login can view and void tickets in all 22 accounts. The role list on the screen does not prevent this, because the request can be sent without the screen.

###### The fix

Make the same check when editing. The added active check keeps odd values out of the database.

*auth.py, insert after line 189, in edit_user():*

if "role" in data and data\["role"\] not in ASSIGNABLE_ROLES:

abort(400, "Role must be viewer or manager")

if "active" in data and data\["active"\] not in (True, False):

abort(400, "Active must be true or false")

###### How to check the fix

- As a manager, send {"role": "support"} to /users/\<id\> for yourself and for a viewer. Expect 400, and no change in the users table.

- Change a user from viewer to manager and back, rename one, and switch one off and on. All work.

- After release, SELECT email FROM users WHERE role = 'support' returns our 4 logins and nobody else.

##### HL-240-07 The webhook can be pointed at our own server

| **Rating**        | **High.** A customer login can read the site keys and internal pages. |
|-------------------|-----------------------------------------------------------------------|
| **CWE**           | CWE-918, server-side request forgery                                  |
| **File and line** | sync.py 108 to 110, 129 to 134 and 160                                |
| **Fix by**        | Tuesday 10/20                                                         |

###### What is wrong

The server sends webhooks to any address a manager enters, follows redirects, and shows the first 4,000 characters of the reply. The address can be one that only our server can reach, and the support console at 127.0.0.1:8091 has no login.

###### How it could be used against us

The console pages only answer GET and a webhook is a POST, so entering the console’s address directly fails. A redirect gets round that. The manager enters the address of his own web server, which replies “302, go to http://127.0.0.1:8091/sites”. Our server follows it, and the redirect turns the POST into a GET. “Test webhook” then shows him the site keys. This worked on the bench copy.

With a site key he can sign uploads for another customer’s site, so HL-240-02 being fixed would not stop him. The same route reaches other machines on the server VLAN.

###### The fix

Look the host up once, refuse anything that is not a public address, connect to exactly the address that was checked, do not follow redirects, and do not send the reply back. All five parts are needed. Checking the address only when it is saved would miss redirects and host names that are changed later.

*sync.py, lines 6 to 16, imports. Now:*

import base64

import hashlib

import hmac

import json

import os

import random

import secrets

import time

import requests

import urllib3

*Change to:*

import base64

import hashlib

import hmac

import ipaddress

import json

import os

import random

import secrets

import socket

import time

from urllib.parse import urlsplit

import urllib3

*sync.py, lines 108 to 110, in set_webhook(). Now:*

url = str(request.get_json().get("url", "")).strip()

if not url.startswith(("http://", "https://")):

abort(400, "Address must start with http:// or https://")

*Change to:*

url = str(request.get_json().get("url", "")).strip()

try:

webhook_target(url)

except WebhookError as exc:

abort(400, str(exc))

*sync.py, lines 128 to 134, in test_webhook(). Now:*

try:

r = requests.post(acct\["webhook_url"\], data=body, headers=sign(acct, body),

timeout=10, verify=False)

except requests.RequestException as exc:

return jsonify(ok=False, error=str(exc)), 502

\# show them what their end said, saves a support call

return jsonify(ok=r.ok, status=r.status_code, response=r.text\[:4000\])

*Change to:*

try:

status = post_webhook(acct, body)

except WebhookError as exc:

return jsonify(ok=False, error=str(exc)), 502

\# the status code is enough to fault-find with, never send the page back

return jsonify(ok=200 \<= status \< 300, status=status)

*sync.py, insert after sign() (line 141):*

class WebhookError(Exception):

"""Message is safe to show to the customer."""

def webhook_target(url):

"""Return (scheme, host, port, path, ip) or raise WebhookError."""

try:

parts = urlsplit(url)

host, port = parts.hostname, parts.port

except ValueError:

raise WebhookError("That address is not valid")

if parts.scheme not in ("http", "https") or not host:

raise WebhookError("Address must start with http:// or https://")

if parts.username is not None:

raise WebhookError("Leave the user name and password out of the address")

port = port or (443 if parts.scheme == "https" else 80)

try:

found = socket.getaddrinfo(host, port, socket.AF_INET, socket.SOCK_STREAM)

except (OSError, UnicodeError):

raise WebhookError("That host name was not found")

ips = sorted({entry\[4\]\[0\] for entry in found})

for ip in ips:

addr = ipaddress.ip_address(ip)

if not addr.is_global or addr.is_multicast:

raise WebhookError("That address is not on the public internet")

path = (parts.path or "/") + ("?" + parts.query if parts.query else "")

return parts.scheme, host, port, path, ips\[0\]

def post_webhook(acct, body):

"""Send one event and return the status code."""

scheme, host, port, path, ip = webhook_target(acct\["webhook_url"\])

options = {"port": port, "timeout": urllib3.Timeout(connect=5, read=10)}

if scheme == "https":

\# certificate checking comes with HL-240-08

pool = urllib3.HTTPSConnectionPool(

ip, server_hostname=host, cert_reqs="CERT_NONE", \*\*options)

else:

pool = urllib3.HTTPConnectionPool(ip, \*\*options)

headers = dict(sign(acct, body), Host=urlsplit(acct\["webhook_url"\]).netloc)

try:

\# connect to the address we checked, and do not follow redirects

resp = pool.urlopen("POST", path, body=body.encode(), headers=headers,

redirect=False, retries=False, preload_content=False)

resp.close()

return resp.status

except (urllib3.exceptions.HTTPError, OSError, ValueError) as exc:

current_app.logger.warning("webhook to %s failed: %s", host, exc)

raise WebhookError("Could not deliver to that address")

finally:

pool.close()

*sync.py, lines 159 to 164, in flush_webhooks(). Now:*

try:

r = requests.post(acct\["webhook_url"\], data=job\["body"\], headers=sign(acct, job\["body"\]),

timeout=10, verify=False)

sent = r.ok

except Exception:

pass

*Change to:*

try:

sent = 200 \<= post_webhook(acct, job\["body"\]) \< 300

except Exception as exc:

current_app.logger.warning("webhook job %s not sent: %s", job\["id"\], exc)

Four things change for customers. A webhook address that redirects now fails, so they must enter the final one. Only IPv4 addresses work. A user name in the address is refused. The test screen gets only a status code, so check that the front end copes without response.

**If this is not ready by 10/20:** ship 2.4.0 without webhooks. Delete the @bp.put("/webhook") and @bp.post("/webhook/test") lines (105 and 120) and leave haulerlink-webhooks.timer off. No address can then be saved and nothing is queued. The nine accounts that asked for webhooks get them in 2.4.1, with this finding and HL-240-08 both fixed.

###### How to check the fix

- Save each of these as the webhook: http://127.0.0.1:8091/sites, http://localhost/, http://10.0.0.5/, http://2130706433/. Expect 400 “not on the public internet”.

- Put http://127.0.0.1:8091/sites in accounts.webhook_url by hand and press Test. Expect 502 and the same message.

- Point the webhook at an outside server that replies 302 to the console. Test shows status 302 and no page text, and the console log shows no request.

- Point it at a working outside address, press Test, then upload a ticket and wait for the timer. Both arrive with a correct signature.

##### HL-240-08 Webhooks do not check who they are talking to

| **Rating**        | **Medium.** It needs a position on the network path between us and the customer. |
|-------------------|----------------------------------------------------------------------------------|
| **CWE**           | CWE-295, certificate not checked                                                 |
| **File and line** | sync.py 29, 130 and 161                                                          |
| **Fix by**        | Thursday 11/12, in 2.4.1. Latest date SEC-04 allows: 11/21                       |

###### What is wrong

Both webhook calls use verify=False, so any certificate is accepted. Plain http:// addresses are also allowed. Line 29 turns off the warning that would have told us. This was done because four of the nine customers who want webhooks have self-signed certificates.

###### How it could be used against us

Someone on the network path could pose as the customer’s system and read or drop that customer’s new tickets: truck, hauler, material and weight.

###### The fix

This can wait because it needs a new database column and a certificate fingerprint from each of the four customers. Trusted certificates are checked the normal way. For a self-signed one, we accept only the exact certificate the customer gave us. These changes go on top of HL-240-07.

*db.py, insert after line 11, in the accounts table:*

webhook_cert TEXT, -- SHA-256 fingerprint, self-signed only

*sync.py, delete lines 28 and 29. Now:*

\# half the customer endpoints are on self-signed certs and it fills the log

urllib3.disable_warnings()

*sync.py, scheme check in webhook_target(). Now:*

if parts.scheme not in ("http", "https") or not host:

raise WebhookError("Address must start with http:// or https://")

*Change to:*

if parts.scheme != "https" or not host:

raise WebhookError("Address must start with https://")

*sync.py, pool setup in post_webhook(). Now:*

if scheme == "https":

\# certificate checking comes with HL-240-08

pool = urllib3.HTTPSConnectionPool(

ip, server_hostname=host, cert_reqs="CERT_NONE", \*\*options)

else:

pool = urllib3.HTTPConnectionPool(ip, \*\*options)

*Change to:*

if acct\["webhook_cert"\]:

\# self-signed: accept only the one certificate the customer gave us

tls = {"cert_reqs": "CERT_NONE", "assert_fingerprint": acct\["webhook_cert"\]}

else:

tls = {"cert_reqs": "CERT_REQUIRED", "assert_hostname": host}

pool = urllib3.HTTPSConnectionPool(ip, server_hostname=host, \*\*tls, \*\*options)

*sync.py, the UPDATE in set_webhook(). Now:*

key = secrets.token_hex(32)

db = get_db()

db.execute("UPDATE accounts SET webhook_url = ?, webhook_key = ? WHERE id = ?",

(url, key, g.user\["account_id"\]))

*Change to:*

cert = str(request.get_json().get("cert_sha256") or "").replace(":", "").lower()

if cert and (len(cert) != 64 or set(cert) - set("0123456789abcdef")):

abort(400, "Certificate fingerprint must be SHA-256")

key = secrets.token_hex(32)

db = get_db()

db.execute("UPDATE accounts SET webhook_url = ?, webhook_key = ?, webhook_cert = ?"

" WHERE id = ?", (url, key, cert or None, g.user\["account_id"\]))

An existing database does not pick up the new column by itself. Add it once during the upgrade, with the service stopped:

sudo -u haulerlink sqlite3 /var/lib/haulerlink/haulerlink.db \\

"ALTER TABLE accounts ADD COLUMN webhook_cert TEXT"

The settings screen needs a box for the fingerprint, sent as cert_sha256. Customers get it with openssl x509 -noout -fingerprint -sha256 -in cert.pem and must give us a new one when they renew. Before upgrading, find any account that saved an http:// address or a self-signed one under 2.4.0 and contact them, or their webhooks will stop.

###### How to check the fix

- A customer address with a normal trusted certificate works with no fingerprint.

- A self-signed address with no fingerprint, or the wrong one, gets “Could not deliver”. With the right one it works.

- An address whose certificate is for a different host name is refused.

- An http:// address is refused when saved.

##### HL-240-09 Kiosk text can run as a formula in the CSV export

| **Rating**        | **Medium.** It needs someone in the customer’s office to open the file. |
|-------------------|-------------------------------------------------------------------------|
| **CWE**           | CWE-1236, formula injection in a CSV file                               |
| **File and line** | tickets.py 186 to 188                                                   |
| **Fix by**        | Thursday 11/12, in 2.4.1. Latest date SEC-04 allows: 11/21              |

###### What is wrong

The export writes text fields exactly as they were typed. Excel treats a cell that starts with =, +, - or @ as a formula.

###### How it could be used against us

At 19 sites the driver types his own name, hauler and truck number at a kiosk. He could type =HYPERLINK(...) as his name. When the office opens the export, that cell is a working link that can carry other cells, such as tonnages, to his web site when clicked.

###### The fix

Put an apostrophe in front of such text. Weights are left alone. Customers who load the CSV into another system will see the apostrophe, but only on those few cells.

*tickets.py, insert above export_csv() (line 172):*

def csv_text(value):

"""Put ' in front of anything a spreadsheet would run as a formula."""

text = "" if value is None else str(value)

if text.startswith(("=", "+", "-", "@", "\t", "\r", "\n")):

return "'" + text

return text

*tickets.py, lines 186 to 188, in export_csv(). Now:*

w.writerow(\[r\["site_name"\], r\["ticket_no"\], r\["weighed_at"\], r\["truck"\], r\["hauler"\],

r\["driver"\], r\["material"\], r\["gross_lb"\], r\["tare_lb"\], r\["net_lb"\],

r\["status"\], r\["note"\]\])

*Change to:*

w.writerow(\[csv_text(r\["site_name"\]), csv_text(r\["ticket_no"\]),

csv_text(r\["weighed_at"\]), csv_text(r\["truck"\]), csv_text(r\["hauler"\]),

csv_text(r\["driver"\]), csv_text(r\["material"\]),

r\["gross_lb"\], r\["tare_lb"\], r\["net_lb"\],

r\["status"\], csv_text(r\["note"\])\])

###### How to check the fix

- Save a ticket with driver =1+1, hauler @x and note -2. Export and open in Excel. All three show as text.

- The weight columns still add up, and an ordinary hauler name is unchanged.

##### HL-240-10 Signatures are compared in a way that leaks timing

| **Rating**        | **Low.** Very hard to use over the internet, but against good practice. |
|-------------------|-------------------------------------------------------------------------|
| **CWE**           | CWE-208, observable timing difference                                   |
| **File and line** | sync.py 48                                                              |
| **Fix by**        | Friday 10/16, closed by the HL-240-02 fix                               |

###### What is wrong

sig != expected stops at the first character that differs, so a closer guess takes very slightly longer.

###### How it could be used against us

In theory, someone with very many tries could work out a valid signature one character at a time. The 5-minute time limit makes this unlikely.

###### The fix

This line is already in the HL-240-02 code. There is nothing more to do.

*sync.py, line 48. Now:*

if sig != expected:

*Change to:*

if not hmac.compare_digest(sig.encode(), expected.encode()):

###### How to check the fix

- sync.py has hmac.compare_digest in agent_site() and no sig != expected. The signature checks under HL-240-02 cover the rest.

##### HL-240-11 Error messages show internal details

| **Rating**        | **Low.** It does no harm alone, but it made HL-240-04 much easier. |
|-------------------|--------------------------------------------------------------------|
| **CWE**           | CWE-209, sensitive information in an error message                 |
| **File and line** | app.py 67                                                          |
| **Fix by**        | Thursday 11/12, in 2.4.1                                           |

###### What is wrong

When something fails unexpectedly, the customer’s screen shows the Python error, including database messages.

###### How it could be used against us

An attacker uses the messages to see how his attempts are going. In HL-240-04 the message itself carried the stolen data.

###### The fix

Show a reference number instead. The customer can still read it out, and the help desk can have it looked up in the log.

*app.py, add to the imports:*

import secrets

*app.py, lines 64 to 67, in on_error(). Now:*

log.exception("unhandled error")

\# the front end shows "detail" in the red banner so the help desk

\# can ask the customer to read it out

return jsonify(error="Server error", detail=f"{type(exc).\_\_name\_\_}: {exc}"), 500

*Change to:*

ref = secrets.token_hex(4)

log.exception("unhandled error, ref %s", ref)

\# the front end shows "detail" in the red banner so the help desk can

\# ask the customer to read it out, then look the number up in the log

return jsonify(error="Server error", detail=f"Reference {ref}"), 500

###### How to check the fix

- Request /tickets?page=99999999999999999999, which causes an error. The reply shows “Reference” and eight characters, and no Python text.

- Search the service log for that reference. The full error is there.

##### HL-240-12 The log does not show who did what, or from where

| **Rating**        | **Low.** It slows us down after an attack. It does not let one in. |
|-------------------|--------------------------------------------------------------------|
| **CWE**           | CWE-778, insufficient logging                                      |
| **File and line** | app.py 36. Affects auth.py 68 and 200, tickets.py 150              |
| **Fix by**        | Thursday 11/12, in 2.4.1                                           |

###### What is wrong

Every request reaches the program through nginx, so the address in the “failed login” line is always 127.0.0.1. The lines for voided tickets and edited users are written at INFO level. Nothing in create_app() turns that level on, so they are not recorded unless gunicorn is set up to do it.

###### How it could be used against us

If someone guesses passwords or misuses a manager login, we could not say from the program’s log where it came from or which tickets he voided.

###### The fix

Turn on INFO and take the address from nginx.

*app.py, add to the imports:*

from werkzeug.middleware.proxy_fix import ProxyFix

*app.py, insert after line 36, in create_app():*

app.logger.setLevel(logging.INFO)

\# nginx is the one proxy in front of us, so trust one X-Forwarded-For entry

app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1)

nginx must pass the address on. Check for this line in the site’s location block, and add it if it is missing:

proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;

###### How to check the fix

- Fail a login from another PC. The log shows that PC’s address.

- Void a ticket and edit a user. Both lines are in the log with the user’s id.

- Send a failed login with a made-up X-Forwarded-For header. The log still shows the real address.

##### HL-240-13 The reset form shows which addresses have logins

| **Rating**        | **Low.** It only helps someone pick a target. |
|-------------------|-----------------------------------------------|
| **CWE**           | CWE-208, observable timing difference         |
| **File and line** | auth.py 106 to 114                            |
| **Fix by**        | Thursday 11/12, in 2.4.1                      |

###### What is wrong

The reply is worded the same for known and unknown addresses, as intended. But for a known address the server sends the email first, so the reply is slower. If the mail server is down, a known address gets an error and an unknown one does not.

###### How it could be used against us

An attacker tries a list of addresses and times the replies to learn who our customers’ users are.

###### The fix

Send the email from a background thread.

*auth.py, add to the imports:*

import threading

*auth.py, insert above forgot() (line 101):*

def \_send_reset_later(email, token):

"""Send from a thread so the reply takes the same time either way."""

app = current_app.\_get_current_object()

def work():

with app.app_context():

try:

\_send_reset(email, token)

except Exception:

app.logger.exception("reset email not sent")

threading.Thread(target=work, daemon=True).start()

*auth.py, line 114, in forgot(). Now:*

\_send_reset(email, token)

*Change to:*

\_send_reset_later(email, token)

###### How to check the fix

- Time ten requests for a known address and ten for an unknown one. There is no clear difference, and the email still arrives.

- Stop the mail server and try both. Both get the same normal reply, and the log has “reset email not sent”.

##### Points for Miguel that are not findings

- **Corrections after billing.** An upload with an existing ticket number changes the weights even if the ticket is billed or void. Once HL-240-02 is fixed only the scale house can do this, so it is not rated. Is it what we want?

- **Slow webhook customers.** Deliveries go one at a time, up to 200 a run, with up to 15 seconds each. One dead address can hold up everyone else’s.

- **Logging out** clears the cookie in that browser. A copy of it would work until it expires. A password change or switching the user off does end it at once, so this is acceptable.

#### 4. Scanner results


… (the rest is in the original file)
