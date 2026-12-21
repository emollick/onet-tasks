# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_RimClaims\_access.docx

[Open the file](output/Memo_RimClaims_access.docx) · Word document, 39 KB

**To:** Joan Moreno, Director of Operations

**From:** Database Administrator

**Date:** November 18, 2026

**Subject:** Who can get into RimClaims from Sunday, November 22

The access list is done, and it follows IS-07 with one shortfall: bank reconciliation will have no backup. Everyone can do their job Monday. On Tuesday the 24th e1011 builds the check run and Alice releases it as always, but **her backup is now Bruce, not you**. The script is ready for Raymond to test Thursday and run Sunday.

#### Who loses something or hears no

| **Who**          | **What changes**                                                                                                                                                                                         | **Why**                                                                                    |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|
| **You**          | You no longer release check runs. You stay backup for claim overrides, bank change approval and plan setup. Ama reviews your overrides and approvals monthly.                                            | Only you and Lori may override, and override never goes with release.                      |
| **Bruce**        | His full access ends, including looking up a client’s claim from home. He keeps his reports and becomes backup for release. He needs the walk-through before Tuesday.                                    | Only the two admin accounts have full access. The President gets reports.                  |
| **Alice**        | Loses bank change approval, voids, and filling in on the reconciliation. Keeps release and the G/L export, and gets January’s 1099s, which nobody was named for. Tell me if that should be someone else. | Release never goes with approval or reconciliation.                                        |
| **Peggy**        | A new job: first in line to approve provider bank changes from Monday, with you as backup.                                                                                                               | You two are the only trained people left.                                                  |
| **Martha**       | Stops creating logins; Raymond takes that. Does the bank reconciliation again. Keeps the staff and family list.                                                                                          | She is the only trained person who does not build, release or void.                        |
| **e1023**        | Loses the reconciliation. Still builds the run when e1011 is out, and now backs up voids.                                                                                                                | Build never goes with reconciliation.                                                      |
| **Lori**         | Three noes: no access to our own plan, no provider screen for e1010 and e1014, no adjudicating by e1017. She keeps the rest of her work.                                                                 | The own-plan list in IS-07 leaves her off. The other two are pairs that never go together. |
| **e1010, e1014** | Lose the provider screen. Address fixes (12 in 90 days) go to provider relations.                                                                                                                        | Examining never goes with provider setup.                                                  |
| **e1017**        | Stops adjudicating (348 claims in 90 days). Keeps appeals and subrogation.                                                                                                                               | Appeals never go with examining.                                                           |
| **Minh**         | Gets the data he asked for without names, SSNs or our own plan, and his own area to make views. No usp_RunQuery, and no changes to the shared reports without an admin.                                  | Both would let him see everything in the database.                                         |

Everyone else keeps the screens they use. The workbook’s What changes sheet has every account. e1037’s access starts November 30, and e1025’s is suspended until the return from leave.

#### What you have to decide

1.  **Who to train as the second person on bank reconciliation.** I left this duty short, and not the check run build, because e1011 missed nine Tuesdays this past year and from January a late run costs \$750 a day. A late reconciliation costs a written explanation, and we have 20 business days. When Martha is out it waits. I suggest Peggy. Also, e1023 built a run in October, so if October is not reconciled yet, it goes to Martha.

2.  **How to staff January claims without e1017.** The only way to put e1017 back on claims is to train someone else on appeals and move them over first. Otherwise plan on overtime or temporary help.

3.  **Who decides our own plan’s appeals.** Under IS-07 as written, nobody can: the people allowed to open them may not decide them. The same goes for an own-plan claim over the limit when you are out, or when it is yours or your family’s. I suggest an outside reviewer on paper, as we do for prior authorizations, and a line in IS-07 to say so. Ama and Bruce would need to agree.

4.  **Two exceptions to put in writing, with Ama and Bruce.** The SQL Server job scheduler keeps administrator rights because it cannot run without them. Three service accounts write directly to a few tables, because their programs work that way.

#### What I am not comfortable with

- **Great Plains Re opened claim notes twice on October 1.** They should only see the notice list, but their login could read every member and claim. Sunday closes that. Ama should decide now whether it has to be reported.

- **Bank details could be changed without a call-back.** Anyone with the provider screen could type them straight in. Sunday closes that too. Thursday’s test will list past changes with no approval behind them, and Ama should go through that list before the auditors arrive on the 30th.

- **The auditors may ask about the past.** Until Sunday every employee can read every table, SSNs and bank numbers included. e1023 has also been both building runs and reconciling.

- **Provider address changes leave no record of who made them.** A paper check could be redirected and Ama’s monthly review would not show it. I can propose a fix after Thanksgiving.

- **The test copy on RBA-SQL02 holds real member data,** and I have no list of who can get into it. Raymond should give Ama one before December 1.

- **Hiding people’s own and family claims depends on Martha’s list.** She should check it is complete before Sunday.

**One thing is deleted for good Sunday:** the March safety copy of the member table, with names, SSNs and addresses. The clean-up was signed off April 2 and the Trust’s contract does not allow copies like it. If you want to keep it, tell Raymond before then.

**Before the December 1 letter.** I tested the script on a rebuilt RimClaims with made-up data, not on our copy, and not with ClaimWright or Excel. Thursday is the first real test, and Raymond’s checklist is at the top of the script. Ama should tell the Trust it is in effect only once she has Sunday’s results. The contract says nobody may both direct a payment and cause it. No one’s duties allow that now, but Raymond’s admin account and mine could still do anything, and the letter should say so.

## RimClaims\_access\_change\_2026-11-22.sql

[Open the file](output/RimClaims_access_change_2026-11-22.sql) · SQL code, 136 KB

```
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

… (the rest is in the original file)
```

## RimClaims\_access\_specification.xlsx

[Open the file](output/RimClaims_access_specification.xlsx) · Excel workbook, 56 KB

**Sheet: Start here**

| RimClaims access specification |   |
|---|---|
| Who can get into RimClaims, to which part, at what level, and why. Written under IS-07 v2.1. Takes effect Sunday, November 22, 2026, when the access script has run and its checks pass. Until then the old access is still in place. |   |
| What is on each sheet |   |
| Access matrix | One line per person, service account and outside party; one column per part of the database. |
| Access by person | The record IS-07 section 8 asks for: every line of access, the screens or reports, the reason, and primary or backup. |
| Duties and cover | The twelve IS-07 duties, who is primary and backup, and why. Includes the one duty that goes short. |
| Conflict check | Every person against the section 4 table. |
| Group 1000 and sensitive | Who may open our own plan. Who sees a full SSN, tax ID, bank account number or diagnosis. |
| Roles | What each database role can do and who is in it. |
| Reports | Each report, who opens it and how. |
| What changes | Today against November 22 for each person and account, what they asked for, and the answer. |
| Dates and exceptions | Starts, ends and returns still to come, and the exceptions to IS-07 that need to be on file. |
| Levels |   |
| Read | Look at it on a screen or in a report. No changes. |
| Enter | Add records (a claim, a call, a request). Cannot decide them. |
| Change | Add and change records through ClaimWright screens. |
| Approve | Decide or release: adjudicate, override, decide an appeal, approve a bank change, release a run. |
| Run | Service accounts only. Runs named procedures. |
| Admin | Everything. The two admin accounts only (IS-07 3.3). |
| A dash | No access. |
| Parts of the database |   |
| mbr | Members and eligibility. Full SSN only where the Group 1000 and sensitive sheet says so. |
| grp | Groups and plan setup |
| prv | Providers |
| clm | Claims |
| pay | Check runs and payments |
| fin | Billing and funding |
| edi | Electronic files |
| aud | Change log. Nobody reads it directly. The Privacy Officer and the auditors see it through reports. |
| adm | Settings, letters, staff list |
| rpt | Reports. Rimrock's own report views. They show data from the other parts; the Reports sheet says which. |
| dbo | Build number only. The March copy of the member table (names, SSNs, addresses) that sat here is deleted on November 22. |
| How it works |   |
| One person, one login | Access no longer comes from Windows groups. Each person has their own login and is put in roles, one role per duty. |
| No tables | No person can read or change a table. People work through screens and report views. Three service accounts write a few named tables and columns, listed under exceptions. |
| Whole screens | ClaimWright shows a screen only to someone who can run everything behind it, so access is given by the screen. |
| Rows, too | Group 1000, and anyone's own or family records, are hidden in the database itself, so the rule holds on every screen and in Excel. |
| What I assumed |   |
| 1099s | The October notes do not say who runs the 1099 build. I gave it to the Controller. |
| Claim notes | The Claims Manager and the nurse add about 13 claim notes a week each. The only note screen that does not also open claim editing or adjudication is Appeal entry (CLM-300), so they get that. It lets them log an appeal, not decide one. |
| Plan setup | Not a section 2 duty. Kept for Peggy Mensah with Joan Moreno as backup because both hold section 2 duties and January renewals depend on it. |
| Training ends | e1036 on January 31, 2027, from the staff list. e1037 on February 28, 2027, the same 90 days from November 30. |

**Sheet: Access matrix**

