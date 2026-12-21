/* =====================================================================================
   RimClaims access change: from the November 6 state to the access specification
   Goes with: RimClaims_access_specification.xlsx
   Run on:    restored copy (RBA-SQL02)  Thursday November 19, 2026
              production    (RBA-SQL01)  Sunday   November 22, 2026, 6:00 to 10:00 a.m.

   RAYMOND: READ THIS PART BEFORE YOU RUN IT

   How to run it
     - In SSMS, signed in as RIMROCK\adm-e1012. Open the file and run the whole thing once.
       Do not run it in pieces. Do not turn on SQLCMD mode.
     - Sections 3 to 9 are one transaction. If anything in them fails, all of it is undone,
       the rest is skipped, and the database is as it was. The first red message is the one
       that matters; ignore any that follow "STOPPED". It means nobody's access was changed.
     - Section 1 stops the run if the database is not in the state you exported on November 6
       (somebody added a login, role member or permission since), or, on production, if there
       is no full backup from the last 6 hours.
     - On the copy, section 12 prints three small grids first (a test run, funding, G/L). Skip those.
     - At the end you get two grids. Grid 1 is the checklist: read every row that says LOOK
       or FAIL. Grid 2 is the access in effect. Save both as files and send them to Ama;
       she needs them for the December 1 letter to the Trust (Exhibit C-1.2) and the auditors.

   Before Sunday
     1. No new logins, group changes or grants from Thursday's refresh until Sunday's run.
        That includes Martha. e1037 is handled in section 13, not before.
     2. Take a full backup of RimClaims Sunday before you start. This script drops one table
        (dbo.Member_bak_20260311) and one procedure (rpt.usp_RunQuery) for good.
     3. Ask everyone to close ClaimWright and Excel Friday night. Stop the EDI loader, bank
        transmission service and website before the run and start them again after it. Connections
        left open from before the change can keep old access until they reconnect.
     4. Run it between jobs. Nothing is scheduled between 6 and 10 a.m. in your notes; please
        confirm. The first nightly run under the new access is Monday 1:00 a.m. Look at
        adm.JobLog first thing Monday.

   What to try by hand on the copy Thursday (the script tests the database, not the programs)
     a. Sign in to ClaimWright as one person of each kind and compare the menu with the
        "Screens or reports" column on the Access by person sheet. Examiners also see CLM-120.
     b. PRV-110: change the address of a provider who is paid by ACH, and save. It must work.
        Then type a bank account on the Payment tab and save. It must be refused: bank details
        now change only through PRV-140 and PRV-145. If (b) is refused for the address alone,
        call the DBA before Sunday; provider relations would be stuck.
     c. Open every workbook on the Reports sheet with the person's own account, and every
        scheduled report. Minh's and Ama's workbooks that read tables have to be pointed at the
        new views: rpt.vBase... for Minh, rpt.vPrivacyChangeLog for Ama.
     d. Send one 834 and one 837 through the EDI loader. It loses db_owner and bulkadmin here.
        SqlBulkCopy needs neither, unless the loader uses the KeepIdentity option. If the copy
        step fails with "permission denied" or "cannot find the object", tell the DBA.
     e. Point the bank transmission service at a test folder, not at the bank, and send one file.
     f. Website: one member lookup, one claim status, one ID card request.
     g. Run the nightly jobs, and compare their run time and the check run build time with
        normal. The row rules in section 7 add a lookup to claim and member reads.

   Report server folders (this script cannot set them; they are not in the exports)
     Every report runs as svc_ssrs, so the folder is the only thing that decides who sees it.
       vClaimLag               Claims Manager, Director of Operations, President
       vPaidByGroup            Director of Operations, Controller, President
       vCheckRegister          Controller, e1023, e1011
       vBankRecStatus          Controller, Director of Operations
       vExaminerProductivity   Claims Manager, Director of Operations
       vHighCostClaimants      Claims Manager, e1020
     Only the admin accounts should be able to publish to, or write queries on, the shared
     data source. If AllStaff or ReportUsers is on a folder, take it off.

   If something goes wrong after it finishes
     - One person cannot do one thing: look up the role on the Roles sheet. Do not add anyone to
       db_datareader or db_owner to get by. Call the DBA.
     - A row rule gets in the way of the check run:
           ALTER SECURITY POLICY [rbasec].[RowRules] WITH (STATE = OFF);
       That opens our own staff plan to the examiners until it is turned back on, so tell
       Ama the same hour. ON puts it back.
     - Full back-out, only before anyone works in it Monday: restore Sunday's backup, then
       re-create the eight Windows group logins listed in section 10 with
           CREATE LOGIN [RIMROCK\groupname] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];
       The restored database brings the old group access back by itself. Leave the server
       roles as section 10 sets them.

   Build 11.5 in March
     Shipped procedures get rebuilt, which drops their signatures and can drop grants, and the
     row rules block changes to the tables they watch. Before the build:
           DROP SECURITY POLICY [rbasec].[RowRules]; DROP SECURITY POLICY [rbasec].[BankRules];
     After it, ask the DBA for a script that puts back sections 5, 6 and 7 and repeats the
     checks. Do not open the system to staff in between.
   ===================================================================================== */

USE [RimClaims];
GO
SET NOCOUNT ON;
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
SET XACT_ABORT ON;
SET NOEXEC OFF;
GO
/* =====================================================================================
   1. CHECKS BEFORE ANYTHING CHANGES (reads only)
   ===================================================================================== */
IF OBJECT_ID('tempdb..#Log') IS NOT NULL DROP TABLE #Log;
IF OBJECT_ID('tempdb..#TodayUser') IS NOT NULL DROP TABLE #TodayUser;
IF OBJECT_ID('tempdb..#TodayMember') IS NOT NULL DROP TABLE #TodayMember;
IF OBJECT_ID('tempdb..#TodayPerm') IS NOT NULL DROP TABLE #TodayPerm;
IF OBJECT_ID('tempdb..#Staff') IS NOT NULL DROP TABLE #Staff;
CREATE TABLE #Log (Seq int IDENTITY(1,1), Section varchar(10) COLLATE DATABASE_DEFAULT, Item varchar(200) COLLATE DATABASE_DEFAULT, Result varchar(5) COLLATE DATABASE_DEFAULT, Detail nvarchar(max) COLLATE DATABASE_DEFAULT);
CREATE TABLE #TodayUser (Name sysname COLLATE DATABASE_DEFAULT);
CREATE TABLE #TodayMember (RoleName sysname COLLATE DATABASE_DEFAULT, Member sysname COLLATE DATABASE_DEFAULT);
CREATE TABLE #TodayPerm (Grantee sysname COLLATE DATABASE_DEFAULT, Permission nvarchar(60) COLLATE DATABASE_DEFAULT, StateDesc nvarchar(30) COLLATE DATABASE_DEFAULT, Securable nvarchar(300) COLLATE DATABASE_DEFAULT);
CREATE TABLE #Staff (LoginName sysname COLLATE DATABASE_DEFAULT, Position nvarchar(60) COLLATE DATABASE_DEFAULT);
GO
-- The state exported November 6
INSERT #TodayUser VALUES
    (N'dbo'), (N'guest'), (N'RIMROCK\e1001'), (N'RIMROCK\e1006'),
    (N'RIMROCK\e1008'), (N'RIMROCK\e1031'), (N'RIMROCK\AllStaff'), (N'RIMROCK\ClaimsDept'),
    (N'RIMROCK\Finance'), (N'RIMROCK\Eligibility'), (N'RIMROCK\ProviderRel'), (N'RIMROCK\CustomerSvc'),
    (N'RIMROCK\ReportUsers'), (N'RIMROCK\IT'), (N'RIMROCK\svc_cwjobs'), (N'RIMROCK\svc_edi'),
    (N'RIMROCK\svc_ach'), (N'RIMROCK\svc_ssrs'), (N'svc_portal'), (N'cw_support'),
    (N'sl_gpre'), (N'cw_admin'), (N'cw_claims'), (N'cw_edi'),
    (N'cw_elig'), (N'cw_finance'), (N'cw_inquiry'), (N'cw_provider'),
    (N'rpt_readers');

INSERT #TodayMember VALUES
    (N'cw_admin', N'RIMROCK\IT'), (N'cw_claims', N'RIMROCK\ClaimsDept'),
    (N'cw_edi', N'RIMROCK\IT'), (N'cw_edi', N'RIMROCK\svc_edi'),
    (N'cw_elig', N'RIMROCK\Eligibility'), (N'cw_finance', N'RIMROCK\Finance'),
    (N'cw_inquiry', N'RIMROCK\AllStaff'), (N'cw_inquiry', N'svc_portal'),
    (N'cw_provider', N'RIMROCK\ProviderRel'), (N'db_accessadmin', N'RIMROCK\e1006'),
    (N'db_datareader', N'RIMROCK\AllStaff'), (N'db_datareader', N'RIMROCK\e1008'),
    (N'db_datareader', N'RIMROCK\svc_ach'), (N'db_datareader', N'RIMROCK\svc_ssrs'),
    (N'db_datareader', N'svc_portal'), (N'db_datawriter', N'RIMROCK\ClaimsDept'),
    (N'db_datawriter', N'svc_portal'), (N'db_ddladmin', N'RIMROCK\e1031'),
    (N'db_owner', N'cw_support'), (N'db_owner', N'RIMROCK\IT'),
    (N'db_owner', N'RIMROCK\svc_cwjobs'), (N'db_owner', N'RIMROCK\svc_edi'),
    (N'db_securityadmin', N'RIMROCK\e1006'), (N'rpt_readers', N'RIMROCK\ReportUsers'),
    (N'rpt_readers', N'RIMROCK\svc_ssrs');

INSERT #TodayPerm VALUES
    (N'RIMROCK\AllStaff', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\ClaimsDept', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\CustomerSvc', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\Eligibility', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\Finance', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\IT', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\ProviderRel', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\ReportUsers', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1001', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1006', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1008', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1008', N'CREATE VIEW', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1008', N'CREATE PROCEDURE', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1031', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1031', N'CREATE VIEW', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1031', N'VIEW DEFINITION', N'GRANT', N'DATABASE'),
    (N'RIMROCK\svc_ach', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\svc_cwjobs', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\svc_edi', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\svc_ssrs', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'cw_support', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'sl_gpre', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'svc_portal', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'public', N'SELECT', N'GRANT', N'adm.CodeSet'),
    (N'RIMROCK\e1006', N'EXECUTE', N'GRANT', N'adm.usp_GetStaffLinks'),
    (N'RIMROCK\ClaimsDept', N'EXECUTE', N'GRANT', N'adm.usp_SaveLetter'),
    (N'RIMROCK\e1006', N'EXECUTE', N'GRANT', N'adm.usp_SaveStaffLink'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'clm.usp_ClaimSearch'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimStatus'),
    (N'RIMROCK\Eligibility', N'SELECT', N'GRANT', N'dbo.Member_bak_20260311'),
    (N'public', N'SELECT', N'GRANT', N'dbo.SchemaVersion'),
    (N'sl_gpre', N'SELECT', N'GRANT', N'grp.StopLossPolicy'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'grp.usp_GetGroup'),
    (N'cw_claims', N'EXECUTE', N'GRANT', N'mbr.usp_GetContactLog'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'mbr.usp_GetContactLog'),
    (N'cw_claims', N'EXECUTE', N'GRANT', N'mbr.usp_GetMember'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'mbr.usp_GetMember'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'mbr.usp_LogContact'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'mbr.usp_RequestIdCard'),
    (N'RIMROCK\svc_ach', N'UPDATE', N'GRANT', N'pay.AchFile'),
    (N'RIMROCK\Finance', N'EXECUTE', N'GRANT', N'pay.usp_Build1099'),
    (N'RIMROCK\svc_ach', N'EXECUTE', N'GRANT', N'pay.usp_CreateAchFile'),
    (N'RIMROCK\Finance', N'EXECUTE', N'GRANT', N'prv.usp_ApproveBankChange'),
    (N'RIMROCK\Finance', N'EXECUTE', N'GRANT', N'prv.usp_GetBankChangeQueue'),
    (N'cw_claims', N'EXECUTE', N'GRANT', N'prv.usp_GetProvider'),
    (N'cw_inquiry', N'EXECUTE', N'GRANT', N'prv.usp_GetProvider'),
    (N'RIMROCK\Finance', N'EXECUTE', N'GRANT', N'prv.usp_RejectBankChange'),
    (N'cw_claims', N'EXECUTE', N'GRANT', N'prv.usp_SaveProvider'),
    (N'public', N'EXECUTE', N'GRANT', N'rpt.usp_RunQuery'),
    (N'sl_gpre', N'SELECT', N'GRANT', N'rpt.vStopLossNotice'),
    (N'cw_admin', N'EXECUTE', N'GRANT', N'SCHEMA::adm'),
    (N'RIMROCK\IT', N'SELECT', N'GRANT', N'SCHEMA::aud'),
    (N'RIMROCK\e1008', N'SELECT', N'GRANT WITH GRANT OPTION', N'SCHEMA::clm'),
    (N'RIMROCK\e1031', N'SELECT', N'GRANT', N'SCHEMA::clm'),
    (N'cw_claims', N'EXECUTE', N'GRANT', N'SCHEMA::clm'),
    (N'sl_gpre', N'SELECT', N'GRANT', N'SCHEMA::clm'),
    (N'cw_edi', N'EXECUTE', N'GRANT', N'SCHEMA::edi'),
    (N'cw_finance', N'EXECUTE', N'GRANT', N'SCHEMA::fin'),
    (N'cw_elig', N'EXECUTE', N'GRANT', N'SCHEMA::grp'),
    (N'RIMROCK\e1008', N'SELECT', N'GRANT WITH GRANT OPTION', N'SCHEMA::mbr'),
    (N'cw_elig', N'EXECUTE', N'GRANT', N'SCHEMA::mbr'),
    (N'sl_gpre', N'SELECT', N'GRANT', N'SCHEMA::mbr'),
    (N'cw_finance', N'EXECUTE', N'GRANT', N'SCHEMA::pay'),
    (N'cw_provider', N'EXECUTE', N'GRANT', N'SCHEMA::prv'),
    (N'RIMROCK\e1031', N'ALTER', N'GRANT', N'SCHEMA::rpt'),
    (N'RIMROCK\svc_cwjobs', N'EXECUTE', N'GRANT', N'SCHEMA::rpt'),
    (N'rpt_readers', N'SELECT', N'GRANT', N'SCHEMA::rpt');

-- Everyone who will have access after the run
INSERT #Staff VALUES
    (N'RIMROCK\e1001', N'President'), (N'RIMROCK\e1004', N'Director of Operations'),
    (N'RIMROCK\e1006', N'Office & HR Manager'), (N'RIMROCK\e1007', N'Claims Manager'),
    (N'RIMROCK\e1009', N'Controller'), (N'RIMROCK\e1010', N'Claims Examiner III'),
    (N'RIMROCK\e1011', N'Accounting Specialist - Payments'), (N'RIMROCK\e1013', N'Eligibility Specialist'),
    (N'RIMROCK\e1014', N'Claims Examiner III'), (N'RIMROCK\e1015', N'Eligibility & Billing Supervisor'),
    (N'RIMROCK\e1017', N'Appeals & Subrogation Coordinator'), (N'RIMROCK\e1018', N'Privacy & Compliance Officer'),
    (N'RIMROCK\e1019', N'Provider Relations Coordinator'), (N'RIMROCK\e1020', N'Utilization Review Nurse, RN'),
    (N'RIMROCK\e1021', N'Claims Examiner II'), (N'RIMROCK\e1022', N'Eligibility Specialist'),
    (N'RIMROCK\e1023', N'Accounting Specialist - Client Funding'), (N'RIMROCK\e1024', N'Claims Examiner II'),
    (N'RIMROCK\e1026', N'Provider Data Specialist'), (N'RIMROCK\e1027', N'EDI Analyst'),
    (N'RIMROCK\e1028', N'Claims Examiner I'), (N'RIMROCK\e1030', N'Customer Service Representative'),
    (N'RIMROCK\e1031', N'Reporting Analyst'), (N'RIMROCK\e1032', N'Customer Service Representative'),
    (N'RIMROCK\e1033', N'Claims Examiner I'), (N'RIMROCK\e1035', N'Customer Service Representative'),
    (N'RIMROCK\e1036', N'Claims Examiner I (trainee)');

GO
DECLARE @stop nvarchar(max) = N'', @prod bit = CASE WHEN CONVERT(sysname, SERVERPROPERTY('MachineName')) = N'RBA-SQL01' THEN 1 ELSE 0 END, @x nvarchar(max);
DECLARE @nl nchar(2) = NCHAR(13) + NCHAR(10);

INSERT #Log VALUES ('1', 'Which server', 'OK', CASE @prod WHEN 1 THEN N'PRODUCTION (RBA-SQL01)' ELSE N'Copy. Server is ' + CONVERT(sysname, SERVERPROPERTY('MachineName')) END);

IF IS_SRVROLEMEMBER('sysadmin') <> 1 SET @stop += N'- You are not signed in with an admin account.' + @nl;
IF SCHEMA_ID(N'rbasec') IS NOT NULL SET @stop += N'- This script has already been run on this database.' + @nl;
IF NOT EXISTS (SELECT 1 FROM grp.PlanGroup WHERE GroupNo = '1000') SET @stop += N'- There is no group 1000. The staff plan rules depend on that number.' + @nl;
IF @prod = 1 AND NOT EXISTS (SELECT 1 FROM msdb.dbo.backupset WHERE database_name = N'RimClaims' AND type = 'D' AND backup_finish_date > DATEADD(hour, -6, GETDATE()))
    SET @stop += N'- No full backup of RimClaims in the last 6 hours.' + @nl;

-- Anything in the database that was not there on November 6
IF SCHEMA_ID(N'rbasec') IS NULL
BEGIN
    SET @x = NULL;
    SELECT @x = STRING_AGG(CONVERT(nvarchar(max), p.name), N', ') FROM sys.database_principals p
    WHERE p.is_fixed_role = 0 AND p.name NOT IN (N'public', N'INFORMATION_SCHEMA', N'sys') AND p.name NOT IN (SELECT Name FROM #TodayUser);
    IF @x IS NOT NULL SET @stop += N'- Users or roles added since November 6: ' + @x + @nl;

    SET @x = NULL;
    SELECT @x = STRING_AGG(CONVERT(nvarchar(max), m.name + N' in ' + r.name), N', ')
    FROM sys.database_role_members rm JOIN sys.database_principals r ON r.principal_id = rm.role_principal_id JOIN sys.database_principals m ON m.principal_id = rm.member_principal_id
    WHERE m.name <> N'dbo' AND NOT EXISTS (SELECT 1 FROM #TodayMember t WHERE t.RoleName = r.name AND t.Member = m.name);
    IF @x IS NOT NULL SET @stop += N'- Role members added since November 6: ' + @x + @nl;

    SET @x = NULL;
    SELECT @x = STRING_AGG(CONVERT(nvarchar(max), g.name + N': ' + v.State + N' ' + p.permission_name COLLATE DATABASE_DEFAULT + N' on ' + v.Securable), N'; ')
    FROM sys.database_permissions p JOIN sys.database_principals g ON g.principal_id = p.grantee_principal_id
    CROSS APPLY (SELECT REPLACE(p.state_desc, '_', ' ') COLLATE DATABASE_DEFAULT AS State,
                        CASE p.class WHEN 0 THEN N'DATABASE' WHEN 3 THEN N'SCHEMA::' + SCHEMA_NAME(p.major_id) WHEN 1 THEN OBJECT_SCHEMA_NAME(p.major_id) + N'.' + OBJECT_NAME(p.major_id) + ISNULL(N'(' + COL_NAME(p.major_id, NULLIF(p.minor_id, 0)) + N')', N'') ELSE p.class_desc END COLLATE DATABASE_DEFAULT AS Securable) v
    WHERE p.major_id >= 0 AND g.name <> N'dbo' AND NOT (g.name = N'public' AND p.type IN ('VWCK', 'VWCM'))   -- those two are in every database
      AND NOT EXISTS (SELECT 1 FROM #TodayPerm t WHERE t.Grantee = g.name AND t.Permission = p.permission_name COLLATE DATABASE_DEFAULT AND t.StateDesc = v.State AND t.Securable = v.Securable);
    IF @x IS NOT NULL SET @stop += N'- Permissions added since November 6: ' + @x + @nl;
END

IF @stop <> N''
BEGIN
    PRINT @stop;
    SELECT @stop AS [Stopped before changing anything. Fix these or call the DBA];
    RAISERROR('*** STOPPED in section 1. Nothing has been changed. See the list above. ***', 16, 1);
    SET NOEXEC ON;
END
GO
-- Things to look at. None of these stop the run.
DECLARE @x nvarchar(max);
INSERT #Log VALUES ('1', 'Database is as exported November 6', 'OK', N'No added users, role members or permissions.');

SELECT @x = STRING_AGG(CONVERT(nvarchar(max), v.n), N', ') FROM (SELECT DISTINCT s.name + N'.' + o.name AS n FROM sys.objects o JOIN sys.schemas s ON s.schema_id = o.schema_id
WHERE s.name = N'rpt' AND o.type IN ('V', 'P', 'FN', 'IF', 'TF') AND o.name NOT IN (N'vClaimLag', N'vPaidByGroup', N'vFundingByGroup', N'vOpenInvoices', N'vCheckRegister', N'vBankRecStatus', N'vExaminerProductivity', N'vHighCostClaimants', N'vStopLossNotice', N'vEligibilityCensus', N'vClaimDetail', N'vProviderPaid', N'vBankChanges', N'usp_RefreshSnapshots', N'usp_RunQuery')) v;
INSERT #Log VALUES ('1', 'Reports added to rpt since November 6', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(N'Nobody will be able to open these until they are added to a role: ' + @x, N'None'));

SET @x = NULL;
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), CarrierCode), N', ') FROM (SELECT DISTINCT CarrierCode FROM grp.StopLossPolicy) c;
INSERT #Log SELECT '1', 'Stop-loss carriers on file', CASE WHEN COUNT(DISTINCT CarrierCode) > 1 THEN 'LOOK' ELSE 'OK' END,
    N'Codes: ' + ISNULL(@x, N'none') + CASE WHEN COUNT(DISTINCT CarrierCode) > 1 THEN N'. More than one. vStopLossNotice would show Great Plains Re another carrier''s cases. Tell the DBA which code is theirs before this goes to production.' ELSE N'' END FROM grp.StopLossPolicy;

SET @x = NULL;
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), s.LoginName), N', ') FROM #Staff s WHERE NOT EXISTS (SELECT 1 FROM adm.StaffMemberLink l WHERE l.LoginName = s.LoginName);
INSERT #Log VALUES ('1', 'Staff with nobody on the staff and family list', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(N'Martha to confirm they and their families really have no coverage we administer, because rule 6.2 works from this list: ' + @x, N'Everyone has at least one'));

