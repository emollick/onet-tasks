/* ==========================================================================
   TapLedger 9.2   Schema extract: meters, readings and reading interface
   (c) Corbett Municipal Systems, Inc.      release 9.2.0.417   2025-08-11
   Database collation Latin1_General_BIN
   For reference. Do not run against a live database.
   ========================================================================== */
SET ANSI_NULLS ON
SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE dbo.SVC_LOC (
    LOC_NO        char(8)        NOT NULL,
    ROUTE         char(3)        NOT NULL,
    SEQ           smallint       NOT NULL,
    SVC_ADDR      varchar(40)    NOT NULL,
    STATUS        char(1)        NOT NULL,      -- A active, I inactive
    STATUS_DT     date           NOT NULL,
    RATE_CD       char(2)        NOT NULL,
    CLIENT_CD     char(4)        NOT NULL,      -- CBWA for Cypert Bayou
    CONSTRAINT PK_SVC_LOC PRIMARY KEY CLUSTERED (CLIENT_CD, LOC_NO)
);
GO
CREATE TABLE dbo.MTR (
    MTR_ID        int IDENTITY   NOT NULL CONSTRAINT PK_MTR PRIMARY KEY CLUSTERED,
    CLIENT_CD     char(4)        NOT NULL,
    SERIAL_NO     varchar(12)    NOT NULL,
    LOC_NO        char(8)        NULL,          -- null while in stock
    SIZE_CD       varchar(4)     NOT NULL,
    DIALS         tinyint        NOT NULL,
    MULT          int            NOT NULL CONSTRAINT CK_MTR_MULT CHECK (MULT IN (1,10,100,1000)),
    STATUS        char(1)        NOT NULL,      -- A in service, S stock, R removed
    INST_DT       date           NULL,
    REMV_DT       date           NULL,
    CONSTRAINT UQ_MTR_SERIAL UNIQUE (CLIENT_CD, SERIAL_NO)
);
GO
CREATE TABLE dbo.MTR_UDF (
    MTR_ID        int            NOT NULL CONSTRAINT PK_MTR_UDF PRIMARY KEY CLUSTERED
                                 CONSTRAINT FK_MTR_UDF REFERENCES dbo.MTR (MTR_ID),
    UDF01 varchar(20) NULL, UDF02 varchar(20) NULL, UDF03 varchar(20) NULL,
    UDF04 varchar(20) NULL, UDF05 varchar(20) NULL, UDF06 varchar(20) NULL
);
GO
CREATE TABLE dbo.READ_HIST (
    HIST_ID       int IDENTITY   NOT NULL CONSTRAINT PK_READ_HIST PRIMARY KEY NONCLUSTERED,
    CLIENT_CD     char(4)        NOT NULL,
    LOC_NO        char(8)        NOT NULL,
    CYCLE         char(7)        NOT NULL,      -- yyyy-mm
    TRAN_CD       char(2)        NOT NULL,
    SERIAL_NO     varchar(12)    NOT NULL,
    READ_DT       date           NOT NULL,
    PREV_READ     numeric(7,0)   NOT NULL,
    CUR_READ      numeric(7,0)   NOT NULL,
    USAGE_GAL     int            NOT NULL,
    READ_CD       char(1)        NOT NULL,
    BATCH_NO      int            NOT NULL
);
CREATE CLUSTERED INDEX CX_READ_HIST ON dbo.READ_HIST (CLIENT_CD, LOC_NO, CYCLE, HIST_ID);
GO

/* ---------------------------  reading interface  ------------------------- */
CREATE TABLE dbo.XREAD_HDR (
    BATCH_NO      int IDENTITY   NOT NULL CONSTRAINT PK_XREAD_HDR PRIMARY KEY CLUSTERED,
    CLIENT_CD     char(4)        NOT NULL,
    CYCLE         char(7)        NOT NULL,
    CYCLE_DT      date           NOT NULL,      -- the 15th for CBWA
    SOURCE_CD     varchar(10)    NOT NULL,
    EXP_LINES     int            NOT NULL,
    EXP_HASH      numeric(14,0)  NOT NULL,
    ACT_LINES     int            NOT NULL CONSTRAINT DF_XHDR_AL DEFAULT (0),
    ACT_HASH      numeric(14,0)  NOT NULL CONSTRAINT DF_XHDR_AH DEFAULT (0),
    STATUS        char(1)        NOT NULL CONSTRAINT DF_XHDR_ST DEFAULT ('O'),  -- O open, P posted, X void
    CREATED_BY    sysname        NOT NULL CONSTRAINT DF_XHDR_CB DEFAULT (SUSER_SNAME()),
    CREATED_AT    datetime       NOT NULL CONSTRAINT DF_XHDR_CA DEFAULT (GETDATE())
);
CREATE UNIQUE NONCLUSTERED INDEX UX_XREAD_HDR_OPEN
    ON dbo.XREAD_HDR (CLIENT_CD, CYCLE) WHERE STATUS = 'O';