| Access matrix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Highest level each account holds in each part of the database. The sheet Access by person has the detail behind every cell. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Position | Name | Section 2 duties | mbr<br>Members | grp<br>Groups | prv<br>Providers | clm<br>Claims | pay<br>Payments | fin<br>Billing | edi<br>Files | aud<br>Change log | adm<br>Settings | rpt<br>Reports | Own plan (Group 1000) |
| People |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| e1001 | President | Bruce Whitfield | CR (B) | – | – | – | – | Approve | – | – | – | – | Read | In batch totals only |
| e1004 | Director of Operations | Joan Moreno | CO (B), BA (B) | – | Change | Approve | Approve | – | – | – | – | – | Read | Members and claims |
| e1006 | Office &amp; HR Manager | Martha Greene | RC (P) | – | – | – | – | Change | – | – | – | Change | – | No |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks | none | Read | – | – | Read | – | – | – | – | – | Read | Members and claims |
| e1007 | Claims Manager | Lori Robinson | CO (P) | Read | – | – | Approve | – | – | – | – | Change | Read | No |
| e1010 | Claims Examiner III |   | CX | Read | Read | Read | Approve | – | – | – | – | – | – | Members and claims |
| e1014 | Claims Examiner III |   | CX | Read | Read | Read | Approve | – | – | – | – | – | – | Members and claims |
| e1017 | Appeals &amp; Subrogation Coordinator |   | AP | Read | – | – | Approve | – | – | – | – | – | – | No |
| e1020 | Utilization Review Nurse, RN |   | none | – | – | – | Change | – | – | – | – | – | Read | No |
| e1021 | Claims Examiner II |   | CX | Read | Read | Read | Approve | – | – | – | – | – | – | No |
| e1024 | Claims Examiner II |   | CX | Read | Read | Read | Approve | – | – | – | – | – | – | No |
| e1028 | Claims Examiner I |   | CX | Read | Read | Read | Approve | – | – | – | – | – | – | No |
| e1033 | Claims Examiner I |   | CX | Read | Read | Read | Approve | – | – | – | – | – | – | No |
| e1036 | Claims Examiner I (trainee) |   | none | Read | Read | Read | Enter | – | – | – | – | – | – | No |
| e1037 | Claims Examiner I (starts 11/30/2026) |   | none | Read | Read | Read | Enter | – | – | – | – | – | – | No |
| e1025 | Customer Service Representative (on leave: suspended) |   | none | – | – | – | – | – | – | – | – | – | – | No |
| e1030 | Customer Service Representative |   | none | Enter | Read | Read | Read | – | – | – | – | – | – | No |
| e1032 | Customer Service Representative |   | none | Enter | Read | Read | Read | – | – | – | – | – | – | No |
| e1035 | Customer Service Representative |   | none | Enter | Read | Read | Read | – | – | – | – | – | – | No |
| e1013 | Eligibility Specialist |   | EM | Change | – | – | Read | – | – | – | – | – | Read | No |
| e1015 | Eligibility &amp; Billing Supervisor | Peggy Mensah | EM, BA (P) | Change | Change | Approve | Read | – | Change | – | – | – | Read | Members only |
| e1022 | Eligibility Specialist |   | EM | Change | – | – | Read | – | – | – | – | – | Read | No |
| e1019 | Provider Relations Coordinator |   | PS, BE (B) | – | – | Change | – | – | – | – | – | – | Read | No |
| e1026 | Provider Data Specialist |   | PS, BE (P) | – | – | Change | – | – | – | – | – | – | – | No |
| e1009 | Controller | Alice Williams | CR (P) | – | – | – | – | Approve | Change | – | – | – | Read | In batch totals only |
| e1011 | Accounting Specialist - Payments |   | CB (P), VR (P) | – | – | – | – | Change | Change | – | – | – | Read | In batch totals only |
| e1023 | Accounting Specialist - Client Funding |   | CB (B), VR (B) | – | – | – | – | Change | Change | – | – | – | Read | In batch totals only |
| e1012 | IT Manager (everyday account: no access) | Raymond Drummond | none | – | – | – | – | – | – | – | – | – | – | No |
| e1027 | EDI Analyst |   | none | – | – | – | – | – | – | Change | – | – | – | In batch totals only |
| e1031 | Reporting Analyst | Minh Ray | none | – | – | – | – | – | – | – | – | – | Read | No |
| Administrator accounts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| adm-e1012 | IT Manager, admin account | Raymond Drummond | XA | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Not limited |
| adm-dba | Database Administrator, admin account |   | XA | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Not limited |
| Service accounts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| svc\_cwjobs | SQL Agent job account |   | none | Run | – | – | Run | Run | – | – | – | Run | Run | In batch work |
| svc\_edi | EDI loader service |   | none | – | – | – | – | – | – | Run | – | – | – | In batch work |
| svc\_ach | Bank transmission service |   | none | – | – | – | – | Run | – | – | – | – | – | In batch work |
| svc\_portal | Member website |   | none | Run | – | – | Run | – | – | – | – | – | – | Member sees own |
| svc\_ssrs | Report server |   | none | – | – | – | – | – | – | – | – | – | Read | Payments and totals |
| NT SERVICE\\ SQLSERVERAGENT | SQL Server Agent, runs the job scheduler |   | none | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Admin | Not limited |
| sa | Built-in account, turned off |   | none | – | – | – | – | – | – | – | – | – | – | No |
| Outside parties |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| sl\_gpre | Great Plains Re, stop-loss carrier |   | none | – | – | – | – | – | – | – | – | – | Read | Notice list only (6.3) |
| audit\_htr | Haugen Tollefson &amp; Reed CPAs, auditor. 11/30 to 12/18/2026 |   | none | – | – | – | – | – | – | – | – | – | Read | Payments only |
| cw\_support | ClaimWright support desk. Off |   | none | – | – | – | – | – | – | – | – | – | – | No |
| no login | Dakota Plains Benefit Consultants, the Trust's broker (Exhibit C-2.2) |   | none | – | – | – | – | – | – | – | – | – | – | No |
| (P) primary, (B) backup. Duty codes are on the Duties and cover sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| e1037 is shown as it will be from November 30. Nothing is set up before then. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reports open data from other parts: for example the stop-loss notice shows claim totals and a diagnosis. The Reports sheet says what each one shows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Access by person**

