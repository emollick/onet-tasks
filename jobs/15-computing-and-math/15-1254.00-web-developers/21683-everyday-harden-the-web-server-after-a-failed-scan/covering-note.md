Cheryl,

The zip has the four config files, ready to drop in under the same names, and a one-page install note for Jesse (INSTALL.txt). No other files were added.

I tested the files on a copy of web1 with the same nginx version, stand-in pages, and PHP 8.3 instead of 8.2. I couldn't test real Stripe payments. Jesse's note has him place one small real order Thursday night and refund it.

**What you asked for**
1. **Scan:** All 12 failing items, plus the low and info items, are covered. I expect the rescan to pass. For the OpenSSH item, the fix is that port 22 no longer answers the public.
2. **Firewall:** It lets in only what's in Jesse's table. The old rules covered IPv4 only, so the database, SSH and staging were also open over IPv6. That is closed now.
3. **Content policy:** It is now enforced. Checkout, videos, map, analytics, the admin chart and Black River's calculator all loaded in my browser test. I left ChatPerch blocked. Its old tag is still on three support pages: `pressure-switch-adjust`, `control-box-wiring` and `winterizing`.
4. **Login:** Each address gets 6 tries right away, then one a minute. The shop and WireGuard get 21, then 20 a minute. Checked against Thursday's log, no customer or staff sign-in would have been blocked. The attacker's 3,237 tries would have dropped to roughly 450.
5. **/admin:** It opens only from the shop and over WireGuard. A phone on cell service will be refused.

**What I found in the log**
- **The login attack:** It came from 24 addresses, 10:52 pm to 1:34 am, and every try failed. The new limit slows this kind of attack but doesn't stop it. Staff should have long passwords that they don't use anywhere else.
- **Someone took two files:** At 6:04 am Friday, 198.19.201.17 downloaded `.git/config` and `info.php`. Jesse should check both for passwords or access tokens and change any he finds. My log covers only 16 hours, so earlier downloads are possible.

**Questions**
- Does the shop have guest Wi-Fi on the same internet address? If so, guests can reach the database port, SSH, staging and the `/admin` sign-in, because the firewall can't tell them from Lauren's PC. Guests would need a separate connection.
- Does Monique need SSH? Jesse's table doesn't list it for her, so she has `/admin` and staging only.

The file is `/work/output/web1-config-2026-07-23.zip`.
