# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KRE\_DW\_Batch\_Runbook\_2026.docx

[Open the file](output/KRE_DW_Batch_Runbook_2026.docx) · Word document, 61 KB

**KRE warehouse nightly batch: restart and recovery**

On-call runbook, for use from Monday 4 May 2026. All times are Chicago time. Written from the system as it stood on 14 April 2026.

**YOU HAVE BEEN PAGED. START HERE.**

**1. Read the page.** “DATE step NNN **FAILED**”: carry on below. “**refused to start**, batch DATE is RUNNING”: an earlier night is stuck and last night has not run, go to section 4 (page [10](#the-server-went-down-mid-batch-or-a-batch-is-stuck)). “**cannot reach database**”: try step 2. If you can log in, go to section 5 (page [11](#nights-that-never-ran)). If you cannot, go to section 8 (page [15](#when-to-wake-ruben)).

**2. Open two windows.** Use your own login (slee, dmunoz or dmendez) and the date **from the page**.

FIRST WINDOW: TERMINAL

ssh slee@kredw01

tmux new -A -s batch

D=2026-05-05; L=/var/log/kredw/nightly\_\${D//-/}.log; tail -20 \$L

SECOND WINDOW: PSQL

ssh slee@kredw01

PGTZ=America/Chicago psql -h kredw01 -d kredw -P pager=off -v d=2026-05-05

**3. Is it still working on other steps?** In psql. If this says RUNNING, wait until it says INCOMPLETE (the batch usually ends by 04:00).

PSQL

select status from etl.batch where batch_date=:'d';

**4. Do what the table says for the step that failed. Then resume.**

| **Step that failed** | **Before you resume**                                                 | **Resume by this time, or no forecast by 08:15** |
|----------------------|-----------------------------------------------------------------------|--------------------------------------------------|
| 020                  | **Phone GridBridge first.** Card 020, page [4](#c020)                 | 04:43                                            |
| 030                  | **Put the files back first.** Card 030, page [4](#c030)               | 05:16                                            |
| 040, 050             | Nothing.                                                              | 05:53, 06:02                                     |
| 060                  | **Read the error first.** Card 060, page [5](#c060)                   | 06:07                                            |
| 070                  | **Put the price marker back first.** Card 070, page [6](#c070)        | not affected                                     |
| 080                  | Nothing. If it fails again, card 080, page [6](#c080)                 | 07:27                                            |
| 100                  | Nothing.                                                              | 07:01                                            |
| 110                  | **Check whether it already went in.** Card 110, page [7](#c110)       | not affected                                     |
| 120                  | Nothing.                                                              | 07:29                                            |
| 130                  | Nothing. If it fails again, card 130, page [8](#c130)                 | 08:13                                            |
| 140                  | **Check whether a file was already built.** Card 140, page [9](#c140) | not affected                                     |
| 090, 150, 160, 170   | Nothing.                                                              | not affected                                     |

TERMINAL: RESUME. LEAVES OUT WHAT SUCCEEDED, RUNS THE REST

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D

**After a timeout (rc=124) or a lost connection, wait until this returns 0 rows before you resume.** The old command may still be working.

PSQL

select pid, date_trunc('second', now()-query_start) as running_for, left(query,60) as query

from pg_stat_activity where usename='dw_batch' and state\<\>'idle';

**5. It worked when** the last line reads batch 2026-05-05 COMPLETE. COMPLETE alone does not prove the numbers: do the sign-off (section 7, page [14](#morning-sign-off)).

**6. No correct forecast by 08:15?** Phone Danielle Wong, 312-555-0128, from 06:00 and before 08:15. Yesterday’s file is still on the share and she could bid on it. Late billing harms nobody. Late dashboards only need a note to Steven Wells.

**NEVER** use -f without -s. **NEVER** rerun 100, 110 or 140 once they say SUCCESS, unless a card tells you to. **Wake Ruben, 312-555-0142,** only if the forecast is still possible and you cannot log in, the disk is full, or the same step fails again after its card. Full list: section 8.

##### Where to find it

| **1** Before you type anything, page [2](#before-you-type-anything)                                                       | **6** The batch finished but the numbers are wrong, page [12](#the-batch-finished-but-the-numbers-are-wrong) |
|---------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| **2** Latest time to restart each step, page [3](#latest-time-to-restart-each-step)                                       | **7** Morning sign-off, page [14](#morning-sign-off)                                                         |
| **3** Step cards, 010 to 170, page [4](#step-cards-010-to-170)                                                            | **8** When to wake Ruben, page [15](#when-to-wake-ruben)                                                     |
| **4** The server went down mid-batch, or a batch is stuck, page [10](#the-server-went-down-mid-batch-or-a-batch-is-stuck) | **9** People, rota, clock changes, page [16](#people-rota-clock-changes)                                     |
| **5** Nights that never ran, page [11](#nights-that-never-ran)                                                            | **10** Not settled yet, page [17](#not-settled-yet)                                                          |

#### 1 Before you type anything

**Batch date is the day the electricity was used, not the day you are in.** The run that starts at 00:30 on Wednesday 6 May has batch date 2026-05-05. \$D in the terminal and :'d' in psql both hold the batch date. Every command here uses them, so set them first and check them.

TERMINAL

D=2026-05-05; L=/var/log/kredw/nightly\_\${D//-/}.log; echo \$D

PSQL

\set d 2026-05-05

\echo :d

Grey commands go in the terminal window. Blue commands go in the psql window. Run the batch inside tmux. If your laptop drops out, the batch carries on: log in again and type tmux attach -t batch.

##### The three ways to run the batch

**Resume.** Leaves out steps already logged SUCCESS and runs everything else in order. Nearly always what you want. If the night never ran, it runs all of it.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D

**One step.** Runs only that step and does not check what it depends on. It ends with “INCOMPLETE, n step(s) outstanding” if other steps are still to do. That is normal. Look for “step 130 SUCCESS” on the line above.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s 130

**One step again,** even though it already says SUCCESS. Only where a card or section 6 says so.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s 130 -f

**NEVER use -f without -s. It reruns the whole night.** The usage files are already used, so it empties the day, sends the supply desk 24 zeros and reports COMPLETE. Section 6.1 repairs it.

##### Where did it stop?

PSQL

select step_code, status, attempt, started_at::timestamp(0) as started, exit_code as rc,

rows_affected as rows, left(note,60) as note

from etl.v_step_status where batch_date=:'d' order by step_code;

SKIPPED means a step it depends on has not succeeded. Resume runs it. The note can quote an older error from the same night, so trust the last lines of the log: tail -40 \$L.

| **rc** | **Meaning**                                                                                            |
|--------|--------------------------------------------------------------------------------------------------------|
| 2 or 3 | The database refused or dropped the command. The ERROR line in the log says why.                       |
| 4      | Step 020: not all ComEd files have arrived.                                                            |
| 5      | The file could not be copied: to the supply share (130) or to Ledgerline (150).                        |
| 6      | Step 150: step 140 has not built a file.                                                               |
| 124    | Timed out. **The work may still be running, or may have finished anyway.** Run “Still running?” first. |

##### Still running?

Run this after any timeout, lost connection or crash. Wait until it returns **0 rows** before you resume.

PSQL

select pid, date_trunc('second', now()-query_start) as running_for, left(query,60) as query

from pg_stat_activity where usename='dw_batch' and state\<\>'idle';

You cannot cancel what it shows. If it is still there after 30 minutes, go by section 8.

#### 2 Latest time to restart each step

The supply desk needs the forecast by **08:15** (09:15 Eastern). Ledgerline needs the billing file by **05:00** (06:00 Eastern) to post it the same business day. The dashboards are due at **08:30**, weekdays. Each time below is the deadline less the slowest successful run of every step still to run, batch dates 14 March to 13 April.

##### Table A. The night stopped at this step and everything after it is still to run

| **Step**          | **Slowest run, min:sec** | **On batch date** | **Forecast 08:15, resume** | **Forecast 08:15, short cut** | **Billing 05:00** | **Dashboards 08:30** |
|-------------------|--------------------------|-------------------|----------------------------|-------------------------------|-------------------|----------------------|
| 010 OPEN_BATCH    | 0:03                     | several           | 04:43                      | 05:05                         | 01:05             | 04:20                |
| 020 GET_FILES     | 33:10                    | 6 Apr             | 04:43                      | 05:05                         | 01:05             | 04:20                |
| 030 LOAD_INTERVAL | 36:52                    | 16 Mar            | 05:16                      | 05:39                         | 01:38             | 04:53                |
| 040 SNAP_CRM      | 8:41                     | 26 Mar            | 05:53                      | 06:15                         | 02:15             | 05:30                |
| 050 DIM_ACCOUNT   | 5:27                     | 17 Mar            | 06:02                      | 06:24                         | 02:23             | 05:39                |
| 060 FACT_INTERVAL | 39:08                    | 25 Mar            | 06:07                      | 06:30                         | 02:29             | 05:44                |
| 070 LOAD_LMP      | 3:19                     | 29 Mar            | 06:47                      | –                             | 03:08             | 06:23                |
| 080 LOAD_WEATHER  | 1:48                     | 13 Apr            | 06:50                      | 07:09                         | 03:11             | 06:26                |
| 090 EXPOSURE      | 9:36                     | 11 Apr            | 06:52                      | –                             | 03:13             | 06:28                |
| 100 AGG_DAILY     | 18:23                    | 31 Mar            | 07:01                      | 07:10                         | 03:23             | 06:38                |
| 110 AGG_MTD       | 9:14                     | 1 Apr             | 07:20                      | –                             | 03:41             | 06:56                |
| 120 BUILD_FCST    | 44:31                    | 15 Mar            | 07:29                      | 07:29                         | 03:50             | 07:05                |
| 130 SEND_FCST     | 1:07                     | 22 Mar            | 08:13                      | 08:13                         | 04:35             | 07:50                |
| 140 BUILD_BILLING | 21:26                    | 20 Mar            | –                          | –                             | 04:36             | 07:51                |
| 150 SEND_BILLING  | 2:12                     | 7 Apr             | –                          | –                             | 04:57             | 08:13                |
| 160 REFRESH_BI    | 14:47                    | 18 Mar            | –                          | –                             | –                 | 08:15                |
| 170 HOUSEKEEPING  | 1:34                     | 9 Apr             | –                          | –                             | –                 | –                    |

##### Table B. Only this step failed. The rest of the night is done

Steps 070 to 090 and 110 to 160 do not stop the batch when they fail. Only they and the steps that wait for them are left.

| **Failed step**  | **070**    | **080**   | **090**    | **110**    | **120**   | **130**   | **140**   | **150**   | **160**    |
|------------------|------------|-----------|------------|------------|-----------|-----------|-----------|-----------|------------|
| Delivery at risk | Dashboards | Forecast  | Dashboards | Dashboards | Forecast  | Forecast  | Billing   | Billing   | Dashboards |
| Resume by        | **08:02**  | **07:27** | **08:05**  | **08:05**  | **07:29** | **08:13** | **04:36** | **04:57** | **08:15**  |

**What these times leave out.**

- A second attempt. If the step fails again you lose its run time again. Start as early as you can.

- **Step 110 is less certain than it looks.** Its slowest logged success took 9:14, but on 2 of 31 nights (30 March, 8 April) it ran past its 20-minute limit. The log shows 5 h 41 min for 8 April because it was marked SUCCESS by hand. That is not a run time and is not used.

- Late files. Step 020’s 33:10 was mostly waiting for GridBridge. What matters is that step 030 starts by 05:16, or 05:39 with the short cut.

##### Forecast short cut

Use it when the resume time has passed but the short-cut time has not. It runs only what the forecast needs, skips what already succeeded and stops if a step fails. Do any “First” item on the failed step’s card before you start.

TERMINAL

for s in 010 020 030 040 050 060 080 100 120 130; do

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s \$s

tail -2 \$L \| grep -q "step \$s .\*SUCCESS" \|\| break

done

**Worked when** the last two lines include “step 130 SUCCESS rows=24”. Then run RESUME for the rest of the night.

#### 3 Step cards, 010 to 170

RESUME is the same command on every card. In every case the log must also show “step NNN SUCCESS”. For scale, batch date 13 April had 235,776 usage rows and 9,506 accounts, growing by about 50 rows and 2 or 3 accounts a day.

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

[TABLE]

#### 4 The server went down mid-batch, or a batch is stuck

After a crash the night stays marked RUNNING, and every later night is refused until you clear it. A dead server cannot page you. You may only find out from the sign-off, or from the next night’s “refused to start”.

**1.** **Is the server back?** If you cannot log in, or this does not say “accepting connections”, go to section 8.

TERMINAL

uptime -s; pg_isready -h kredw01

**2.** **Is a batch really running?** No output means no. If a line appears, the batch is alive: leave it alone and do **not** clear it.

TERMINAL

pgrep -af 'nightly.sh'

**3.** **Run “Still running?”** (section 1) until it returns 0 rows.

**4.** **Which night is stuck, and at which step?** Write the step down. The next command wipes the marker.

PSQL

select b.batch_date, s.step_code from etl.batch b

left join etl.v_step_status s on s.batch_date=b.batch_date and s.status='RUNNING'

where b.status='RUNNING';

**5.** **Set D and d to that date** (section 1), then clear it. The reply is 1, or 0 if it stopped between steps.

PSQL

select etl.clear_running(:'d');

select status from etl.batch where batch_date=:'d';

**Worked when** the status is INCOMPLETE.

**6.** **Repair the step that was interrupted.**

| **Interrupted step**        | **Do this before you resume**                                                                         |
|-----------------------------|-------------------------------------------------------------------------------------------------------|
| **030**                     | “First” on card 030                                                                                   |
| **070**                     | “First” on card 070                                                                                   |
| **110**                     | “First” on card 110. The month to date may or may not have gone in.                                   |
| **140**                     | “First” on card 140                                                                                   |
| **150**                     | Nothing. Afterwards check the row count with Ledgerline, card 150.                                    |
| **Any other step, or none** | Nothing. These steps either finished completely or left nothing behind that a rerun does not replace. |

**7.** **Is the supply share still mounted?** The first word of the second line must not be a single /. If it is, the share is missing: use “If not” on card 130 for the forecast.

TERMINAL

findmnt -T /mnt/supply/forecast

**8.** **Has a later night been refused or missed?** If so, go to section 5.3 before you resume.

**9.** **Resume**, then do the sign-off.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D

**10.** **Check the billing numbers.** After a database crash the next number can jump by up to about 32. Run the last query on card 140 and give Tariq the whole range at 08:00. Until he confirms it void, Ledgerline holds the new file and all later ones.

#### 5 Nights that never ran

**A night that never starts sends no page.** The sign-off is what finds it: the batch status says NEVER RAN, or the night appears in line 2. By 05:30 it is too late for that day’s forecast, which needs a start by 05:05. See section 10. First ask whether a later night has already run:

PSQL

select max(batch_date) from etl.step_run where step_code='050' and status='SUCCESS';

**Earlier than the missed night:** 5.1. **Later than the missed night:** 5.2. **Two or more nights missing:** 5.3.

##### 5.1 Last night did not run, and nothing later has

Run it all. To make the forecast it must start by **04:43**, or by **05:05** with the short cut in section 2. If it is later than that, phone Danielle from 06:00 and run it anyway.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D

**Worked when** the last line is “batch … COMPLETE” and the sign-off passes.

##### 5.2 An older night is missing and a later night has already run

Do not simply run the old date. It would replace today’s forecast with an old one, and write today’s CRM details into the past. You run it without steps 040, 050, 120 and 130. Daytime is best. **Start by 21:00:** it can take 3 h 12 min, and if it is still running at 00:30 the new night is refused. Nothing here is worth waking anyone for.

**1.** **Are the files still there?** Files are delivered the morning after the batch date. Count calendar days from that morning.

| **Days since delivery** | **Where the files are**                                                                                                                |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **0 to 7**              | Still at GridBridge. Step 020 fetches them.                                                                                            |
| **8 to 14**             | Phone GridBridge, 800-555-0176, any hour. Quote KRE-01 and the file names (card 020) and ask for a re-drop. Most take under two hours. |
| **More than 14**        | Gone. ComEd must resend, about ten business days. Tell Julia and Ruben in office hours.                                                |

If that night’s files were fetched at the time, our own archive also keeps them for 14 days: ls /data/archive/\${D//-/}.

**2.** **Set D and d to the missed date** and open the night.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s 010

**3.** **Mark the steps that must not run.** Steps that already succeeded are left as they are. If the missed date is the 1st of a month, this marks 110 too, because running it would wipe the month.

PSQL

select etl.mark_step(:'d'::date, s, 'SUCCESS', 'not run: a later night is already loaded')

from unnest(case when extract(day from :'d'::date)=1 then array\['040','050','110','120','130'\]

else array\['040','050','120','130'\] end) as s

where not exists (select 1 from etl.v_step_status v

where v.batch_date=:'d' and v.step_code=s and v.status='SUCCESS');

You get one line for each step it marked.

**4.** **If the night had got part of the way:** 020 had succeeded but 060 had not. Staging now holds another night, so do “First” on card 030, then run the line below. If it stopped at 070, 110 or 140, do “First” on that card.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s 030 -f

**5.** **Run the rest.**

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D

**6.** **Run the sign-off for the missed date.** It worked when every line is ok **except the two about today’s forecast**: “Forecast hours” and “Last forecast sent”. Those two must fail. If they pass, you have sent an old forecast: section 6.3 now. Two exceptions: line 2 also lists any other nights still to do, and if the date was the 1st, lines 10 and 11 fail until step 7. “step 070 SUCCESS rows=0” is normal here, because the later night already loaded the prices.

**7.** **Tell people in office hours.** Tariq: which usage date went out late, and under which number. Tell Ruben too if “Accounts not matched to the CRM” is above 0, because those accounts are not billed. If the date was the 1st, ask Ruben to run mart.rebuild_mtd for the month, then run:

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s 160 -f

##### 5.3 Two or more nights to run

**Newest first.** Only last night’s batch makes today’s forecast, and there is rarely time for two.

- If an older night has step 140 SUCCESS and 150 not, send that file first. It takes two minutes and keeps Ledgerline’s numbers in order. Set D to the older night, then:

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s 150

- Set D back. Run last night as in 5.1. Then do each older night as in 5.2, including any night that stopped part way.

#### 6 The batch finished but the numbers are wrong

The sign-off sends you here. If the wrong forecast is already on the share, phone Danielle from 06:00: “Do not use the file on the share”, and say when a good one will be there. She would rather have no file than a wrong one.

##### 6.1 Part or all of the day’s usage is missing, and billing has gone

Also use this if somebody ran -f without -s. It must start by **05:54** to replace the forecast by 08:15. Later than that, the forecast is lost for today: tell Danielle, and still do the repair. If a later night has already run, leave 120 and 130 out of the loop in step 2.

**1.** **Hold billing and put the files back.** The hold stops tonight’s batch from charging the day twice.

PSQL

select etl.set_param('BILLING_HOLD','Y');

select etl.forget_files(:'d');

TERMINAL

sudo -u dwbatch /opt/kredw/bin/requeue_files.sh \$D

It must say **8 file(s)**. If not, stop and leave it for Ruben at 08:00.

**2.** **Reload, rebuild the forecast and send it.**

TERMINAL

for s in 030 060 100 120 130 090; do

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s \$s -f

tail -2 \$L \| grep -q "step \$s .\*SUCCESS" \|\| break

done

**Worked when** it ends with “step 090 SUCCESS”, and sign-off lines 3 to 9 and 12 to 15 are ok, apart from line 9 (it waits for step 5). Do not run 110, 140, 150 or 160 yet.

**3.** **At 08:00 ask Ruben** to run mart.mark_exported for this date with each number this query lists, then mart.rebuild_mtd for the month. You have no permission for either. Until he has, month to date is wrong: note to Steven before 08:30.

PSQL

select control_no, count(\*) from mart.billing_export_dtl

where usage_date=:'d' group by 1;

**4.** **Check that it was done.** to_bill must be the number of accounts that were missing, **not the whole day** (about 9,500). It is 0 if everyone had been billed. part_billed counts accounts already billed for fewer kWh than they used. If it is above 0, give the number to Tariq. Nothing corrects it automatically.

PSQL

select (select count(\*) from mart.agg_daily

where usage_date=:'d' and exported_control_no is null) as to_bill,

(select count(\*) from mart.agg_daily a join mart.billing_export_dtl x

using (account_no, usage_date)

where usage_date=:'d' and a.kwh\<\>x.kwh) as part_billed;

**5.** **Release the hold and finish.**

PSQL

select etl.set_param('BILLING_HOLD','N');

TERMINAL

for s in 140 150 160; do

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s \$s -f

tail -2 \$L \| grep -q "step \$s .\*SUCCESS" \|\| break

done

**Worked when** the whole sign-off is ok. While the hold is on, each new night pages “step 140 FAILED”. Expect that. After the release, RESUME those nights, oldest first.

##### 6.2 Daily totals are empty and the forecast is zeros

Step 100 can fail and still say SUCCESS. It happened on 25 March when the disk filled. Start by **07:01** to make the forecast.

**1.** **Is there disk space?** 100% on either line: section 8. You cannot clear it.

TERMINAL

df -h /var/lib/postgresql /data

**2.** **Is the day really unbilled?** Must be 0 rows. If not, use 6.1.

PSQL

select control_no, count(\*) from mart.billing_export_dtl

where usage_date=:'d' group by 1;

**3.** **Did 110 add nothing?** Run “First” on card 110. With the day empty it says ALREADY IN, and the log must say “step 110 SUCCESS rows=0”. If it shows any other row count, leave 110 out of the loop.

**4.** **Run the rest again.** This is the one time you rerun 100, 110 and 140 yourself.

TERMINAL

for s in 100 110 120 130 140 150 160; do

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s \$s -f

tail -2 \$L \| grep -q "step \$s .\*SUCCESS" \|\| break

done

**Worked when** it ends with “step 160 SUCCESS” and the whole sign-off is ok.

##### 6.3 The share holds another night’s forecast

Set D and d to **last night’s** batch date. This takes about a minute.

TERMINAL

sudo -u dwbatch /opt/kredw/bin/nightly.sh -d \$D -s 130 -f

**Worked when** sign-off line 15 is ok. Phone Danielle: the file may have been wrong since the older night was run.

#### 7 Morning sign-off

**Every morning, weekends too. Start at 05:30 and finish by 06:00**, when the supply desk opens. A bad load found at 05:30 can still be repaired in time (6.1 must start by 05:54). Do it even if you were not paged: every wrong forecast this year came from a batch that said COMPLETE.

Set d to yesterday’s date. Paste the whole block into psql. It changes nothing.

PSQL: COPY FROM “with” TO THE LAST SEMICOLON

with p as (select :'d'::date as d, date_trunc('month', :'d'::date)::date as m),

a as (select usage_date, count(\*) n, sum(kwh) kwh, count(\*) filter (where account_key=-1) unk

from mart.agg_daily, p

where usage_date between least(m,d-26) and greatest(d,(m+interval '1 month -1 day')::date) group by 1),

t as (select \* from a, p where usage_date=d),

f as (select count(\*) n, sum(kwh) kwh from dw.fact_interval_usage, p where usage_date=d),

r as (select count(\*) files, sum(row_count) n from etl.file_registry, p where batch_date=d),

x as (select account_no, count(\*) k from mart.billing_export_dtl, p where usage_date=d group by 1),

h as (select \* from (select control_no, batch_date, lag(control_no) over (order by control_no) prev

from mart.billing_export_hdr) z, p where batch_date=d),

mt as (select sum(a.kwh) kwh from a, p where date_trunc('month',a.usage_date)=m),

c(line, what, got, want) as (values

(1,'Batch status', coalesce((select status from etl.batch, p where batch_date=d),'NEVER RAN'), 'COMPLETE'),

(2,'Unfinished nights, last 14 days', coalesce((select string_agg(to_char(g,'DD Mon'),', ')

from p, generate_series(d-13,d-1,interval '1 day') g left join etl.batch b on b.batch_date=g::date

where b.status is distinct from 'COMPLETE'),'none'), 'none'),

(3,'Files registered', (select files::text from r), '8'),

(4,'Usage rows loaded', (select n::text from f), (select n::text from r)),

(5,'Accounts within 1% of the day before', (select n::text from t),

(select case when t.n between a.n\*0.99 and a.n\*1.01 then t.n::text else 'about '\|\|a.n end

from a, t where a.usage_date=t.d-1)),

(6,'Daily totals, kWh', (select kwh::text from t), (select kwh::text from f)),

(7,'Accounts not matched to the CRM', (select unk::text from t), '0'),

(8,'ComEd real-time price hours', (select count(\*)::text from dw.fact_lmp, p

where price_date=d and market='RT' and pnode='COMED'), '24'),

(9,'Exposure on the dashboard, kWh', (select sum(kwh)::text from mart.mv_exposure, p where usage_date=d),

(select kwh::text from f)),

(10,'Month to date, kWh', (select sum(mtd_kwh)::text from mart.account_mtd, p where month_start=m),

(select kwh::text from mt)),

(11,'Month to date on the dashboard', (select sum(mtd_kwh)::text from mart.mv_mtd_dashboard, p

where month_start=m), (select kwh::text from mt)),

(12,'Forecast hours above 0 for '\|\|(select d+2 from p), (select count(\*)::text from mart.load_forecast, p

where target_date=d+2 and mwh\>0), '24'),

(13,'Weather hours for that day', (select count(distinct hour_no)::text from dw.fact_weather, p

where obs_date=d+2), '24'),

(14,'Full days of usage behind the forecast', (select count(\*)::text from a, t where a.n\>=0.98\*t.n

and a.usage_date in (t.d,t.d-5,t.d-7,t.d-12,t.d-14,t.d-19,t.d-21,t.d-26)), '8'),

(15,'Last forecast sent was for batch', (select batch_date::text from etl.step_run where step_code='130'

and status='SUCCESS' and rows_affected is not null order by finished_at desc limit 1),

(select d::text from p)),

(16,'Accounts in a billing file', (select count(\*)::text from x), (select (n-unk)::text from t)),

(17,'Accounts billed twice for the day', (select count(\*)::text from x where k\>1), '0'),

(18,'Billing file built', (select case when count(\*)\>0 then 'yes' else 'NONE' end from h), 'yes'),

(19,'Billing files not sent, last 30 days', (select count(\*)::text from mart.billing_export_hdr

where sent_at is null and built_at\>now()-interval '30 days'), '0'),

(20,'Billing numbers skipped', (select coalesce(sum(control_no-prev-1),0)::text from h), '0'),

(21,'Account history that ends before it starts', (select count(\*)::text from dw.dim_account

where valid_to\<valid_from), '0'),

(22,'HOURS_EXPECTED, BILLING_HOLD', (select string_agg(value,', ' order by name desc) from etl.param

where name in ('HOURS_EXPECTED','BILLING_HOLD')), '24, N'))

select line, case when got=want then 'ok' else 'FAIL' end as result, what, got, want from c order by line;

**It passes only if all 22 lines say ok.** For any FAIL, start with the lowest line number. One fault often fails several lines.

| **Line**   | **If it fails**                                                                                                                                                                                                                   |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**      | NEVER RAN: section 5. INCOMPLETE: page one, from step 3. RUNNING: section 4.                                                                                                                                                      |
| **2**      | An older night is unfinished. Finish last night’s sign-off first, then section 5.2.                                                                                                                                               |
| **3, 4**   | Part of the day is missing: section 6.1.                                                                                                                                                                                          |
| **5**      | “want” is blank: the day before is missing, see line 2. Otherwise, if 3 and 4 are ok, ComEd sent fewer accounts. Tell Danielle the number before 08:15 and ask GridBridge whether the files were complete. Tell Ruben at 08:00.   |
| **6**      | “got” is blank: section 6.2. Any other difference: section 6.1.                                                                                                                                                                   |
| **7**      | These accounts are not billed. Tell Ruben and Tariq at 08:00.                                                                                                                                                                     |
| **8, 9**   | Card 070. If only 9 fails, cards 090 and 160 (the last command on each). During a 6.1 repair, 9 stays wrong until its step 5.                                                                                                     |
| **10, 11** | Card 110. If only 11 fails, the last command on card 160.                                                                                                                                                                         |
| **12**     | Card 120. If 6 failed too, section 6.2.                                                                                                                                                                                           |
| **13**     | Card 080. Once the weather is in, use the last command on card 080.                                                                                                                                                               |
| **14**     | One of the 8 days behind the forecast is missing or short. Phone Danielle, tell her, and let her decide. Then find the night in line 2.                                                                                           |
| **15**     | Section 6.3.                                                                                                                                                                                                                      |
| **16, 18** | “got” is 0 or NONE: card 140. Fewer accounts than the day has: section 6.1, from its step 3.                                                                                                                                      |
| **17**     | **Customers will be charged twice.** At 08:00 tell Tariq and Ruben the billing number and row count (card 140). Only Tariq can ask Ledgerline to void it, by **13:00 on the day it posts**. Files post on business days at 15:00. |
| **19**     | Card 150. If a higher number for the same batch date has already gone, do not resend. Ruben and Tariq at 08:00.                                                                                                                   |
| **20**     | Last query on card 140. Give Tariq the missing numbers at 08:00.                                                                                                                                                                  |
| **21**     | Tell Ruben at 08:00. Does not affect today’s deliveries.                                                                                                                                                                          |
| **22**     | First number not 24: section 9. Second not N: a 6.1 repair is unfinished. Find out whose before you change it.                                                                                                                    |

##### Then tell people

| **Who**                         | **When**                                                                       | **What**                                                                                                                                             |
|---------------------------------|--------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Post in \#data-warehouse**    | Every day by 06:00                                                             | “Batch 2026-05-05 signed off 05:42. 22 of 22 ok.” Or: “Not signed off. Line 9 failed. Dashboards: do not use exposure for 5 May. Next update 08:15.” |
| **Danielle Wong, 312-555-0128** | 06:00 to 08:15, only if the forecast is missing, wrong or in doubt             | “There is no correct forecast for \[batch date + 2\]. Do not use the file on the share. I expect a good one at \[time\]” or “none is coming today”.  |
| **Steven Wells, 312-555-0109**  | Before 08:30 on weekdays, only if month to date or exposure is off             | Which figure, for which day, and when it will be right. He quotes month to date in the Monday cash call.                                             |
| **Tariq Price, 312-555-0133**   | 08:00, only if a number is missing, a file went twice or a late day was billed | The billing number, usage date and row count.                                                                                                        |

#### 8 When to wake Ruben

**Two things must both be true: you cannot fix it, and it cannot wait until 08:00.** Only the forecast cannot wait. Billing can be a day late, and Steven can wait until mid-morning if he is told. Once the time below has passed, Ruben cannot save the forecast either. Let him sleep, phone Danielle from 06:00 and phone Ruben at 08:00.

| **Wake him: 312-555-0142**                                                                                                 | **Only before**                     |
|----------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| You cannot log in to kredw01, or pg_isready does not say “accepting connections”. You cannot tell how far the batch got.   | 07:29                               |
| The disk is full (100%, or “No space left on device”) and there is no good forecast yet.                                   | Short-cut time of the step, Table A |
| Step 030, 040, 050, 060, 080, 100 or 120 fails again after you did its card.                                               | Short-cut time of the step, Table A |
| “Usage gate” and the clocks did not change.                                                                                | 06:30                               |
| “no weather rows”, and the feed is still empty at 06:00.                                                                   | 07:27                               |
| “Still running?” has shown a query for step 030 to 100 or 120 for more than 30 minutes, and there is no good forecast yet. | Short-cut time of the step, Table A |

**Have ready:** batch date, step, rc, the last ERROR line in the log, what you have already done, and the time by which the step must start.

**Do not wake him for:**

- Steps 070, 090, 110, 140, 150, 160 or 170, whatever the error.

- Files late from GridBridge. Phone GridBridge.


… (the rest is in the original file)

## KRE\_DW\_Findings\_for\_Julia.docx

[Open the file](output/KRE_DW_Findings_for_Julia.docx) · Word document, 39 KB

**Warehouse batch: what should be fixed, most urgent first**

To: Julia Henderson. Based on the folder as of Tuesday 14 April 2026. No script or data has been changed.

**The first two cannot wait for the 4 May handover.** Item 1 runs out at the end of this Friday.

|        | **What I found**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | **What to do**                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1**  | **About 3,560 accounts have not been billed for 2 April.** The load broke and its retry picked up only part of the files: 146,784 usage rows against about 235,160 on the days either side, 5,918 accounts against about 9,480. DW-233 was closed as “no fault”, but the same break on a test copy gives the same result. April month to date and 2 April exposure are short too. Until it is reloaded, the forecasts for 16, 23 and 30 April will come out roughly 9% low, and 18 and 25 April roughly 10% high. The one for 16 April is built tonight. | **Today:** Ruben copies /data/archive/20260402 somewhere safe. Step 170 deletes it about 03:45 on Saturday 18 April. GridBridge can re-drop only until Friday 17 April. Then reload the day. He must run mark_exported before the next billing step, or 5,918 accounts are charged twice. Any account with meters in both the loaded and the lost files was part-billed and needs a separate check. Danielle should hear about 16 April today. |
| **2**  | **The weekly full backup probably has not run since the move on 14 March.** It is in dwbatch’s crontab, but only the postgres user and group may execute the script, and cron errors are thrown away. It could also explain the old WAL that filled the disk on 25 March (DW-226).                                                                                                                                                                                                                                                                       | **Today:** Ruben checks the date of the last good full backup. If dwbatch is in the postgres group it may be fine. The folder does not show that. Next run is Saturday 23:00.                                                                                                                                                                                                                                                                  |
| **3**  | **Rerunning step 100 bills a day twice.** It wipes the “already billed” marks. This is the cause DW-204 left open: 100 was rerun for 21 January at 08:48 on the 22nd, and that night’s file had 18,630 rows, which is 9,314 + 9,316.                                                                                                                                                                                                                                                                                                                     | Keep the marks when 100 reruns, or make it refuse once the day is billed.                                                                                                                                                                                                                                                                                                                                                                      |
| **4**  | **Four steps can fail and still say SUCCESS.** 030 (item 1, and the \$11,860 charge for 4 April), 070 (blank exposure, DW-223), 100 (24-zero forecast, DW-226) and 060, which accepts an empty day. Nobody is paged.                                                                                                                                                                                                                                                                                                                                     | Make each step check its row count against its source. 100 also needs to stop on an SQL error.                                                                                                                                                                                                                                                                                                                                                 |
| **5**  | **Nobody is told when a night does not start,** or when the server dies. 16 February was only found a day later (DW-211). At the 05:30 sign-off it is already too late for the forecast.                                                                                                                                                                                                                                                                                                                                                                 | An alarm from another machine if no batch has opened by 00:45.                                                                                                                                                                                                                                                                                                                                                                                 |
| **6**  | **Step 110 runs past its 20-minute limit, then commits anyway.** Two of 31 nights since the move. On 31 March the rerun counted the day twice (DW-229).                                                                                                                                                                                                                                                                                                                                                                                                  | Make 110 rebuild the month instead of adding to it. Find out why it hangs.                                                                                                                                                                                                                                                                                                                                                                     |
| **7**  | **Billing numbers get lost, and Ledgerline then holds every later file** until Tariq writes. Each failed 140 loses one (DW-209). A database crash can lose about 32 at once: 27 in my test.                                                                                                                                                                                                                                                                                                                                                              | Take the number only when the file is complete.                                                                                                                                                                                                                                                                                                                                                                                                |
| **8**  | **nightly.sh -f without -s empties the day** and sends the supply desk 24 zeros.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Make the script refuse it.                                                                                                                                                                                                                                                                                                                                                                                                                     |
| **9**  | **A missed forecast leaves yesterday’s file on the share,** under the same name.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Put the target date in the file name, or remove the old file at 00:30.                                                                                                                                                                                                                                                                                                                                                                         |
| **10** | **The billing file for 10 April was cut off and resent.** If Ledgerline took the first, partial copy, they rejected the full one. It posted on Monday 13 April.                                                                                                                                                                                                                                                                                                                                                                                          | Tariq confirms they acknowledged 9,499 rows.                                                                                                                                                                                                                                                                                                                                                                                                   |
| **11** | **The 2023 runbook is dangerous.** It says to delete the batch and start again, which would bill the day twice and double month to date.                                                                                                                                                                                                                                                                                                                                                                                                                 | Withdraw it on 4 May.                                                                                                                                                                                                                                                                                                                                                                                                                          |

**Decisions needed from you before 4 May**

- **Who covers for Ruben from 25 to 29 May?** It is Selam’s week, and no second line is named.

- **Until item 5 is fixed,** does on-call look at 04:30 every night, or do we accept losing the forecast (\$2,000 to \$3,000) when a night never starts?

- **May on-call run mark_exported and rebuild_mtd?** They have no permission now, so those repairs wait for Ruben at 08:00.