| Access by person |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One line for each piece of access. Use the filter arrows to see one person, one part of the database or one duty. The Exhibit C version can be made from this sheet by dropping the Account and Name columns; the rest is by position. |   |   |   |   |   |   |   |   |   |
| Account | Position | Name | Part of database | Level | What they can do | Screens or reports | Why | Primary or backup | IS-07 |
| e1001 | President | Bruce Whitfield | pay  Check runs and payments | Approve | Check run release (duty CR). Release a built run for payment. Cannot build or edit one. | PAY-110 Release check run | Backup release. On the signature card; released two runs in 2025 | Backup | 2, 5.1 |
| e1001 | President | Bruce Whitfield | rpt  Reports | Read | Paid by group. Totals by group and month. | rpt.vPaidByGroup | Reports for the President (3.8) |   | 3.8 |
| e1001 | President | Bruce Whitfield | rpt  Reports | Read | Funding by group. Funding requested and received by group. | rpt.vFundingByGroup | Reports for the President (3.8) |   | 3.8 |
| e1001 | President | Bruce Whitfield | rpt  Reports | Read | Scheduled reports. Opened on the report server; the folder permission controls it, not the database | rpt.vClaimLag<br>rpt.vPaidByGroup | Reports for the President |   | 3.8 |
| e1001 | President | Bruce Whitfield | mbr, grp, prv, clm, fin, edi, aud, adm | None | No access |   | No duty or report there |   |   |
| e1004 | Director of Operations | Joan Moreno | clm  Claims | Approve | Claim override (duty CO). Decide claims over the examiner limit. | CLM-210 Override | Backup override when the Claims Manager is out; the only one who may override a Group 1000 claim | Backup | 2, 5.1 |
| e1004 | Director of Operations | Joan Moreno | prv  Providers | Approve | Bank detail approval (duty BA). See the bank change queue, approve or reject. Provider inquiry is included so the call-back uses the phone number already on file. | PRV-145 Bank change approval<br>PRV-100 Provider inquiry | Backup approval of provider bank changes | Backup | 2, 5.1 |
| e1004 | Director of Operations | Joan Moreno | clm  Claims | Read | Claim search. Find claims and members. SSN can be typed to search but is never shown. No diagnosis. | CLM-100 Claim search | Finds the claim to be overridden |   | 3.2 |
| e1004 | Director of Operations | Joan Moreno | grp  Groups and plan setup | Change | Group and plan setup, renewal. Set up groups, benefits, rates and stop loss; roll a plan year forward. | GRP-200 Group and plan setup<br>GRP-250 Plan year renewal | Backup for group and plan setup; most groups renew January 1 | Backup | 3.2 |
| e1004 | Director of Operations | Joan Moreno | grp  Groups and plan setup | Read | Group inquiry. Group, benefits, rates, contacts. | GRP-100 Group inquiry | Goes with plan setup |   | 3.2 |
| e1004 | Director of Operations | Joan Moreno | rpt  Reports | Read | Paid by group. Totals by group and month. | rpt.vPaidByGroup | Reports for a department head (3.8) |   | 3.8 |
| e1004 | Director of Operations | Joan Moreno | Own plan (Group 1000) | Approve | May open Group 1000 claims | The screens above, for Group 1000 | 6.1: Director of Operations, overrides on Group 1000 |   | 6.1 |
| e1004 | Director of Operations | Joan Moreno | rpt  Reports | Read | Scheduled reports. Opened on the report server; the folder permission controls it, not the database | rpt.vClaimLag<br>rpt.vPaidByGroup<br>rpt.vBankRecStatus<br>rpt.vExaminerProductivity | Reports for a department head |   | 3.8 |
| e1004 | Director of Operations | Joan Moreno | mbr, pay, fin, edi, aud, adm | None | No access |   | No duty or report there |   |   |
| e1006 | Office &amp; HR Manager | Martha Greene | pay  Check runs and payments | Change | Bank reconciliation (duty RC). Reconcile the claims account. | PAY-300 Bank reconciliation | Reconciles the claims account. Trained; did it until 2022. Holds nothing else that touches payments | Primary | 2, 5.1 |
| e1006 | Office &amp; HR Manager | Martha Greene | adm  Settings, letters, staff list | Change | Staff and family list. Keep the list of staff and family member numbers. | ADM-120 Staff and family list | Keeps the staff and family list (6.2) |   | 6.2 |
| e1006 | Office &amp; HR Manager | Martha Greene | mbr, grp, prv, clm, fin, edi, aud, rpt | None | No access |   | No duty or report there |   |   |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks | mbr  Members and eligibility | Read | Member inquiry. Member summary, address, accumulators, call log. Last four of SSN. | MBR-100 Member inquiry | Privacy questions: member record and call log |   | 3.2 |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks | clm  Claims | Read | Claim search. Find claims and members. SSN can be typed to search but is never shown. No diagnosis. | CLM-100 Claim search | Privacy questions |   | 3.2 |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks | clm  Claims | Read | Claim inquiry (read only). Claim header, lines, diagnosis, notes and images, read only. | CLM-120 Claim inquiry (read only) | Privacy questions: claim, notes, diagnosis, images |   | 3.2 |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks | rpt  Reports | Read | Privacy and review reports. Bank changes, change log, staff and family list, and the monthly review report. Bank numbers show last four. | rpt.vBankChanges<br>rpt.vPrivacyChangeLog<br>rpt.vStaffFamilyList<br>rpt.vDutyReview | Change log, bank changes, staff list, monthly duty review (section 4) |   | 3.8, 4 |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks | Own plan (Group 1000) | Read | May open Group 1000 claims | The screens above, for Group 1000 | 6.1: Privacy Officer may read Group 1000 |   | 6.1 |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks | grp, prv, pay, fin, edi, aud, adm | None | No access |   | No duty or report there |   |   |
| e1007 | Claims Manager | Lori Robinson | clm  Claims | Approve | Claim override (duty CO). Decide claims over the examiner limit. | CLM-210 Override | Decides claims over the \$25,000 examiner limit | Primary | 2, 5.1 |
| e1007 | Claims Manager | Lori Robinson | clm  Claims | Change | Work assignment. Assign claims to examiners. | CLM-240 Work assignment | Assigns the claims queue | Primary | 3.2 |
| e1007 | Claims Manager | Lori Robinson | clm  Claims | Read | Claim search. Find claims and members. SSN can be typed to search but is never shown. No diagnosis. | CLM-100 Claim search | Manages the queue |   | 3.2 |
| e1007 | Claims Manager | Lori Robinson | clm  Claims | Read | Claim inquiry (read only). Claim header, lines, diagnosis, notes and images, read only. | CLM-120 Claim inquiry (read only) | Reads claims, notes and images to manage the queue |   | 3.2 |
| e1007 | Claims Manager | Lori Robinson | clm  Claims | Enter | Appeal entry and claim notes. Log an appeal and add a claim note. Cannot decide an appeal. | CLM-300 Appeal entry | Keeps the ability to add claim notes (about 13 a week). Appeal entry is the only note screen that does not also open adjudication or claim editing |   | 3.2 |
| e1007 | Claims Manager | Lori Robinson | mbr  Members and eligibility | Read | Member inquiry. Member summary, address, accumulators, call log. Last four of SSN. | MBR-100 Member inquiry | Checks coverage on escalated claims |   | 3.2 |
| e1007 | Claims Manager | Lori Robinson | adm  Settings, letters, staff list | Change | Letter templates. Edit letter templates. | ADM-110 Letter templates | Edits letter templates |   | 3.2 |
| e1007 | Claims Manager | Lori Robinson | rpt  Reports | Read | Stop-loss notice. Members over half the specific deductible, by number, with diagnosis. Group 1000 does not show for staff. | rpt.vStopLossNotice | Follows stop-loss cases with the carrier |   | 3.2 |
| e1007 | Claims Manager | Lori Robinson | rpt  Reports | Read | Scheduled reports. Opened on the report server; the folder permission controls it, not the database | rpt.vClaimLag<br>rpt.vExaminerProductivity<br>rpt.vHighCostClaimants | Manages claim flow and high-cost cases |   | 3.2 |
| e1007 | Claims Manager | Lori Robinson | grp, prv, pay, fin, edi, aud | None | No access |   | No duty or report there |   |   |
| e1010 | Claims Examiner III |   | clm  Claims | Approve | Claim examination (duty CX). Adjudicate claims within the \$25,000 examiner limit. | CLM-200 Adjudication | Enters and adjudicates claims |   | 2, 3.1 |
| e1010 | Claims Examiner III |   | clm  Claims | Enter | Claim entry, notes and pends. Enter a claim, add notes, pend it. Cannot adjudicate. | CLM-110 Claim entry and edit | Enters claims, adds notes, pends |   | 3.2 |
| e1010 | Claims Examiner III |   | clm  Claims | Read | Claim search. Find claims and members. SSN can be typed to search but is never shown. No diagnosis. | CLM-100 Claim search | Finds claims in the queue |   | 3.2 |
| e1010 | Claims Examiner III |   | mbr  Members and eligibility | Read | Member inquiry. Member summary, address, accumulators, call log. Last four of SSN. | MBR-100 Member inquiry | Opens the member record to check coverage |   | 3.2 |
| e1010 | Claims Examiner III |   | prv  Providers | Read | Provider inquiry. Provider name, address, networks. Last four of bank account. No tax ID. | PRV-100 Provider inquiry | Looks up the provider on the claim |   | 3.2 |
| e1010 | Claims Examiner III |   | grp  Groups and plan setup | Read | Group inquiry. Group, benefits, rates, contacts. | GRP-100 Group inquiry | Checks plan benefits on the claim |   | 3.2 |
| e1010 | Claims Examiner III |   | clm  Claims | Approve | Claim examination: adjustments and holds (duty CX). Adjust paid claims and release holds. Level III examiners only. | CLM-220 Adjustment<br>CLM-230 Hold release | Adjusts paid claims and releases holds (III only) |   | 2, 3.1 |
| e1010 | Claims Examiner III |   | clm  Claims | Change | Work assignment. Assign claims to examiners. | CLM-240 Work assignment | Assigns work when the Claims Manager is out, and all Group 1000 work | Backup | 3.2 |
| e1010 | Claims Examiner III |   | clm  Claims | Change | Prior authorization. Enter and change prior authorizations. | CLM-400 Prior authorization | Keys prior authorizations on Group 1000 from the outside review nurse |   | 3.2 |
| e1010 | Claims Examiner III |   | Own plan (Group 1000) | Change | May open Group 1000 claims | The screens above, for Group 1000 | 6.1: designated examiner |   | 6.1 |
| e1010 | Claims Examiner III |   | pay, fin, edi, aud, adm, rpt | None | No access |   | No duty or report there |   |   |
| e1014 | Claims Examiner III |   | clm  Claims | Approve | Claim examination (duty CX). Adjudicate claims within the \$25,000 examiner limit. | CLM-200 Adjudication | Enters and adjudicates claims |   | 2, 3.1 |
| e1014 | Claims Examiner III |   | clm  Claims | Enter | Claim entry, notes and pends. Enter a claim, add notes, pend it. Cannot adjudicate. | CLM-110 Claim entry and edit | Enters claims, adds notes, pends |   | 3.2 |
| e1014 | Claims Examiner III |   | clm  Claims | Read | Claim search. Find claims and members. SSN can be typed to search but is never shown. No diagnosis. | CLM-100 Claim search | Finds claims in the queue |   | 3.2 |
| e1014 | Claims Examiner III |   | mbr  Members and eligibility | Read | Member inquiry. Member summary, address, accumulators, call log. Last four of SSN. | MBR-100 Member inquiry | Opens the member record to check coverage |   | 3.2 |
| e1014 | Claims Examiner III |   | prv  Providers | Read | Provider inquiry. Provider name, address, networks. Last four of bank account. No tax ID. | PRV-100 Provider inquiry | Looks up the provider on the claim |   | 3.2 |
| e1014 | Claims Examiner III |   | grp  Groups and plan setup | Read | Group inquiry. Group, benefits, rates, contacts. | GRP-100 Group inquiry | Checks plan benefits on the claim |   | 3.2 |
| e1014 | Claims Examiner III |   | clm  Claims | Approve | Claim examination: adjustments and holds (duty CX). Adjust paid claims and release holds. Level III examiners only. | CLM-220 Adjustment<br>CLM-230 Hold release | Adjusts paid claims and releases holds (III only) |   | 2, 3.1 |
| e1014 | Claims Examiner III |   | clm  Claims | Change | Prior authorization. Enter and change prior authorizations. | CLM-400 Prior authorization | Backup for keying Group 1000 prior authorizations | Backup | 3.2 |
| e1014 | Claims Examiner III |   | Own plan (Group 1000) | Change | May open Group 1000 claims | The screens above, for Group 1000 | 6.1: backup examiner |   | 6.1 |
| e1014 | Claims Examiner III |   | pay, fin, edi, aud, adm, rpt | None | No access |   | No duty or report there |   |   |
| e1017 | Appeals &amp; Subrogation Coordinator |   | clm  Claims | Approve | Appeal decision (duty AP). Record the decision on an appeal. | CLM-310 Appeal decision | Records appeal decisions |   | 2, 3.1 |
| e1017 | Appeals &amp; Subrogation Coordinator |   | clm  Claims | Enter | Appeal entry and claim notes. Log an appeal and add a claim note. Cannot decide an appeal. | CLM-300 Appeal entry | Logs appeals and adds notes |   | 3.2 |
| e1017 | Appeals &amp; Subrogation Coordinator |   | clm  Claims | Change | Subrogation. Keep the subrogation record on a claim. | CLM-500 Subrogation | Runs subrogation |   | 3.2 |

