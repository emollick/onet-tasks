/* ------------------------------------------------------------------------
   Script    : LMK_26.10_05_Closing_Tax.sql
   Objects   : cls.ufn_RecordingFee_Get, tax.usp_Form1099S_Extract
   Ticket    : LMK-4419, LMK-4424
   Author    : Danielle Montgomery
   Date      : 2026-09-17
   Purpose   : Recording fee for a document by county and page count, and
               the yearly extract of sellers for Form 1099-S.

   Change history
   Date        Ticket     By          Change
   2023-01-19  LMK-3560   DMontgomery Recording fee, first version
   2026-09-17  LMK-4419   DMontgomery Recording fee: schedule rows now have an
                                      end date, so use the row in force
   2026-10-02  LMK-4424   DMontgomery 1099-S extract, first version
   ------------------------------------------------------------------------ */
USE LMK;
GO

CREATE OR ALTER FUNCTION cls.ufn_RecordingFee_Get
(
    @CountyFips     CHAR(5),
    @DocumentType   VARCHAR(10),
    @PageCount      INT,
    @RecordingDate  DATE
)
RETURNS TABLE
AS
RETURN
(
    SELECT TOP (1)
           s.RecordingFeeScheduleId,
           CAST(s.FirstPageFee
                + CASE WHEN @PageCount > 1
                       THEN (@PageCount - 1) * s.AdditionalPageFee
                       ELSE 0 END AS DECIMAL(19,4)) AS RecordingFee
    FROM cls.RecordingFeeSchedule AS s
    WHERE s.CountyFips = @CountyFips
      AND s.DocumentType = @DocumentType
      AND s.EffectiveFrom <= @RecordingDate
      AND (s.EffectiveTo IS NULL OR s.EffectiveTo >= @RecordingDate)
    ORDER BY s.EffectiveFrom DESC, s.RecordingFeeScheduleId DESC
);
GO

GRANT SELECT ON cls.ufn_RecordingFee_Get TO role_lmk_app;
GO

CREATE OR ALTER PROCEDURE tax.usp_Form1099S_Extract
    @TaxYear  SMALLINT,
    @RunBy    VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY
        /* Sellers on closings not yet reported for the year */
        SELECT c.ClosingId,
               c.ClosingDate,
               p.ClosingPartyId,
               p.TaxpayerId,
               p.FullName,
               p.MailingAddress,
               p.AllocatedProceeds
        INTO #Extract
        FROM cls.Closing AS c
        INNER JOIN ClosingParty AS p
                ON p.ClosingId = c.ClosingId
        WHERE YEAR(c.ClosingDate) = @TaxYear
          AND p.PartyRole = 'SE'
          AND p.AllocatedProceeds >= 600.00
          AND c.ClosingId NOT IN (SELECT g.ClosingId
                                  FROM tax.Form1099SLog AS g
                                  WHERE g.TaxYear = @TaxYear);

        BEGIN TRANSACTION;

        /* Exceptions for Accounting to chase */
        INSERT INTO dbo.ProcessLog
            (ProcessName, LoggedOn, MessageText, CreatedBy)
        SELECT 'Form1099S',
               SYSDATETIME(),
               N'No mailing address for ' + e.FullName
                   + N', TIN ' + COALESCE(e.TaxpayerId, 'not on file'),
               @RunBy
        FROM #Extract AS e
        WHERE e.MailingAddress IS NULL;

        INSERT INTO tax.Form1099SLog
            (TaxYear, ClosingId, ExtractedOn, CreatedBy)
        SELECT DISTINCT @TaxYear, e.ClosingId, SYSDATETIME(), @RunBy
        FROM #Extract AS e;

        COMMIT TRANSACTION;

        SELECT e.ClosingId,
               e.ClosingDate,
               e.TaxpayerId,
               e.FullName,
               e.MailingAddress,
               e.AllocatedProceeds
        FROM #Extract AS e
        ORDER BY e.ClosingDate, e.ClosingId, e.ClosingPartyId;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        EXEC dbo.usp_ErrorLog_Insert;
        THROW;
    END CATCH;
END;
GO

GRANT EXECUTE ON tax.usp_Form1099S_Extract TO role_lmk_batch;
GO
