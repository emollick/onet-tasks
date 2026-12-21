/* ==============================================================================================
   18_cut_FRDSQL12_restore_tail.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, from 00:25, beside script 17. Not on the critical path
   Run by      C. Guzman
   Allow       about 15 minutes
   Purpose     Applies the same tails at Amarillo and leaves the databases restoring. They
               can then go on from the log backups of FRDSQL11, so no full backup has to
               cross the link (697 GB would need about 13 hours).
   Stop if     a tail cannot be applied. Without a copy at Amarillo DBS-07 6.1 is broken four
               hours after release.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(DrServer)' = N'$' + N'(DrServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

EXEC #RunJob N'LSCopy_$(OldServer)_MilkTrack';      EXEC #RunJob N'LSRestore_$(OldServer)_MilkTrack';
EXEC #RunJob N'LSCopy_$(OldServer)_ProducerPay';    EXEC #RunJob N'LSRestore_$(OldServer)_ProducerPay';
EXEC #RunJob N'LSCopy_$(OldServer)_LotTrace';       EXEC #RunJob N'LSRestore_$(OldServer)_LotTrace';
GO
DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1 AND name LIKE N'LS%[_]$(OldServer)%';
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
/* Message 4305 here means a log backup is missing before the tail: run the LSCopy and LSRestore jobs of that database again */
RESTORE LOG MilkTrack   FROM DISK = N'$(Share)\MilkTrack_tail.trn'   WITH NORECOVERY, CHECKSUM;
RESTORE LOG ProducerPay FROM DISK = N'$(Share)\ProducerPay_tail.trn' WITH NORECOVERY, CHECKSUM;
RESTORE LOG LotTrace    FROM DISK = N'$(Share)\LotTrace_tail.trn'    WITH NORECOVERY, CHECKSUM;
GO

SELECT name, state_desc FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace');      -- RESTORING. Do NOT recover them
GO