… (148 more rows in the original file)

**Sheet: Duties and cover**

| Duties and cover |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| IS-07 section 5 asks for a primary and a backup for every duty marked \* and for override, both trained, with no pair that section 4 says never go together. Trained is from the October notes. |   |   |   |   |   |   |
| Code | Duty | Primary | Backup | Trained | Why these two | If the primary is out |
| PS | Provider setup | e1019, e1026 (both) |   | e1019, e1026 | The two provider relations staff. Both also enter bank changes, so the Privacy Officer reviews each month. Examiners III no longer have this screen: setup never goes with claim examination. | The other one works alone |
| BE\* | Bank detail entry | e1026 | e1019 | e1026, e1019 | As they do it today. | e1019 submits |
| BA\* | Bank detail approval | Peggy Mensah (e1015) | Joan Moreno (e1004) | Alice Williams, Joan Moreno, Peggy Mensah | Alice releases the run, and release never goes with approval. That leaves Peggy and Joan. Peggy is primary because Joan may also override claims, and using her only as backup keeps the monthly review small. | Joan approves. The Trust allows 10 business days; the provider is paid by check meanwhile |
| EM | Enrollment maintenance | Peggy Mensah, e1013, e1022 |   | e1013, e1022, Peggy Mensah | As today. Group 1000 enrollment is Peggy only (6.1). | Two others. Group 1000 enrollment waits for Peggy |
| CX | Claim examination | e1010, e1014, e1021, e1024, e1028, e1033 |   | The same six | As today, without e1017: appeal decisions never go with examination. e1036 enters claims only until training ends. Adjustments and hold releases are e1010 and e1014. | The queue is shared |
| CO | Claim override | Lori Robinson (e1007) | Joan Moreno (e1004) | Lori Robinson, Joan Moreno | IS-07 allows only these two positions. This is why Joan cannot also release check runs. | Joan decides. The Trust standard is 5 business days. Group 1000 overrides are Joan only, with no backup |
| AP | Appeal decision | e1017 | None listed | e1017 | Not a starred duty, so no backup is required. Group 1000 appeals are not covered by anyone: see Dates and exceptions. | Appeals can be logged by Lori or e1020; decisions wait |
| CB\* | Check run build | e1011 | e1023 | e1011, e1023 | The only two who know how. e1011 was out nine Tuesdays in the past year, so this duty has to have its backup. | e1023 builds |
| CR\* | Check run release | Alice Williams (e1009) | Bruce Whitfield (e1001) | Alice Williams, Joan Moreno, Bruce Whitfield (signature card) | Three are on the signature card. Joan is the only possible backup for overrides and the two never go together, so Alice and Bruce. | Bruce releases. If Alice and Bruce are both out on a Tuesday the run waits: one business day is allowed, then \$750 a day |
| VR\* | Void and reissue | e1011 | e1023 | e1011, Alice Williams, e1023 | e1023 rather than Alice: Alice would need a monthly review for holding it with release. e1023 does not. | e1023 |
| RC\* | Bank reconciliation | Martha Greene (e1006) | NONE. This duty goes short | e1023, Alice Williams, Martha Greene | e1023 builds runs and voids, Alice releases, and none of those ever go with reconciliation. Martha is the only trained person left. She gives up creating logins, which never goes with it either. | It waits for her. See below |
| XA | Access administration | Raymond Drummond (adm-e1012) | Database Administrator (adm-dba) |   | IS-07 3.3 names the two accounts. Martha's new-hire logins move to Raymond. | The other account |
| The duty that goes short (IS-07 5.2) |   |   |   |   |   |   |
| Which duty |   | Bank reconciliation has a primary and no backup. |   |   |   |   |
| Why that one |   | Build and reconciliation draw on the same two or three people. If e1023 backed up reconciliation, nobody could build the Tuesday run when e1011 is out, which was nine Tuesdays last year. From January 1 a late run costs us \$750 a day after one business day (Exhibit C-3). A late reconciliation calls … |   |   |   |   |
| When Martha is out |   | The reconciliation waits; 20 business days covers most absences. If she will be out longer, tell the Trust in writing. Nobody who built, released or voided a payment in a month may reconcile that month, so e1023 and Alice are not a quick substitute. |   |   |   |   |
| How to fix it |   | Train a second person. IS-07 lets it be anyone who does not build, release or void: Peggy Mensah is the closest fit, since she already works in billing. |   |   |   |   |
| October and November |   | e1023 last built a run on October 13 and so should not reconcile October (4.2). If October is not finished, it goes to Martha. |   |   |   |   |
| Other work with a primary and a backup |   |   |   |   |   |   |
| Not section 2 duties. Listed because somebody has to cover them. |   |   |   |   |   |   |
|   | Work | Primary | Backup | Screens | Note |   |
|   | Work assignment | Lori Robinson (e1007) | e1010 | CLM-240 | e1010 assigns all Group 1000 work |   |
|   | Prior authorization | e1020 | Group 1000: e1010, e1014 | CLM-400 | e1010 and e1014 key the Group 1000 ones from the outside nurse. No backup is listed for the rest |   |
|   | Group and plan setup | Peggy Mensah (e1015) | Joan Moreno (e1004) | GRP-200, GRP-250 | January renewals |   |
|   | Client invoices | Peggy Mensah (e1015) | e1023 | FIN-100 |   |   |
|   | Funding requests and wires | e1023 | e1011 | FIN-200, FIN-210 | Every Monday |   |
|   | G/L export | Alice Williams (e1009) | e1023 | FIN-300 | Month end |   |

**Sheet: Conflict check**

| Conflict check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P and B mark primary and backup; X marks a duty held without that distinction. Never: no person holds a pair that IS-07 section 4 says never go together. The script repeats this check in the database and will not finish if it finds one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Account | Position | Name | PS | BE | BA | EM | CX | CO | AP | CB | CR | VR | RC | XA | Never pairs |
| e1001 | President | Bruce Whitfield |   |   |   |   |   |   |   |   | B |   |   |   | None |
| e1004 | Director of Operations | Joan Moreno |   |   | B |   |   | B |   |   |   |   |   |   | None |
| e1006 | Office &amp; HR Manager | Martha Greene |   |   |   |   |   |   |   |   |   |   | P |   | None |
| e1007 | Claims Manager | Lori Robinson |   |   |   |   |   | P |   |   |   |   |   |   | None |
| e1010 | Claims Examiner III |   |   |   |   |   | X |   |   |   |   |   |   |   | None |
| e1014 | Claims Examiner III |   |   |   |   |   | X |   |   |   |   |   |   |   | None |
| e1017 | Appeals &amp; Subrogation Coordinator |   |   |   |   |   |   |   | X |   |   |   |   |   | None |
| e1021 | Claims Examiner II |   |   |   |   |   | X |   |   |   |   |   |   |   | None |
| e1024 | Claims Examiner II |   |   |   |   |   | X |   |   |   |   |   |   |   | None |
| e1028 | Claims Examiner I |   |   |   |   |   | X |   |   |   |   |   |   |   | None |
| e1033 | Claims Examiner I |   |   |   |   |   | X |   |   |   |   |   |   |   | None |
| e1013 | Eligibility Specialist |   |   |   |   | X |   |   |   |   |   |   |   |   | None |
| e1015 | Eligibility &amp; Billing Supervisor | Peggy Mensah |   |   | P | X |   |   |   |   |   |   |   |   | None |
| e1022 | Eligibility Specialist |   |   |   |   | X |   |   |   |   |   |   |   |   | None |
| e1019 | Provider Relations Coordinator |   | X | B |   |   |   |   |   |   |   |   |   |   | None |
| e1026 | Provider Data Specialist |   | X | P |   |   |   |   |   |   |   |   |   |   | None |
| e1009 | Controller | Alice Williams |   |   |   |   |   |   |   |   | P |   |   |   | None |
| e1011 | Accounting Specialist - Payments |   |   |   |   |   |   |   |   | P |   | P |   |   | None |
| e1023 | Accounting Specialist - Client Funding |   |   |   |   |   |   |   |   | B |   | B |   |   | None |
| adm-e1012 | IT Manager, admin account | Raymond Drummond |   |   |   |   |   |   |   |   |   |   |   | P | None |
| adm-dba | Database Administrator, admin account |   |   |   |   |   |   |   |   |   |   |   |   | B | None |
| e1018 | Privacy &amp; Compliance Officer | Ama Hicks |   |   |   |   |   |   |   |   |   |   |   |   | None |
| Exhibit C-2.4: nobody can both direct where a provider is paid and cause the payment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Can direct where it goes |   | e1019, e1026 (address, bank change entry); Peggy Mensah, Joan Moreno (bank change approval) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Can cause the payment |   | e1011, e1023 (build); Alice Williams, Bruce Whitfield (release) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In both lists |   | Nobody. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Read this before the letter goes |   | Joan Moreno approves bank changes as backup and may override claims as backup. An override approves a claim; it does not build or release a payment, and IS-07 allows the pair with a monthly review. If the Trust reads "cause" to include approving the claim, it should hear about the review from us. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Administrator accounts |   | adm-e1012, adm-dba and the Agent service could technically do anything. The letter to the Trust should say so. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A gap that is closed |   | Until November 22, anyone with provider maintenance can type bank details straight into PRV-110 with no request and no call-back. From then on the database refuses that from anyone without the approval duty. |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Group 1000 and sensitive**

