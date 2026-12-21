# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## web1-log-review-2026.xlsx

[Open the file](output/web1-log-review-2026.xlsx) · Excel workbook, 16 KB

**Sheet: Readings**

| web1 weekly log review 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Red = over the limit. Amber = watch. No fill = fine. Every red or amber gets a row on Exceptions. Weeks 1 to 17 are in the spring copy of this file. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Check | Unit | Limit | W18 | W19 | W20 | W21 | W22 | W23 | W24 | W25 | W26 | W27 | W28 |
|   | Week starting Monday |   |   | 2026-04-27 | 2026-05-04 | 2026-05-11 | 2026-05-18 | 2026-05-25 | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 |
| Web server |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| W1 | Requests served | count | none | 21840 | 24215 | 23102 | 36918 | 23530 | 38240 | 24244 | 34018 | 25760 | 27912 | 42135 |
| W2 | Server errors (5xx) | count | see W3 | 3 | 5 | 2 | 6 | 4 | 7 | 3 | 5 | 4 | 3 | 21 |
| W3 | Server errors, share of requests | % | 0.1 | 0.01 | 0.02 | 0.01 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.02 | 0.01 | 0.05 |
| W4 | PHP response time, 95th percentile, week | s | 2 | 1.48 | 1.55 | 1.49 | 1.44 | 1.51 | 1.46 | 1.52 | 1.5 | 1.54 | 1.55 | 1.57 |
| W5 | PHP response time, 95th percentile, worst hour | s | 3 | 1.66 | 4.38 | 1.71 | 1.69 | 1.64 | 1.75 | 1.7 | 1.68 | 1.73 | 1.69 | 17.52 |
| W6 | PHP requests taking 5 s or more | count | 20 | 1 | 14 | 0 | 2 | 3 | 1 | 0 | 2 | 1 | 1 | 549 |
| P1 | PHP pool full (max\_children reached) | count | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Application |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A1 | App log entries at ERROR or above | count | 10 | 4 | 7 | 3 | 6 | 31 | 5 | 3 | 6 | 5 | 4 | 23 |
| A2 | Checkouts that failed and never completed | carts | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Database |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D1 | Slow queries (over 2 s) | count | 40 | 12 | 36 | 13 | 14 | 12 | 13 | 11 | 14 | 12 | 13 | 589 |
| Scheduled jobs and mail queue |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| J1 | Scheduled runs that did not start | count | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| J2 | Runs that failed and were not made good | count | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| J3 | Longest results-archive run | min | 60 | 22.8 | 23.6 | 24.9 | 26.7 | 28.9 | 31.6 | 34.2 | 36.9 | 40.1 | 43.6 | 48.6 |
| J4 | Longest mail queue wait | min | 10 | 1.2 | 2.1 | 0.9 | 5.8 | 26.3 | 6.4 | 1.1 | 5.9 | 1.3 | 0.8 | 7.7 |
| Server |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S1 | CPU, busiest 10 minutes | % | 85 | 47 | 58 | 46 | 48 | 47 | 49 | 46 | 48 | 47 | 48 | 62 |
| S2 | Memory available, lowest | % | 15 (minimum) | 43 | 38 | 43 | 42 | 43 | 41 | 42 | 42 | 43 | 42 | 33 |
| S3 | Swap used, highest | % | 25 | 4.6 | 5.1 | 3.9 | 4.4 | 4.8 | 5.2 | 5 | 3.8 | 4.3 | 4.7 | 5.1 |
| S4 | /var used, Sunday 06:00 | % | 80 | 62.9 | 64 | 65.2 | 66.3 | 67.5 | 68.7 | 69.9 | 71.1 | 72.4 | 73.9 | 75.2 |
| S5 | Out-of-memory kills | count | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S6 | Unplanned restarts | count | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
|   | Reviewed by |   |   | LW | LW | LW | LW | LW | LW | LW | LW | LW | LW |   |
|   | Date reviewed |   |   | 2026-05-04 | 2026-05-11 | 2026-05-18 | 2026-05-26 | 2026-06-01 | 2026-06-08 | 2026-06-15 | 2026-06-22 | 2026-06-29 | 2026-07-06 | 2026-07-13 |

**Sheet: Exceptions**

