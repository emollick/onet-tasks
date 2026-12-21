Ms. Mendez,

The four files for maumeebendlinen.com are complete and ready to load on Saturday. They follow IS-214 rev. 5 and worksheet rev. 4.

**What I checked**
- **nginx:** I ran the configuration on nginx 1.24 with a stand-in certificate. I requested every line of the Web tab on the bare domain and www, over http and https, and also tested careers. Every first answer was the listed destination or the 410.
- **Address map:** It has 95 addresses. I compared it by script with the Mail tab and the Buckeye account export, and there were no differences. The closed addresses and their aliases, 13 in all, are left out and will be refused.
- **Zone and `main.cf`:** I compared these with the sources, but had no BIND or Postfix here to test them. `acqload` will be their first syntax check.

**Please note when loading**
- The zone serial is 2026051601. If loading moves from Saturday, the serial and the date in `main.cf` should change to match.
- In `main.cf` I also updated the "Last change" comment at the top. Otherwise only the two acquired-domain lists changed.
- Some outside servers may keep using Buckeye's name servers for about two days after you change the delegation. Mail can still arrive in the old mailboxes during that time. Someone should check them through at least Monday, May 18, and again before the account closes on May 30.

**One question for Mr. Reed**
- Where should `/pay.php` and `/account/` send customers after September 30? Both go to the LinenTrack portal, which is needed only until then, and the worksheet names no later destination.

**Changes due later**

| Date | Change |
|---|---|
| May 23 | Raise the 300-second TTLs to 3600. |
| After June 30 | Remove the three RouteTally names and its SPF include. SPF becomes `v=spf1 -all` and DMARC becomes `p=reject`. |
| After September 30 | Remove `orders` and the Let's Encrypt CAA record, and redirect the two pages above. |
| After December 31 | Remove `plantvpn` and `dosing`. |
| After May 31, 2027 | Remove the Google verification record. |

**One reading of the worksheet**
- It allows a closing slash only for `/clean`, so I kept to that. Folder names typed without their slash, such as `/account` or `/news`, go to the Toledo page as "anything else".

The files are in `output/`:
- `db.maumeebendlinen.com`
- `maumeebendlinen.com.conf`
- `virtual.d/maumeebendlinen.com`
- `main.cf`