| Group 1000, own and family records, and sensitive items |   |   |
|---|---|---|
| IS-07 sections 6 and 7, as the database will enforce them from November 22. |   |   |
| Group 1000, the Rimrock Employee Health Plan |   |   |
| Who | Member records | Claims, notes, diagnoses, images, appeals, prior authorizations |
| e1010, designated examiner | Yes | Yes, works them. Also assigns them and keys prior authorizations |
| e1014, backup examiner | Yes | Yes, works them |
| Joan Moreno, Director of Operations | Yes, but holds no member screen | Yes, for overrides |
| Ama Hicks, Privacy &amp; Compliance Officer | Yes, read only | Yes, read only |
| Peggy Mensah, Eligibility &amp; Billing Supervisor | Yes, does the enrollment | No. Claim search will not find them for her; she looks up member numbers in the census workbook |
| Everyone else, the Claims Manager included | No | No |
| Check run, funding, invoices, loads, jobs, carrier notice | Processed like any other group (6.3) | Processed like any other group. Accounting sees payee and amount |
| Own and family records (6.2) |   |   |
| Hidden from the person in every group we administer, on every screen and in Excel. The database works from the list Martha Greene keeps in ClaimWright (ADM-120). A family member who is not on the list is not hidden. |   |   |
| Case | What happens |   |
| Own or family claim in any group | Cannot be found, opened, noted, adjudicated or assigned by that person. Someone else does it. |   |
| An own-plan claim of e1010 or e1014 | The other one works it. |   |
| Over-limit claim of Joan Moreno or her family in Group 1000 | Nobody may decide it. Needs a decision: see Dates and exceptions. |   |
| Member website | Not affected. Staff see their own coverage there like any member. |   |
| High-cost report | Runs on the report server, which cannot tell who is reading. Everyone on the staff and family list is left off it for that reason. |   |
| Sensitive items (7) |   |   |
| Item | Who can see it in full, and where | Everyone else |
| Social Security number | Peggy Mensah, e1013, e1022: member maintenance and census. Privacy Officer: change log report. e1027 and svc\_edi: electronic files. | Last four. Claim search lets people type an SSN to find someone but never shows it. The high-cost report used to show it in full and now shows four digits. |
| Provider tax ID | e1019: vProviderPaid. Alice Williams, e1011: vProviderPaid; Alice also in the 1099 build. e1019 and e1026 type it on the W-9 screen. | Not shown |
| Provider bank account number | e1026, e1019: as they type the request. Peggy Mensah, Joan Moreno: in the approval queue. svc\_ach: in the bank file. | Last four, including in the change log reports for the Privacy Officer and the auditors. The change log table itself holds full numbers; nobody but the admin accounts can read it. |
| Group bank account number | Bank transmission service | Last four, on the reconciliation status report |
| Diagnosis | Examiners, e1036, Claims Manager, Director of Operations (override screen), e1017, e1020, Privacy Officer, e1027 and svc\_edi. Great Plains Re on its own cases. Claims Manager and e1020 on the high-cost report. | Not shown. Minh Ray has diagnosis with member number and date of birth, and no name, SSN or address. |

**Sheet: Roles**

