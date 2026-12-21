/* ------------------------------------------------------------------------
   Script    : LMK_26.10_03_VoidCheck.sql
   Object    : esc.VoidCheck
   Ticket    : LMK-2086
   Author    : Marvin Novak
   Date      : 2019-05-14
   Purpose   : Voids an issued escrow check and posts the reversing ledger
               entry. Called from the Disbursements screen.

   Change history
   Date        Ticket     By         Change
   2019-05-14  LMK-2086   MNovak     First version
   2021-11-03  LMK-3157   MNovak     Void reason is now passed in
   2024-02-20  LMK-3846   ARojas     Stop a second reversal on the same check
   ------------------------------------------------------------------------ */
USE LMK;
GO

IF OBJECT_ID(N'esc.VoidCheck', N'P') IS NOT NULL
    DROP PROCEDURE esc.VoidCheck;
GO

CREATE PROCEDURE esc.VoidCheck
    @BankAccountId   INT,
    @CheckNumber     INT,
    @VoidReason      NVARCHAR(200),
    @VoidedBy        VARCHAR(50),
    @SecondApprover  VARCHAR(50) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @DisbursementId  INT,
            @EscrowFileId    INT,
            @Amount          DECIMAL(19,4),
            @ErrorText       NVARCHAR(4000);

    /* Find the check */
    SELECT TOP (1)
           @DisbursementId = d.DisbursementId,
           @EscrowFileId   = d.EscrowFileId,
           @Amount         = d.Amount
    FROM esc.Disbursement AS d WITH (NOLOCK)
    WHERE d.BankAccountId = @BankAccountId
      AND d.CheckNumber = @CheckNumber
      AND d.Method = 'CHK'
      AND d.StatusCode = 'IS';

    IF @DisbursementId IS NULL
    BEGIN
        ;THROW 50010, N'No issued check with that number on this account.', 1;
    END;

    /* Already reversed? */
    IF EXISTS (SELECT 1
               FROM esc.EscrowLedger AS l WITH (NOLOCK)
               WHERE l.DisbursementId = @DisbursementId
                 AND l.EntryType = 'V')
    BEGIN
        ;THROW 50011, N'This check already has a reversing entry.', 1;
    END;

    /* LMK-4427: second approver on large voids */
    IF @Amount > 25000.00
       AND (@SecondApprover IS NULL OR @SecondApprover = @VoidedBy)
    BEGIN
        ;THROW 50012, N'A second approver is needed to void this check.', 1;
    END;

    BEGIN TRY
        BEGIN TRANSACTION;

        UPDATE esc.Disbursement
        SET StatusCode     = 'VD',
            VoidedOn       = SYSDATETIME(),
            VoidedBy       = @VoidedBy,
            VoidApprovedBy = @SecondApprover,
            VoidReason     = @VoidReason,
            ModifiedBy     = @VoidedBy,
            ModifiedOn     = SYSDATETIME()
        WHERE DisbursementId = @DisbursementId;

        -- UPDATE esc.EscrowFile
        -- SET LastActivityOn = SYSDATETIME()
        -- WHERE EscrowFileId = @EscrowFileId;

        INSERT INTO esc.EscrowLedger
            (EscrowFileId, BankAccountId, DisbursementId, EntryType,
             Amount, PostedOn, Memo, CreatedBy)
        VALUES
            (@EscrowFileId, @BankAccountId, @DisbursementId, 'V',
             @Amount, SYSDATETIME(),
             N'Void of check ' + CAST(@CheckNumber AS NVARCHAR(10)), @VoidedBy);

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        SET @ErrorText = ERROR_MESSAGE();
        RAISERROR (@ErrorText, 16, 1);
    END CATCH;
END;
GO

GRANT EXECUTE ON esc.VoidCheck TO role_lmk_app;
GRANT EXECUTE ON esc.VoidCheck TO [WORNALL\svc_escrow];
GO
