/* =====================================================================
   BBG_HR  -  programmable objects script-out (functions, views, triggers,
              procedures), alphabetical by schema within type
   Source   : SQL-PRD-11   Scripted: 2026-01-09 16:58  (B. Hansen)
   ===================================================================== */
USE BBG_HR;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* ============================ FUNCTIONS ============================= */
CREATE FUNCTION dbo.fn_AgeOn (@dob date, @asof date)
RETURNS int
AS
BEGIN
    RETURN DATEDIFF(YEAR, @dob, @asof)
         - CASE WHEN DATEADD(YEAR, DATEDIFF(YEAR, @dob, @asof), @dob) > @asof THEN 1 ELSE 0 END;
END;
GO
CREATE FUNCTION dbo.fn_FormatSSN (@ssn char(11))
RETURNS char(11)
AS
BEGIN
    DECLARE @d varchar(11) = REPLACE(RTRIM(@ssn), '-', '');
    RETURN STUFF(STUFF(@d, 6, 0, '-'), 4, 0, '-');
END;
GO
CREATE FUNCTION pay.fn_PeriodFor (@d date)
RETURNS int
AS
BEGIN
    RETURN (SELECT PayPeriodID FROM pay.PayPeriod WHERE @d BETWEEN PeriodStart AND PeriodEnd);
END;
GO

/* ============================== VIEWS =============================== */
CREATE VIEW hr.vw_CurrentPlacement
AS
SELECT p.PlacementID, p.WorkerID, p.SiteID, s.SiteCode, s.SiteName, p.JobCode, p.ShiftCode, p.StartDate
FROM   hr.Placement p
JOIN   ref.Site s ON s.SiteID = p.SiteID
WHERE  p.EndDate IS NULL OR p.EndDate >= CAST(SYSDATETIME() AS date);
GO
CREATE VIEW hr.vw_WorkerDirectory
AS
SELECT w.WorkerID, w.LastName, w.FirstName, w.MobilePhone, w.PreferredLang, w.StatusCode, w.LastPunchAt,
       'XXX-XX-' + w.SSNLast4                                       AS TaxIdDisplay,
       dbo.fn_AgeOn(w.DateOfBirth, CAST(SYSDATETIME() AS date))     AS Age
FROM   hr.Worker w;
GO
CREATE VIEW pay.vw_ActiveDeposit
AS
SELECT d.DirectDepositID, d.WorkerID, d.PriorityNo, d.RoutingNumber, b.BankName,
       d.AccountNumber, d.AccountType, d.DepositPct
FROM   pay.DirectDeposit d
JOIN   ref.BankRouting b ON b.RoutingNumber = d.RoutingNumber
WHERE  d.StatusCode = 'A';
GO

/* ============================= TRIGGERS ============================= */
CREATE TRIGGER hr.trg_Worker_Audit ON hr.Worker
AFTER UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.WorkerAudit (WorkerID, ActionCode, ChangedBy, ChangedAt, AuditXml)
    SELECT d.WorkerID,
           CASE WHEN EXISTS (SELECT 1 FROM inserted i WHERE i.WorkerID = d.WorkerID) THEN 'U' ELSE 'D' END,
           ORIGINAL_LOGIN(), SYSDATETIME(),
           (SELECT x.* FROM deleted x WHERE x.WorkerID = d.WorkerID
            FOR XML RAW('Row'), BINARY BASE64, TYPE)
    FROM   deleted d;
END;
GO
CREATE TRIGGER hr.trg_Placement_NoOverlap ON hr.Placement
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted i JOIN hr.Placement p
                 ON p.WorkerID = i.WorkerID AND p.PlacementID <> i.PlacementID AND p.ShiftCode = i.ShiftCode
                AND p.StartDate <= ISNULL(i.EndDate, '9999-12-31')
                AND ISNULL(p.EndDate, '9999-12-31') >= i.StartDate)
    BEGIN
        ROLLBACK;
        THROW 51020, 'Placement overlaps an existing placement on the same shift.', 1;
    END;
END;
GO

/* ============================ PROCEDURES ============================ */