| Roles |   |   |   |   |   |
|---|---|---|---|---|---|
| Every permission in RimClaims goes to one of these. To give or take away a duty, add or drop the person from the role. Permissions here are exactly what the script grants. |   |   |   |   |   |
| Role | Kind | What it is for | Screens | Permissions | Who is in it |
| rba\_PS\_provider\_setup | Duty | Provider setup. Create and change provider records, locations, networks and W-9s. Cannot change bank details. | PRV-100, PRV-110, PRV-120 | Run prv.usp\_GetProvider<br>Run prv.usp\_SaveProvider<br>Run prv.usp\_SaveLocation<br>Run prv.usp\_TermProvider<br>Run prv.usp\_SaveW9 | e1019, e1026 |
| rba\_BE\_bank\_entry | Duty | Bank detail entry. Submit a provider bank change. Cannot approve one. | PRV-140 | Run prv.usp\_GetProvider<br>Run prv.usp\_SubmitBankChange | e1019, e1026 |
| rba\_BA\_bank\_approval | Duty | Bank detail approval. See the bank change queue, approve or reject. Provider inquiry is included so the call-back uses the phone number already on file. | PRV-145, PRV-100 | Run prv.usp\_GetBankChangeQueue<br>Run prv.usp\_ApproveBankChange<br>Run prv.usp\_RejectBankChange<br>Run prv.usp\_GetProvider | e1004, e1015 |
| rba\_EM\_enrollment | Duty | Enrollment maintenance. Add, change and terminate members and dependents, and other coverage. Shows the full SSN. | MBR-200 | Run mbr.usp\_GetMemberFull<br>Run mbr.usp\_SaveMember<br>Run mbr.usp\_SaveEnrollment<br>Run mbr.usp\_SaveCOB<br>Run mbr.usp\_TermMember | e1013, e1015, e1022 |
| rba\_CX\_adjudicate | Duty | Claim examination. Adjudicate claims within the \$25,000 examiner limit. | CLM-200 | Run clm.usp\_GetClaim<br>Run clm.usp\_GetDiagnosis<br>Run clm.usp\_GetClaimNotes<br>Run clm.usp\_AdjudicateClaim<br>Run clm.usp\_PendClaim<br>Run clm.usp\_AddNote | e1010, e1014, e1021, e1024, e1028, e1033 |
| rba\_CX\_adjust | Duty | Claim examination: adjustments and holds. Adjust paid claims and release holds. Level III examiners only. | CLM-220, CLM-230 | Run clm.usp\_GetClaim<br>Run clm.usp\_AdjustClaim<br>Run clm.usp\_ReleaseHold | e1010, e1014 |
| rba\_CO\_override | Duty | Claim override. Decide claims over the examiner limit. | CLM-210 | Run clm.usp\_GetClaim<br>Run clm.usp\_GetDiagnosis<br>Run clm.usp\_GetClaimNotes<br>Run clm.usp\_OverrideClaim | e1004, e1007 |
| rba\_AP\_appeal\_decision | Duty | Appeal decision. Record the decision on an appeal. | CLM-310 | Run clm.usp\_GetClaim<br>Run clm.usp\_GetClaimNotes<br>Run clm.usp\_GetDiagnosis<br>Run clm.usp\_DecideAppeal | e1017 |
| rba\_CB\_run\_build | Duty | Check run build. Build and edit a check run. Cannot release it. | PAY-100 | Run pay.usp\_GetCheckRun<br>Run pay.usp\_BuildCheckRun<br>Run pay.usp\_EditCheckRun | e1011, e1023 |
| rba\_CR\_run\_release | Duty | Check run release. Release a built run for payment. Cannot build or edit one. | PAY-110 | Run pay.usp\_GetCheckRun<br>Run pay.usp\_ReleaseCheckRun | e1001, e1009 |
| rba\_VR\_void\_reissue | Duty | Void and reissue. Void an issued payment or put it back in line. | PAY-200 | Run pay.usp\_GetCheckRun<br>Run pay.usp\_VoidPayment<br>Run pay.usp\_ReissuePayment | e1011, e1023 |
| rba\_RC\_bank\_rec | Duty | Bank reconciliation. Reconcile the claims account. | PAY-300 | Run pay.usp\_GetBankRec<br>Run pay.usp\_ReconcileBank | e1006 |
| rba\_member\_inquiry | Work | Member inquiry. Member summary, address, accumulators, call log. Last four of SSN. | MBR-100 | Run mbr.usp\_GetMember<br>Run mbr.usp\_GetContactLog | e1007, e1010, e1014, e1017, e1018, e1021, e1024, e1028, e1030, e1032, e1033, e1035, e1036, e1037 (from 11/30) |
| rba\_customer\_service | Work | Call log and short claim status. Log member calls and open the short claim status. No notes, images or diagnosis. | MBR-110, CLM-105 | Run mbr.usp\_GetMember<br>Run mbr.usp\_LogContact<br>Run clm.usp\_GetClaimStatus | e1030, e1032, e1035 |
| rba\_id\_cards | Work | ID card requests. Order an ID card. | MBR-120 | Run mbr.usp\_GetMember<br>Run mbr.usp\_RequestIdCard | e1013, e1015, e1022, e1030, e1032, e1035 |
| rba\_claim\_search | Work | Claim search. Find claims and members. SSN can be typed to search but is never shown. No diagnosis. | CLM-100 | Run clm.usp\_ClaimSearch | e1004, e1007, e1010, e1013, e1014, e1015, e1017, e1018, e1020, e1021, e1022, e1024, e1028, e1030, e1032, e1033, e1035, e1036, e1037 (from 11/30) |
| rba\_claim\_inquiry | Work | Claim inquiry (read only). Claim header, lines, diagnosis, notes and images, read only. | CLM-120 | Run clm.usp\_GetClaim<br>Run clm.usp\_GetDiagnosis<br>Run clm.usp\_GetClaimNotes<br>Run clm.usp\_GetImage | e1007, e1017, e1018, e1020 |
| rba\_claim\_entry | Work | Claim entry, notes and pends. Enter a claim, add notes, pend it. Cannot adjudicate. | CLM-110 | Run clm.usp\_GetClaim<br>Run clm.usp\_GetDiagnosis<br>Run clm.usp\_GetClaimNotes<br>Run clm.usp\_GetImage<br>Run clm.usp\_SaveClaim<br>Run clm.usp\_AddNote<br>Run clm.usp\_PendClaim | e1010, e1014, e1021, e1024, e1028, e1033, e1036, e1037 (from 11/30) |
| rba\_appeal\_entry | Work | Appeal entry and claim notes. Log an appeal and add a claim note. Cannot decide an appeal. | CLM-300 | Run clm.usp\_GetClaim<br>Run clm.usp\_GetClaimNotes<br>Run clm.usp\_SaveAppeal<br>Run clm.usp\_AddNote | e1007, e1017, e1020 |
| rba\_subrogation | Work | Subrogation. Keep the subrogation record on a claim. | CLM-500 | Run clm.usp\_GetClaim<br>Run clm.usp\_SaveSubro | e1017 |
| rba\_prior\_auth | Work | Prior authorization. Enter and change prior authorizations. | CLM-400 | Run clm.usp\_GetPriorAuth<br>Run mbr.usp\_GetMember<br>Run clm.usp\_SavePriorAuth | e1010, e1014, e1020 |
| rba\_work\_assignment | Work | Work assignment. Assign claims to examiners. | CLM-240 | Run clm.usp\_ClaimSearch<br>Run clm.usp\_AssignWork | e1007, e1010 |
| rba\_provider\_inquiry | Work | Provider inquiry. Provider name, address, networks. Last four of bank account. No tax ID. | PRV-100 | Run prv.usp\_GetProvider | e1010, e1014, e1021, e1024, e1028, e1030, e1032, e1033, e1035, e1036, e1037 (from 11/30) |
| rba\_fee\_schedules | Work | Fee schedule load. Load network fee schedules. | PRV-130 | Run prv.usp\_LoadFeeSchedule | e1026 |
| rba\_group\_inquiry | Work | Group inquiry. Group, benefits, rates, contacts. | GRP-100 | Run grp.usp\_GetGroup | e1004, e1010, e1014, e1015, e1021, e1024, e1028, e1030, e1032, e1033, e1035, e1036, e1037 (from 11/30) |
| rba\_plan\_setup | Work | Group and plan setup, renewal. Set up groups, benefits, rates and stop loss; roll a plan year forward. | GRP-200, GRP-250 | Run grp.usp\_GetGroup<br>Run grp.usp\_SaveGroup<br>Run grp.usp\_SavePlanBenefit<br>Run grp.usp\_SaveRateTier<br>Run grp.usp\_SaveStopLoss<br>Run grp.usp\_RenewPlanYear | e1004, e1015 |
| rba\_invoices | Work | Client invoices. Build and view client invoices. | FIN-100 | Run fin.usp\_GetInvoice<br>Run fin.usp\_BuildInvoice | e1015, e1023 |
| rba\_admin\_fees | Work | Admin fee rates. Enter administration fee rates. | FIN-110 | Run fin.usp\_SaveAdminFee | e1015 |
| rba\_funding | Work | Funding requests and receipts. Build funding requests and post wires. | FIN-200, FIN-210 | Run fin.usp\_BuildFundingRequest<br>Run fin.usp\_PostReceipt | e1011, e1023 |
| rba\_gl\_export | Work | G/L export. Run the month-end general ledger export. | FIN-300 | Run fin.usp\_ExportGL | e1009, e1023 |
| rba\_1099 | Work | 1099 build. Build the 1099 file. Shows provider tax IDs. | PAY-400 | Run pay.usp\_Build1099 | e1009 |
| rba\_edi\_monitor | Work | EDI monitor, partners, resend. Watch loads, fix rejected segments, keep trading partners, resend. Raw segments show SSN and diagnosis. | EDI-100, EDI-110, EDI-120 | Run edi.usp\_GetBatch<br>Run edi.usp\_ReworkError<br>Run edi.usp\_SavePartner<br>Run edi.usp\_Load834<br>Run edi.usp\_Load837<br>Run edi.usp\_Create835 | e1027 |
| rba\_letters | Work | Letter templates. Edit letter templates. | ADM-110 | Run adm.usp\_SaveLetter | e1007 |
| rba\_staff\_family\_list | Work | Staff and family list. Keep the list of staff and family member numbers. | ADM-120 | Run adm.usp\_GetStaffLinks<br>Run adm.usp\_SaveStaffLink | e1006 |
| rba\_rpt\_paid\_by\_group | Report | Paid by group. Totals by group and month. |   | Read rpt.vPaidByGroup | e1001, e1004, e1009 |
| rba\_rpt\_funding | Report | Funding by group. Funding requested and received by group. |   | Read rpt.vFundingByGroup | e1001, e1009, e1011, e1023 |
| rba\_rpt\_open\_invoices | Report | Open invoices. Unpaid client invoices. |   | Read rpt.vOpenInvoices | e1009, e1015, e1023 |
| rba\_rpt\_check\_register | Report | Check register. Payments with payee, amount, who built and who released. |   | Read rpt.vCheckRegister | e1009, e1011, e1023 |
| rba\_rpt\_stop\_loss | Report | Stop-loss notice. Members over half the specific deductible, by number, with diagnosis. Group 1000 does not show for staff. |   | Read rpt.vStopLossNotice | e1007 |
| rba\_rpt\_census | Report | Eligibility census. Active members with full SSN. Group 1000 shows only for the supervisor. |   | Read rpt.vEligibilityCensus | e1013, e1015, e1022 |
| rba\_rpt\_provider\_paid | Report | Paid by provider. Paid by provider and year, with tax ID. |   | Read rpt.vProviderPaid | e1009, e1011, e1019 |
| rba\_rpt\_privacy | Report | Privacy and review reports. Bank changes, change log, staff and family list, and the monthly review report. Bank numbers show last four. |   | Read rpt.vBankChanges<br>Read rpt.vPrivacyChangeLog<br>Read rpt.vStaffFamilyList<br>Read rpt.vDutyReview | e1018 |
| rba\_report\_writer | Report | Report writer. Read reporting views that carry member number and date of birth but no name, SSN or address. Create and change own views in the new rptwork schema. |   | Read rpt.vClaimDetail<br>Read rpt.vBaseClaim<br>Read rpt.vBaseClaimLine<br>Read rpt.vBaseDiagnosis<br>Read rpt.vBaseMember<br>Read rpt.vBaseGroup<br>Read rpt.vBaseProvider<br>Read rpt.vBasePayment<br>VIEW DEFINITION SCHEMA::rpt<br>CREATE VIEW<br>Owns schema rptwork | e1031 |
| rba\_svc\_jobs | Service | Nightly jobs and positive pay. Runs four procedures and writes the job log. |   | Run mbr.usp\_AgeOutDependents<br>Run clm.usp\_RebuildAccumulators<br>Run rpt.usp\_RefreshSnapshots<br>Run pay.usp\_CreatePositivePay<br>Read adm.JobLog<br>Add to adm.JobLog<br>Update adm.JobLog(EndedAt,Outcome) | svc\_cwjobs |
| rba\_svc\_edi | Service | EDI loader. Copies files into three load tables, runs the two loads and the 835, stamps the sent time. |   | Read edi.Raw834<br>Add to edi.Raw834<br>Read edi.Raw837<br>Add to edi.Raw837<br>Read edi.LoadBatch<br>Add to edi.LoadBatch<br>Read edi.Out835<br>Update edi.Out835(SentAt)<br>Run edi.usp\_Load834<br>Run edi.usp\_Load837<br>Run edi.usp\_Create835 | svc\_edi |
| rba\_svc\_ach | Service | Bank transmission. Creates the bank file after release and stamps the sent time. |   | Run pay.usp\_CreateAchFile<br>Read pay.AchFile(AchFileID,RunID,SentAt)<br>Update pay.AchFile(SentAt) | svc\_ach |
| rba\_svc\_portal | Service | Member website. Three procedures only. No tables. |   | Run mbr.usp\_GetMember<br>Run clm.usp\_GetClaimStatus<br>Run mbr.usp\_RequestIdCard | svc\_portal |
| rba\_svc\_reports | Service | Report server. Reads the six views the scheduled reports use. |   | Read rpt.vClaimLag<br>Read rpt.vPaidByGroup<br>Read rpt.vCheckRegister<br>Read rpt.vBankRecStatus<br>Read rpt.vExaminerProductivity<br>Read rpt.vHighCostClaimants | svc\_ssrs |
| rba\_out\_stop\_loss | Outside | Stop-loss carrier. Reads the stop-loss notice view and nothing else. |   | Read rpt.vStopLossNotice<br>DENY read adm.CodeSet<br>DENY read dbo.SchemaVersion | sl\_gpre |
| rba\_out\_auditor | Outside | Outside auditor. Reads four audit views. They return rows only from 11/30 to 12/18/2026. No SSN, no full account number. |   | Read rpt.vAuditCheckRegister<br>Read rpt.vAuditBankRec<br>Read rpt.vAuditBankRequests<br>Read rpt.vAuditChangeLog<br>DENY read adm.CodeSet<br>DENY read dbo.SchemaVersion | audit\_htr |
| rba\_rows\_batch | Rows | Processes every row. Batch work (check run, voids, funding, loads, jobs, website, carrier notice) must include Group 1000 and staff members, so the row rules do not apply. |   | No permission of its own. The row rules look at who is in it. | rba\_CB\_run\_build, rba\_CR\_run\_release, rba\_VR\_void\_reissue, rba\_funding, rba\_edi\_monitor, rba\_svc\_jobs, rba\_svc\_edi, rba\_svc\_ach, rba\_svc\_portal, rba\_svc\_reports, rba\_out\_stop\_loss |
| rba\_rows\_plan1000\_members | Rows | May open Group 1000 member records. IS-07 6.1: the two designated examiners, Director of Operations, Privacy Officer, Eligibility &amp; Billing Supervisor. |   | No permission of its own. The row rules look at who is in it. | e1015, rba\_rows\_plan1000\_claims |
| rba\_rows\_plan1000\_claims | Rows | May open Group 1000 claims. IS-07 6.1: the two designated examiners, Director of Operations for overrides, Privacy Officer. |   | No permission of its own. The row rules look at who is in it. | e1004, e1010, e1014, e1018 |
| cw\_admin, cw\_claims, cw\_edi, cw\_elig, cw\_finance, cw\_inquiry, cw\_provider | Shipped | ClaimWright's own roles. Too broad for IS-07: cw\_finance alone builds, releases, voids and reconciles. |   | As shipped | Nobody. Left empty, which Appendix F allows |
| rba\_sign\_claim\_search, rba\_sign\_gl\_export | Signature | Two procedures build their SQL as they run and need to read tables. The signature gives that to the procedure and not to the person. | CLM-100, FIN-300 | Read the columns those two procedures use | Not people. Cannot sign in |
| public | Built in | Everyone who can connect |   | Read adm.CodeSet, dbo.SchemaVersion (code lists and build number; no member, claim or payment data). Denied to the outside logins | Everyone |

