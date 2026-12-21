# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HSW01\_Replacement\_Recommendation.docx

[Open the file](output/HSW01_Replacement_Recommendation.docx) · Word document, 96 KB

**To:** Lauren Howell **From:** Sven Guerrero **Date:** February 12, 2026

#### Recommendation

Buy **Option B, the FP-R8 server from Franklin Peak**, on a 36-month term. It costs **\$570 a month** with patching, backup, firewall and VPN included, and **\$250 one time**. The budget is \$650 and \$1,000. Of the five offers, it is the only one that can carry the spring 2028 load, stays in budget and can be running before this busy season. Spring 2028 is the last full season in the term.

It will run Ubuntu 24.04, the Apache 2.4 web server, PHP 8.3 and the MySQL 8.4 database, with release 5.3 of BranchLink, the software that links the portal to our ERP. We should not switch to nginx as part of this move.

Two things are needed from us: the **signed order on Friday, February 13**, and a **separate written notice by February 27** that we are not renewing HSW01. Without the notice, the old agreement renews for 12 months at \$229 a month.

#### Dates we have to hit

| **Date (2026)**      | **What happens**                                                                                                                                                    |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fri, Feb 13          | Sign the order for Option B. Franklin Peak has it in stock and needs five business days. Send the HSW01 notice as soon as they confirm the order and handover date. |
| Fri, Feb 20          | Last day to order and still have two weeks to build and test before the fallback weekend.                                                                           |
| Mon, Feb 23          | Server handed over, assuming Presidents Day does not count. The 36 months and billing start.                                                                        |
| Fri, Feb 27          | Last working day to send the HSW01 notice to contracts@franklinpeakdata.com. The contract deadline is Sunday, March 1. The quote also expires February 27.          |
| Thu, Mar 5           | Go or no-go, after a full test on the new server.                                                                                                                   |
| **Sat-Sun, Mar 7-8** | **Move the sites,** starting 9 pm Saturday. Clocks go forward at 2 am Sunday, so overnight jobs are run by hand.                                                    |
| Sat-Sun, Mar 14-15   | Fallback weekend, and the last one before our March 16 to July 31 freeze on server changes.                                                                         |
| Tue, Mar 31          | HSW01 agreement ends. Until then it stays on as the fallback.                                                                                                       |

#### How the five offers compare

| **Offer**       | **Highest month** | **36-month total** | **CPU, April 2028 (limit 65%)** | **Memory, April 2028 (limit 80%)** | **Verdict**                                                |
|-----------------|-------------------|--------------------|---------------------------------|------------------------------------|------------------------------------------------------------|
| A: HSW01, 32 GB | \$424             | \$15,339           | 110%                            | 156%                               | Too small from the first spring                            |
| **B: FP-R8**    | **\$570**         | **\$20,770**       | **55%**                         | **78%**                            | **Buy**                                                    |
| C: FP-R16       | \$750             | \$27,450           | 28%                             | 39%                                | Over budget; ready March 20 to 27, after the freeze starts |
| Caprock CV-8    | \$554             | \$18,942           | 110%                            | 156%                               | Too small from the first spring                            |
| Caprock CV-16   | \$770             | \$26,718           | 55%                             | 78%                                | Over budget; same capacity as B                            |

The starting point is the busiest weekday hour on record: 6 am on Monday, April 21, 2025, when HSW01’s processor was 74% busy. Roger’s forecast has April 2028 orders at 1.5 times April 2025, and traffic has been growing with orders. Processors handle work in threads. HSW01 has 8 and Option B has 16.

(picture: Bar chart. Threads kept busy in the busiest hour: 5.9 in April 2025, 6.8 in 2026, 7.9 in 2027, 8.8 in 2028. The 65% limit is 5.2 for an 8-thread server and 10.4 for a 16-thread server.)

Processor threads kept busy in the busiest hour. Dashed lines are our 65% limit.

Option B has room for 18% more traffic than the forecast. The forecast has growth slowing from last year’s 20% to 10% by 2028. If it does not slow, Option B would reach 66% in spring 2028, just over our line. If memory gets tight, Option B can go to 128 GB for \$48 more a month.

#### Why not just add memory to what we have?

That is Option A. It would save \$146 a month against Option B, but the portal would still be short of capacity this April.

- **What went wrong.** In 95 hours last spring, HSW01 ran all 100 of the page-building processes it allows. Those processes and the database need about 18 GB, and the server has 16 GB. It fell back on its disks, and the slowest pages took more than 8 seconds.

- **32 GB is still not enough.** The sites need about 36 GB this April and 48 GB by April 2028.

- **Memory does not fix the processor.** It will be about 85% busy at the peak this April. Our limit is 65%.

- **The drives are from 2019.** They have used 71% of their rated life, pass our 75%-full limit this August and fill up in late 2027.

- **The software is out of support.** The operating system has had no security fixes since May 2025. Support for the database ends in April, and for the current BranchLink release on June 30. Fixing that on HSW01 means rebuilding it in place with both sites down and no second server to fall back on.

#### What goes on it

| **Component**    | **HSW01 today**  | **New server**              | **Security fixes until**                              |
|------------------|------------------|-----------------------------|-------------------------------------------------------|
| Operating system | Ubuntu 20.04     | Ubuntu 24.04 LTS            | April 2029, after the term ends                       |
| Web server       | Apache 2.4.41    | Apache 2.4 (Ubuntu package) | No end date announced                                 |
| PHP              | 8.2              | 8.3                         | December 31, 2027; **upgrade needed**                 |
| Database         | MySQL 8.0        | MySQL 8.4 LTS               | April 2032                                            |
| ERP connector    | BranchLink 5.2.1 | BranchLink 5.3              | 18 months after 5.4 is released, so early to mid 2028 |

BranchLink decides most of this. Release 5.3 does not support PHP 8.4, and BranchLink does not support MariaDB at all. PHP 8.2 and MySQL 8.0 both stop getting fixes this year, which breaks our 12-month rule.

**One upgrade falls inside the term.** PHP 8.3 must be replaced by December 31, 2027. Plan for BranchLink 5.4 and PHP 8.4 together on the weekend of October 2, 2027. Ubuntu 24.04 comes with PHP 8.3, not 8.4, so Franklin Peak needs to confirm beforehand that it will patch 8.4. PHP 8.4 then runs to December 31, 2028, about eight weeks short of the end of the term, so the next step belongs in the plan for the next server.

#### Should we go to nginx now? No

- **It would not fix the hang.** Images and other files are 69% of requests but, going by typical response times, only about 4% of the processing. Nearly all the rest is PHP and the database, which nginx does not change.

- **It adds risk to a two-week build.** nginx ignores the nine Apache rule files on our sites. They hold 212 redirects, the password on the vendor documents, and rules that two WordPress plugins write for themselves. All of it would have to be rewritten and retested.

- **We can get most of the benefit with Apache.** Today every image request ties up a full PHP process. The new setup runs PHP separately (PHP-FPM), so it no longer will.

nginx is a sound product and BranchLink supports it. Alan can raise it again after July 31 as its own project.

#### Costs and risks to know about

- **Two bills during the move.** HSW01 is billed through March 31. February and March together come to about \$470 over \$650 a month, including the \$250 setup. That fits in the \$1,000.

- **Sales tax is not in the quotes.** At the full 8.25% local rate, Option B would be \$617 a month, still in budget. With tax and the extra memory it would be \$669, which is not.

- **BranchLink maintenance runs out October 31, 2026.** We need it for release 5.4. We have no renewal price, and it is not in the \$570.

- **If both March weekends are missed,** the freeze holds us until August, and HSW01 ends March 31. We should ask Franklin Peak now for a month-to-month price on HSW01, to use only if needed.

- **Recovery is inside our limit, but not by much.** Replacing a failed server and restoring the data would take about 7 of the 8 hours we allow by the end of the term. We will time a test restore before the move.

#### Build spec for the order: Option B, FP-R8

Quote FP-26-0217, 36-month term. Hueco Irrigation Supply. Serves www.huecoirrigation.com and pro.huecoirrigation.com.