SET @x = NULL;
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), l.LoginName), N', ') FROM (SELECT DISTINCT LoginName FROM adm.StaffMemberLink) l WHERE SUSER_ID(l.LoginName) IS NULL AND l.LoginName NOT IN (SELECT LoginName FROM #Staff) AND l.LoginName NOT LIKE N'RIMROCK\e1[0-9][0-9][0-9]';
INSERT #Log VALUES ('1', 'Staff and family list: names that are not logins', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(N'These rows protect nobody. Must read like RIMROCK\e1017: ' + @x, N'None'));

SET @x = NULL;
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), N'job ' + j.name + N' (' + SUSER_SNAME(j.owner_sid) + N')'), N', ') FROM msdb.dbo.sysjobs j WHERE SUSER_SNAME(j.owner_sid) IN (N'RIMROCK\e1001', N'RIMROCK\e1006', N'RIMROCK\e1008', N'RIMROCK\e1031', N'cw_support');
INSERT #Log VALUES ('1', 'Jobs owned by someone who loses rights', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(N'Change the owner to sa first: ' + @x, N'None'));

SET @x = NULL;
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), name), N', ') FROM sys.databases WHERE SUSER_SNAME(owner_sid) = N'RIMROCK\e1008';
INSERT #Log VALUES ('1', 'Databases owned by e1008', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(N'Change the owner to sa, or the login cannot be dropped: ' + @x, N'None'));

INSERT #Log SELECT '1', 'Check runs built but not released', CASE WHEN COUNT(*) = 0 THEN 'OK' ELSE 'LOOK' END, CONCAT(COUNT(*), N' open') FROM pay.CheckRun WHERE RunStatus = 'B';
INSERT #Log SELECT '1', 'Bank changes waiting for approval', CASE WHEN COUNT(*) = 0 THEN 'OK' ELSE 'LOOK' END, CONCAT(COUNT(*), N' waiting. Peggy Mensah approves these from Monday; Alice no longer can.') FROM prv.BankChangeRequest WHERE Decision IS NULL;
INSERT #Log SELECT '1', 'Provider bank details changed without an approved request', CASE WHEN COUNT(*) = 0 THEN 'OK' ELSE 'LOOK' END,
    CONCAT(COUNT(*), N' entries in the change log with no approval to match. Some may be first-time loads; the rest went in through PRV-110, around the call-back. For Ama. Listed in grid 3.')
FROM aud.ChangeLog a WHERE a.TableName = N'prv.ProviderBank'
  AND NOT EXISTS (SELECT 1 FROM prv.BankChangeRequest b WHERE b.ProviderID = TRY_CAST(a.KeyValue AS int) AND b.Decision = 'A' AND ABS(DATEDIFF(second, b.DecidedAt, a.ChangedAt)) <= 5);
INSERT #Log SELECT '1', 'Other connections open right now', CASE WHEN COUNT(*) = 0 THEN 'OK' ELSE 'LOOK' END, ISNULL(STRING_AGG(CONVERT(nvarchar(max), CONCAT(login_name, N' (', program_name, N')')), N', '), N'None')
FROM sys.dm_exec_sessions WHERE database_id = DB_ID() AND is_user_process = 1 AND session_id <> @@SPID;
GO

/* =====================================================================================
   2. LOGINS
   One login per person, so that a person's duties no longer depend on which Windows
   group somebody put them in. No Windows group changes are needed for RimClaims.
   ===================================================================================== */
-- RIMROCK\e1001 already has a login (President)
IF SUSER_ID(N'RIMROCK\e1004') IS NULL CREATE LOGIN [RIMROCK\e1004] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Director of Operations
-- RIMROCK\e1006 already has a login (Office & HR Manager)
IF SUSER_ID(N'RIMROCK\e1007') IS NULL CREATE LOGIN [RIMROCK\e1007] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Manager
IF SUSER_ID(N'RIMROCK\e1009') IS NULL CREATE LOGIN [RIMROCK\e1009] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Controller
IF SUSER_ID(N'RIMROCK\e1010') IS NULL CREATE LOGIN [RIMROCK\e1010] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Examiner III
IF SUSER_ID(N'RIMROCK\e1011') IS NULL CREATE LOGIN [RIMROCK\e1011] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Accounting Specialist - Payments
IF SUSER_ID(N'RIMROCK\e1013') IS NULL CREATE LOGIN [RIMROCK\e1013] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Eligibility Specialist
IF SUSER_ID(N'RIMROCK\e1014') IS NULL CREATE LOGIN [RIMROCK\e1014] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Examiner III
IF SUSER_ID(N'RIMROCK\e1015') IS NULL CREATE LOGIN [RIMROCK\e1015] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Eligibility & Billing Supervisor
IF SUSER_ID(N'RIMROCK\e1017') IS NULL CREATE LOGIN [RIMROCK\e1017] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Appeals & Subrogation Coordinator
IF SUSER_ID(N'RIMROCK\e1018') IS NULL CREATE LOGIN [RIMROCK\e1018] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Privacy & Compliance Officer
IF SUSER_ID(N'RIMROCK\e1019') IS NULL CREATE LOGIN [RIMROCK\e1019] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Provider Relations Coordinator
IF SUSER_ID(N'RIMROCK\e1020') IS NULL CREATE LOGIN [RIMROCK\e1020] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Utilization Review Nurse, RN
IF SUSER_ID(N'RIMROCK\e1021') IS NULL CREATE LOGIN [RIMROCK\e1021] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Examiner II
IF SUSER_ID(N'RIMROCK\e1022') IS NULL CREATE LOGIN [RIMROCK\e1022] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Eligibility Specialist
IF SUSER_ID(N'RIMROCK\e1023') IS NULL CREATE LOGIN [RIMROCK\e1023] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Accounting Specialist - Client Funding
IF SUSER_ID(N'RIMROCK\e1024') IS NULL CREATE LOGIN [RIMROCK\e1024] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Examiner II
IF SUSER_ID(N'RIMROCK\e1026') IS NULL CREATE LOGIN [RIMROCK\e1026] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Provider Data Specialist
IF SUSER_ID(N'RIMROCK\e1027') IS NULL CREATE LOGIN [RIMROCK\e1027] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- EDI Analyst
IF SUSER_ID(N'RIMROCK\e1028') IS NULL CREATE LOGIN [RIMROCK\e1028] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Examiner I
IF SUSER_ID(N'RIMROCK\e1030') IS NULL CREATE LOGIN [RIMROCK\e1030] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Customer Service Representative
-- RIMROCK\e1031 already has a login (Reporting Analyst)
IF SUSER_ID(N'RIMROCK\e1032') IS NULL CREATE LOGIN [RIMROCK\e1032] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Customer Service Representative
IF SUSER_ID(N'RIMROCK\e1033') IS NULL CREATE LOGIN [RIMROCK\e1033] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Examiner I
IF SUSER_ID(N'RIMROCK\e1035') IS NULL CREATE LOGIN [RIMROCK\e1035] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Customer Service Representative
IF SUSER_ID(N'RIMROCK\e1036') IS NULL CREATE LOGIN [RIMROCK\e1036] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];   -- Claims Examiner I (trainee)