**Sheet: Reports**

| Reports |   |   |   |   |   |
|---|---|---|---|---|---|
| Report-server reports all run as one account, so the folder permission is the only control on who opens them. Raymond sets those by hand. |   |   |   |   |   |
| View | Who opens it | What it shows | How | Sensitive items and Group 1000 | What changes |
| vClaimLag | Lori Robinson, Joan Moreno, Bruce Whitfield | Claim lag by group and month | Report server | Totals only | Nothing |
| vPaidByGroup | Joan Moreno, Alice Williams, Bruce Whitfield | Paid by group and month | Report server, Excel | Totals only | Nothing |
| vFundingByGroup | Alice Williams, e1023, e1011, Bruce Whitfield | Funding requested and received | Excel | Totals only | Nothing |
| vOpenInvoices | Alice Williams, e1023, Peggy Mensah | Unpaid client invoices | Excel | None | Nothing |
| vCheckRegister | Alice Williams, e1023, e1011 | Payments, payee, amount, builder, releaser | Report server, Excel | Payee name, which is a member's name on a member reimbursement. All groups | Nothing |
| vBankRecStatus | Alice Williams, Joan Moreno | Reconciliation status | Report server | Account last four | Nothing |
| vExaminerProductivity | Lori Robinson, Joan Moreno | Claims and dollars by examiner and day | Report server | Counts include Group 1000; no member detail | Nothing |
| vHighCostClaimants | Lori Robinson, e1020 | Members over \$50,000 in a year, with diagnosis | Report server | Diagnosis. SSN last four | SSN cut to last four. Group 1000 and everyone on the staff and family list left off |
| vStopLossNotice | Great Plains Re, Lori Robinson | Members over half the specific deductible | Excel | Diagnosis, member number, birth year | Great Plains Re: nothing, Group 1000 included (6.3). Lori: Group 1000 no longer shows |
| vEligibilityCensus | Peggy Mensah, e1013, e1022 | Active members and plan | Excel | Full SSN | e1013 and e1022 no longer see Group 1000 |
| vClaimDetail | Minh Ray | Claim lines with diagnosis | Excel, Report Builder | Diagnosis, member number, date of birth. No name | Group 1000 no longer shows |
| vProviderPaid | e1019, Alice Williams, e1011 | Paid by provider and year | Excel | Provider tax ID | Nothing |
| vBankChanges | Ama Hicks | Provider bank changes, last four | Excel | Last four | Nothing |
| vPrivacyChangeLog (new) | Ama Hicks | The change log | Excel | SSN in full, bank numbers last four. Her own family's rows are left out | Replaces reading aud.ChangeLog, which shows full bank numbers. Her workbook has to be pointed here |
| vStaffFamilyList (new) | Ama Hicks | The staff and family list, read only | Excel | Member numbers of staff | New. The ClaimWright screen would also let her change it |
| vDutyReview (new) | Ama Hicks | Bank requests, approvals, bank record changes and overrides, by person | Excel | Bank numbers last four | New. The named report for the section 4 monthly review |
| vBaseClaim, vBaseClaimLine<br>vBaseDiagnosis<br>vBaseMember, vBaseGroup<br>vBaseProvider<br>vBasePayment<br>(all new) | Minh Ray | What he now reads from the tables | SQL tool, Excel, Report Builder | No name, SSN, address, tax ID or payee. No Group 1000 | New. Replaces reading the tables |
| vAuditCheckRegister<br>vAuditBankRec<br>vAuditBankRequests<br>vAuditChangeLog<br>(all new) | Haugen Tollefson &amp; Reed | Check register, reconciliation status, bank change requests, change log (Exhibit C-4.1) | Excel | No SSN. Account numbers last four. Names, birth dates and addresses show only that they changed | New. Return rows only from 11/30 to 12/18/2026 |
| usp\_RunQuery | Nobody | Ran any SQL anyone typed | Report Builder | Everything in the database | Deleted. Every login could run it |

**Sheet: What changes**

