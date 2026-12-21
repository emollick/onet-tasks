# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PR-2026-031\_Peer\_Review\_Record.xlsx

[Open the file](output/PR-2026-031_Peer_Review_Record.xlsx) · Excel workbook, 19 KB

**Sheet: Record**

| Peer Review Record |   |
|---|---|
| Brays Point Linen &amp; Uniform Service, Business Intelligence   Form BI-07, rev. 4 |   |
| Review number | PR-2026-031 |
| Release | R26-09B Route Delivery and Linen Loss |
| Author | Abebe Peterson, Sabine Fork Data Partners |
| Reviewer | Priya Jordan |
| Package received | 2026-09-15 |
| Review due | 2026-09-17 |
| Planned deployment | 2026-09-26 |
| Files reviewed | R26-09B\_01\_tables.sql, R26-09B\_02\_load\_procs.sql, R26-09B\_03\_mart\_view.sql<br>R26-09B\_Test\_Plan\_and\_Results.xlsx<br>Read against: R26-09B\_Design\_Spec\_v1.3.docx and BPL\_DW\_Development\_Standards\_v3.2.pdf<br>Read-through only. DEV was down, so neither the scripts nor the SQL in the Required change … |
| Date reviewed |   |
| Hours spent |   |
| Findings | Count |
| Critical | 9 |
| Major | 11 |
| Minor | 2 |
| Total | 22 |
| Decision |   |
| Decision (std 9.3) | Rework and re-review |
| Reason, and what must be back for re-review | There are 9 Critical and 11 Major findings open, so standard 9.3 gives Rework and re-review. As delivered, the dimension misses site changes (findings 1 and 2), the fact load duplicates, drops or keeps lines it should not (findings 4, 5, 6 and 8) and puts tickets on the wrong site version (findings … |
| Reviewer sign-off |   |
| BI Manager (Kelly Scott) |   |

**Sheet: Checklist**

| Checklist |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Answer Yes, No or N/A. Every No needs a finding number. |   |   |   |   |   |   |
| No. | Area | Check | Standard | Answer | Finding no. | Comment |
| 1 | Design | Tables, columns, types and lengths match the approved design spec | 3.1 | No | 10 | LossValueAmt is float, spec says decimal(12,2). Everything else matches. |
| 2 | Design | Names of tables, columns, constraints, indexes and procedures follow the standard | 2.1-2.4 | No | 21 | Index idx\_fact\_site. |
| 3 | Design | Amt columns are decimal | 3.2 | No | 10 | LossValueAmt. |
| 4 | Design | Surrogate primary key on every table | 4.1 | Yes |   |   |
| 5 | Design | Unique constraint enforces the grain of every table | 4.2 | No | 11 | Missing on FactDeliveryLine. Both dimensions have theirs. |
| 6 | Design | Four audit columns on every table | 4.3 | Yes |   |   |
| 7 | Design | Unknown member inserted for every dimension | 4.4 | Yes |   |   |
| 8 | Design | Foreign keys declared on facts | 4.5 | Yes |   |   |
| 9 | Design | Rollback block present, complete and in a workable order | 4.6 | Yes |   | All 7 objects and the watermark row, in an order that will run. |
| 10 | Dimensions | Type 1 changes reach every version | 5.1 | Yes |   |   |
| 11 | Dimensions | Every Type 2 column in the spec is compared | 5.1 | No | 1 | PriceGroupCd is not compared. |
| 12 | Dimensions | Change detection treats NULL as a value | 5.2 | No | 2 | Type 2 check uses &lt;&gt;. The Type 1 checks are correct. |
| 13 | Dimensions | Version dates leave no gap and no overlap | 5.3 | No | 3 | One-day overlap at every change. |
| 14 | Loads | Step logging, TRY/CATCH and one transaction in every procedure | 6.1 | Yes |   |   |
| 15 | Loads | Joins use the full source key | 6.2 | No | 5 | PLANT\_CD missing from the ticket line join. |
| 16 | Loads | Unmatched dimension rows go to key -1 and no fact row is dropped | 6.3 | No | 6 | Lines with an unknown item are dropped. The site lookup does this correctly. |
| 17 | Loads | Type 2 lookups use the version in effect on the business date | 6.3 | No | 7 | Uses the current version. |
| 18 | Loads | Corrected and cancelled documents are brought into line | 6.4 | No | 4 | Corrections work. Voided, reopened and moved to ZZ do not. |
| 19 | Loads | Watermark is set from the source timestamps read | 6.5 | No | 8 | Uses the server clock. |
| 20 | Loads | Nothing on the not-allowed list | 6.7 | Yes |   |   |
| 21 | Views | Percentages come from summed quantities, with decimal division and a zero guard | 7.1 | No | 9 | Summed quantities and zero guard are there, decimal division is not. |
| 22 | All code | Header comment block on every procedure and view | 2.5 | No | 22 | Missing on the view. The three procedures have it. |
| 23 | Testing | Test data covers every plant in the release | 8.1 | No | 12 | HOU only. |
| 24 | Testing | All required tests that apply are in the plan | 8.2 | No | 14, 16, 17, 18, 19, 20 | Rerun (8.2b) is planned, see finding 15. |
| 25 | Testing | Every planned test was run, and Pass is used only where actual equals expected | 8.3 | No | 13, 15 | TC-07 marked Pass with a difference. TC-09 not run. |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per defect. Line numbers are those in the file as delivered. The last two columns are for the author. |   |   |   |   |   |   |   |   |   |   |
| No. | File | Object | Lines | Severity | Standard or spec ref. | What is wrong | Effect | Required change | Author response | Fixed on |
| 1 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_DimCustomerSite<br>step 3 | 89-92 | Critical | Std 5.1<br>Spec 3.1, BR-02 | PriceGroupCd is a Type 2 column in the spec, but the change check does not compare it. It compares only SegmentCd, HomePlantCd, RouteNbr and LossAllowancePct. | A change of price group is never recorded. No new version opens and the current row keeps the old price group until some other Type 2 column happens to change. The date of the change is lost. | -- Replace lines 89-92 with:<br>WHERE   EXISTS (SELECT s.SegmentCd, s.HomePlantCd,<br>s.RouteNbr, s.PriceGroupCd,<br>s.LossAllowancePct<br>EXCEPT<br>SELECT d.SegmentCd, d.HomePlantCd,<br>d.RouteNbr, d.PriceGroupCd,<br>d.LossAllowancePct);<br>-- This one edit closes findings 1 and 2. |   |   |
| 2 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_DimCustomerSite<br>step 3 | 89-92 | Critical | Std 5.2<br>Spec 3.1, BR-02 | The check uses &lt;&gt;, which is never true when either side is NULL. RouteNbr and LossAllowancePct both allow NULL, so NULL to a value and a value to NULL are missed. | New sites start without a route and without an allowance, and both are filled in later (spec 2). Production has 412 sites with no allowance and 61 with no route. When Contracts enters an allowance, the dimension keeps NULL, the view treats it as 0 (BR-14), and the customer is billed for the whole … | -- Replace lines 89-92 with:<br>WHERE   EXISTS (SELECT s.SegmentCd, s.HomePlantCd,<br>s.RouteNbr, s.PriceGroupCd,<br>s.LossAllowancePct<br>EXCEPT<br>SELECT d.SegmentCd, d.HomePlantCd,<br>d.RouteNbr, d.PriceGroupCd,<br>d.LossAllowancePct);<br>-- Same edit as finding 1. EXCEPT treats NULL as a value. |   |   |
| 3 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_DimCustomerSite<br>step 4 | 96 | Critical | Std 5.3 | The old version is closed with RowEndDate = @LoadDate, and the new one starts on @LoadDate (line 114). Both dates are inclusive, so the two versions overlap by one day. Evidence E-03 shows it: for sites 104417 and 104102 the old version ends and the new one starts on 2026-09-08. | On every change date the site has two versions. Once finding 7 is fixed, a ticket delivered on that date matches both, so its lines load twice (or the load fails on the constraint from finding 11). Fix 3 and 7 together. | -- Replace line 96 with:<br>SET     d.RowEndDate    = DATEADD(DAY, -1, @LoadDate), |   |   |
| 4 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_FactDeliveryLine<br>step 1 | 268-269 | Critical | Std 6.4<br>BR-07, BR-08, BR-03 | The status filter sits on the list of touched tickets. A ticket that goes to V or O after it was loaded never reaches #Tickets, so the delete in step 3 does not see it. Line 269 does the same to a loaded ticket that is corrected to a ZZ site. | Voided and reopened tickets stay in the fact for good, and their losses are billed. Production stage has 203 voids in 60 days that were at status D on an earlier night. | -- Replace lines 260-269 with:<br>-- 1. Tickets touched since the last run, any status.<br>SELECT  PlantCd      = h.PLANT\_CD,<br>TicketNbr    = RTRIM(h.TICKET\_NO),<br>SiteId       = RTRIM(h.SITE\_ID),<br>DeliveryDate = h.DELIV\_DT,<br>TicketStatus = h.TICKET\_STATUS,<br>LastUpdDtm   = … |   |   |
| 5 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_FactDeliveryLine<br>step 2 | 291-292 | Critical | Std 6.2<br>Spec 2, BR-01 | Ticket lines are joined on TICKET\_NO alone. The key is PLANT\_CD, TICKET\_NO, LINE\_NO, and each plant has its own ticket counter. | Appendix A: ticket numbers 318602 to 323513 are in use at both HOU and CCT. That is 4,912 numbers, or 9,824 tickets. Each of them would load the other plant's lines as well as its own, under the wrong site. From the average lines per ticket, that is up to about 68,000 extra lines on the first load. … | -- Replace lines 291-292 with:<br>JOIN    stg.RT\_DELIVERY\_LINE AS l<br>ON  l.PLANT\_CD  = t.PlantCd<br>AND l.TICKET\_NO = t.TicketNbr |   |   |
| 6 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_FactDeliveryLine<br>step 2 | 274, 284, 287-288, 293-294 | Critical | Std 6.3<br>BR-06 | DimLinenItem is inner joined, so a line whose item is not in the item master is dropped. It should load with ItemKey -1. | Delivered and lost pieces go missing. These are the 6 lines and 48 pieces missing in TC-07 (finding 13). Production stage has 22 such lines: 9 HOU, 2 BMT, 11 CCT. | -- Replace line 274 with:<br>ItemKey         = ISNULL(li.ItemKey, -1),<br>-- Replace line 284 with:<br>WHEN 'LB' THEN ROUND(ISNULL(l.QTY\_DELIV, 0)<br>\* ISNULL(li.StdWeightLb, 0)<br>\* l.UNIT\_PRICE, 2)<br>-- Replace lines 287-288 with:<br>UnitReplCostAmt = ISNULL(li.ReplacementCostAmt, … |   |   |
| 7 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_FactDeliveryLine<br>step 2 | 295-297 | Critical | Std 6.3<br>BR-04 | The site lookup takes the current version (IsCurrent = 1), not the version in effect on the delivery date. Evidence E-12 shows the result: August tickets for site 104417 sit under segment HOS and those for 104102 under route 22, although both versions start on 2026-09-08. | Tickets are reported and billed under the wrong segment, route and allowance. Late and corrected tickets are hit hardest (1,148 headers in production were updated more than 2 days after delivery), but so is the day before every change: that day's tickets load after the new version has been opened. | -- Replace line 297 with:<br>AND t.DeliveryDate BETWEEN cs.RowStartDate<br>AND cs.RowEndDate<br>-- Must go in together with finding 3. |   |   |
| 8 | R26-09B\_02\_load\_procs.sql | etl.usp\_Load\_FactDeliveryLine<br>step 5 | 321-324 | Critical | Std 6.5<br>BR-15 | The watermark is set from the server clock. It must be the latest LAST\_UPD\_DTM among the rows read, and must stay put when nothing was read. | Stage is copied from 01:15 to about 01:40, this load starts at 02:00, and the third shift updates tickets until about 05:00. A ticket changed after it was copied but before the watermark is written gets a LAST\_UPD\_DTM below the watermark. Every later run skips it unless it is touched again. 1,902 … | -- Replace line 244 with:<br>@FromDtm      datetime2(3),<br>@ToDtm        datetime2(3),<br>-- Replace lines 321-324 with:<br>-- 5. Move the watermark to the latest row read.<br>SELECT  @ToDtm = MAX(t.LastUpdDtm)<br>FROM    #Tickets AS t;<br>IF @ToDtm IS NOT NULL<br>UPDATE  etl.LoadWatermark<br>SET  … |   |   |
| 9 | R26-09B\_03\_mart\_view.sql | mart.vw\_SiteLossMonthly<br>SiteMonthPct | 27 | Critical | Std 7.1<br>BR-12, BR-13 | QtyLost and QtyDelivered are both int, so the division drops the decimals before the multiplication by 100. Any loss below 100% comes out as 0. | LossPct shows 0.00 and BillableLossAmt 0.00 for practically every site, so no customer would be billed. E-12 shows LossPct 0 on all 8 rows. Worked out from the same figures, 6 of those 8 sites are over their allowance and should be billed \$4,911.82 in total. | -- Replace line 27 with:<br>LossPct = CAST(sm.QtyLost AS decimal(18,6))<br>/ NULLIF(sm.QtyDelivered, 0) \* 100<br>-- Check with spec section 6: 4,180 delivered, 130 lost,<br>-- 611.00 loss value, 2.00 allowance gives 3.11 and 218.08. |   |   |
| 10 | R26-09B\_01\_tables.sql | dw.FactDeliveryLine | 89 | Major | Std 3.1, 3.2<br>Spec 3.3 | LossValueAmt is float. The spec says decimal(12,2), and float is not allowed for an Amt column. | Float holds cents only approximately. Sums can carry stray fractions of a cent into the view, and exact comparisons in reconciliation can fail. | -- Replace line 89 with:<br>LossValueAmt        decimal(12,2)       NOT NULL, |   |   |
| 11 | R26-09B\_01\_tables.sql | dw.FactDeliveryLine | 95-101 | Major | Std 4.2<br>Spec 3.3 | There is no unique constraint on the grain of the fact: plant, ticket and line. | The database would accept duplicate delivery lines without an error. With the constraint in place, the duplicates from finding 5 would have stopped the load instead of going in silently. | -- Insert after line 95:<br>CONSTRAINT UQ\_FactDeliveryLine\_PlantCd\_TicketNbr\_LineNbr<br>UNIQUE (PlantCd, TicketNbr, LineNbr), |   |   |
| 12 | R26-09B\_Test\_Plan\_and\_Results.xlsx | Test data | Summary row 8 | Major | Std 8.1 | The tests ran on HOU data only. BMT and CCT have not been loaded to DEV, and the release loads all three plants. | BR-01 is untested. The overlap of HOU and CCT ticket numbers (finding 5) cannot show up in a one-plant test. | Load the BMT and CCT stage copies to DEV next to HOU. Run every test again on all three plants with the corrected scripts. The current results do not carry over, because the code changes under nearly all of them. Make sure the data includes tickets from 318602 to 323513 for both HOU and CCT. |   |   |
| 13 | R26-09B\_Test\_Plan\_and\_Results.xlsx | TC-07 | Test cases row 10<br>Evidence rows 21-22 | Major | Std 8.3 | TC-07 is marked Pass, but the fact is 6 lines and 48 pieces short of stage. The standard allows no tolerance on counts or sums, so it is a Fail.<br>It is not timing: both sides come from the same fixed stage copy. In E-07 the whole difference is in the NULL category. CATEGORY\_CD is never NULL in … | It does matter. The test found a real defect, the inner join in finding 6, and the Pass hides it. The same loss would happen in production, where stage holds 22 such lines. | Change TC-07 to Fail, replace the comment with the cause (finding 6), and correct the Summary to 12 Pass, 1 Fail, 1 Not run. Run it again after the fix. For HOU, August, the fact must show exactly 41,872 lines and 1,913,406 pieces, with the 6 lines on ItemKey -1. |   |   |
| 14 | R26-09B\_Test\_Plan\_and\_Results.xlsx | TC-07 | Test cases row 10 | Major | Std 8.2a | The reconciliation compares line count and pieces delivered only. QtyReturned and QtyLost are not compared, and there is no breakdown by plant. | An error in lost pieces, which decide what the customer is billed, would not be noticed. | Extend TC-07 to compare, for each plant, the line count and the sums of QtyDelivered, QtyReturned and QtyLost. On the stage side join header to lines on plant and ticket, with status D or C, line type I and no ZZ sites. Expected: every difference is 0. |   |   |
| 15 | R26-09B\_Test\_Plan\_and\_Results.xlsx | TC-09 | Test cases row 12 | Major | Std 8.2b, 8.3 | The rerun test was not run and has been put off to UAT. Every planned test must be run before a release can be approved. As written, it also covers the fact procedure only. | Nothing shows that a second run of a batch is safe (std 6.6). | Run TC-09 in DEV before the re-review, and extend it to all three procedures. Run the batch twice with the same batch number and load date. Expected after the second run: same row counts and sums in all three tables, no new site versions, and the same watermark. |   |   |
| 16 | R26-09B\_Test\_Plan\_and\_Results.xlsx | TC-03, TC-04 | Test cases rows 6-7<br>Evidence rows 4-9 | Major | Std 8.2c | Only SegmentCd and RouteNbr are tested. HomePlantCd, PriceGroupCd and LossAllowancePct are missing, and so are the changes to and from NULL. Version dates are not checked, so both cases passed although E-03 shows the overlap in finding 3. | Findings 1, 2 and 3 went through testing unnoticed. | Test one change for each of the five Type 2 columns. For RouteNbr and LossAllowancePct also test NULL to a value and a value to NULL. Expected each time: two versions, the old one ending the day before @LoadDate, the new one starting on @LoadDate and current. Then check all sites: each version … |   |   |
| 17 | R26-09B\_Test\_Plan\_and\_Results.xlsx | Missing test | Test cases | Major | Std 8.2d<br>BR-06 | The unknown member is tested for the site only (TC-06). There is no test for an item that is not in DimLinenItem. | Finding 6 was not caught by a test of its own. | Add a test with one PC line and one LB line whose ITEM\_NO is not in RT\_ITEM, both with pieces lost. Expected: both lines load with ItemKey -1, UnitReplCostAmt 0 and LossValueAmt 0. ExtendedAmt is quantity times price on the PC line and 0 on the LB line. |   |   |
| 18 | R26-09B\_Test\_Plan\_and\_Results.xlsx | Missing test | Test cases | Major | Std 8.2e<br>BR-04 | There is no late fact test: no ticket dated before the current version of its site. | Finding 7 was not caught, although it is visible in E-12. | Add a test. Give one site a Type 2 change on a set @LoadDate, then load three tickets for it: one delivered two weeks before that date, one the day before, and one on the date. Expected: the first two carry the older SiteKey and the third the new one. Each line is in the fact once. |   |   |
| 19 | R26-09B\_Test\_Plan\_and\_Results.xlsx | Missing test | Test cases | Major | Std 8.2f<br>BR-08 | There is no test for a ticket cancelled after it was loaded. TC-10 sets the tickets to V and O before the first load, and TC-14 covers a correction only. | Finding 4 was not caught. | Add a test. Load three tickets at status D. In stage set one to V, set one to O, and move one to a ZZ site, each with a new LAST\_UPD\_DTM. Run the fact procedure again. Expected: none of the three is in the fact, and all other tickets are unchanged. |   |   |
| 20 | R26-09B\_Test\_Plan\_and\_Results.xlsx | TC-13 and missing tests | Test cases row 16<br>Evidence rows 37-46 | Major | Std 8.2g<br>BR-12, BR-13, BR-14 | LossPct and BillableLossAmt were never checked by hand, and only a site under its allowance was tested. TC-13 passes for the wrong reason: the view gives 0.00 for every site (finding 9). | The amount customers will be billed is untested. | Run TC-13 again after the fix, and add hand-checked cases for a site-month:<br>- above the allowance: spec section 6 data gives 3.11 and 218.08<br>- exactly at the allowance: 0.00<br>- NULL allowance with a loss: the whole LossValueAmt is billed<br>- nothing delivered: no error, 0.00 billed<br>Also … |   |   |
| 21 | R26-09B\_01\_tables.sql | dw.FactDeliveryLine<br>index idx\_fact\_site | 111 | Minor | Std 2.3 | The index name does not follow IX\_Table\_Columns. | None on the data. | -- Replace line 111 with:<br>CREATE NONCLUSTERED INDEX IX\_FactDeliveryLine\_SiteKey |   |   |
| 22 | R26-09B\_03\_mart\_view.sql | mart.vw\_SiteLossMonthly | 1 | Minor | Std 2.5 | The view has no header comment block. Line 1 is a one-line note with no object, author or change history. | None on the data. | -- Insert after line 5 (fill in the date created):<br>/\* ----------------------------------------------------------<br>Object    : mart.vw\_SiteLossMonthly<br>Purpose   : Monthly linen loss and billable loss by site<br>version, for Route Operations invoicing.<br>Author    : Abebe Peterson<br>Release … |   |   |
| 23 |   |   |   |   |   |   |   |   |   |   |
| 24 |   |   |   |   |   |   |   |   |   |   |
| 25 |   |   |   |   |   |   |   |   |   |   |
| 26 |   |   |   |   |   |   |   |   |   |   |
| 27 |   |   |   |   |   |   |   |   |   |   |
| 28 |   |   |   |   |   |   |   |   |   |   |
| 29 |   |   |   |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |   |   |   |
| 31 |   |   |   |   |   |   |   |   |   |   |
| 32 |   |   |   |   |   |   |   |   |   |   |
| 33 |   |   |   |   |   |   |   |   |   |   |
| 34 |   |   |   |   |   |   |   |   |   |   |
| 35 |   |   |   |   |   |   |   |   |   |   |
| 36 |   |   |   |   |   |   |   |   |   |   |
| 37 |   |   |   |   |   |   |   |   |   |   |
| 38 |   |   |   |   |   |   |   |   |   |   |
| 39 |   |   |   |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |   |   |   |
