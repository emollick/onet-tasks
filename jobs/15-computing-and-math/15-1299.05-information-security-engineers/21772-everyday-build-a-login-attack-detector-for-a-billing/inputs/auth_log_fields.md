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
