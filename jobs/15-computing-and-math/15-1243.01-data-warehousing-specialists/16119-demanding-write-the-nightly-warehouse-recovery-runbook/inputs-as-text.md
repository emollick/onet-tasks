# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KRE\_DW\_Runbook\_v1.4\_2023.docx

[Open the file](inputs/KRE_DW_Runbook_v1.4_2023.docx) · Word document, 37 KB

Version 1.4, 19 June 2023. Jeremy Johnston, data warehouse developer.

#### 1. Overview

The warehouse loads every night from the ComEd interval files, the CRM and the PJM price feed. It runs on kre-sql02 from cron at 02:00 and is normally finished by 05:30. It produces the dashboards, the load forecast for the supply desk and the daily billing file.

#### 2. Steps

| Step | What it does                          |
|------|---------------------------------------|
| 010  | Opens the batch                       |
| 020  | Gets the ComEd files from GridBridge  |
| 030  | Loads the files to staging            |
| 040  | Copies accounts from the CRM          |
| 050  | Updates the account dimension         |
| 060  | Loads interval usage                  |
| 070  | Loads PJM prices                      |
| 080  | Loads weather                         |
| 100  | Daily totals                          |
| 110  | Month to date totals                  |
| 120  | Builds the forecast                   |
| 130  | Sends the forecast to the supply desk |
| 140  | Builds the billing file               |
| 150  | Sends the billing file                |
| 160  | Refreshes the dashboards              |

#### 3. If a step fails

All steps are restartable. Fix whatever caused the problem, then start the batch again from the top:

1.  Log in to kre-sql02 as dwbatch.

2.  Remove the batch: psql kredw -c "DELETE FROM etl.batch WHERE batch_date = 'YYYY-MM-DD'"

3.  Start it again: /home/dwbatch/nightly.sh -d YYYY-MM-DD

4.  Check that etl.file_registry shows 8 files for the date and that the batch says COMPLETE.

If the batch says RUNNING and will not start, change the status to FAILED by hand and start it again.

#### 4. If a night is missed

Run nightly.sh with -d and the missed date. Dates can be run in any order. ComEd files stay on the GridBridge server for 30 days and in our archive folder for 30 days.

#### 5. Deadlines

| Output       | Needed by |
|--------------|-----------|
| Forecast     | 09:15     |
| Billing file | 06:00     |
| Dashboards   | 08:30     |

#### 6. Month end

Nothing special. Month to date starts again on the 1st. Allow an extra half hour on the 1st and 2nd.

#### 7. Contacts

| Who                                      | Number       |
|------------------------------------------|--------------|
| Jeremy Johnston (all warehouse problems) | 312-555-0160 |
| Danielle Wong (forecast)                 | 312-555-0128 |
| GridBridge                               | 800-555-0176 |

#### Change history

| Version | Date       | Change                           |
|---------|------------|----------------------------------|
| 1.0     | 2022-03-04 | First version                    |
| 1.2     | 2022-11-18 | Billing file moved to Ledgerline |
| 1.3     | 2023-02-27 | Added forecast                   |
| 1.4     | 2023-06-19 | Contacts updated                 |

## Ledgerline\_Usage\_Import\_Guide\_7.2.pdf

