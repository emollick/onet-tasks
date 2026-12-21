-- R26-09B script 03 of 03 - mart view for the monthly loss report
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

CREATE OR ALTER VIEW mart.vw_SiteLossMonthly
AS
WITH SiteMonth AS
(
    SELECT  dd.MonthStartDate,
            f.SiteKey,
            QtyDelivered = SUM(f.QtyDelivered),
            QtyLost      = SUM(f.QtyLost),
            LossValueAmt = SUM(f.LossValueAmt)
    FROM    dw.FactDeliveryLine AS f
    JOIN    dw.DimDate AS dd
            ON dd.DateKey = f.DeliveryDateKey
    GROUP BY dd.MonthStartDate, f.SiteKey
),
SiteMonthPct AS
(
    SELECT  sm.MonthStartDate,
            sm.SiteKey,
            sm.QtyDelivered,
            sm.QtyLost,
            sm.LossValueAmt,
            LossPct = sm.QtyLost / NULLIF(sm.QtyDelivered, 0) * 100
    FROM    SiteMonth AS sm
)
SELECT  p.MonthStartDate,
        cs.SiteId,
        cs.SiteName,
        cs.CustomerNbr,
        cs.SegmentCd,
        cs.HomePlantCd,
        cs.RouteNbr,
        p.QtyDelivered,
        p.QtyLost,
        LossPct          = CAST(p.LossPct AS decimal(7,2)),
        LossAllowancePct = ISNULL(cs.LossAllowancePct, 0),
        p.LossValueAmt,
        BillableLossAmt  = CAST(CASE
                                    WHEN p.LossPct > ISNULL(cs.LossAllowancePct, 0)
                                    THEN ROUND(p.LossValueAmt
                                               * (p.LossPct - ISNULL(cs.LossAllowancePct, 0))
                                               / p.LossPct, 2)
                                    ELSE 0
                                END AS decimal(12,2))
FROM    SiteMonthPct AS p
JOIN    dw.DimCustomerSite AS cs
        ON cs.SiteKey = p.SiteKey;
GO
