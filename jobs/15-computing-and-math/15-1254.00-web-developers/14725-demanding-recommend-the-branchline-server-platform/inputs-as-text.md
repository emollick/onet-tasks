# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Allegheny\_license\_price\_sheet\_ASL-26-08114.xlsx

[Open the file](inputs/Allegheny_license_price_sheet_ASL-26-08114.xlsx) · Excel workbook, 6 KB

**Sheet: Price sheet**

| Allegheny Software Licensing: price sheet for Brantmoor Supply Company |   |   |   |
|---|---|---|---|
| Reference ASL-26-08114. Prices in US dollars before tax, held to October 30, 2026. |   |   |   |
| Item | Unit | License (one time) | Software Assurance, per year |
| SQL Server 2025 Standard, core license | 2-core pack | 3945 | 986 |
| SQL Server 2022 Standard, core license | 2-core pack | 3945 | 986 |
| SQL Server 2025 Enterprise, core license | 2-core pack | 15123 | 3781 |
| SQL Server 2022 Enterprise, core license | 2-core pack | 15123 | 3781 |
| Windows Server 2025 Standard | 16-core license | 1176 | 294 |
| Windows Server 2025 Standard, add-on | 2-core pack | 147 | 37 |
| Windows Server 2025 Datacenter | 16-core license | 6771 | 1693 |
| Extended security updates | Unit | Per month |   |
| SQL Server 2016 Standard | 2-core pack | 247 |   |
| SQL Server 2016 Enterprise | 2-core pack | 945 |   |
| Windows Server 2016 Standard | 16-core license | 34 |   |
| Notes |   |   |   |
| 1. Software Assurance must be bought with the license; it cannot be added later. It is billed once a year, the first payment with the order. |   |   |   |
| 2. Extended security updates are month to month and can stop at any month end. For SQL Server 2016 the first invoice is backdated to July 15, 2026, whenever the customer joins. For Windows Server 2016, billing starts January 13, 2027. |   |   |   |
| 3. Extended security updates are sold only for cores or servers that hold licenses with active Software Assurance. The Software Assurance may be on a later version that the customer is running at the older version under downgrade rights. |   |   |   |
| 4. License counts for processors, virtual machines and secondary servers follow the Microsoft Product Terms. We are glad to confirm a count once the configuration is final. |   |   |   |
| 5. No client access licenses are needed for a public web workload licensed by core. |   |   |   |

## BranchLine\_server\_and\_license\_inventory.xlsx

[Open the file](inputs/BranchLine_server_and_license_inventory.xlsx) · Excel workbook, 10 KB

**Sheet: Servers**

| BranchLine production servers |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Owner: Gary Alvarez, Infrastructure. Last walked 2026-08-04. |   |   |   |   |   |   |   |   |   |
| Server | Asset tag | Role | In service | Processor | Physical cores | Memory (GB) | Storage | Rack | Hardware support ends |
| WEB01 | BSC-41171 | Web and application server (IIS) | 2016-09-26 | 1 x Intel Xeon E5-2620 v4, 2.1 GHz | 8 | 64 | 2 x 480 GB SATA SSD, mirrored | R4 | 2026-12-31 |
| WEB02 | BSC-41172 | Web and application server (IIS) | 2016-09-26 | 1 x Intel Xeon E5-2620 v4, 2.1 GHz | 8 | 64 | 2 x 480 GB SATA SSD, mirrored | R4 | 2026-12-31 |
| WEB03 | BSC-41173 | Web and application server (IIS) | 2016-09-26 | 1 x Intel Xeon E5-2620 v4, 2.1 GHz | 8 | 64 | 2 x 480 GB SATA SSD, mirrored | R4 | 2026-12-31 |
| WEB04 | BSC-41174 | Web and application server (IIS) | 2016-09-26 | 1 x Intel Xeon E5-2620 v4, 2.1 GHz | 8 | 64 | 2 x 480 GB SATA SSD, mirrored | R4 | 2026-12-31 |
| DB01 | BSC-41181 | Database server, live | 2016-10-03 | 2 x Intel Xeon E5-2643 v4, 3.4 GHz | 12 | 256 | 8 x 800 GB SAS SSD, RAID 10 | R4 | 2026-12-31 |
| DB02 | BSC-41182 | Database server, log shipping standby | 2016-10-03 | 2 x Intel Xeon E5-2643 v4, 3.4 GHz | 12 | 256 | 8 x 800 GB SAS SSD, RAID 10 | R5 | 2026-12-31 |
| WEB-TEST | BSC-41175 | Test server, same build as WEB01-04 | 2016-11-14 | 1 x Intel Xeon E5-2620 v4, 2.1 GHz | 8 | 64 | 2 x 480 GB SATA SSD, mirrored | R5 | 2026-12-31 |
| Hyper-Threading is on for every server. The load balancer pair (2023) and the core switches (2024) are not part of this replacement. The ERP runs on an IBM Power server in the same room, two racks over; round trip from R4 is 0.4 ms. |   |   |   |   |   |   |   |   |   |
| R4 and R5 have space, power and cooling for up to eight new 1U or 2U servers alongside the old ones. |   |   |   |   |   |   |   |   |   |

**Sheet: Software**

| Installed software |   |   |   |   |
|---|---|---|---|---|
| Export of 2026-08-03 |   |   |   |   |
| Server(s) | Product | Version | Edition | Notes |
| WEB01-04, WEB-TEST | Windows Server | 2016 (1607) | Standard | Patched monthly |
| DB01, DB02 | Windows Server | 2016 (1607) | Standard | Patched monthly |
| WEB01-04, WEB-TEST | IIS | 10.0 |   |   |
| WEB01-04, WEB-TEST | ASP.NET Core Hosting Bundle | 8.0.x |   | BranchLine targets net8.0. Last major move was 6.0 to 8.0, March 2024, about three weeks including regression. |
| DB01, DB02 | SQL Server | 2016 SP3 (13.0.6300) | Standard | Max server memory 225,000 MB |
| DB01 | IBM i Access ODBC/OLE DB | 1.1.0.27 |   | Linked server ERPI |
| All | Endpoint protection agent | 7.18 |   | Managed by Information Security |
| All | Backup agent | 12.1 |   | Nightly full, logs every 15 minutes |

**Sheet: Licenses**

| Microsoft licenses assigned to BranchLine |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Agreement | Product | Quantity | Purchased | Software Assurance | SA end date | Comment |
| OLP 94417302 | SQL Server 2016 Standard, 2-core pack | 6 | 2016-09-12 | Yes, 3 years | 2019-09-30 | Not renewed |
| OLP 94417302 | Windows Server 2016 Standard, 16-core | 7 | 2016-09-12 | No |   | WEB01-04, DB01, DB02, WEB-TEST |
| OLP 94417302 | Windows Server 2016 Standard, 2-core add-on | 0 |   |   |   |   |

**Sheet: Databases**

| Databases on DB01 (sizes at 2026-06-30) |   |   |   |   |
|---|---|---|---|---|
| Database | Data file GB | Log GB | Recovery model | Purpose |
| BL\_Commerce | 214.6 | 48 | FULL | Accounts, carts, orders, order number control |
| BL\_Pricing | 318.2 | 36 | FULL | Contract prices, branch stock copy, refreshed from ERP every 10 minutes |
| BL\_Content | 61.9 | 8 | FULL | Product text, search index tables |
| Management reports run against DB01 between 20:00 and 22:00. The nightly maintenance window is 22:00 to 04:00 and index work finishes by about 01:30. |   |   |   |   |

**Sheet: Incidents**

| BranchLine incident log, winter 2025-26 (severity 1 and 2) |   |   |   |   |   |
|---|---|---|---|---|---|
| Ticket | Opened | Closed | Severity | Summary | Recorded cause |
| INC-30871 | 2025-12-04 09:12 | 2025-12-04 09:40 | 2 | Product images missing on search pages | Expired storage key |
| INC-31190 | 2026-01-26 06:34 | 2026-01-26 08:25 | 1 | Customers unable to submit orders; pages timing out; branches phoned by contractors | Servers could not keep up with cold-weather traffic. Web pool recycled at 07:05 and 07:40, no effect. |
| INC-31204 | 2026-01-27 06:31 | 2026-01-27 08:20 | 1 | Same as INC-31190, longer. Counter sales reports about 900 phone orders taken by hand before 09:00 | Servers could not keep up with cold-weather traffic. Hardware replacement raised to Capital Committee. |
| INC-31266 | 2026-02-04 04:50 | 2026-02-04 08:10 | 2 | WEB03 out of service, failed mirror disk replaced | Hardware |
| INC-31402 | 2026-03-11 13:20 | 2026-03-11 13:55 | 2 | Price refresh from ERP late by 50 minutes | ERP batch overrun |