| **Hardware and services**  | **What to supply**                                                                                                                                              | **Monthly**  |
|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| Server FP-R8               | AMD EPYC 4344P, 8 cores / 16 threads; 64 GB DDR5 ECC; 2 x 960 GB NVMe in RAID 1; 1 Gbps port, 10 TB a month. One-time setup \$250.00                            | \$385.00     |
| Managed OS                 | Ubuntu 24.04 LTS (x86-64) install, patching, 24/7 monitoring. Package sources to cover: Ubuntu 24.04 and Oracle’s MySQL 8.4 LTS repository (repo.mysql.com)     | \$95.00      |
| Managed firewall + VPN     | Site-to-site VPN to HQ, Doniphan Drive, with TCP 8443 to the ERP. Web ports 80 and 443 open; SSH from HQ and Franklin Peak only. Copy the HSW01 rate limit rule | \$25.00      |
| Offsite backup, up to 1 TB | Nightly to San Antonio, 30 daily copies, starting after the 1 to 3 am jobs finish. About 340 GB at the start, 620 GB by the end of the term                     | \$65.00      |
| **Total**                  | **Private link to HSW01 until March 31 at no charge (section 4.5)**                                                                                             | **\$570.00** |

| **Software**       | **Version**                                  | **Source and notes**                                                                                                                                          |
|--------------------|----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Operating system   | Ubuntu 24.04 LTS                             | Host name HSW02. Time zone America/Denver. One ext4 file system on the RAID 1 pair, 4 GB swap, vm.swappiness 10                                               |
| Web server         | Apache 2.4                                   | Ubuntu package. Do not install nginx                                                                                                                          |
| PHP                | 8.3, PHP-FPM                                 | Ubuntu packages, standard (not thread-safe) build: fpm, cli, bcmath, curl, gd, intl, mbstring, memcached, mysql, opcache, xml, zip. No third-party PHP source |
| Database           | MySQL 8.4 LTS                                | Oracle repository. Not MariaDB or Percona                                                                                                                     |
| memcached          | Ubuntu package                               | 2048 MB, localhost only                                                                                                                                       |
| Installed by Hueco | BranchLink 5.3, ionCube Loader 13.3 or later | BranchLink needs a new key for the new host name. Stop branchlinkd on HSW01 before starting it here                                                           |

| **Starting settings**   | **Values**                                                                                                                                                                                                                                                |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Apache: event MPM       | mod_php and prefork off. ServerLimit 16, StartServers 4, ThreadsPerChild 25, **MaxRequestWorkers 400**, MinSpareThreads 75, MaxSpareThreads 250, MaxConnectionsPerChild 10000                                                                             |
| Apache: general         | KeepAlive On, KeepAliveTimeout 5, Timeout 75. Modules proxy_fcgi, setenvif, rewrite, headers, expires, ssl, http2. AllowOverride All on the two site folders, so the nine .htaccess files keep working. Move any php_value lines in them to the PHP pools |
| PHP-FPM: portal pool    | pm dynamic, **pm.max_children 130**, start_servers 30, min_spare 20, max_spare 50, max_requests 1000                                                                                                                                                      |
| PHP-FPM: WordPress pool | pm dynamic, **pm.max_children 20**, start_servers 4, min_spare 2, max_spare 6, max_requests 1000                                                                                                                                                          |
| PHP: both pools         | memory_limit 256M, request_terminate_timeout 60s, slow log at 5s. OPcache: memory_consumption 256, interned_strings_buffer 32, max_accelerated_files 30000, revalidate_freq 60, jit off. Load ionCube before OPcache                                      |
| MySQL: memory           | **innodb_buffer_pool_size 28G**, innodb_buffer_pool_instances 8, innodb_buffer_pool_dump_pct 75, max_connections 250                                                                                                                                      |
| MySQL: safety           | innodb_flush_log_at_trx_commit 1, sync_binlog 1, innodb_redo_log_capacity 8G, binlog_expire_logs_seconds 604800, slow log at 1 second, localhost only. Nightly dump to disk before the offsite backup                                                     |
| MySQL: accounts         | All on caching_sha2_password; mysql_native_password stays off. This changes **branchlink** (after 5.3 is installed) and **report_ro**; test the nightly report                                                                                            |

Memory at these settings in April 2028: 48 GB of 62 GB usable, or 78%. PHP takes 150 processes at 88 MB each.

**Please confirm in writing:** the handover date; that Managed OS patches MySQL from Oracle’s repository (section 4.4); a month-to-month price for HSW01 after March 31, if we need it; and send the October 2025 SOC 2 Type II report.

## HSW01\_Replacement\_Sizing\_and\_Cost.xlsx

[Open the file](output/HSW01_Replacement_Sizing_and_Cost.xlsx) · Excel workbook, 914 KB

**Sheet: Summary**