/* ---------------------------- dbo ----------------------------------- */
CREATE PROCEDURE dbo.usp_ErrorLog_Purge @KeepDays int = 400
AS
BEGIN
    SET NOCOUNT ON;
    DELETE dbo.ErrorLog WHERE LoggedAt < DATEADD(DAY, -@KeepDays, SYSDATETIME());
END;
GO

/* ---------------------------- hr ------------------------------------ */
CREATE PROCEDURE hr.usp_Contact_Save
    @WorkerID int, @ContactName varchar(80), @Relationship varchar(20), @Phone varchar(16)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT hr.WorkerContact (WorkerID, ContactName, Relationship, Phone)
    VALUES (@WorkerID, @ContactName, @Relationship, @Phone);
END;
GO
CREATE PROCEDURE hr.usp_DrugScreen_Record
    @WorkerID int, @CollectedOn date, @LabRef varchar(16), @ResultCode char(1)
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    BEGIN TRAN;
        INSERT hr.DrugScreen (WorkerID, CollectedOn, LabRef, ResultCode, ReportedAt)
        VALUES (@WorkerID, @CollectedOn, @LabRef, @ResultCode, SYSDATETIME());
        IF @ResultCode IN ('P','R')
            UPDATE hr.Worker SET StatusCode = 'H', ModifiedAt = SYSDATETIME() WHERE WorkerID = @WorkerID;
    COMMIT;
END;
GO
CREATE PROCEDURE hr.usp_DrugScreen_Stats @From date, @To date
AS
BEGIN
    SET NOCOUNT ON;
    SELECT ResultCode, COUNT(*) AS Screens
    FROM   hr.DrugScreen
    WHERE  CollectedOn BETWEEN @From AND @To
    GROUP  BY ResultCode;
END;
GO
/* Called by VoiceLink IVR. Signature agreed with vendor - do not change. */
CREATE PROCEDURE hr.usp_IVR_Verify @Last4 char(4), @DOB date
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, FirstName, PreferredLang, StatusCode
    FROM   hr.Worker
    WHERE  SSNLast4 = @Last4
      AND  DateOfBirth = @DOB
      AND  StatusCode IN ('A','H','P');
END;
GO
CREATE PROCEDURE hr.usp_Placement_Eligible @SiteID int, @JobCode varchar(10)
AS
BEGIN
    SET NOCOUNT ON;
    /* active, not currently placed, latest screen negative */
    SELECT w.WorkerID, w.LastName, w.FirstName, w.MobilePhone, w.PreferredLang
    FROM   hr.Worker w
    CROSS  APPLY (SELECT TOP (1) ds.ResultCode, ds.CollectedOn
                  FROM hr.DrugScreen ds WHERE ds.WorkerID = w.WorkerID
                  ORDER BY ds.CollectedOn DESC, ds.DrugScreenID DESC) s
    WHERE  w.StatusCode = 'A'
      AND  s.ResultCode = 'N'
      AND  s.CollectedOn >= DATEADD(MONTH, -12, CAST(SYSDATETIME() AS date))
      AND  NOT EXISTS (SELECT 1 FROM hr.vw_CurrentPlacement cp WHERE cp.WorkerID = w.WorkerID)
      AND  EXISTS (SELECT 1 FROM hr.Placement h WHERE h.WorkerID = w.WorkerID AND h.JobCode = @JobCode);
END;
GO
CREATE PROCEDURE hr.usp_Placement_End @PlacementID int, @EndDate date
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Placement SET EndDate = @EndDate WHERE PlacementID = @PlacementID;
END;
GO
CREATE PROCEDURE hr.usp_Placement_Start
    @WorkerID int, @SiteID int, @JobCode varchar(10), @ShiftCode char(1), @StartDate date, @PayRate decimal(9,4)
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    IF NOT EXISTS (SELECT 1 FROM hr.Worker WHERE WorkerID = @WorkerID AND StatusCode = 'A')
        THROW 51021, 'Worker is not active.', 1;
    INSERT hr.Placement (WorkerID, SiteID, JobCode, ShiftCode, StartDate, PayRate)
    VALUES (@WorkerID, @SiteID, @JobCode, @ShiftCode, @StartDate, @PayRate);
    SELECT CAST(SCOPE_IDENTITY() AS int) AS PlacementID;