## DB01\_notes\_Garza\_2026-08-12.txt

[Open the file](inputs/DB01_notes_Garza_2026-08-12.txt) · text, 8 KB

```
DB01 NOTES FOR THE BRANCHLINE PLATFORM REVIEW
Henry Garza, Database Administration
August 12, 2026

Carolyn asked me to pull together what I have on DB01. Output below is pasted
straight from the server. My own reading, for what it is worth:

 - Disk reads are our biggest wait by a long way. SQL Server cannot hold the
   tables the morning rush needs, so it keeps going back to disk. I have been
   asking for more memory since 2023.
 - Locking shows up on the bad mornings. I put that down to the slow disks
   holding transactions open longer, so it should go when the disks do.
 - No missing indexes worth the name. Plans are stable. Blocking outside the
   order path is nil.

======================================================================
1. VERSION AND SETTINGS
======================================================================
Microsoft SQL Server 2016 (SP3) (KB5003279) - 13.0.6300.2 (X64)
        Standard Edition (64-bit) on Windows Server 2016 Standard 10.0 <X64>

name                                 value_in_use
-----------------------------------  ------------
max server memory (MB)                     225000
cost threshold for parallelism                 50
max degree of parallelism                       6
optimize for ad hoc workloads                   1
remote proc trans                               0

Buffer pool in use 2026-02-03 07:00 ............. 127.6 GB
Page life expectancy 2026-02-03 07:00 ........... 214 s
Compatibility level (all three databases) ....... 130

======================================================================
2. WAIT STATISTICS (sys.dm_os_wait_stats, idle waits removed)
   Counters have run since the restart of 2025-11-09 03:12.
======================================================================
-- 2026-03-31 23:55, whole winter
wait_type                    waiting_tasks       wait_time_s
--------------------------------------------------------------
PAGEIOLATCH_SH                 207,082,052         1,450,100
CXPACKET                       135,726,604         1,120,012
OLEDB                              466,525           473,858
LCK_M_U                            176,948           408,836
WRITELOG                        54,278,580           138,892
SOS_SCHEDULER_YIELD            852,570,020           125,819
ASYNC_NETWORK_IO                97,841,754           113,264
PAGELATCH_EX                    12,727,090             8,525

Four snapshots kept by the collector job:

-- 2026-01-27 06:00
wait_type                    waiting_tasks       wait_time_s
--------------------------------------------------------------
PAGEIOLATCH_SH                 148,220,400         1,038,660
CXPACKET                        97,110,800           801,920
OLEDB                              331,800           337,020
LCK_M_U                            121,470           180,340
WRITELOG                        38,911,000            99,450
SOS_SCHEDULER_YIELD            611,204,000            90,120
ASYNC_NETWORK_IO                70,118,300            81,240
PAGELATCH_EX                     9,120,500             6,110

-- 2026-01-27 08:00
wait_type                    waiting_tasks       wait_time_s
--------------------------------------------------------------
PAGEIOLATCH_SH                 149,628,600         1,048,517
CXPACKET                        98,013,200           809,238
OLEDB                              337,071           342,370
LCK_M_U                            128,087           340,183
WRITELOG                        39,229,900           100,471
SOS_SCHEDULER_YIELD            616,324,400            90,962
ASYNC_NETWORK_IO                70,729,600            81,895
PAGELATCH_EX                     9,208,600             6,171

-- 2026-02-03 06:00
wait_type                    waiting_tasks       wait_time_s
--------------------------------------------------------------
PAGEIOLATCH_SH                 160,004,028         1,121,223
CXPACKET                       104,810,956           865,372
OLEDB                              360,297           365,961
LCK_M_U                            137,217           349,203
WRITELOG                        41,953,670           107,432
SOS_SCHEDULER_YIELD            659,108,680            97,270
ASYNC_NETWORK_IO                75,637,881            87,582
PAGELATCH_EX                     9,847,035             6,599

-- 2026-02-03 08:00
wait_type                    waiting_tasks       wait_time_s
--------------------------------------------------------------
PAGEIOLATCH_SH                 161,133,728         1,128,115
CXPACKET                       105,622,256           871,416
OLEDB                              363,667           369,382
LCK_M_U                            139,293           352,931
WRITELOG                        42,216,170           108,062
SOS_SCHEDULER_YIELD            663,096,780            97,881
ASYNC_NETWORK_IO                76,105,081            88,080
PAGELATCH_EX                     9,899,735             6,631

======================================================================
3. WHAT THE MORNING RUSH TOUCHES
   Distinct pages read between 06:00 and 09:00, 2026-02-03
======================================================================
object                                          touched_GB    untouched_GB
----------------------------------------------------------------------------
BL_Pricing.dbo.ContractPrice                          71.4            12.1
BL_Pricing.dbo.ContractPrice (IX_Cust_Item)           24.8             3.9
BL_Pricing.dbo.BranchStock                            19.3             0.4
BL_Commerce.dbo.OrderLine                             14.6            96.2
BL_Commerce.dbo.CartLine                               9.7             1.2
BL_Content.dbo.ItemText                                8.9            18.8
BL_Content.dbo.SearchTerm                              6.1             2.2
BL_Commerce.dbo.OrderHeader                            4.2            23.5
BL_Commerce.dbo.Account + AccountUser                  2.7             0.3
All other objects                                      1.6           141.0
----------------------------------------------------------------------------
Total touched 163.3 GB. The touched set has been growing about 6 percent a
year. The Ohio branches will add contract prices and stock rows on top of
that; my guess is no more than 12 percent.

======================================================================
4. ORDER SUBMISSION PROCEDURE (BL_Commerce)
======================================================================
CREATE PROCEDURE dbo.usp_SubmitOrder
    @CartId bigint, @AccountNo char(8), @BranchNo smallint,
    @OrderNo bigint OUTPUT
AS
SET NOCOUNT ON; SET XACT_ABORT ON; SET LOCK_TIMEOUT 30000;
DECLARE @Total money, @Credit char(1);
SELECT @Total = SUM(Qty * NetPrice) FROM dbo.CartLine WHERE CartId = @CartId;

BEGIN TRAN;

    -- HG 2017-02: take the number first so every order has one from the start
    UPDATE dbo.OrderNumberControl
       SET LastOrderNo = LastOrderNo + 1,
           @OrderNo    = LastOrderNo + 1
     WHERE Company = 'BSC';

    -- live credit check, CRDCHK on the ERP
    EXEC ('CALL CRLIB.CRDCHK(?,?,?)', @AccountNo, @Total, @Credit OUTPUT) AT ERPI;

    IF @Credit <> 'A'
    BEGIN
        INSERT dbo.OrderDeclined (OrderNo, AccountNo, CartId, DeclinedAt)
        VALUES (@OrderNo, @AccountNo, @CartId, SYSDATETIME());
        COMMIT; RETURN 1;
    END;

    INSERT dbo.OrderHeader (OrderNo, AccountNo, BranchNo, OrderTotal, PlacedAt)
    VALUES (@OrderNo, @AccountNo, @BranchNo, @Total, SYSDATETIME());

    INSERT dbo.OrderLine (OrderNo, LineNum, ItemNo, Qty, NetPrice)
    SELECT @OrderNo, ROW_NUMBER() OVER (ORDER BY CartLineId), ItemNo, Qty, NetPrice
      FROM dbo.CartLine WHERE CartId = @CartId;

    INSERT dbo.OrderOutbox (OrderNo, QueuedAt) VALUES (@OrderNo, SYSDATETIME());
    DELETE dbo.CartLine WHERE CartId = @CartId;

COMMIT;
RETURN 0;
GO
-- dbo.OrderNumberControl: 1 row (Company = 'BSC'). BranchLine order numbers are
-- for reference only. The ERP assigns the invoice number.

======================================================================
5. STANDBY
======================================================================
DB02 receives log backups from DB01 every 15 minutes. Failover is by hand; the
last rehearsal (2025-10-18) took 47 minutes. DB02 is not used for anything else.
```

## FW\_BranchLine\_growth\_funding\_security\_2026-08-14.eml

