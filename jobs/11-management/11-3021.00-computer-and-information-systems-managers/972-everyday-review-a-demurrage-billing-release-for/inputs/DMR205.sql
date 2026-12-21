/* ============================================================================
   DMR205   ITEM 340 REVISION 13 - TABLE CHANGES AND RATE LOAD    Version 4.2.0
   Norris Cut Marine Terminals, Inc.   Information Systems - Revenue Systems

   Run once, in the implementation window, before DMR210 and DMR220 are
   promoted.  Database BILLING on NCSQL03.
   Spec FS-DMG-042, sections 4 and 6.

   Part 1 closes Revision 12 at 05/31/2026 and adds Revision 13 from 06/01/2026.
   Part 2 adds four columns to ARInvoiceLine for the dates and tier on each line.

   Note: DMR210 4.1 reads the tariff rows where EffTo IS NULL. DMR210 4.2 reads
   all revisions and uses EffFrom and EffTo.

   Modification log
   04/27/26  ZB  4.2.0  New
   05/14/26  RB         DBA review: transaction and already-loaded check added
   ============================================================================ */
USE BILLING;
GO
SET NOCOUNT ON;
SET XACT_ABORT ON;

IF EXISTS (SELECT 1 FROM dbo.TariffFreeTime WHERE TariffRev = 13)
BEGIN
    RAISERROR('Revision 13 is already loaded. Nothing done.', 16, 1);
    RETURN;
END;

BEGIN TRANSACTION;

/* ---- Part 1: tariff ---------------------------------------------------- */
UPDATE dbo.TariffFreeTime SET EffTo = '20260531' WHERE TariffRev = 12 AND EffTo IS NULL;
UPDATE dbo.TariffRate     SET EffTo = '20260531' WHERE TariffRev = 12 AND EffTo IS NULL;

INSERT INTO dbo.TariffFreeTime (TariffRev, EquipClass, FreeDays, EffFrom, EffTo)
VALUES (13, 'DRY',    4, '20260601', NULL),
       (13, 'REEFER', 2, '20260601', NULL);

INSERT INTO dbo.TariffRate
       (TariffRev, EquipGroup, TierNo, DayFrom, DayTo, DailyRate, EffFrom, EffTo)
VALUES (13, '20DV', 1, 1, 4,    110.00, '20260601', NULL),
       (13, '20DV', 2, 5, 8,    185.00, '20260601', NULL),
       (13, '20DV', 3, 9, NULL, 275.00, '20260601', NULL),
       (13, '40DV', 1, 1, 4,    160.00, '20260601', NULL),
       (13, '40DV', 2, 5, 8,    270.00, '20260601', NULL),
       (13, '40DV', 3, 9, NULL, 400.00, '20260601', NULL),
       (13, '45DV', 1, 1, 4,    180.00, '20260601', NULL),
       (13, '45DV', 2, 5, 8,    305.00, '20260601', NULL),
       (13, '45DV', 3, 9, NULL, 450.00, '20260601', NULL),
       (13, '20RF', 1, 1, 4,    240.00, '20260601', NULL),
       (13, '20RF', 2, 5, 8,    390.00, '20260601', NULL),
       (13, '20RF', 3, 9, NULL, 560.00, '20260601', NULL),
       (13, '40RF', 1, 1, 4,    300.00, '20260601', NULL),
       (13, '40RF', 2, 5, 8,    485.00, '20260601', NULL),
       (13, '40RF', 3, 9, NULL, 700.00, '20260601', NULL);

/* ---- Part 2: invoice line columns -------------------------------------- */
ALTER TABLE dbo.ARInvoiceLine ADD
    TariffRev   smallint NULL,
    TierNo      tinyint  NULL,
    FirstDate   date     NULL,
    LastDate    date     NULL;

COMMIT TRANSACTION;

/* ---- Check ------------------------------------------------------------- */
SELECT TariffRev, COUNT(*) AS RateRows, MIN(EffFrom) AS EffFrom, MAX(EffTo) AS EffTo
FROM   dbo.TariffRate
WHERE  TariffRev IN (12, 13)
GROUP  BY TariffRev;          -- expect 12: 10 rows, 13: 15 rows
GO