END;
GO
CREATE PROCEDURE hr.usp_Report_Minors @AsOf date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET @AsOf = ISNULL(@AsOf, CAST(SYSDATETIME() AS date));
    SELECT cp.SiteCode, cp.ShiftCode, cp.JobCode, w.WorkerID, w.LastName, w.FirstName, w.DateOfBirth,
           DATEADD(YEAR, 18, w.DateOfBirth) AS Turns18
    FROM   hr.Worker w
    JOIN   hr.vw_CurrentPlacement cp ON cp.WorkerID = w.WorkerID
    WHERE  w.StatusCode = 'A'
      AND  w.DateOfBirth > DATEADD(YEAR, -18, @AsOf)
    ORDER  BY cp.SiteCode, w.LastName;
END;
GO
CREATE PROCEDURE hr.usp_Restriction_Save
    @WorkerID int, @RestrictionNotes nvarchar(max), @StartDate date, @EndDate date, @EnteredBy varchar(40)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT hr.MedicalRestriction (WorkerID, RestrictionNotes, StartDate, EndDate, EnteredBy)
    VALUES (@WorkerID, @RestrictionNotes, @StartDate, @EndDate, @EnteredBy);
END;
GO
CREATE PROCEDURE hr.usp_Restriction_Search @Words nvarchar(200)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT m.RestrictionID, m.WorkerID, w.LastName, w.FirstName, m.RestrictionNotes, m.StartDate
    FROM   hr.MedicalRestriction m
    JOIN   hr.Worker w ON w.WorkerID = m.WorkerID
    WHERE  CONTAINS(m.RestrictionNotes, @Words)
      AND  (m.EndDate IS NULL);
END;
GO
CREATE PROCEDURE hr.usp_Site_List
AS
    SELECT SiteID, SiteCode, SiteName, County, StateCode FROM ref.Site WHERE IsActive = 1 ORDER BY SiteCode;
GO
CREATE PROCEDURE hr.usp_SiteRoster @SiteID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT cp.ShiftCode, cp.JobCode, v.WorkerID, v.LastName, v.FirstName, v.MobilePhone, v.PreferredLang,
           CASE WHEN v.Age < 18 THEN 'Y' ELSE '' END AS MinorFlag
    FROM   hr.vw_CurrentPlacement cp
    JOIN   hr.vw_WorkerDirectory v ON v.WorkerID = cp.WorkerID
    WHERE  cp.SiteID = @SiteID
    ORDER  BY cp.ShiftCode, v.LastName;
END;
GO
CREATE PROCEDURE hr.usp_WorkAuth_Expiring @Within int = 60
AS
BEGIN
    SET NOCOUNT ON;
    SELECT a.WorkAuthDocID, a.WorkerID, w.LastName, w.FirstName, a.DocTypeCode, a.DocNumber, a.ExpirationDate
    FROM   hr.WorkAuthDoc a
    JOIN   hr.Worker w ON w.WorkerID = a.WorkerID AND w.StatusCode IN ('A','P')
    WHERE  a.ExpirationDate BETWEEN CAST(SYSDATETIME() AS date) AND DATEADD(DAY, @Within, CAST(SYSDATETIME() AS date));
END;
GO
CREATE PROCEDURE hr.usp_WorkAuth_Save
    @WorkerID int, @DocTypeCode char(3), @DocNumber varchar(20), @IssuingBody varchar(60),
    @ExpirationDate date, @VerifiedBy varchar(40)
AS
BEGIN
    SET NOCOUNT ON;
    SET @DocNumber = UPPER(LTRIM(RTRIM(@DocNumber)));        -- LC 2023-03: stop lower case creeping in
    INSERT hr.WorkAuthDoc (WorkerID, DocTypeCode, DocNumber, IssuingBody, ExpirationDate, VerifiedBy, VerifiedAt)
    VALUES (@WorkerID, @DocTypeCode, @DocNumber, @IssuingBody, @ExpirationDate, @VerifiedBy, SYSDATETIME());
END;
GO
CREATE PROCEDURE hr.usp_WorkAuth_Search @DocNumber varchar(20)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT a.WorkAuthDocID, a.WorkerID, w.LastName, w.FirstName, a.DocTypeCode, a.DocNumber, a.ExpirationDate
    FROM   hr.WorkAuthDoc a
    JOIN   hr.Worker w ON w.WorkerID = a.WorkerID
    WHERE  a.DocNumber LIKE @DocNumber + '%';
