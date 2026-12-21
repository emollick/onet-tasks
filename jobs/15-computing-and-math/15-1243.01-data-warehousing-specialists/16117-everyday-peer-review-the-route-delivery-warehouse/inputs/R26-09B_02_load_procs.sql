/* =====================================================================================
   Release   : R26-09B  Route Delivery and Linen Loss
   Script    : 02 of 03 - load procedures
   Contents  : etl.usp_Load_DimCustomerSite
               etl.usp_Load_DimLinenItem
               etl.usp_Load_FactDeliveryLine
   Author    : Abebe Peterson, Sabine Fork Data Partners
   ===================================================================================== */
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* -------------------------------------------------------------------------------------
   Object    : etl.usp_Load_DimCustomerSite
   Purpose   : Nightly Type 2 load of delivery sites from RouteTrak.
   Author    : Abebe Peterson
   Release   : R26-09B

   Change history
   2026-08-26  AP  Created
   2026-09-01  AP  Type 1 columns now overwritten on all versions, per spec v1.3
   2026-09-03  AP  Blank route numbers turned into NULL
   ------------------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_Load_DimCustomerSite
    @BatchId   int,
    @LoadDate  date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @StepId       int,
            @RowsInserted int = 0,
            @RowsUpdated  int = 0,
            @ErrMsg       nvarchar(2048);

    SET @LoadDate = ISNULL(@LoadDate, CAST(SYSDATETIME() AS date));

    EXEC etl.usp_StepStart @BatchId  = @BatchId,
                           @StepName = N'usp_Load_DimCustomerSite',
                           @StepId   = @StepId OUTPUT;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- 1. Working copy of stage. ZZ sites are RouteTrak training accounts.
        SELECT  SiteId           = RTRIM(s.SITE_ID),
                CustomerNbr      = RTRIM(s.CUST_NO),
                SiteName         = LTRIM(RTRIM(s.SITE_NAME)),
                CityName         = NULLIF(LTRIM(RTRIM(s.CITY)), ''),
                StateCd          = NULLIF(s.STATE, ''),
                PostalCd         = NULLIF(RTRIM(s.ZIP), ''),
                SiteStatusCd     = s.STATUS_CD,
                SegmentCd        = s.SEGMENT_CD,
                HomePlantCd      = s.PLANT_CD,
                RouteNbr         = NULLIF(LTRIM(RTRIM(s.ROUTE_NO)), ''),
                PriceGroupCd     = RTRIM(s.PRICE_GROUP),
                LossAllowancePct = s.LOSS_PCT_ALLOW
        INTO    #Src
        FROM    stg.RT_CUSTOMER_SITE AS s
        WHERE   s.SITE_ID NOT LIKE 'ZZ%';

        -- 2. Type 1 columns: overwrite on every version of the site.
        UPDATE  d
        SET     d.CustomerNbr   = s.CustomerNbr,
                d.SiteName      = s.SiteName,
                d.CityName      = s.CityName,
                d.StateCd       = s.StateCd,
                d.PostalCd      = s.PostalCd,
                d.SiteStatusCd  = s.SiteStatusCd,
                d.UpdateBatchId = @BatchId,
                d.UpdateDtm     = SYSDATETIME()
        FROM    dw.DimCustomerSite AS d
        JOIN    #Src AS s
                ON s.SiteId = d.SiteId
        WHERE   EXISTS (SELECT s.CustomerNbr, s.SiteName, s.CityName, s.StateCd, s.PostalCd, s.SiteStatusCd
                        EXCEPT
                        SELECT d.CustomerNbr, d.SiteName, d.CityName, d.StateCd, d.PostalCd, d.SiteStatusCd);

        SET @RowsUpdated = @@ROWCOUNT;

        -- 3. Sites with a Type 2 change.
        SELECT  s.SiteId
        INTO    #Changed
        FROM    #Src AS s
        JOIN    dw.DimCustomerSite AS d
                ON  d.SiteId    = s.SiteId
                AND d.IsCurrent = 1
        WHERE   d.SegmentCd        <> s.SegmentCd
           OR   d.HomePlantCd      <> s.HomePlantCd
           OR   d.RouteNbr         <> s.RouteNbr
           OR   d.LossAllowancePct <> s.LossAllowancePct;

        -- 4. Close the current version.
        UPDATE  d
        SET     d.RowEndDate    = @LoadDate,
                d.IsCurrent     = 0,
                d.UpdateBatchId = @BatchId,
                d.UpdateDtm     = SYSDATETIME()
        FROM    dw.DimCustomerSite AS d
        JOIN    #Changed AS c
                ON c.SiteId = d.SiteId
        WHERE   d.IsCurrent = 1;

        SET @RowsUpdated = @RowsUpdated + @@ROWCOUNT;

        -- 5. Open the new version.
        INSERT INTO dw.DimCustomerSite
               (SiteId, CustomerNbr, SiteName, CityName, StateCd, PostalCd, SiteStatusCd,
                SegmentCd, HomePlantCd, RouteNbr, PriceGroupCd, LossAllowancePct,
                RowStartDate, RowEndDate, IsCurrent, InsertBatchId)
        SELECT  s.SiteId, s.CustomerNbr, s.SiteName, s.CityName, s.StateCd, s.PostalCd, s.SiteStatusCd,
                s.SegmentCd, s.HomePlantCd, s.RouteNbr, s.PriceGroupCd, s.LossAllowancePct,
                @LoadDate, '9999-12-31', 1, @BatchId
        FROM    #Src AS s
        JOIN    #Changed AS c
                ON c.SiteId = s.SiteId;

        SET @RowsInserted = @@ROWCOUNT;

        -- 6. Sites not seen before. First version starts 1900-01-01 (standard 5.3).
        INSERT INTO dw.DimCustomerSite
               (SiteId, CustomerNbr, SiteName, CityName, StateCd, PostalCd, SiteStatusCd,
                SegmentCd, HomePlantCd, RouteNbr, PriceGroupCd, LossAllowancePct,
                RowStartDate, RowEndDate, IsCurrent, InsertBatchId)
        SELECT  s.SiteId, s.CustomerNbr, s.SiteName, s.CityName, s.StateCd, s.PostalCd, s.SiteStatusCd,
                s.SegmentCd, s.HomePlantCd, s.RouteNbr, s.PriceGroupCd, s.LossAllowancePct,
                '1900-01-01', '9999-12-31', 1, @BatchId
        FROM    #Src AS s
        WHERE   NOT EXISTS (SELECT 1 FROM dw.DimCustomerSite AS d WHERE d.SiteId = s.SiteId);

        SET @RowsInserted = @RowsInserted + @@ROWCOUNT;

        COMMIT TRANSACTION;

        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'S',
                             @RowsInserted = @RowsInserted, @RowsUpdated = @RowsUpdated, @RowsDeleted = 0;
    END TRY
    BEGIN CATCH
        SET @ErrMsg = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'F', @ErrorMessage = @ErrMsg;
        THROW;
    END CATCH;