| HSW01 replacement: sizing and 36-month cost |   |   |   |   |   |
|---|---|---|---|---|---|
| Buy Option B, FP-R8 from Franklin Peak. It is the only one of the five that meets the sizing rules, the budget and the March dates. |   |   |   |   |   |
|   | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 |
| Threads / memory | 8 / 32 GB | 16 / 64 GB | 32 / 128 GB | 8 / 32 GB | 16 / 64 GB |
| CPU, busiest hour of April 2028 (limit 65%) | 1.1019 | 0.551 | 0.2755 | 1.1019 | 0.551 |
| Memory, same hour (limit 80%) | 1.556 | 0.778 | 0.389 | 1.556 | 0.778 |
| Disk full, end of term (limit 75%) | 1.3309 | 0.6601 | 0.3293 | 0.7457 | 0.7457 |
| Hours to recover from a total failure (limit 8) | 7.101 | 7.101 | 7.101 | 2.6508 | 2.6508 |
| Average month | 424 | 570 | 750 | 526.169 | 742.169 |
| Highest month (budget \$650) | 424 | 570 | 750 | 553.615 | 769.615 |
| One-time setup (budget \$1,000) | 75 | 250 | 450 | 0 | 0 |
| 36-month total | 15339 | 20770 | 27450 | 18942.1 | 26718.1 |
| Meets the sizing rules | FAIL | Pass | Pass | FAIL | Pass |
| Live before the March 16 freeze | In place only | Yes | No | Yes | Yes |
| Buy? | No | BUY | No | No | No |
| Where things are |   |   |   |   |   |
| Inputs | Quote prices, measured figures and assumptions. Change a yellow cell and everything follows |   |   |   |   |
| Peaks | Busiest hours by month, from the metrics export |   |   |   |   |
| Forecast | Roger's forecast rebuilt, and the growth factor |   |   |   |   |
| Growth | Disk, backup and traffic for each month of the term |   |   |   |   |
| Database | Which tables have to fit in memory |   |   |   |   |
| Sizing | CPU, memory, disk and recovery for each offer; first spring; what if growth is faster |   |   |   |   |
| Cost | 36 months for each offer, budget check, the March overlap |   |   |   |   |
| Software | Support dates against go-live and the end of the term |   |   |   |   |
| Requirements | Our hosting requirements, line by line |   |   |   |   |
| Metrics | The hourly export the Peaks sheet reads |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yellow cells are typed in from the source named beside them. Everything else in the workbook is calculated from these. |   |   |   |   |   |   |   |
| Measured on HSW01 and fixed assumptions |   |   |   |   |   |   |   |
| Item | Value | Source or reason |   |   |   |   |   |
| HSW01 processor threads | 8 | Inventory 1, lscpu |   |   |   |   |   |
| PHP memory per process, average (MB) | 88 | Inventory 3, smaps Pss, 22 processes |   |   |   |   |   |
| PHP memory per process, largest seen (MB) | 131 | Inventory 3. Used only for the stress line in Sizing |   |   |   |   |   |
| mysqld memory beyond the buffer pool today (GB) | 0.9 | Inventory 4: 6.9 resident less 6.0 pool |   |   |   |   |   |
| mysqld memory beyond the pool, new server (GB) | 2.5 | Assumption. Scaled up from 0.9 for the larger pool and more connections |   |   |   |   |   |
| Buffer pool setting on the new server (GB) | 28 | Chosen. Must cover the daily tables in Sizing |   |   |   |   |   |
| branchlinkd (GB) | 1.2 | BranchLink requirements section 4 (0.95 today) |   |   |   |   |   |
| memcached setting (GB) | 2 | Chosen. 0.9 in use today x growth = about 1.35; it holds the logins, so leave room |   |   |   |   |   |
| Apache (event) plus shared PHP opcode cache (GB) | 0.75 | Assumption |   |   |   |   |   |
| Operating system, agent, cron (GB) | 1 | Inventory 5: about 0.9 today |   |   |   |   |   |
| Share of installed memory the system can use | 0.9708 | Inventory 1: 15,906 MB seen of 16 GB fitted |   |   |   |   |   |
| MySQL connections, highest seen | 118 | Inventory 4 |   |   |   |   |   |
| Disk used at end of January 2026 (GiB) | 280.5 | Metrics export, last reading; df shows 281G on Feb 6 |   |   |   |   |   |
| Disk used on January 1, 2025 (GiB) | 211.6 | Metrics export, first reading |   |   |   |   |   |
| Allowance for database redo log and nightly dump (GiB) | 30 | Assumption. Not on HSW01 today |   |   |   |   |   |
| OS and log files that sit on the system disk (GiB) | 22 | Inventory 1: 14G + 8G. Matters for Caprock only |   |   |   |   |   |
| File system size as a share of raw disk | 0.9831 | Inventory 1: 434G file system on a 441G array |   |   |   |   |   |
| HSW01 file system size (GiB) | 434 | Inventory 1, df |   |   |   |   |   |
| Swap partition on the new server (GiB) | 4 | Chosen, same as HSW01 |   |   |   |   |   |
| CPU limit, busiest hour | 0.65 | Hosting Requirements 1.2 |   |   |   |   |   |
| Memory limit, busiest hour | 0.8 | Hosting Requirements 1.3 |   |   |   |   |   |
| Disk limit at end of term | 0.75 | Hosting Requirements 1.4 |   |   |   |   |   |
| Time allowed to be back in service (hours) | 8 | Hosting Requirements 3.1 |   |   |   |   |   |
| Budget per month | 650 | Lauren, Feb 10 |   |   |   |   |   |
| One-time budget | 1000 | Lauren, Feb 10 |   |   |   |   |   |
| Go-live date | 2026-03-08 | Cutover weekend March 7-8 |   |   |   |   |   |
| Term starts (handover date) | 2026-02-23 | Order Feb 13 + 5 business days, Presidents Day not counted |   |   |   |   |   |
| Sales tax rate for the stress check | 0.0825 | Assumption: full El Paso rate on everything. Quotes exclude tax |   |   |   |   |   |
| The five offers |   |   |   |   |   |   |   |
| Item | Unit | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 | Source |
| Processor threads or vCPU | count | 8 | 16 | 32 | 8 | 16 | Both quotes, section 1. One vCPU counts as one thread (Requirements 1.2) |
| Memory installed | GB | 32 | 64 | 128 | 32 | 64 | Both quotes |
| Mirrored disk, one side | GB decimal | 480 | 960 | 1920 |   |   | Franklin Peak. Caprock disk is sized in Growth |
| NVMe or equivalent, mirrored? |   | No, SATA | Yes | Yes | Yes | Yes | Option A reuses the 2019 drives |
| Traffic included | GB a month | 5000 | 10000 | 20000 | 2000 | 2000 | Both quotes |
| Price over the allowance | \$ per GB | 0.02 | 0.02 | 0.02 | 0.05 | 0.05 | Both quotes |
| Server list price | \$ a month | 239 | 385 | 565 | 290 | 530 | Both quotes |
| Commitment discount, server only |   | 0 | 0 | 0 | 0.1 | 0.1 | Caprock sections 1 and 2 |
| Managed OS | \$ a month | 95 | 95 | 95 | 125 | 125 | Both quotes, section 2 |
| Firewall and VPN | \$ a month | 25 | 25 | 25 | 38 | 38 | Both quotes, section 2 |
| Backup, flat tier up to 1 TB protected | \$ a month | 65 | 65 | 65 | 0 | 0 | Franklin Peak. Data protected stays between 250 GB and 1 TB all term, see Growth |
| Backup, per GB stored | \$ a month | 0 | 0 | 0 | 0.05 | 0.05 | Caprock |
| GB stored per GB protected | x | 0 | 0 | 0 | 1.6 | 1.6 | Caprock section 2 |
| Block storage | \$ per GB a month | 0 | 0 | 0 | 0.1 | 0.1 | Caprock |
| One-time setup | \$ | 75 | 250 | 450 | 0 | 0 | Both quotes |
| Server replacement after total failure | hours | 4 | 4 | 4 | 0.17 | 0.17 | Franklin Peak section 3; Caprock under 10 minutes |
| Restore speed | GB an hour | 200 | 200 | 200 | 250 | 250 | Both quotes, section 3 |

**Sheet: Peaks**

| Busiest hours measured on HSW01 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Weekdays only, so the August 16-17 scraper (a weekend) is left out. Blank rows from the July 12-13 agent outage count for nothing. |   |   |   |   |   |   |   |   |   |
| Month | Busiest weekday hour, requests | CPU in that hour | Highest waiting on disk | Highest swap in use (MB) | Slowest 95th percentile page (sec) | Most Apache processes busy | Hours at the 100-process limit | Traffic out (GB) | Disk used, month end (GiB) |
| 202501 | 56506 | 0.362 | 0.074 | 0 | 0.362 | 65 | 0 | 499.71 | 215.2 |
| 202502 | 81446 | 0.52 | 0.073 | 397 | 1.298 | 85 | 0 | 576.99 | 219.4 |
| 202503 | 110125 | 0.675 | 0.149 | 2497 | 6.929 | 100 | 8 | 849.54 | 225.4 |
| 202504 | 119019 | 0.737 | 0.169 | 3054 | 8.292 | 100 | 34 | 1061.12 | 233.1 |
| 202505 | 113885 | 0.709 | 0.156 | 2827 | 7.719 | 100 | 31 | 1023.12 | 240.5 |
| 202506 | 112226 | 0.691 | 0.155 | 2724 | 7.456 | 100 | 20 | 943.61 | 247.3 |
| 202507 | 96220 | 0.598 | 0.106 | 1549 | 4.42 | 100 | 2 | 854.99 | 253.5 |
| 202508 | 88220 | 0.541 | 0.071 | 1184 | 2.617 | 95 | 0 | 802.7 | 259 |
| 202509 | 85188 | 0.509 | 0.075 | 758 | 1.915 | 94 | 0 | 727.67 | 264.2 |
| 202510 | 76581 | 0.469 | 0.073 | 204 | 0.904 | 82 | 0 | 706.89 | 269.3 |
| 202511 | 69399 | 0.456 | 0.074 | 0 | 0.454 | 76 | 0 | 506.95 | 273 |
| 202512 | 60111 | 0.405 | 0.073 | 0 | 0.362 | 64 | 0 | 496.16 | 276.5 |
| 202601 | 69386 | 0.427 | 0.072 | 0 | 0.452 | 74 | 0 | 556.95 | 280.5 |
| All months | 119019 | 0.737 | 0.169 | 3054 | 8.292 | 100 | 95 | 1061.12 | 280.5 |
| Busiest hour | 2025-04-21 06:00 |   |   |   |   |   |   |   |   |
| The limit of 100 was reached in 95 weekday hours from March to July 2025. The Apache error log shows the same counts: 8, 34, 31, 20, 2. |   |   |   |   |   |   |   |   |   |
| CPU per request does not rise when the server swaps, so more memory alone would not bring the CPU figure down. Average CPU points per 10,000 weekday requests: |   |   |   |   |   |   |   |   |   |
| Requests from | to | Hours | CPU points per 10,000 requests |   |   |   |   |   |   |
| 60000 | 80000 | 370 | 6.2844 |   |   |   |   |   |   |
| 80000 | 100000 | 145 | 6.1942 |   |   |   |   |   |   |
| 100000 | 130000 | 72 | 6.1423 |   |   |   |   |   |   |
| Growth check: weekday 6 to 8 am traffic, January 2026 against January 2025 |   |   |   |   |   |   | 0.1271 |   |   |
| This fits the 15% order growth Roger has for 2026, so orders are used to scale traffic, as his note 5 says. |   |   |   |   |   |   |   |   |   |
| Request type | Share of requests | Median time (ms) | Share of processing time |   |   |   |   |   |   |
| Images, files, PDFs | 0.69 | 6 | 0.0349 |   |   |   |   |   |   |
| Portal pages (PHP) | 0.19 | 410 | 0.6566 |   |   |   |   |   |   |
| Price lookups (PHP) | 0.09 | 290 | 0.22 |   |   |   |   |   |   |
| WordPress (PHP) | 0.03 | 350 | 0.0885 |   |   |   |   |   |   |
| Access log, week of April 14, 2025 (Inventory 3). An estimate, because it uses medians. It is why changing the web server would not fix the hang. |   |   |   |   |   |   |   |   |   |

