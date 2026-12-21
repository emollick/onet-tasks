/* ---------------------------------------------------------------------------
   LumaTest Station Manager 4.2  -  database LumaTest  (server HFI-TEST02)
   Scripted by E. Ryan, 10-Jul-2026. Comments are from the LumaTest
   data dictionary (doc LT-DD-42) unless initialed.
   SQL Server 2019 Express.  Collation: Latin1_General_CI_AS
   Vendor terms: read only. No objects, columns or triggers may be added here.
   --------------------------------------------------------------------------- */

CREATE TABLE lt.Station (
    StationID     int            NOT NULL PRIMARY KEY,
    StationName   nvarchar(20)   NOT NULL,
    SoftwareVer   nvarchar(10)   NOT NULL,
    Location      nvarchar(30)   NULL
);
GO
CREATE TABLE lt.Operator (
    OperatorID    int            NOT NULL PRIMARY KEY,
    LoginName     nvarchar(30)   NOT NULL,
    FullName      nvarchar(60)   NULL,
    BadgeNo       nvarchar(10)   NULL
);
GO
CREATE TABLE lt.TestPlan (
    PlanID        int            NOT NULL PRIMARY KEY,
    PlanCode      nvarchar(20)   NOT NULL,
    Description   nvarchar(80)   NULL,
    MaxIL         decimal(7,3)   NULL,             -- dB, same limit at every wavelength
    MinRL         decimal(7,3)   NULL              -- dB
);
GO
CREATE TABLE lt.TestSession (                      -- one operator, one station, one job
    SessionID     int            NOT NULL PRIMARY KEY,
    StationID     int            NOT NULL REFERENCES lt.Station(StationID),
    OperatorID    int            NOT NULL REFERENCES lt.Operator(OperatorID),
    PlanID        int            NOT NULL REFERENCES lt.TestPlan(PlanID),
    JobText       nvarchar(40)   NULL,             -- free text at the station
    PartText      nvarchar(40)   NULL,             -- free text at the station
    StartedUtc    datetime2(3)   NOT NULL,
    EndedUtc      datetime2(3)   NULL,
    Status        tinyint        NOT NULL          -- 0 open, 1 complete, 2 aborted
);
GO
CREATE TABLE lt.UnitResult (                       -- one attempt at one unit
    UnitResultID  bigint         NOT NULL PRIMARY KEY,   -- assigned when the station syncs, which may be
                                                         -- later than the test if the network was down
    SessionID     int            NOT NULL REFERENCES lt.TestSession(SessionID),
    SerialText    nvarchar(40)   NOT NULL,         -- scanned or typed
    AttemptNo     int            NOT NULL,         -- counts per station; restarts at 1 on another station
    TestedUtc     datetime2(3)   NOT NULL,
    Result        char(1)        NOT NULL,         -- P pass, F fail, A abandoned by operator
    FailCode      nvarchar(5)    NULL,             -- IL, RL, VIS (end-face inspection, done before any reading)
    VoidFlag      bit            NOT NULL DEFAULT 0,
    VoidReason    nvarchar(80)   NULL
);
GO
CREATE TABLE lt.Measurement (
    MeasurementID bigint         NOT NULL PRIMARY KEY,
    UnitResultID  bigint         NOT NULL REFERENCES lt.UnitResult(UnitResultID),
    EndLabel      char(1)        NOT NULL,         -- A or B
    FiberNo       smallint       NOT NULL,
    WavelengthNm  smallint       NOT NULL,
    MeasType      char(2)        NOT NULL,         -- IL insertion loss, RL return loss
    Value         decimal(7,3)   NOT NULL          -- dB. Software 3.x writes RL as reflectance (negative);
                                                   -- 4.x writes it as return loss (positive)
);
GO
CREATE INDEX IX_Measurement_UnitResult ON lt.Measurement (UnitResultID);
CREATE INDEX IX_UnitResult_Session     ON lt.UnitResult (SessionID);
CREATE INDEX IX_TestSession_Ended      ON lt.TestSession (EndedUtc);
GO
