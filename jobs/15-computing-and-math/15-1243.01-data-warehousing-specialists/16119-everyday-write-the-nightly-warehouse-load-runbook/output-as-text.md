# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RB-07\_Nightly\_Warehouse\_Load.docx

[Open the file](output/RB-07_Nightly_Warehouse_Load.docx) · Word document, 54 KB

| **System**            | Warehouse database CRF_DW on CRF-SQL02, nightly and rack price loads |
|-----------------------|----------------------------------------------------------------------|
| **Owner**             | Winona Rogers, data warehouse                                        |
| **Overnight on call** | Jack Dixon, from 7/1/2026. Second call: Winona Rogers, 225-555-0148  |
| **Approved by**       | Russell Walsh, IT Manager. Not yet signed                            |
| **Version**           | 1.0                                                                  |

#### If the phone just went off

**At 4:45 am, if step 10 has not finished, or you are not sure: call Yolanda, 225-555-0121.** Then carry on with the fix. Past the “start by” time? Start it anyway. A late board is better than none.

[TABLE]

\* Sunday, steps 1 to 3, after 2:05 am: change to a weeknight-size load ([*5.13*](#sunday-running-late-change-to-a-weeknight-size-load)). That can start as late as 3:40.

#### 1 What these jobs do

**DW_Nightly_Load** copies yesterday’s business into the warehouse: orders, invoices and customers from FuelTrac, bills of lading (BOLs) from TermLink, and customer tank readings from TankPoint. It then rebuilds the marts, the tables behind two Power BI reports. Dispatch plans the first trucks from the Dispatch Board. Pricing uses Daily Margin.

**DW_RackPrice_Load** loads the evening’s posted rack prices. Daily Margin uses them as the cost of fuel.

#### 2 When they run and when they have to be done

[TABLE]

In this runbook **Sunday** means the load that starts at 1:15 am on Sunday. It is the full reload: it reads 24 months of invoices, so steps 3 and 8 take much longer. It is also the only load that catches invoices deleted in FuelTrac.

**Dates to expect a text.** FuelTrac patching, second Tuesday, 1:00 to 3:00 am: July 14, August 11, September 8. Holidays, when no rack price is posted: the first is the July 4 weekend, Friday or Saturday evening.

#### 3 Before you start

Connect by VPN, then open SQL Server Management Studio and connect to CRF-SQL02 with your own Windows login. The jobs are under SQL Server Agent \> Jobs. To read an error, right-click the job, choose View History, open the run and click the step that failed.

**Starting a job at a step.** Right-click and choose Start Job at Step, or paste the command given for that step. Either way **the job runs that step and every step after it**.

**Commands.** Run the SQL in a new query window. Run the file commands in PowerShell on your own PC. If a command says to change a date or number, change it before you run it.

**Batch and file dates.** Each night is one batch, dated for the business day it loads, which is yesterday. The files carry the same date: the load early on Wednesday, July 1 is batch date 6/30 and reads BOL_20260630.csv. Rack files carry the date of the evening they take effect.

**See where tonight’s batch has got to:**

USE CRF_DW;

SELECT \* FROM etl.vLastNight;

SELECT ProcName, RowsLoaded, LoggedAt -- one line per finished step

FROM etl.StepLog

WHERE BatchID = (SELECT MAX(BatchID) FROM etl.Batch)

ORDER BY LoggedAt;

Steps 1, 2 and 11 do not write a line there. The procedure names are in the table in section 4.

**Four rules for every restart**

1.  **Start at the step that failed.** Not earlier, and never later to get past it.

2.  **Step 9 must not run twice in one batch.** If you start at step 9 or earlier and it may already have run, clear its rows first. If in doubt, run this anyway; it does no harm when step 9 is still to come.

> USE CRF_DW;
>
> DELETE dw.FactTankSnapshot WHERE BatchID = (SELECT MAX(BatchID) FROM etl.Batch);

3.  **Steps 2, 4 and 5 need their files in the “in” folders.** Once a file has loaded, the job moves it to “archive”. To run those steps again, move it back ([*5.4*](#stage-bol-file)).

4.  **Everything works on the newest batch only.** Once the next night has started, leave an older night for Winona. The exception is a batch that is still open ([*5.1*](#open-batch)).

**Your access.** You can start and stop the jobs, run the load procedures, delete rows in stg and dw, kill a session, use the \\CRF-FS01\edi folders and refresh the two datasets. You cannot change a job or a procedure, or restart the server.

#### 4 Step by step

##### 4.1 Nightly load, DW_Nightly_Load

“Usually” is the middle time in May 2026. Sunday is given where it differs much.

[TABLE]

##### 4.2 Latest time to start again

Start at the step by this time and the marts should be ready for 5:15. The times are from May 2026. For each step still to go, up to and including step 10, we took the slowest good run in May and added them up, then counted back from 5:15 and rounded down to the minute. Slowest runs are in minutes and seconds. Failed tries do not count, and waits between retries are not allowed for.

[TABLE]

\* After 2:05 on a Sunday, change to a weeknight-size load and start it by 3:40 ([*5.13*](#sunday-running-late-change-to-a-weeknight-size-load)). From step 4 on there is nothing to gain by changing. Just start at the step that failed.

Step 2 does not give up until 2:15. So **a Sunday that fails at step 2 always means a weeknight-size load.**

##### 4.3 Rack price load, DW_RackPrice_Load

[TABLE]

#### 5 When it fails

Sections 5.1 to 5.11 have the same number as the step in the nightly load. “Step” always means a job step; “item” means a line in the list. If the error is not one described here, start at the failed step once. If it fails the same way again, call Winona at any hour.

##### 5.1 Open batch

**“Batch … is still open” (Error 50010).** An earlier night stopped and nobody finished it. Finish the older night first, then load tonight’s.

1.  Find the open batch and the last step it finished.

> USE CRF_DW;
>
> SELECT TOP (1) b.BatchID, b.BatchDate, b.FullReload, l.ProcName AS LastStepDone
>
> FROM etl.Batch b
>
> LEFT JOIN etl.StepLog l ON l.BatchID = b.BatchID
>
> WHERE b.Status = 'RUNNING'
>
> ORDER BY l.LoggedAt DESC;

2.  Find LastStepDone in the table in 4.1 and start the job at the **next** step. If it is empty, start at step 2. If the next step is 9 or earlier, clear the tank rows first (section 3, rule 2). If it fails again, use the section for that step.

3.  Wait until etl.vLastNight shows that batch as COMPLETE. Then start tonight’s:

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Open batch';

**Will both fit?** The older night has to be complete by 3:40. Take 1 hour 35 minutes off the times in 4.2, using the Sunday column if FullReload is 1. If it will not fit, call Yolanda by 4:45 and still load the older night first. If tonight is a Sunday and it is past 2:05, start tonight’s with [*5.13*](#sunday-running-late-change-to-a-weeknight-size-load) from item 4.

If the older night is a full reload that stopped at step 3 or before, do not run it full. Use [*5.13*](#sunday-running-late-change-to-a-weeknight-size-load) with its date.

**“Batch date … is already complete” (Error 50011).** That night has been loaded. Check it with etl.vLastNight. Do not start again from the top.

##### 5.2 Wait for inbound files

**“File not found: …BOL_yyyymmdd.csv” (Error 50020).** The text comes at 2:15, after seven tries.

1.  **Sunday only:** it is already too late for a full reload. Do items 2 to 4 of [*5.13*](#sunday-running-late-change-to-a-weeknight-size-load) first, then come back here.

2.  Look in \\CRF-FS01\edi\bol\in. If the file is there now, go to item 4. If you are starting over, look in \edi\bol\archive too and move it back ([*5.4*](#stage-bol-file)).

3.  Call TermLink, 800-555-0164, customer no. 20719, open all night. Ask them to send the file again. It usually takes half an hour and lands in the folder by itself.

4.  When the file is there, start at step 2:

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Wait for inbound files';

5.  **Still no file at 3:30?** Put the header-only file in under the missing name, then start at step 2 as above. Dispatch gets its board. Daily Margin has no lifts for that day.

> \$d = (Get-Date).AddDays(-1).ToString('yyyyMMdd') \# yesterday, e.g. 20260630
>
> \$bol = "\\CRF-FS01\edi\bol"
>
> Copy-Item "\$bol\template\BOL_HEADER_ONLY.csv" "\$bol\in\BOL\_\$d.csv"

6.  Email Edward and Rosa by 8:00 that the day’s lifts are missing (section 7).

**When the real file comes,** and the job has finished, load it by hand. Allow 45 minutes with the refresh.

1.  Check that the newest batch is the night the file is for. If the next night’s load has already started, leave it for Winona.

> SELECT BatchID, BatchDate, Status FROM CRF_DW.etl.vLastNight;

2.  Run the BOL stage, the lifts and the marts.

> USE CRF_DW;
>
> EXEC stg.usp_StageBol;
>
> EXEC dw.usp_LoadFactLift;
>
> EXEC mart.usp_RefreshMarts;

3.  Refresh Daily Margin in Power BI and email Edward and Rosa that it is now complete.

##### 5.3 Stage FuelTrac

**Never start at step 4 or later to get past a failed step 3.** The staged invoices are missing at that point. On a Sunday, step 8 would mark two years of deliveries as deleted, and running it again does not bring them back. On other nights, invoice changes would be missed until the next full reload.

**“Login timeout expired” (Error 7399).** CRF-APP01 is not answering. On the second Tuesday of the month Russell patches it from 1:00 to 3:00 am, so the text comes at about 1:26 and there is nothing to fix.

**“Communication link failure”.** The network dropped. Russell replaced the switch that caused this on 3/30.

1.  Second Tuesday: wait until 3:00. You have until 3:40.

2.  Check that FuelTrac is answering. “Commands completed successfully” means it is.

> EXEC sp_testlinkedserver N'FUELTRAC';

3.  If it is, start at step 3. **Sunday after 2:05:** use [*5.13*](#sunday-running-late-change-to-a-weeknight-size-load) instead.

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Stage FuelTrac';

4.  If it is not answering (on patch night, by 3:15), or step 3 fails again, call Russell.

##### 5.4 Stage BOL file

**“Conversion failed when converting the varchar value …” (Error 245).** One line has something that is not a number, such as 8,512 for gross gallons. The file is still in the “in” folder.

1.  Find the line.

> USE CRF_DW;
>
> SELECT BolNo, ProdCode, LiftedAt, GrossGal, NetGal, TempF, ApiGravity
>
> FROM stg.BolRaw
>
> WHERE (LiftedAt IS NOT NULL AND TRY_CAST(LiftedAt AS datetime2(0)) IS NULL)
>
> OR (GrossGal IS NOT NULL AND TRY_CAST(GrossGal AS int) IS NULL)
>
> OR (NetGal IS NOT NULL AND TRY_CAST(NetGal AS int) IS NULL)
>
> OR (TempF IS NOT NULL AND TRY_CAST(TempF AS decimal(5,1)) IS NULL)
>
> OR (ApiGravity IS NOT NULL AND TRY_CAST(ApiGravity AS decimal(5,1)) IS NULL);

2.  Keep a copy of the original, then open the file in Notepad. Not Excel, which can change the dates and numbers when it saves.

> \$d = (Get-Date).AddDays(-1).ToString('yyyyMMdd') \# yesterday, e.g. 20260630
>
> \$bol = "\\CRF-FS01\edi\bol"
>
> Copy-Item "\$bol\in\BOL\_\$d.csv" "\$bol\archive\BOL\_\${d}\_orig.csv"
>
> notepad "\$bol\in\BOL\_\$d.csv"

3.  If it is plain what the value should be, correct it: "8,512" becomes 8512. If it is not plain, take the whole line out. Save.

4.  Start at step 4:

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Stage BOL file';

5.  Either way, email Jonathan Perkins the BOL number the same morning. He gets TermLink to send a correction.

**Moving files back from archive.** Needed only if step 2, 4 or 5 has to run again after the file has loaded. “Cannot find path” means that file is not in archive; look in the “in” folder.

\$d = (Get-Date).AddDays(-1).ToString('yyyyMMdd') \# yesterday, or \$d = '20260630'

Move-Item "\\CRF-FS01\edi\bol\archive\BOL\_\$d.csv" "\\CRF-FS01\edi\bol\in\\

Move-Item "\\CRF-FS01\edi\tank\archive\TANK\_\$d.csv" "\\CRF-FS01\edi\tank\in\\

##### 5.5 Stage tank readings

**You get no text for this one.** The job shows Succeeded, but TankRows in etl.vLastNight is 0 and the board shows the day before’s readings. Nearly always TankPoint did not send the file.

1.  Look in \\CRF-FS01\edi\tank\in for TANK_yyyymmdd.csv, dated yesterday. If it has come and it is before 4:46, go to item 4.

2.  If not, text Yolanda now: the board will be up, but the tank readings are a day old.

3.  TankPoint opens at 6:00 am. Call 800-555-0182, account CRF-LA, and ask for the file.

4.  When it is there and the job has finished, check that the newest batch is the night the file is for. If not, leave it for Winona.

> SELECT BatchID, BatchDate, Status FROM CRF_DW.etl.vLastNight;

5.  Run these by hand. It takes about half an hour.

> USE CRF_DW;
>
> EXEC stg.usp_StageTank;
>
> DELETE dw.FactTankSnapshot WHERE BatchID = (SELECT MAX(BatchID) FROM etl.Batch);
>
> EXEC dw.usp_LoadFactTankSnapshot;
>
> EXEC mart.usp_RefreshMarts;

6.  Check that TankRows is 400 to 412. If it is past 5:15, refresh Dispatch Board in Power BI. If you texted Yolanda, text her again that the readings are now right.

If the file is there but step 5 still failed, the file itself is bad. Do not guess at a reading. Text Yolanda, and call Winona after 7:00.

If etl.StepLog does have a line for stg.usp_StageTank with rows, the file loaded and it was step 9 that failed. Use [*5.9*](#load-facttanksnapshot).

##### 5.6 Load dimensions

**“Cannot insert duplicate key row … UX_DimCustomer_Current” (Error 2601).** A customer is in FuelTrac twice, usually once active and once not. The step has undone itself.

1.  Find the customer.

> USE CRF_DW;
>
> SELECT CustNo, CustName, ClassCode, RouteCode, Active
>
> FROM stg.Customer
>
> WHERE CustNo IN (SELECT CustNo FROM stg.Customer
>
> GROUP BY CustNo HAVING COUNT(\*) \> 1)
>
> ORDER BY CustNo;

2.  Delete the inactive one. Change the customer number, and set Active to exactly what the inactive row shows. It should say 1 row affected.

> DELETE stg.Customer WHERE CustNo = '00000' AND Active = '0'; -- change both

3.  Start at step 6. Do not go back to step 3, or the duplicate comes in again.

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Load dimensions';

4.  Call or email Ravi after 7:00 am to fix it in FuelTrac. Until he does, this step fails every night.

If both rows are active, or both inactive, call Winona before you delete anything.

##### 5.7 Load FactLift

This step has not failed since the incident log began in August 2025. If it does, it undoes itself. Start at step 7 once:

EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',

@step_name = N'Load FactLift';

If it fails again, call Winona.

##### 5.8 Load FactDelivery

**“The transaction log for database CRF_DW is full” (Error 9002).** Most likely on a Sunday. Log drive L: is full because log backups have been failing.

1.  Call Russell at any hour. He runs the log backup and clears space. Do not delete anything on L: yourself.

2.  When he says it is clear, check that Log Space Used for CRF_DW has come down.

> DBCC SQLPERF (LOGSPACE);

3.  Start at step 8. Do not go back to step 3.

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Load FactDelivery';

##### 5.9 Load FactTankSnapshot

**Tanks loaded twice.** The board shows every tank twice and TankRows is about 824. It happens when the job is started at step 9 or earlier after step 9 has already run. **No tanks, but step 5 loaded rows:** step 9 failed, and it sends no text. The fix for both is the same:

USE CRF_DW;

DELETE dw.FactTankSnapshot WHERE BatchID = (SELECT MAX(BatchID) FROM etl.Batch);

EXEC dw.usp_LoadFactTankSnapshot;

EXEC mart.usp_RefreshMarts;

SELECT \* FROM etl.vLastNight; -- TankRows should be 400 to 412

Wait until the job has finished before you run this. If it ends after 5:15, refresh Dispatch Board in Power BI.

##### 5.10 Refresh marts

**It failed, for example “deadlocked … chosen as the deadlock victim” (Error 1205).** Someone was querying the marts. The job tries again by itself, so you get a text only if both tries failed. Start at step 10, no earlier:

EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',

@step_name = N'Refresh marts';

**It is stuck.** This step takes about 21 minutes. If it has been going for more than 40, someone has a query open on the mart tables, usually a workbook left open overnight. **You get no text.** The 4:15 check finds it.

1.  See who is in the way.

> SELECT r.session_id AS Waiting, r.blocking_session_id AS BlockedBy,
>
> r.wait_time / 60000 AS Minutes, s.login_name, s.host_name, s.program_name
>
> FROM sys.dm_exec_requests r
>
> JOIN sys.dm_exec_sessions s ON s.session_id = r.blocking_session_id
>
> WHERE r.blocking_session_id \> 0;

2.  Kill the session under BlockedBy. If there is more than one, kill the one that is not also under Waiting. If its login is CRF\svc_dwetl, do not kill it; that is our own job. Call Winona.

> KILL 0; -- change 0 to the BlockedBy number

3.  Do not stop or start the job. The step goes on by itself and can take another 25 minutes. Killed by 4:50, it should still make 5:15.

4.  Tell Winona in the morning whose session it was.

If nothing is in the way, or it is a different step that is stuck, call Winona.

**It finished after 5:15.** Power BI has already refreshed with old figures. Open the workspace CRF Operations, point at Dispatch Board and choose Refresh now, then the same for Daily Margin. About 6 minutes each.

##### 5.11 Close batch

The marts are already built, so the reports are right. But the batch has to be closed before 1:15 am or the next night cannot open.

EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',

@step_name = N'Close batch';

**“Marts have not been refreshed for this batch” (Error 50013):** start at step 10. **“There is no open batch to close” (Error 50012):** it is already closed; nothing to do. Never close it as ABANDONED to get past this step. That deletes the night’s lifts and tank readings.

##### 5.12 Start over from the top

You will seldom need this; starting at the failed step is quicker. Use it when the wrong file was loaded, or when you cannot tell what has run. It works only while the batch is still open. Once a night is COMPLETE, use the by-hand fixes in 5.2, 5.5 and 5.9. Start by 3:40, or 2:05 on a Sunday. After 2:05 on a Sunday use [*5.13*](#sunday-running-late-change-to-a-weeknight-size-load).

1.  Make sure the job is not running. If it is, stop it and wait until it shows as stopped:

> EXEC msdb.dbo.sp_stop_job @job_name = N'DW_Nightly_Load';

2.  Abandon the batch. This deletes its lifts and tank readings, so the new run starts clean.

> USE CRF_DW;
>
> EXEC etl.usp_CloseBatch @Status = 'ABANDONED';

3.  **If step 4 or 5 had finished, move the BOL and tank files back from archive** ([*5.4*](#stage-bol-file)). If the wrong file was loaded, put the right one there instead. If you forget this, step 2 fails because the BOL file is not there, or the board comes up without tank readings.

4.  Start at step 1. It opens a new batch for yesterday. For an older night, use items 4 and 5 of [*5.14*](#catch-up-a-missed-night) instead.

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Open batch';

Always load an abandoned night again. Left as it is, that day has no lifts or tank readings. DeliveryRows will look low on the second run. That is normal, because the deliveries went in the first time.

##### 5.13 Sunday running late: change to a weeknight-size load

Use this when a Sunday has to start at step 1, 2 or 3 after 2:05 am. It takes about 1 hour 35 minutes instead of 3 hours 10. The next Sunday catches what this one leaves out. Start by 3:40.

1.  If the job is still running, stop it and wait until it shows as stopped (command in [*5.12*](#start-over-from-the-top)).

2.  Abandon the batch. If it says “There is no open batch to close” (50012), go on.

> USE CRF_DW;
>
> EXEC etl.usp_CloseBatch @Status = 'ABANDONED';

3.  The files should still be in the “in” folders, because step 4 has not run. If it has, move them back ([*5.4*](#stage-bol-file)).

4.  Open a new batch that is not a full reload.

> USE CRF_DW;
>
> EXEC etl.usp_OpenBatch @FullReload = 0;
>
> -- for an older night, give its date as well:
>
> -- EXEC etl.usp_OpenBatch @BatchDate = '20260704', @FullReload = 0;

5.  Start at **step 2**. Not step 1, which would try to open another batch, and not step 3 or later.

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Wait for inbound files';

6.  Tell Winona in the morning. Two Sundays in a row without a full reload need her attention.

##### 5.14 Catch up a missed night

The job loads only yesterday, so a missed night stays missing until you load it by its date. Each takes about 1 hour 25 minutes; allow 1 hour 35.

**Only tonight’s load is missing, and it is still early morning:** start at step 1 (command in [*5.1*](#open-batch); on a Sunday after 2:05, use [*5.13*](#sunday-running-late-change-to-a-weeknight-size-load) from item 4). If it is past 3:40, start it anyway and call Yolanda.

**More than one night, or it is now later in the day:**

1.  If the server was down, wait for Russell to say it is back. Then see which dates are missing. A missed night has no line, or no COMPLETE line. If one shows RUNNING, finish it first ([*5.1*](#open-batch)).

> USE CRF_DW;
>
> SELECT TOP (10) BatchID, BatchDate, FullReload, Status, StartedAt, EndedAt
>
> FROM etl.Batch
>
> ORDER BY BatchID DESC;

2.  If a **later** night has already loaded, stop. Leave the missed one for Winona, because loading out of order can count corrected BOLs twice.

3.  Check that the BOL and tank files for each missed date are in the “in” folders. They wait there. If that night had started and was abandoned, look in archive ([*5.4*](#stage-bol-file)). If one is missing, ask TermLink or TankPoint to send it.

4.  Open the **oldest** missed night by its date. Give @FullReload = 0, or on a Sunday it runs as a full reload.

> USE CRF_DW;
>
> EXEC etl.usp_OpenBatch @BatchDate = '20260124', @FullReload = 0; -- change date

5.  Start at **step 2**. Step 1 would open yesterday instead.

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_Nightly_Load',
>
> @step_name = N'Wait for inbound files';

6.  When etl.vLastNight shows that date as COMPLETE, do items 4 and 5 again for the next date.

7.  After the last one, refresh Dispatch Board and Daily Margin in Power BI, then tell Yolanda and email Edward and Rosa.

Be done before 11:00 pm, when the FuelTrac backup starts (RB-03). If a catch-up is still running at 1:15 am, the scheduled load does not start, and you get no text.

##### 5.15 Rack price load: Stage rack file

**“File not found: …RACK_yyyymmdd.csv” (Error 50020).** The text comes at 6:50 pm.

1.  **Is it a holiday?** Nothing is posted, so there is nothing to do or report. Margin uses the last posted price.

2.  If not, call Rosa before 9:00 pm, 225-555-0133. She saves the file from the supplier portal to \\CRF-FS01\edi\rack\in. If it is past 9:00 pm, leave it until morning.

3.  When it is there, **before midnight**, start at step 1:

> EXEC msdb.dbo.sp_start_job @job_name = N'DW_RackPrice_Load',
>
> @step_name = N'Stage rack file';

4.  **After midnight,** run it by hand with the date of the evening it took effect.

> USE CRF_DW;
>
> EXEC stg.usp_StageRack @EffectiveDate = '20260701'; -- change the date
>
> EXEC dw.usp_LoadFactRackPrice;

5.  If the night’s marts step had already started by then, wait for the job to finish, run the marts again, and refresh Daily Margin in Power BI.

> USE CRF_DW;
>
> EXEC mart.usp_RefreshMarts;

6.  If the price is still missing in the morning, Monday to Friday, email Edward and Rosa by 8:00.

If Rosa saved the wrong prices, ask her to save the right file under the same name and run it again from step 1. It replaces that date.

##### 5.16 Rack price load: Load FactRackPrice

This step has no failures in the incident log. It undoes itself if it fails. Start at step 2. If it fails again, call Winona in the morning; tonight’s board does not need it.

EXEC msdb.dbo.sp_start_job @job_name = N'DW_RackPrice_Load',

@step_name = N'Load FactRackPrice';

#### 6 How to tell it worked

Only a failed job sends a text. A job that is stuck, never ran, or finished without the tanks sends nothing. So set an alarm for **4:15 am every night** and run this:

USE CRF_DW;

SELECT \* FROM etl.vLastNight;

[TABLE]

**Sunday: one more look, at 3:20 am.** A late BOL file or a retry can push a full reload past 5:15 without any text. If step 3 is still running and it **started after 2:05**, it will not be done in time. Change to a weeknight-size load now ([*5.13*](#sunday-running-late-change-to-a-weeknight-size-load)).

**After 5:21 am,** open the Power BI workspace CRF Operations. Dispatch Board and Daily Margin should both show a refresh at 5:15 or later today. If not, use Refresh now. If that fails, call Winona, and call Yolanda if it is Dispatch Board. Open the Dispatch Board itself: tank readings should have yesterday’s date and each tank should be there once.

#### 7 Who to tell and who to call

##### 7.1 Who to tell

[TABLE]

Yolanda does not need to hear about anything else at that hour.

##### 7.2 Who to call for help

| **Who**           | **For**                                                                | **Phone**    | **When**           |
|-------------------|------------------------------------------------------------------------|--------------|--------------------|
| Winona Rogers     | Anything in the warehouse not covered here, or a step that fails twice | 225-555-0148 | Any hour           |
| Russell Walsh     | Servers, network, disk space, VPN                                      | 225-555-0112 | Any hour           |
| TermLink support  | BOL file. Customer no. 20719                                           | 800-555-0164 | 24 hours           |
| TankPoint support | Tank file. Account CRF-LA                                              | 800-555-0182 | 6:00 am to 8:00 pm |
| Rosa Pruitt       | Rack price file                                                        | 225-555-0133 | Until 9:00 pm      |
| Ravi Knight       | Bad or duplicate records in FuelTrac                                   | 225-555-0137 | After 7:00 am      |
| Jonathan Perkins  | BOL corrections                                                        | 225-555-0129 | After 7:00 am      |
| Edward Kim        | Daily Margin                                                           | 225-555-0126 | Email first        |

#### 8 Revision history

| **Version** | **Date**  | **By**    | **Change**  |
|-------------|-----------|-----------|-------------|
| 1.0         | 6/22/2026 | W. Rogers | First issue |