[Open the file](inputs/FW_BranchLine_growth_funding_security_2026-08-14.eml) · email, 4 KB

```
From: Carolyn Sorensen <csorensen@brantmoorsupply.com>
To: BranchLine Platform Review <branchline-review@brantmoorsupply.com>
Date: Fri, 14 Aug 2026 16:22:07 -0400
Subject: FW: BranchLine platform: growth, funding and security requirements

Forwarded for the platform review file. These are the replies I received this week.

C. Sorensen


----- Forwarded message -----
From: Carmen Lane, Vice President, Branch Operations
Sent: Tuesday, August 11, 2026 8:47 AM
To: Carolyn Sorensen
Subject: RE: BranchLine growth assumptions

Carolyn,

Please use the following.

1. Customer visits to BranchLine grow 7 percent a year, every year, starting
   from last winter. That is for the branches we have now.

2. The nine Ohio branches move onto BranchLine in April 2027. They add
   12 percent to visits from then on, on top of item 1.

3. The job-site app goes out in spring 2027. It does not bring in new visits,
   but it checks stock as the contractor walks the job. The supplier's
   pilot figures show 30 percent more price and availability calls for each
   visit. Nothing else about a visit changes.

January 26 and 27 were the coldest two mornings in eleven years. They are also
exactly when our contractors need us most. I had nine hundred orders taken by
hand at the counters before 9:00 on the 27th, and I do not know how many more
went to a competitor. Please size for mornings like those.

Carmen Lane


----- Forwarded message -----
From: Ngozi Williams, Senior Finance Manager, IT and Digital
Sent: Wednesday, August 12, 2026 2:15 PM
To: Carolyn Sorensen
Cc: Gerald Perry
Subject: RE: Funding rules for the BranchLine platform

Carolyn,

The Capital Committee can approve a commitment of up to $250,000 payable in
the first year. Anything larger goes to the Board, which next meets on
December 9.

Please compare choices on total cost over five years, before sales tax and
without discounting. Include equipment, installation, licenses, hardware
support for all five years, yearly software maintenance (five payments, the
first with the order) and hosting fees. For servers in our own room, add
$1,150 per server per year for power, space and upkeep. Leave out staff time
and the old servers. If the old platform needs paid cover until it is retired,
show that as a separate line.

Ngozi Williams


----- Forwarded message -----
From: Barbara Okafor, Information Security Manager
Sent: Thursday, August 13, 2026 11:02 AM
To: Carolyn Sorensen
Cc: Gary Alvarez; Henry Garza
Subject: RE: BranchLine: security points for the paper

Carolyn,

The customer data audit is in February. The auditors will list every product
on the BranchLine servers with its publisher support date and ask what we did
about each one that has passed. I have not been sent an exception request for
any of them. I would expect the paper to deal with this.

BranchLine does not store card numbers. They go straight from the browser to
the payment company, and that will not change.

Barbara Okafor


----- Forwarded message -----
From: Gary Alvarez, Infrastructure Manager
Sent: Friday, August 14, 2026 10:30 AM
To: Carolyn Sorensen
Subject: RE: BranchLine: timing

Carolyn,

If the Committee says yes on September 10, Purchasing can have an order out on
Monday, September 14. All three quotes are still open then. My team can rack
and build whatever arrives. I have weekend crew set aside for March 20-21 if
it is needed.

On the January outages, we recycled the web pool twice and it came straight
back. The processors looked low to me, but the web servers were clearly not
keeping up.

Gary Alvarez
```

## IT\_Standard\_07\_Production\_Web\_Platforms\_rev6.docx

[Open the file](inputs/IT_Standard_07_Production_Web_Platforms_rev6.docx) · Word document, 38 KB

**Brantmoor Supply Company**

**IT Standard 07: Production Web Platforms**

| Revision    | 6, effective May 1, 2026                                                     |
|-------------|------------------------------------------------------------------------------|
| Owner       | Gerald Perry, Vice President, Information Technology                         |
| Applies to  | BranchLine (Tier 1), the supplier portal (Tier 2), the careers site (Tier 3) |
| Next review | May 2027                                                                     |

#### 1. Sizing

1.1 A platform is sized to its design quarter-hour: the busiest fifteen minutes of customer demand in the last three winters, grown by the business forecast to the last winter of the equipment's planned life.

1.2 Planned life is five years. Equipment or hosting ordered in calendar 2026 is sized for the winter of 2030-31. For BranchLine the starting winter is 2025-26.

1.3 The platform must meet section 2 in the design quarter-hour with any one server out of service.

#### 2. Service targets, Tier 1

| Measure                                                        | Target                                     |
|----------------------------------------------------------------|--------------------------------------------|
| Processor use on each web and database server still in service | 65 percent or less, fifteen-minute average |
| Price and availability response                                | 95 percent within 500 ms                   |
| Page response                                                  | 95 percent within 1,500 ms                 |
| Order submission, start to confirmation                        | 95 percent within 2,500 ms                 |
| Loss of committed orders when one server fails                 | None                                       |
| Return to service when one server fails                        | 10 minutes or less, without staff action   |

#### 3. Server software

3.1 Every operating system, database engine and application runtime in production must be receiving security updates from its publisher. Where that will lapse, the owner must have replacement, paid extended updates, or a signed exception with compensating controls in place by the day it lapses.

3.2 An operating system or database engine may go into production once the release has been generally available for twelve months. Application runtimes are exempt.

3.3 Customer and order data must be encrypted at rest on any platform placed in service after January 1, 2024.

3.4 Software must be licensed in full for the hardware it runs on, standby servers included.

#### 4. Placing a platform in service

4.1 A new Tier 1 platform runs in parallel with the old one for three weeks, with production data and replayed load, before customers are moved to it.

4.2 Heating season freeze. From October 19 to March 14 no server, operating system or database engine serving BranchLine may be replaced or upgraded. Equipment that is not yet serving customers may be installed and tested during the freeze.

4.3 During the freeze, application releases to BranchLine are limited to security updates and repairs of faults that are stopping orders.

4.4 Only the Vice President, Information Technology may set aside section 4, and only to restore service.

#### 5. Location and recovery

5.1 Order data stays in the United States.

5.2 Tier 1 backups are kept in a second building and restored in rehearsal twice a year.

#### Revision history

| Rev. | Date               | Change                                                                         |
|------|--------------------|--------------------------------------------------------------------------------|
| 4    | June 3, 2023       | Encryption at rest added                                                       |
| 5    | September 12, 2024 | Freeze dates moved from November 1 to October 19                               |
| 6    | May 1, 2026        | Planned life set at five years; processor target lowered from 75 to 65 percent |

## Loaner\_server\_test\_results\_2026-07.xlsx

[Open the file](inputs/Loaner_server_test_results_2026-07.xlsx) · Excel workbook, 12 KB

**Sheet: Read me**

| BranchLine loaner and trial server tests, June 15 to July 24, 2026 |   |   |   |
|---|---|---|---|
| Mei Hughes, Quality and Performance Engineering |   |   |   |
| Loaner servers were lent by Scajaquada Systems and Ridgeway Compute in the same models they later quoted. Harbor North gave us one trial web server for two weeks. Nobody lent a hosted database server. |   |   |   |
| Web steps: the request mix is the one recorded on the morning of February 3, 2026 (34 browse, 62 price/availability, 0.5 order and 7 account requests for each sign-in). Each step was held for 15 minutes and the CPU figure is the Windows "% Processor Time" average. |   |   |   |
| In the web steps and the database replay the ERP credit check was replaced with a stub that answers at once, because the ERP test partition is shared with the warehouse team. Order submission against the real ERP test partition was timed separately, one order at a time, and is on its own sheet. |   |   |   |
| The load generator tops out near 280 requests a second, so the two loaner web servers were not driven to their limit. WEB-TEST was. |   |   |   |
| Database replay used the June 30 backup. Default is max server memory 120 GB unless the sheet says otherwise. |   |   |   |
| Label | Server | Processor | Memory |
| WEB-TEST | Ours, same as WEB01-04 | 1 x Xeon E5-2620 v4, 8 cores | 64 GB |
| A-WEB | Scajaquada loaner | 1 x Xeon Silver 4510, 12 cores | 128 GB |
| B-WEB | Ridgeway loaner | 1 x EPYC 9124, 16 cores | 128 GB |
| C-WEB | Harbor North trial | 8 vCPU | 32 GB |
| DB02 | Ours, same as DB01 | 2 x Xeon E5-2643 v4, 12 cores | 256 GB |
| A-DB | Scajaquada loaner | 2 x Xeon Silver 4514Y, 32 cores | 512 GB |
| B-DB | Ridgeway loaner | 1 x EPYC 9174F, 16 cores | 384 GB |

