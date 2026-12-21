/* ==============================================================================================
   36_rb_FRDSQL12_bring_up.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if FRDSQL11 is lost after release. N. Pruitt decides. This is not a return to SQL Server 2016
   Run by      T. Brooks. Checked by C. Guzman
   Allow       10 minutes, an estimate. Time it in rehearsal 3
   Purpose     Applies the last log backups that reached frdbk01 and brings the Amarillo
               copies into service. At most 15 minutes of entries are lost. Afterward run
               scripts 20, 21 and 22 here with NewServer set to FRDSQL12, then move the alias
               to frdsql12. FrioDW has to be restored from its last backup.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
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

BEGIN TRY
    EXEC #RunJob N'LSCopy_$(NewServer)_MilkTrack';      EXEC #RunJob N'LSRestore_$(NewServer)_MilkTrack';
    EXEC #RunJob N'LSCopy_$(NewServer)_ProducerPay';    EXEC #RunJob N'LSRestore_$(NewServer)_ProducerPay';
    EXEC #RunJob N'LSCopy_$(NewServer)_LotTrace';       EXEC #RunJob N'LSRestore_$(NewServer)_LotTrace';
END TRY
BEGIN CATCH PRINT 'Not every file could be fetched: ' + ERROR_MESSAGE() + ' The databases come up from what is here.'; END CATCH;
GO
RESTORE DATABASE MilkTrack   WITH RECOVERY;
RESTORE DATABASE ProducerPay WITH RECOVERY;
RESTORE DATABASE LotTrace    WITH RECOVERY;
GO
SELECT destination_database_name, MAX(b.backup_finish_date) AS data_up_to FROM msdb.dbo.restorehistory r JOIN msdb.dbo.backupset b ON b.backup_set_id = r.backup_set_id WHERE r.restore_type = 'L' GROUP BY destination_database_name;
PRINT 'Make sure that FRDSQL11 is off the network before the alias moves.';
GO
