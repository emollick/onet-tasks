# web1 - what runs on it and who needs in

Jesse Lopez, updated July 21, 2026

Debian 12, nginx 1.22.1, OpenSSL 3.0, PHP 8.2-FPM, MariaDB 10.11. One VPS, no CDN
or proxy in front of it, so nginx sees real client addresses.

- Public IPv4: 203.0.113.42
- Public IPv6: 2001:db8:42:7::42 (www and the bare domain both have AAAA records)
- WireGuard: wg0 on the box, 10.8.0.1/24, UDP 51820

## Who connects, from where

| Who | From | Uses | Notes |
|---|---|---|---|
| Customers | anywhere, v4 and v6 | 80, 443 | |
| The shop on Nettleton Ave (Cheryl, Omar, Folake, Lauren, Randy, web desk) | 198.51.100.23 (static) | shop, /admin, staging on 8080, SSH | Everybody in the building goes out on this one address. IPv4 only. |
| Lauren's PC, QuickBooks sync | same office address | MariaDB 3306 (ODBC) | Nightly 8:30 pm. Nothing else connects to the database from outside. |
| Julia Lucas, Paragould | WireGuard 10.8.0.2 | /admin, staging, SSH | Home address changes, so always through the tunnel. |
| Monique Ross, at home Tue/Thu/Fri | WireGuard 10.8.0.3 | /admin, staging | |
| Jesse Lopez | WireGuard 10.8.0.4 | SSH, /admin, staging | |
| Midsouth Pump Distributors | 192.0.2.200 | SFTP on 22 | Drops the price file at 2:10 am. Key login, locked to its own folder. |
| ParcelBench (shipping labels) | 198.51.100.140 | GET /api/orders/export on 443 | Every 15 minutes, API key. |
| Stripe | many addresses | POST /webhooks/stripe on 443 | Signature checked in the app. |
| Uptime monitor | many addresses | GET /healthz on 443, and ping | |
| Let's Encrypt | anywhere | port 80, /.well-known/acme-challenge/ | certbot webroot, renews about every 60 days |

Anything not in this table doesn't need to reach the box.

The WireGuard laptops have www and staging pointed at 10.8.0.1 in their hosts file,
so nginx logs them as 10.8.0.x. The tunnel only goes to web1. It isn't used to get
anywhere else.

## Listening (ss -tulnp, trimmed)

```
udp  UNCONN  127.0.0.1:323       chronyd
udp  UNCONN  0.0.0.0:51820       (wireguard)
udp  UNCONN  [::]:51820          (wireguard)
tcp  LISTEN  0.0.0.0:22          sshd
tcp  LISTEN  [::]:22             sshd
tcp  LISTEN  0.0.0.0:80          nginx
tcp  LISTEN  [::]:80             nginx
tcp  LISTEN  0.0.0.0:443         nginx
tcp  LISTEN  [::]:443            nginx
tcp  LISTEN  0.0.0.0:8080        nginx
tcp  LISTEN  [::]:8080           nginx
tcp  LISTEN  *:3306              mariadbd
tcp  LISTEN  0.0.0.0:10000       perl (webmin)
tcp  LISTEN  127.0.0.1:25        master (postfix)
tcp  LISTEN  127.0.0.1:6379      redis-server
tcp  LISTEN  127.0.0.53:53       systemd-resolved
```

Webmin is left over from the old setup. Nobody uses it.

## The shop app

- Lives in /var/www/shop, which is a git checkout. index.php in the top folder is the
  front controller and the only PHP file that should ever be requested by URL. No passwords
  in the repo. Settings and keys are in /etc/shop, outside the web folder.
- info.php in the same folder is left from the 8.2 upgrade. Not needed.
- Staff and customers sign in at the same page, /account/login. A wrong password
  comes back 422, a good one 302.
- /uploads/ holds spec sheets and photos. People open them from links on the product
  pages or from links we email them. Nobody browses the folders.
- munin on the box reads https://www.cacheriverwellsupply.com/nginx_status every five
  minutes. On the box that name resolves to 127.0.0.1.
- Browser CSP reports go to /csp-report. The app saves them to a table. The export I
  gave you rolls the shop pages up as /product/*, /catalog/* and so on, and leaves off
  query strings.
- I took the static files, /csp-report and /healthz lines out of the access log.
  Everything else is as nginx wrote it.

## What the pages pull in from other companies

- Stripe: card fields on /checkout, including the bank's 3-D Secure pop-up
- Google Analytics 4: every public page
- Google Fonts: every public page
- YouTube (no-cookie player): install videos on product and support pages
- Google Maps: the map on /contact
- Chart.js from jsDelivr: /admin/reports only
- ChatPerch: the chat bubble. We dropped it in April. A few old support pages may
  still have the tag.

Going the other way, Black River Farmers Co-op shows our pump sizing calculator
(/tools/pump-sizing) in a frame on their site, https://www.blackriverfarmerscoop.com.
The calculator doesn't use a login or a session. Nobody else frames our pages.

## Other names on the domain

- staging.cacheriverwellsupply.com - staging, plain http on 8080, same box
- gauge.cacheriverwellsupply.com - the demo well-level gauge on the counter. Its own
  device, http only, the maker has no https for it. Customers look at it on their phones.
- crwellsupply.com - old name, forwards to the shop. Only ever printed as http, and
  the certificate doesn't cover it. The certificate covers www and the bare
  cacheriverwellsupply.com (RSA 2048, Let's Encrypt).

## Loading changes

Same file names, same paths as the headers in each file. I have the VPS console if SSH
goes away.
