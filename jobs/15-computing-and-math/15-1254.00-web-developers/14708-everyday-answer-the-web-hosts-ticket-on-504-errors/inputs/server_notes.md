# bsm-web01 notes (Ravi)

Last updated 14 Jul 2026

## Stack

- Corvane Managed VPS 2, Ubuntu 24.04, nginx, PHP 8.3 (FPM), MySQL 8.0. Server clock is UTC.
- Main site, customer portal and quote form all run from `/var/www/bsm`. Pages are PHP. No CDN or proxy in front.
- `/portal/cert.php` reads the stored certificate, stamps the download date on it and sends the PDF.
- `/healthz.php` prints `ok` and exits. It loads none of our code and makes no database call.
- PHP-FPM: `pm = dynamic`, `pm.max_children = 12`. nginx `fastcgi_read_timeout 60s`. Both set by Corvane when the server was built (Mar 2025), not touched since.

## Logs

Copied 14 Jul, about 5:10 pm. They cover 1 Jul 00:00 to 14 Jul 23:59 UTC.

| File | What it is |
|---|---|
| `access.log` | nginx access log, UTC. Static files and `/healthz.php` are not logged |
| `error.log` | nginx error log, includes PHP messages, UTC |
| `php-fpm.log` | PHP-FPM service log, UTC |
| `sar_jul01-14.txt` | sysstat CPU, load and memory, 10 minute averages, UTC. The time on each line is the end of the interval |
| `uptime_monitor_incidents.csv` | Outside monitor, all incidents 1 to 14 Jul. Our account is set to Pacific time |

End of each access log line: `rt` = total request time in seconds, `urt` = time waiting for PHP, `rid` = request ID. The log line is written when the request finishes.

`k=` in a `cert.php` address is the download token. Whoever has the link can open that certificate for 30 days, no login.

## Deployments and changes, 2026

| Date (Pacific) | Change |
|---|---|
| 12 May | Portal 3.6: due list page |
| 9 Jun | Accreditation page, new scope PDF |
| 2 Jul, 4:40 to 4:44 pm | Portal 3.7: certificate list paging. Site in maintenance mode (503) during the deployment |

Nothing since 2 Jul. No changes to cron, database schema or settings.

## Scheduled jobs (ours)

| Time (UTC) | Job |
|---|---|
| 10:15 daily | Database and certificate store backup to off-site storage |

## To do

- `CertList.php` line 88, dynamic property notice. There since we moved here from PHP 7.4 in Mar 2025. Harmless, the page still loads. Fix goes in portal 3.8 (August).