END;
GO
CREATE PROCEDURE hr.usp_Worker_FindByLast4 @Last4 char(4), @LastName varchar(50)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, LastName, FirstName, DateOfBirth, StatusCode
    FROM   hr.Worker
    WHERE  SSNLast4 = @Last4
      AND  LastName LIKE @LastName + '%'
    ORDER  BY LastName, FirstName;
END;
GO
CREATE PROCEDURE hr.usp_Worker_FindBySSN @SSN varchar(11)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, LastName, FirstName, DateOfBirth, StatusCode
    FROM   hr.Worker
    WHERE  REPLACE(SSN, '-', '') = REPLACE(@SSN, '-', '');
END;
GO
CREATE PROCEDURE hr.usp_Worker_GetProfile @WorkerID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, dbo.fn_FormatSSN(SSN) AS SSN, LastName, FirstName, MiddleName, DateOfBirth, Email, MobilePhone,
           AddressLine1, City, StateCode, PostalCode, PreferredLang, HireDate, SeparationDate, StatusCode
    FROM   hr.Worker WHERE WorkerID = @WorkerID;
END;
GO
CREATE PROCEDURE hr.usp_Worker_Insert
    @SSN varchar(11), @LastName varchar(50), @FirstName varchar(50), @MiddleName varchar(30),
    @DateOfBirth date, @HireDate date, @PreferredLang char(2), @WorkerID int OUTPUT
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    BEGIN TRY
        INSERT hr.Worker (SSN, LastName, FirstName, MiddleName, DateOfBirth, HireDate, PreferredLang)
        VALUES (@SSN, @LastName, @FirstName, @MiddleName, @DateOfBirth, @HireDate, @PreferredLang);
        SET @WorkerID = CAST(SCOPE_IDENTITY() AS int);
    END TRY
    BEGIN CATCH
        DECLARE @n int = ERROR_NUMBER(), @m nvarchar(1800) = ERROR_MESSAGE();
        IF XACT_STATE() <> 0 ROLLBACK;
        INSERT dbo.ErrorLog (ProcName, ErrorNumber, Message)
        VALUES (N'hr.usp_Worker_Insert', @n, N'Insert failed for ' + @SSN + N' ' + @LastName + N': ' + @m);
        IF @n IN (2601, 2627) THROW 51001, 'A worker with this SSN already exists.', 1;
        THROW;
    END CATCH;
END;
GO
/* Moves all child rows from the duplicate to the kept worker, then deletes the duplicate */
CREATE PROCEDURE hr.usp_Worker_Merge @KeepID int, @DuplicateID int
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    BEGIN TRAN;
        UPDATE hr.WorkerContact      SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.WorkAuthDoc        SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.MedicalRestriction SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.DrugScreen         SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.Placement          SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE pay.DirectDeposit     SET WorkerID = @KeepID, PriorityNo = PriorityNo + 10 WHERE WorkerID = @DuplicateID;
        UPDATE pay.GarnishmentOrder  SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE pay.PayCheck          SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE pay.WorkerDeduction   SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        DELETE hr.Worker WHERE WorkerID = @DuplicateID;
    COMMIT;
END;
GO
CREATE PROCEDURE hr.usp_Worker_SetStatus @WorkerID int, @StatusCode char(1), @SeparationDate date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Worker SET StatusCode = @StatusCode, SeparationDate = @SeparationDate, ModifiedAt = SYSDATETIME()
    WHERE  WorkerID = @WorkerID;