GO
CREATE TABLE dbo.XREAD_IN (
    BATCH_NO      int            NOT NULL CONSTRAINT FK_XREAD_IN_HDR REFERENCES dbo.XREAD_HDR (BATCH_NO),
    LINE_NO       int            NOT NULL,
    LOC_NO        char(8)        NOT NULL,
    TRAN_CD       char(2)        NOT NULL CONSTRAINT CK_XIN_TC CHECK (TRAN_CD IN ('RD','CO','HD')),
    SERIAL_NO     varchar(12)    NOT NULL,
    READ_DT       date           NOT NULL,
    CUR_READ      numeric(7,0)   NOT NULL,
    READ_CD       char(1)        NOT NULL,
    NEW_SERIAL    varchar(12)    NULL,
    NEW_START     numeric(7,0)   NULL,
    SRC_REF       varchar(40)    NULL,
    PREV_READ     numeric(7,0)   NULL,
    CALC_USAGE    int            NULL,
    HILO_FLG      char(1)        NULL,
    STATUS        char(1)        NOT NULL CONSTRAINT DF_XIN_ST DEFAULT ('N'),   -- N new, V valid, X void
    CONSTRAINT PK_XREAD_IN PRIMARY KEY CLUSTERED (BATCH_NO, LINE_NO)
);
CREATE UNIQUE NONCLUSTERED INDEX UX_XREAD_IN_LOC
    ON dbo.XREAD_IN (BATCH_NO, LOC_NO, TRAN_CD) WHERE STATUS <> 'X';
GO
CREATE TABLE dbo.XREAD_AUDIT (
    AUDIT_ID      int IDENTITY   NOT NULL CONSTRAINT PK_XREAD_AUDIT PRIMARY KEY CLUSTERED,
    BATCH_NO      int            NOT NULL,
    LINE_NO       int            NULL,
    EVENT_CD      char(3)        NOT NULL,
    EVENT_AT      datetime       NOT NULL CONSTRAINT DF_XAUD_AT DEFAULT (GETDATE()),
    EVENT_BY      sysname        NOT NULL CONSTRAINT DF_XAUD_BY DEFAULT (SUSER_SNAME())
);
GO

/* Errors raised by the reading interface
   E07 location not on file or not active        E12 reading outside 3 days of cycle date
   E08 meter not found                           E13 batch has lines not validated
   E09 change-out date outside the cycle         E14 batch does not agree with header
   E10 new meter not in stock                    E15 active location missing from batch
   E11 meter is not the meter at this location   E01-E06 reserved                        */

CREATE TRIGGER dbo.TR_XREAD_HDR_I ON dbo.XREAD_HDR AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.XREAD_AUDIT (BATCH_NO, EVENT_CD) SELECT BATCH_NO, 'OPN' FROM inserted;
END
GO