**Sheet: Forecast**

| Portal orders and the growth factor |   |   |   |   |   |
|---|---|---|---|---|---|
| Rebuilt from Roger's workbook of January 22. His growth rates and branch orders are the yellow cells. |   |   |   |   |   |
| Growth over prior year | 2026 | 2027 | 2028 |   |   |
| Existing branches | 0.15 | 0.12 | 0.1 |   |   |
| Alamogordo, orders per average month (opens Jun 2026) | 110 | 230 | 270 |   |   |
| Midland, orders per average month (opens Feb 2027) | 0 | 190 | 360 |   |   |
| Month | 2025 actual | 2026 | 2027 | 2028 | Factor, 2028 over 2025 |
| Jan | 5014 | 5766 | 6602 | 7497 | 1.4952 |
| Feb | 6362 | 7316 | 8527 | 9512 | 1.4951 |
| Mar | 9254 | 10642 | 12403 | 13837 | 1.4952 |
| Apr | 11568 | 13303 | 15504 | 17296 | 1.4952 |
| May | 10990 | 12638 | 14730 | 16433 | 1.4953 |
| Jun | 9833 | 11443 | 13179 | 14703 | 1.4953 |
| Jul | 8965 | 10433 | 12016 | 13405 | 1.4953 |
| Aug | 8483 | 9871 | 11370 | 12684 | 1.4952 |
| Sep | 7905 | 9199 | 10595 | 11820 | 1.4953 |
| Oct | 7326 | 8525 | 9819 | 10955 | 1.4954 |
| Nov | 5784 | 6731 | 7752 | 8649 | 1.4953 |
| Dec | 4916 | 5720 | 6588 | 7350 | 1.4951 |
| Total | 96400 | 111587 | 129085 | 144141 |   |
| Roger's totals | 96400 | 111587 | 129085 | 144141 |   |
| Difference | 0 | 0 | 0 | 0 |   |
| April factor over April 2025 | 1 | 1.15 | 1.3402 | 1.4952 |   |
| April is the busiest month. The last full busy season (mid-March to end of July) inside a term that ends in late February 2029 is spring 2028. If handover slipped into late March the term would touch early spring 2029; Roger says to carry the 2028 month, so the answer would be the same. |   |   |   |   |   |

**Sheet: Growth**

| Month by month: disk, backup and traffic |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Disk grows with orders. Term month 1 is March 2026 and month 36 is February 2029; 2029 months carry the 2028 figure. |   |   |   |   |   |   |   |   |   |   |   |   |
| Disk growth, GiB per 1,000 orders (Jan 2025 to Jan 2026) |   |   |   |   | 0.6744 |   |   |   |   |   |   |   |
| Daily-table growth, GB per 1,000 orders (Feb 2025 to Jan 2026) |   |   |   |   | 0.0278 |   |   |   |   |   |   |   |
| Month | Term month | Orders | Disk used, files (GiB) | With allowance (GiB) | HSW01 full | Option B full | Option C full | Data to back up (GB) | Caprock block storage bought (GB) | Caprock storage \$ | Caprock backup \$ | Traffic out (GB) |
| 2026-02-01 |   | 7316 | 285.434 | 315.434 | 0.7268 | 0.3605 | 0.1798 | 338.695 | 450 | 45 | 27.0956 | 663.511 |
| 2026-03-01 | 1 | 10642 | 292.611 | 322.611 | 0.7433 | 0.3687 | 0.1839 | 346.401 | 450 | 45 | 27.7121 | 976.962 |
| 2026-04-01 | 2 | 13303 | 301.582 | 331.582 | 0.764 | 0.3789 | 0.189 | 356.034 | 450 | 45 | 28.4827 | 1220.27 |
| 2026-05-01 | 3 | 12638 | 310.105 | 340.105 | 0.7837 | 0.3887 | 0.1939 | 365.185 | 500 | 50 | 29.2148 | 1176.54 |
| 2026-06-01 | 4 | 11443 | 317.822 | 347.822 | 0.8014 | 0.3975 | 0.1983 | 373.471 | 500 | 50 | 29.8777 | 1098.11 |
| 2026-07-01 | 5 | 10433 | 324.858 | 354.858 | 0.8176 | 0.4055 | 0.2023 | 381.026 | 500 | 50 | 30.4821 | 994.993 |
| 2026-08-01 | 6 | 9871 | 331.515 | 361.515 | 0.833 | 0.4132 | 0.2061 | 388.174 | 500 | 50 | 31.0539 | 934.039 |
| 2026-09-01 | 7 | 9199 | 337.719 | 367.719 | 0.8473 | 0.4202 | 0.2096 | 394.835 | 500 | 50 | 31.5868 | 846.785 |
| 2026-10-01 | 8 | 8525 | 343.468 | 373.468 | 0.8605 | 0.4268 | 0.2129 | 401.008 | 550 | 55 | 32.0807 | 822.582 |
| 2026-11-01 | 9 | 6731 | 348.007 | 378.007 | 0.871 | 0.432 | 0.2155 | 405.882 | 550 | 55 | 32.4706 | 589.952 |
| 2026-12-01 | 10 | 5720 | 351.865 | 381.865 | 0.8799 | 0.4364 | 0.2177 | 410.024 | 550 | 55 | 32.8019 | 577.306 |
| 2027-01-01 | 11 | 6602 | 356.317 | 386.317 | 0.8901 | 0.4415 | 0.2203 | 414.805 | 550 | 55 | 33.1844 | 657.975 |
| 2027-02-01 | 12 | 8527 | 362.068 | 392.068 | 0.9034 | 0.4481 | 0.2235 | 420.98 | 550 | 55 | 33.6784 | 773.341 |
| 2027-03-01 | 13 | 12403 | 370.432 | 400.432 | 0.9227 | 0.4576 | 0.2283 | 429.961 | 550 | 55 | 34.3969 | 1138.63 |
| 2027-04-01 | 14 | 15504 | 380.888 | 410.888 | 0.9467 | 0.4696 | 0.2343 | 441.188 | 600 | 60 | 35.295 | 1422.16 |
| 2027-05-01 | 15 | 14730 | 390.822 | 420.822 | 0.9696 | 0.4809 | 0.2399 | 451.854 | 600 | 60 | 36.1483 | 1371.3 |
| 2027-06-01 | 16 | 13179 | 399.71 | 429.71 | 0.9901 | 0.4911 | 0.245 | 461.397 | 600 | 60 | 36.9118 | 1264.7 |
| 2027-07-01 | 17 | 12016 | 407.813 | 437.813 | 1.0088 | 0.5003 | 0.2496 | 470.098 | 600 | 60 | 37.6079 | 1145.96 |
| 2027-08-01 | 18 | 11370 | 415.481 | 445.481 | 1.0265 | 0.5091 | 0.254 | 478.332 | 650 | 65 | 38.2665 | 1075.88 |
| 2027-09-01 | 19 | 10595 | 422.626 | 452.626 | 1.0429 | 0.5173 | 0.2581 | 486.004 | 650 | 65 | 38.8803 | 975.289 |
| 2027-10-01 | 20 | 9819 | 429.248 | 459.248 | 1.0582 | 0.5248 | 0.2618 | 493.114 | 650 | 65 | 39.4491 | 947.441 |
| 2027-11-01 | 21 | 7752 | 434.476 | 464.476 | 1.0702 | 0.5308 | 0.2648 | 498.727 | 650 | 65 | 39.8982 | 679.439 |
| 2027-12-01 | 22 | 6588 | 438.919 | 468.919 | 1.0805 | 0.5359 | 0.2673 | 503.498 | 650 | 65 | 40.2798 | 664.911 |
| 2028-01-01 | 23 | 7497 | 443.975 | 473.975 | 1.0921 | 0.5417 | 0.2702 | 508.927 | 650 | 65 | 40.7141 | 747.173 |
| 2028-02-01 | 24 | 9512 | 450.39 | 480.39 | 1.1069 | 0.549 | 0.2739 | 515.814 | 700 | 70 | 41.2652 | 862.673 |
| 2028-03-01 | 25 | 13837 | 459.721 | 489.721 | 1.1284 | 0.5597 | 0.2792 | 525.834 | 700 | 70 | 42.0667 | 1270.27 |
| 2028-04-01 | 26 | 17296 | 471.385 | 501.385 | 1.1553 | 0.573 | 0.2859 | 538.359 | 700 | 70 | 43.0687 | 1586.54 |
| 2028-05-01 | 27 | 16433 | 482.468 | 512.468 | 1.1808 | 0.5857 | 0.2922 | 550.258 | 750 | 75 | 44.0206 | 1529.84 |
| 2028-06-01 | 28 | 14703 | 492.383 | 522.383 | 1.2036 | 0.597 | 0.2978 | 560.905 | 750 | 75 | 44.8724 | 1410.95 |
| 2028-07-01 | 29 | 13405 | 501.424 | 531.424 | 1.2245 | 0.6073 | 0.303 | 570.612 | 750 | 75 | 45.6489 | 1278.43 |
| 2028-08-01 | 30 | 12684 | 509.978 | 539.978 | 1.2442 | 0.6171 | 0.3079 | 579.797 | 750 | 75 | 46.3837 | 1200.22 |
| 2028-09-01 | 31 | 11820 | 517.949 | 547.949 | 1.2626 | 0.6262 | 0.3124 | 588.356 | 800 | 80 | 47.0685 | 1088.05 |
| 2028-10-01 | 32 | 10955 | 525.337 | 555.337 | 1.2796 | 0.6347 | 0.3166 | 596.288 | 800 | 80 | 47.7031 | 1057.05 |
| 2028-11-01 | 33 | 8649 | 531.17 | 561.17 | 1.293 | 0.6413 | 0.3199 | 602.551 | 800 | 80 | 48.2041 | 758.058 |
| 2028-12-01 | 34 | 7350 | 536.126 | 566.126 | 1.3044 | 0.647 | 0.3228 | 607.874 | 800 | 80 | 48.6299 | 741.818 |
| 2029-01-01 | 35 | 7497 | 541.182 | 571.182 | 1.3161 | 0.6528 | 0.3257 | 613.303 | 800 | 80 | 49.0642 | 747.173 |
| 2029-02-01 | 36 | 9512 | 547.597 | 577.597 | 1.3309 | 0.6601 | 0.3293 | 620.19 | 800 | 80 | 49.6152 | 862.673 |
| Highest or last |   |   | 547.597 | 577.597 | 1.3309 | 0.6601 | 0.3293 | 620.19 | 800 | 80 | 49.6152 | 1586.54 |
| Average |   |   |   |   |   |   |   |   |   | 63.6111 | 38.5579 |   |
| Caprock storage is bought in 50 GB steps, enough to stay at or under 75% full at each month end. It can be enlarged with the server running. |   |   |   |   |   |   |   |   |   |   |   |   |
| The 30 GiB allowance is in the percentages. Without it HSW01 passes 75% full in: |   |   |   |   |   |   |   | 2026-08-01 |   |   |   |   |
| and is completely full in: |   |   |   |   |   |   |   | 2027-11-01 |   |   |   |   |