**Sheet: Web steps**

| Web server steps, one server at a time |   |   |   |
|---|---|---|---|
| Server | Requests per second | CPU % | p95 page time (ms) |
| WEB-TEST | 15 | 9.6 | 390 |
| WEB-TEST | 30 | 19.3 | 392 |
| WEB-TEST | 45 | 29.8 | 398 |
| WEB-TEST | 60 | 40.9 | 417 |
| WEB-TEST | 70 | 50.1 | 443 |
| WEB-TEST | 80 | 59.5 | 494 |
| WEB-TEST | 90 | 70.9 | 608 |
| WEB-TEST | 100 | 84 | 949 |
| WEB-TEST | 106 | 95.3 | 1779 |
| A-WEB | 40 | 10.6 | 235 |
| A-WEB | 80 | 21.7 | 236 |
| A-WEB | 120 | 33.6 | 242 |
| A-WEB | 160 | 46.7 | 260 |
| A-WEB | 190 | 58.9 | 294 |
| B-WEB | 50 | 9.3 | 212 |
| B-WEB | 100 | 18.1 | 212 |
| B-WEB | 150 | 28.2 | 216 |
| B-WEB | 200 | 38.7 | 224 |
| B-WEB | 240 | 48.4 | 238 |
| B-WEB | 275 | 57.7 | 263 |
| C-WEB | 10 | 9.5 | 305 |
| C-WEB | 20 | 19 | 306 |
| C-WEB | 30 | 29.3 | 311 |
| C-WEB | 40 | 40.2 | 325 |
| C-WEB | 50 | 53.5 | 359 |
| C-WEB | 60 | 68.3 | 461 |
| C-WEB | 70 | 88.4 | 1024 |
| WEB-TEST at 106 requests a second was not stable; p95 was still climbing when the step ended. |   |   |   |

**Sheet: CPU per request**

| Processor time per request by type, measured in single-type runs |   |   |
|---|---|---|
| Request type | Web CPU ms per request (WEB-TEST) | Database CPU ms per request (DB02) |
| Browse | 140 | 32 |
| Price and availability | 55 | 42 |
| Order submit | 350 | 650 |
| Account | 160 | 70 |
| Measured at low load, under 20 percent CPU. |   |   |

**Sheet: Database replay**

| Database replay, processor use |   |   |   |
|---|---|---|---|
| Server | Replayed load (sign-ins per minute) | CPU % | SQL Server edition in test |
| DB02 | 40 | 14.6 | 2016 Standard |
| DB02 | 80 | 29.6 | 2016 Standard |
| DB02 | 120 | 46.9 | 2016 Standard |
| DB02 | 150 | 62 | 2016 Standard |
| DB02 | 170 | 74.4 | 2016 Standard |
| A-DB | 40 | 4.8 | 2022 Standard |
| A-DB | 80 | 8.8 | 2022 Standard |
| A-DB | 120 | 13.1 | 2022 Standard |
| A-DB | 160 | 17.4 | 2022 Standard |
| A-DB | 200 | 22.1 | 2022 Standard |
| A-DB | 240 | 26.9 | 2022 Standard |
| B-DB | 40 | 6.7 | 2022 Standard |
| B-DB | 80 | 12.4 | 2022 Standard |
| B-DB | 120 | 18.5 | 2022 Standard |
| B-DB | 160 | 25.3 | 2022 Standard |
| B-DB | 200 | 32.4 | 2022 Standard |
| B-DB | 240 | 39.7 | 2022 Standard |
| From the A-DB error log at startup: "SQL Server detected 2 sockets with 16 cores per socket and 32 logical processors per socket, 64 total logical processors; using 48 logical processors based on SQL Server licensing. This is an informational message; no user action is required." |   |   |   |

**Sheet: Database memory runs**

| B-DB at 130 sign-ins per minute, changing only the memory SQL Server may use |   |   |   |   |
|---|---|---|---|---|
| Edition in test | Max server memory (GB) | Data pages read from disk per second | p95 price and availability (ms) | p95 page time (ms) |
| 2022 Standard | 120 | 21900 | 770 | 590 |
| 2022 Enterprise (evaluation) | 160 | 11350 | 560 | 470 |
| 2022 Enterprise (evaluation) | 192 | 4120 | 410 | 395 |
| 2022 Enterprise (evaluation) | 224 | 1260 | 305 | 342 |
| 2022 Enterprise (evaluation) | 320 | 1180 | 298 | 338 |
| Raising max server memory above 128 GB on 2022 Standard made no difference to the buffer pool, so the larger runs used the Enterprise evaluation copy. |   |   |   |   |

**Sheet: Order submit timing**

| Order submission against the real ERP test partition |   |   |   |   |
|---|---|---|---|---|
| 200 orders each, one at a time, no other load. Times are averages in milliseconds. |   |   |   |   |
| Database server | Credit check (ERP) | ERP round trips per order | Order insert | Commit |
| DB02 | 1014 | 14 | 158 | 71 |
| A-DB | 1015 | 14 | 88 | 13 |
| B-DB | 1011 | 14 | 61 | 9 |
| Credit checks sent to the ERP test partition in parallel, outside BranchLine: |   |   |   |   |
| Parallel calls | Average credit check (ms) |   |   |   |
| 1 | 1012 |   |   |   |
| 4 | 1019 |   |   |   |
| 8 | 1033 |   |   |   |
| 12 | 1058 |   |   |   |

## Quote\_A\_Scajaquada\_Systems\_SQ-20618.pdf