CREATE TRIGGER dbo.TR_XREAD_IN_I ON dbo.XREAD_IN AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @BATCH_NO int, @LINE_NO int, @LOC_NO char(8), @TRAN_CD char(2), @SERIAL_NO varchar(12),
            @READ_DT date, @CUR numeric(7,0), @READ_CD char(1), @NEW_SERIAL varchar(12), @NEW_START numeric(7,0),
            @CLIENT char(4), @CYCLE_DT date, @PREV numeric(7,0), @DIALS tinyint, @MULT int,
            @USAGE int, @AVG numeric(12,2), @HILO char(1), @MSG varchar(120);

    SELECT @BATCH_NO = BATCH_NO, @LINE_NO = LINE_NO, @LOC_NO = LOC_NO, @TRAN_CD = TRAN_CD,
           @SERIAL_NO = SERIAL_NO, @READ_DT = READ_DT, @CUR = CUR_READ, @READ_CD = READ_CD,
           @NEW_SERIAL = NEW_SERIAL, @NEW_START = NEW_START
      FROM inserted;

    SELECT @CLIENT = CLIENT_CD, @CYCLE_DT = CYCLE_DT FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO;

    IF NOT EXISTS (SELECT 1 FROM dbo.SVC_LOC WHERE CLIENT_CD = @CLIENT AND LOC_NO = @LOC_NO AND STATUS = 'A')
    BEGIN SET @MSG = 'E07 location ' + @LOC_NO; GOTO REJECT; END

    IF @TRAN_CD <> 'HD'
    BEGIN
        SELECT @DIALS = DIALS, @MULT = MULT FROM dbo.MTR WHERE CLIENT_CD = @CLIENT AND SERIAL_NO = @SERIAL_NO;
        IF @DIALS IS NULL BEGIN SET @MSG = 'E08 meter ' + @SERIAL_NO; GOTO REJECT; END

        IF @TRAN_CD = 'CO'
        BEGIN
            IF @READ_DT > @CYCLE_DT OR @READ_DT <= DATEADD(MONTH, -1, @CYCLE_DT)
            BEGIN SET @MSG = 'E09 change-out ' + @LOC_NO; GOTO REJECT; END
            IF NOT EXISTS (SELECT 1 FROM dbo.MTR WHERE CLIENT_CD = @CLIENT AND SERIAL_NO = @NEW_SERIAL AND STATUS = 'S')
            BEGIN SET @MSG = 'E10 new meter ' + ISNULL(@NEW_SERIAL, '(none)'); GOTO REJECT; END
        END

        IF @TRAN_CD = 'RD'
        BEGIN
            IF @READ_CD = 'A' AND ABS(DATEDIFF(DAY, @CYCLE_DT, @READ_DT)) > 3
            BEGIN SET @MSG = 'E12 reading date ' + @LOC_NO; GOTO REJECT; END
            -- meter set in this batch
            SELECT @PREV = NEW_START FROM dbo.XREAD_IN
             WHERE BATCH_NO = @BATCH_NO AND LOC_NO = @LOC_NO AND TRAN_CD = 'CO'
               AND NEW_SERIAL = @SERIAL_NO AND STATUS = 'V';
        END

        IF @PREV IS NULL
            SELECT TOP (1) @PREV = H.CUR_READ
              FROM dbo.READ_HIST H
              JOIN dbo.MTR M ON M.CLIENT_CD = H.CLIENT_CD AND M.SERIAL_NO = H.SERIAL_NO
             WHERE H.CLIENT_CD = @CLIENT AND H.LOC_NO = @LOC_NO AND H.SERIAL_NO = @SERIAL_NO
               AND H.TRAN_CD = 'RD' AND M.LOC_NO = @LOC_NO AND M.STATUS = 'A'
             ORDER BY H.CYCLE DESC, H.HIST_ID DESC;
        IF @PREV IS NULL BEGIN SET @MSG = 'E11 meter ' + @SERIAL_NO + ' at ' + @LOC_NO; GOTO REJECT; END

        SET @USAGE = CASE WHEN @CUR >= @PREV THEN (@CUR - @PREV) * @MULT
                          ELSE (@CUR + POWER(CAST(10 AS bigint), @DIALS) - @PREV) * @MULT END;

        SELECT @AVG = SUM(USAGE_GAL) / NULLIF(COUNT(DISTINCT CYCLE), 0)
          FROM dbo.READ_HIST
         WHERE CLIENT_CD = @CLIENT AND LOC_NO = @LOC_NO
           AND CYCLE >= CONVERT(char(7), DATEADD(MONTH, -12, @CYCLE_DT), 126);
        SET @HILO = CASE WHEN @USAGE > 3 * @AVG THEN 'H'
                         WHEN @TRAN_CD = 'RD' AND @USAGE < 0.25 * @AVG THEN 'L' END;
    END

    UPDATE dbo.XREAD_IN
       SET PREV_READ = @PREV, CALC_USAGE = @USAGE, HILO_FLG = @HILO, STATUS = 'V'
     WHERE BATCH_NO = @BATCH_NO AND LINE_NO = @LINE_NO;

    UPDATE dbo.XREAD_HDR
       SET ACT_LINES = ACT_LINES + 1, ACT_HASH = ACT_HASH + @CUR
     WHERE BATCH_NO = @BATCH_NO;

    INSERT dbo.XREAD_AUDIT (BATCH_NO, LINE_NO, EVENT_CD) VALUES (@BATCH_NO, @LINE_NO, 'VAL');
    RETURN;

