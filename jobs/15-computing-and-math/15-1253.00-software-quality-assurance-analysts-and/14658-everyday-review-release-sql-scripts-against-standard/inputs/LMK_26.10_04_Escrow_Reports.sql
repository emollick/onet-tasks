/* ------------------------------------------------------------------------
   Script    : LMK_26.10_04_Escrow_Reports.sql
   Objects   : rpt.usp_EscrowTrialBalance, rpt.vw_OutstandingCheck
   Ticket    : LMK-4431, LMK-4433
   Author    : Albert Rojas
   Date      : 2022-08-30
   Purpose   : Escrow trial balance by account and file, and the list of
               outstanding checks used for the monthly reconciliation.
   Cursor    : The trial balance steps through one bank account at a time.
               See waiver W-2026-03.

   Change history
   Date        Ticket     By         Change
   2022-08-30  LMK-3402   ARojas     Trial balance, first version
   2023-06-12  LMK-3688   ARojas     Office filter
   2026-09-29  LMK-4431   ARojas     Trial balance: caller chooses sort column
   2026-10-01  LMK-4433   ARojas     Outstanding check view, first version
   ------------------------------------------------------------------------ */
USE LMK;
GO

CREATE OR ALTER PROCEDURE rpt.usp_EscrowTrialBalance
    @PeriodStart  DATE,
    @PeriodEnd    DATE,
    @OfficeCode   CHAR(3)       = NULL,
    @SortBy       NVARCHAR(128) = N'FileNumber'
AS
BEGIN
    DECLARE @BankAccountId  INT,
            @AccountLast4   CHAR(4),
            @Sql            NVARCHAR(MAX);

    CREATE TABLE #Balance
    (
        BankAccountId    INT          NOT NULL,
        AccountLast4     CHAR(4)      NOT NULL,
        EscrowFileId     INT          NOT NULL,
        FileNumber       VARCHAR(20)  NOT NULL,
        OfficeCode       CHAR(3)      NOT NULL,
        OpeningBalance   MONEY        NOT NULL,
        PeriodReceipts   MONEY        NOT NULL,
        PeriodDisbursed  MONEY        NOT NULL,
        ClosingBalance   MONEY        NULL
    );

    DECLARE AccountCursor CURSOR LOCAL FAST_FORWARD FOR
        SELECT b.BankAccountId, RIGHT(b.AccountNumber, 4)
        FROM esc.BankAccount AS b
        WHERE b.IsActive = 1
        ORDER BY b.BankAccountId;

    OPEN AccountCursor;
    FETCH NEXT FROM AccountCursor INTO @BankAccountId, @AccountLast4;

    WHILE @@FETCH_STATUS = 0
    BEGIN
        /* Ledger amounts are signed: receipts and voids +, disbursements - */
        INSERT INTO #Balance
            (BankAccountId, AccountLast4, EscrowFileId, FileNumber, OfficeCode,
             OpeningBalance, PeriodReceipts, PeriodDisbursed)
        SELECT @BankAccountId,
               @AccountLast4,
               f.EscrowFileId,
               f.FileNumber,
               f.OfficeCode,
               SUM(CASE WHEN l.PostedOn < @PeriodStart
                        THEN l.Amount ELSE 0 END),
               SUM(CASE WHEN l.PostedOn BETWEEN @PeriodStart AND @PeriodEnd
                         AND l.EntryType = 'R'
                        THEN l.Amount ELSE 0 END),
               SUM(CASE WHEN l.PostedOn BETWEEN @PeriodStart AND @PeriodEnd
                         AND l.EntryType IN ('D', 'V')
                        THEN l.Amount ELSE 0 END)
        FROM esc.EscrowFile AS f WITH (NOLOCK),
             esc.EscrowLedger AS l WITH (NOLOCK)
        WHERE l.EscrowFileId = f.EscrowFileId
          AND l.BankAccountId = @BankAccountId
          AND l.PostedOn <= @PeriodEnd
          AND ISNULL(f.ClosedOn, '99991231') >= @PeriodStart
        GROUP BY f.EscrowFileId, f.FileNumber, f.OfficeCode;

        FETCH NEXT FROM AccountCursor INTO @BankAccountId, @AccountLast4;
    END;

    CLOSE AccountCursor;
    DEALLOCATE AccountCursor;

    UPDATE #Balance
    SET ClosingBalance = OpeningBalance + PeriodReceipts + PeriodDisbursed;

    SET @Sql = N'SELECT * FROM #Balance WHERE 1 = 1';

    IF @OfficeCode IS NOT NULL
        SET @Sql = @Sql + N' AND OfficeCode = ''' + @OfficeCode + N'''';

    SET @Sql = @Sql + N' ORDER BY 1, ' + @SortBy;

    EXEC (@Sql);
END;
GO

GRANT EXECUTE ON rpt.usp_EscrowTrialBalance TO role_lmk_report;
GO

CREATE OR ALTER VIEW rpt.vw_OutstandingCheck
AS
SELECT d.DisbursementId,
       f.FileNumber,
       f.OfficeCode,
       RIGHT(b.AccountNumber, 4)                    AS AccountLast4,
       d.CheckNumber,
       d.PayeeName,
       d.Amount,
       d.IssuedOn,
       DATEDIFF(DAY, d.IssuedOn, SYSDATETIME())     AS DaysOutstanding
FROM esc.Disbursement AS d WITH (NOLOCK)
INNER JOIN esc.EscrowFile AS f WITH (NOLOCK)
        ON f.EscrowFileId = d.EscrowFileId
INNER JOIN esc.BankAccount AS b
        ON b.BankAccountId = d.BankAccountId
WHERE d.Method = 'CHK'
  AND d.StatusCode = 'IS';
--AND d.IssuedOn < DATEADD(DAY, -90, SYSDATETIME());
GO

GRANT SELECT ON rpt.vw_OutstandingCheck TO role_lmk_report;
GO