END;
GO
/* Called by the timeclock gateway on every badge-in */
CREATE PROCEDURE hr.usp_Worker_TouchPunch @WorkerID int, @PunchAt datetime2(0)
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Worker SET LastPunchAt = @PunchAt WHERE WorkerID = @WorkerID;
END;
GO
CREATE PROCEDURE hr.usp_Worker_Update
    @WorkerID int, @LastName varchar(50), @FirstName varchar(50), @MiddleName varchar(30), @DateOfBirth date,
    @Email varchar(120), @MobilePhone varchar(16), @AddressLine1 varchar(80), @City varchar(40),
    @StateCode char(2), @PostalCode varchar(10)
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Worker
    SET    LastName = @LastName, FirstName = @FirstName, MiddleName = @MiddleName, DateOfBirth = @DateOfBirth,
           Email = @Email, MobilePhone = @MobilePhone, AddressLine1 = @AddressLine1, City = @City,
           StateCode = @StateCode, PostalCode = @PostalCode, ModifiedAt = SYSDATETIME()
    WHERE  WorkerID = @WorkerID;
END;
GO

/* ---------------------------- intg ---------------------------------- */
CREATE PROCEDURE intg.usp_Inbound_Purge @KeepDays int = 90
AS
BEGIN
    SET NOCOUNT ON;
    DELETE intg.InboundFile WHERE ProcessedAt < DATEADD(DAY, -@KeepDays, SYSDATETIME());
END;
GO
CREATE PROCEDURE intg.usp_ProcessInbound
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    DECLARE @id int, @p nvarchar(max), @wid int;
    DECLARE c CURSOR LOCAL FAST_FORWARD FOR
        SELECT InboundFileID, RawPayload FROM intg.InboundFile WHERE ProcessedAt IS NULL ORDER BY ReceivedAt;
    OPEN c; FETCH NEXT FROM c INTO @id, @p;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        BEGIN TRY
            BEGIN TRAN;
            SET @wid = NULL;
            SELECT @wid = WorkerID FROM hr.Worker
            WHERE  REPLACE(SSN,'-','') = REPLACE(JSON_VALUE(@p,'$.person.taxId'),'-','');

            IF @wid IS NULL
            BEGIN
                INSERT hr.Worker (SSN, LastName, FirstName, DateOfBirth, HireDate, PreferredLang)
                SELECT j.taxId, j.lastName, j.firstName, j.birth, j.hire, ISNULL(j.lang,'EN')
                FROM   OPENJSON(@p, '$.person') WITH (taxId char(11), lastName varchar(50), firstName varchar(50),
                                                      birth date, hire date, lang char(2)) j;
                SET @wid = CAST(SCOPE_IDENTITY() AS int);
            END;

            INSERT hr.WorkAuthDoc (WorkerID, DocTypeCode, DocNumber, ExpirationDate, VerifiedBy, VerifiedAt)
            SELECT @wid, j.docType, UPPER(j.docNo), j.expires, 'INBOUND', SYSDATETIME()
            FROM   OPENJSON(@p, '$.i9') WITH (docType char(3), docNo varchar(20), expires date) j;

            IF JSON_VALUE(@p,'$.deposit.routing') IS NOT NULL
               AND NOT EXISTS (SELECT 1 FROM pay.DirectDeposit WHERE WorkerID = @wid)
                INSERT pay.DirectDeposit (WorkerID, RoutingNumber, AccountNumber, AccountType, ModifiedBy, ModifiedAt)
                VALUES (@wid, JSON_VALUE(@p,'$.deposit.routing'), JSON_VALUE(@p,'$.deposit.account'),
                        ISNULL(JSON_VALUE(@p,'$.deposit.type'),'C'), 'INBOUND', SYSDATETIME());

            UPDATE intg.InboundFile SET ProcessedAt = SYSDATETIME(), ResultText = CONCAT('OK ', @wid) WHERE InboundFileID = @id;
            COMMIT;
        END TRY
        BEGIN CATCH
            DECLARE @m nvarchar(1900) = ERROR_MESSAGE(), @n int = ERROR_NUMBER();
            IF XACT_STATE() <> 0 ROLLBACK;
            INSERT dbo.ErrorLog (ProcName, ErrorNumber, Message) VALUES (N'intg.usp_ProcessInbound', @n, CONCAT(N'File ', @id, N': ', @m));
            UPDATE intg.InboundFile SET ProcessedAt = SYSDATETIME(), ResultText = LEFT(CONCAT('FAILED ', @m), 400) WHERE InboundFileID = @id;
        END CATCH;
        FETCH NEXT FROM c INTO @id, @p;
    END;
    CLOSE c; DEALLOCATE c;
END;
GO

