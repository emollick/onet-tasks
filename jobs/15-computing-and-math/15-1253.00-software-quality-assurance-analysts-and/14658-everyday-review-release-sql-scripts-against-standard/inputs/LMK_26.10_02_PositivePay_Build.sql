/* ------------------------------------------------------------------------
   Script    : LMK_26.10_02_PositivePay_Build.sql
   Object    : esc.sp_BuildPositivePay
   Ticket    : LMK-4412
   Author    : Keoni Oliver
   Date      : 2026-09-24
   Purpose   : Builds one positive pay batch for a bank account and issue
               date. Run nightly by the LMK_PositivePay job, once for each
               active escrow account.

   Change history
   Date        Ticket     By         Change
   2026-09-24  LMK-4412   KOliver    First version
   2026-10-07  LMK-4412   KOliver    E-mail to Escrow Accounting added
   ------------------------------------------------------------------------ */
USE LMK;
GO

CREATE OR ALTER PROCEDURE esc.sp_BuildPositivePay
    @BankAccountId  INT,
    @IssueDate      DATETIME,
    @RunBy          VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @BatchId      INT,
            @ItemCount    INT,
            @TotalAmount  FLOAT,
            @MailSubject  NVARCHAR(255),
            @MailBody     NVARCHAR(MAX);

    BEGIN TRANSACTION;

    /* 1. Batch header */
    INSERT INTO esc.PositivePayBatch
        (BankAccountId, BatchDate, StatusCode, CreatedBy)
    VALUES
        (@BankAccountId, @IssueDate, 'NW', @RunBy);

    SET @BatchId = @@IDENTITY;

    /* 2. One item for each issued check not sent before */
    INSERT INTO esc.PositivePayItem
    SELECT @BatchId,
           d.DisbursementId,
           b.AccountNumber,
           d.CheckNumber,
           d.PayeeName,
           d.Amount,
           d.IssuedOn,
           @RunBy,
           SYSDATETIME()
    FROM esc.Disbursement AS d
    INNER JOIN esc.BankAccount AS b
            ON b.BankAccountId = d.BankAccountId
    WHERE d.BankAccountId = @BankAccountId
      AND d.Method = 'CHK'
      AND d.StatusCode = 'IS'
      AND d.IsPositivePaySent = 0
      AND DATEDIFF(DAY, d.IssuedOn, @IssueDate) = 0;

    /* 3. Control totals for the bank's trailer record */
    SELECT @ItemCount   = COUNT(*),
           @TotalAmount = COALESCE(SUM(i.Amount), 0)
    FROM esc.PositivePayItem AS i
    WHERE i.PositivePayBatchId = @BatchId;

    UPDATE esc.PositivePayBatch
    SET ItemCount   = @ItemCount,
        TotalAmount = @TotalAmount,
        ModifiedBy  = @RunBy,
        ModifiedOn  = SYSDATETIME()
    WHERE PositivePayBatchId = @BatchId;

    /* 4. Flag the checks so they are not picked up again */
    UPDATE d
    SET d.IsPositivePaySent = 1,
        d.ModifiedBy        = @RunBy,
        d.ModifiedOn        = SYSDATETIME()
    FROM esc.Disbursement AS d
    INNER JOIN esc.PositivePayItem AS i
            ON i.DisbursementId = d.DisbursementId
    WHERE i.PositivePayBatchId = @BatchId;

    /* 5. Tell Escrow Accounting the batch is ready */
    SET @MailSubject = N'Positive pay batch ' + CAST(@BatchId AS NVARCHAR(12)) + N' ready';
    SET @MailBody    = CAST(@ItemCount AS NVARCHAR(12)) + N' checks, total '
                     + FORMAT(@TotalAmount, N'N2') + N'.';

    EXEC msdb.dbo.sp_send_dbmail
         @profile_name = N'LMK_Alerts',
         @recipients   = N'escrowaccounting@wornalllandtitle.com',
         @subject      = @MailSubject,
         @body         = @MailBody;

    COMMIT TRANSACTION;

    SELECT @BatchId     AS PositivePayBatchId,
           @ItemCount   AS ItemCount,
           @TotalAmount AS TotalAmount;
END;
GO

GRANT EXECUTE ON esc.sp_BuildPositivePay TO role_lmk_batch;
GO