**Sheet: Database**

| Which tables have to fit in memory |   |   |   |   |   |
|---|---|---|---|---|---|
| Requirements 1.3: tables the sites read every day must fit in the buffer pool. Logs and the archive do not. |   |   |   |   |   |
| Table | Use | Feb 2025 (GB) | Feb 2026 (GB) | Read daily? | Daily, Feb 2026 (GB) |
| order\_lines | portal/website | 3.9 | 4.9 | Yes | 4.9 |
| price\_matrix | portal/website | 4.4 | 4.6 | Yes | 4.6 |
| invoices | portal/website | 2 | 2.6 | Yes | 2.6 |
| inventory\_snapshot | portal/website | 1.5 | 1.7 | Yes | 1.7 |
| orders | portal/website | 1.2 | 1.5 | Yes | 1.5 |
| products | portal/website | 0.8 | 0.9 | Yes | 0.9 |
| wp\_hueco (all tables) | portal/website | 0.4 | 0.6 | Yes | 0.6 |
| customers | portal/website | 0.35 | 0.4 | Yes | 0.4 |
| cart\_items | portal/website | 0.25 | 0.3 | Yes | 0.3 |
| audit\_log | log, nightly report only | 5.6 | 7.8 | No | 0 |
| order\_lines\_archive | archive, frozen | 6.6 | 6.6 | No | 0 |
| api\_request\_log | log, debugging only | 3.3 | 5.1 | No | 0 |
| All tables |   | 30.3 | 37 |   |   |
| Daily tables only |   | 14.8 | 17.5 |   |   |
| Today 17.5 GB of daily tables share a 6 GB pool. The rest comes off the disk, which is why the hit rate fell to 93.8% in the mornings of April 14-18, 2025. |   |   |   |   |   |

**Sheet: Sizing**

| Sizing for the last spring in the term |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Busiest weekday hour of April 2025, scaled by forecast orders to April 2028, tested against each offer. |   |   |   |   |   |   |   |
| 1. What the sites will need, by spring |   |   |   |   |   |   |   |
| Busiest weekday hour | April 2025 (measured) | April 2026 | April 2027 | April 2028 | How |   |   |
| Growth factor over April 2025 | 1 | 1.15 | 1.3402 | 1.4952 | Forecast, row 26 |   |   |
| Requests in the hour | 119019 | 136870 | 159515 | 177952 | Peaks, April 21, 2025 at 6 am |   |   |
| Processor threads kept busy | 5.896 | 6.7803 | 7.9021 | 8.8155 | 73.7% of 8 threads, scaled |   |   |
| Threads needed to stay at 65% | 9.0708 | 10.4312 | 12.1571 | 13.5622 | Row 8 / 65% |   |   |
| Daily tables that must fit in memory (GB) | 15.5555 | 18.3688 | 21.637 | 25.3663 | Feb 2026 size plus growth per 1,000 orders |   |   |
| PHP processes | 100 | 115 | 135 | 150 | 100 busy processes scaled, rounded up to 5. The limit of 100 was reached, so real demand was a little higher; moving images and files off PHP gives that back |   |   |
| 2. Memory needed in April 2028 (GB) |   |   |   |   |   |   |   |
| MySQL buffer pool | 28 | Covers row 10, April 2028 |   |   |   |   |   |
| MySQL beyond the pool | 2.5 | Inputs |   |   |   |   |   |
| PHP processes | 12.8906 | Processes x 88 MB |   |   |   |   |   |
| Apache and PHP opcode cache | 0.75 | Inputs |   |   |   |   |   |
| branchlinkd | 1.2 | Vendor figure |   |   |   |   |   |
| memcached | 2 | Inputs |   |   |   |   |   |
| Operating system | 1 | Inputs |   |   |   |   |   |
| Total committed | 48.3406 |   |   |   |   |   |   |
| For comparison, HSW01 at its limit in April 2025 | 18.2437 | 100 PHP + 6.9 MySQL + 0.95 branchlinkd + 0.9 memcached + 0.9 OS, on a 15.5 GB server. This is the hang |   |   |   |   |   |
| 3. Each offer against the requirements, April 2028 or end of term |   |   |   |   |   |   |   |
|   |   | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 | Requirement |
| CPU in the busiest hour |   | 1.1019 | 0.551 | 0.2755 | 1.1019 | 0.551 | 1.2: at or under 65% |
| CPU result |   | FAIL | Pass | Pass | FAIL | Pass | Over 100% means the work does not fit in the hour |
| Memory the system can use (GB) |   | 31.0664 | 62.1328 | 124.266 | 31.0664 | 62.1328 | Installed less what firmware and kernel take |
| Memory committed |   | 1.556 | 0.778 | 0.389 | 1.556 | 0.778 | 1.3: at or under 80% |
| Memory result |   | FAIL | Pass | Pass | FAIL | Pass |   |
| Disk full at end of term |   | 1.3309 | 0.6601 | 0.3293 | 0.7457 | 0.7457 | 1.4: at or under 75%. Caprock storage is bought to fit |
| Disk result |   | FAIL | Pass | Pass | Pass | Pass | 1.4: also NVMe or equivalent, mirrored |
| Busiest month of traffic (GB) |   | 1586.54 | 1586.54 | 1586.54 | 1586.54 | 1586.54 | Same for all |
| Traffic over the allowance (GB) |   | 0 | 0 | 0 | 0 | 0 | Zero means no extra charge |
| Hours to replace the server and restore, end of term |   | 7.101 | 7.101 | 7.101 | 2.6508 | 2.6508 | 3.1: 8 hours |
| Recovery result |   | Pass | Pass | Pass | Pass | Pass | Franklin Peak leaves about an hour for checks. Test it |
| Passes all four |   | FAIL | Pass | Pass | FAIL | Pass |   |
| 4. First spring, April 2026: would the small servers do for now? |   |   |   |   |   |   |   |
|   |   | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 |   |
| CPU in the busiest hour |   | 0.8475 | 0.4238 | 0.2119 | 0.8475 | 0.4238 | A and CV-8 are already over 65% in the first spring |
| Memory needed with the pool cut to fit the 2026 daily tables (GB) | 36.3328 |   |   |   |   |   |   |
| Memory committed |   | 1.1695 | 0.5848 | 0.2924 | 1.1695 | 0.5848 |   |
| 5. How wrong can we be? Option B, April 2028 |   |   |   |   |   |   |   |
| Check | Result | Meaning |   |   |   |   |   |
| Most growth over April 2025 that stays at 65% CPU | 1.7639 | Forecast is the April 2028 factor in row 6 |   |   |   |   |   |
| Room above the forecast | 0.1797 | Traffic can beat the forecast by this much |   |   |   |   |   |
| CPU if existing branches keep growing at the 2025 rate each year | 0.6609 | Roger has growth slowing from 19.7% to 15, 12 and 10%. If it does not, B is just over the line in the last spring |   |   |   |   |   |
| Memory if every PHP process were the largest seen | 0.8794 | Over 80% but under 100%: no swapping |   |   |   |   |   |
| Memory if PHP needed 180 processes | 0.8195 | 180 is the trend with no limit and images still counted. Same conclusion |   |   |   |   |   |
| Memory with the 128 GB upgrade | 0.389 | \$48 a month, one-hour shutdown, no setup fee |   |   |   |   |   |
| MySQL connections needed | 176.429 | Setting is 250 |   |   |   |   |   |