/* ---------------------------- pay ----------------------------------- */
CREATE PROCEDURE pay.usp_ACH_Build @PayPeriodID int, @BatchNo int
AS
BEGIN
    SET NOCOUNT ON;
    /* NACHA entry detail (type 6) records. Header, batch and control records are added by the package. */
    SELECT '6'
         + CASE d.AccountType WHEN 'S' THEN '32' ELSE '22' END
         + d.RoutingNumber
         + LEFT(d.AccountNumber + SPACE(17), 17)
         + RIGHT('0000000000' + CAST(CAST(ROUND(pc.NetPay * d.DepositPct, 0) AS bigint) AS varchar(10)), 10)
         + LEFT(CAST(w.WorkerID AS varchar(15)) + SPACE(15), 15)
         + LEFT(w.LastName + ' ' + w.FirstName + SPACE(22), 22)
         + '  0' + '12510574'
         + RIGHT('0000000' + CAST(ROW_NUMBER() OVER (ORDER BY pc.PayCheckID, d.PriorityNo) AS varchar(7)), 7) AS Rec
    FROM   pay.PayCheck pc
    JOIN   hr.Worker w         ON w.WorkerID = pc.WorkerID
    JOIN   pay.DirectDeposit d ON d.WorkerID = pc.WorkerID AND d.StatusCode = 'A'
    WHERE  pc.PayPeriodID = @PayPeriodID
      AND  pc.PayMethod = 'D'
      AND  d.AccountNumber <> ''
    ORDER  BY pc.PayCheckID, d.PriorityNo;
END;
GO
CREATE PROCEDURE pay.usp_Deduction_Set
    @WorkerID int, @DeductionCode varchar(6), @Amount decimal(9,2), @Pct decimal(5,2), @StartDate date
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE pay.WorkerDeduction SET EndDate = DATEADD(DAY, -1, @StartDate)
    WHERE  WorkerID = @WorkerID AND DeductionCode = @DeductionCode AND EndDate IS NULL;
    INSERT pay.WorkerDeduction (WorkerID, DeductionCode, Amount, Pct, StartDate)
    VALUES (@WorkerID, @DeductionCode, @Amount, @Pct, @StartDate);
END;
GO
CREATE PROCEDURE pay.usp_DirectDeposit_DupCheck
AS
BEGIN
    SET NOCOUNT ON;
    SELECT d.RoutingNumber, d.AccountNumber, COUNT(DISTINCT d.WorkerID) AS Workers,
           STRING_AGG(CAST(d.WorkerID AS varchar(10)), ', ') AS WorkerIDs
    FROM   pay.DirectDeposit d
    WHERE  d.StatusCode = 'A' AND d.AccountNumber <> ''
    GROUP  BY d.RoutingNumber, d.AccountNumber
    HAVING COUNT(DISTINCT d.WorkerID) > 1;
END;
GO
CREATE PROCEDURE pay.usp_DirectDeposit_Get @WorkerID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT * FROM pay.vw_ActiveDeposit WHERE WorkerID = @WorkerID ORDER BY PriorityNo;
END;
GO
CREATE PROCEDURE pay.usp_DirectDeposit_Save
    @WorkerID int, @PriorityNo tinyint, @RoutingNumber char(9), @AccountNumber varchar(17),
    @AccountType char(1), @DepositPct decimal(5,2), @User varchar(40)
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    IF NOT EXISTS (SELECT 1 FROM ref.BankRouting WHERE RoutingNumber = @RoutingNumber AND AchEligible = 1)
        THROW 51010, 'Routing number not found or not ACH eligible.', 1;
    BEGIN TRAN;
        UPDATE pay.DirectDeposit
        SET    RoutingNumber = @RoutingNumber, AccountNumber = @AccountNumber, AccountType = @AccountType,
               DepositPct = @DepositPct, StatusCode = 'A', ModifiedBy = @User, ModifiedAt = SYSDATETIME()
        OUTPUT deleted.DirectDepositID, deleted.WorkerID, deleted.RoutingNumber, deleted.AccountNumber,
               deleted.AccountType, deleted.DepositPct, deleted.StatusCode, @User, SYSDATETIME()
        INTO   pay.DirectDepositHistory (DirectDepositID, WorkerID, RoutingNumber, AccountNumber,
               AccountType, DepositPct, StatusCode, ReplacedBy, ReplacedAt)
        WHERE  WorkerID = @WorkerID AND PriorityNo = @PriorityNo;
        IF @@ROWCOUNT = 0
            INSERT pay.DirectDeposit (WorkerID, PriorityNo, RoutingNumber, AccountNumber, AccountType, DepositPct, ModifiedBy, ModifiedAt)
            VALUES (@WorkerID, @PriorityNo, @RoutingNumber, @AccountNumber, @AccountType, @DepositPct, @User, SYSDATETIME());
    COMMIT;