[Open the file](inputs/Quote_A_Scajaquada_Systems_SQ-20618.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Scajaquada Systems | Quotation SQ-20618
Page 1
Scajaquada Systems
Quotation SQ-20618
August 5, 2026
Valid to September 30, 2026
2180 Wehrle Drive, Williamsville, NY
Prepared for: Brantmoor Supply Company, Infrastructure and Digital Commerce
Project: BranchLine server replacement
We propose a like-for-like replacement of your six production servers with current models. The design keeps the
layout your staff know: four web servers, one live database server and one standby.
Pricing
Item
Description
Qty
Unit
Amount
1
Web server R1-4510: 1U, 1 x Intel Xeon Silver 4510 (12 cores, 2.4
GHz), 128 GB, 2 x 960 GB NVMe mirrored, 2 x 25 GbE, dual
power supplies, 3-year next-business-day support
4
$9,950
$39,800
2
Database server R2-4514: 2U, 2 x Intel Xeon Silver 4514Y (16
cores each, 2.0 GHz), 512 GB, 6 x 3.84 TB NVMe mixed use, 2 x
25 GbE, dual power supplies, 3-year next-business-day support
2
$38,600
$77,200
3
Microsoft SQL Server 2022 Standard, 2-core pack (32 cores)
16
$3,945
$63,120
4
Microsoft Windows Server 2025 Standard, 16-core license
8
$1,176
$9,408
5
Delivery, rack installation and operating system build
1
$5,800
$5,800
Total before tax
$195,328
What you gain
Each database server moves from 12 cores to 32 and from 256 GB of memory to 512 GB, which lets SQL Server
hold the whole of your active data in memory and gives the database more than double the processor capacity.
The second database server is a passive standby fed by log shipping, so no SQL Server license is quoted for it.
Software Assurance is not included in this quotation.
Delivery
Servers ship five weeks from receipt of order. Installation and operating system build take three working days after
arrival. Application and database migration are by Brantmoor.

--- page 2 of 2 ---
Scajaquada Systems | Quotation SQ-20618
Page 2
Options
Option
Unit
Price each
Extend hardware support to years 4 and 5, web server
Server
$1,180
Extend hardware support to years 4 and 5, database server
Server
$2,900
Four-hour on-site response, years 1 to 3, per server
Server
$1,640
Remove and recycle an old server, with certificate
Server
$95
Configuration detail
Web server R1-4510
Database server R2-4514
Processors
1 x Xeon Silver 4510, 12 cores, 24 threads
2 x Xeon Silver 4514Y, 32 cores, 64
threads
Memory
8 x 16 GB DDR5
16 x 32 GB DDR5
Storage
2 x 960 GB NVMe, RAID 1
6 x 3.84 TB NVMe, RAID 10, 11.5 TB
usable
Network
2 x 25 GbE
2 x 25 GbE
Typical power draw
265 W
610 W
Terms
1. Net 30 days from delivery. 2. Any line may be ordered separately or left out; quantities may be changed at the unit prices shown.
3. Microsoft licenses are supplied under the customer's own agreement and are not returnable. 4. Memory and flash prices are
volatile. Prices are firm only to the validity date above. 5. Lead time is an estimate based on distributor stock on the date of this
quotation.
```

## Quote\_B\_Ridgeway\_Compute\_RC-5527-2.pdf

[Open the file](inputs/Quote_B_Ridgeway_Compute_RC-5527-2.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Ridgeway Compute | Proposal RC-5527 rev. 2
Page 1
Ridgeway Compute
Proposal RC-5527, revision 2
August 7, 2026 | Valid to October 9, 2026
Mark Boyd, Account Manager
95 Allens Creek Road, Rochester, NY
To: Gary Alvarez, Brantmoor Supply Company
Gary,
Thank you for the results from Ms. Hughes. They gave us what we needed to size this properly. Revision 2 follows.
Price
Item
Description
Qty
Unit
Amount
1
RC-1124 web server: 1U, 1 x AMD EPYC 9124 (16 cores, 3.0 GHz),
128 GB, 2 x 960 GB NVMe mirrored, 2 x 25 GbE, dual power supplies,
5-year next-business-day support
2
$13,480
$26,960
2
RC-1174F database server: 1U, 1 x AMD EPYC 9174F (16 cores, 4.1
GHz), 384 GB, 6 x 3.2 TB NVMe mixed use, 2 x 25 GbE, dual power
supplies, 5-year next-business-day support
2
$34,900
$69,800
3
Microsoft SQL Server 2022 Enterprise, 2-core pack (16 cores on each of
two servers)
16
$15,123
$241,968
4
Microsoft Windows Server 2025 Standard, 16-core license
4
$1,176
$4,704
5
Installation, cabling and operating system build, four servers
1
$6,500
$6,500
Total before tax
$349,932
Why two web servers are enough
Your own test put one RC-1124 at 200 requests a second with the processor at 39 percent. That makes a single server good for
more than 500 requests a second. Either server can carry the whole site alone, so you can stop paying to run four.
Why we specify SQL Server Enterprise
Three things you have told us you need point to Enterprise edition:
Memory. Ms. Hughes's runs show price and availability calls at 770 ms on Standard edition and 298 ms once SQL Server is
allowed past 128 GB. Standard edition stops at 128 GB. The memory in this server would sit idle without Enterprise.
Encryption. Your platform standard asks for encryption at rest. Transparent Data Encryption was an Enterprise feature when
your present system was bought, and you have gone without it since.
A second database server that earns its keep. With Enterprise availability groups the second server can be read from, so
reports and catalog pages can move to it. Both servers are therefore fully licensed.

--- page 2 of 2 ---
Ridgeway Compute | Proposal RC-5527 rev. 2
Page 2
Server configuration
RC-1124 web server
RC-1174F database server
Processor
1 x EPYC 9124, 16 cores, 32 threads
1 x EPYC 9174F, 16 cores, 32 threads
Memory
8 x 16 GB DDR5-4800
12 x 32 GB DDR5-4800
Storage
2 x 960 GB NVMe, RAID 1
6 x 3.2 TB NVMe, RAID 10, 9.6 TB usable
Network
2 x 25 GbE
2 x 25 GbE
Support
5 years, next business day
5 years, next business day
Changes to this proposal
Hardware quantities may be changed at the unit prices above. Each web server beyond two adds $900 to the installation line.
Software lines may be dropped if you prefer to buy through your own reseller; hardware prices do not depend on them.
Delivery
Eight weeks from receipt of order to arrival in Buffalo. Our engineers complete installation in the week after arrival.
Terms
Payment net 45 days from delivery. Warranty begins on delivery. Configuration changes after order may extend delivery. Migration of
BranchLine and its databases is not included.
Regards,
Mark Boyd
```

## Quote\_C\_Harbor\_North\_Hosting\_HN-3391.pdf

[Open the file](inputs/Quote_C_Harbor_North_Hosting_HN-3391.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Harbor North Hosting | Service proposal HN-3391
Page 1
Harbor North Hosting
Service proposal HN-3391
August 10, 2026
Valid to October 15, 2026
Columbus, Ohio
Customer: Brantmoor Supply Company (BranchLine contractor portal)
Harbor North would run BranchLine on our managed platform in Columbus, with no equipment to buy and a fixed
monthly price for 60 months. Your ERP stays in Buffalo and is reached over a private circuit.
Monthly charges
Service
Qty
Each
Per month
Web server, 8 vCPU, 32 GB
4
$240
$960
Database server, 16 vCPU, 256 GB, live
1
$870
$870
SQL Server 2022 Standard, per vCPU, live server
16
$38
$608
Database server, 16 vCPU, 256 GB, standby
1
$870
$870
Firewall, backup and monitoring
1
$350
$350
Private circuit, Buffalo to Columbus, 1 Gb
1
$380
$380
Total per month
$4,038
One-time setup: $6,500. Total over 60 months, setup included: $248,780.
Service summary
Feature
What is included
Processor
32 vCPU across four web servers and 16 vCPU for the database, against 12 cores in your
database server today
Availability
99.95 percent a month for each server. Standby database updated by log shipping every
five minutes; customer starts the failover
Operating system
Windows Server 2025, licensed and patched by Harbor North
Database
SQL Server 2022. SQL Server 2025 is planned for the second half of 2027
Round trip to Buffalo
18.6 ms average over the private circuit, measured July 16, 2026
Ready for migration
Ten weeks from signature, mostly circuit installation

--- page 2 of 2 ---
Harbor North Hosting | Service proposal HN-3391
Page 2
Rate card for changes in size
Rates apply for the full term and may be taken up at signature or later.
Item
Per month
Web server, 8 vCPU, 32 GB
$240
Web server, 16 vCPU, 64 GB
$470
Database server, 16 vCPU, 256 GB
$870
Database server, 24 vCPU, 256 GB
$1,205
Database server, 32 vCPU, 256 GB
$1,540
SQL Server 2022 Standard, per vCPU
$38
SQL Server 2022 Enterprise, per vCPU
$148
Availability group setup and monitoring, per pair of servers
$120
Terms
1. Term 60 months from the ready date. Early termination is charged at 50 percent of the remaining monthly fees. 2. A vCPU is one
processor thread on a host with Hyper-Threading on. Threads are not shared with other customers. 3. A passive standby that takes
no queries carries no SQL Server charge. 4. Sizes may go up at any time; they may go down once a year. 5. Response time
commitments cover our network and servers and do not extend to customer systems reached over the private circuit.
```

## branchline\_minute\_metrics\_2026-01-12\_to\_02-06.csv

[Open the file](inputs/branchline_minute_metrics_2026-01-12_to_02-06.csv) · CSV table, 637 KB

| minute | requests\_received | browse\_ok | price\_avail\_ok | order\_ok | account\_ok | http\_5xx | p95\_page\_ms | p95\_price\_avail\_ms | p95\_order\_ms | web01\_cpu\_pct | web02\_cpu\_pct | web03\_cpu\_pct | web04\_cpu\_pct | db01\_cpu\_pct | db01\_page\_reads\_sec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-12 05:00 | 274 | 83 | 165 | 0 | 24 | 2 | 384 | 332 |   | 1.6 | 1.9 | 1.7 | 2.2 | 3.1 | 1216 |
| 2026-01-12 05:01 | 267 | 93 | 155 | 0 | 18 | 1 | 435 | 304 |   | 1.5 | 1.8 | 1.2 | 1.8 | 2.6 | 1196 |
| 2026-01-12 05:02 | 221 | 79 | 124 | 2 | 16 | 0 | 410 | 298 | 1282 | 1.4 | 1.4 | 2.0 | 1.6 | 3.4 | 1140 |
| 2026-01-12 05:03 | 190 | 61 | 106 | 2 | 19 | 2 | 412 | 330 | 1537 | 1.5 | 1.4 | 1.1 | 1.5 | 2.9 | 1145 |
| 2026-01-12 05:04 | 202 | 75 | 116 | 2 | 9 | 0 | 476 | 306 | 1536 | 1.5 | 2.1 | 1.7 | 0.9 | 2.7 | 1145 |
| 2026-01-12 05:05 | 182 | 54 | 108 | 6 | 13 | 1 | 474 | 281 | 2106 | 1.6 | 1.2 | 1.8 | 1.2 | 2.4 | 1107 |
| 2026-01-12 05:06 | 188 | 57 | 117 | 3 | 11 | 0 | 427 | 313 | 1643 | 1.1 | 1.1 | 1.2 | 1.5 | 3.8 | 1130 |
| 2026-01-12 05:07 | 210 | 64 | 128 | 1 | 17 | 0 | 440 | 248 | 2129 | 1.7 | 2.0 | 1.3 | 1.5 | 3.0 | 1118 |
| 2026-01-12 05:08 | 186 | 63 | 113 | 1 | 9 | 0 | 411 | 312 | 1455 | 1.2 | 1.8 | 1.3 | 1.7 | 2.5 | 1133 |
| 2026-01-12 05:09 | 218 | 66 | 135 | 3 | 14 | 0 | 400 | 282 | 1357 | 2.3 | 1.4 | 1.6 | 1.9 | 2.6 | 1142 |
| 2026-01-12 05:10 | 209 | 70 | 120 | 0 | 14 | 5 | 441 | 308 |   | 1.5 | 1.6 | 1.2 | 2.3 | 2.9 | 1140 |
| 2026-01-12 05:11 | 239 | 80 | 137 | 3 | 18 | 1 | 439 | 324 | 1508 | 0.9 | 1.4 | 1.8 | 1.9 | 3.2 | 1193 |
| 2026-01-12 05:12 | 268 | 93 | 161 | 0 | 13 | 1 | 425 | 328 |   | 1.6 | 1.9 | 1.3 | 1.8 | 2.3 | 1252 |
| 2026-01-12 05:13 | 289 | 96 | 169 | 0 | 24 | 0 | 360 | 341 |   | 1.7 | 1.7 | 1.9 | 1.3 | 3.2 | 1283 |
| 2026-01-12 05:14 | 292 | 90 | 192 | 1 | 9 | 0 | 426 | 312 | 1163 | 1.8 | 1.9 | 1.4 | 2.4 | 3.0 | 1268 |
| 2026-01-12 05:15 | 339 | 108 | 201 | 3 | 27 | 0 | 402 | 326 | 1518 | 2.6 | 1.4 | 1.5 | 1.5 | 3.0 | 1292 |
| 2026-01-12 05:16 | 311 | 91 | 198 | 1 | 21 | 0 | 413 | 321 | 945 | 1.9 | 1.1 | 1.6 | 2.1 | 2.7 | 1308 |
| 2026-01-12 05:17 | 382 | 103 | 243 | 1 | 35 | 0 | 477 | 345 | 1260 | 2.1 | 2.0 | 2.2 | 2.1 | 2.3 | 1362 |
| 2026-01-12 05:18 | 331 | 95 | 202 | 1 | 26 | 7 | 448 | 368 | 1042 | 1.5 | 1.7 | 1.5 | 1.9 | 2.6 | 1283 |
| 2026-01-12 05:19 | 350 | 114 | 217 | 3 | 16 | 0 | 421 | 300 | 1533 | 1.8 | 1.6 | 1.9 | 1.8 | 3.3 | 1321 |
| 2026-01-12 05:20 | 346 | 121 | 204 | 2 | 18 | 1 | 438 | 330 | 1441 | 2.1 | 1.5 | 1.7 | 1.8 | 3.4 | 1429 |
| 2026-01-12 05:21 | 336 | 118 | 183 | 2 | 28 | 5 | 460 | 358 | 1386 | 1.5 | 2.0 | 2.5 | 0.7 | 2.8 | 1278 |
| 2026-01-12 05:22 | 406 | 120 | 255 | 4 | 19 | 8 | 428 | 353 | 1218 | 2.3 | 2.2 | 2.2 | 1.8 | 3.2 | 1416 |
| 2026-01-12 05:23 | 389 | 128 | 239 | 0 | 22 | 0 | 474 | 339 |   | 2.1 | 2.3 | 1.6 | 2.0 | 3.3 | 1375 |
| 2026-01-12 05:24 | 485 | 143 | 307 | 3 | 31 | 1 | 472 | 307 | 1342 | 3.0 | 2.3 | 1.8 | 2.1 | 3.7 | 1507 |
| 2026-01-12 05:25 | 474 | 162 | 269 | 0 | 41 | 2 | 420 | 310 |   | 2.2 | 2.3 | 1.9 | 2.8 | 3.2 | 1521 |
| 2026-01-12 05:26 | 547 | 187 | 317 | 2 | 30 | 11 | 449 | 364 | 1070 | 2.4 | 2.0 | 2.2 | 2.6 | 4.5 | 1625 |
| 2026-01-12 05:27 | 618 | 199 | 369 | 4 | 45 | 1 | 411 | 347 | 1750 | 2.3 | 2.5 | 3.3 | 2.8 | 3.8 | 1570 |
| 2026-01-12 05:28 | 707 | 223 | 424 | 1 | 55 | 4 | 461 | 389 | 1115 | 3.1 | 2.0 | 2.9 | 2.3 | 3.8 | 1783 |
| 2026-01-12 05:29 | 703 | 238 | 396 | 5 | 59 | 5 | 396 | 348 | 1260 | 2.0 | 3.5 | 2.6 | 2.6 | 4.3 | 1849 |
| 2026-01-12 05:30 | 789 | 257 | 470 | 2 | 55 | 5 | 432 | 322 | 1248 | 3.2 | 3.1 | 3.4 | 3.2 | 5.2 | 1984 |
| 2026-01-12 05:31 | 840 | 246 | 521 | 8 | 57 | 8 | 416 | 349 | 2031 | 3.6 | 3.0 | 3.0 | 3.0 | 4.4 | 1935 |
| 2026-01-12 05:32 | 783 | 259 | 464 | 2 | 58 | 0 | 439 | 313 | 1326 | 2.7 | 3.1 | 2.7 | 3.3 | 4.6 | 1929 |
| 2026-01-12 05:33 | 934 | 307 | 576 | 2 | 48 | 1 | 414 | 327 | 1252 | 3.1 | 2.8 | 2.4 | 2.7 | 5.1 | 2151 |
| 2026-01-12 05:34 | 844 | 273 | 519 | 5 | 47 | 0 | 460 | 334 | 1695 | 4.0 | 2.6 | 2.4 | 2.8 | 3.9 | 1945 |
| 2026-01-12 05:35 | 858 | 274 | 503 | 1 | 72 | 8 | 485 | 370 | 1783 | 4.0 | 3.3 | 3.6 | 3.2 | 4.3 | 1949 |
| 2026-01-12 05:36 | 906 | 271 | 557 | 3 | 70 | 5 | 464 | 334 | 1240 | 3.5 | 3.0 | 2.8 | 2.7 | 5.1 | 1960 |
| 2026-01-12 05:37 | 935 | 306 | 564 | 7 | 57 | 1 | 444 | 319 | 1443 | 3.4 | 2.4 | 3.4 | 2.7 | 5.0 | 2195 |
| 2026-01-12 05:38 | 921 | 296 | 532 | 4 | 80 | 9 | 430 | 324 | 1794 | 2.9 | 2.4 | 2.9 | 3.2 | 4.3 | 2232 |
| 2026-01-12 05:39 | 988 | 315 | 607 | 1 | 65 | 0 | 443 | 378 | 1541 | 3.0 | 3.8 | 3.4 | 3.6 | 4.3 | 2156 |
| 2026-01-12 05:40 | 997 | 342 | 584 | 2 | 65 | 4 | 432 | 366 | 1571 | 2.9 | 4.3 | 4.4 | 3.5 | 4.3 | 2197 |
| 2026-01-12 05:41 | 1045 | 329 | 640 | 2 | 74 | 0 | 448 | 322 | 1459 | 3.9 | 3.2 | 3.3 | 3.6 | 4.7 | 2023 |
| 2026-01-12 05:42 | 1097 | 357 | 658 | 6 | 74 | 2 | 427 | 372 | 1478 | 3.7 | 4.0 | 4.0 | 4.0 | 5.8 | 2416 |
| 2026-01-12 05:43 | 1170 | 384 | 684 | 10 | 88 | 4 | 449 | 369 | 2273 | 3.2 | 3.1 | 4.2 | 3.7 | 6.0 | 2315 |
| 2026-01-12 05:44 | 1133 | 367 | 677 | 8 | 78 | 3 | 449 | 349 | 1367 | 3.9 | 3.6 | 4.0 | 3.4 | 5.6 | 2419 |
| 2026-01-12 05:45 | 1201 | 380 | 684 | 8 | 110 | 19 | 438 | 386 | 2203 | 3.2 | 4.0 | 3.3 | 4.1 | 6.2 | 2205 |
| 2026-01-12 05:46 | 1164 | 393 | 688 | 5 | 76 | 2 | 560 | 389 | 1634 | 4.0 | 4.0 | 4.0 | 4.2 | 6.0 | 2378 |
| 2026-01-12 05:47 | 1278 | 436 | 735 | 5 | 86 | 16 | 431 | 378 | 1339 | 4.2 | 3.8 | 3.4 | 4.6 | 5.3 | 2269 |
| 2026-01-12 05:48 | 1288 | 407 | 766 | 5 | 98 | 12 | 474 | 353 | 1438 | 3.8 | 3.8 | 4.4 | 4.9 | 5.9 | 2552 |
| 2026-01-12 05:49 | 1344 | 441 | 793 | 5 | 90 | 15 | 446 | 348 | 1070 | 4.5 | 3.9 | 4.0 | 5.1 | 6.1 | 2513 |
| 2026-01-12 05:50 | 1442 | 508 | 829 | 5 | 100 | 0 | 422 | 370 | 1653 | 4.4 | 4.1 | 5.1 | 4.9 | 6.5 | 2986 |
| 2026-01-12 05:51 | 1388 | 439 | 850 | 3 | 92 | 4 | 471 | 353 | 1248 | 4.2 | 3.9 | 5.2 | 4.4 | 6.3 | 2829 |
| 2026-01-12 05:52 | 1521 | 470 | 932 | 7 | 111 | 1 | 507 | 381 | 1381 | 4.1 | 4.5 | 4.4 | 4.8 | 6.4 | 2972 |
| 2026-01-12 05:53 | 1527 | 532 | 888 | 5 | 102 | 0 | 462 | 387 | 1492 | 4.6 | 5.5 | 4.5 | 5.3 | 5.8 | 3050 |
| 2026-01-12 05:54 | 1718 | 554 | 1030 | 5 | 116 | 13 | 495 | 393 | 1419 | 5.6 | 5.3 | 5.0 | 5.7 | 7.7 | 3031 |
| 2026-01-12 05:55 | 1851 | 590 | 1102 | 11 | 130 | 18 | 465 | 410 | 1781 | 5.6 | 5.1 | 5.8 | 5.3 | 7.1 | 2961 |
| 2026-01-12 05:56 | 1683 | 547 | 1009 | 10 | 117 | 0 | 461 | 364 | 1670 | 5.9 | 5.5 | 5.6 | 4.6 | 7.6 | 2903 |
| 2026-01-12 05:57 | 1773 | 592 | 1051 | 7 | 122 | 1 | 480 | 408 | 1694 | 5.8 | 5.9 | 5.7 | 6.4 | 8.0 | 3671 |
| 2026-01-12 05:58 | 1985 | 661 | 1150 | 14 | 149 | 11 | 492 | 422 | 2884 | 5.9 | 5.8 | 6.3 | 5.9 | 9.0 | 3271 |

… (7,141 more rows and more columns in the original file)

## order\_submit\_trace\_2026-01-27\_and\_02-03.csv

[Open the file](inputs/order_submit_trace_2026-01-27_and_02-03.csv) · CSV table, 632 KB

| trace\_id | submitted\_at | lock\_wait\_ms | credit\_check\_ms | erp\_round\_trips | insert\_ms | commit\_ms | total\_ms | outcome |
|---|---|---|---|---|---|---|---|---|
| 4549064 | 2026-01-27 06:15:00.343 | 929 | 961 | 14 | 122 | 83 | 2102 | OK |
| 4549065 | 2026-01-27 06:15:02.671 | 0 | 1104 | 14 | 181 | 89 | 1380 | OK |
| 4549068 | 2026-01-27 06:15:03.076 | 975 | 1222 | 14 | 199 | 53 | 2454 | OK |
| 4549069 | 2026-01-27 06:15:04.663 | 868 | 1000 | 14 | 165 | 59 | 2098 | OK |
| 4549071 | 2026-01-27 06:15:04.947 | 1814 | 1039 | 14 | 157 | 104 | 3120 | OK |
| 4549074 | 2026-01-27 06:15:05.107 | 2960 | 1128 | 14 | 206 | 77 | 4377 | OK |
| 4549076 | 2026-01-27 06:15:05.246 | 4238 | 658 | 14 | 106 | 106 | 5114 | OK |
| 4549077 | 2026-01-27 06:15:05.465 | 4895 | 1378 | 14 | 118 | 38 | 6434 | OK |
| 4549080 | 2026-01-27 06:15:11.216 | 683 | 766 | 14 | 135 | 111 | 1701 | OK |
| 4549081 | 2026-01-27 06:15:12.661 | 255 | 1470 | 14 | 156 | 78 | 1965 | OK |
| 4549082 | 2026-01-27 06:15:14.316 | 310 | 912 | 14 | 0 | 67 | 1295 | DECLINED |
| 4549084 | 2026-01-27 06:15:15.277 | 334 | 980 | 14 | 168 | 70 | 1558 | OK |
| 4549087 | 2026-01-27 06:15:16.520 | 315 | 997 | 14 | 159 | 47 | 1524 | OK |
| 4549090 | 2026-01-27 06:15:17.313 | 731 | 789 | 14 | 188 | 38 | 1752 | OK |
| 4549091 | 2026-01-27 06:15:20.724 | 0 | 808 | 14 | 107 | 91 | 1012 | OK |
| 4549094 | 2026-01-27 06:15:25.322 | 0 | 931 | 14 | 169 | 46 | 1152 | OK |
| 4549097 | 2026-01-27 06:15:25.562 | 913 | 681 | 14 | 147 | 62 | 1809 | OK |
| 4549098 | 2026-01-27 06:15:25.776 | 1595 | 954 | 14 | 209 | 40 | 2804 | OK |
| 4549101 | 2026-01-27 06:15:26.711 | 1868 | 1343 | 14 | 143 | 41 | 3402 | OK |
| 4549102 | 2026-01-27 06:15:27.451 | 2662 | 1099 | 14 | 125 | 63 | 3955 | OK |
| 4549105 | 2026-01-27 06:15:27.641 | 3765 | 664 | 14 | 167 | 103 | 4705 | OK |
| 4549108 | 2026-01-27 06:15:29.618 | 2728 | 1406 | 14 | 173 | 71 | 4383 | OK |
| 4549109 | 2026-01-27 06:15:29.748 | 4253 | 858 | 14 | 114 | 89 | 5320 | OK |
| 4549112 | 2026-01-27 06:15:35.169 | 0 | 1165 | 14 | 140 | 72 | 1383 | OK |
| 4549113 | 2026-01-27 06:15:35.991 | 561 | 1142 | 14 | 234 | 73 | 2015 | OK |
| 4549115 | 2026-01-27 06:15:36.184 | 1822 | 1389 | 14 | 147 | 49 | 3413 | OK |
| 4549117 | 2026-01-27 06:15:37.174 | 2423 | 1299 | 14 | 182 | 67 | 3978 | OK |
| 4549120 | 2026-01-27 06:15:39.037 | 2114 | 1254 | 14 | 154 | 60 | 3588 | OK |
| 4549123 | 2026-01-27 06:15:40.324 | 2301 | 811 | 14 | 341 | 54 | 3513 | OK |
| 4549124 | 2026-01-27 06:15:42.903 | 935 | 837 | 14 | 140 | 73 | 1990 | OK |
| 4549126 | 2026-01-27 06:15:44.860 | 33 | 1317 | 14 | 187 | 72 | 1616 | OK |
| 4549128 | 2026-01-27 06:15:49.106 | 0 | 1302 | 14 | 93 | 51 | 1451 | OK |
| 4549129 | 2026-01-27 06:15:49.500 | 1057 | 1091 | 14 | 173 | 67 | 2395 | OK |
| 4549131 | 2026-01-27 06:15:50.608 | 1287 | 1413 | 14 | 186 | 37 | 2928 | OK |
| 4549132 | 2026-01-27 06:15:52.135 | 1401 | 1007 | 14 | 0 | 60 | 2474 | DECLINED |
| 4549133 | 2026-01-27 06:15:54.131 | 477 | 1342 | 14 | 174 | 94 | 2093 | OK |
| 4549135 | 2026-01-27 06:15:55.058 | 1167 | 1363 | 14 | 147 | 54 | 2736 | OK |
| 4549136 | 2026-01-27 06:15:56.331 | 1464 | 875 | 14 | 141 | 75 | 2560 | OK |
| 4549137 | 2026-01-27 06:15:57.419 | 1472 | 1037 | 14 | 239 | 67 | 2821 | OK |
| 4549139 | 2026-01-27 06:15:57.988 | 2252 | 1471 | 14 | 135 | 64 | 3928 | OK |
| 4549141 | 2026-01-27 06:16:00.918 | 998 | 833 | 14 | 155 | 151 | 2144 | OK |
| 4549143 | 2026-01-27 06:16:03.260 | 0 | 660 | 14 | 167 | 77 | 910 | OK |
| 4549144 | 2026-01-27 06:16:05.068 | 0 | 1085 | 14 | 219 | 125 | 1436 | OK |
| 4549145 | 2026-01-27 06:16:06.060 | 444 | 998 | 14 | 132 | 42 | 1622 | OK |
| 4549148 | 2026-01-27 06:16:12.405 | 0 | 1067 | 14 | 191 | 79 | 1343 | OK |
| 4549150 | 2026-01-27 06:16:15.839 | 0 | 1264 | 14 | 142 | 35 | 1447 | OK |
| 4549153 | 2026-01-27 06:16:15.971 | 1315 | 935 | 14 | 144 | 61 | 2461 | OK |
| 4549156 | 2026-01-27 06:16:16.032 | 2400 | 721 | 14 | 114 | 51 | 3293 | OK |
| 4549158 | 2026-01-27 06:16:19.227 | 97 | 922 | 14 | 193 | 48 | 1267 | OK |
| 4549159 | 2026-01-27 06:16:22.697 | 0 | 947 | 14 | 147 | 38 | 1138 | OK |
| 4549161 | 2026-01-27 06:16:23.236 | 599 | 661 | 14 | 141 | 101 | 1509 | OK |
| 4549163 | 2026-01-27 06:16:24.276 | 469 | 1084 | 14 | 78 | 73 | 1710 | OK |
| 4549166 | 2026-01-27 06:16:27.897 | 0 | 1319 | 14 | 188 | 63 | 1576 | OK |
| 4549169 | 2026-01-27 06:16:29.352 | 121 | 1572 | 14 | 163 | 96 | 1958 | OK |
| 4549170 | 2026-01-27 06:16:29.455 | 1855 | 1062 | 14 | 200 | 74 | 3197 | OK |
| 4549172 | 2026-01-27 06:16:31.498 | 1154 | 1152 | 14 | 196 | 59 | 2567 | OK |
| 4549174 | 2026-01-27 06:16:33.006 | 1059 | 1586 | 14 | 197 | 53 | 2902 | OK |
| 4549175 | 2026-01-27 06:16:33.447 | 2460 | 983 | 14 | 117 | 73 | 3638 | OK |
| 4549177 | 2026-01-27 06:16:35.082 | 2004 | 755 | 14 | 151 | 39 | 2955 | OK |

… (10,707 more rows in the original file)

## signin\_sessions\_by\_quarter\_hour.csv

[Open the file](inputs/signin_sessions_by_quarter_hour.csv) · CSV table, 16 KB

| # Customer sign-in service (cloud tenant BSC-PROD). Export of new portal sessions by quarter hour | weekdays 05:00-11:00 local. |   |   |   |
|---|---|---|---|---|
| # new\_sessions = first sign-in of the day for a browser or device. A session token lasts 12 hours; refreshing or resubmitting a portal page does not create another. |   |   |   |   |
| # token\_renewals = background renewals by pages already open. Sign-in pages are served by the sign-in service | not by WEB01-04. |   |   |   |
| quarter\_hour\_start | new\_sessions | token\_renewals | failed\_sign\_ins | distinct\_contractor\_accounts |
| 2026-01-12 05:00 | 35 | 178 | 1 | 24 |
| 2026-01-12 05:15 | 87 | 415 | 3 | 60 |
| 2026-01-12 05:30 | 156 | 832 | 5 | 112 |
| 2026-01-12 05:45 | 261 | 1275 | 10 | 196 |
| 2026-01-12 06:00 | 372 | 1802 | 6 | 261 |
| 2026-01-12 06:15 | 583 | 3128 | 18 | 418 |
| 2026-01-12 06:30 | 675 | 3403 | 15 | 480 |
| 2026-01-12 06:45 | 794 | 4330 | 17 | 563 |
| 2026-01-12 07:00 | 723 | 3960 | 13 | 522 |
| 2026-01-12 07:15 | 672 | 3566 | 18 | 483 |
| 2026-01-12 07:30 | 632 | 3186 | 11 | 442 |
| 2026-01-12 07:45 | 550 | 2853 | 15 | 383 |
| 2026-01-12 08:00 | 477 | 2581 | 10 | 334 |
| 2026-01-12 08:15 | 428 | 2332 | 6 | 312 |
| 2026-01-12 08:30 | 389 | 2143 | 7 | 276 |
| 2026-01-12 08:45 | 335 | 1652 | 7 | 239 |
| 2026-01-12 09:00 | 327 | 1724 | 8 | 234 |
| 2026-01-12 09:15 | 324 | 1575 | 5 | 226 |
| 2026-01-12 09:30 | 333 | 1725 | 10 | 232 |
| 2026-01-12 09:45 | 296 | 1614 | 9 | 213 |
| 2026-01-12 10:00 | 304 | 1691 | 8 | 214 |
| 2026-01-12 10:15 | 315 | 1656 | 5 | 238 |
| 2026-01-12 10:30 | 340 | 1793 | 5 | 245 |
| 2026-01-12 10:45 | 289 | 1452 | 7 | 208 |
| 2026-01-13 05:00 | 19 | 97 | 0 | 13 |
| 2026-01-13 05:15 | 49 | 273 | 2 | 35 |
| 2026-01-13 05:30 | 109 | 541 | 1 | 77 |
| 2026-01-13 05:45 | 222 | 1148 | 3 | 154 |
| 2026-01-13 06:00 | 347 | 1890 | 3 | 256 |
| 2026-01-13 06:15 | 490 | 2736 | 11 | 352 |
| 2026-01-13 06:30 | 661 | 3562 | 13 | 476 |
| 2026-01-13 06:45 | 702 | 3577 | 8 | 476 |
| 2026-01-13 07:00 | 733 | 3768 | 15 | 491 |
| 2026-01-13 07:15 | 651 | 3339 | 15 | 469 |
| 2026-01-13 07:30 | 609 | 3257 | 13 | 433 |
| 2026-01-13 07:45 | 553 | 2990 | 8 | 386 |
| 2026-01-13 08:00 | 503 | 2752 | 13 | 354 |
| 2026-01-13 08:15 | 421 | 2134 | 11 | 303 |
| 2026-01-13 08:30 | 406 | 2013 | 6 | 287 |
| 2026-01-13 08:45 | 346 | 1931 | 12 | 254 |
| 2026-01-13 09:00 | 342 | 1761 | 6 | 243 |
| 2026-01-13 09:15 | 295 | 1409 | 3 | 212 |
| 2026-01-13 09:30 | 291 | 1418 | 6 | 205 |
| 2026-01-13 09:45 | 325 | 1584 | 11 | 232 |
| 2026-01-13 10:00 | 301 | 1508 | 9 | 212 |
| 2026-01-13 10:15 | 327 | 1752 | 6 | 228 |
| 2026-01-13 10:30 | 283 | 1503 | 7 | 200 |
| 2026-01-13 10:45 | 326 | 1735 | 6 | 233 |
| 2026-01-14 05:00 | 31 | 155 | 2 | 21 |
| 2026-01-14 05:15 | 54 | 306 | 0 | 37 |
| 2026-01-14 05:30 | 140 | 677 | 5 | 99 |
| 2026-01-14 05:45 | 239 | 1275 | 4 | 170 |
| 2026-01-14 06:00 | 375 | 1937 | 10 | 266 |
| 2026-01-14 06:15 | 532 | 2746 | 13 | 376 |
| 2026-01-14 06:30 | 681 | 3912 | 15 | 487 |
| 2026-01-14 06:45 | 776 | 4345 | 15 | 542 |

… (424 more rows in the original file)