**Sheet: Cost**

| 36-month cost of all five offers |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Server, patching, backup, firewall and VPN, storage, traffic and setup (Requirements 5.1). Sales tax not included, as quoted. |   |   |   |   |   |   |
| Monthly, average over the term | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 | Note |
| Server, list price | 239 | 385 | 565 | 290 | 530 |   |
| Commitment discount | 0 | 0 | 0 | -29 | -53 | Caprock 10%, on the virtual server only |
| Managed OS (patching, monitoring) | 95 | 95 | 95 | 125 | 125 |   |
| Firewall and VPN | 25 | 25 | 25 | 38 | 38 |   |
| Offsite backup | 65 | 65 | 65 | 38.5579 | 38.5579 | Franklin Peak by data protected; Caprock by data stored, 1.6 times |
| Block storage | 0 | 0 | 0 | 63.6111 | 63.6111 | Caprock, grows with the data |
| Traffic over the allowance | 0 | 0 | 0 | 0 | 0 | None of the five goes over |
| Average month | 424 | 570 | 750 | 526.169 | 742.169 |   |
| First month | 424 | 570 | 750 | 496.712 | 712.712 |   |
| Highest month | 424 | 570 | 750 | 553.615 | 769.615 |   |
| 36-month total | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 | Note |
| 36 months | 15264 | 20520 | 27000 | 18942.1 | 26718.1 |   |
| One-time setup | 75 | 250 | 450 | 0 | 0 |   |
| Total over the term | 15339 | 20770 | 27450 | 18942.1 | 26718.1 |   |
| Difference from Option B | -5431 | 0 | 6680 | -1827.91 | 5948.09 |   |
| Against the budget | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 | Note |
| Every month at or under \$650 | Pass | Pass | FAIL | Pass | FAIL | Highest month tested |
| Setup at or under \$1,000 | Pass | Pass | Pass | Pass | Pass |   |
| Left over each month | 226 | 80 | -100 | 96.3848 | -119.615 |   |
| Meets the sizing rules | FAIL | Pass | Pass | FAIL | Pass | From Sizing |
| Can go live before the March 16 freeze | In place only | Yes | No | Yes | Yes | A: rebuilt on the same machine with the sites down, nothing to fall back to. C: 5 to 6 weeks to build, so March 20-27 |
| Buy? | No | BUY | No | No | No |   |
| Checks on Option B | Amount |   |   |   |   |   |
| With sales tax at the full local rate, per month | 617.025 | Stress check only. Tax status is on file with Franklin Peak |   |   |   |   |
| With the 128 GB memory upgrade, per month | 618 | \$48.00 a month, Franklin Peak section 1 |   |   |   |   |
| With both, per month | 668.985 | Over \$650. Ask Barbara before buying the upgrade if tax applies |   |   |   |   |
| Today's bill, per month | 414 | Franklin Peak section 2 |   |   |   |   |
| Option B less today's bill, per month | 156 |   |   |   |   |   |
| Two bills during the move | February | March | Note |   |   |   |
| HSW01, through March 31 | 414 | 414 | Franklin Peak 4.3 |   |   |   |
| Option B from handover | 122.143 | 570 | Assumes February is prorated by day |   |   |   |
| Setup | 250 | 0 |   |   |   |   |
| Total | 786.143 | 984 |   |   |   |   |
| Above \$650 a month | 136.143 | 334 | 470.143 | together, which fits inside the \$1,000 one-time money |   |   |
| Not in the totals: Option C would also need HSW01 for another 12 months, because C arrives after the freeze starts and could not go live before August. |   |   |   |   |   |   |
| HSW01 renewed for 12 months, with its services | 4968 |   |   |   |   |   |
| Outside this comparison: BranchLink maintenance after October 31, 2026. No price in the papers. |   |   |   |   |   |   |
| CV-8 can be enlarged to CV-16 at any time, but it is over the CPU and memory limits from the first spring, so the CV-16 price is the one that counts. |   |   |   |   |   |   |

**Sheet: Software**

| Software: what is supported, and until when |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Security dates from version\_support\_dates.csv (month-only dates taken as month end). BranchLink combinations from BL-SR-31, January 12, 2026. |   |   |   |   |   |   |   |
| Go-live | 2026-03-08 | 12 months after | 2027-03-08 | Term ends | 2029-02-22 |   |   |
| Component | Version | Security fixes until | 12 months after go-live? | Whole term? | BranchLink 5.3 supports? | Use it? | Why |
| Ubuntu LTS | 20.04 | 2025-05-31 | No | No | No | No | On HSW01 now. Out of support since May 2025 |
| Ubuntu LTS | 22.04 | 2027-04-30 | Yes | No | Yes | No | Clears the 12-month rule by weeks; would need replacing mid-term |
| Ubuntu LTS | 24.04 | 2029-04-30 | Yes | Yes | Yes | USE | Outlasts the term |
| PHP | 8.2 | 2026-12-31 | No | No | Yes | No | On HSW01 now. Under 10 months left at go-live |
| PHP | 8.3 | 2027-12-31 | Yes | No | Yes | USE, upgrade | Ships with Ubuntu 24.04. Upgrade due by Dec 31, 2027 |
| PHP | 8.4 | 2028-12-31 | Yes | No | No | No | Needs BranchLink 5.4, planned for the second half of 2026 |
| PHP | 8.5 | 2029-12-31 | Yes | Yes | No | No | Not on any BranchLink release listed |
| MySQL | 8.0 | 2026-04-30 | No | No | Yes | No | On HSW01 now. Ends seven weeks after go-live |
| MySQL | 8.4 LTS | 2032-04-30 | Yes | Yes | Yes | USE | From Oracle's repository for Ubuntu 24.04. Supported by 5.3 and 5.4 |
| MariaDB | 10.11 LTS | 2028-02-28 | Yes | No | No | No | BranchLink does not support MariaDB at all |
| MariaDB | 11.4 LTS | 2029-05-31 | Yes | Yes | No | No | BranchLink does not support MariaDB at all |
| Apache httpd | 2.4 | No end date | Yes | Yes | Yes | USE | No end date announced. Ubuntu 24.04 patches its 2.4.58 to April 2029 |
| nginx (Ubuntu package) | 1.24 | 2029-04-30 | Yes | Yes | Yes | Not chosen | Would qualify. Not chosen: see the memo |
| nginx (nginx.org) | 1.28 stable | 2026-04-30 | No | No | Yes | No | A new branch each April, in our busy season |
| Upgrades due during the term (Requirements 2.2) |   |   |   |   |   |   |   |
| What | From | To | Deadline | Plan for | Why |   |   |
| BranchLink | 5.2.1 | 5.3 | At the move | Mar 7-8, 2026 | 5.2 security fixes end June 30, 2026, and 5.2 does not run on Ubuntu 24.04 |   |   |
| BranchLink | 5.3 | 5.4 | Jan to Jun 2028 | Oct 2-3, 2027 | 5.3 support ends 18 months after 5.4 comes out (July to December 2026) |   |   |
| PHP | 8.3 | 8.4 | Dec 31, 2027 | Oct 2-3, 2027 | php.net stops 8.3 fixes. Must follow 5.4. Both fit in one weekend |   |   |
| PHP | 8.4 | 8.5 or new server | Dec 31, 2028 | Fall 2028 | About eight weeks short of the end of the term. Plan with the next server |   |   |
| PHP fallback: Ubuntu maintains its own PHP 8.3 package for the life of 24.04 (to April 2029), and BranchLink 5.4 also lists PHP 8.3. If 5.4 is late, staying on that package is safer than a third-party PHP source. This is general knowledge about Ubuntu, not in the papers; confirm with Franklin Peak. … |   |   |   |   |   |   |   |