REJECT:
    ROLLBACK TRANSACTION;
    RAISERROR (@MSG, 16, 1);
END
GO

CREATE PROCEDURE dbo.XREAD_VOID @BATCH_NO int
AS
BEGIN
    SET NOCOUNT ON;
    IF NOT EXISTS (SELECT 1 FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO AND STATUS = 'O')
    BEGIN RAISERROR ('Batch %d is not open', 16, 1, @BATCH_NO); RETURN 1; END
    BEGIN TRANSACTION;
    UPDATE dbo.XREAD_IN  SET STATUS = 'X' WHERE BATCH_NO = @BATCH_NO;
    UPDATE dbo.XREAD_HDR SET STATUS = 'X' WHERE BATCH_NO = @BATCH_NO;
    INSERT dbo.XREAD_AUDIT (BATCH_NO, EVENT_CD) VALUES (@BATCH_NO, 'VOI');
    COMMIT TRANSACTION;
    RETURN 0;
END
GO

CREATE PROCEDURE dbo.XREAD_POST @BATCH_NO int
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @CLIENT char(4), @CYCLE char(7);
    SELECT @CLIENT = CLIENT_CD, @CYCLE = CYCLE FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO AND STATUS = 'O';
    IF @CLIENT IS NULL BEGIN RAISERROR ('Batch %d is not open', 16, 1, @BATCH_NO); RETURN 1; END

    IF EXISTS (SELECT 1 FROM dbo.XREAD_IN WHERE BATCH_NO = @BATCH_NO AND STATUS <> 'V')
    BEGIN RAISERROR ('E13 batch %d has lines not validated', 16, 1, @BATCH_NO); RETURN 1; END

    IF EXISTS (SELECT 1 FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO AND (ACT_LINES <> EXP_LINES OR ACT_HASH <> EXP_HASH))
    BEGIN RAISERROR ('E14 batch %d does not agree with header', 16, 1, @BATCH_NO); RETURN 1; END

    IF EXISTS (SELECT 1 FROM dbo.SVC_LOC L
                WHERE L.CLIENT_CD = @CLIENT AND L.STATUS = 'A'
                  AND NOT EXISTS (SELECT 1 FROM dbo.XREAD_IN I
                                   WHERE I.BATCH_NO = @BATCH_NO AND I.LOC_NO = L.LOC_NO AND I.TRAN_CD IN ('RD','HD')))
    BEGIN RAISERROR ('E15 batch %d is missing active locations', 16, 1, @BATCH_NO); RETURN 1; END

    BEGIN TRANSACTION;
    UPDATE M SET STATUS = 'R', REMV_DT = I.READ_DT
      FROM dbo.MTR M JOIN dbo.XREAD_IN I ON I.SERIAL_NO = M.SERIAL_NO
     WHERE I.BATCH_NO = @BATCH_NO AND I.TRAN_CD = 'CO' AND M.CLIENT_CD = @CLIENT;
    UPDATE M SET STATUS = 'A', LOC_NO = I.LOC_NO, INST_DT = I.READ_DT
      FROM dbo.MTR M JOIN dbo.XREAD_IN I ON I.NEW_SERIAL = M.SERIAL_NO
     WHERE I.BATCH_NO = @BATCH_NO AND I.TRAN_CD = 'CO' AND M.CLIENT_CD = @CLIENT;
    INSERT dbo.READ_HIST (CLIENT_CD, LOC_NO, CYCLE, TRAN_CD, SERIAL_NO, READ_DT, PREV_READ, CUR_READ, USAGE_GAL, READ_CD, BATCH_NO)
    SELECT @CLIENT, LOC_NO, @CYCLE, TRAN_CD, SERIAL_NO, READ_DT, PREV_READ, CUR_READ, CALC_USAGE, READ_CD, BATCH_NO
      FROM dbo.XREAD_IN WHERE BATCH_NO = @BATCH_NO AND TRAN_CD <> 'HD' ORDER BY LINE_NO;
    UPDATE dbo.XREAD_HDR SET STATUS = 'P' WHERE BATCH_NO = @BATCH_NO;
    INSERT dbo.XREAD_AUDIT (BATCH_NO, EVENT_CD) VALUES (@BATCH_NO, 'PST');
    COMMIT TRANSACTION;
    RETURN 0;
END
GO
/* end of extract */