-- The auditors' SQL login. It is created turned off, with a password nobody knows.
-- Section 13 says how to turn it on November 30 and off again after December 18.
IF SUSER_ID(N'audit_htr') IS NULL
BEGIN
    DECLARE @pw nvarchar(100) = CONVERT(nvarchar(80), CRYPT_GEN_RANDOM(24), 2) + N'x!Q7';
    DECLARE @mk nvarchar(400) = N'CREATE LOGIN [audit_htr] WITH PASSWORD = N''' + @pw + N''', DEFAULT_DATABASE = [RimClaims], CHECK_POLICY = ON, CHECK_EXPIRATION = OFF;';
    EXEC (@mk);
    ALTER LOGIN [audit_htr] DISABLE;
END
GO
IF EXISTS (SELECT 1 FROM #Staff s WHERE SUSER_ID(s.LoginName) IS NULL) OR SUSER_ID(N'audit_htr') IS NULL
BEGIN
    SELECT s.LoginName AS [Could not create this login] FROM #Staff s WHERE SUSER_ID(s.LoginName) IS NULL;
    RAISERROR('*** STOPPED. A login could not be created. No access has been changed. Check the account name in Active Directory. ***', 16, 1);
    SET NOEXEC ON;
END
GO

/* =====================================================================================
   3. CLEAR THE OLD ACCESS
   From here to the end of section 9 is one transaction.
   ===================================================================================== */
BEGIN TRANSACTION;
GO
-- 3.1 Take everyone out of every role (25 memberships). Section 8 puts people where they belong.
--     The shipped cw_ roles stay, empty, as Appendix F allows.
DECLARE @s nvarchar(max);
SELECT @s = STRING_AGG(CONVERT(nvarchar(max), N'ALTER ROLE ' + QUOTENAME(r.name) + N' DROP MEMBER ' + QUOTENAME(m.name) + N';'), NCHAR(10))
FROM sys.database_role_members rm JOIN sys.database_principals r ON r.principal_id = rm.role_principal_id JOIN sys.database_principals m ON m.principal_id = rm.member_principal_id
WHERE m.name <> N'dbo';
EXEC (@s);

-- 3.2 usp_RunQuery runs any SQL anyone sends it, with its owner's rights, and PUBLIC can run it.
--     It has to go before rpt changes hands, or it would run as dbo for the whole company.
DROP PROCEDURE [rpt].[usp_RunQuery];

-- 3.3 What e1008 was given, and everything e1008 passed on: sl_gpre reading all of clm and mbr,
--     and Minh reading clm. CASCADE takes back both.
REVOKE SELECT ON SCHEMA::[clm] FROM [RIMROCK\e1008] CASCADE;
REVOKE SELECT ON SCHEMA::[mbr] FROM [RIMROCK\e1008] CASCADE;
REVOKE CREATE VIEW, CREATE PROCEDURE FROM [RIMROCK\e1008];

-- 3.4 Direct grants to accounts that stay. Their access comes from roles now.
REVOKE SELECT ON OBJECT::[grp].[StopLossPolicy] FROM [sl_gpre];
REVOKE EXECUTE ON OBJECT::[adm].[usp_GetStaffLinks] FROM [RIMROCK\e1006];
REVOKE EXECUTE ON OBJECT::[adm].[usp_SaveStaffLink] FROM [RIMROCK\e1006];
REVOKE CREATE VIEW, VIEW DEFINITION FROM [RIMROCK\e1031];
REVOKE UPDATE ON OBJECT::[pay].[AchFile] FROM [RIMROCK\svc_ach];
REVOKE EXECUTE ON OBJECT::[pay].[usp_CreateAchFile] FROM [RIMROCK\svc_ach];

-- 3.5 The March safety copy: names, SSNs and addresses, open to the whole Eligibility group.
--     The clean-up was signed off April 2. Exhibit C-2.3 does not allow copies like this.
DROP TABLE [dbo].[Member_bak_20260311];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO
/* =====================================================================================
   4. THE REPORTS (rpt IS OURS, NOT CLAIMWRIGHT'S)
   rpt belongs to e1008, who left September 17, while the tables belong to dbo. That mismatch is
   the reason people got errors in 2023 and were all put in db_datareader. With rpt owned by
   dbo, permission on the view is enough and nobody needs the tables.
   ===================================================================================== */
ALTER AUTHORIZATION ON SCHEMA::[rpt] TO [dbo];   -- also clears the old grants on the schema

-- Anything still recorded as granted by e1008 (should be only the vStopLossNotice grant)
DECLARE @s nvarchar(max);
SELECT @s = STRING_AGG(CONVERT(nvarchar(max), N'REVOKE ' + p.permission_name COLLATE DATABASE_DEFAULT + N' ON '
        + CASE p.class WHEN 1 THEN N'OBJECT::' + QUOTENAME(OBJECT_SCHEMA_NAME(p.major_id)) + N'.' + QUOTENAME(OBJECT_NAME(p.major_id)) ELSE N'SCHEMA::' + QUOTENAME(SCHEMA_NAME(p.major_id)) END
        + N' FROM ' + QUOTENAME(g.name) + N' CASCADE AS [RIMROCK\e1008];'), NCHAR(10))
FROM sys.database_permissions p JOIN sys.database_principals g ON g.principal_id = p.grantee_principal_id
WHERE p.grantor_principal_id = DATABASE_PRINCIPAL_ID(N'RIMROCK\e1008') AND p.class IN (1, 3);
IF @s IS NOT NULL EXEC (@s);
-- If rpt moved to dbo and the grant moved with it
REVOKE SELECT ON OBJECT::[rpt].[vStopLossNotice] FROM [sl_gpre];

-- The people and groups that no longer connect this way
DROP USER [RIMROCK\e1008];
DROP USER [RIMROCK\AllStaff];
DROP USER [RIMROCK\ClaimsDept];
DROP USER [RIMROCK\Finance];
DROP USER [RIMROCK\Eligibility];
DROP USER [RIMROCK\ProviderRel];
DROP USER [RIMROCK\CustomerSvc];
DROP USER [RIMROCK\ReportUsers];
DROP USER [RIMROCK\IT];
DROP ROLE [rpt_readers];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO
-- The nightly snapshot used TRUNCATE, which needs ownership rights on the table. DELETE does the
-- same job with none. Without this the 1:00 a.m. job fails once svc_cwjobs is out of db_owner.
CREATE OR ALTER PROCEDURE [rpt].[usp_RefreshSnapshots] AS
/* nightly, after accumulators */
SET NOCOUNT ON
DELETE rpt.ClaimLagSnapshot
INSERT rpt.ClaimLagSnapshot (GroupNo, ServiceMonth, PaidMonth, ClaimCount, PlanPaid)
SELECT c.GroupNo, DATEFROMPARTS(YEAR(c.ServiceFrom), MONTH(c.ServiceFrom), 1), DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1), COUNT(*), SUM(p.Amount)
FROM clm.Claim c JOIN pay.Payment p ON p.ClaimID = c.ClaimID WHERE p.PayStatus <> 'V'
GROUP BY c.GroupNo, DATEFROMPARTS(YEAR(c.ServiceFrom), MONTH(c.ServiceFrom), 1), DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1)
DELETE rpt.MonthlyPaid
INSERT rpt.MonthlyPaid SELECT GroupNo, DATEFROMPARTS(YEAR(PaidDate), MONTH(PaidDate), 1), COUNT(*), SUM(Amount) FROM pay.Payment WHERE PayStatus <> 'V' GROUP BY GroupNo, DATEFROMPARTS(YEAR(PaidDate), MONTH(PaidDate), 1)
GO
-- High-cost report: SSN cut to last four (section 7; the column keeps its name so the report does
-- not break), Group 1000 left out (6.1). Everyone on the staff and family list is left out too:
-- the report server cannot tell who is reading, so it cannot hide just the reader's own family.
CREATE OR ALTER VIEW [rpt].[vHighCostClaimants] AS
SELECT m.MemberID, RIGHT(m.SSN, 4) AS SSN, m.LastName, m.FirstName, m.DOB, c.GroupNo, MIN(d.DxCode) AS PrimaryDx,
       SUM(c.PlanPaysAmt) AS PlanPaid
FROM clm.Claim c JOIN mbr.Member m ON m.MemberID = c.MemberID
     LEFT JOIN clm.ClaimDiagnosis d ON d.ClaimID = c.ClaimID AND d.Seq = 1
WHERE c.ClaimStatus = 'PAID' AND c.ServiceFrom >= DATEADD(year, -1, CAST(GETDATE() AS date))
  AND c.GroupNo <> '1000'
  AND NOT EXISTS (SELECT 1 FROM adm.StaffMemberLink s WHERE s.MemberID = m.MemberID)
GROUP BY m.MemberID, m.SSN, m.LastName, m.FirstName, m.DOB, c.GroupNo
HAVING SUM(c.PlanPaysAmt) >= 50000
GO
-- For Ama. The change log keeps full SSNs and full bank account numbers. She may see the first
-- but not the second (section 7), so she reads this in place of the table.
-- Rows about a claim or member she may not open (her own family) are left out by the row rules.
CREATE VIEW [rpt].[vPrivacyChangeLog] AS
SELECT a.ChangeID, a.ChangedAt, a.ChangedBy, a.TableName, a.KeyValue, a.ColumnName,
       CASE WHEN a.TableName = N'prv.ProviderBank' THEN RIGHT(a.OldValue, 4) ELSE a.OldValue END AS OldValue,
       CASE WHEN a.TableName = N'prv.ProviderBank' THEN RIGHT(a.NewValue, 4) ELSE a.NewValue END AS NewValue
FROM aud.ChangeLog a
WHERE a.TableName NOT IN (N'mbr.Member', N'clm.Claim')
   OR (a.TableName = N'mbr.Member' AND EXISTS (SELECT 1 FROM mbr.Member m WHERE m.MemberID = TRY_CAST(a.KeyValue AS int)))
   OR (a.TableName = N'clm.Claim' AND EXISTS (SELECT 1 FROM clm.Claim c WHERE c.ClaimID = TRY_CAST(a.KeyValue AS int)))
GO
CREATE VIEW [rpt].[vStaffFamilyList] AS
SELECT LoginName, MemberID, Relationship, UpdatedAt FROM adm.StaffMemberLink
GO
-- The named report for the monthly review in IS-07 section 4: e1026 and e1019 (provider setup with
-- bank entry) and the Director of Operations (override with bank approval).
CREATE VIEW [rpt].[vDutyReview] AS
SELECT q.SubmittedAt AS ActionAt, q.SubmittedBy AS Person, 'BE' AS Duty, 'Bank change submitted' AS ActionTaken,
       CONCAT('Request ', q.RequestID, ', provider ', q.ProviderID, ', account ending ', RIGHT(q.AccountNo, 4)) AS Item
FROM prv.BankChangeRequest q
UNION ALL
SELECT q.DecidedAt, q.DecidedBy, 'BA', CASE q.Decision WHEN 'A' THEN 'Bank change approved' ELSE 'Bank change rejected' END,
       CONCAT('Request ', q.RequestID, ', provider ', q.ProviderID, ', submitted by ', q.SubmittedBy)
FROM prv.BankChangeRequest q WHERE q.Decision IS NOT NULL
UNION ALL
SELECT a.ChangedAt, a.ChangedBy, 'Bank', CONCAT('Provider bank record changed: ', a.ColumnName),
       CONCAT('Provider ', a.KeyValue, ', now ending ', RIGHT(a.NewValue, 4))
FROM aud.ChangeLog a WHERE a.TableName = N'prv.ProviderBank'
UNION ALL
SELECT n.CreatedAt, n.CreatedBy, 'CO', 'Claim override', CONCAT('Claim ', n.ClaimID, ': ', LEFT(n.NoteText, 200))
FROM clm.ClaimNote n WHERE n.NoteText LIKE 'OVERRIDE: %'
GO
-- For the auditors (Exhibit C-4.1). The dates are in the views, so they go blank after December 18
-- even if the login is left on.
CREATE VIEW [rpt].[vAuditCheckRegister] AS
SELECT p.PaymentID, p.RunID, r.RunDate, p.PaidDate, p.PayMethod, p.CheckOrTraceNo, p.GroupNo, p.PayeeName, p.Amount, p.PayStatus,
       r.BuiltBy, r.BuiltAt, r.ReleasedBy, r.ReleasedAt
FROM pay.Payment p JOIN pay.CheckRun r ON r.RunID = p.RunID
WHERE CAST(GETDATE() AS date) BETWEEN '20261130' AND '20261218'
GO
CREATE VIEW [rpt].[vAuditBankRec] AS
SELECT b.BankName, RIGHT(b.AccountNo, 4) AS AcctLast4, r.PeriodEnd, r.BankBalance, r.BookBalance,
       r.BankBalance - r.BookBalance AS Variance, r.ReconciledBy, r.ReconciledAt
FROM pay.BankRec r JOIN pay.BankAccount b ON b.BankAcctID = r.BankAcctID
WHERE CAST(GETDATE() AS date) BETWEEN '20261130' AND '20261218'
GO
CREATE VIEW [rpt].[vAuditBankRequests] AS
SELECT q.RequestID, q.ProviderID, v.ProviderName, RIGHT(q.AccountNo, 4) AS AcctLast4, q.SubmittedBy, q.SubmittedAt, q.DecidedBy, q.DecidedAt, q.Decision
FROM prv.BankChangeRequest q JOIN prv.Provider v ON v.ProviderID = q.ProviderID
WHERE CAST(GETDATE() AS date) BETWEEN '20261130' AND '20261218'
GO
-- Bank changes show last four. Claim status and amount and member status show in full. Names, dates
-- of birth, addresses and SSNs show only that they changed. Group 1000 claims and members do not show.
CREATE VIEW [rpt].[vAuditChangeLog] AS
SELECT a.ChangeID, a.ChangedAt, a.ChangedBy, a.TableName, a.KeyValue, a.ColumnName, v.OldShown AS OldValue, v.NewShown AS NewValue
FROM aud.ChangeLog a
CROSS APPLY (SELECT CASE WHEN a.TableName = N'prv.ProviderBank' THEN RIGHT(a.OldValue, 4) WHEN a.TableName = N'clm.Claim' OR (a.TableName = N'mbr.Member' AND a.ColumnName = N'Status') THEN a.OldValue ELSE '(not shown)' END AS OldShown,
                    CASE WHEN a.TableName = N'prv.ProviderBank' THEN RIGHT(a.NewValue, 4) WHEN a.TableName = N'clm.Claim' OR (a.TableName = N'mbr.Member' AND a.ColumnName = N'Status') THEN a.NewValue ELSE '(not shown)' END AS NewShown) v
WHERE CAST(GETDATE() AS date) BETWEEN '20261130' AND '20261218'
  AND (a.TableName NOT IN (N'mbr.Member', N'clm.Claim')
       OR (a.TableName = N'mbr.Member' AND EXISTS (SELECT 1 FROM mbr.Member m WHERE m.MemberID = TRY_CAST(a.KeyValue AS int)))
       OR (a.TableName = N'clm.Claim' AND EXISTS (SELECT 1 FROM clm.Claim c WHERE c.ClaimID = TRY_CAST(a.KeyValue AS int))))
GO
-- For Minh: what he reads from the tables today, without names, SSNs, addresses, tax IDs or
-- payee names (section 7). Group 1000 and his own family are left out by the row rules.
CREATE VIEW [rpt].[vBaseClaim] AS
SELECT ClaimID, ClaimNo, MemberID, GroupNo, ProviderID, ServiceFrom, ServiceTo, ReceivedDate, BilledAmt, AllowedAmt, PlanPaysAmt, ClaimStatus, AdjudicatedAt FROM clm.Claim
GO
CREATE VIEW [rpt].[vBaseClaimLine] AS
SELECT ClaimID, [LineNo], ProcCode, Modifier, Units, BilledAmt, AllowedAmt, PlanPaysAmt, MemberOwes, RemarkCode FROM clm.ClaimLine
GO
CREATE VIEW [rpt].[vBaseDiagnosis] AS
SELECT ClaimID, Seq, DxCode FROM clm.ClaimDiagnosis
GO
CREATE VIEW [rpt].[vBaseMember] AS
SELECT MemberID, SubscriberID, GroupNo, DOB, Sex, RelationCode, EffDate, TermDate, Status FROM mbr.Member
GO
CREATE VIEW [rpt].[vBaseGroup] AS
SELECT GroupNo, GroupName, PlanYearStart, FundingType, Status FROM grp.PlanGroup
GO
CREATE VIEW [rpt].[vBaseProvider] AS
SELECT ProviderID, NPI, ProviderName, Specialty, RemitCity, RemitState, Status FROM prv.Provider
GO
CREATE VIEW [rpt].[vBasePayment] AS
SELECT PaymentID, RunID, ClaimID, GroupNo, ProviderID, Amount, PayMethod, PaidDate, PayStatus FROM pay.Payment
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

/* =====================================================================================
   5. ROLES AND WHAT EACH ONE CAN DO
   One role per duty or piece of work, so it can be given or taken away by itself (IS-07 3.1).
   A ClaimWright screen shows only when the person can run every procedure behind it
   (Appendix D), so each role carries the whole screen, not just the procedures in the usage log.
   ===================================================================================== */
CREATE ROLE [rba_PS_provider_setup] AUTHORIZATION [dbo];
CREATE ROLE [rba_BE_bank_entry] AUTHORIZATION [dbo];
CREATE ROLE [rba_BA_bank_approval] AUTHORIZATION [dbo];
CREATE ROLE [rba_EM_enrollment] AUTHORIZATION [dbo];
CREATE ROLE [rba_CX_adjudicate] AUTHORIZATION [dbo];
CREATE ROLE [rba_CX_adjust] AUTHORIZATION [dbo];
CREATE ROLE [rba_CO_override] AUTHORIZATION [dbo];
CREATE ROLE [rba_AP_appeal_decision] AUTHORIZATION [dbo];
CREATE ROLE [rba_CB_run_build] AUTHORIZATION [dbo];
CREATE ROLE [rba_CR_run_release] AUTHORIZATION [dbo];
CREATE ROLE [rba_VR_void_reissue] AUTHORIZATION [dbo];
CREATE ROLE [rba_RC_bank_rec] AUTHORIZATION [dbo];
CREATE ROLE [rba_member_inquiry] AUTHORIZATION [dbo];
CREATE ROLE [rba_customer_service] AUTHORIZATION [dbo];
CREATE ROLE [rba_id_cards] AUTHORIZATION [dbo];
CREATE ROLE [rba_claim_search] AUTHORIZATION [dbo];
CREATE ROLE [rba_claim_inquiry] AUTHORIZATION [dbo];
CREATE ROLE [rba_claim_entry] AUTHORIZATION [dbo];
CREATE ROLE [rba_appeal_entry] AUTHORIZATION [dbo];
CREATE ROLE [rba_subrogation] AUTHORIZATION [dbo];
CREATE ROLE [rba_prior_auth] AUTHORIZATION [dbo];
CREATE ROLE [rba_work_assignment] AUTHORIZATION [dbo];
CREATE ROLE [rba_provider_inquiry] AUTHORIZATION [dbo];
CREATE ROLE [rba_fee_schedules] AUTHORIZATION [dbo];
CREATE ROLE [rba_group_inquiry] AUTHORIZATION [dbo];
CREATE ROLE [rba_plan_setup] AUTHORIZATION [dbo];
CREATE ROLE [rba_invoices] AUTHORIZATION [dbo];
CREATE ROLE [rba_admin_fees] AUTHORIZATION [dbo];
CREATE ROLE [rba_funding] AUTHORIZATION [dbo];
CREATE ROLE [rba_gl_export] AUTHORIZATION [dbo];
CREATE ROLE [rba_1099] AUTHORIZATION [dbo];
CREATE ROLE [rba_edi_monitor] AUTHORIZATION [dbo];
CREATE ROLE [rba_letters] AUTHORIZATION [dbo];
CREATE ROLE [rba_staff_family_list] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_paid_by_group] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_funding] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_open_invoices] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_check_register] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_stop_loss] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_census] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_provider_paid] AUTHORIZATION [dbo];
CREATE ROLE [rba_rpt_privacy] AUTHORIZATION [dbo];
CREATE ROLE [rba_report_writer] AUTHORIZATION [dbo];
CREATE ROLE [rba_svc_jobs] AUTHORIZATION [dbo];
CREATE ROLE [rba_svc_edi] AUTHORIZATION [dbo];
CREATE ROLE [rba_svc_ach] AUTHORIZATION [dbo];
CREATE ROLE [rba_svc_portal] AUTHORIZATION [dbo];
CREATE ROLE [rba_svc_reports] AUTHORIZATION [dbo];
CREATE ROLE [rba_out_stop_loss] AUTHORIZATION [dbo];
CREATE ROLE [rba_out_auditor] AUTHORIZATION [dbo];
CREATE ROLE [rba_rows_batch] AUTHORIZATION [dbo];
CREATE ROLE [rba_rows_plan1000_members] AUTHORIZATION [dbo];
CREATE ROLE [rba_rows_plan1000_claims] AUTHORIZATION [dbo];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

-- Provider setup [PRV-100, PRV-110, PRV-120]
GRANT EXECUTE ON OBJECT::[prv].[usp_GetProvider] TO [rba_PS_provider_setup];
GRANT EXECUTE ON OBJECT::[prv].[usp_SaveProvider] TO [rba_PS_provider_setup];
GRANT EXECUTE ON OBJECT::[prv].[usp_SaveLocation] TO [rba_PS_provider_setup];
GRANT EXECUTE ON OBJECT::[prv].[usp_TermProvider] TO [rba_PS_provider_setup];
GRANT EXECUTE ON OBJECT::[prv].[usp_SaveW9] TO [rba_PS_provider_setup];
-- Bank detail entry [PRV-140]
GRANT EXECUTE ON OBJECT::[prv].[usp_GetProvider] TO [rba_BE_bank_entry];
GRANT EXECUTE ON OBJECT::[prv].[usp_SubmitBankChange] TO [rba_BE_bank_entry];
-- Bank detail approval [PRV-145, PRV-100]
GRANT EXECUTE ON OBJECT::[prv].[usp_GetBankChangeQueue] TO [rba_BA_bank_approval];
GRANT EXECUTE ON OBJECT::[prv].[usp_ApproveBankChange] TO [rba_BA_bank_approval];
GRANT EXECUTE ON OBJECT::[prv].[usp_RejectBankChange] TO [rba_BA_bank_approval];
GRANT EXECUTE ON OBJECT::[prv].[usp_GetProvider] TO [rba_BA_bank_approval];
-- Enrollment maintenance [MBR-200]
GRANT EXECUTE ON OBJECT::[mbr].[usp_GetMemberFull] TO [rba_EM_enrollment];
GRANT EXECUTE ON OBJECT::[mbr].[usp_SaveMember] TO [rba_EM_enrollment];
GRANT EXECUTE ON OBJECT::[mbr].[usp_SaveEnrollment] TO [rba_EM_enrollment];
GRANT EXECUTE ON OBJECT::[mbr].[usp_SaveCOB] TO [rba_EM_enrollment];
GRANT EXECUTE ON OBJECT::[mbr].[usp_TermMember] TO [rba_EM_enrollment];
-- Claim examination [CLM-200]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_CX_adjudicate];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetDiagnosis] TO [rba_CX_adjudicate];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimNotes] TO [rba_CX_adjudicate];
GRANT EXECUTE ON OBJECT::[clm].[usp_AdjudicateClaim] TO [rba_CX_adjudicate];
GRANT EXECUTE ON OBJECT::[clm].[usp_PendClaim] TO [rba_CX_adjudicate];
GRANT EXECUTE ON OBJECT::[clm].[usp_AddNote] TO [rba_CX_adjudicate];
-- Claim examination: adjustments and holds [CLM-220, CLM-230]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_CX_adjust];
GRANT EXECUTE ON OBJECT::[clm].[usp_AdjustClaim] TO [rba_CX_adjust];
GRANT EXECUTE ON OBJECT::[clm].[usp_ReleaseHold] TO [rba_CX_adjust];
-- Claim override [CLM-210]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_CO_override];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetDiagnosis] TO [rba_CO_override];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimNotes] TO [rba_CO_override];
GRANT EXECUTE ON OBJECT::[clm].[usp_OverrideClaim] TO [rba_CO_override];
-- Appeal decision [CLM-310]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_AP_appeal_decision];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimNotes] TO [rba_AP_appeal_decision];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetDiagnosis] TO [rba_AP_appeal_decision];
GRANT EXECUTE ON OBJECT::[clm].[usp_DecideAppeal] TO [rba_AP_appeal_decision];
-- Check run build [PAY-100]
GRANT EXECUTE ON OBJECT::[pay].[usp_GetCheckRun] TO [rba_CB_run_build];
GRANT EXECUTE ON OBJECT::[pay].[usp_BuildCheckRun] TO [rba_CB_run_build];
GRANT EXECUTE ON OBJECT::[pay].[usp_EditCheckRun] TO [rba_CB_run_build];
-- Check run release [PAY-110]
GRANT EXECUTE ON OBJECT::[pay].[usp_GetCheckRun] TO [rba_CR_run_release];
GRANT EXECUTE ON OBJECT::[pay].[usp_ReleaseCheckRun] TO [rba_CR_run_release];
-- Void and reissue [PAY-200]
GRANT EXECUTE ON OBJECT::[pay].[usp_GetCheckRun] TO [rba_VR_void_reissue];
GRANT EXECUTE ON OBJECT::[pay].[usp_VoidPayment] TO [rba_VR_void_reissue];
GRANT EXECUTE ON OBJECT::[pay].[usp_ReissuePayment] TO [rba_VR_void_reissue];
-- Bank reconciliation [PAY-300]
GRANT EXECUTE ON OBJECT::[pay].[usp_GetBankRec] TO [rba_RC_bank_rec];
GRANT EXECUTE ON OBJECT::[pay].[usp_ReconcileBank] TO [rba_RC_bank_rec];
-- Member inquiry [MBR-100]
GRANT EXECUTE ON OBJECT::[mbr].[usp_GetMember] TO [rba_member_inquiry];
GRANT EXECUTE ON OBJECT::[mbr].[usp_GetContactLog] TO [rba_member_inquiry];
-- Call log and short claim status [MBR-110, CLM-105]
GRANT EXECUTE ON OBJECT::[mbr].[usp_GetMember] TO [rba_customer_service];
GRANT EXECUTE ON OBJECT::[mbr].[usp_LogContact] TO [rba_customer_service];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimStatus] TO [rba_customer_service];
-- ID card requests [MBR-120]
GRANT EXECUTE ON OBJECT::[mbr].[usp_GetMember] TO [rba_id_cards];
GRANT EXECUTE ON OBJECT::[mbr].[usp_RequestIdCard] TO [rba_id_cards];
-- Claim search [CLM-100]
GRANT EXECUTE ON OBJECT::[clm].[usp_ClaimSearch] TO [rba_claim_search];
-- Claim inquiry (read only) [CLM-120]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_claim_inquiry];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetDiagnosis] TO [rba_claim_inquiry];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimNotes] TO [rba_claim_inquiry];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetImage] TO [rba_claim_inquiry];
-- Claim entry, notes and pends [CLM-110]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_claim_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetDiagnosis] TO [rba_claim_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimNotes] TO [rba_claim_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetImage] TO [rba_claim_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_SaveClaim] TO [rba_claim_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_AddNote] TO [rba_claim_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_PendClaim] TO [rba_claim_entry];
-- Appeal entry and claim notes [CLM-300]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_appeal_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimNotes] TO [rba_appeal_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_SaveAppeal] TO [rba_appeal_entry];
GRANT EXECUTE ON OBJECT::[clm].[usp_AddNote] TO [rba_appeal_entry];
-- Subrogation [CLM-500]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaim] TO [rba_subrogation];
GRANT EXECUTE ON OBJECT::[clm].[usp_SaveSubro] TO [rba_subrogation];
-- Prior authorization [CLM-400]
GRANT EXECUTE ON OBJECT::[clm].[usp_GetPriorAuth] TO [rba_prior_auth];
GRANT EXECUTE ON OBJECT::[mbr].[usp_GetMember] TO [rba_prior_auth];
GRANT EXECUTE ON OBJECT::[clm].[usp_SavePriorAuth] TO [rba_prior_auth];
-- Work assignment [CLM-240]
GRANT EXECUTE ON OBJECT::[clm].[usp_ClaimSearch] TO [rba_work_assignment];
GRANT EXECUTE ON OBJECT::[clm].[usp_AssignWork] TO [rba_work_assignment];
-- Provider inquiry [PRV-100]
GRANT EXECUTE ON OBJECT::[prv].[usp_GetProvider] TO [rba_provider_inquiry];
-- Fee schedule load [PRV-130]
GRANT EXECUTE ON OBJECT::[prv].[usp_LoadFeeSchedule] TO [rba_fee_schedules];
-- Group inquiry [GRP-100]
GRANT EXECUTE ON OBJECT::[grp].[usp_GetGroup] TO [rba_group_inquiry];
-- Group and plan setup, renewal [GRP-200, GRP-250]
GRANT EXECUTE ON OBJECT::[grp].[usp_GetGroup] TO [rba_plan_setup];
GRANT EXECUTE ON OBJECT::[grp].[usp_SaveGroup] TO [rba_plan_setup];
GRANT EXECUTE ON OBJECT::[grp].[usp_SavePlanBenefit] TO [rba_plan_setup];
GRANT EXECUTE ON OBJECT::[grp].[usp_SaveRateTier] TO [rba_plan_setup];
GRANT EXECUTE ON OBJECT::[grp].[usp_SaveStopLoss] TO [rba_plan_setup];
GRANT EXECUTE ON OBJECT::[grp].[usp_RenewPlanYear] TO [rba_plan_setup];
-- Client invoices [FIN-100]
GRANT EXECUTE ON OBJECT::[fin].[usp_GetInvoice] TO [rba_invoices];
GRANT EXECUTE ON OBJECT::[fin].[usp_BuildInvoice] TO [rba_invoices];
-- Admin fee rates [FIN-110]
GRANT EXECUTE ON OBJECT::[fin].[usp_SaveAdminFee] TO [rba_admin_fees];
-- Funding requests and receipts [FIN-200, FIN-210]
GRANT EXECUTE ON OBJECT::[fin].[usp_BuildFundingRequest] TO [rba_funding];
GRANT EXECUTE ON OBJECT::[fin].[usp_PostReceipt] TO [rba_funding];
-- G/L export [FIN-300]
GRANT EXECUTE ON OBJECT::[fin].[usp_ExportGL] TO [rba_gl_export];
-- 1099 build [PAY-400]
GRANT EXECUTE ON OBJECT::[pay].[usp_Build1099] TO [rba_1099];
-- EDI monitor, partners, resend [EDI-100, EDI-110, EDI-120]
GRANT EXECUTE ON OBJECT::[edi].[usp_GetBatch] TO [rba_edi_monitor];
GRANT EXECUTE ON OBJECT::[edi].[usp_ReworkError] TO [rba_edi_monitor];
GRANT EXECUTE ON OBJECT::[edi].[usp_SavePartner] TO [rba_edi_monitor];
GRANT EXECUTE ON OBJECT::[edi].[usp_Load834] TO [rba_edi_monitor];
GRANT EXECUTE ON OBJECT::[edi].[usp_Load837] TO [rba_edi_monitor];
GRANT EXECUTE ON OBJECT::[edi].[usp_Create835] TO [rba_edi_monitor];
-- Letter templates [ADM-110]
GRANT EXECUTE ON OBJECT::[adm].[usp_SaveLetter] TO [rba_letters];
-- Staff and family list [ADM-120]
GRANT EXECUTE ON OBJECT::[adm].[usp_GetStaffLinks] TO [rba_staff_family_list];
GRANT EXECUTE ON OBJECT::[adm].[usp_SaveStaffLink] TO [rba_staff_family_list];
-- Paid by group
GRANT SELECT ON OBJECT::[rpt].[vPaidByGroup] TO [rba_rpt_paid_by_group];
-- Funding by group
GRANT SELECT ON OBJECT::[rpt].[vFundingByGroup] TO [rba_rpt_funding];
-- Open invoices
GRANT SELECT ON OBJECT::[rpt].[vOpenInvoices] TO [rba_rpt_open_invoices];
-- Check register
GRANT SELECT ON OBJECT::[rpt].[vCheckRegister] TO [rba_rpt_check_register];
-- Stop-loss notice
GRANT SELECT ON OBJECT::[rpt].[vStopLossNotice] TO [rba_rpt_stop_loss];
-- Eligibility census
GRANT SELECT ON OBJECT::[rpt].[vEligibilityCensus] TO [rba_rpt_census];
-- Paid by provider
GRANT SELECT ON OBJECT::[rpt].[vProviderPaid] TO [rba_rpt_provider_paid];
-- Privacy and review reports
GRANT SELECT ON OBJECT::[rpt].[vBankChanges] TO [rba_rpt_privacy];
GRANT SELECT ON OBJECT::[rpt].[vPrivacyChangeLog] TO [rba_rpt_privacy];
GRANT SELECT ON OBJECT::[rpt].[vStaffFamilyList] TO [rba_rpt_privacy];
GRANT SELECT ON OBJECT::[rpt].[vDutyReview] TO [rba_rpt_privacy];
-- Report writer
GRANT SELECT ON OBJECT::[rpt].[vClaimDetail] TO [rba_report_writer];
GRANT SELECT ON OBJECT::[rpt].[vBaseClaim] TO [rba_report_writer];
GRANT SELECT ON OBJECT::[rpt].[vBaseClaimLine] TO [rba_report_writer];
GRANT SELECT ON OBJECT::[rpt].[vBaseDiagnosis] TO [rba_report_writer];
GRANT SELECT ON OBJECT::[rpt].[vBaseMember] TO [rba_report_writer];
GRANT SELECT ON OBJECT::[rpt].[vBaseGroup] TO [rba_report_writer];
GRANT SELECT ON OBJECT::[rpt].[vBaseProvider] TO [rba_report_writer];
GRANT SELECT ON OBJECT::[rpt].[vBasePayment] TO [rba_report_writer];
GRANT VIEW DEFINITION ON SCHEMA::[rpt] TO [rba_report_writer];
GRANT CREATE VIEW TO [rba_report_writer];
-- Nightly jobs and positive pay
GRANT EXECUTE ON OBJECT::[mbr].[usp_AgeOutDependents] TO [rba_svc_jobs];
GRANT EXECUTE ON OBJECT::[clm].[usp_RebuildAccumulators] TO [rba_svc_jobs];
GRANT EXECUTE ON OBJECT::[rpt].[usp_RefreshSnapshots] TO [rba_svc_jobs];
GRANT EXECUTE ON OBJECT::[pay].[usp_CreatePositivePay] TO [rba_svc_jobs];
GRANT SELECT ON OBJECT::[adm].[JobLog] TO [rba_svc_jobs];
GRANT INSERT ON OBJECT::[adm].[JobLog] TO [rba_svc_jobs];
GRANT UPDATE ON OBJECT::[adm].[JobLog] ([EndedAt], [Outcome]) TO [rba_svc_jobs];
-- EDI loader
GRANT SELECT ON OBJECT::[edi].[Raw834] TO [rba_svc_edi];
GRANT INSERT ON OBJECT::[edi].[Raw834] TO [rba_svc_edi];
GRANT SELECT ON OBJECT::[edi].[Raw837] TO [rba_svc_edi];
GRANT INSERT ON OBJECT::[edi].[Raw837] TO [rba_svc_edi];
GRANT SELECT ON OBJECT::[edi].[LoadBatch] TO [rba_svc_edi];
GRANT INSERT ON OBJECT::[edi].[LoadBatch] TO [rba_svc_edi];
GRANT SELECT ON OBJECT::[edi].[Out835] TO [rba_svc_edi];
GRANT UPDATE ON OBJECT::[edi].[Out835] ([SentAt]) TO [rba_svc_edi];
GRANT EXECUTE ON OBJECT::[edi].[usp_Load834] TO [rba_svc_edi];
GRANT EXECUTE ON OBJECT::[edi].[usp_Load837] TO [rba_svc_edi];
GRANT EXECUTE ON OBJECT::[edi].[usp_Create835] TO [rba_svc_edi];
-- Bank transmission
GRANT EXECUTE ON OBJECT::[pay].[usp_CreateAchFile] TO [rba_svc_ach];
GRANT SELECT ON OBJECT::[pay].[AchFile] ([AchFileID], [RunID], [SentAt]) TO [rba_svc_ach];
GRANT UPDATE ON OBJECT::[pay].[AchFile] ([SentAt]) TO [rba_svc_ach];
-- Member website
GRANT EXECUTE ON OBJECT::[mbr].[usp_GetMember] TO [rba_svc_portal];
GRANT EXECUTE ON OBJECT::[clm].[usp_GetClaimStatus] TO [rba_svc_portal];
GRANT EXECUTE ON OBJECT::[mbr].[usp_RequestIdCard] TO [rba_svc_portal];
-- Report server
GRANT SELECT ON OBJECT::[rpt].[vClaimLag] TO [rba_svc_reports];
GRANT SELECT ON OBJECT::[rpt].[vPaidByGroup] TO [rba_svc_reports];
GRANT SELECT ON OBJECT::[rpt].[vCheckRegister] TO [rba_svc_reports];
GRANT SELECT ON OBJECT::[rpt].[vBankRecStatus] TO [rba_svc_reports];
GRANT SELECT ON OBJECT::[rpt].[vExaminerProductivity] TO [rba_svc_reports];
GRANT SELECT ON OBJECT::[rpt].[vHighCostClaimants] TO [rba_svc_reports];
-- Stop-loss carrier
GRANT SELECT ON OBJECT::[rpt].[vStopLossNotice] TO [rba_out_stop_loss];
DENY SELECT ON OBJECT::[adm].[CodeSet] TO [rba_out_stop_loss];
DENY SELECT ON OBJECT::[dbo].[SchemaVersion] TO [rba_out_stop_loss];
-- Outside auditor
GRANT SELECT ON OBJECT::[rpt].[vAuditCheckRegister] TO [rba_out_auditor];
GRANT SELECT ON OBJECT::[rpt].[vAuditBankRec] TO [rba_out_auditor];
GRANT SELECT ON OBJECT::[rpt].[vAuditBankRequests] TO [rba_out_auditor];
GRANT SELECT ON OBJECT::[rpt].[vAuditChangeLog] TO [rba_out_auditor];
DENY SELECT ON OBJECT::[adm].[CodeSet] TO [rba_out_auditor];
DENY SELECT ON OBJECT::[dbo].[SchemaVersion] TO [rba_out_auditor];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

-- Minh's own schema. It belongs to the report writer role, not to dbo, so a view made here can
-- only show what the writer may already read. A view made in rpt could show anything in the
-- database, which is why nobody but the two admin accounts creates views in rpt from now on.
GO
CREATE SCHEMA [rptwork] AUTHORIZATION [rba_report_writer];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

/* =====================================================================================
   6. SIGN THE TWO PROCEDURES THAT BUILD THEIR SQL AS THEY RUN
   Claim search (CLM-100) and the G/L export (FIN-300) use dynamic SQL, so running the procedure is
   not enough: today they work only because everyone can read every table. Signing gives the read to
   the procedure instead of to 20 people, who could otherwise pull full SSNs into Excel.
   Appendix F supports this. Signatures have to be put back after each ClaimWright build.
   The certificate users cannot sign in. Nobody keeps the passwords; the private keys are removed.
   ===================================================================================== */


DECLARE @pw nvarchar(100) = CONVERT(nvarchar(80), CRYPT_GEN_RANDOM(24), 2) + N'x!Q7', @s nvarchar(max);
SET @s = N'CREATE CERTIFICATE [rba_sign_claim_search] ENCRYPTION BY PASSWORD = N''' + @pw + N''' WITH SUBJECT = N''RimClaims module signing: clm.usp_ClaimSearch'', EXPIRY_DATE = N''20361231'';
CREATE USER [rba_sign_claim_search] FROM CERTIFICATE [rba_sign_claim_search];
ADD SIGNATURE TO OBJECT::[clm].[usp_ClaimSearch] BY CERTIFICATE [rba_sign_claim_search] WITH PASSWORD = N''' + @pw + N''';
ALTER CERTIFICATE [rba_sign_claim_search] REMOVE PRIVATE KEY;';
EXEC (@s);
GRANT SELECT ON OBJECT::[clm].[Claim] ([ClaimID], [ClaimNo], [MemberID], [GroupNo], [ProviderID], [ServiceFrom], [ServiceTo], [ClaimStatus], [BilledAmt], [AssignedTo]) TO [rba_sign_claim_search];
GRANT SELECT ON OBJECT::[mbr].[Member] ([MemberID], [GroupNo], [LastName], [FirstName], [DOB], [SSN]) TO [rba_sign_claim_search];
GRANT SELECT ON OBJECT::[prv].[Provider] ([ProviderID], [ProviderName]) TO [rba_sign_claim_search];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

DECLARE @pw nvarchar(100) = CONVERT(nvarchar(80), CRYPT_GEN_RANDOM(24), 2) + N'x!Q7', @s nvarchar(max);
SET @s = N'CREATE CERTIFICATE [rba_sign_gl_export] ENCRYPTION BY PASSWORD = N''' + @pw + N''' WITH SUBJECT = N''RimClaims module signing: fin.usp_ExportGL'', EXPIRY_DATE = N''20361231'';
CREATE USER [rba_sign_gl_export] FROM CERTIFICATE [rba_sign_gl_export];
ADD SIGNATURE TO OBJECT::[fin].[usp_ExportGL] BY CERTIFICATE [rba_sign_gl_export] WITH PASSWORD = N''' + @pw + N''';
ALTER CERTIFICATE [rba_sign_gl_export] REMOVE PRIVATE KEY;';
EXEC (@s);
GRANT SELECT ON OBJECT::[fin].[Invoice] ([GroupNo], [BillMonth], [TotalAmt]) TO [rba_sign_gl_export];
GRANT SELECT ON OBJECT::[fin].[FundingReceipt] ([GroupNo], [ReceiptDate], [Amount]) TO [rba_sign_gl_export];
GRANT SELECT ON OBJECT::[pay].[Payment] ([GroupNo], [ClaimID], [PaidDate], [PayStatus], [Amount]) TO [rba_sign_gl_export];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

/* =====================================================================================
   7. ROW RULES
   RowRules:  Group 1000 opens only to the people in IS-07 6.1, and nobody opens or works a record
              of their own or a family member's (6.2), whatever screen or report they use.
              Works from adm.StaffMemberLink, which Martha keeps on ADM-120.
   BankRules: provider bank details can be written only by someone with the approval duty. PRV-110
              has its own Payment tab that writes them straight in, around the call-back.
   Batch work has to see every row. If it did not, the check run would leave out Group 1000 and staff
   claims without saying so, and a release would leave paid claims open to be paid again.
   ===================================================================================== */
GO
CREATE SCHEMA [rbasec] AUTHORIZATION [dbo];
GO
CREATE FUNCTION [rbasec].[fn_MemberRow] (@MemberID int, @GroupNo char(4)) RETURNS TABLE WITH SCHEMABINDING AS
RETURN SELECT 1 AS ok
WHERE USER_NAME() = N'dbo' OR IS_ROLEMEMBER(N'rba_rows_batch') = 1
   OR ((@GroupNo <> '1000' OR IS_ROLEMEMBER(N'rba_rows_plan1000_members') = 1)
       AND NOT EXISTS (SELECT 1 FROM adm.StaffMemberLink s WHERE s.LoginName = SUSER_SNAME() AND s.MemberID = @MemberID))
GO
CREATE FUNCTION [rbasec].[fn_MemberChild] (@MemberID int) RETURNS TABLE WITH SCHEMABINDING AS
RETURN SELECT 1 AS ok
WHERE USER_NAME() = N'dbo' OR IS_ROLEMEMBER(N'rba_rows_batch') = 1
   OR EXISTS (SELECT 1 FROM mbr.Member m WHERE m.MemberID = @MemberID
              AND (m.GroupNo <> '1000' OR IS_ROLEMEMBER(N'rba_rows_plan1000_members') = 1)
              AND NOT EXISTS (SELECT 1 FROM adm.StaffMemberLink s WHERE s.LoginName = SUSER_SNAME() AND s.MemberID = m.MemberID))
GO
CREATE FUNCTION [rbasec].[fn_ClaimRow] (@MemberID int, @GroupNo char(4)) RETURNS TABLE WITH SCHEMABINDING AS
RETURN SELECT 1 AS ok
WHERE USER_NAME() = N'dbo' OR IS_ROLEMEMBER(N'rba_rows_batch') = 1
   OR ((@GroupNo <> '1000' OR IS_ROLEMEMBER(N'rba_rows_plan1000_claims') = 1)
       AND NOT EXISTS (SELECT 1 FROM adm.StaffMemberLink s WHERE s.LoginName = SUSER_SNAME() AND s.MemberID = @MemberID))
GO
CREATE FUNCTION [rbasec].[fn_ClaimChild] (@ClaimID int) RETURNS TABLE WITH SCHEMABINDING AS
RETURN SELECT 1 AS ok
WHERE USER_NAME() = N'dbo' OR IS_ROLEMEMBER(N'rba_rows_batch') = 1
   OR EXISTS (SELECT 1 FROM clm.Claim c WHERE c.ClaimID = @ClaimID
              AND (c.GroupNo <> '1000' OR IS_ROLEMEMBER(N'rba_rows_plan1000_claims') = 1)
              AND NOT EXISTS (SELECT 1 FROM adm.StaffMemberLink s WHERE s.LoginName = SUSER_SNAME() AND s.MemberID = c.MemberID))
GO
-- Payments are open to accounting in full (6.3). The rule applies only to customer service, whose
-- short claim status shows payments by claim number, and to the report writer.
CREATE FUNCTION [rbasec].[fn_PaymentRow] (@ClaimID int, @GroupNo char(4)) RETURNS TABLE WITH SCHEMABINDING AS
RETURN SELECT 1 AS ok
WHERE (ISNULL(IS_ROLEMEMBER(N'rba_customer_service'), 0) = 0 AND ISNULL(IS_ROLEMEMBER(N'rba_report_writer'), 0) = 0)
   OR (@ClaimID IS NULL AND @GroupNo <> '1000')
   OR EXISTS (SELECT 1 FROM clm.Claim c WHERE c.ClaimID = @ClaimID AND c.GroupNo <> '1000'
              AND NOT EXISTS (SELECT 1 FROM adm.StaffMemberLink s WHERE s.LoginName = SUSER_SNAME() AND s.MemberID = c.MemberID))
GO
CREATE FUNCTION [rbasec].[fn_BankWrite] (@ProviderID int) RETURNS TABLE WITH SCHEMABINDING AS
RETURN SELECT 1 AS ok WHERE IS_ROLEMEMBER(N'rba_BA_bank_approval') = 1
GO
CREATE SECURITY POLICY [rbasec].[RowRules]
    ADD FILTER PREDICATE [rbasec].[fn_MemberRow]([MemberID], [GroupNo]) ON [mbr].[Member],
    ADD BLOCK  PREDICATE [rbasec].[fn_MemberRow]([MemberID], [GroupNo]) ON [mbr].[Member] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[Enrollment],
    ADD BLOCK  PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[Enrollment] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[CoordBenefit],
    ADD BLOCK  PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[CoordBenefit] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[ContactLog],
    ADD BLOCK  PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[ContactLog] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[IdCardRequest],
    ADD BLOCK  PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [mbr].[IdCardRequest] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_MemberChild]([MemberID]) ON [clm].[Accumulator],
    ADD FILTER PREDICATE [rbasec].[fn_ClaimRow]([MemberID], [GroupNo]) ON [clm].[Claim],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimRow]([MemberID], [GroupNo]) ON [clm].[Claim] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_ClaimRow]([MemberID], [GroupNo]) ON [clm].[PriorAuth],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimRow]([MemberID], [GroupNo]) ON [clm].[PriorAuth] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimLine],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimLine] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimDiagnosis],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimDiagnosis] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimNote],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimNote] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimImage],
    ADD FILTER PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimHold],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[ClaimHold] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[Appeal],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[Appeal] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[Subrogation],
    ADD BLOCK  PREDICATE [rbasec].[fn_ClaimChild]([ClaimID]) ON [clm].[Subrogation] AFTER INSERT,
    ADD FILTER PREDICATE [rbasec].[fn_PaymentRow]([ClaimID], [GroupNo]) ON [pay].[Payment]
    WITH (STATE = ON);
GO
CREATE SECURITY POLICY [rbasec].[BankRules]
    ADD BLOCK PREDICATE [rbasec].[fn_BankWrite]([ProviderID]) ON [prv].[ProviderBank] AFTER INSERT,
    ADD BLOCK PREDICATE [rbasec].[fn_BankWrite]([ProviderID]) ON [prv].[ProviderBank] AFTER UPDATE
    WITH (STATE = ON);
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

/* =====================================================================================
   8. PEOPLE, SERVICES AND OUTSIDE PARTIES
   (P) primary and (B) backup are shown where IS-07 or the work calls for it.
   ===================================================================================== */
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_CB_run_build];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_CR_run_release];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_VR_void_reissue];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_funding];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_edi_monitor];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_svc_jobs];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_svc_edi];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_svc_ach];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_svc_portal];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_svc_reports];
ALTER ROLE [rba_rows_batch] ADD MEMBER [rba_out_stop_loss];
ALTER ROLE [rba_rows_plan1000_members] ADD MEMBER [rba_rows_plan1000_claims];
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO


-- e1001  Bruce Whitfield, President
ALTER ROLE [rba_CR_run_release] ADD MEMBER [RIMROCK\e1001];   -- (B)
ALTER ROLE [rba_rpt_paid_by_group] ADD MEMBER [RIMROCK\e1001];
ALTER ROLE [rba_rpt_funding] ADD MEMBER [RIMROCK\e1001];

-- e1004  Joan Moreno, Director of Operations
CREATE USER [RIMROCK\e1004] FOR LOGIN [RIMROCK\e1004] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CO_override] ADD MEMBER [RIMROCK\e1004];   -- (B)
ALTER ROLE [rba_BA_bank_approval] ADD MEMBER [RIMROCK\e1004];   -- (B)
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1004];
ALTER ROLE [rba_plan_setup] ADD MEMBER [RIMROCK\e1004];   -- (B)
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1004];
ALTER ROLE [rba_rpt_paid_by_group] ADD MEMBER [RIMROCK\e1004];
ALTER ROLE [rba_rows_plan1000_claims] ADD MEMBER [RIMROCK\e1004];

-- e1006  Martha Greene, Office & HR Manager
ALTER ROLE [rba_RC_bank_rec] ADD MEMBER [RIMROCK\e1006];   -- (P)
ALTER ROLE [rba_staff_family_list] ADD MEMBER [RIMROCK\e1006];

-- e1007  Lori Robinson, Claims Manager
CREATE USER [RIMROCK\e1007] FOR LOGIN [RIMROCK\e1007] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CO_override] ADD MEMBER [RIMROCK\e1007];   -- (P)
ALTER ROLE [rba_work_assignment] ADD MEMBER [RIMROCK\e1007];   -- (P)
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1007];
ALTER ROLE [rba_claim_inquiry] ADD MEMBER [RIMROCK\e1007];
ALTER ROLE [rba_appeal_entry] ADD MEMBER [RIMROCK\e1007];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1007];
ALTER ROLE [rba_letters] ADD MEMBER [RIMROCK\e1007];
ALTER ROLE [rba_rpt_stop_loss] ADD MEMBER [RIMROCK\e1007];

-- e1009  Alice Williams, Controller
CREATE USER [RIMROCK\e1009] FOR LOGIN [RIMROCK\e1009] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CR_run_release] ADD MEMBER [RIMROCK\e1009];   -- (P)
ALTER ROLE [rba_gl_export] ADD MEMBER [RIMROCK\e1009];   -- (P)
ALTER ROLE [rba_1099] ADD MEMBER [RIMROCK\e1009];
ALTER ROLE [rba_rpt_paid_by_group] ADD MEMBER [RIMROCK\e1009];
ALTER ROLE [rba_rpt_funding] ADD MEMBER [RIMROCK\e1009];
ALTER ROLE [rba_rpt_open_invoices] ADD MEMBER [RIMROCK\e1009];
ALTER ROLE [rba_rpt_check_register] ADD MEMBER [RIMROCK\e1009];
ALTER ROLE [rba_rpt_provider_paid] ADD MEMBER [RIMROCK\e1009];

-- e1010  Claims Examiner III
CREATE USER [RIMROCK\e1010] FOR LOGIN [RIMROCK\e1010] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CX_adjudicate] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_CX_adjust] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_work_assignment] ADD MEMBER [RIMROCK\e1010];   -- (B)
ALTER ROLE [rba_prior_auth] ADD MEMBER [RIMROCK\e1010];
ALTER ROLE [rba_rows_plan1000_claims] ADD MEMBER [RIMROCK\e1010];

-- e1011  Accounting Specialist - Payments
CREATE USER [RIMROCK\e1011] FOR LOGIN [RIMROCK\e1011] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CB_run_build] ADD MEMBER [RIMROCK\e1011];   -- (P)
ALTER ROLE [rba_VR_void_reissue] ADD MEMBER [RIMROCK\e1011];   -- (P)
ALTER ROLE [rba_funding] ADD MEMBER [RIMROCK\e1011];   -- (B)
ALTER ROLE [rba_rpt_check_register] ADD MEMBER [RIMROCK\e1011];
ALTER ROLE [rba_rpt_funding] ADD MEMBER [RIMROCK\e1011];
ALTER ROLE [rba_rpt_provider_paid] ADD MEMBER [RIMROCK\e1011];

-- e1012  Raymond Drummond, IT Manager
--   No access from the everyday account. Uses RIMROCK\adm-e1012.

-- e1013  Eligibility Specialist
CREATE USER [RIMROCK\e1013] FOR LOGIN [RIMROCK\e1013] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_EM_enrollment] ADD MEMBER [RIMROCK\e1013];
ALTER ROLE [rba_id_cards] ADD MEMBER [RIMROCK\e1013];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1013];
ALTER ROLE [rba_rpt_census] ADD MEMBER [RIMROCK\e1013];

-- e1014  Claims Examiner III
CREATE USER [RIMROCK\e1014] FOR LOGIN [RIMROCK\e1014] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CX_adjudicate] ADD MEMBER [RIMROCK\e1014];
ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1014];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1014];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1014];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1014];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1014];
ALTER ROLE [rba_CX_adjust] ADD MEMBER [RIMROCK\e1014];
ALTER ROLE [rba_prior_auth] ADD MEMBER [RIMROCK\e1014];   -- (B)
ALTER ROLE [rba_rows_plan1000_claims] ADD MEMBER [RIMROCK\e1014];

-- e1015  Peggy Mensah, Eligibility & Billing Supervisor
CREATE USER [RIMROCK\e1015] FOR LOGIN [RIMROCK\e1015] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_EM_enrollment] ADD MEMBER [RIMROCK\e1015];
ALTER ROLE [rba_BA_bank_approval] ADD MEMBER [RIMROCK\e1015];   -- (P)
ALTER ROLE [rba_id_cards] ADD MEMBER [RIMROCK\e1015];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1015];
ALTER ROLE [rba_plan_setup] ADD MEMBER [RIMROCK\e1015];   -- (P)
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1015];
ALTER ROLE [rba_invoices] ADD MEMBER [RIMROCK\e1015];   -- (P)
ALTER ROLE [rba_admin_fees] ADD MEMBER [RIMROCK\e1015];
ALTER ROLE [rba_rpt_open_invoices] ADD MEMBER [RIMROCK\e1015];
ALTER ROLE [rba_rpt_census] ADD MEMBER [RIMROCK\e1015];
ALTER ROLE [rba_rows_plan1000_members] ADD MEMBER [RIMROCK\e1015];

-- e1017  Appeals & Subrogation Coordinator
CREATE USER [RIMROCK\e1017] FOR LOGIN [RIMROCK\e1017] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_AP_appeal_decision] ADD MEMBER [RIMROCK\e1017];
ALTER ROLE [rba_appeal_entry] ADD MEMBER [RIMROCK\e1017];
ALTER ROLE [rba_subrogation] ADD MEMBER [RIMROCK\e1017];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1017];
ALTER ROLE [rba_claim_inquiry] ADD MEMBER [RIMROCK\e1017];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1017];

-- e1018  Ama Hicks, Privacy & Compliance Officer
CREATE USER [RIMROCK\e1018] FOR LOGIN [RIMROCK\e1018] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1018];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1018];
ALTER ROLE [rba_claim_inquiry] ADD MEMBER [RIMROCK\e1018];
ALTER ROLE [rba_rpt_privacy] ADD MEMBER [RIMROCK\e1018];
ALTER ROLE [rba_rows_plan1000_claims] ADD MEMBER [RIMROCK\e1018];

-- e1019  Provider Relations Coordinator
CREATE USER [RIMROCK\e1019] FOR LOGIN [RIMROCK\e1019] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_PS_provider_setup] ADD MEMBER [RIMROCK\e1019];
ALTER ROLE [rba_BE_bank_entry] ADD MEMBER [RIMROCK\e1019];   -- (B)
ALTER ROLE [rba_rpt_provider_paid] ADD MEMBER [RIMROCK\e1019];

-- e1020  Utilization Review Nurse, RN
CREATE USER [RIMROCK\e1020] FOR LOGIN [RIMROCK\e1020] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_prior_auth] ADD MEMBER [RIMROCK\e1020];   -- (P)
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1020];
ALTER ROLE [rba_claim_inquiry] ADD MEMBER [RIMROCK\e1020];
ALTER ROLE [rba_appeal_entry] ADD MEMBER [RIMROCK\e1020];

-- e1021  Claims Examiner II
CREATE USER [RIMROCK\e1021] FOR LOGIN [RIMROCK\e1021] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CX_adjudicate] ADD MEMBER [RIMROCK\e1021];
ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1021];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1021];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1021];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1021];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1021];

-- e1022  Eligibility Specialist
CREATE USER [RIMROCK\e1022] FOR LOGIN [RIMROCK\e1022] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_EM_enrollment] ADD MEMBER [RIMROCK\e1022];
ALTER ROLE [rba_id_cards] ADD MEMBER [RIMROCK\e1022];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1022];
ALTER ROLE [rba_rpt_census] ADD MEMBER [RIMROCK\e1022];

-- e1023  Accounting Specialist - Client Funding
CREATE USER [RIMROCK\e1023] FOR LOGIN [RIMROCK\e1023] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CB_run_build] ADD MEMBER [RIMROCK\e1023];   -- (B)
ALTER ROLE [rba_VR_void_reissue] ADD MEMBER [RIMROCK\e1023];   -- (B)
ALTER ROLE [rba_funding] ADD MEMBER [RIMROCK\e1023];   -- (P)
ALTER ROLE [rba_invoices] ADD MEMBER [RIMROCK\e1023];   -- (B)
ALTER ROLE [rba_gl_export] ADD MEMBER [RIMROCK\e1023];   -- (B)
ALTER ROLE [rba_rpt_check_register] ADD MEMBER [RIMROCK\e1023];
ALTER ROLE [rba_rpt_funding] ADD MEMBER [RIMROCK\e1023];
ALTER ROLE [rba_rpt_open_invoices] ADD MEMBER [RIMROCK\e1023];

-- e1024  Claims Examiner II
CREATE USER [RIMROCK\e1024] FOR LOGIN [RIMROCK\e1024] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CX_adjudicate] ADD MEMBER [RIMROCK\e1024];
ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1024];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1024];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1024];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1024];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1024];

-- e1025  Customer Service Representative
--   Suspended: leave began 9/28/2026 and runs past 30 days (3.6). See section 13 for the return on 1/19/2027.

-- e1026  Provider Data Specialist
CREATE USER [RIMROCK\e1026] FOR LOGIN [RIMROCK\e1026] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_PS_provider_setup] ADD MEMBER [RIMROCK\e1026];
ALTER ROLE [rba_BE_bank_entry] ADD MEMBER [RIMROCK\e1026];   -- (P)
ALTER ROLE [rba_fee_schedules] ADD MEMBER [RIMROCK\e1026];

-- e1027  EDI Analyst
CREATE USER [RIMROCK\e1027] FOR LOGIN [RIMROCK\e1027] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_edi_monitor] ADD MEMBER [RIMROCK\e1027];

-- e1028  Claims Examiner I
CREATE USER [RIMROCK\e1028] FOR LOGIN [RIMROCK\e1028] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CX_adjudicate] ADD MEMBER [RIMROCK\e1028];
ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1028];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1028];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1028];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1028];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1028];

-- e1030  Customer Service Representative
CREATE USER [RIMROCK\e1030] FOR LOGIN [RIMROCK\e1030] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1030];
ALTER ROLE [rba_customer_service] ADD MEMBER [RIMROCK\e1030];
ALTER ROLE [rba_id_cards] ADD MEMBER [RIMROCK\e1030];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1030];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1030];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1030];

-- e1031  Minh Ray, Reporting Analyst
ALTER ROLE [rba_report_writer] ADD MEMBER [RIMROCK\e1031];

-- e1032  Customer Service Representative
CREATE USER [RIMROCK\e1032] FOR LOGIN [RIMROCK\e1032] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1032];
ALTER ROLE [rba_customer_service] ADD MEMBER [RIMROCK\e1032];
ALTER ROLE [rba_id_cards] ADD MEMBER [RIMROCK\e1032];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1032];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1032];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1032];

-- e1033  Claims Examiner I
CREATE USER [RIMROCK\e1033] FOR LOGIN [RIMROCK\e1033] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_CX_adjudicate] ADD MEMBER [RIMROCK\e1033];
ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1033];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1033];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1033];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1033];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1033];

-- e1035  Customer Service Representative
CREATE USER [RIMROCK\e1035] FOR LOGIN [RIMROCK\e1035] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1035];
ALTER ROLE [rba_customer_service] ADD MEMBER [RIMROCK\e1035];
ALTER ROLE [rba_id_cards] ADD MEMBER [RIMROCK\e1035];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1035];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1035];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1035];

-- e1036  Claims Examiner I (trainee)
CREATE USER [RIMROCK\e1036] FOR LOGIN [RIMROCK\e1036] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1036];
ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1036];
ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1036];
ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1036];
ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1036];

-- e1037  Claims Examiner I
--   Starts 11/30/2026. See section 13.

-- Service accounts
ALTER ROLE [rba_svc_jobs] ADD MEMBER [RIMROCK\svc_cwjobs];   -- SQL Agent job account
ALTER ROLE [rba_svc_edi] ADD MEMBER [RIMROCK\svc_edi];   -- EDI loader service
ALTER ROLE [rba_svc_ach] ADD MEMBER [RIMROCK\svc_ach];   -- Bank transmission service
ALTER ROLE [rba_svc_portal] ADD MEMBER [svc_portal];   -- Member website
ALTER ROLE [rba_svc_reports] ADD MEMBER [RIMROCK\svc_ssrs];   -- Report server

-- Outside parties
CREATE USER [audit_htr] FOR LOGIN [audit_htr] WITH DEFAULT_SCHEMA = [dbo];
ALTER ROLE [rba_out_stop_loss] ADD MEMBER [sl_gpre];   -- Great Plains Re, stop-loss carrier. Contract GPR-2024-118, through 12/31/2027
ALTER ROLE [rba_out_auditor] ADD MEMBER [audit_htr];   -- Haugen Tollefson & Reed CPAs, independent auditor. Exhibit C-4.1, 11/30/2026 to 12/18/2026
REVOKE CONNECT FROM [cw_support];   -- ClaimWright support desk. 3.4: off unless a ticket is open
GO
IF @@ERROR <> 0 OR @@TRANCOUNT <> 1
BEGIN
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED. The step above failed and everything was rolled back. The database is as it was. Send the first red message to the DBA. ***', 16, 1);
    SET NOEXEC ON;
END
GO

/* =====================================================================================
   9. CHECK THE RESULT AGAINST THE SPECIFICATION, THEN COMMIT
   Compares every user, role member and permission in the database with the workbook, both ways.
   One difference, or one person holding two duties that IS-07 section 4 says never go together,
   and the whole change is rolled back.
   ===================================================================================== */
CREATE TABLE #XUser (Name sysname COLLATE DATABASE_DEFAULT);
CREATE TABLE #XMember (RoleName sysname COLLATE DATABASE_DEFAULT, Member sysname COLLATE DATABASE_DEFAULT);
CREATE TABLE #XPerm (Grantee sysname COLLATE DATABASE_DEFAULT, Permission nvarchar(60) COLLATE DATABASE_DEFAULT, StateDesc nvarchar(30) COLLATE DATABASE_DEFAULT, Securable nvarchar(300) COLLATE DATABASE_DEFAULT);
CREATE TABLE #Role (RoleName sysname COLLATE DATABASE_DEFAULT, Title nvarchar(100) COLLATE DATABASE_DEFAULT, Duty varchar(2) COLLATE DATABASE_DEFAULT, Lvl varchar(20) COLLATE DATABASE_DEFAULT);
CREATE TABLE #Never (A varchar(2) COLLATE DATABASE_DEFAULT, B varchar(2) COLLATE DATABASE_DEFAULT);
INSERT #XUser VALUES
    (N'RIMROCK\e1001'), (N'RIMROCK\e1004'), (N'RIMROCK\e1006'),
    (N'RIMROCK\e1007'), (N'RIMROCK\e1009'), (N'RIMROCK\e1010'),
    (N'RIMROCK\e1011'), (N'RIMROCK\e1013'), (N'RIMROCK\e1014'),
    (N'RIMROCK\e1015'), (N'RIMROCK\e1017'), (N'RIMROCK\e1018'),
    (N'RIMROCK\e1019'), (N'RIMROCK\e1020'), (N'RIMROCK\e1021'),
    (N'RIMROCK\e1022'), (N'RIMROCK\e1023'), (N'RIMROCK\e1024'),
    (N'RIMROCK\e1026'), (N'RIMROCK\e1027'), (N'RIMROCK\e1028'),
    (N'RIMROCK\e1030'), (N'RIMROCK\e1031'), (N'RIMROCK\e1032'),
    (N'RIMROCK\e1033'), (N'RIMROCK\e1035'), (N'RIMROCK\e1036'),
    (N'RIMROCK\svc_cwjobs'), (N'RIMROCK\svc_edi'), (N'RIMROCK\svc_ach'),
    (N'svc_portal'), (N'RIMROCK\svc_ssrs'), (N'sl_gpre'),
    (N'audit_htr'), (N'cw_support'), (N'rba_sign_claim_search'),
    (N'rba_sign_gl_export');

INSERT #XMember VALUES
    (N'rba_CR_run_release', N'RIMROCK\e1001'), (N'rba_rpt_paid_by_group', N'RIMROCK\e1001'),
    (N'rba_rpt_funding', N'RIMROCK\e1001'), (N'rba_CO_override', N'RIMROCK\e1004'),
    (N'rba_BA_bank_approval', N'RIMROCK\e1004'), (N'rba_claim_search', N'RIMROCK\e1004'),
    (N'rba_plan_setup', N'RIMROCK\e1004'), (N'rba_group_inquiry', N'RIMROCK\e1004'),
    (N'rba_rpt_paid_by_group', N'RIMROCK\e1004'), (N'rba_rows_plan1000_claims', N'RIMROCK\e1004'),
    (N'rba_RC_bank_rec', N'RIMROCK\e1006'), (N'rba_staff_family_list', N'RIMROCK\e1006'),
    (N'rba_CO_override', N'RIMROCK\e1007'), (N'rba_work_assignment', N'RIMROCK\e1007'),
    (N'rba_claim_search', N'RIMROCK\e1007'), (N'rba_claim_inquiry', N'RIMROCK\e1007'),
    (N'rba_appeal_entry', N'RIMROCK\e1007'), (N'rba_member_inquiry', N'RIMROCK\e1007'),
    (N'rba_letters', N'RIMROCK\e1007'), (N'rba_rpt_stop_loss', N'RIMROCK\e1007'),
    (N'rba_CR_run_release', N'RIMROCK\e1009'), (N'rba_gl_export', N'RIMROCK\e1009'),
    (N'rba_1099', N'RIMROCK\e1009'), (N'rba_rpt_paid_by_group', N'RIMROCK\e1009'),
    (N'rba_rpt_funding', N'RIMROCK\e1009'), (N'rba_rpt_open_invoices', N'RIMROCK\e1009'),
    (N'rba_rpt_check_register', N'RIMROCK\e1009'), (N'rba_rpt_provider_paid', N'RIMROCK\e1009'),
    (N'rba_CX_adjudicate', N'RIMROCK\e1010'), (N'rba_claim_entry', N'RIMROCK\e1010'),
    (N'rba_claim_search', N'RIMROCK\e1010'), (N'rba_member_inquiry', N'RIMROCK\e1010'),
    (N'rba_provider_inquiry', N'RIMROCK\e1010'), (N'rba_group_inquiry', N'RIMROCK\e1010'),
    (N'rba_CX_adjust', N'RIMROCK\e1010'), (N'rba_work_assignment', N'RIMROCK\e1010'),
    (N'rba_prior_auth', N'RIMROCK\e1010'), (N'rba_rows_plan1000_claims', N'RIMROCK\e1010'),
    (N'rba_CB_run_build', N'RIMROCK\e1011'), (N'rba_VR_void_reissue', N'RIMROCK\e1011'),
    (N'rba_funding', N'RIMROCK\e1011'), (N'rba_rpt_check_register', N'RIMROCK\e1011'),
    (N'rba_rpt_funding', N'RIMROCK\e1011'), (N'rba_rpt_provider_paid', N'RIMROCK\e1011'),
    (N'rba_EM_enrollment', N'RIMROCK\e1013'), (N'rba_id_cards', N'RIMROCK\e1013'),
    (N'rba_claim_search', N'RIMROCK\e1013'), (N'rba_rpt_census', N'RIMROCK\e1013'),
    (N'rba_CX_adjudicate', N'RIMROCK\e1014'), (N'rba_claim_entry', N'RIMROCK\e1014'),
    (N'rba_claim_search', N'RIMROCK\e1014'), (N'rba_member_inquiry', N'RIMROCK\e1014'),
    (N'rba_provider_inquiry', N'RIMROCK\e1014'), (N'rba_group_inquiry', N'RIMROCK\e1014'),
    (N'rba_CX_adjust', N'RIMROCK\e1014'), (N'rba_prior_auth', N'RIMROCK\e1014'),
    (N'rba_rows_plan1000_claims', N'RIMROCK\e1014'), (N'rba_EM_enrollment', N'RIMROCK\e1015'),
    (N'rba_BA_bank_approval', N'RIMROCK\e1015'), (N'rba_id_cards', N'RIMROCK\e1015'),
    (N'rba_claim_search', N'RIMROCK\e1015'), (N'rba_plan_setup', N'RIMROCK\e1015'),
    (N'rba_group_inquiry', N'RIMROCK\e1015'), (N'rba_invoices', N'RIMROCK\e1015'),
    (N'rba_admin_fees', N'RIMROCK\e1015'), (N'rba_rpt_open_invoices', N'RIMROCK\e1015'),
    (N'rba_rpt_census', N'RIMROCK\e1015'), (N'rba_rows_plan1000_members', N'RIMROCK\e1015'),
    (N'rba_AP_appeal_decision', N'RIMROCK\e1017'), (N'rba_appeal_entry', N'RIMROCK\e1017'),
    (N'rba_subrogation', N'RIMROCK\e1017'), (N'rba_claim_search', N'RIMROCK\e1017'),
    (N'rba_claim_inquiry', N'RIMROCK\e1017'), (N'rba_member_inquiry', N'RIMROCK\e1017'),
    (N'rba_member_inquiry', N'RIMROCK\e1018'), (N'rba_claim_search', N'RIMROCK\e1018'),
    (N'rba_claim_inquiry', N'RIMROCK\e1018'), (N'rba_rpt_privacy', N'RIMROCK\e1018'),
    (N'rba_rows_plan1000_claims', N'RIMROCK\e1018'), (N'rba_PS_provider_setup', N'RIMROCK\e1019'),
    (N'rba_BE_bank_entry', N'RIMROCK\e1019'), (N'rba_rpt_provider_paid', N'RIMROCK\e1019'),
    (N'rba_prior_auth', N'RIMROCK\e1020'), (N'rba_claim_search', N'RIMROCK\e1020'),
    (N'rba_claim_inquiry', N'RIMROCK\e1020'), (N'rba_appeal_entry', N'RIMROCK\e1020'),
    (N'rba_CX_adjudicate', N'RIMROCK\e1021'), (N'rba_claim_entry', N'RIMROCK\e1021'),
    (N'rba_claim_search', N'RIMROCK\e1021'), (N'rba_member_inquiry', N'RIMROCK\e1021'),
    (N'rba_provider_inquiry', N'RIMROCK\e1021'), (N'rba_group_inquiry', N'RIMROCK\e1021'),
    (N'rba_EM_enrollment', N'RIMROCK\e1022'), (N'rba_id_cards', N'RIMROCK\e1022'),
    (N'rba_claim_search', N'RIMROCK\e1022'), (N'rba_rpt_census', N'RIMROCK\e1022'),
    (N'rba_CB_run_build', N'RIMROCK\e1023'), (N'rba_VR_void_reissue', N'RIMROCK\e1023'),
    (N'rba_funding', N'RIMROCK\e1023'), (N'rba_invoices', N'RIMROCK\e1023'),
    (N'rba_gl_export', N'RIMROCK\e1023'), (N'rba_rpt_check_register', N'RIMROCK\e1023'),
    (N'rba_rpt_funding', N'RIMROCK\e1023'), (N'rba_rpt_open_invoices', N'RIMROCK\e1023'),
    (N'rba_CX_adjudicate', N'RIMROCK\e1024'), (N'rba_claim_entry', N'RIMROCK\e1024'),
    (N'rba_claim_search', N'RIMROCK\e1024'), (N'rba_member_inquiry', N'RIMROCK\e1024'),
    (N'rba_provider_inquiry', N'RIMROCK\e1024'), (N'rba_group_inquiry', N'RIMROCK\e1024'),
    (N'rba_PS_provider_setup', N'RIMROCK\e1026'), (N'rba_BE_bank_entry', N'RIMROCK\e1026'),
    (N'rba_fee_schedules', N'RIMROCK\e1026'), (N'rba_edi_monitor', N'RIMROCK\e1027'),
    (N'rba_CX_adjudicate', N'RIMROCK\e1028'), (N'rba_claim_entry', N'RIMROCK\e1028'),
    (N'rba_claim_search', N'RIMROCK\e1028'), (N'rba_member_inquiry', N'RIMROCK\e1028'),
    (N'rba_provider_inquiry', N'RIMROCK\e1028'), (N'rba_group_inquiry', N'RIMROCK\e1028'),
    (N'rba_member_inquiry', N'RIMROCK\e1030'), (N'rba_customer_service', N'RIMROCK\e1030'),
    (N'rba_id_cards', N'RIMROCK\e1030'), (N'rba_claim_search', N'RIMROCK\e1030'),
    (N'rba_provider_inquiry', N'RIMROCK\e1030'), (N'rba_group_inquiry', N'RIMROCK\e1030'),
    (N'rba_report_writer', N'RIMROCK\e1031'), (N'rba_member_inquiry', N'RIMROCK\e1032'),
    (N'rba_customer_service', N'RIMROCK\e1032'), (N'rba_id_cards', N'RIMROCK\e1032'),
    (N'rba_claim_search', N'RIMROCK\e1032'), (N'rba_provider_inquiry', N'RIMROCK\e1032'),
    (N'rba_group_inquiry', N'RIMROCK\e1032'), (N'rba_CX_adjudicate', N'RIMROCK\e1033'),
    (N'rba_claim_entry', N'RIMROCK\e1033'), (N'rba_claim_search', N'RIMROCK\e1033'),
    (N'rba_member_inquiry', N'RIMROCK\e1033'), (N'rba_provider_inquiry', N'RIMROCK\e1033'),
    (N'rba_group_inquiry', N'RIMROCK\e1033'), (N'rba_member_inquiry', N'RIMROCK\e1035'),
    (N'rba_customer_service', N'RIMROCK\e1035'), (N'rba_id_cards', N'RIMROCK\e1035'),
    (N'rba_claim_search', N'RIMROCK\e1035'), (N'rba_provider_inquiry', N'RIMROCK\e1035'),
    (N'rba_group_inquiry', N'RIMROCK\e1035'), (N'rba_claim_entry', N'RIMROCK\e1036'),
    (N'rba_claim_search', N'RIMROCK\e1036'), (N'rba_member_inquiry', N'RIMROCK\e1036'),
    (N'rba_provider_inquiry', N'RIMROCK\e1036'), (N'rba_group_inquiry', N'RIMROCK\e1036'),
    (N'rba_svc_jobs', N'RIMROCK\svc_cwjobs'), (N'rba_svc_edi', N'RIMROCK\svc_edi'),
    (N'rba_svc_ach', N'RIMROCK\svc_ach'), (N'rba_svc_portal', N'svc_portal'),
    (N'rba_svc_reports', N'RIMROCK\svc_ssrs'), (N'rba_out_stop_loss', N'sl_gpre'),
    (N'rba_out_auditor', N'audit_htr'), (N'rba_rows_batch', N'rba_CB_run_build'),
    (N'rba_rows_batch', N'rba_CR_run_release'), (N'rba_rows_batch', N'rba_VR_void_reissue'),
    (N'rba_rows_batch', N'rba_funding'), (N'rba_rows_batch', N'rba_edi_monitor'),
    (N'rba_rows_batch', N'rba_svc_jobs'), (N'rba_rows_batch', N'rba_svc_edi'),
    (N'rba_rows_batch', N'rba_svc_ach'), (N'rba_rows_batch', N'rba_svc_portal'),
    (N'rba_rows_batch', N'rba_svc_reports'), (N'rba_rows_batch', N'rba_out_stop_loss'),
    (N'rba_rows_plan1000_members', N'rba_rows_plan1000_claims');

INSERT #XPerm VALUES
    (N'rba_PS_provider_setup', N'EXECUTE', N'GRANT', N'prv.usp_GetProvider'), (N'rba_PS_provider_setup', N'EXECUTE', N'GRANT', N'prv.usp_SaveProvider'),
    (N'rba_PS_provider_setup', N'EXECUTE', N'GRANT', N'prv.usp_SaveLocation'), (N'rba_PS_provider_setup', N'EXECUTE', N'GRANT', N'prv.usp_TermProvider'),
    (N'rba_PS_provider_setup', N'EXECUTE', N'GRANT', N'prv.usp_SaveW9'), (N'rba_BE_bank_entry', N'EXECUTE', N'GRANT', N'prv.usp_GetProvider'),
    (N'rba_BE_bank_entry', N'EXECUTE', N'GRANT', N'prv.usp_SubmitBankChange'), (N'rba_BA_bank_approval', N'EXECUTE', N'GRANT', N'prv.usp_GetBankChangeQueue'),
    (N'rba_BA_bank_approval', N'EXECUTE', N'GRANT', N'prv.usp_ApproveBankChange'), (N'rba_BA_bank_approval', N'EXECUTE', N'GRANT', N'prv.usp_RejectBankChange'),
    (N'rba_BA_bank_approval', N'EXECUTE', N'GRANT', N'prv.usp_GetProvider'), (N'rba_EM_enrollment', N'EXECUTE', N'GRANT', N'mbr.usp_GetMemberFull'),
    (N'rba_EM_enrollment', N'EXECUTE', N'GRANT', N'mbr.usp_SaveMember'), (N'rba_EM_enrollment', N'EXECUTE', N'GRANT', N'mbr.usp_SaveEnrollment'),
    (N'rba_EM_enrollment', N'EXECUTE', N'GRANT', N'mbr.usp_SaveCOB'), (N'rba_EM_enrollment', N'EXECUTE', N'GRANT', N'mbr.usp_TermMember'),
    (N'rba_CX_adjudicate', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'), (N'rba_CX_adjudicate', N'EXECUTE', N'GRANT', N'clm.usp_GetDiagnosis'),
    (N'rba_CX_adjudicate', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimNotes'), (N'rba_CX_adjudicate', N'EXECUTE', N'GRANT', N'clm.usp_AdjudicateClaim'),
    (N'rba_CX_adjudicate', N'EXECUTE', N'GRANT', N'clm.usp_PendClaim'), (N'rba_CX_adjudicate', N'EXECUTE', N'GRANT', N'clm.usp_AddNote'),
    (N'rba_CX_adjust', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'), (N'rba_CX_adjust', N'EXECUTE', N'GRANT', N'clm.usp_AdjustClaim'),
    (N'rba_CX_adjust', N'EXECUTE', N'GRANT', N'clm.usp_ReleaseHold'), (N'rba_CO_override', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'),
    (N'rba_CO_override', N'EXECUTE', N'GRANT', N'clm.usp_GetDiagnosis'), (N'rba_CO_override', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimNotes'),
    (N'rba_CO_override', N'EXECUTE', N'GRANT', N'clm.usp_OverrideClaim'), (N'rba_AP_appeal_decision', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'),
    (N'rba_AP_appeal_decision', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimNotes'), (N'rba_AP_appeal_decision', N'EXECUTE', N'GRANT', N'clm.usp_GetDiagnosis'),
    (N'rba_AP_appeal_decision', N'EXECUTE', N'GRANT', N'clm.usp_DecideAppeal'), (N'rba_CB_run_build', N'EXECUTE', N'GRANT', N'pay.usp_GetCheckRun'),
    (N'rba_CB_run_build', N'EXECUTE', N'GRANT', N'pay.usp_BuildCheckRun'), (N'rba_CB_run_build', N'EXECUTE', N'GRANT', N'pay.usp_EditCheckRun'),
    (N'rba_CR_run_release', N'EXECUTE', N'GRANT', N'pay.usp_GetCheckRun'), (N'rba_CR_run_release', N'EXECUTE', N'GRANT', N'pay.usp_ReleaseCheckRun'),
    (N'rba_VR_void_reissue', N'EXECUTE', N'GRANT', N'pay.usp_GetCheckRun'), (N'rba_VR_void_reissue', N'EXECUTE', N'GRANT', N'pay.usp_VoidPayment'),
    (N'rba_VR_void_reissue', N'EXECUTE', N'GRANT', N'pay.usp_ReissuePayment'), (N'rba_RC_bank_rec', N'EXECUTE', N'GRANT', N'pay.usp_GetBankRec'),
    (N'rba_RC_bank_rec', N'EXECUTE', N'GRANT', N'pay.usp_ReconcileBank'), (N'rba_member_inquiry', N'EXECUTE', N'GRANT', N'mbr.usp_GetMember'),
    (N'rba_member_inquiry', N'EXECUTE', N'GRANT', N'mbr.usp_GetContactLog'), (N'rba_customer_service', N'EXECUTE', N'GRANT', N'mbr.usp_GetMember'),
    (N'rba_customer_service', N'EXECUTE', N'GRANT', N'mbr.usp_LogContact'), (N'rba_customer_service', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimStatus'),
    (N'rba_id_cards', N'EXECUTE', N'GRANT', N'mbr.usp_GetMember'), (N'rba_id_cards', N'EXECUTE', N'GRANT', N'mbr.usp_RequestIdCard'),
    (N'rba_claim_search', N'EXECUTE', N'GRANT', N'clm.usp_ClaimSearch'), (N'rba_claim_inquiry', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'),
    (N'rba_claim_inquiry', N'EXECUTE', N'GRANT', N'clm.usp_GetDiagnosis'), (N'rba_claim_inquiry', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimNotes'),
    (N'rba_claim_inquiry', N'EXECUTE', N'GRANT', N'clm.usp_GetImage'), (N'rba_claim_entry', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'),
    (N'rba_claim_entry', N'EXECUTE', N'GRANT', N'clm.usp_GetDiagnosis'), (N'rba_claim_entry', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimNotes'),
    (N'rba_claim_entry', N'EXECUTE', N'GRANT', N'clm.usp_GetImage'), (N'rba_claim_entry', N'EXECUTE', N'GRANT', N'clm.usp_SaveClaim'),
    (N'rba_claim_entry', N'EXECUTE', N'GRANT', N'clm.usp_AddNote'), (N'rba_claim_entry', N'EXECUTE', N'GRANT', N'clm.usp_PendClaim'),
    (N'rba_appeal_entry', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'), (N'rba_appeal_entry', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimNotes'),
    (N'rba_appeal_entry', N'EXECUTE', N'GRANT', N'clm.usp_SaveAppeal'), (N'rba_appeal_entry', N'EXECUTE', N'GRANT', N'clm.usp_AddNote'),
    (N'rba_subrogation', N'EXECUTE', N'GRANT', N'clm.usp_GetClaim'), (N'rba_subrogation', N'EXECUTE', N'GRANT', N'clm.usp_SaveSubro'),
    (N'rba_prior_auth', N'EXECUTE', N'GRANT', N'clm.usp_GetPriorAuth'), (N'rba_prior_auth', N'EXECUTE', N'GRANT', N'mbr.usp_GetMember'),
    (N'rba_prior_auth', N'EXECUTE', N'GRANT', N'clm.usp_SavePriorAuth'), (N'rba_work_assignment', N'EXECUTE', N'GRANT', N'clm.usp_ClaimSearch'),
    (N'rba_work_assignment', N'EXECUTE', N'GRANT', N'clm.usp_AssignWork'), (N'rba_provider_inquiry', N'EXECUTE', N'GRANT', N'prv.usp_GetProvider'),
    (N'rba_fee_schedules', N'EXECUTE', N'GRANT', N'prv.usp_LoadFeeSchedule'), (N'rba_group_inquiry', N'EXECUTE', N'GRANT', N'grp.usp_GetGroup'),
    (N'rba_plan_setup', N'EXECUTE', N'GRANT', N'grp.usp_GetGroup'), (N'rba_plan_setup', N'EXECUTE', N'GRANT', N'grp.usp_SaveGroup'),
    (N'rba_plan_setup', N'EXECUTE', N'GRANT', N'grp.usp_SavePlanBenefit'), (N'rba_plan_setup', N'EXECUTE', N'GRANT', N'grp.usp_SaveRateTier'),
    (N'rba_plan_setup', N'EXECUTE', N'GRANT', N'grp.usp_SaveStopLoss'), (N'rba_plan_setup', N'EXECUTE', N'GRANT', N'grp.usp_RenewPlanYear'),
    (N'rba_invoices', N'EXECUTE', N'GRANT', N'fin.usp_GetInvoice'), (N'rba_invoices', N'EXECUTE', N'GRANT', N'fin.usp_BuildInvoice'),
    (N'rba_admin_fees', N'EXECUTE', N'GRANT', N'fin.usp_SaveAdminFee'), (N'rba_funding', N'EXECUTE', N'GRANT', N'fin.usp_BuildFundingRequest'),
    (N'rba_funding', N'EXECUTE', N'GRANT', N'fin.usp_PostReceipt'), (N'rba_gl_export', N'EXECUTE', N'GRANT', N'fin.usp_ExportGL'),
    (N'rba_1099', N'EXECUTE', N'GRANT', N'pay.usp_Build1099'), (N'rba_edi_monitor', N'EXECUTE', N'GRANT', N'edi.usp_GetBatch'),
    (N'rba_edi_monitor', N'EXECUTE', N'GRANT', N'edi.usp_ReworkError'), (N'rba_edi_monitor', N'EXECUTE', N'GRANT', N'edi.usp_SavePartner'),
    (N'rba_edi_monitor', N'EXECUTE', N'GRANT', N'edi.usp_Load834'), (N'rba_edi_monitor', N'EXECUTE', N'GRANT', N'edi.usp_Load837'),
    (N'rba_edi_monitor', N'EXECUTE', N'GRANT', N'edi.usp_Create835'), (N'rba_letters', N'EXECUTE', N'GRANT', N'adm.usp_SaveLetter'),
    (N'rba_staff_family_list', N'EXECUTE', N'GRANT', N'adm.usp_GetStaffLinks'), (N'rba_staff_family_list', N'EXECUTE', N'GRANT', N'adm.usp_SaveStaffLink'),
    (N'rba_rpt_paid_by_group', N'SELECT', N'GRANT', N'rpt.vPaidByGroup'), (N'rba_rpt_funding', N'SELECT', N'GRANT', N'rpt.vFundingByGroup'),
    (N'rba_rpt_open_invoices', N'SELECT', N'GRANT', N'rpt.vOpenInvoices'), (N'rba_rpt_check_register', N'SELECT', N'GRANT', N'rpt.vCheckRegister'),
    (N'rba_rpt_stop_loss', N'SELECT', N'GRANT', N'rpt.vStopLossNotice'), (N'rba_rpt_census', N'SELECT', N'GRANT', N'rpt.vEligibilityCensus'),
    (N'rba_rpt_provider_paid', N'SELECT', N'GRANT', N'rpt.vProviderPaid'), (N'rba_rpt_privacy', N'SELECT', N'GRANT', N'rpt.vBankChanges'),
    (N'rba_rpt_privacy', N'SELECT', N'GRANT', N'rpt.vPrivacyChangeLog'), (N'rba_rpt_privacy', N'SELECT', N'GRANT', N'rpt.vStaffFamilyList'),
    (N'rba_rpt_privacy', N'SELECT', N'GRANT', N'rpt.vDutyReview'), (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vClaimDetail'),
    (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vBaseClaim'), (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vBaseClaimLine'),
    (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vBaseDiagnosis'), (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vBaseMember'),
    (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vBaseGroup'), (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vBaseProvider'),
    (N'rba_report_writer', N'SELECT', N'GRANT', N'rpt.vBasePayment'), (N'rba_report_writer', N'VIEW DEFINITION', N'GRANT', N'SCHEMA::rpt'),
    (N'rba_report_writer', N'CREATE VIEW', N'GRANT', N'DATABASE'), (N'rba_svc_jobs', N'EXECUTE', N'GRANT', N'mbr.usp_AgeOutDependents'),
    (N'rba_svc_jobs', N'EXECUTE', N'GRANT', N'clm.usp_RebuildAccumulators'), (N'rba_svc_jobs', N'EXECUTE', N'GRANT', N'rpt.usp_RefreshSnapshots'),
    (N'rba_svc_jobs', N'EXECUTE', N'GRANT', N'pay.usp_CreatePositivePay'), (N'rba_svc_jobs', N'SELECT', N'GRANT', N'adm.JobLog'),
    (N'rba_svc_jobs', N'INSERT', N'GRANT', N'adm.JobLog'), (N'rba_svc_jobs', N'UPDATE', N'GRANT', N'adm.JobLog(EndedAt)'),
    (N'rba_svc_jobs', N'UPDATE', N'GRANT', N'adm.JobLog(Outcome)'), (N'rba_svc_edi', N'SELECT', N'GRANT', N'edi.Raw834'),
    (N'rba_svc_edi', N'INSERT', N'GRANT', N'edi.Raw834'), (N'rba_svc_edi', N'SELECT', N'GRANT', N'edi.Raw837'),
    (N'rba_svc_edi', N'INSERT', N'GRANT', N'edi.Raw837'), (N'rba_svc_edi', N'SELECT', N'GRANT', N'edi.LoadBatch'),
    (N'rba_svc_edi', N'INSERT', N'GRANT', N'edi.LoadBatch'), (N'rba_svc_edi', N'SELECT', N'GRANT', N'edi.Out835'),
    (N'rba_svc_edi', N'UPDATE', N'GRANT', N'edi.Out835(SentAt)'), (N'rba_svc_edi', N'EXECUTE', N'GRANT', N'edi.usp_Load834'),
    (N'rba_svc_edi', N'EXECUTE', N'GRANT', N'edi.usp_Load837'), (N'rba_svc_edi', N'EXECUTE', N'GRANT', N'edi.usp_Create835'),
    (N'rba_svc_ach', N'EXECUTE', N'GRANT', N'pay.usp_CreateAchFile'), (N'rba_svc_ach', N'SELECT', N'GRANT', N'pay.AchFile(AchFileID)'),
    (N'rba_svc_ach', N'SELECT', N'GRANT', N'pay.AchFile(RunID)'), (N'rba_svc_ach', N'SELECT', N'GRANT', N'pay.AchFile(SentAt)'),
    (N'rba_svc_ach', N'UPDATE', N'GRANT', N'pay.AchFile(SentAt)'), (N'rba_svc_portal', N'EXECUTE', N'GRANT', N'mbr.usp_GetMember'),
    (N'rba_svc_portal', N'EXECUTE', N'GRANT', N'clm.usp_GetClaimStatus'), (N'rba_svc_portal', N'EXECUTE', N'GRANT', N'mbr.usp_RequestIdCard'),
    (N'rba_svc_reports', N'SELECT', N'GRANT', N'rpt.vClaimLag'), (N'rba_svc_reports', N'SELECT', N'GRANT', N'rpt.vPaidByGroup'),
    (N'rba_svc_reports', N'SELECT', N'GRANT', N'rpt.vCheckRegister'), (N'rba_svc_reports', N'SELECT', N'GRANT', N'rpt.vBankRecStatus'),
    (N'rba_svc_reports', N'SELECT', N'GRANT', N'rpt.vExaminerProductivity'), (N'rba_svc_reports', N'SELECT', N'GRANT', N'rpt.vHighCostClaimants'),
    (N'rba_out_stop_loss', N'SELECT', N'GRANT', N'rpt.vStopLossNotice'), (N'rba_out_stop_loss', N'SELECT', N'DENY', N'adm.CodeSet'),
    (N'rba_out_stop_loss', N'SELECT', N'DENY', N'dbo.SchemaVersion'), (N'rba_out_auditor', N'SELECT', N'GRANT', N'rpt.vAuditCheckRegister'),
    (N'rba_out_auditor', N'SELECT', N'GRANT', N'rpt.vAuditBankRec'), (N'rba_out_auditor', N'SELECT', N'GRANT', N'rpt.vAuditBankRequests'),
    (N'rba_out_auditor', N'SELECT', N'GRANT', N'rpt.vAuditChangeLog'), (N'rba_out_auditor', N'SELECT', N'DENY', N'adm.CodeSet'),
    (N'rba_out_auditor', N'SELECT', N'DENY', N'dbo.SchemaVersion'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(ClaimID)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(ClaimNo)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(MemberID)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(GroupNo)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(ProviderID)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(ServiceFrom)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(ServiceTo)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(ClaimStatus)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(BilledAmt)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'clm.Claim(AssignedTo)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'mbr.Member(MemberID)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'mbr.Member(GroupNo)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'mbr.Member(LastName)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'mbr.Member(FirstName)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'mbr.Member(DOB)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'mbr.Member(SSN)'), (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'prv.Provider(ProviderID)'),
    (N'rba_sign_claim_search', N'SELECT', N'GRANT', N'prv.Provider(ProviderName)'), (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'fin.Invoice(GroupNo)'),
    (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'fin.Invoice(BillMonth)'), (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'fin.Invoice(TotalAmt)'),
    (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'fin.FundingReceipt(GroupNo)'), (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'fin.FundingReceipt(ReceiptDate)'),
    (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'fin.FundingReceipt(Amount)'), (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'pay.Payment(GroupNo)'),
    (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'pay.Payment(ClaimID)'), (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'pay.Payment(PaidDate)'),
    (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'pay.Payment(PayStatus)'), (N'rba_sign_gl_export', N'SELECT', N'GRANT', N'pay.Payment(Amount)'),
    (N'public', N'SELECT', N'GRANT', N'adm.CodeSet'), (N'public', N'SELECT', N'GRANT', N'dbo.SchemaVersion'),
    (N'RIMROCK\e1001', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1004', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1006', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1007', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1009', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1010', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1011', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1013', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1014', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1015', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1017', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1018', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1019', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1020', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1021', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1022', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1023', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1024', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1026', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1027', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1028', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1030', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1031', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1032', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1033', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\e1035', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\e1036', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\svc_cwjobs', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'RIMROCK\svc_edi', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\svc_ach', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'svc_portal', N'CONNECT', N'GRANT', N'DATABASE'), (N'RIMROCK\svc_ssrs', N'CONNECT', N'GRANT', N'DATABASE'),
    (N'sl_gpre', N'CONNECT', N'GRANT', N'DATABASE'), (N'audit_htr', N'CONNECT', N'GRANT', N'DATABASE');

INSERT #Role VALUES
    (N'rba_PS_provider_setup', N'Provider setup', N'PS', N'Change'),
    (N'rba_BE_bank_entry', N'Bank detail entry', N'BE', N'Enter'),
    (N'rba_BA_bank_approval', N'Bank detail approval', N'BA', N'Approve'),
    (N'rba_EM_enrollment', N'Enrollment maintenance', N'EM', N'Change'),
    (N'rba_CX_adjudicate', N'Claim examination', N'CX', N'Approve'),
    (N'rba_CX_adjust', N'Claim examination: adjustments and holds', N'CX', N'Approve'),
    (N'rba_CO_override', N'Claim override', N'CO', N'Approve'),
    (N'rba_AP_appeal_decision', N'Appeal decision', N'AP', N'Approve'),
    (N'rba_CB_run_build', N'Check run build', N'CB', N'Change'),
    (N'rba_CR_run_release', N'Check run release', N'CR', N'Approve'),
    (N'rba_VR_void_reissue', N'Void and reissue', N'VR', N'Change'),
    (N'rba_RC_bank_rec', N'Bank reconciliation', N'RC', N'Change'),
    (N'rba_member_inquiry', N'Member inquiry', N'', N'Read'),
    (N'rba_customer_service', N'Call log and short claim status', N'', N'Enter'),
    (N'rba_id_cards', N'ID card requests', N'', N'Enter'),
    (N'rba_claim_search', N'Claim search', N'', N'Read'),
    (N'rba_claim_inquiry', N'Claim inquiry (read only)', N'', N'Read'),
    (N'rba_claim_entry', N'Claim entry, notes and pends', N'', N'Enter'),
    (N'rba_appeal_entry', N'Appeal entry and claim notes', N'', N'Enter'),
    (N'rba_subrogation', N'Subrogation', N'', N'Change'),
    (N'rba_prior_auth', N'Prior authorization', N'', N'Change'),
    (N'rba_work_assignment', N'Work assignment', N'', N'Change'),
    (N'rba_provider_inquiry', N'Provider inquiry', N'', N'Read'),
    (N'rba_fee_schedules', N'Fee schedule load', N'', N'Change'),
    (N'rba_group_inquiry', N'Group inquiry', N'', N'Read'),
    (N'rba_plan_setup', N'Group and plan setup, renewal', N'', N'Change'),
    (N'rba_invoices', N'Client invoices', N'', N'Change'),
    (N'rba_admin_fees', N'Admin fee rates', N'', N'Change'),
    (N'rba_funding', N'Funding requests and receipts', N'', N'Change'),
    (N'rba_gl_export', N'G/L export', N'', N'Change'),
    (N'rba_1099', N'1099 build', N'', N'Change'),
    (N'rba_edi_monitor', N'EDI monitor, partners, resend', N'', N'Change'),
    (N'rba_letters', N'Letter templates', N'', N'Change'),
    (N'rba_staff_family_list', N'Staff and family list', N'', N'Change'),
    (N'rba_rpt_paid_by_group', N'Paid by group', N'', N'Read'),
    (N'rba_rpt_funding', N'Funding by group', N'', N'Read'),
    (N'rba_rpt_open_invoices', N'Open invoices', N'', N'Read'),
    (N'rba_rpt_check_register', N'Check register', N'', N'Read'),
    (N'rba_rpt_stop_loss', N'Stop-loss notice', N'', N'Read'),
    (N'rba_rpt_census', N'Eligibility census', N'', N'Read'),
    (N'rba_rpt_provider_paid', N'Paid by provider', N'', N'Read'),
    (N'rba_rpt_privacy', N'Privacy and review reports', N'', N'Read'),
    (N'rba_report_writer', N'Report writer', N'', N'Read'),
    (N'rba_svc_jobs', N'Nightly jobs and positive pay', N'', N'Run'),
    (N'rba_svc_edi', N'EDI loader', N'', N'Run'),
    (N'rba_svc_ach', N'Bank transmission', N'', N'Run'),
    (N'rba_svc_portal', N'Member website', N'', N'Run'),
    (N'rba_svc_reports', N'Report server', N'', N'Read'),
    (N'rba_out_stop_loss', N'Stop-loss carrier', N'', N'Read'),
    (N'rba_out_auditor', N'Outside auditor', N'', N'Read'),
    (N'rba_rows_batch', N'Processes every row', N'', N''),
    (N'rba_rows_plan1000_members', N'May open Group 1000 member records', N'', N''),
    (N'rba_rows_plan1000_claims', N'May open Group 1000 claims', N'', N'');

INSERT #Never VALUES
    (N'BA', N'BE'), (N'BA', N'CB'), (N'BA', N'CR'), (N'BA', N'CX'), (N'BA', N'PS'), (N'BE', N'BA'), (N'BE', N'CB'), (N'BE', N'CO'),
    (N'BE', N'CR'), (N'BE', N'CX'), (N'CB', N'BA'), (N'CB', N'BE'), (N'CB', N'CO'), (N'CB', N'CR'), (N'CB', N'CX'), (N'CB', N'EM'),
    (N'CB', N'PS'), (N'CB', N'RC'), (N'CO', N'AP'), (N'CO', N'BE'), (N'CO', N'CB'), (N'CO', N'CR'), (N'CO', N'EM'), (N'CO', N'PS'),
    (N'CO', N'VR'), (N'CR', N'BA'), (N'CR', N'BE'), (N'CR', N'CB'), (N'CR', N'CO'), (N'CR', N'CX'), (N'CR', N'EM'), (N'CR', N'PS'),
    (N'CR', N'RC'), (N'CX', N'AP'), (N'CX', N'BA'), (N'CX', N'BE'), (N'CX', N'CB'), (N'CX', N'CR'), (N'CX', N'EM'), (N'CX', N'PS'),
    (N'CX', N'VR'), (N'EM', N'CB'), (N'EM', N'CO'), (N'EM', N'CR'), (N'EM', N'CX'), (N'PS', N'BA'), (N'PS', N'CB'), (N'PS', N'CO'),
    (N'PS', N'CR'), (N'PS', N'CX'), (N'RC', N'CB'), (N'RC', N'CR'), (N'RC', N'VR'), (N'VR', N'CO'), (N'VR', N'CX'), (N'VR', N'RC'),
    (N'XA', N'BA'), (N'XA', N'BE'), (N'XA', N'CB'), (N'XA', N'CO'), (N'XA', N'CR'), (N'XA', N'CX'), (N'XA', N'EM'), (N'XA', N'RC'),
    (N'XA', N'VR');

GO
DECLARE @bad TABLE (Problem nvarchar(1000) COLLATE DATABASE_DEFAULT);

INSERT @bad SELECT N'User not in the specification: ' + p.name FROM sys.database_principals p
WHERE p.type <> 'R' AND p.name NOT IN (N'dbo', N'guest', N'INFORMATION_SCHEMA', N'sys') AND p.name NOT IN (SELECT Name FROM #XUser);
INSERT @bad SELECT N'User missing: ' + Name FROM #XUser WHERE DATABASE_PRINCIPAL_ID(Name) IS NULL;

;WITH m AS (SELECT r.name AS RoleName, u.name AS Member FROM sys.database_role_members rm JOIN sys.database_principals r ON r.principal_id = rm.role_principal_id JOIN sys.database_principals u ON u.principal_id = rm.member_principal_id WHERE u.name <> N'dbo')
INSERT @bad
SELECT N'Role member not in the specification: ' + m.Member + N' in ' + m.RoleName FROM m WHERE NOT EXISTS (SELECT 1 FROM #XMember x WHERE x.RoleName = m.RoleName AND x.Member = m.Member)
UNION ALL
SELECT N'Role member missing: ' + x.Member + N' in ' + x.RoleName FROM #XMember x WHERE NOT EXISTS (SELECT 1 FROM m WHERE x.RoleName = m.RoleName AND x.Member = m.Member);

;WITH a AS (
    SELECT g.name AS Grantee, p.permission_name COLLATE DATABASE_DEFAULT AS Permission, REPLACE(p.state_desc, '_', ' ') COLLATE DATABASE_DEFAULT AS StateDesc,
           CASE p.class WHEN 0 THEN N'DATABASE' WHEN 3 THEN N'SCHEMA::' + SCHEMA_NAME(p.major_id) WHEN 1 THEN OBJECT_SCHEMA_NAME(p.major_id) + N'.' + OBJECT_NAME(p.major_id) + ISNULL(N'(' + COL_NAME(p.major_id, NULLIF(p.minor_id, 0)) + N')', N'') ELSE p.class_desc END COLLATE DATABASE_DEFAULT AS Securable
    FROM sys.database_permissions p JOIN sys.database_principals g ON g.principal_id = p.grantee_principal_id
    WHERE p.major_id >= 0 AND g.name NOT IN (N'dbo', N'cw_admin', N'cw_claims', N'cw_edi', N'cw_elig', N'cw_finance', N'cw_inquiry', N'cw_provider')
      AND NOT (p.class = 0 AND p.type = 'CO' AND g.type = 'C') AND NOT (g.name = N'public' AND p.type IN ('VWCK', 'VWCM')))
INSERT @bad
SELECT N'Permission not in the specification: ' + a.Grantee + N' ' + a.StateDesc + N' ' + a.Permission + N' on ' + a.Securable FROM a WHERE NOT EXISTS (SELECT 1 FROM #XPerm x WHERE x.Grantee = a.Grantee AND x.Permission = a.Permission AND x.StateDesc = a.StateDesc AND x.Securable = a.Securable)
UNION ALL
SELECT N'Permission missing: ' + x.Grantee + N' ' + x.StateDesc + N' ' + x.Permission + N' on ' + x.Securable FROM #XPerm x WHERE NOT EXISTS (SELECT 1 FROM a WHERE x.Grantee = a.Grantee AND x.Permission = a.Permission AND x.StateDesc = a.StateDesc AND x.Securable = a.Securable);

;WITH d AS (SELECT DISTINCT u.name AS Person, r.Duty FROM sys.database_role_members rm JOIN sys.database_principals p ON p.principal_id = rm.role_principal_id JOIN #Role r ON r.RoleName = p.name JOIN sys.database_principals u ON u.principal_id = rm.member_principal_id WHERE r.Duty <> '')
INSERT @bad SELECT N'Duties that never go together: ' + x.Person + N' holds ' + x.Duty + N' and ' + y.Duty FROM d x JOIN d y ON y.Person = x.Person JOIN #Never n ON n.A = x.Duty AND n.B = y.Duty;

-- Someone exempt from the row rules must not also have a screen that opens members or claims
INSERT @bad SELECT DISTINCT N'Exempt from the row rules but can open members or claims: ' + u.name
FROM sys.database_role_members rm JOIN sys.database_principals r ON r.principal_id = rm.role_principal_id JOIN sys.database_principals u ON u.principal_id = rm.member_principal_id
WHERE u.type <> 'R' AND u.name LIKE N'RIMROCK\e%' AND r.name IN (SELECT RoleName FROM #XMember WHERE Member LIKE N'rba[_]%') AND r.name IN (SELECT x.Member FROM #XMember x WHERE x.RoleName = N'rba_rows_batch')
  AND EXISTS (SELECT 1 FROM sys.database_role_members r2 JOIN sys.database_principals p2 ON p2.principal_id = r2.role_principal_id
              WHERE r2.member_principal_id = u.principal_id AND p2.name IN (N'rba_member_inquiry', N'rba_customer_service', N'rba_id_cards', N'rba_claim_search', N'rba_claim_inquiry', N'rba_claim_entry', N'rba_appeal_entry', N'rba_subrogation', N'rba_prior_auth', N'rba_EM_enrollment', N'rba_CX_adjudicate', N'rba_CX_adjust', N'rba_CO_override', N'rba_AP_appeal_decision', N'rba_work_assignment', N'rba_rpt_census', N'rba_report_writer'));

INSERT @bad SELECT N'Schema not owned by dbo: ' + name FROM sys.schemas WHERE name IN (N'mbr', N'grp', N'prv', N'clm', N'pay', N'fin', N'edi', N'aud', N'adm', N'rpt', N'rbasec') AND principal_id <> 1;
INSERT @bad SELECT N'Row rules are not on: ' + n FROM (VALUES (N'RowRules'), (N'BankRules')) v(n) WHERE NOT EXISTS (SELECT 1 FROM sys.security_policies WHERE name = v.n AND is_enabled = 1);
INSERT @bad SELECT N'Not signed: ' + n FROM (VALUES (N'clm.usp_ClaimSearch'), (N'fin.usp_ExportGL')) v(n) WHERE NOT EXISTS (SELECT 1 FROM sys.crypt_properties WHERE major_id = OBJECT_ID(v.n));
INSERT @bad SELECT N'Still there: ' + n FROM (VALUES (N'rpt.usp_RunQuery'), (N'dbo.Member_bak_20260311')) v(n) WHERE OBJECT_ID(v.n) IS NOT NULL;

IF EXISTS (SELECT 1 FROM @bad)
BEGIN
    SELECT Problem AS [Does not match the specification. Everything was rolled back] FROM @bad ORDER BY Problem;
    IF @@TRANCOUNT > 0 ROLLBACK;
    RAISERROR('*** STOPPED in section 9. The result did not match the specification, so everything was rolled back. The database is as it was. ***', 16, 1);
    SET NOEXEC ON;
END
GO
IF @@TRANCOUNT = 1
BEGIN
    INSERT #Log SELECT '9', 'Users, roles and permissions match the workbook', 'OK', CONCAT((SELECT COUNT(*) FROM #XUser), N' users, ', (SELECT COUNT(*) FROM #XMember), N' role memberships, ', (SELECT COUNT(*) FROM #XPerm), N' permissions');
    INSERT #Log VALUES ('9', 'Nobody holds two duties that never go together', 'OK', N'IS-07 section 4');
    COMMIT;
END
GO

/* =====================================================================================
   10. SERVER LEVEL
   Outside the transaction, and only reached if section 9 committed.
   IS-07 3.3: only adm-e1012 and adm-dba hold administrator rights.
   ===================================================================================== */
IF IS_SRVROLEMEMBER('sysadmin', N'RIMROCK\e1001') = 1 ALTER SERVER ROLE [sysadmin] DROP MEMBER [RIMROCK\e1001];
IF IS_SRVROLEMEMBER('sysadmin', N'cw_support') = 1 ALTER SERVER ROLE [sysadmin] DROP MEMBER [cw_support];
IF IS_SRVROLEMEMBER('securityadmin', N'RIMROCK\e1006') = 1 ALTER SERVER ROLE [securityadmin] DROP MEMBER [RIMROCK\e1006];
IF IS_SRVROLEMEMBER('bulkadmin', N'RIMROCK\svc_edi') = 1 ALTER SERVER ROLE [bulkadmin] DROP MEMBER [RIMROCK\svc_edi];

-- The ClaimWright support login stays off (3.4). Last ticket closed July 24.
IF SUSER_ID(N'cw_support') IS NOT NULL ALTER LOGIN [cw_support] DISABLE;

-- The Windows group logins, and e1008 who left September 17
IF SUSER_ID(N'RIMROCK\AllStaff') IS NOT NULL DROP LOGIN [RIMROCK\AllStaff];
IF SUSER_ID(N'RIMROCK\ClaimsDept') IS NOT NULL DROP LOGIN [RIMROCK\ClaimsDept];
IF SUSER_ID(N'RIMROCK\Finance') IS NOT NULL DROP LOGIN [RIMROCK\Finance];
IF SUSER_ID(N'RIMROCK\Eligibility') IS NOT NULL DROP LOGIN [RIMROCK\Eligibility];
IF SUSER_ID(N'RIMROCK\ProviderRel') IS NOT NULL DROP LOGIN [RIMROCK\ProviderRel];
IF SUSER_ID(N'RIMROCK\CustomerSvc') IS NOT NULL DROP LOGIN [RIMROCK\CustomerSvc];
IF SUSER_ID(N'RIMROCK\ReportUsers') IS NOT NULL DROP LOGIN [RIMROCK\ReportUsers];
IF SUSER_ID(N'RIMROCK\IT') IS NOT NULL DROP LOGIN [RIMROCK\IT];
IF SUSER_ID(N'RIMROCK\e1008') IS NOT NULL DROP LOGIN [RIMROCK\e1008];
GO
-- NT SERVICE\SQLSERVERAGENT stays in sysadmin on purpose. SQL Server Agent does not run without it,
-- and the nightly jobs and positive pay run from Agent. It is listed as an exception in the workbook.
DECLARE @x nvarchar(max);
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), m.name + N' (' + r.name + N')'), N', ') FROM sys.server_role_members rm JOIN sys.server_principals r ON r.principal_id = rm.role_principal_id JOIN sys.server_principals m ON m.principal_id = rm.member_principal_id
WHERE NOT (r.name = N'sysadmin' AND m.name IN (N'sa', N'NT SERVICE\SQLSERVERAGENT', N'RIMROCK\adm-dba', N'RIMROCK\adm-e1012')) AND m.name NOT LIKE N'##%';
INSERT #Log VALUES ('10', 'Administrator rights on the server', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(N'Also in a server role, and should not be: ' + @x, N'Only adm-e1012, adm-dba, the Agent service and sa (turned off)'));

SET @x = NULL;
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), g.name + N': ' + p.permission_name COLLATE DATABASE_DEFAULT), N', ') FROM sys.server_permissions p JOIN sys.server_principals g ON g.principal_id = p.grantee_principal_id
WHERE p.type NOT IN ('COSQ', 'CO', 'VWDB') AND g.name NOT LIKE N'##%' AND g.name NOT LIKE N'NT %' AND g.name <> N'public';
INSERT #Log VALUES ('10', 'Other server-level permissions', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(N'Not in the November 6 export. Tell the DBA: ' + @x, N'None'));

SET @x = NULL;
SELECT @x = STRING_AGG(CONVERT(nvarchar(max), name), N', ') FROM sys.server_principals WHERE type IN ('S', 'U', 'G') AND is_disabled = 0 AND name NOT LIKE N'##%' AND name NOT LIKE N'NT %'
  AND name NOT IN (N'RIMROCK\adm-dba', N'RIMROCK\adm-e1012') AND name NOT IN (SELECT Name FROM #XUser);
INSERT #Log VALUES ('10', 'Logins that are on but not in the specification', CASE WHEN @x IS NULL THEN 'OK' ELSE 'LOOK' END, ISNULL(@x, N'None'));
INSERT #Log SELECT '10', 'cw_support and audit_htr are off', CASE WHEN COUNT(*) = 0 THEN 'OK' ELSE 'FAIL' END, N'audit_htr goes on November 30 (section 13)' FROM sys.server_principals WHERE name IN (N'cw_support', N'audit_htr') AND is_disabled = 0;
GO

/* =====================================================================================
   11. TRY IT (reads only; runs on the copy and on production)
   Each test becomes the person for a moment, does one thing, and turns back.
   ===================================================================================== */
SET XACT_ABORT OFF;
GO
-- 11.1 Nobody can read a table directly. Tried as a customer service representative.
DECLARE @r varchar(5) = 'FAIL', @d nvarchar(400) = N'Could read clm.Claim directly';
EXECUTE AS USER = N'RIMROCK\e1030';
BEGIN TRY EXEC (N'DECLARE @n int; SELECT @n = COUNT(*) FROM clm.Claim;'); END TRY BEGIN CATCH SELECT @r = 'OK', @d = ERROR_MESSAGE(); END CATCH
REVERT;
INSERT #Log VALUES ('11', 'Customer service cannot read the claim table', @r, @d);
GO
-- 11.2 Claim search works without table access, and Group 1000 shows only to the people it should
DECLARE @who sysname, @want varchar(10), @n int, @err nvarchar(400), @has int = (SELECT COUNT(*) FROM clm.Claim WHERE GroupNo = '1000');
DECLARE @out TABLE (Who sysname, Want varchar(10), N int, Err nvarchar(400));
CREATE TABLE #cs (ClaimID int, ClaimNo varchar(15), MemberID int, LastName varchar(40), FirstName varchar(30), DOB date, GroupNo char(4), ProviderID int, ProviderName varchar(80), ServiceFrom date, ServiceTo date, ClaimStatus varchar(10), BilledAmt money, AssignedTo sysname NULL);
DECLARE c CURSOR LOCAL STATIC FOR SELECT * FROM (VALUES (N'RIMROCK\e1010', 'some'), (N'RIMROCK\e1014', 'some'), (N'RIMROCK\e1004', 'some'), (N'RIMROCK\e1018', 'some'), (N'RIMROCK\e1007', 'none'), (N'RIMROCK\e1015', 'none'), (N'RIMROCK\e1017', 'none'), (N'RIMROCK\e1020', 'none'), (N'RIMROCK\e1021', 'none'), (N'RIMROCK\e1030', 'none')) v(a, b);
OPEN c; FETCH c INTO @who, @want;
WHILE @@FETCH_STATUS = 0
BEGIN
    SELECT @n = NULL, @err = NULL; TRUNCATE TABLE #cs;
    EXECUTE AS USER = @who;
    BEGIN TRY INSERT #cs EXEC clm.usp_ClaimSearch @GroupNo = '1000'; END TRY BEGIN CATCH SET @err = ERROR_MESSAGE(); END CATCH
    REVERT;
    SELECT @n = COUNT(*) FROM #cs;
    INSERT @out VALUES (@who, @want, @n, @err);
    FETCH c INTO @who, @want;
END
CLOSE c; DEALLOCATE c;
INSERT #Log SELECT '11', CONCAT('Group 1000 claim search as ', Who, ' (should find ', Want, ')'),
    CASE WHEN Err IS NOT NULL THEN 'FAIL' WHEN Want = 'none' AND N > 0 THEN 'FAIL' WHEN Want = 'some' AND N = 0 AND @has > 0 THEN 'FAIL' ELSE 'OK' END, ISNULL(Err, CONCAT(N, N' found')) FROM @out;
DROP TABLE #cs;
GO
-- 11.3 Nobody finds their own or a family member's claims. Tried as everyone on the staff and family list who has claim search.
DECLARE @who sysname, @m int, @n int, @bad int = 0, @tried int = 0, @errs nvarchar(max) = N'';
CREATE TABLE #cs (ClaimID int, ClaimNo varchar(15), MemberID int, LastName varchar(40), FirstName varchar(30), DOB date, GroupNo char(4), ProviderID int, ProviderName varchar(80), ServiceFrom date, ServiceTo date, ClaimStatus varchar(10), BilledAmt money, AssignedTo sysname NULL);
DECLARE c CURSOR LOCAL STATIC FOR SELECT l.LoginName, l.MemberID FROM adm.StaffMemberLink l JOIN #XMember x ON x.Member = l.LoginName AND x.RoleName = N'rba_claim_search';
OPEN c; FETCH c INTO @who, @m;
WHILE @@FETCH_STATUS = 0
BEGIN
    TRUNCATE TABLE #cs; SET @tried += 1;
    EXECUTE AS USER = @who;
    BEGIN TRY INSERT #cs EXEC clm.usp_ClaimSearch @MemberID = @m; END TRY BEGIN CATCH SET @errs += ERROR_MESSAGE() + N' '; END CATCH
    REVERT;
    SELECT @n = COUNT(*) FROM #cs; SET @bad += @n;
    FETCH c INTO @who, @m;
END
CLOSE c; DEALLOCATE c; DROP TABLE #cs;
INSERT #Log VALUES ('11', 'Own and family claims stay hidden', CASE WHEN @bad > 0 OR @errs <> N'' THEN 'FAIL' WHEN @tried = 0 THEN 'LOOK' ELSE 'OK' END, CONCAT(@tried, N' person and member pairs tried, ', @bad, N' claims shown. ', @errs));
GO
-- 11.4 Every report opens for the people who use it from Excel, and for the report server
DECLARE @who sysname, @v nvarchar(200), @s nvarchar(400), @bad nvarchar(max) = N'', @skip nvarchar(max) = N'', @n int = 0;
DECLARE c CURSOR LOCAL STATIC FOR SELECT m.Member, p.Securable FROM #XMember m JOIN #XPerm p ON p.Grantee = m.RoleName WHERE p.Permission = N'SELECT' AND p.StateDesc = N'GRANT' AND p.Securable LIKE N'rpt.%' AND m.Member NOT LIKE N'rba[_]%';
OPEN c; FETCH c INTO @who, @v;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @n += 1; SET @s = N'DECLARE @n int; SELECT @n = COUNT(*) FROM ' + @v + N';';
    BEGIN TRY EXECUTE AS USER = @who; EXEC (@s); END TRY
    BEGIN CATCH
        IF ERROR_NUMBER() IN (15517, 15404) SET @skip += @who + N' ' + @v + N'; ';   -- no login for this user on this server
        ELSE SET @bad += @who + N' ' + @v + N': ' + ERROR_MESSAGE() + N' ';
    END CATCH
    WHILE SUSER_SNAME() <> ORIGINAL_LOGIN() REVERT;
    FETCH c INTO @who, @v;
END
CLOSE c; DEALLOCATE c;
INSERT #Log VALUES ('11', 'Reports open for everyone who has them', CASE WHEN @bad <> N'' THEN 'FAIL' WHEN @skip <> N'' THEN 'LOOK' ELSE 'OK' END, CONCAT(@n, N' tried. ', @bad, CASE WHEN @skip <> N'' THEN N'Could not be tried, because the user has no login on this server (expected on the copy, not on production): ' + @skip END));
GO
/* =====================================================================================
   12. A WHOLE CHECK RUN CYCLE AND THE NIGHTLY JOBS, THEN UNDONE
   Runs on the copy only. Production skips it: a test build would leave a gap in the run numbers.
   ===================================================================================== */
IF CONVERT(sysname, SERVERPROPERTY('MachineName')) = N'RBA-SQL01'
    INSERT #Log VALUES ('12', 'Check run and nightly job tests', 'OK', N'Skipped on production. They were run on the copy.');
ELSE
BEGIN
    DECLARE @t TABLE (Seq int IDENTITY(1,1), Item varchar(200), Result varchar(5), Detail nvarchar(1000));
    DECLARE @want int, @got int, @g1000 int, @run int, @left int, @d date = DATEADD(day, 3650, GETDATE()), @y smallint = YEAR(GETDATE()), @step varchar(100);
    DECLARE @sink TABLE (Id int, Body varchar(max));
    DECLARE @prov int, @npi char(10), @pn varchar(80), @before int, @after int;

    SELECT @want = COUNT(*), @g1000 = SUM(CASE WHEN c.GroupNo = '1000' THEN 1 ELSE 0 END) FROM clm.Claim c
    WHERE c.ClaimStatus = 'APPROVED' AND c.PlanPaysAmt > 0 AND NOT EXISTS (SELECT 1 FROM clm.ClaimHold h WHERE h.ClaimID = c.ClaimID AND h.ReleasedAt IS NULL);
    BEGIN TRY
        BEGIN TRAN;
        SET @step = 'Build the run as e1011';
        EXECUTE AS USER = N'RIMROCK\e1011'; EXEC pay.usp_BuildCheckRun @RunDate = @d; REVERT;
        SELECT @run = MAX(RunID) FROM pay.CheckRun WHERE RunDate = @d; SELECT @got = COUNT(*) FROM pay.CheckRunItem WHERE RunID = @run;
        INSERT @t VALUES ('Check run built by e1011 has every approved claim', CASE WHEN @got <> @want THEN 'FAIL' WHEN @want = 0 THEN 'LOOK' ELSE 'OK' END, CONCAT(@got, N' items, ', @want, N' approved claims, ', ISNULL(@g1000, 0), N' of them Group 1000'));
        SET @step = 'Release the run as the Controller';
        EXECUTE AS USER = N'RIMROCK\e1009'; EXEC pay.usp_ReleaseCheckRun @RunID = @run; REVERT;
        SELECT @left = COUNT(*) FROM pay.CheckRunItem i JOIN clm.Claim c ON c.ClaimID = i.ClaimID WHERE i.RunID = @run AND c.ClaimStatus <> 'PAID';
        INSERT @t VALUES ('Release by the Controller marks every claim paid', CASE WHEN @left = 0 THEN 'OK' ELSE 'FAIL' END, CONCAT(@left, N' left unpaid'));
        SET @step = 'Bank file as svc_ach';
        EXECUTE AS USER = N'RIMROCK\svc_ach'; INSERT @sink EXEC pay.usp_CreateAchFile @RunID = @run; UPDATE pay.AchFile SET SentAt = SYSDATETIME() WHERE RunID = @run; REVERT;
        INSERT @t VALUES ('Bank file made and stamped by svc_ach', 'OK', NULL);
        SET @step = 'Jobs as svc_cwjobs';
        EXECUTE AS USER = N'RIMROCK\svc_cwjobs';
        EXEC pay.usp_CreatePositivePay @RunID = @run; EXEC mbr.usp_AgeOutDependents; EXEC clm.usp_RebuildAccumulators @PlanYear = @y; EXEC rpt.usp_RefreshSnapshots;
        INSERT adm.JobLog (JobName, StartedAt) VALUES ('access test', SYSDATETIME()); UPDATE adm.JobLog SET EndedAt = SYSDATETIME(), Outcome = 'ok' WHERE JobName = 'access test';
        REVERT;
        INSERT @t VALUES ('Positive pay, nightly jobs and job log as svc_cwjobs', 'OK', NULL);
        SET @step = 'EDI as svc_edi';
        EXECUTE AS USER = N'RIMROCK\svc_edi'; EXEC edi.usp_Create835 @RunID = @run; UPDATE edi.Out835 SET SentAt = SYSDATETIME() WHERE RunID = @run; REVERT;
        INSERT @t VALUES ('835 made and stamped by svc_edi', 'OK', NULL);
        SET @step = 'Funding and G/L export';
        EXECUTE AS USER = N'RIMROCK\e1023'; EXEC fin.usp_BuildFundingRequest @RequestDate = @d; EXEC fin.usp_ExportGL @Period = '209901'; REVERT;
        INSERT @t VALUES ('Funding request and G/L export as e1023', 'OK', NULL);
    END TRY
    BEGIN CATCH
        INSERT @t VALUES (@step, 'FAIL', ERROR_MESSAGE());
    END CATCH
    WHILE SUSER_SNAME() <> ORIGINAL_LOGIN() REVERT;
    IF @@TRANCOUNT > 0 ROLLBACK;

    -- The way around the call-back is closed, and an ordinary address change still saves
    SELECT TOP (1) @prov = p.ProviderID, @npi = p.NPI, @pn = p.ProviderName FROM prv.Provider p JOIN prv.ProviderBank b ON b.ProviderID = p.ProviderID ORDER BY p.ProviderID;
    IF @prov IS NULL INSERT @t VALUES ('Bank details through PRV-110', 'LOOK', N'No provider with bank details to try it on');
    ELSE
    BEGIN
        BEGIN TRY
            BEGIN TRAN;
            EXECUTE AS USER = N'RIMROCK\e1026'; EXEC prv.usp_SaveProvider @ProviderID = @prov, @NPI = @npi, @ProviderName = @pn, @RemitAddr1 = '1 Test St', @PayMethod = 'ACH'; REVERT;
            INSERT @t VALUES ('Address change for an ACH provider saves as e1026', 'OK', NULL);
        END TRY BEGIN CATCH INSERT @t VALUES ('Address change for an ACH provider saves as e1026', 'FAIL', ERROR_MESSAGE()); END CATCH
        WHILE SUSER_SNAME() <> ORIGINAL_LOGIN() REVERT;
        IF @@TRANCOUNT > 0 ROLLBACK;
        BEGIN TRY
            BEGIN TRAN;
            EXECUTE AS USER = N'RIMROCK\e1026'; EXEC prv.usp_SaveProvider @ProviderID = @prov, @NPI = @npi, @ProviderName = @pn, @PayMethod = 'ACH', @RoutingNo = '000000000', @AccountNo = 'TEST', @AcctType = 'C'; REVERT;
            INSERT @t VALUES ('Bank details typed into PRV-110 are refused', 'FAIL', N'They were accepted');
        END TRY BEGIN CATCH INSERT @t VALUES ('Bank details typed into PRV-110 are refused', CASE ERROR_NUMBER() WHEN 33504 THEN 'OK' ELSE 'FAIL' END, ERROR_MESSAGE()); END CATCH
        WHILE SUSER_SNAME() <> ORIGINAL_LOGIN() REVERT;
        IF @@TRANCOUNT > 0 ROLLBACK;
        BEGIN TRY
            BEGIN TRAN;
            EXECUTE AS USER = N'RIMROCK\e1026'; EXEC prv.usp_SubmitBankChange @ProviderID = @prov, @RoutingNo = '000000000', @AccountNo = 'TEST', @AcctType = 'C', @CallbackPhone = NULL; REVERT;
            DECLARE @rq int = (SELECT MAX(RequestID) FROM prv.BankChangeRequest WHERE ProviderID = @prov);
            EXECUTE AS USER = N'RIMROCK\e1015'; EXEC prv.usp_ApproveBankChange @RequestID = @rq; REVERT;
            INSERT @t VALUES ('Bank change submitted by e1026 and approved by the Eligibility & Billing Supervisor', CASE WHEN EXISTS (SELECT 1 FROM prv.ProviderBank WHERE ProviderID = @prov AND AccountNo = 'TEST') THEN 'OK' ELSE 'FAIL' END, NULL);
        END TRY BEGIN CATCH INSERT @t VALUES ('Bank change submitted and approved', 'FAIL', ERROR_MESSAGE()); END CATCH
        WHILE SUSER_SNAME() <> ORIGINAL_LOGIN() REVERT;
        IF @@TRANCOUNT > 0 ROLLBACK;
    END
    INSERT #Log SELECT '12', Item, Result, ISNULL(Detail, N'Undone afterward') FROM @t ORDER BY Seq;
END
GO
-- GRID 1: the checklist
SELECT Section, Item, Result, Detail FROM #Log ORDER BY CASE Result WHEN 'FAIL' THEN 0 WHEN 'LOOK' THEN 1 ELSE 2 END, Seq;
-- GRID 2: the access in effect
SELECT @@SERVERNAME AS ServerName, SYSDATETIME() AS AsOf, u.name AS Account, ISNULL(s.Position, CASE WHEN u.name IN (N'sl_gpre', N'audit_htr') THEN N'Outside party' ELSE N'Service account' END) AS Position, p.name AS RoleName, r.Title, r.Duty AS DutyCode, r.Lvl AS AccessLevel
FROM sys.database_role_members rm JOIN sys.database_principals p ON p.principal_id = rm.role_principal_id JOIN sys.database_principals u ON u.principal_id = rm.member_principal_id
LEFT JOIN #Role r ON r.RoleName = p.name LEFT JOIN #Staff s ON s.LoginName = u.name
WHERE u.type <> 'R' AND u.name <> N'dbo' ORDER BY u.name, p.name;
-- GRID 3, only if there is anything in it: bank details changed without an approved request. For Ama only.
IF EXISTS (SELECT 1 FROM #Log WHERE Item = 'Provider bank details changed without an approved request' AND Result = 'LOOK')
    SELECT a.ChangedAt, a.ChangedBy, a.KeyValue AS ProviderID, v.ProviderName, a.ColumnName, RIGHT(a.OldValue, 4) AS OldLast4, RIGHT(a.NewValue, 4) AS NewLast4
    FROM aud.ChangeLog a LEFT JOIN prv.Provider v ON v.ProviderID = TRY_CAST(a.KeyValue AS int)
    WHERE a.TableName = N'prv.ProviderBank' AND NOT EXISTS (SELECT 1 FROM prv.BankChangeRequest b WHERE b.ProviderID = TRY_CAST(a.KeyValue AS int) AND b.Decision = 'A' AND ABS(DATEDIFF(second, b.DecidedAt, a.ChangedAt)) <= 5)
    ORDER BY a.ChangedAt DESC;
PRINT 'Finished. Read grid 1 for anything marked LOOK or FAIL. Save the grids for Ama.';
GO

SET NOEXEC OFF;
GO
/* =====================================================================================
   13. DATED CHANGES STILL TO COME (nothing below runs today)
   All of these are in the workbook on the Dates & exceptions sheet. Run from adm-e1012 in RimClaims.

   Monday, November 30, 2026. e1037 starts (Claims Examiner I, trainee). Not before that day (3.6).
   --   CREATE LOGIN [RIMROCK\e1037] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];
   --   CREATE USER [RIMROCK\e1037] FOR LOGIN [RIMROCK\e1037] WITH DEFAULT_SCHEMA = [dbo];
   --   ALTER ROLE [rba_claim_entry] ADD MEMBER [RIMROCK\e1037];
   --   ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1037];
   --   ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1037];
   --   ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1037];
   --   ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1037];

   Monday, November 30, 2026. Auditors on. Set a new password and give it to them by phone.
   --   ALTER LOGIN [audit_htr] WITH PASSWORD = N'(choose one)';
   --   ALTER LOGIN [audit_htr] ENABLE;
   Friday, December 18, 2026, end of day. Auditors off.
   --   ALTER LOGIN [audit_htr] DISABLE;

   Tuesday, January 19, 2027. e1025 back from leave, if the date holds. Customer service only.
   --   CREATE LOGIN [RIMROCK\e1025] FROM WINDOWS WITH DEFAULT_DATABASE = [RimClaims];
   --   CREATE USER [RIMROCK\e1025] FOR LOGIN [RIMROCK\e1025] WITH DEFAULT_SCHEMA = [dbo];
   --   ALTER ROLE [rba_member_inquiry] ADD MEMBER [RIMROCK\e1025];
   --   ALTER ROLE [rba_customer_service] ADD MEMBER [RIMROCK\e1025];
   --   ALTER ROLE [rba_id_cards] ADD MEMBER [RIMROCK\e1025];
   --   ALTER ROLE [rba_claim_search] ADD MEMBER [RIMROCK\e1025];
   --   ALTER ROLE [rba_provider_inquiry] ADD MEMBER [RIMROCK\e1025];
   --   ALTER ROLE [rba_group_inquiry] ADD MEMBER [RIMROCK\e1025];

   After January 31, 2027. e1036 finishes training, when the Claims Manager confirms it.
   --   ALTER ROLE [rba_CX_adjudicate] ADD MEMBER [RIMROCK\e1036];
   After February 28, 2027. The same for e1037.

   December 31, 2027. Great Plains Re contract ends. Disable sl_gpre unless it is renewed.

   When a ClaimWright support ticket is open (3.4), five business days at most:
   --   ALTER LOGIN [cw_support] WITH PASSWORD = N'(choose one)';  ALTER LOGIN [cw_support] ENABLE;
   --   GRANT CONNECT TO [cw_support];
   --   When done:  REVOKE CONNECT FROM [cw_support];  ALTER LOGIN [cw_support] DISABLE;
   It holds no role. Outside parties may read named views only (3.5), so if support needs to see
   or change more, share your screen and run it yourself from adm-e1012.

   When somebody leaves, the same day:
   --   DROP USER [RIMROCK\e....];  DROP LOGIN [RIMROCK\e....];
   ===================================================================================== */