END;
GO
CREATE PROCEDURE pay.usp_Garnishment_ListByWorker @WorkerID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT OrderID, CaseNumber, IssuingCourt, OrderType, ReceivedOn, AmountOwed, WithholdPct, ReleasedOn
    FROM   pay.GarnishmentOrder WHERE WorkerID = @WorkerID ORDER BY ReceivedOn;
END;
GO
CREATE PROCEDURE pay.usp_Garnishment_Match
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE g
    SET    g.WorkerID = w.WorkerID, g.MatchedAt = SYSDATETIME()
    FROM   pay.GarnishmentOrder g
    JOIN   hr.Worker w ON REPLACE(w.SSN, '-', '') = g.DebtorSSN
    WHERE  g.WorkerID IS NULL AND g.ReleasedOn IS NULL;
END;
GO
CREATE PROCEDURE pay.usp_PayCheck_Post
    @WorkerID int, @PayPeriodID int, @GrossPay decimal(11,2), @NetPay decimal(11,2), @PayMethod char(1)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT pay.PayCheck (WorkerID, PayPeriodID, GrossPay, NetPay, PayMethod, PostedAt)
    VALUES (@WorkerID, @PayPeriodID, @GrossPay, @NetPay, @PayMethod, SYSDATETIME());
    SELECT CAST(SCOPE_IDENTITY() AS bigint) AS PayCheckID;
END;
GO
CREATE PROCEDURE pay.usp_PayPeriod_Close @PayPeriodID int
AS
    UPDATE pay.PayPeriod SET StatusCode = 'C' WHERE PayPeriodID = @PayPeriodID AND StatusCode = 'O';
GO
CREATE PROCEDURE pay.usp_PayRegister @PayPeriodID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT pc.PayCheckID, w.WorkerID, w.LastName, w.FirstName, pc.GrossPay, pc.NetPay, pc.PayMethod
    FROM   pay.PayCheck pc JOIN hr.Worker w ON w.WorkerID = pc.WorkerID
    WHERE  pc.PayPeriodID = @PayPeriodID ORDER BY w.LastName, w.FirstName;
END;
GO
CREATE PROCEDURE pay.usp_W2_Extract @TaxYear smallint
AS
BEGIN
    SET NOCOUNT ON;
    /* EFW2 RW records, positions 1-254; package pads to 512 and adds RA/RE/RT/RF */
    SELECT CAST('RW' + CAST(s.SSN AS char(9)) + CAST(s.FirstName AS char(15)) + SPACE(15) + CAST(s.LastName AS char(20)) AS char(61))
         + SPACE(126)
         + RIGHT('00000000000' + CAST(CAST(s.Box1Wages   * 100 AS bigint) AS varchar(11)), 11)
         + RIGHT('00000000000' + CAST(CAST(s.Box2FedTax  * 100 AS bigint) AS varchar(11)), 11)
         + RIGHT('00000000000' + CAST(CAST(s.Box3SSWages * 100 AS bigint) AS varchar(11)), 11)
         + RIGHT('00000000000' + CAST(CAST(s.Box4SSTax   * 100 AS bigint) AS varchar(11)), 11)
         + RIGHT('00000000000' + CAST(CAST(s.Box5MedWages* 100 AS bigint) AS varchar(11)), 11)
         + RIGHT('00000000000' + CAST(CAST(s.Box6MedTax  * 100 AS bigint) AS varchar(11)), 11) AS Rec
    FROM   pay.W2Staging s WHERE s.TaxYear = @TaxYear ORDER BY s.WorkerID;