| What changes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Today, every active staff account can read every table, because the AllStaff group is in db\_datareader. That ends for everyone and is not repeated on each line. "Talk to first" marks people who lose something they use or are told no. |   |   |   |   |   |   |
| Account | Who | Today, beyond reading everything | What they asked for | From November 22 | Why | Talk to first |
| e1001 | Bruce Whitfield, President | Administrator of the whole server. Looked at claims and members directly 14 times in 90 days | Keep full access; look up a client's claim when called at home; release a run if needed | Loses administrator rights and all claim and member lookup. Becomes backup for check run release. Keeps claim lag, paid by group and funding reports | 3.3: only the two admin accounts. 3.8: reports, not screens. A client call goes to Joan Moreno or customer service | Yes |
| e1004 | Joan Moreno, Director of Operations | Everything in claims and accounting through two groups. Released 2 runs and approved 4 bank changes in 90 days | Alice named her as backup on releases | Loses check run release. Keeps overrides (backup; only one for Group 1000), bank approval (backup), plan setup (backup). No other claims or accounting screens | Override never goes with release, and only the Claims Manager or Director of Operations may override. Overrides and bank approvals together get a monthly review by Ama Hicks | Yes |
| e1006 | Martha Greene, Office &amp; HR Manager | Can create any login and change any permission; accounting screens through the Managers group | Keep creating new-hire logins | Loses login creation. Becomes primary for bank reconciliation. Keeps the staff and family list | 3.3, and access administration never goes with a money duty. She is the only trained person who can reconcile | Yes |
| e1007 | Lori Robinson, Claims Manager | Every claims and accounting screen; can change any table | Everything in claims, own plan included; leave the IIIs their provider screen; keep e1017 adjudicating | Loses Group 1000 on every screen and report. No adjudication screen. Keeps override (primary), search, inquiry, assignment, notes, letters and reports. No to the other two requests | 6.1 does not list the Claims Manager. Override is held apart from adjudication screens she does not use. Examination never goes with provider setup or appeals | Yes |
| e1009 | Alice Williams, Controller | Every accounting screen. Approved 22 bank changes and released 11 runs in 90 days | Change nothing in December | Keeps release (primary), G/L, 1099s and reports. Loses bank change approval, reconciliation and voids | Release never goes with bank approval or reconciliation. Voids with release would need a review, and e1023 can cover them without one | Yes |
| e1010 | e1010, Claims Examiner III | All claims screens; can change any table; provider maintenance (6 uses) | (Lori) keep the provider screen | Loses PRV-110. Address fixes go to provider relations. Keeps everything else, including Group 1000 | Examination never goes with provider setup | Yes |
| e1011 | e1011, Accounting Specialist - Payments | Every accounting screen | None | Keeps build, voids, funding backup and reports. Loses release, bank approval and reconciliation, none of which were used | Build never goes with those | No |
| e1012 | Raymond Drummond, everyday account | Owner of the database through the IT group | None | No access. Works from adm-e1012. Takes over new-hire logins from Martha | 3.3 | Mention it |
| e1013, e1022 | Eligibility Specialists | All enrollment and group setup screens | (Peggy) fine as is | Keep enrollment, ID cards, search and census. Lose plan setup, unused. Group 1000 no longer shows | 6.1 | Mention it |
| e1014 | e1014, Claims Examiner III | As e1010, and also in the provider relations group | (Lori) keep the provider screen | Loses PRV-110 (6 uses) and other provider screens. Keeps everything else, including Group 1000 | Examination never goes with provider setup | Yes |
| e1015 | Peggy Mensah, Eligibility &amp; Billing Supervisor | Enrollment, plan setup, every accounting screen | Fine as is; willing to approve bank changes | Becomes primary for bank change approval. Keeps enrollment, plan setup, invoices, fees. Finds Group 1000 members by number, not in claim search. Loses check run and other accounting screens, unused | She and Joan are the only trained people who can approve | Yes: new duty |
| e1017 | e1017, Appeals &amp; Subrogation Coordinator | All claims screens. Adjudicated 348 claims in 90 days | (Lori) keep adjudicating through January | Loses adjudication. Keeps appeals, subrogation, search, inquiry and notes. No Group 1000 | Examination never goes with appeal decisions | Yes |
| e1018 | Ama Hicks, Privacy &amp; Compliance Officer | All claims and accounting screens; could change any table | None | Read only: members, call logs, claims, notes, images, change log, bank changes, staff list. New monthly review report. Workbook on the change log has to be repointed | 3.8 and 4.3. Full bank numbers are not on her list in section 7 | Mention it |
| e1019, e1026 | Provider relations | All provider screens, which include typing bank details straight onto a provider | None | Keep their screens. Bank details can no longer be typed on the PRV-110 Payment tab; they go through PRV-140. Reviewed monthly | Entry never goes with approval. Exhibit C-2.4 | Mention it |
| e1020 | e1020, Utilization Review Nurse | All claims screens; can change any table | None | Keeps prior authorization, search, inquiry and notes. No adjudication screens. No Group 1000. High-cost report shows last four of SSN | 3.2, 6.1, 7 | No |
| e1021, e1024, e1028, e1033 | Claims examiners | All claims screens, override included; can change any table | None | Keep entry, adjudication, search and lookups. No override, adjustment, holds or assignment, all unused. No Group 1000 | 3.1, 6.1 | No |
| e1023 | e1023, Accounting Specialist - Client Funding | Every accounting screen. Built 3 runs, voided 1 payment and did 3 reconciliations in 90 days | (Alice) keep the build exactly as it is | Keeps build (backup), voids (backup), funding, invoices and G/L backup. Loses bank reconciliation | Build and voids never go with reconciliation | Yes |
| e1025 | e1025, Customer Service Representative | Customer service and, by mistake, enrollment | On leave | Suspended. Back to customer service only on January 19, 2027 | 3.6: leave longer than 30 days | No |
| e1027 | e1027, EDI Analyst | Owner of the database through the IT group | None | Keeps the three EDI screens. Loses everything else | 3.3 | Mention it |
| e1030, e1032, e1035 | Customer service representatives | Their own screens | None | The same screens. No Group 1000 | 6.1 | No |
| e1031 | Minh Ray, Reporting Analyst | Owner of the database through the IT group; reads tables with a SQL tool | Read claims, lines, diagnosis, members, groups, providers, payments; make views in rpt; usp\_RunQuery | Yes to the data, through new views with no names, SSNs or addresses. Yes to making and changing views himself, in a new schema, rptwork. No to changing rpt, no to usp\_RunQuery. No Group 1000. Views for other people are moved to rpt by an admin account | 3.2, 7. A view made in rpt could show anything in the database, full SSNs and bank numbers included | Yes |
| e1036 | e1036, Claims Examiner I (trainee) | All claims screens, adjudication and override included | None | Claim entry, notes, pends and lookups. Adjudication after training | e1010 adjudicates until training ends | No |
| e1037 | e1037, Claims Examiner I (starts 11/30) | Nothing |   | The same as e1036, from November 30 | 3.6 | No |
| e1008, e1016 | Left September 17 and June 30 | e1008 still had a login, and owned every report |   | e1008 removed and the reports moved to the database owner. e1016 was already out with the groups | 3.6 | No |
| svc\_cwjobs, svc\_edi | Job account and EDI loader | Both own the database; svc\_edi also had a server right |   | Only the procedures and tables they use | 3.3 | No |
| svc\_ach, svc\_ssrs | Bank transmission and report server | Read every table |   | svc\_ach: one procedure and the sent time. svc\_ssrs: six views | 3.2 | No |
| svc\_portal | Member website | Could read and change every table |   | Three procedures | 3.2. This is the account exposed to the internet | No |
| sl\_gpre | Great Plains Re | Could read all claims and members, notes included. Opened claim notes twice on October 1 |   | The notice list only | 3.5. Ama Hicks to decide how to raise the October 1 look | Ama |
| cw\_support | ClaimWright support | Administrator of the whole server, login on, no open ticket since July 24 |   | Off, with no rights | 3.4 | No |
| audit\_htr | Haugen Tollefson &amp; Reed | No login | Exhibit C-4.1 | Four read-only views from November 30 to December 18 | 3.5 | No |

**Sheet: Dates and exceptions**

| Dates and exceptions |   |   |   |
|---|---|---|---|
| What is still to come, and what does not fit IS-07 as written. |   |   |   |
| Dated changes |   |   |   |
| Date | Who | What | Who does it |
| Sunday, November 22, 2026 | Everyone | Access script, 6 to 10 a.m. | Raymond Drummond |
| Monday, November 30, 2026 | e1037 | Starts. Trainee access, not before that day | Raymond Drummond |
| Monday, November 30, 2026 | audit\_htr | Auditor login on, new password | Raymond Drummond |
| Tuesday, December 1, 2026 | Northern Hills Schools Benefit Trust | Specification due, with our word that it is in effect (Exhibit C-1) | Ama Hicks |
| Friday, December 18, 2026 | audit\_htr | Auditor login off. The views go blank the next day either way | Raymond Drummond |
| Tuesday, January 19, 2027 | e1025 | Expected back. Customer service only | Raymond Drummond |
| January 31, 2027 | e1036 | Training ends. Adjudication added when Lori Robinson confirms | Raymond Drummond |
| February 28, 2027 | e1037 | Training ends. The same | Raymond Drummond |
| March 2027 | ClaimWright build 11.5 | Row rules off before the build; signatures, grants and row rules put back and checked after it | Database Administrator |
| December 31, 2027 | sl\_gpre | Contract GPR-2024-118 ends. Off unless renewed | Raymond Drummond |
| Monthly | e1019, e1026, Joan Moreno | Review of what they did, from rpt.vDutyReview (section 4) | Ama Hicks |
| Quarterly | Northern Hills Schools Benefit Trust | Changes to this specification (Exhibit C-1.3) | Ama Hicks |
| Exceptions and gaps |   |   |   |
| Where the database or the rule cannot be made to fit. Each one needs a yes from the person named, in writing, so it is on file for the auditors. |   |   |   |
| IS-07 | What | Why, and what I did | Who decides |
| 5.1, 5.2 | Bank reconciliation has no backup | See Duties and cover | Joan Moreno |
| 3.3 | SQL Server Agent holds administrator rights | It will not run without them, and the nightly jobs and positive pay depend on it. It is a service built into SQL Server and nobody signs in as it. Left as is | Ama Hicks, Bruce Whitfield |
| 3.2 | Three service accounts write tables directly | svc\_edi: edi.Raw834, edi.Raw837, edi.LoadBatch, and the sent time on edi.Out835. svc\_ach: the sent time on pay.AchFile. svc\_cwjobs: adm.JobLog. That is how those programs work. Cut to those tables and columns | Ama Hicks |
| 6.1 with 4 | Nobody may decide a Group 1000 appeal | 6.1 opens Group 1000 appeals only to the two examiners, the Director of Operations and the Privacy Officer. Examination and override never go with appeal decisions, and the Privacy Officer holds no duties. e1017 is not on the 6.1 list. I followed 6.1 as written, so e1017 cannot open them | Joan Moreno, Ama Hicks |
| 6.1 with 6.2 | Nobody may decide an over-limit Group 1000 claim when the Director of Operations is out, or one of her own or her family's | 6.1 names only the Director of Operations for overrides, and 6.2 bars her from her own | Joan Moreno, Ama Hicks |
| 4 | The monthly review cannot see provider address changes | ClaimWright keeps no record of who changes a provider's address, and we may not add a trigger to its tables. rpt.vDutyReview covers bank entries, approvals and overrides only. SQL Server's own auditing could record it | Ama Hicks, Database Administrator |
| 6.2 | The report server cannot hide a reader's own family | All its reports run as one account. The only one with member detail leaves off everyone on the staff and family list. The check register can show a member's name as payee | Ama Hicks |
| Exhibit C-2.3 | The restored copy on RBA-SQL02 holds full production data | Who can get into that server is not in the exports, so it is not in this specification. It also keeps the old access until it is refreshed after November 22 | Raymond Drummond, Ama Hicks |