[Open the file](inputs/Ledgerline_Usage_Import_Guide_7.2.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Ledgerline Billing Services  |  Usage Import Client Guide, release 7.2, January 2026
1
Usage Import Client Guide
Release 7.2, January 2026. For retail energy clients that send us daily usage by SFTP.
1. Sending a file
Put files in /in/client code. One file holds any number of accounts and any number of usage dates. File
names follow XXX_USAGE_nnnnnn.csv, where nnnnnn is the control number that also appears on every
row.
We collect files continuously. Files received by 06:00 Eastern are validated and posted the same business
day. Later files are posted with the next business day's work. There is no charge for a late file and no need to
tell us.
2. File layout
Column
Type
Rule
control_no
Integer, up to 9 digits
Same value on every row. Must match the file name.
account_no
Text, 12
Must exist in Ledgerline. Unknown accounts go to the exception
report, the rest of the file still posts.
usage_date
YYYY-MM-DD
Any date inside the account's open billing period.
kwh
Number, 3 decimals
Zero is allowed. Negative values are rejected.
A file with a header row and no detail rows is valid. It is logged and nothing is posted.
3. Control numbers
3.1 Each file needs its own control number, one higher than the last file we received from you.
3.2 A control number we have already received is rejected as a duplicate, whatever the file contains. The first
file stands. Rejects appear in /out/client code/rejects within ten minutes.
3.3 If a number is missed, we hold the file that follows and everything after it until your authorized contact
confirms by e-mail to usagedesk@ledgerlinebilling.com that the missing number is void. The message must
state the client code, the missing number and the words "void, not sent". Held files are released within the
hour during desk hours.
4. How usage is posted
4.1 Posting adds. Each row in an accepted file is added to the account's usage for the billing period. We do
not compare rows with earlier files. If the same account and date arrive under two control numbers, both are
billed.
4.2 Posting runs at 16:00 Eastern on business days.
4.3 We do not accept correction or replacement files. To correct a file, void it (section 5) and send a new one
under a new control number.

--- page 2 of 2 ---
Ledgerline Billing Services  |  Usage Import Client Guide, release 7.2, January 2026
2
5. Voiding a file
5.1 Your authorized contact may void a file that has not been posted. Send the request to
usagedesk@ledgerlinebilling.com by 14:00 Eastern on the day the file is due to post. State the client code,
the control number and the row count.
5.2 We confirm every void by e-mail. Until you have the confirmation, treat the file as live.
5.3 A voided control number is used up. It cannot be sent again.
5.4 After 14:00 Eastern the file will post. Usage posted in error is then corrected account by account through
a credit and rebill request, charged under schedule C of your agreement.
6. What we send back
File
Where
When
Acknowledgement (control number, rows, kWh total)
/out/client/ack
Within 10 minutes of
receipt
Reject notice
/out/client/rejects
Within 10 minutes of
receipt
Exception report (unknown accounts, closed periods)
/out/client/exceptions
After posting
7. Desk hours
08:00 to 18:00 Eastern, Monday to Friday, except federal holidays. 866-555-0190. Files are received at any
hour.
Your settings
Client code
KRE
Client
Kinzie Retail Energy, LLC, 320 N. Carpenter Street, Chicago, IL 60607
Authorized contact
Tariq Price, tprice@kinzieretailenergy.com
Delivery
SFTP, kre@files.ledgerlinebilling.com
Fee schedule
C, 2025-11
```

## commitments\_and\_contacts.xlsx

[Open the file](inputs/commitments_and_contacts.xlsx) · Excel workbook, 8 KB

**Sheet: Deliveries**

| Delivery | Step that hands it over | Who takes it | Needed by | Days | If it is late or missing | If it is wrong | Last agreed |
|---|---|---|---|---|---|---|---|
| Day-ahead load forecast (KRE\_LOADFCST\_CURRENT.csv on the supply share) | 130 SEND\_FCST | Danielle Wong, supply desk | 09:15 Eastern. The desk works on PJM time. The PJM day-ahead bid closes 11:00 Eastern. | Every day, weekends included | Desk bids on its own fallback (zonal share estimate). Costs roughly \$2,000 to \$3,000 a day in balancing charges. Danielle must be told by 09:15 that no file is coming. | Desk bids on it without knowing. The light file for 4 April cost \$11,860. Danielle: "If it can't be right, I want no file and a phone call." | D. Wong, 8 Apr 2026 |
| Daily usage file for billing (KRE\_USAGE\_nnnnnn.csv) | 150 SEND\_BILLING | Ledgerline Billing Services, for Tariq Price | 06:00 Eastern for same-day processing | Every day | Ledgerline takes it with the next day's file. Cycle bills are not affected by one day. Nobody outside KRE notices. | Customers are billed wrongly. January: 9,314 accounts charged twice for one day. \$4,150 in credit and rebill fees, 63 customer calls. | T. Price, 2 Feb 2026 |
| BI dashboards: month to date usage, exposure | 160 REFRESH\_BI | Steven Wells, controller; sales; account managers | 08:30 Central | Weekdays | Dashboards show the previous refresh. Steven can wait until mid-morning if he is told. | Steven quotes the month to date figure in the Monday cash call. He wants a note before 08:30 if it is off. | S. Wells, 8 Apr 2026 |

**Sheet: Contacts**

| Name | Role | Phone | Hours | Notes |
|---|---|---|---|---|
| Ruben Hudson | Database administrator. Owner login on kredw (dw\_owner), root on kredw01 | 312-555-0142 (mobile) | 08:00 to 17:00 Central. Second line at night from 4 May | Away 25 to 29 May. Cover not arranged yet. |
| Julia Henderson | Director of data and settlements | 312-555-0117 | 08:00 to 18:00 Central |   |
| Danielle Wong | Supply desk lead | 312-555-0128 (desk) | From 06:00 Central daily; desk is staffed weekends |   |
| Tariq Price | Billing manager | 312-555-0133 | 08:00 to 17:00 Central | Only person at KRE who may ask Ledgerline to void a file. |
| Steven Wells | Controller | 312-555-0109 | 08:30 to 17:30 Central |   |
| Selam Lee | Analyst, on-call rota | 312-555-0151 |   |   |
| Dylan Munoz | Analyst, on-call rota | 312-555-0152 |   |   |
| Dakota Mendez | Analyst, on-call rota | 312-555-0153 |   |   |
| GridBridge EDI network desk | ComEd 867 file delivery | 800-555-0176 | 24 hours | Quote mailbox KRE-01 |
| Ledgerline client desk | Usage import | 866-555-0190 | 08:00 to 18:00 Eastern, weekdays | usagedesk@ledgerlinebilling.com |

**Sheet: On-call rota**

| Week starting (Mon 17:00 Central) | On call |
|---|---|
| 2026-05-04 | Selam Lee |
| 2026-05-11 | Dylan Munoz |
| 2026-05-18 | Dakota Mendez |
| 2026-05-25 | Selam Lee |
| 2026-06-01 | Dylan Munoz |
| 2026-06-08 | Dakota Mendez |
| 2026-06-15 | Selam Lee |
| 2026-06-22 | Dylan Munoz |
| 2026-06-29 | Dakota Mendez |
| 2026-07-06 | Selam Lee |
| 2026-07-13 | Dylan Munoz |
| 2026-07-20 | Dakota Mendez |

## dw\_tickets\_2026.xlsx

[Open the file](inputs/dw_tickets_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Tickets**

| Ticket | Opened (Central) | Raised by | Batch date | Summary | What was done | Closed | Closed by |
|---|---|---|---|---|---|---|---|
| DW-201 | 2026-01-13 09:20 | Steven Wells |   | Dashboard login locked after password change | Reset. | 2026-01-13 | R. Hudson |
| DW-202 | 2026-01-16 11:05 | Sales (shared inbox) |   | Can broker code be added to the MTD dashboard? | Not now. Parked for Q3. | 2026-01-19 | J. Henderson |
| DW-203 | 2026-01-22 08:05 | Sales (shared inbox) | 2026-01-21 | MTD dashboard blank for one broker | Reran 060 and 100 for 21 Jan with -f. Turned out to be a filter on the dashboard, data was fine before and after. | 2026-01-22 | D. Mendez |
| DW-204 | 2026-01-26 10:40 | Tariq Price | 2026-01-21 | 9,314 accounts charged twice for usage of 21 Jan. Ledgerline say both files were accepted and posted. | Ledgerline credited and rebilled. Both copies came from us: file 100421 and file 100422. Cause not established on our side. | 2026-02-02 | R. Hudson |
| DW-205 | 2026-01-30 01:55 | Pager | 2026-01-29 | 020 failed, files late from GridBridge | Retry picked them up. No action. | 2026-01-30 | R. Hudson |
| DW-206 | 2026-02-03 08:40 | Danielle Wong |   | Wants forecast file in MWh to 4 decimals | Done. | 2026-02-04 | R. Hudson |
| DW-208 | 2026-02-09 15:10 | Steven Wells |   | What does exposure cost include? Capacity? | Energy only, RT LMP at ComEd zone. Told Steven. | 2026-02-10 | J. Henderson |
| DW-209 | 2026-02-10 06:40 | Pager | 2026-02-09 | 140 failed (deadlock). Dylan resumed at 06:48, file 100441 sent. | Ledgerline held 100441 until Tariq emailed them about 100440. We have no 100440. Took until 11:15. | 2026-02-10 | D. Munoz |
| DW-211 | 2026-02-18 09:05 | Dylan Munoz | 2026-02-16 | Nothing in the log for 16 Feb. Server was down for patching at 00:30 on the 17th. | Ran nightly.sh -d 2026-02-16 on the 18th. All green. See DW-212, DW-213. | 2026-02-18 | D. Munoz |
| DW-212 | 2026-02-18 12:30 | Danielle Wong | 2026-02-16 | The supply share now has a forecast for 18 Feb in it. This morning it was 19 Feb, which is the one I need. | 130 rerun for 17 Feb. Right file back by 13:05. Bid had already gone in. | 2026-02-18 | R. Hudson |
| DW-213 | 2026-02-19 10:15 | Account managers | 2026-02-16 | Account history report drops 31 accounts | 31 rows in dim\_account changed by the 16 Feb run carry the wrong dates, some end before they start. Corrected by hand, 3 hours. | 2026-02-19 | R. Hudson |
| DW-215 | 2026-02-24 05:40 | Pager | 2026-02-23 | 080 failed 4 times, weather feed down overnight | Feed back 05:30. Selam resumed 05:55, forecast out 06:50. | 2026-02-24 | S. Lee |
| DW-218 | 2026-03-09 02:40 | Pager | 2026-03-08 | 060 failed twice, usage gate. Clocks went forward, 23 hours in the day. | HOURS\_EXPECTED set to 23, resumed 05:41. 9 Mar run then failed as well, set back to 24. | 2026-03-10 | R. Hudson |
| DW-220 | 2026-03-14 17:30 | Ruben Hudson |   | Move to new host kredw01 | Cut over Saturday afternoon. First batch on it is batch date 14 March. | 2026-03-15 | R. Hudson |
| DW-223 | 2026-03-20 09:50 | Steven Wells | 2026-03-19 | Exposure tile blank for 19 March. Batch says COMPLETE. | Put the PJM\_LMP watermark back and reran 070, 090, 160. | 2026-03-20 | R. Hudson |
| DW-226 | 2026-03-25 06:20 | Danielle Wong | 2026-03-24 | Forecast file is 24 zeros. Batch says COMPLETE. | Data disk filled overnight (old WAL). Space cleared, reran 100 to 160 with -f. Good file at 07:31. | 2026-03-25 | R. Hudson |
| DW-229 | 2026-03-31 08:45 | Steven Wells | 2026-03-30 | March month to date is too high by one day's usage | 110 timed out overnight, Dakota resumed it at 06:05. rebuild\_mtd run 09:15, ties again. | 2026-03-31 | R. Hudson |
| DW-231 | 2026-04-01 13:15 | Dakota Mendez |   | Read access to etl.watermark\_history for on-call | Granted with the rest of the dw\_oncall role. | 2026-04-02 | R. Hudson |
| DW-233 | 2026-04-03 10:30 | Danielle Wong | 2026-04-02 | Forecast for 4 April looks about 30% light. We bid it. Balancing charge \$11,860. | Checked: batch COMPLETE, every step SUCCESS, all 8 files in file\_registry. No fault found on our side, probably the Good Friday holiday shape. | 2026-04-07 | S. Lee |
| DW-236 | 2026-04-09 02:50 | Pager | 2026-04-08 | 110 timed out again | Checked before touching it: it had committed. Marked SUCCESS, resumed for 160. | 2026-04-09 | R. Hudson |
| DW-237 | 2026-04-10 14:20 | Sales (shared inbox) |   | Export of active accounts by rate class | Sent as CSV. | 2026-04-10 | S. Lee |

## gridbridge\_retention\_notice.eml

[Open the file](inputs/gridbridge_retention_notice.eml) · email, 1 KB

```
From: GridBridge EDI Client Notices <notices@gridbridge-edi.com>
To: Ruben Hudson <rhudson@kinzieretailenergy.com>
Cc: Julia Henderson <jhenderson@kinzieretailenergy.com>
Date: Thu, 12 Mar 2026 14:06:22 -0500
Subject: Mailbox KRE-01: outbound file retention changes 1 April 2026

Dear client,

From Wednesday 1 April 2026 the way we keep files in your outbound folder changes.

  Today:         files stay in /outbound for 30 calendar days after delivery
  From 1 April:  files stay in /outbound for 7 calendar days after delivery, then are removed

This applies to all transaction sets on mailbox KRE-01, including the ComEd 867 interval
files (COMED_867I_*) and their manifests. Downloading a file does not remove it.

Re-drops. We can put a file back in /outbound on request for 14 calendar days after the
original delivery. Call the network desk on 800-555-0176, any hour, and quote the mailbox
and the file names. Most re-drops are done within two hours. After 14 days we no longer
hold the file. You would need to ask ComEd to resend the usage, which in our experience
takes about ten business days.

Delivery times do not change. ComEd interval files for a usage date normally reach your
folder between 00:05 and 00:35 Central the following morning.

Regards,
GridBridge EDI Client Services
Ref: CN-2026-0312-07
```

## kredw01\_host\_config.txt

[Open the file](inputs/kredw01_host_config.txt) · text, 4 KB

```
kredw01 - warehouse host, configuration as of Tue 14 Apr 2026 09:10 CDT                       (rhudson)
=====================================================================================================

OS            Ubuntu 24.04 LTS, timezone America/Chicago
Database      PostgreSQL 16.13, database kredw, port 5432. Server timezone setting is UTC, so every
              timestamptz you select comes back in UTC.
Extra pkgs    tmux, jq, mailutils
On-call login ssh <you>@kredw01   then   psql -h kredw01 -d kredw
              Personal database logins slee, dmunoz, dmendez are members of role dw_oncall (and pg_monitor).


--- crontab -l -u dwbatch ---------------------------------------------------------------------------
MAILTO=""
30 0 * * *   /opt/kredw/bin/nightly.sh
0 23 * * 6   /opt/kredw/bin/pgbackrest_full.sh      # Saturday, about 70 min


--- /etc/kredw/kredw.env ----------------------------------------------------------------------------
KREDW_HOME=/opt/kredw
KREDW_DATA=/data
KREDW_LOG=/var/log/kredw
KREDW_DSN="postgresql://dw_batch@kredw01/kredw"
GRIDBRIDGE=kre-01@sftp.gridbridge-edi.com
LEDGERLINE=kre@files.ledgerlinebilling.com
SUPPLY_SHARE=/mnt/supply/forecast
PAGER_CMD="mail -s kredw pager@kinzieretailenergy.com"


--- /etc/sudoers.d/dwoncall -------------------------------------------------------------------------
%dwoncall ALL=(dwbatch) NOPASSWD: /opt/kredw/bin/nightly.sh, /opt/kredw/bin/requeue_files.sh


--- /opt/kredw/bin ----------------------------------------------------------------------------------
-rwxr-xr-x dwbatch dwbatch  nightly.sh
-rwxr-xr-x dwbatch dwbatch  steps.sh
-rwxr-xr-x dwbatch dwbatch  requeue_files.sh
-rwxr-x--- postgres postgres pgbackrest_full.sh
/var/log/kredw is readable by group dwoncall. One file per batch date, nightly_YYYYMMDD.log, appended on reruns.


--- select name, value, description from etl.param ---------------------------------------------------
 HOURS_EXPECTED | 24 | Hourly rows per meter that step 060 will accept
 BILLING_HOLD   | N  | Y stops step 140 from building a Ledgerline file


--- select * from etl.watermark ---------------------------------------------------------------------
 PJM_LMP | 2026-04-14 04:15:00+00 | 2026-04-14 06:46:38+00


--- df -h -------------------------------------------------------------------------------------------
/dev/mapper/vg0-root     60G   21G   37G  36% /
/dev/mapper/vg1-pgdata  900G  611G  244G  72% /var/lib/postgresql
/dev/mapper/vg1-data    200G   38G  152G  20% /data


--- ls -l /data/archive -----------------------------------------------------------------------------
drwxr-x--- 2 dwbatch dwoncall 4096 Mar 31 01:18 20260330   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  1 01:46 20260331   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  2 01:37 20260401   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  3 01:23 20260402   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  4 01:53 20260403   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  5 01:42 20260404   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  6 01:33 20260405   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  7 01:44 20260406   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  8 01:39 20260407   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr  9 01:22 20260408   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr 10 01:37 20260409   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr 11 01:17 20260410   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr 12 01:46 20260411   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr 13 01:58 20260412   (8 files)
drwxr-x--- 2 dwbatch dwoncall 4096 Apr 14 01:20 20260413   (8 files)

--- ls -l /data/inbound -----------------------------------------------------------------------------
total 0
```

## kredw\_schema\_20260414.sql

[Open the file](inputs/kredw_schema_20260414.sql) · SQL code, 44 KB

```
--
-- PostgreSQL database dump
--


-- Dumped from database version 16.13 (Ubuntu 16.13-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.13 (Ubuntu 16.13-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: dw; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA dw;


ALTER SCHEMA dw OWNER TO dw_owner;

--
-- Name: SCHEMA dw; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA dw IS 'Conformed dimensions and facts.';


--
-- Name: etl; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA etl;


ALTER SCHEMA etl OWNER TO dw_owner;

--
-- Name: SCHEMA etl; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA etl IS 'Batch control: batch, step log, file registry, watermarks, parameters.';


--
-- Name: ext; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA ext;


ALTER SCHEMA ext OWNER TO dw_owner;

--
-- Name: SCHEMA ext; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA ext IS 'Landing area kept by other services. CRM tables are a logical replica (current state only); PJM and weather tables are written by the feed readers.';


--
-- Name: mart; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA mart;


ALTER SCHEMA mart OWNER TO dw_owner;

--
-- Name: SCHEMA mart; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA mart IS 'Aggregates, forecast, billing export, BI views.';


--
-- Name: stg; Type: SCHEMA; Schema: -; Owner: dw_owner
--

CREATE SCHEMA stg;


ALTER SCHEMA stg OWNER TO dw_owner;

--
-- Name: SCHEMA stg; Type: COMMENT; Schema: -; Owner: dw_owner
--

COMMENT ON SCHEMA stg IS 'Staging. Holds one batch at a time.';


--
-- Name: load_dim_account(date); Type: FUNCTION; Schema: dw; Owner: dw_owner
--

CREATE FUNCTION dw.load_dim_account(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 050. Close changed rows, open new ones. Returns rows opened.
DECLARE n bigint;
BEGIN
  UPDATE dw.dim_account d
     SET valid_to = p_batch_date - 1, is_current = false
    FROM stg.crm_account s
   WHERE d.account_no = s.account_no AND d.is_current AND d.row_hash <> s.row_hash;
  INSERT INTO dw.dim_account (account_no, customer_name, rate_class, product_code, contract_end, broker_code, status, row_hash, valid_from)
  SELECT s.account_no, s.customer_name, s.rate_class, s.product_code, s.contract_end, s.broker_code, s.status, s.row_hash, p_batch_date
    FROM stg.crm_account s
   WHERE NOT EXISTS (SELECT 1 FROM dw.dim_account d WHERE d.account_no = s.account_no AND d.is_current);
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION dw.load_dim_account(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_fact_interval(date); Type: FUNCTION; Schema: dw; Owner: dw_owner
--

CREATE FUNCTION dw.load_fact_interval(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 060
DECLARE n bigint; m bigint; h int;
BEGIN
  SELECT value::int INTO h FROM etl.param WHERE name = 'HOURS_EXPECTED';
  DELETE FROM dw.fact_interval_usage WHERE usage_date = p_batch_date;
  INSERT INTO dw.fact_interval_usage (usage_date, hour_no, account_key, account_no, meter_no, kwh, quality)
  SELECT r.usage_date, r.hour_no, coalesce(d.account_key, -1), r.account_no, r.meter_no, r.kwh, r.quality
    FROM stg.interval_raw r
    LEFT JOIN dw.dim_account d ON d.account_no = r.account_no AND r.usage_date BETWEEN d.valid_from AND d.valid_to
   WHERE r.usage_date = p_batch_date;
  GET DIAGNOSTICS n = ROW_COUNT;
  SELECT count(DISTINCT meter_no) INTO m FROM dw.fact_interval_usage WHERE usage_date = p_batch_date;
  IF n <> m * h THEN
    RAISE EXCEPTION 'usage gate: % rows for % meters, expected % per meter', n, m, h;
  END IF;
  RETURN n;
END $$;


ALTER FUNCTION dw.load_fact_interval(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_weather(date); Type: FUNCTION; Schema: dw; Owner: dw_owner
--

CREATE FUNCTION dw.load_weather(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 080. Observed hours for the batch date plus the 7 day outlook the reader has stored.
DECLARE n bigint;
BEGIN
  INSERT INTO dw.fact_weather SELECT * FROM ext.weather_obs WHERE obs_date BETWEEN p_batch_date AND p_batch_date + 7
  ON CONFLICT (station, obs_date, hour_no) DO UPDATE SET temp_f = excluded.temp_f, dewpoint_f = excluded.dewpoint_f;
  GET DIAGNOSTICS n = ROW_COUNT;
  IF n = 0 THEN RAISE EXCEPTION 'no weather rows for % onward', p_batch_date; END IF;
  RETURN n;
END $$;


ALTER FUNCTION dw.load_weather(p_batch_date date) OWNER TO dw_owner;

--
-- Name: clear_running(date); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.clear_running(p_batch_date date) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE n int;
BEGIN
  UPDATE etl.step_run SET status = 'FAILED', finished_at = clock_timestamp(), note = 'cleared by ' || session_user
   WHERE batch_date = p_batch_date AND status = 'RUNNING';
  GET DIAGNOSTICS n = ROW_COUNT;
  UPDATE etl.batch SET status = 'INCOMPLETE' WHERE batch_date = p_batch_date AND status = 'RUNNING';
  RETURN n;
END $$;


ALTER FUNCTION etl.clear_running(p_batch_date date) OWNER TO dw_owner;

--
-- Name: forget_files(date); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.forget_files(p_batch_date date) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE n int;
BEGIN
  DELETE FROM etl.file_registry WHERE batch_date = p_batch_date;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION etl.forget_files(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_lmp(date, bigint); Type: PROCEDURE; Schema: etl; Owner: dw_owner
--

CREATE PROCEDURE etl.load_lmp(IN p_batch_date date, INOUT p_rows bigint DEFAULT 0)
    LANGUAGE plpgsql
    AS $$
-- step 070. Incremental on pub_ts.
DECLARE v_from timestamptz; v_to timestamptz;
BEGIN
  SELECT last_value INTO v_from FROM etl.watermark WHERE source = 'PJM_LMP' FOR UPDATE;
  SELECT coalesce(max(pub_ts), v_from) INTO v_to FROM ext.pjm_lmp_feed;
  UPDATE etl.watermark SET last_value = v_to, updated_at = now() WHERE source = 'PJM_LMP';
  INSERT INTO etl.watermark_history (source, batch_date, old_value, new_value) VALUES ('PJM_LMP', p_batch_date, v_from, v_to);
  COMMIT;  -- let go of the watermark row, the feed reader polls it
  INSERT INTO dw.fact_lmp (market, pnode, price_date, hour_no, lmp)
  SELECT market, pnode, price_date, hour_no, lmp FROM ext.pjm_lmp_feed WHERE pub_ts > v_from AND pub_ts <= v_to
  ON CONFLICT (market, pnode, price_date, hour_no) DO UPDATE SET lmp = excluded.lmp;
  GET DIAGNOSTICS p_rows = ROW_COUNT;
END $$;


ALTER PROCEDURE etl.load_lmp(IN p_batch_date date, INOUT p_rows bigint) OWNER TO dw_owner;

--
-- Name: mark_step(date, text, text, text); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.mark_step(p_batch_date date, p_step text, p_status text, p_note text) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
-- Changes the latest log row for the step, or adds one if the step has never run for that date.
DECLARE v_id bigint;
BEGIN
  SELECT max(run_id) INTO v_id FROM etl.step_run WHERE batch_date = p_batch_date AND step_code = p_step;
  IF v_id IS NULL THEN
    INSERT INTO etl.step_run (batch_date, step_code, status, finished_at, run_by, note)
    VALUES (p_batch_date, p_step, p_status, clock_timestamp(), session_user, p_note);
  ELSE
    UPDATE etl.step_run SET status = p_status, finished_at = clock_timestamp(),
           note = 'marked ' || p_status || ' by ' || session_user || ': ' || p_note WHERE run_id = v_id;
  END IF;
  RETURN p_step || ' ' || p_status;
END $$;


ALTER FUNCTION etl.mark_step(p_batch_date date, p_step text, p_status text, p_note text) OWNER TO dw_owner;

--
-- Name: set_param(text, text); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.set_param(p_name text, p_value text) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
BEGIN
  UPDATE etl.param SET value = p_value, updated_by = session_user, updated_at = now() WHERE name = p_name;
  IF NOT FOUND THEN RAISE EXCEPTION 'no parameter %', p_name; END IF;
  RETURN p_name || '=' || p_value;
END $$;


ALTER FUNCTION etl.set_param(p_name text, p_value text) OWNER TO dw_owner;

--
-- Name: set_watermark(text, timestamp with time zone); Type: FUNCTION; Schema: etl; Owner: dw_owner
--

CREATE FUNCTION etl.set_watermark(p_source text, p_value timestamp with time zone) RETURNS timestamp with time zone
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE v_old timestamptz;
BEGIN
  SELECT last_value INTO STRICT v_old FROM etl.watermark WHERE source = p_source FOR UPDATE;
  UPDATE etl.watermark SET last_value = p_value, updated_at = now() WHERE source = p_source;
  INSERT INTO etl.watermark_history (source, old_value, new_value) VALUES (p_source, v_old, p_value);
  RETURN p_value;
END $$;


ALTER FUNCTION etl.set_watermark(p_source text, p_value timestamp with time zone) OWNER TO dw_owner;

--
-- Name: build_billing_export(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.build_billing_export(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 140. One Ledgerline file per run, everything not yet exported.
DECLARE n bigint; c bigint;
BEGIN
  IF (SELECT value FROM etl.param WHERE name = 'BILLING_HOLD') = 'Y' THEN
    RAISE EXCEPTION 'billing export on hold (etl.param BILLING_HOLD)';
  END IF;
  c := nextval('mart.billing_control_seq');
  INSERT INTO mart.billing_export_hdr (control_no, batch_date, detail_rows, total_kwh) VALUES (c, p_batch_date, 0, 0);
  INSERT INTO mart.billing_export_dtl (control_no, account_no, usage_date, kwh)
  SELECT c, account_no, usage_date, kwh FROM mart.agg_daily WHERE exported_control_no IS NULL AND account_key <> -1;
  GET DIAGNOSTICS n = ROW_COUNT;
  UPDATE mart.agg_daily SET exported_control_no = c WHERE exported_control_no IS NULL AND account_key <> -1;
  UPDATE mart.billing_export_hdr h
     SET detail_rows = n, total_kwh = (SELECT coalesce(sum(kwh), 0) FROM mart.billing_export_dtl WHERE control_no = c)
   WHERE h.control_no = c;
  RETURN n;
END $$;


ALTER FUNCTION mart.build_billing_export(p_batch_date date) OWNER TO dw_owner;

--
-- Name: build_forecast(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.build_forecast(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 120. Day-ahead load for batch date + 2 (the day the supply desk bids this morning).
-- Same weekday, last 4 weeks, scaled by the latest day against its own 4 week average and by heating/cooling degrees.
DECLARE n bigint; v_target date := p_batch_date + 2; v_scale numeric; v_dd numeric;
BEGIN
  SELECT coalesce(sum(kwh) FILTER (WHERE usage_date = p_batch_date), 0)
         / nullif(avg(kwh_day) FILTER (WHERE TRUE), 0) INTO v_scale
    FROM (SELECT usage_date, sum(kwh) AS kwh, sum(kwh) AS kwh_day FROM mart.agg_daily
           WHERE usage_date IN (p_batch_date, p_batch_date - 7, p_batch_date - 14, p_batch_date - 21) GROUP BY 1) x;
  SELECT 1 + 0.004 * coalesce(avg(abs(temp_f - 65)), 0) / 10 INTO v_dd FROM dw.fact_weather WHERE obs_date = v_target;
  DELETE FROM mart.load_forecast WHERE target_date = v_target;
  INSERT INTO mart.load_forecast (target_date, hour_no, mwh)
  SELECT v_target, hour_no, round(sum(kwh) / 1000 / count(DISTINCT usage_date) * coalesce(v_scale, 1) * v_dd, 4)
    FROM dw.fact_interval_usage
   WHERE usage_date IN (v_target - 7, v_target - 14, v_target - 21, v_target - 28) AND hour_no <= 24 GROUP BY hour_no;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.build_forecast(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_exposure(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.load_exposure(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 090
DECLARE n bigint;
BEGIN
  DELETE FROM mart.exposure_daily WHERE usage_date = p_batch_date;
  INSERT INTO mart.exposure_daily (usage_date, rate_class, kwh, rt_cost)
  SELECT f.usage_date, coalesce(d.rate_class, 'UNKNOWN'), sum(f.kwh), sum(f.kwh / 1000 * l.lmp)
    FROM dw.fact_interval_usage f
    JOIN dw.fact_lmp l ON l.price_date = f.usage_date AND l.hour_no = f.hour_no AND l.market = 'RT' AND l.pnode = 'COMED'
    LEFT JOIN dw.dim_account d ON d.account_key = f.account_key
   WHERE f.usage_date = p_batch_date GROUP BY 1, 2;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.load_exposure(p_batch_date date) OWNER TO dw_owner;

--
-- Name: load_mtd(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.load_mtd(p_batch_date date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 110. Upsert into the month to date table. New month starts clean.
DECLARE n bigint; v_month date := date_trunc('month', p_batch_date)::date;
BEGIN
  IF extract(day FROM p_batch_date) = 1 THEN
    DELETE FROM mart.account_mtd WHERE month_start = v_month;
  END IF;
  INSERT INTO mart.account_mtd AS m (month_start, account_no, mtd_kwh)
  SELECT v_month, account_no, kwh FROM mart.agg_daily WHERE usage_date = p_batch_date
  ON CONFLICT (month_start, account_no) DO UPDATE SET mtd_kwh = m.mtd_kwh + excluded.mtd_kwh;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.load_mtd(p_batch_date date) OWNER TO dw_owner;

--
-- Name: mark_exported(date, bigint); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.mark_exported(p_usage_date date, p_control_no bigint) RETURNS bigint
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
-- Stamp agg_daily rows that are already in a sent file so step 140 leaves them alone.
DECLARE n bigint;
BEGIN
  UPDATE mart.agg_daily a SET exported_control_no = p_control_no
    FROM mart.billing_export_dtl x
   WHERE x.control_no = p_control_no AND x.account_no = a.account_no AND x.usage_date = a.usage_date
     AND a.usage_date = p_usage_date AND a.exported_control_no IS NULL;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.mark_exported(p_usage_date date, p_control_no bigint) OWNER TO dw_owner;

--
-- Name: rebuild_mtd(date); Type: FUNCTION; Schema: mart; Owner: dw_owner
--

CREATE FUNCTION mart.rebuild_mtd(p_month date) RETURNS bigint
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO 'pg_catalog'
    AS $$
DECLARE n bigint; v_month date := date_trunc('month', p_month)::date;
BEGIN
  DELETE FROM mart.account_mtd WHERE month_start = v_month;
  INSERT INTO mart.account_mtd (month_start, account_no, mtd_kwh)
  SELECT v_month, account_no, sum(kwh) FROM mart.agg_daily
   WHERE usage_date >= v_month AND usage_date < v_month + interval '1 month' GROUP BY account_no;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION mart.rebuild_mtd(p_month date) OWNER TO dw_owner;

--
-- Name: snap_crm(); Type: FUNCTION; Schema: stg; Owner: dw_owner
--

CREATE FUNCTION stg.snap_crm() RETURNS bigint
    LANGUAGE plpgsql
    AS $$
-- step 040. Full copy of the CRM replica as it stands now.
DECLARE n bigint;
BEGIN
  TRUNCATE stg.crm_account;
  INSERT INTO stg.crm_account
  SELECT account_no, customer_name, rate_class, product_code, contract_end, broker_code, status,
         md5(concat_ws('|', customer_name, rate_class, product_code, contract_end, broker_code, status))
  FROM ext.crm_account;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;


ALTER FUNCTION stg.snap_crm() OWNER TO dw_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: dim_account; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.dim_account (
    account_key bigint NOT NULL,
    account_no text NOT NULL,
    customer_name text,
    rate_class text,
    product_code text,
    contract_end date,
    broker_code text,
    status text,
    row_hash text,
    valid_from date NOT NULL,
    valid_to date DEFAULT '9999-12-31'::date NOT NULL,
    is_current boolean DEFAULT true NOT NULL
);


ALTER TABLE dw.dim_account OWNER TO dw_owner;

--
-- Name: TABLE dim_account; Type: COMMENT; Schema: dw; Owner: dw_owner
--

COMMENT ON TABLE dw.dim_account IS 'Type 2. account_key -1 is the unknown member.';


--
-- Name: dim_account_account_key_seq; Type: SEQUENCE; Schema: dw; Owner: dw_owner
--

ALTER TABLE dw.dim_account ALTER COLUMN account_key ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME dw.dim_account_account_key_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: fact_interval_usage; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.fact_interval_usage (
    usage_date date NOT NULL,
    hour_no smallint NOT NULL,
    account_key bigint NOT NULL,
    account_no text NOT NULL,
    meter_no text NOT NULL,
    kwh numeric(12,3) NOT NULL,
    quality text,
    CONSTRAINT fact_interval_usage_hour_no_check CHECK (((hour_no >= 1) AND (hour_no <= 25)))
);


ALTER TABLE dw.fact_interval_usage OWNER TO dw_owner;

--
-- Name: fact_lmp; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.fact_lmp (
    market text NOT NULL,
    pnode text NOT NULL,
    price_date date NOT NULL,
    hour_no smallint NOT NULL,
    lmp numeric(10,4) NOT NULL
);


ALTER TABLE dw.fact_lmp OWNER TO dw_owner;

--
-- Name: fact_weather; Type: TABLE; Schema: dw; Owner: dw_owner
--

CREATE TABLE dw.fact_weather (
    station text NOT NULL,
    obs_date date NOT NULL,
    hour_no smallint NOT NULL,
    temp_f numeric(5,1),
    dewpoint_f numeric(5,1)
);


ALTER TABLE dw.fact_weather OWNER TO dw_owner;

--
-- Name: batch; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.batch (
    batch_date date NOT NULL,
    status text DEFAULT 'RUNNING'::text NOT NULL,
    opened_at timestamp with time zone DEFAULT now() NOT NULL,
    closed_at timestamp with time zone,
    CONSTRAINT batch_status_check CHECK ((status = ANY (ARRAY['RUNNING'::text, 'INCOMPLETE'::text, 'COMPLETE'::text])))
);


ALTER TABLE etl.batch OWNER TO dw_owner;

--
-- Name: COLUMN batch.batch_date; Type: COMMENT; Schema: etl; Owner: dw_owner
--

COMMENT ON COLUMN etl.batch.batch_date IS 'Usage date. The run that starts at 00:30 on the 15th has batch_date = the 14th.';


--
-- Name: file_registry; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.file_registry (
    file_name text NOT NULL,
    batch_date date NOT NULL,
    row_count integer NOT NULL,
    loaded_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.file_registry OWNER TO dw_owner;

--
-- Name: param; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.param (
    name text NOT NULL,
    value text NOT NULL,
    description text,
    updated_by text DEFAULT SESSION_USER NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE etl.param OWNER TO dw_owner;

--
-- Name: step_config; Type: TABLE; Schema: etl; Owner: dw_owner
--

CREATE TABLE etl.step_config (
    step_code text NOT NULL,
    step_name text NOT NULL,
    seq integer NOT NULL,
    depends_on text DEFAULT ''::text NOT NULL,
    on_fail text NOT NULL,
    max_retries integer DEFAULT 0 NOT NULL,
    timeout_min integer NOT NULL,
    enabled boolean DEFAULT true NOT NULL,
    CONSTRAINT step_config_on_fail_check CHECK ((on_fail = ANY (ARRAY['STOP'::text, 'CONTINUE'::text])))
);


ALTER TABLE etl.step_config OWNER TO dw_owner;

--
-- Name: COLUMN step_config.depends_on; Type: COMMENT; Schema: etl; Owner: dw_owner
--


… (the rest is in the original file)
```

## nightly.sh

[Open the file](inputs/nightly.sh) · shell script, 4 KB

```
#!/bin/bash
# nightly.sh - KRE warehouse batch driver
# usage: nightly.sh [-d YYYY-MM-DD] [-s STEP] [-f]
#   -d  batch date (= usage date). Default is yesterday, Chicago time.
#   -s  run this one step only. Dependencies are not checked.
#   -f  force: run even if the step is already logged SUCCESS.
# With no -s it walks etl.step_config in seq order, leaves out steps already logged
# SUCCESS for the date and runs the rest. Run it again to pick up where it stopped.
# rhudson 2024-02; steps moved out to steps.sh 2024-11; new host 2026-03
set -u -o pipefail
. "${KREDW_ENV:-/etc/kredw/kredw.env}"
STEPS="$KREDW_HOME/bin/steps.sh"
WHO="${SUDO_USER:-cron}"
BATCH_DATE=$(date -d yesterday +%F); ONLY=""; FORCE=0
while getopts "d:s:f" o; do
  case $o in
    d) BATCH_DATE=$OPTARG ;;
    s) ONLY=$OPTARG ;;
    f) FORCE=1 ;;
    *) sed -n '3,8p' "$0"; exit 64 ;;
  esac
done
export BATCH_DATE
LOG="$KREDW_LOG/nightly_${BATCH_DATE//-/}.log"

q()    { psql -X -qAt -v ON_ERROR_STOP=1 "$KREDW_DSN" -c "$1"; }
log()  { echo "$(date '+%F %T') $*" | tee -a "$LOG"; }
page() { echo "$*" | $PAGER_CMD; }
last() { q "select status from etl.v_step_status where batch_date='$BATCH_DATE' and step_code='$1'"; }

busy=$(q "select batch_date from etl.batch where status='RUNNING' limit 1") || { page "kredw: cannot reach database"; exit 70; }
if [ -n "$busy" ]; then
  log "REFUSED: batch $busy is RUNNING"; page "kredw: nightly.sh refused to start, batch $busy is RUNNING"; exit 75
fi
state=$(q "select status from etl.batch where batch_date='$BATCH_DATE'")
if [ "$state" = COMPLETE ] && [ $FORCE -eq 0 ]; then log "batch $BATCH_DATE is COMPLETE, nothing to do"; exit 0; fi
q "insert into etl.batch (batch_date) values ('$BATCH_DATE') on conflict (batch_date) do update set status='RUNNING'"

run_step() {   # code retries timeout
  local code=$1 tries=$(( $2 + 1 )) tmo=$3 a id rc out rows note
  for (( a=1; a<=tries; a++ )); do
    id=$(q "insert into etl.step_run (batch_date,step_code,attempt,status,forced,run_by) values ('$BATCH_DATE','$code',$a,'RUNNING',$FORCE::int::boolean,'$WHO') returning run_id")
    log "step $code attempt $a start"
    out=$(timeout "${tmo}m" "$STEPS" "$code" 2>>"$LOG"); rc=$?
    rows=$(sed -n 's/^ROWS=//p' <<<"$out" | tail -1)
    if [ $rc -eq 0 ]; then
      q "update etl.step_run set status='SUCCESS', finished_at=clock_timestamp(), exit_code=0, rows_affected=${rows:-null} where run_id=$id"
      log "step $code SUCCESS rows=${rows:-}"
      return 0
    fi
    note=$(grep -E 'ERROR|FATAL|closed|files' "$LOG" | tail -1 | tr -d "'" | cut -c1-180)
    [ $rc -eq 124 ] && note="timeout after $tmo min"
    q "update etl.step_run set status='FAILED', finished_at=clock_timestamp(), exit_code=$rc, note='$note' where run_id=$id"
    log "step $code attempt $a FAILED rc=$rc"
    [ $a -lt $tries ] && sleep "${RETRY_WAIT:-60}"
  done
  page "kredw: $BATCH_DATE step $code FAILED rc=$rc"
  return 1
}

while IFS='|' read -r code deps onfail retries tmo <&3; do
  if [ -n "$ONLY" ]; then
    [ "$code" = "$ONLY" ] || continue
  else
    blocked=""
    for d in $deps; do [ "$(last "$d")" = SUCCESS ] || blocked="$blocked $d"; done
    if [ $FORCE -eq 0 ] && [ "$(last "$code")" = SUCCESS ]; then continue; fi
    if [ -n "$blocked" ]; then
      q "insert into etl.step_run (batch_date,step_code,status,finished_at,run_by,note) values ('$BATCH_DATE','$code','SKIPPED',clock_timestamp(),'$WHO','waiting on$blocked')"
      log "step $code SKIPPED, waiting on$blocked"; continue
    fi
  fi
  if [ -n "$ONLY" ] && [ $FORCE -eq 0 ] && [ "$(last "$code")" = SUCCESS ]; then log "step $code already SUCCESS, use -f"; continue; fi
  run_step "$code" "$retries" "$tmo" || { [ "$onfail" = STOP ] && { log "stopping at $code"; break; }; }
done 3< <(q "select step_code,depends_on,on_fail,max_retries,timeout_min from etl.step_config where enabled order by seq")

left=$(q "select count(*) from etl.step_config c left join etl.v_step_status s on s.step_code=c.step_code and s.batch_date='$BATCH_DATE' where c.enabled and s.status is distinct from 'SUCCESS'")
if [ "$left" -eq 0 ]; then
  q "update etl.batch set status='COMPLETE', closed_at=now() where batch_date='$BATCH_DATE'"; log "batch $BATCH_DATE COMPLETE"
else
  q "update etl.batch set status='INCOMPLETE' where batch_date='$BATCH_DATE'"; log "batch $BATCH_DATE INCOMPLETE, $left step(s) outstanding"; exit 1
fi
```

## requeue\_files.sh

[Open the file](inputs/requeue_files.sh) · shell script, 1 KB

```
#!/bin/bash
# requeue_files.sh YYYY-MM-DD - put a day's ComEd files back in inbound from the archive
set -u
. "${KREDW_ENV:-/etc/kredw/kredw.env}"
[ $# -eq 1 ] || { echo "usage: requeue_files.sh YYYY-MM-DD"; exit 64; }
YMD=${1//-/}; n=0
[ -d "$KREDW_DATA/archive/$YMD" ] || { echo "no archive folder for $1"; exit 1; }
for f in "$KREDW_DATA/archive/$YMD"/COMED_867I_"$YMD"_*.csv; do
  [ -e "$f" ] && mv "$f" "$KREDW_DATA/inbound/" && n=$((n+1))
done
echo "$n file(s) moved to inbound"
```

## step\_config.csv

[Open the file](inputs/step_config.csv) · CSV table, 1 KB

| step\_code | step\_name | seq | depends\_on | on\_fail | max\_retries | timeout\_min | enabled |
|---|---|---|---|---|---|---|---|
| 010 | OPEN\_BATCH | 10 |   | STOP | 0 | 5 | t |
| 020 | GET\_FILES | 20 | 010 | STOP | 2 | 75 | t |
| 030 | LOAD\_INTERVAL | 30 | 020 | STOP | 1 | 90 | t |
| 040 | SNAP\_CRM | 40 | 010 | STOP | 2 | 30 | t |
| 050 | DIM\_ACCOUNT | 50 | 040 | STOP | 1 | 20 | t |
| 060 | FACT\_INTERVAL | 60 | 030 050 | STOP | 1 | 90 | t |
| 070 | LOAD\_LMP | 70 | 010 | CONTINUE | 1 | 15 | t |
| 080 | LOAD\_WEATHER | 80 | 010 | CONTINUE | 3 | 10 | t |
| 090 | EXPOSURE | 90 | 060 070 | CONTINUE | 1 | 30 | t |
| 100 | AGG\_DAILY | 100 | 060 | STOP | 1 | 45 | t |
| 110 | AGG\_MTD | 110 | 100 | CONTINUE | 0 | 20 | t |
| 120 | BUILD\_FCST | 120 | 080 100 | CONTINUE | 1 | 90 | t |
| 130 | SEND\_FCST | 130 | 120 | CONTINUE | 3 | 10 | t |
| 140 | BUILD\_BILLING | 140 | 100 | CONTINUE | 0 | 45 | t |
| 150 | SEND\_BILLING | 150 | 140 | CONTINUE | 3 | 10 | t |
| 160 | REFRESH\_BI | 160 | 090 110 | CONTINUE | 1 | 45 | t |
| 170 | HOUSEKEEPING | 170 | 130 150 160 | CONTINUE | 0 | 15 | t |

## step\_run\_export\_20260414.csv

[Open the file](inputs/step_run_export_20260414.csv) · CSV table, 145 KB

| run\_id | batch\_date | step\_code | attempt | status | started\_at | finished\_at | exit\_code | rows\_affected | forced | run\_by | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 21841 | 2026-01-12 | 010 | 1 | SUCCESS | 2026-01-13 06:30:02+00 | 2026-01-13 06:30:04+00 | 0 | 1 | f | cron |   |
| 21842 | 2026-01-12 | 020 | 1 | SUCCESS | 2026-01-13 06:30:04+00 | 2026-01-13 06:43:52+00 | 0 | 8 | f | cron |   |
| 21843 | 2026-01-12 | 030 | 1 | SUCCESS | 2026-01-13 06:43:52+00 | 2026-01-13 07:20:30+00 | 0 | 230664 | f | cron |   |
| 21844 | 2026-01-12 | 040 | 1 | SUCCESS | 2026-01-13 07:20:31+00 | 2026-01-13 07:28:21+00 | 0 | 10500 | f | cron |   |
| 21845 | 2026-01-12 | 050 | 1 | SUCCESS | 2026-01-13 07:28:21+00 | 2026-01-13 07:34:00+00 | 0 | 13 | f | cron |   |
| 21846 | 2026-01-12 | 060 | 1 | SUCCESS | 2026-01-13 07:34:00+00 | 2026-01-13 08:17:44+00 | 0 | 230664 | f | cron |   |
| 21847 | 2026-01-12 | 070 | 1 | SUCCESS | 2026-01-13 08:17:44+00 | 2026-01-13 08:21:06+00 | 0 | 96 | f | cron |   |
| 21848 | 2026-01-12 | 080 | 1 | SUCCESS | 2026-01-13 08:21:07+00 | 2026-01-13 08:22:50+00 | 0 | 192 | f | cron |   |
| 21849 | 2026-01-12 | 090 | 1 | SUCCESS | 2026-01-13 08:22:50+00 | 2026-01-13 08:32:06+00 | 0 | 3 | f | cron |   |
| 21850 | 2026-01-12 | 100 | 1 | SUCCESS | 2026-01-13 08:32:07+00 | 2026-01-13 08:50:50+00 | 0 | 9293 | f | cron |   |
| 21851 | 2026-01-12 | 110 | 1 | SUCCESS | 2026-01-13 08:50:50+00 | 2026-01-13 08:59:22+00 | 0 | 9293 | f | cron |   |
| 21852 | 2026-01-12 | 120 | 1 | SUCCESS | 2026-01-13 08:59:22+00 | 2026-01-13 09:50:24+00 | 0 | 24 | f | cron |   |
| 21853 | 2026-01-12 | 130 | 1 | SUCCESS | 2026-01-13 09:50:24+00 | 2026-01-13 09:51:26+00 | 0 | 24 | f | cron |   |
| 21854 | 2026-01-12 | 140 | 1 | SUCCESS | 2026-01-13 09:51:27+00 | 2026-01-13 10:12:11+00 | 0 | 9293 | f | cron |   |
| 21855 | 2026-01-12 | 150 | 1 | SUCCESS | 2026-01-13 10:12:11+00 | 2026-01-13 10:14:25+00 | 0 | 9293 | f | cron |   |
| 21856 | 2026-01-12 | 160 | 1 | SUCCESS | 2026-01-13 10:14:25+00 | 2026-01-13 10:27:15+00 | 0 | 2 | f | cron |   |
| 21857 | 2026-01-12 | 170 | 1 | SUCCESS | 2026-01-13 10:27:15+00 | 2026-01-13 10:28:49+00 | 0 | 1 | f | cron |   |
| 21858 | 2026-01-13 | 010 | 1 | SUCCESS | 2026-01-14 06:30:02+00 | 2026-01-14 06:30:03+00 | 0 | 1 | f | cron |   |
| 21859 | 2026-01-13 | 020 | 1 | SUCCESS | 2026-01-14 06:30:04+00 | 2026-01-14 06:36:26+00 | 0 | 8 | f | cron |   |
| 21860 | 2026-01-13 | 030 | 1 | SUCCESS | 2026-01-14 06:36:27+00 | 2026-01-14 07:11:30+00 | 0 | 230712 | f | cron |   |
| 21861 | 2026-01-13 | 040 | 1 | SUCCESS | 2026-01-14 07:11:31+00 | 2026-01-14 07:19:51+00 | 0 | 10503 | f | cron |   |
| 21862 | 2026-01-13 | 050 | 1 | SUCCESS | 2026-01-14 07:19:51+00 | 2026-01-14 07:25:46+00 | 0 | 30 | f | cron |   |
| 21863 | 2026-01-13 | 060 | 1 | SUCCESS | 2026-01-14 07:25:46+00 | 2026-01-14 08:08:18+00 | 0 | 230712 | f | cron |   |
| 21864 | 2026-01-13 | 070 | 1 | SUCCESS | 2026-01-14 08:08:18+00 | 2026-01-14 08:11:27+00 | 0 | 96 | f | cron |   |
| 21865 | 2026-01-13 | 080 | 1 | SUCCESS | 2026-01-14 08:11:27+00 | 2026-01-14 08:13:24+00 | 0 | 192 | f | cron |   |
| 21866 | 2026-01-13 | 090 | 1 | SUCCESS | 2026-01-14 08:13:24+00 | 2026-01-14 08:22:08+00 | 0 | 3 | f | cron |   |
| 21867 | 2026-01-13 | 100 | 1 | SUCCESS | 2026-01-14 08:22:08+00 | 2026-01-14 08:39:40+00 | 0 | 9295 | f | cron |   |
| 21868 | 2026-01-13 | 110 | 1 | SUCCESS | 2026-01-14 08:39:40+00 | 2026-01-14 08:49:06+00 | 0 | 9295 | f | cron |   |
| 21869 | 2026-01-13 | 120 | 1 | SUCCESS | 2026-01-14 08:49:06+00 | 2026-01-14 09:34:07+00 | 0 | 24 | f | cron |   |
| 21870 | 2026-01-13 | 130 | 1 | SUCCESS | 2026-01-14 09:34:08+00 | 2026-01-14 09:35:09+00 | 0 | 24 | f | cron |   |
| 21871 | 2026-01-13 | 140 | 1 | SUCCESS | 2026-01-14 09:35:10+00 | 2026-01-14 09:58:14+00 | 0 | 9295 | f | cron |   |
| 21872 | 2026-01-13 | 150 | 1 | SUCCESS | 2026-01-14 09:58:15+00 | 2026-01-14 10:00:26+00 | 0 | 9295 | f | cron |   |
| 21873 | 2026-01-13 | 160 | 1 | SUCCESS | 2026-01-14 10:00:27+00 | 2026-01-14 10:14:12+00 | 0 | 2 | f | cron |   |
| 21874 | 2026-01-13 | 170 | 1 | SUCCESS | 2026-01-14 10:14:12+00 | 2026-01-14 10:15:52+00 | 0 | 1 | f | cron |   |
| 21875 | 2026-01-14 | 010 | 1 | SUCCESS | 2026-01-15 06:30:02+00 | 2026-01-15 06:30:04+00 | 0 | 1 | f | cron |   |
| 21876 | 2026-01-14 | 020 | 1 | SUCCESS | 2026-01-15 06:30:05+00 | 2026-01-15 06:40:54+00 | 0 | 8 | f | cron |   |
| 21877 | 2026-01-14 | 030 | 1 | SUCCESS | 2026-01-15 06:40:54+00 | 2026-01-15 07:14:59+00 | 0 | 230760 | f | cron |   |
| 21878 | 2026-01-14 | 040 | 1 | SUCCESS | 2026-01-15 07:14:59+00 | 2026-01-15 07:23:10+00 | 0 | 10506 | f | cron |   |
| 21879 | 2026-01-14 | 050 | 1 | SUCCESS | 2026-01-15 07:23:10+00 | 2026-01-15 07:29:22+00 | 0 | 32 | f | cron |   |
| 21880 | 2026-01-14 | 060 | 1 | SUCCESS | 2026-01-15 07:29:22+00 | 2026-01-15 08:04:52+00 | 0 | 230760 | f | cron |   |
| 21881 | 2026-01-14 | 070 | 1 | SUCCESS | 2026-01-15 08:04:53+00 | 2026-01-15 08:07:51+00 | 0 | 96 | f | cron |   |
| 21882 | 2026-01-14 | 080 | 1 | SUCCESS | 2026-01-15 08:07:51+00 | 2026-01-15 08:09:38+00 | 0 | 192 | f | cron |   |
| 21883 | 2026-01-14 | 090 | 1 | SUCCESS | 2026-01-15 08:09:39+00 | 2026-01-15 08:18:45+00 | 0 | 3 | f | cron |   |
| 21884 | 2026-01-14 | 100 | 1 | SUCCESS | 2026-01-15 08:18:45+00 | 2026-01-15 08:39:41+00 | 0 | 9297 | f | cron |   |
| 21885 | 2026-01-14 | 110 | 1 | SUCCESS | 2026-01-15 08:39:42+00 | 2026-01-15 08:49:26+00 | 0 | 9297 | f | cron |   |
| 21886 | 2026-01-14 | 120 | 1 | SUCCESS | 2026-01-15 08:49:26+00 | 2026-01-15 09:34:27+00 | 0 | 24 | f | cron |   |
| 21887 | 2026-01-14 | 130 | 1 | SUCCESS | 2026-01-15 09:34:27+00 | 2026-01-15 09:35:35+00 | 0 | 24 | f | cron |   |
| 21888 | 2026-01-14 | 140 | 1 | SUCCESS | 2026-01-15 09:35:36+00 | 2026-01-15 09:55:49+00 | 0 | 9297 | f | cron |   |
| 21889 | 2026-01-14 | 150 | 1 | SUCCESS | 2026-01-15 09:55:49+00 | 2026-01-15 09:57:57+00 | 0 | 9297 | f | cron |   |
| 21890 | 2026-01-14 | 160 | 1 | SUCCESS | 2026-01-15 09:57:57+00 | 2026-01-15 10:13:30+00 | 0 | 2 | f | cron |   |
| 21891 | 2026-01-14 | 170 | 1 | SUCCESS | 2026-01-15 10:13:30+00 | 2026-01-15 10:15:03+00 | 0 | 1 | f | cron |   |
| 21892 | 2026-01-15 | 010 | 1 | SUCCESS | 2026-01-16 06:30:02+00 | 2026-01-16 06:30:03+00 | 0 | 1 | f | cron |   |
| 21893 | 2026-01-15 | 020 | 1 | SUCCESS | 2026-01-16 06:30:04+00 | 2026-01-16 06:35:45+00 | 0 | 8 | f | cron |   |
| 21894 | 2026-01-15 | 030 | 1 | SUCCESS | 2026-01-16 06:35:45+00 | 2026-01-16 07:08:58+00 | 0 | 230832 | f | cron |   |
| 21895 | 2026-01-15 | 040 | 1 | SUCCESS | 2026-01-16 07:08:59+00 | 2026-01-16 07:18:19+00 | 0 | 10510 | f | cron |   |
| 21896 | 2026-01-15 | 050 | 1 | SUCCESS | 2026-01-16 07:18:20+00 | 2026-01-16 07:23:51+00 | 0 | 30 | f | cron |   |
| 21897 | 2026-01-15 | 060 | 1 | SUCCESS | 2026-01-16 07:23:51+00 | 2026-01-16 08:02:33+00 | 0 | 230832 | f | cron |   |
| 21898 | 2026-01-15 | 070 | 1 | SUCCESS | 2026-01-16 08:02:33+00 | 2026-01-16 08:05:36+00 | 0 | 96 | f | cron |   |
| 21899 | 2026-01-15 | 080 | 1 | SUCCESS | 2026-01-16 08:05:36+00 | 2026-01-16 08:07:33+00 | 0 | 192 | f | cron |   |

… (1,543 more rows in the original file)

## steps.sh

[Open the file](inputs/steps.sh) · shell script, 4 KB

```
#!/bin/bash
# steps.sh CODE - one function per warehouse step, called by nightly.sh with BATCH_DATE set
# Last line of output is ROWS=n, nightly.sh logs it.
set -u -o pipefail
. "${KREDW_ENV:-/etc/kredw/kredw.env}"
YMD=${BATCH_DATE//-/}
IN="$KREDW_DATA/inbound"; ARC="$KREDW_DATA/archive"; OUT="$KREDW_DATA/outbound"
SQL="psql -X -qAt -v ON_ERROR_STOP=1 $KREDW_DSN"
fn() { local n; n=$($SQL -c "select $1") || return 3; echo "ROWS=$n"; }

step_010() { echo "ROWS=1"; }        # batch row is opened by nightly.sh; kept so the numbering holds

step_020() {                         # ComEd 867 interval files from GridBridge
  local want have i
  mkdir -p "$IN" "$ARC/$YMD"
  for i in $(seq 1 "${POLL_MAX:-12}"); do
    printf 'lcd %s\ncd /outbound/KRE\n-get COMED_867I_%s.manifest\n-get COMED_867I_%s_*.csv\n' "$IN" "$YMD" "$YMD" | sftp -q -b - "$GRIDBRIDGE" >&2
    want=$(sed -n 's/^files=//p' "$IN/COMED_867I_$YMD.manifest" 2>/dev/null)
    have=$(ls "$IN"/COMED_867I_"$YMD"_*.csv 2>/dev/null | wc -l)
    [ -n "$want" ] && [ "$have" -eq "$want" ] && { echo "ROWS=$have"; return 0; }
    sleep "${POLL_WAIT:-300}"
  done
  echo "files: have $have, manifest says ${want:-nothing}" >&2; return 4
}

step_030() {                         # files to stg.interval_raw
  local f b n
  $SQL -c "truncate stg.interval_raw" || return 3
  for f in "$IN"/COMED_867I_"$YMD"_*.csv; do
    [ -e "$f" ] || continue
    b=$(basename "$f")
    if [ -n "$($SQL -c "select 1 from etl.file_registry where file_name='$b'")" ]; then
      echo "$b already registered, not loaded" >&2; mv "$f" "$ARC/$YMD/"; continue
    fi
    $SQL -c "\copy stg.interval_raw from '$f' with (format csv, header true)" || return 3
    n=$(( $(wc -l < "$f") - 1 ))
    $SQL -c "insert into etl.file_registry (file_name,batch_date,row_count) values ('$b','$BATCH_DATE',$n)" || return 3
    mv "$f" "$ARC/$YMD/"
  done
  echo "ROWS=$($SQL -c 'select count(*) from stg.interval_raw')"
}

step_040() { fn "stg.snap_crm()"; }
step_050() { fn "dw.load_dim_account('$BATCH_DATE')"; }
step_060() { fn "dw.load_fact_interval('$BATCH_DATE')"; }
step_070() { local n; n=$($SQL -c "call etl.load_lmp('$BATCH_DATE')") || return 3; echo "ROWS=$n"; }
step_080() { fn "dw.load_weather('$BATCH_DATE')"; }
step_090() { fn "mart.load_exposure('$BATCH_DATE')"; }

step_100() {                         # daily totals per account
  psql -X -q "$KREDW_DSN" <<SQL
\set d '$BATCH_DATE'
DELETE FROM mart.agg_daily WHERE usage_date = :'d';
INSERT INTO mart.agg_daily (usage_date, account_key, account_no, kwh, peak_kwh)
SELECT usage_date, min(account_key), account_no, sum(kwh), max(kwh)
  FROM dw.fact_interval_usage
 WHERE usage_date = :'d'
 GROUP BY usage_date, account_no;
\echo ROWS=:ROW_COUNT
SQL
}

step_110() { fn "mart.load_mtd('$BATCH_DATE')"; }
step_120() { fn "mart.build_forecast('$BATCH_DATE')"; }

step_130() {                         # forecast to the supply desk share
  local f="$OUT/KRE_LOADFCST_CURRENT.csv" t
  t=$(date -d "$BATCH_DATE +2 days" +%F)
  $SQL -c "\copy (select target_date, hour_no, mwh from mart.load_forecast where target_date='$t' order by hour_no) to '$f' with (format csv, header true)" || return 3
  cp "$f" "$SUPPLY_SHARE/KRE_LOADFCST_CURRENT.csv" || return 5
  echo "ROWS=$(( $(wc -l < "$f") - 1 ))"
}

step_140() { fn "mart.build_billing_export('$BATCH_DATE')"; }

step_150() {                         # billing file to Ledgerline
  local c f
  c=$($SQL -c "select max(control_no) from mart.billing_export_hdr where batch_date='$BATCH_DATE'") || return 3
  [ -n "$c" ] || { echo "ERROR no billing export for $BATCH_DATE" >&2; return 6; }
  f="$OUT/KRE_USAGE_$c.csv"
  $SQL -c "\copy (select control_no, account_no, usage_date, kwh from mart.billing_export_dtl where control_no=$c order by account_no, usage_date) to '$f' with (format csv, header true)" || return 3
  printf 'cd /in/KRE\nput %s\n' "$f" | sftp -q -b - "$LEDGERLINE" >&2 || return 5
  $SQL -c "update mart.billing_export_hdr set sent_at=now() where control_no=$c" || return 3
  echo "ROWS=$(( $(wc -l < "$f") - 1 ))"
}

step_160() {
  $SQL -c "refresh materialized view mart.mv_mtd_dashboard" && $SQL -c "refresh materialized view mart.mv_exposure" || return 3
  echo "ROWS=2"
}

step_170() {                         # archive folders and logs
  local d cut n=0
  cut=$(date -d "$BATCH_DATE -14 days" +%Y%m%d)
  for d in "$ARC"/2*; do
    [ -d "$d" ] && [[ "$(basename "$d")" < "$cut" ]] && { rm -rf "$d"; n=$((n+1)); }
  done
  find "$KREDW_LOG" -name 'nightly_*.log' -mtime +60 -delete
  echo "ROWS=$n"
}

"step_$1"
```