END;
GO
CREATE PROCEDURE pay.usp_W2_Load @TaxYear smallint
AS
BEGIN
    SET NOCOUNT ON;
    DELETE pay.W2Staging WHERE TaxYear = @TaxYear;
    INSERT pay.W2Staging (TaxYear, WorkerID, SSN, LastName, FirstName, Box1Wages, Box2FedTax, Box3SSWages, Box4SSTax, Box5MedWages, Box6MedTax, LoadedAt)
    SELECT @TaxYear, w.WorkerID, REPLACE(w.SSN, '-', ''), w.LastName, w.FirstName,
           SUM(CASE l.LineType WHEN 'FWG' THEN l.Amount ELSE 0 END), SUM(CASE l.LineType WHEN 'FIT' THEN l.Amount ELSE 0 END),
           SUM(CASE l.LineType WHEN 'SWG' THEN l.Amount ELSE 0 END), SUM(CASE l.LineType WHEN 'SST' THEN l.Amount ELSE 0 END),
           SUM(CASE l.LineType WHEN 'MWG' THEN l.Amount ELSE 0 END), SUM(CASE l.LineType WHEN 'MDT' THEN l.Amount ELSE 0 END),
           SYSDATETIME()
    FROM   pay.PayCheck pc
    JOIN   pay.PayPeriod pp    ON pp.PayPeriodID = pc.PayPeriodID AND YEAR(pp.PayDate) = @TaxYear
    JOIN   pay.PayCheckLine l  ON l.PayCheckID = pc.PayCheckID
    JOIN   hr.Worker w         ON w.WorkerID = pc.WorkerID
    GROUP  BY w.WorkerID, REPLACE(w.SSN, '-', ''), w.LastName, w.FirstName;
END;
GO

/* ---------------------------- ref ----------------------------------- */
CREATE PROCEDURE ref.usp_BankRouting_Upsert
    @RoutingNumber char(9), @BankName varchar(80), @City varchar(40), @StateCode char(2), @AchEligible bit
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE ref.BankRouting SET BankName = @BankName, City = @City, StateCode = @StateCode,
           AchEligible = @AchEligible, LoadedAt = SYSDATETIME() WHERE RoutingNumber = @RoutingNumber;
    IF @@ROWCOUNT = 0
        INSERT ref.BankRouting (RoutingNumber, BankName, City, StateCode, AchEligible, LoadedAt)
        VALUES (@RoutingNumber, @BankName, @City, @StateCode, @AchEligible, SYSDATETIME());
END;
GO

/* ---------------------------- rpt ----------------------------------- */
/* Deployed on SQL-RPT-03.BBG_HR_RPT only, reads the replicated tables. Source for report R-114. */
CREATE PROCEDURE rpt.usp_Census @AsOf date
AS
BEGIN
    SET NOCOUNT ON;
    SELECT s.SiteCode,
           CASE WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 18 THEN 'Under 18'
                WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 25 THEN '18-24'
                WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 40 THEN '25-39'
                WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 65 THEN '40-64' ELSE '65+' END AS AgeBand,
           COUNT(*) AS Workers
    FROM   hr.Worker w
    JOIN   hr.Placement p ON p.WorkerID = w.WorkerID AND p.StartDate <= @AsOf AND (p.EndDate IS NULL OR p.EndDate >= @AsOf)
    JOIN   ref.Site s     ON s.SiteID = p.SiteID
    GROUP  BY s.SiteCode,
           CASE WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 18 THEN 'Under 18'
                WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 25 THEN '18-24'
                WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 40 THEN '25-39'
                WHEN dbo.fn_AgeOn(w.DateOfBirth, @AsOf) < 65 THEN '40-64' ELSE '65+' END;
END;
GO
/* Portal "advanced search" screen */
CREATE PROCEDURE rpt.usp_WorkerSearch @Field sysname, @Value nvarchar(100)
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @sql nvarchar(max) =
        N'SELECT TOP (200) WorkerID, LastName, FirstName, StatusCode, LastPunchAt FROM hr.Worker WHERE '
        + QUOTENAME(@Field) + N' LIKE N''' + REPLACE(@Value, '''', '''''') + N'%'' ORDER BY LastName, FirstName;';
    EXEC (@sql);
END;
GO