**Sheet: Requirements**

| Hosting Requirements v1.3, line by line |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Numbers come from Sizing and Cost. The rest is read from the quotes. |   |   |   |   |   |   |
| Requirement | A: keep HSW01 | B: FP-R8 | C: FP-R16 | Caprock CV-8 | Caprock CV-16 | Evidence |
| 1.2 CPU at or under 65% | FAIL, 110% | Pass, 55% | Pass, 28% | FAIL, 110% | Pass, 55% | Sizing |
| 1.3 Memory at or under 80% | FAIL, 156% | Pass, 78% | Pass, 39% | FAIL, 156% | Pass, 78% | Sizing |
| 1.4 Disk at or under 75%, NVMe, mirrored | FAIL, 133%, SATA | Pass, 66% | Pass, 33% | Pass, 75% | Pass, 75% | Sizing. Caprock calls block storage triple replicated; it does not say the system disk is mirrored |
| 2.1 Supported software at go-live and 12 months on | FAIL as it stands: OS expired May 2025 | Pass with the build in the memo | Pass with the build in the memo | Pass with the build in the memo | Pass with the build in the memo | Software. A could pass only after a full reinstall with the sites down |
| 2.3 ERP connector on a supported combination | Pass only until Jun 30, 2026 | Pass with the build in the memo | Pass with the build in the memo | Pass with the build in the memo | Pass with the build in the memo | BranchLink 5.2 ends June 30. Both vendors offer x86-64 and Ubuntu |
| 3.1 Back within 8 hours | Pass, 7.1 h | Pass, 7.1 h | Pass, 7.1 h | Pass, 2.7 h | Pass, 2.7 h | Sizing |
| 3.2 Daily backup, 30 days, another city | Pass, San Antonio | Pass, San Antonio | Pass, San Antonio | Pass, Phoenix | Pass, Phoenix | Quotes, section 2 |
| 4.1 US data center, SOC 2 Type II | Pass, El Paso, report Oct 2025 | Pass, El Paso, report Oct 2025 | Pass, El Paso, report Oct 2025 | Pass, Dallas, period to Sep 30, 2025 | Pass, Dallas, period to Sep 30, 2025 | Get a copy of the report with the order |
| 4.2 Firewall, multi-factor sign-in, VPN to HQ | Pass | Pass | Pass | Pass | Pass | Quotes |
| 4.3 Patching and monitoring by the provider | Pass, add-on | Pass, add-on | Pass, add-on | Pass, add-on | Pass, add-on | Quotes, section 2 |
| 5.2 No change March 16 to July 31 | Possible, but rebuilt in place with the sites down | Pass, ready by Feb 23 | FAIL, ready March 20-27 | Pass, same day | Pass, same day | Franklin Peak section 1; order on Feb 13 |
| 5.3 Weekend cutover, old server kept a week | FAIL, rebuilt in place | Pass, to Mar 31 | FAIL, HSW01 ends Mar 31 unless renewed | Pass, to Mar 31 | Pass, to Mar 31 | Franklin Peak 4.3 |
| Budget \$650 a month | Pass, highest \$424 | Pass, highest \$570 | FAIL, highest \$750 | Pass, highest \$554 | FAIL, highest \$770 | Cost |
| One-time budget \$1,000 | Pass, \$75 | Pass, \$250 | Pass, \$450 | Pass, \$0 | Pass, \$0 | Cost |

**Sheet: Metrics**

