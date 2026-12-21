/* ==============================================================================================
   31_rb_FRDSQL11_export_since_release.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only when going back AFTER release (21 June 03:09 to 24 June 03:09). Run before script 32. Skip it for a rollback inside the outage
   Run by      T. Brooks
   Allow       5 minutes, then the bcp commands
   Purpose     Lists the rows added since release, table by table, and writes one bcp command
               for each. These files are what the owners use to enter the work again on
               FRDSQL01. Rows that were only updated are not listed. SQL Server 2016 cannot
               restore any backup taken on FRDSQL11.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

EXEC master.sys.xp_create_subdir N'$(Share)\export';
CREATE TABLE #x (DatabaseName sysname, TableName nvarchar(300), NewRows bigint, BcpCommand nvarchar(1000));
DECLARE @d sysname, @s sysname, @t sysname, @i sysname, @v bigint, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT DatabaseName, SchemaName, TableName, IdentityColumn, LastValue FROM DBAdmin.cr0117.Watermark;
OPEN c; FETCH NEXT FROM c INTO @d, @s, @t, @i, @v;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'INSERT #x SELECT @d, @s + N''.'' + @t, COUNT_BIG(*), N''bcp "SELECT * FROM ' + QUOTENAME(@d) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t) + N' WHERE ' + QUOTENAME(@i) + N' > ' + CAST(@v AS nvarchar(20))
             + N'" queryout "$(Share)\export\' + @d + N'_' + @s + N'_' + @t + N'.csv" -S $(NewServer) -T -w -t "|"'' FROM ' + QUOTENAME(@d) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t) + N' WHERE ' + QUOTENAME(@i) + N' > @v HAVING COUNT_BIG(*) > 0;';
    EXEC sys.sp_executesql @sql, N'@d sysname, @s sysname, @t sysname, @v bigint', @d, @s, @t, @v;
    FETCH NEXT FROM c INTO @d, @s, @t, @i, @v;
END;
CLOSE c; DEALLOCATE c;
SELECT DatabaseName, TableName, NewRows FROM #x ORDER BY DatabaseName, NewRows DESC;      -- give this list to the owners
SELECT BcpCommand FROM #x ORDER BY DatabaseName, TableName;                               -- copy into a command window and run
GO