END;
GO

/* -------------------------------------------------------------------------------------
   Object    : etl.usp_Load_DimLinenItem
   Purpose   : Nightly Type 1 load of the linen item master from RouteTrak.
   Author    : Abebe Peterson
   Release   : R26-09B

   Change history
   2026-08-27  AP  Created
   ------------------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_Load_DimLinenItem
    @BatchId   int
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @StepId       int,
            @RowsInserted int = 0,
            @RowsUpdated  int = 0,
            @ErrMsg       nvarchar(2048);

    EXEC etl.usp_StepStart @BatchId  = @BatchId,
                           @StepName = N'usp_Load_DimLinenItem',
                           @StepId   = @StepId OUTPUT;

    BEGIN TRY
        BEGIN TRANSACTION;

        SELECT  ItemNbr            = RTRIM(i.ITEM_NO),
                ItemDesc           = LTRIM(RTRIM(i.ITEM_DESC)),
                CategoryCd         = i.CATEGORY_CD,
                StdWeightLb        = ISNULL(i.STD_WT_LB, 0),
                ReplacementCostAmt = ISNULL(i.REPL_COST, 0),
                RfidFlag           = CASE WHEN i.RFID_FLG = 'Y' THEN 'Y' ELSE 'N' END
        INTO    #Src
        FROM    stg.RT_ITEM AS i;

        UPDATE  d
        SET     d.ItemDesc           = s.ItemDesc,
                d.CategoryCd         = s.CategoryCd,
                d.StdWeightLb        = s.StdWeightLb,
                d.ReplacementCostAmt = s.ReplacementCostAmt,
                d.RfidFlag           = s.RfidFlag,
                d.UpdateBatchId      = @BatchId,
                d.UpdateDtm          = SYSDATETIME()
        FROM    dw.DimLinenItem AS d
        JOIN    #Src AS s
                ON s.ItemNbr = d.ItemNbr
        WHERE   EXISTS (SELECT s.ItemDesc, s.CategoryCd, s.StdWeightLb, s.ReplacementCostAmt, s.RfidFlag
                        EXCEPT
                        SELECT d.ItemDesc, d.CategoryCd, d.StdWeightLb, d.ReplacementCostAmt, d.RfidFlag);

        SET @RowsUpdated = @@ROWCOUNT;

        INSERT INTO dw.DimLinenItem
               (ItemNbr, ItemDesc, CategoryCd, StdWeightLb, ReplacementCostAmt, RfidFlag, InsertBatchId)
        SELECT  s.ItemNbr, s.ItemDesc, s.CategoryCd, s.StdWeightLb, s.ReplacementCostAmt, s.RfidFlag, @BatchId
        FROM    #Src AS s
        WHERE   NOT EXISTS (SELECT 1 FROM dw.DimLinenItem AS d WHERE d.ItemNbr = s.ItemNbr);

        SET @RowsInserted = @@ROWCOUNT;

        COMMIT TRANSACTION;

        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'S',
                             @RowsInserted = @RowsInserted, @RowsUpdated = @RowsUpdated, @RowsDeleted = 0;
    END TRY
    BEGIN CATCH
        SET @ErrMsg = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'F', @ErrorMessage = @ErrMsg;
        THROW;
    END CATCH;
END;
GO

/* -------------------------------------------------------------------------------------
   Object    : etl.usp_Load_FactDeliveryLine
   Purpose   : Nightly incremental load of delivery ticket lines. Tickets touched since
               the last run are deleted from the fact and put back in full.
   Author    : Abebe Peterson
   Release   : R26-09B

   Change history
   2026-08-31  AP  Created
   2026-09-03  AP  Pound-priced lines use standard weight (BR-10)
   2026-09-08  AP  Added LINE_TYPE filter, fuel surcharge lines were coming in
   ------------------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_Load_FactDeliveryLine
    @BatchId   int
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @StepId       int,
            @FromDtm      datetime2(3),
            @RowsInserted int = 0,
            @RowsDeleted  int = 0,
            @ErrMsg       nvarchar(2048);

    EXEC etl.usp_StepStart @BatchId  = @BatchId,
                           @StepName = N'usp_Load_FactDeliveryLine',
                           @StepId   = @StepId OUTPUT;

    BEGIN TRY
        SELECT  @FromDtm = w.WatermarkDtm
        FROM    etl.LoadWatermark AS w
        WHERE   w.ProcessName = 'FactDeliveryLine';

        BEGIN TRANSACTION;

        -- 1. Tickets touched since the last run. Delivered and corrected only.
        SELECT  PlantCd      = h.PLANT_CD,
                TicketNbr    = RTRIM(h.TICKET_NO),
                SiteId       = RTRIM(h.SITE_ID),
                DeliveryDate = h.DELIV_DT
        INTO    #Tickets
        FROM    stg.RT_DELIVERY_HDR AS h
        WHERE   h.LAST_UPD_DTM  > @FromDtm
          AND   h.TICKET_STATUS IN ('D', 'C')
          AND   h.SITE_ID NOT LIKE 'ZZ%';

        -- 2. Their lines, with keys and amounts.
        SELECT  DeliveryDateKey = CONVERT(int, CONVERT(char(8), t.DeliveryDate, 112)),
                SiteKey         = ISNULL(cs.SiteKey, -1),
                ItemKey         = li.ItemKey,
                PlantCd         = t.PlantCd,
                TicketNbr       = t.TicketNbr,
                LineNbr         = l.LINE_NO,
                QtyDelivered    = ISNULL(l.QTY_DELIV, 0),
                QtyReturned     = ISNULL(l.QTY_RETN, 0),
                QtyLost         = ISNULL(l.QTY_LOST, 0),
                PriceUomCd      = l.PRICE_UOM,
                UnitPriceAmt    = l.UNIT_PRICE,
                ExtendedAmt     = CASE l.PRICE_UOM
                                      WHEN 'LB' THEN ROUND(ISNULL(l.QTY_DELIV, 0) * li.StdWeightLb * l.UNIT_PRICE, 2)
                                      ELSE           ROUND(ISNULL(l.QTY_DELIV, 0) * l.UNIT_PRICE, 2)
                                  END,
                UnitReplCostAmt = li.ReplacementCostAmt,
                LossValueAmt    = ISNULL(l.QTY_LOST, 0) * li.ReplacementCostAmt
        INTO    #Lines
        FROM    #Tickets AS t
        JOIN    stg.RT_DELIVERY_LINE AS l
                ON  l.TICKET_NO = t.TicketNbr
        JOIN    dw.DimLinenItem AS li
                ON  li.ItemNbr = l.ITEM_NO
        LEFT JOIN dw.DimCustomerSite AS cs
                ON  cs.SiteId    = t.SiteId
                AND cs.IsCurrent = 1
        WHERE   l.LINE_TYPE = 'I';

        -- 3. Take out what we loaded before for these tickets.
        DELETE  f
        FROM    dw.FactDeliveryLine AS f
        JOIN    #Tickets AS t
                ON  t.PlantCd   = f.PlantCd
                AND t.TicketNbr = f.TicketNbr;

        SET @RowsDeleted = @@ROWCOUNT;

        -- 4. Put them back.
        INSERT INTO dw.FactDeliveryLine
               (DeliveryDateKey, SiteKey, ItemKey, PlantCd, TicketNbr, LineNbr,
                QtyDelivered, QtyReturned, QtyLost, PriceUomCd, UnitPriceAmt, ExtendedAmt,
                UnitReplCostAmt, LossValueAmt, InsertBatchId)
        SELECT  n.DeliveryDateKey, n.SiteKey, n.ItemKey, n.PlantCd, n.TicketNbr, n.LineNbr,
                n.QtyDelivered, n.QtyReturned, n.QtyLost, n.PriceUomCd, n.UnitPriceAmt, n.ExtendedAmt,
                n.UnitReplCostAmt, n.LossValueAmt, @BatchId
        FROM    #Lines AS n;

        SET @RowsInserted = @@ROWCOUNT;

        -- 5. Move the watermark up.
        UPDATE  etl.LoadWatermark
        SET     WatermarkDtm = SYSDATETIME()
        WHERE   ProcessName  = 'FactDeliveryLine';

        COMMIT TRANSACTION;

        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'S',
                             @RowsInserted = @RowsInserted, @RowsUpdated = 0, @RowsDeleted = @RowsDeleted;
    END TRY
    BEGIN CATCH
        SET @ErrMsg = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        EXEC etl.usp_StepEnd @StepId = @StepId, @StatusCd = 'F', @ErrorMessage = @ErrMsg;
        THROW;
    END CATCH;
END;
GO