| Exceptions: readings over the limit or on watch |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No. | Week | Ref | When | What the logs show | Follow-up | Owner | Status |
| 1 | W19 | W5 | Tue 5 May, 12:00 to 12:15 | Queen City 5K sign-ups opened at noon. The register page took 3 to 5 s for about ten minutes. The slow log has the places-left count on registrations 23 times in that stretch. No errors, PHP pool did not fill, everyone who started a checkout finished it. Back to normal by 12:15. | Clyde to look at the places-left count before the next big opening.<br>13 July: not cleared. The same count held up the Sandbar opening on 7 July, see No. 4. | CT | Open |
| 2 | W22 | A1, J4 | Thu 28 May, 14:05 to 14:31 | Mail relay refused connections. 27 mail.failed entries in the app log. Confirmations queued and all went out once the relay came back, the last at 14:31. No mail lost. | None needed. Relay provider posted an outage for the same half hour. | LW | Closed 1 June |
| 3 | W25 | J2 | Wed 17 June, 04:00 and 04:15 | settlement-pull failed with a provider 503 and the automatic retry failed as well. The next night's run picked up both days (61 rows). | Checked the totals against the provider statement with Bonnie. They agree. | LW | Closed 22 June |
| 4 | W28 | W5, W6, P1, D1 | Tue 7 July, 11:59 to 12:02 | Sandbar Half sign-ups opened at noon. Register pages took up to 25 s; 331 of them took 5 s or more. Same cause as No. 1: the places-left count on registrations is in the slow log 414 times, up from 23 in W19. PHP pool full (24) at 11:59:42. 18 visitors gave up waiting on a page, 23 times between … | Stop the register page recounting places on every load (running total or an index), then test with a crowd before Tue 21 July, noon. Raising max\_children on its own would let more of the same counts run at once, not fix it. | CT (tbc) | Open |
| 5 | W28 | A1, A2, W5, W6, D1 | Tue 7 July, 12:03 to 12:06 | Second, separate fault, not seen in W19. Checkouts queued to update places\_held for their wave (163 slow log entries) and 19 hit the 10 s lock wait timeout and got a 500 page, 12:04:04 to 12:05:43. That was 18 carts. 15 got in on a later try, the last at 12:06:14. 3 never completed: C-47766 (wave … | Shorten the time each checkout holds the wave row (CheckoutService hold, line 118) and test together with No. 4 before 21 July. Look up the 3 carts, confirm no payment was taken, and give the names to Nadia. | CT (tbc) | Open |
| 6 | W28 | J1 | Wed 8 July, 05:05 | roster-export did not run. The server was off from 05:00 to 05:06 for the planned kernel update and snapshot, so the 05:05 start was missed and it was not run later. Race directors got no entry list on Wednesday, the morning after the Sandbar opening. Thursday's run sent all 5. | None needed for the lists. Keep planned restarts clear of 05:05. The next one, 12 August at 05:30, is. | CT | Closed 13 July |
| 7 | W28 | J3 | Sun 12 July, 02:30 to 03:18 | On watch. 48.6 min, inside the limit of 60. Up from 34.2 in W24, an average of 3.6 a week. At that pace 63.0 in W32 (week of 3 August). The job reports packing every file each night (41,208 files, 34.8G), so it grows with the archive. | See whether it can pack only what is new. Decide before the end of July. | CT (tbc) | Open |
| 8 | W28 | S4 | Sun 12 July, 06:00 | On watch. /var 75.2% used, inside the limit of 80. Up from 69.9 in W24, an average of 1.3 a week. At that pace 80.5 in W32 (week of 3 August). Most of the week's growth is the results archive, 33.8G on Monday to 34.8G on Sunday. | Move older results off /var or make the disk bigger. Decide before the end of July, together with No. 7. | CT (tbc) | Open |

**Sheet: How we measure**

| How each reading is taken |   |   |   |
|---|---|---|---|
| The week runs Monday 00:00 to Sunday 23:59 Burlington time. The app log is written in UTC. All the other logs are in local time. |   |   |   |
| Planned work on the Calendar tab is left out of the W readings and S6. |   |   |   |
| Red: over the limit (under it for S2). |   |   |   |
| Amber: inside the limit, but at the average weekly change over the last four weeks it would cross within the next four weeks. Only for the readings marked Yes under Trend watched. |   |   |   |
| Ref | Log | How | Trend watched |
| W1 | web1-access.log.gz | All lines for the week. |   |
| W2, W3 | web1-access.log.gz | Status 500 to 599. W3 is W2 divided by W1, two decimals. |   |
| W4 | web1-access.log.gz | 95th percentile of rt over PHP requests. PHP requests are the lines with a number in urt. Files nginx serves itself show urt=-. |   |
| W5 | web1-access.log.gz | Same, for each clock hour with at least 100 PHP requests. Enter the highest. |   |
| W6 | web1-access.log.gz | PHP requests with rt of 5 s or more. |   |
| P1 | web1-syslog.log | php-fpm "server reached pm.max\_children" lines. |   |
| A1 | web1-app.log | Entries at ERROR, CRITICAL, ALERT or EMERGENCY. A stack trace belongs to the entry above it. |   |
| A2 | web1-app.log | Carts with a checkout.failed and no later checkout.completed for the same cart by the end of the week. |   |
| D1 | web1-mariadb-slow.log | Number of entries. |   |
| J1 | web1-jobs.log | Runs due on the Server tab less runs started. Retries are not counted as due. A run missed because of planned work still counts, with the reason on Exceptions. |   |
| J2 | web1-jobs.log | Runs with a non-zero exit whose automatic retry did not succeed. |   |
| J3 | web1-jobs.log | Longest results-archive duration, in minutes. Limit is 60 so that it is clear of the 04:00 settlement pull with half an hour to spare. | Yes |
| J4 | web1-jobs.log | Highest longest\_wait in the hourly queue-stats lines, in minutes. |   |
| S1 | web1-sar.txt | 100 less the lowest %idle. |   |
| S2 | web1-sar.txt | Lowest kbavail divided by total memory (Server tab). | Yes |
| S3 | web1-sar.txt | Highest %swpused. |   |
| S4 | web1-jobs.log | Sunday 06:00 disk-report line for /var: used divided by 1K-blocks, one decimal. | Yes |
| S5 | web1-syslog.log | Kernel out-of-memory kills. |   |
| S6 | web1-syslog.log | Restarts of the server, or of nginx, php8.3-fpm or mariadb, outside planned work. The queue worker restarts itself every hour by design and is not counted. |   |

**Sheet: Calendar**

| Races, openings and planned work |   |   |   |
|---|---|---|---|
| Date | Time | What | Type |
| 2026-05-05 | 12:00 | Queen City 5K sign-ups open | Opening |
| 2026-05-13 | 05:30 to 05:45 | Monthly patches and restart (CT) | Planned work |
| 2026-05-23 | 08:00 | Queen City 5K, live results | Race |
| 2026-06-06 | 08:30 | Leddy Park Mile, live results | Race |
| 2026-06-10 | 05:30 to 05:45 | Monthly patches and restart (CT) | Planned work |
| 2026-06-20 | 08:00 | Shelburne Farm Road 10K, live results | Race |
| 2026-07-07 | 12:00 | Sandbar Half sign-ups open, first 400 places | Opening |
| 2026-07-08 | 05:00 to 05:15 | Kernel update, power-off snapshot and restart (CT) | Planned work |
| 2026-07-11 | 08:00 | Oakledge Sprint Triathlon, live results | Race |
| 2026-07-21 | 12:00 | Sandbar Half, remaining 300 places open | Opening |
| 2026-08-01 | 08:30 | Red Rocks Trail 5, live results | Race |
| 2026-08-12 | 05:30 to 05:45 | Monthly patches and restart (CT) | Planned work |
| 2026-08-22 | 09:00 | North Beach Mile, live results | Race |
| 2026-09-19 | 08:00 | Sandbar Half, live results | Race |

**Sheet: Server**

| web1 for reference |   |   |
|---|---|---|
| Item | Setting | Notes |
| Machine | 4 CPU, 8 GB, Ubuntu 24.04 | Total memory 8,132,404 kB. Swap 2 GB. |
| Disks | vda1 (/) and vdb1 (/var) | /var holds the database, uploads, results archive, dumps and logs. |
| nginx | fastcgi\_read\_timeout 30s | rt is total request time, urt is time waiting on PHP, both in seconds. 499 means the visitor gave up first. |
| PHP 8.3 (php-fpm) | pool www, pm.max\_children 24 | Logs to syslog. |
| MariaDB 10.11 | long\_query\_time 2, innodb\_lock\_wait\_timeout 10 | Slow log on. |
| App | Laravel, /var/www/register | One queue worker, for mail. |
| Visitor addresses | Last part set to 0 | Done by the script that pulls the logs. |
| Job: db-dump | Daily 01:15 |   |
| Job: results-archive | Daily 02:30 | Packs results and chip reads. |
| Job: settlement-pull | Daily 04:00 | Retries once after 15 minutes if it fails. |
| Job: roster-export | Daily 05:05 | Sends each race director the current entry list. |
| Job: disk-report | Daily 06:00 |   |
| Job: queue-stats | Hourly at 10 past | Covers the hour up to then. |

## web1-week-28-note.docx

[Open the file](output/web1-week-28-note.docx) · Word document, 38 KB

For Nadia Hicks, July 13, 2026

**The site ran properly all week except for about seven minutes around noon on Tuesday, when Sandbar sign-ups opened.** Expect the same on July 21 unless two faults are fixed first. Everything else was minor, and results for Saturday’s Oakledge race ran without trouble.

#### Tuesday noon: Marilyn’s questions

**How bad was it?** About 250 people came to the sign-up form between 11:59 and 12:06, and about 180 of them waited 5 seconds or more at least once. The longest wait was 25 seconds. Then 18 runners got an error when they submitted their sign-up: 14 got in on the second try and one on the third. It was back to normal by about 12:07.

**Did anyone get left out?** Three runners got the error and never finished. Places were still open until Friday at 4:46 pm, so they were not shut out on Tuesday, but they are not in the first 400 unless they signed up again another way. Clyde should be able to look them up by sign-up number. Up to ten more met slow pages and left without trying to sign up; we can’t tell who they were or whether the wait was the reason. All 400 who got in were sent a confirmation.

**Will July 21 go more smoothly?** Not as things stand. First, the form recounts the places left every time someone opens it, and the crowd swamped it. We saw this in May with the Queen City 5K, and it is still open on our list. Second, and new, people signing up for the same wave have to wait in line for a place, and anyone held 10 seconds gets an error. Both need fixing; a bigger server would not cure either.

#### What went over its limit

| **Reading**                                   | **Last week** | **Limit** | **What happened**                                                                                                                                            |
|-----------------------------------------------|---------------|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Page wait in the worst hour (95% were faster) | 17.5 sec      | 3 sec     | Tuesday noon                                                                                                                                                 |
| Pages taking 5 seconds or more                | 549           | 20        | Tuesday noon, all but two                                                                                                                                    |
| Times the site had no capacity to spare       | 1             | 0         | Tuesday, just before noon                                                                                                                                    |
| Slow database requests                        | 589           | 40        | Tuesday noon, all but 12                                                                                                                                     |
| Errors logged                                 | 23            | 10        | Tuesday noon, all but four; those four came right on a retry                                                                                                 |
| Sign-ups that failed and never finished       | 3             | 0         | Tuesday noon, the three runners above                                                                                                                        |
| Scheduled jobs missed                         | 1             | 0         | Wednesday’s 5:05 am entry lists to race directors. The server was off for planned work. Thursday’s went out, so directors saw Tuesday’s sign-ups a day late. |

#### What to keep an eye on

Two readings are within limits but on course to cross them in the first week of August. **The nightly results archive** took 49 minutes (limit 60), up from 34 four weeks earlier. **The data disk** is 75% full (limit 80%), mostly because that archive keeps growing.

#### To settle with Clyde on Tuesday

1.  Can both sign-up faults be fixed and tested with a pretend crowd by Friday, July 17? Until he says yes, I would tell Marilyn only that we know the causes and are working on them.

2.  If not, would the committee open the three waves at different times on July 21? Smaller crowds would ease both faults, though not remove them.

3.  Who are the three runners (C-47766, C-47768, C-47771), were they charged (the error came at the step that holds a place), and are they on the entry list already?

4.  By the end of July: trim the archive job, and move old results or enlarge the disk.