| HSW01 hourly metrics, January 2025 to January 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As exported by Alan. Columns M to O are added: month, weekday customer hour (1 = used), hour at the 100-process limit (1 = yes). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ts\_local | requests | cpu\_busy\_pct | iowait\_pct | load15 | mem\_used\_mb | swap\_used\_mb | apache\_busy\_max | disk\_util\_pct | disk\_used\_gb | net\_out\_gb | resp\_p95\_ms | month | weekday hour | at limit |
| 2025-01-01 | 689 | 3.2 | 0.7 | 0.29 | 10154 | 0 | 8 | 2.5 | 211.6 | 0.03 | 275 | 202501 | 1 | 0 |
| 2025-01-01 01:00 | 594 | 11.3 | 6.9 | 1.25 | 10345 | 0 | 8 | 33.9 | 211.6 | 0.03 | 227 | 202501 | 1 | 0 |
| 2025-01-01 02:00 | 507 | 11.9 | 6.6 | 1.28 | 10067 | 0 | 8 | 33.6 | 211.6 | 0.02 | 187 | 202501 | 1 | 0 |
| 2025-01-01 03:00 | 492 | 1.6 | 0.8 | 0.17 | 10189 | 0 | 8 | 3.4 | 211.6 | 0.02 | 228 | 202501 | 1 | 0 |
| 2025-01-01 04:00 | 696 | 3.2 | 1.3 | 0.32 | 10273 | 0 | 8 | 4 | 211.6 | 0.03 | 217 | 202501 | 1 | 0 |
| 2025-01-01 05:00 | 1779 | 1.9 | 0.6 | 0.18 | 10441 | 0 | 9 | 3.9 | 211.6 | 0.09 | 232 | 202501 | 1 | 0 |
| 2025-01-01 06:00 | 3867 | 5.9 | 0.6 | 0.5 | 10489 | 0 | 11 | 3 | 211.6 | 0.18 | 272 | 202501 | 1 | 0 |
| 2025-01-01 07:00 | 4676 | 3.7 | 0.8 | 0.33 | 10508 | 0 | 12 | 5 | 211.6 | 0.21 | 235 | 202501 | 1 | 0 |
| 2025-01-01 08:00 | 5113 | 4.3 | 0.8 | 0.39 | 10309 | 0 | 13 | 3.8 | 211.6 | 0.25 | 259 | 202501 | 1 | 0 |
| 2025-01-01 09:00 | 5397 | 4.8 | 0.7 | 0.42 | 10917 | 0 | 13 | 3.8 | 211.6 | 0.25 | 226 | 202501 | 1 | 0 |
| 2025-01-01 10:00 | 5157 | 4 | 0.6 | 0.35 | 10534 | 0 | 12 | 5.2 | 211.6 | 0.23 | 247 | 202501 | 1 | 0 |
| 2025-01-01 11:00 | 4872 | 3.4 | 0.7 | 0.31 | 10627 | 0 | 12 | 5.3 | 211.6 | 0.23 | 255 | 202501 | 1 | 0 |
| 2025-01-01 12:00 | 4809 | 6.3 | 0.6 | 0.53 | 10748 | 0 | 12 | 8.1 | 211.6 | 0.23 | 226 | 202501 | 1 | 0 |
| 2025-01-01 13:00 | 3817 | 4.8 | 0.6 | 0.41 | 10529 | 0 | 11 | 4.2 | 211.6 | 0.18 | 256 | 202501 | 1 | 0 |
| 2025-01-01 14:00 | 3864 | 3.3 | 0.7 | 0.3 | 10451 | 0 | 11 | 3 | 211.6 | 0.17 | 225 | 202501 | 1 | 0 |
| 2025-01-01 15:00 | 3530 | 2.9 | 0.8 | 0.28 | 10294 | 0 | 11 | 6.2 | 211.6 | 0.16 | 212 | 202501 | 1 | 0 |
| 2025-01-01 16:00 | 3487 | 4.6 | 1 | 0.42 | 10924 | 0 | 11 | 2.8 | 211.6 | 0.16 | 267 | 202501 | 1 | 0 |
| 2025-01-01 17:00 | 3301 | 4.5 | 0.9 | 0.41 | 10632 | 0 | 11 | 3 | 211.6 | 0.14 | 223 | 202501 | 1 | 0 |
| 2025-01-01 18:00 | 3329 | 3.9 | 0.6 | 0.34 | 10309 | 0 | 11 | 3.1 | 211.6 | 0.15 | 263 | 202501 | 1 | 0 |
| 2025-01-01 19:00 | 3023 | 3.4 | 0.6 | 0.3 | 10538 | 0 | 11 | 2.7 | 211.6 | 0.14 | 233 | 202501 | 1 | 0 |
| 2025-01-01 20:00 | 2959 | 5 | 1 | 0.45 | 10429 | 0 | 10 | 3.6 | 211.6 | 0.13 | 230 | 202501 | 1 | 0 |
| 2025-01-01 21:00 | 2479 | 4.8 | 0.8 | 0.43 | 10321 | 0 | 10 | 3.8 | 211.6 | 0.12 | 240 | 202501 | 1 | 0 |
| 2025-01-01 22:00 | 1505 | 4.6 | 0.7 | 0.4 | 10285 | 0 | 9 | 3.3 | 211.6 | 0.07 | 220 | 202501 | 1 | 0 |
| 2025-01-01 23:00 | 1059 | 5.3 | 0.8 | 0.47 | 10416 | 0 | 8 | 2.6 | 211.6 | 0.05 | 223 | 202501 | 1 | 0 |
| 2025-01-02 | 2088 | 4 | 0.5 | 0.35 | 10281 | 0 | 10 | 2.7 | 211.6 | 0.1 | 230 | 202501 | 1 | 0 |
| 2025-01-02 01:00 | 2029 | 11 | 6.9 | 1.23 | 10601 | 0 | 9 | 34 | 211.6 | 0.1 | 245 | 202501 | 1 | 0 |
| 2025-01-02 02:00 | 1827 | 8.8 | 7 | 1.05 | 10552 | 0 | 9 | 37 | 211.6 | 0.08 | 223 | 202501 | 1 | 0 |
| 2025-01-02 03:00 | 2073 | 4.1 | 0.6 | 0.36 | 10214 | 0 | 9 | 3.6 | 211.6 | 0.09 | 241 | 202501 | 1 | 0 |
| 2025-01-02 04:00 | 5736 | 6.7 | 0.8 | 0.57 | 10743 | 0 | 13 | 4.9 | 211.7 | 0.27 | 224 | 202501 | 1 | 0 |
| 2025-01-02 05:00 | 21171 | 16.1 | 1 | 1.34 | 11541 | 0 | 29 | 9.1 | 211.7 | 0.95 | 219 | 202501 | 1 | 0 |
| 2025-01-02 06:00 | 42083 | 27.8 | 2.2 | 2.33 | 13125 | 0 | 51 | 18 | 211.7 | 1.76 | 301 | 202501 | 1 | 0 |
| 2025-01-02 07:00 | 44064 | 27.5 | 2.3 | 2.31 | 13281 | 0 | 48 | 18.9 | 211.7 | 2.09 | 300 | 202501 | 1 | 0 |
| 2025-01-02 08:00 | 38198 | 24 | 2.1 | 2.02 | 12535 | 0 | 47 | 16.3 | 211.7 | 1.79 | 309 | 202501 | 1 | 0 |
| 2025-01-02 09:00 | 29806 | 20.2 | 1.6 | 1.7 | 12346 | 0 | 36 | 12.1 | 211.7 | 1.44 | 232 | 202501 | 1 | 0 |
| 2025-01-02 10:00 | 27524 | 18.5 | 1.5 | 1.56 | 12028 | 0 | 34 | 11.7 | 211.7 | 1.24 | 311 | 202501 | 1 | 0 |
| 2025-01-02 11:00 | 24639 | 18.7 | 1.3 | 1.56 | 11693 | 0 | 30 | 11.5 | 211.7 | 1.08 | 269 | 202501 | 1 | 0 |
| 2025-01-02 12:00 | 23091 | 17.5 | 1.1 | 1.45 | 11779 | 0 | 31 | 9.6 | 211.7 | 1.02 | 243 | 202501 | 1 | 0 |
| 2025-01-02 13:00 | 25697 | 18.2 | 1.1 | 1.51 | 12123 | 0 | 33 | 12 | 211.7 | 1.14 | 249 | 202501 | 1 | 0 |
| 2025-01-02 14:00 | 24040 | 15.8 | 1 | 1.31 | 11746 | 0 | 30 | 11.7 | 211.7 | 1.18 | 235 | 202501 | 1 | 0 |
| 2025-01-02 15:00 | 24093 | 14.8 | 1.3 | 1.25 | 11841 | 0 | 31 | 11.8 | 211.7 | 1.04 | 258 | 202501 | 1 | 0 |
| 2025-01-02 16:00 | 19117 | 12.7 | 1.1 | 1.07 | 11675 | 0 | 25 | 9.4 | 211.7 | 0.94 | 271 | 202501 | 1 | 0 |
| 2025-01-02 17:00 | 14570 | 10.1 | 0.8 | 0.85 | 11209 | 0 | 22 | 7.2 | 211.7 | 0.66 | 264 | 202501 | 1 | 0 |
| 2025-01-02 18:00 | 11601 | 10 | 0.7 | 0.83 | 11214 | 0 | 19 | 6.6 | 211.7 | 0.5 | 274 | 202501 | 1 | 0 |
| 2025-01-02 19:00 | 11233 | 9 | 0.7 | 0.75 | 11043 | 0 | 19 | 6.4 | 211.7 | 0.54 | 258 | 202501 | 1 | 0 |
| 2025-01-02 20:00 | 10135 | 9 | 1 | 0.77 | 10977 | 0 | 18 | 7.3 | 211.7 | 0.47 | 264 | 202501 | 1 | 0 |
| 2025-01-02 21:00 | 8399 | 7.3 | 0.6 | 0.61 | 10568 | 0 | 16 | 5.6 | 211.8 | 0.42 | 266 | 202501 | 1 | 0 |
| 2025-01-02 22:00 | 6264 | 6.2 | 1.1 | 0.55 | 10672 | 0 | 14 | 4.6 | 211.8 | 0.28 | 263 | 202501 | 1 | 0 |
| 2025-01-02 23:00 | 3773 | 3.1 | 0.9 | 0.29 | 10477 | 0 | 11 | 3.4 | 211.8 | 0.16 | 268 | 202501 | 1 | 0 |
| 2025-01-03 | 1949 | 3.5 | 0.5 | 0.31 | 10524 | 0 | 9 | 2.6 | 211.8 | 0.09 | 189 | 202501 | 1 | 0 |
| 2025-01-03 01:00 | 1905 | 9.6 | 6.5 | 1.1 | 10339 | 0 | 9 | 34.5 | 211.8 | 0.09 | 246 | 202501 | 1 | 0 |
| 2025-01-03 02:00 | 1561 | 11 | 6.6 | 1.21 | 10238 | 0 | 9 | 34.1 | 211.8 | 0.07 | 272 | 202501 | 1 | 0 |
| 2025-01-03 03:00 | 1818 | 5.4 | 0.8 | 0.47 | 10345 | 0 | 9 | 2.4 | 211.8 | 0.08 | 215 | 202501 | 1 | 0 |
| 2025-01-03 04:00 | 5113 | 5.3 | 0.5 | 0.45 | 10689 | 0 | 13 | 5.8 | 211.8 | 0.25 | 249 | 202501 | 1 | 0 |
| 2025-01-03 05:00 | 18227 | 13.9 | 0.9 | 1.16 | 11503 | 0 | 25 | 8.7 | 211.8 | 0.88 | 285 | 202501 | 1 | 0 |
| 2025-01-03 06:00 | 40799 | 25.6 | 1.8 | 2.14 | 12887 | 0 | 52 | 17.7 | 211.8 | 1.86 | 300 | 202501 | 1 | 0 |
| 2025-01-03 07:00 | 41709 | 26.1 | 2.3 | 2.2 | 13337 | 0 | 46 | 17.4 | 211.8 | 2.01 | 334 | 202501 | 1 | 0 |
| 2025-01-03 08:00 | 33424 | 20.9 | 1.8 | 1.76 | 12367 | 0 | 40 | 15.3 | 211.8 | 1.58 | 292 | 202501 | 1 | 0 |

… (9,447 more rows in the original file)
