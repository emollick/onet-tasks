# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MP82\_Performance\_Test\_Report\_2025.pdf

[Open the file](inputs/MP82_Performance_Test_Report_2025.pdf) · PDF, 62 KB

```
--- page 1 of 3 ---
Fallowfield Municipal Software, Inc.   MillPoint 8.2 Annual Performance Test, June 2025
Page 1
MillPoint 8.2: Annual Performance Test 2025
For Three Runs Joint Tax Bureau, under Schedule C of Agreement TR-2022-07
Issued June 23, 2025. Prepared by Latoya Welch, Quality Assurance. Reviewed by Steven Alexander, QA Manager.
Overall result: Meets Schedule C
Requirement
Required
Measured
Result
C-1 Load
300 taxpayer and 20 counter sessions for 60
minutes
300 and 20 throughout
Met
C-2 Response time
95th percentile of each transaction within its
limit
All 11 within limit
Met
C-3 Failed transactions
No more than 0.50% of all; no more than
0.25% of payments
0.09% (28 of 31,386); 0.13% (3 of
2,277)
Met
C-4 Payments
completed
At least 1,500
1,753
Met
C-5 150 percent load
Each transaction within 1.5 times its limit;
failures no more than 1.00%
All 11 within limit; 0.11% failed
Met
C-6 Servers
Average processor no more than 70%,
memory no more than 85%
Highest processor 45.1% (APP1);
highest memory 74.9% (DB1)
Met
1. What was tested
Build 8.2.3.1904. Measured hour: Tuesday, June 17, 2025, 10:10 to 11:10 a.m. 150 percent load: Wednesday, June
18, 2025, 10:25 to 10:40 a.m. Both were run with Apache JMeter 5.6.3 in the MP-PERF environment. MP-PERF has
the same servers as production. It differed in two ways: card and e-check payments went to a processor simulator
that answers in 1.2 seconds, and receipt e-mails were captured and not sent.
2. Measured hour
Transaction
Run
Failed
Mean, s
Median, s
95th pct, s
Longest, s
Limit, s
T01 Open home page
4,902
1
0.65
0.60
1.09
2.31
2.00
T02 Sign in
4,914
13
1.12
1.04
1.95
3.97
3.00
T03 Parcel search
4,921
11
1.34
1.23
2.37
4.68
3.00
T04 View bill
4,917
0
1.48
1.41
2.31
3.62
4.00
T05 Payment entry
1,749
0
0.92
0.86
1.55
2.48
3.00
T06 Submit payment
1,755
2
3.31
3.18
4.78
6.90
6.00
T07 Online receipt
1,751
0
0.74
0.69
1.21
2.05
4.00
T08 Sign out
4,908
0
0.36
0.34
0.59
1.21
2.00
K01 Counter lookup
524
0
0.77
0.72
1.34
1.96
2.00
K02 Post counter payment
522
1
1.21
1.14
2.06
3.35
3.00
K03 Print counter receipt
523
0
0.71
0.66
1.16
1.88
4.00

--- page 2 of 3 ---
Fallowfield Municipal Software, Inc.   MillPoint 8.2 Annual Performance Test, June 2025
Page 2
3. Failed transactions
Transaction
Code
Number
Cause
T01 Open home page
502
1
Single dropped connection at WEB1.
T02 Sign in
500
13
Session table lock on simultaneous sign-ins (MP-3127, open).
T03 Parcel search
200
11
Page loaded, but without the “Amount due” text the test checks for. Not
investigated further.
T06 Submit payment
504
2
Simulator did not answer within 30 seconds.
K02 Post counter payment
500
1
Batch number conflict (MP-3140, fixed in 8.2.4).
4. Response time over the measured hour
5. Servers, measured hour
Server
Average processor, %
Average memory, %
WEB1
26.8
55.9
WEB2
27.5
56.3
APP1
45.1
65.2
DOC1
35.6
52.7
DB1
41.3
74.9
DOC1 makes the PDF bills and receipts. The 8.2 bill is one page, 118 KB on average as received by the browser.

--- page 3 of 3 ---
Fallowfield Municipal Software, Inc.   MillPoint 8.2 Annual Performance Test, June 2025
Page 3
6. 150 percent load
450 taxpayer and 30 counter sessions, 15 minutes. 11,204 transactions, 12 failed (0.11%).
Transaction
95th pct, s
Limit, s
T01 Open home page
1.18
3.00
T02 Sign in
2.16
4.50
T03 Parcel search
2.58
4.50
T04 View bill
2.97
6.00
T05 Payment entry
1.66
4.50
T06 Submit payment
5.41
9.00
T07 Online receipt
1.44
6.00
T08 Sign out
0.60
3.00
K01 Counter lookup
1.47
3.00
K02 Post counter payment
2.35
4.50
K03 Print counter receipt
1.39
6.00
7. Comparison with 2024
No comparison is made. The 2024 test was run at 200 taxpayer sessions, before Amendment 2 raised the load.
```

## MP84\_environment.xlsx

[Open the file](inputs/MP84_environment.xlsx) · Excel workbook, 8 KB

**Sheet: Servers**

| MP-PERF and production servers, checked 2026-06-12 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Host | Role | vCPU, MP-PERF | vCPU, production | RAM GB, MP-PERF | RAM GB, production | OS |
| WEB1 | Web server, taxpayer portal | 4 | 4 | 16 | 16 | Windows Server 2022 |
| WEB2 | Web server, taxpayer portal and counter | 4 | 4 | 16 | 16 | Windows Server 2022 |
| APP1 | Application services | 8 | 8 | 32 | 32 | Windows Server 2022 |
| DOC1 | PDF bills, online receipts, counter receipts | 4 | 4 | 16 | 16 | Windows Server 2022 |
| DB1 | SQL Server database | 8 | 8 | 64 | 64 | Windows Server 2022 |
| DB2 | Read-only copy for reports | not present | 4 | not present | 32 | Windows Server 2022 |

**Sheet: Software**

| Software versions |   |   |   |
|---|---|---|---|
| Item | MP-PERF | Production on July 1, 2026 | Note |
| MillPoint | 8.4.0.2217 | 8.4.0.2217 | Production is on 8.2.6.2011 until the June 27 upgrade |
| SQL Server | 2022 CU18 | 2022 CU18 |   |
| IIS | 10.0 | 10.0 |   |
| Document service (DOC1) | 3.1.0 | 3.1.0 | Was 2.7.4 with MillPoint 8.2 |
| Document service: render workers | 4 | 4 | DocService.config RenderWorkers |
| Document service: queue limit | 30 | 30 | DocService.config MaxQueued. A request that finds 30 waiting is refused with code 503 |
| Payment gateway time-out | 30 s | 30 s | Returns code 504 |
| Apache JMeter | 5.6.3 | n/a | Load generator LG1, separate VM, 8 vCPU |

**Sheet: Data**

| Test data |   |   |   |
|---|---|---|---|
| Item | MP-PERF | Production | Note |
| Parcels | 41212 | 41212 | Production copy restored 2026-05-29, names and account numbers masked |
| 2026 bills issued | 41212 | 41212 | Trial billing run 2026-06-03 |
| Taxpayer logins | 23874 | 23874 | Passwords reset for test |
| Payment history | 2019 to 2026-05-29 | 2019 to date |   |
| Test accounts used | 6000 | n/a | taxpayers.csv, drawn at random from parcels with a login |

**Sheet: Differences**

| Ways MP-PERF differs from production |   |   |   |
|---|---|---|---|
| No. | Item | MP-PERF | Production |
| 1 | Payment processor | Simulator, fixed 1.2 s answer, approves every payment | Live card and e-check processor |
| 2 | Receipt e-mail | Captured by a local mail sink, not sent | Sent through the mail relay |
| 3 | DB2 | Not present. The web pages under test do not read from it | Read-only copy used for staff reports |
| 4 | Firewall | Load generator is inside the network; traffic does not cross the web application firewall | All taxpayer traffic crosses it |

## MP84\_jmeter\_results.zip

[Open the file](inputs/MP84_jmeter_results.zip) · ZIP archive, 1.2 MB

```
MP84_peak_20260616.jtl  (5,120,505 bytes)
MP84_step_20260617.jtl  (6,641,937 bytes)
```

## MP84\_peak\_step.jmx

[Open the file](inputs/MP84_peak_step.jmx) · JMX file, 54 KB

```
<?xml version="1.0" encoding="UTF-8"?>
<jmeterTestPlan version="1.2" properties="5.0" jmeter="5.6.3">
  <hashTree>
    <TestPlan guiclass="TestPlanGui" testclass="TestPlan" testname="MillPoint 8.4 Annual Performance Test" enabled="true">
      <stringProp name="TestPlan.comments">Agreement TR-2022-07, Schedule C. Peak run: defaults. Step run: set tp2, ct2, tp3, ct3 and ramp=300. J. Woods 2026-06-11</stringProp>
      <boolProp name="TestPlan.functional_mode">false</boolProp>
      <boolProp name="TestPlan.serialize_threadgroups">false</boolProp>
      <elementProp name="TestPlan.user_defined_variables" elementType="Arguments" guiclass="ArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
        <collectionProp name="Arguments.arguments">
          <elementProp name="host" elementType="Argument">
            <stringProp name="Argument.name">host</stringProp>
            <stringProp name="Argument.value">mp-perf.fallowfieldmunicipal.com</stringProp>
            <stringProp name="Argument.metadata">=</stringProp>
          </elementProp>
        </collectionProp>
      </elementProp>
    </TestPlan>
    <hashTree>
      <ConfigTestElement guiclass="HttpDefaultsGui" testclass="ConfigTestElement" testname="MP-PERF address" enabled="true">
        <stringProp name="HTTPSampler.domain">${host}</stringProp>
        <stringProp name="HTTPSampler.protocol">https</stringProp>
        <stringProp name="HTTPSampler.port">443</stringProp>
        <stringProp name="HTTPSampler.connect_timeout">10000</stringProp>
        <stringProp name="HTTPSampler.response_timeout">60000</stringProp>
      </ConfigTestElement>
      <hashTree/>
      <CookieManager guiclass="CookiePanel" testclass="CookieManager" testname="Cookies" enabled="true">
        <collectionProp name="CookieManager.cookies"/>
        <boolProp name="CookieManager.clearEachIteration">true</boolProp>
      </CookieManager>
      <hashTree/>
      <CSVDataSet guiclass="TestBeanGUI" testclass="CSVDataSet" testname="taxpayers.csv" enabled="true">
        <stringProp name="delimiter">,</stringProp>
        <stringProp name="fileEncoding">UTF-8</stringProp>
        <stringProp name="filename">data/taxpayers.csv</stringProp>
        <boolProp name="ignoreFirstLine">true</boolProp>
        <boolProp name="quotedData">false</boolProp>
        <boolProp name="recycle">true</boolProp>
        <stringProp name="shareMode">shareMode.all</stringProp>
        <boolProp name="stopThread">false</boolProp>
        <stringProp name="variableNames">login,password,parcel_id,pay_method</stringProp>
      </CSVDataSet>
      <hashTree/>
      <CSVDataSet guiclass="TestBeanGUI" testclass="CSVDataSet" testname="counter.csv" enabled="true">
        <stringProp name="delimiter">,</stringProp>
        <stringProp name="fileEncoding">UTF-8</stringProp>
        <stringProp name="filename">data/counter.csv</stringProp>
        <boolProp name="ignoreFirstLine">true</boolProp>
        <boolProp name="quotedData">false</boolProp>
        <boolProp name="recycle">true</boolProp>
        <stringProp name="shareMode">shareMode.all</stringProp>
        <boolProp name="stopThread">false</boolProp>
        <stringProp name="variableNames">tender,amount</stringProp>
      </CSVDataSet>
      <hashTree/>
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Taxpayers" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController" guiclass="LoopControlPanel" testclass="LoopController" testname="Loop Controller" enabled="true">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <intProp name="LoopController.loops">-1</intProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">${__P(tp1,300)}</stringProp>
        <stringProp name="ThreadGroup.ramp_time">${__P(ramp,600)}</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.duration">${__P(duration,4260)}</stringProp>
        <stringProp name="ThreadGroup.delay">0</stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">false</boolProp>
      </ThreadGroup>
      <hashTree>
        <ModuleController guiclass="ModuleControllerGui" testclass="ModuleController" testname="Run: Taxpayer path" enabled="true">
          <collectionProp name="ModuleController.node_path">
            <stringProp name="2170694449">Test Plan</stringProp>
            <stringProp name="1406382072">MillPoint 8.4 Annual Performance Test</stringProp>
            <stringProp name="1269475055">Taxpayer path</stringProp>
          </collectionProp>
        </ModuleController>
        <hashTree/>
      </hashTree>
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Counter" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController" guiclass="LoopControlPanel" testclass="LoopController" testname="Loop Controller" enabled="true">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <intProp name="LoopController.loops">-1</intProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">${__P(ct1,20)}</stringProp>
        <stringProp name="ThreadGroup.ramp_time">${__P(ramp,600)}</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.duration">${__P(duration,4260)}</stringProp>
        <stringProp name="ThreadGroup.delay">0</stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">false</boolProp>
      </ThreadGroup>
      <hashTree>
        <ModuleController guiclass="ModuleControllerGui" testclass="ModuleController" testname="Run: Counter path" enabled="true">
          <collectionProp name="ModuleController.node_path">
            <stringProp name="2170694449">Test Plan</stringProp>
            <stringProp name="1406382072">MillPoint 8.4 Annual Performance Test</stringProp>
            <stringProp name="661323406">Counter path</stringProp>
          </collectionProp>
        </ModuleController>
        <hashTree/>
      </hashTree>
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Taxpayers step 2" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController" guiclass="LoopControlPanel" testclass="LoopController" testname="Loop Controller" enabled="true">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <intProp name="LoopController.loops">-1</intProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">${__P(tp2,0)}</stringProp>
        <stringProp name="ThreadGroup.ramp_time">${__P(ramp,600)}</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.duration">${__jexl3(${__P(duration,4260)} - 1200)}</stringProp>
        <stringProp name="ThreadGroup.delay">1200</stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">false</boolProp>
      </ThreadGroup>
      <hashTree>
        <ModuleController guiclass="ModuleControllerGui" testclass="ModuleController" testname="Run: Taxpayer path" enabled="true">
          <collectionProp name="ModuleController.node_path">
            <stringProp name="2170694449">Test Plan</stringProp>
            <stringProp name="1406382072">MillPoint 8.4 Annual Performance Test</stringProp>
            <stringProp name="1269475055">Taxpayer path</stringProp>
          </collectionProp>
        </ModuleController>
        <hashTree/>
      </hashTree>
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Counter step 2" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController" guiclass="LoopControlPanel" testclass="LoopController" testname="Loop Controller" enabled="true">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <intProp name="LoopController.loops">-1</intProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">${__P(ct2,0)}</stringProp>
        <stringProp name="ThreadGroup.ramp_time">${__P(ramp,600)}</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.duration">${__jexl3(${__P(duration,4260)} - 1200)}</stringProp>
        <stringProp name="ThreadGroup.delay">1200</stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">false</boolProp>
      </ThreadGroup>
      <hashTree>
        <ModuleController guiclass="ModuleControllerGui" testclass="ModuleController" testname="Run: Counter path" enabled="true">
          <collectionProp name="ModuleController.node_path">
            <stringProp name="2170694449">Test Plan</stringProp>
            <stringProp name="1406382072">MillPoint 8.4 Annual Performance Test</stringProp>
            <stringProp name="661323406">Counter path</stringProp>
          </collectionProp>
        </ModuleController>
        <hashTree/>
      </hashTree>
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Taxpayers step 3" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController" guiclass="LoopControlPanel" testclass="LoopController" testname="Loop Controller" enabled="true">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <intProp name="LoopController.loops">-1</intProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">${__P(tp3,0)}</stringProp>
        <stringProp name="ThreadGroup.ramp_time">${__P(ramp,600)}</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.duration">${__jexl3(${__P(duration,4260)} - 2400)}</stringProp>
        <stringProp name="ThreadGroup.delay">2400</stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">false</boolProp>
      </ThreadGroup>
      <hashTree>
        <ModuleController guiclass="ModuleControllerGui" testclass="ModuleController" testname="Run: Taxpayer path" enabled="true">
          <collectionProp name="ModuleController.node_path">
            <stringProp name="2170694449">Test Plan</stringProp>
            <stringProp name="1406382072">MillPoint 8.4 Annual Performance Test</stringProp>
            <stringProp name="1269475055">Taxpayer path</stringProp>
          </collectionProp>
        </ModuleController>
        <hashTree/>
      </hashTree>
      <ThreadGroup guiclass="ThreadGroupGui" testclass="ThreadGroup" testname="Counter step 3" enabled="true">
        <stringProp name="ThreadGroup.on_sample_error">continue</stringProp>
        <elementProp name="ThreadGroup.main_controller" elementType="LoopController" guiclass="LoopControlPanel" testclass="LoopController" testname="Loop Controller" enabled="true">
          <boolProp name="LoopController.continue_forever">false</boolProp>
          <intProp name="LoopController.loops">-1</intProp>
        </elementProp>
        <stringProp name="ThreadGroup.num_threads">${__P(ct3,0)}</stringProp>
        <stringProp name="ThreadGroup.ramp_time">${__P(ramp,600)}</stringProp>
        <boolProp name="ThreadGroup.scheduler">true</boolProp>
        <stringProp name="ThreadGroup.duration">${__jexl3(${__P(duration,4260)} - 2400)}</stringProp>
        <stringProp name="ThreadGroup.delay">2400</stringProp>
        <boolProp name="ThreadGroup.same_user_on_next_iteration">false</boolProp>
      </ThreadGroup>
      <hashTree>
        <ModuleController guiclass="ModuleControllerGui" testclass="ModuleController" testname="Run: Counter path" enabled="true">
          <collectionProp name="ModuleController.node_path">
            <stringProp name="2170694449">Test Plan</stringProp>
            <stringProp name="1406382072">MillPoint 8.4 Annual Performance Test</stringProp>
            <stringProp name="661323406">Counter path</stringProp>
          </collectionProp>
        </ModuleController>
        <hashTree/>
      </hashTree>
      <TestFragmentController guiclass="TestFragmentControllerGui" testclass="TestFragmentController" testname="Taxpayer path" enabled="false"/>
      <hashTree>
        <TransactionController guiclass="TransactionControllerGui" testclass="TransactionController" testname="T01 Open home page" enabled="true">
          <boolProp name="TransactionController.includeTimers">false</boolProp>
          <boolProp name="TransactionController.parent">true</boolProp>
        </TransactionController>
        <hashTree>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET /" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree/>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET site.css" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/assets/site.css</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree/>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET app.js" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/assets/app.js</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree/>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET seal.png" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/assets/bureau-seal.png</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree/>
        </hashTree>
        <TestAction guiclass="TestActionGui" testclass="TestAction" testname="Think time 20 to 50 s" enabled="true">
          <intProp name="ActionProcessor.action">1</intProp>
          <intProp name="ActionProcessor.target">0</intProp>
          <stringProp name="ActionProcessor.duration">${__Random(20000,50000)}</stringProp>
        </TestAction>
        <hashTree/>
        <TransactionController guiclass="TransactionControllerGui" testclass="TransactionController" testname="T02 Sign in" enabled="true">
          <boolProp name="TransactionController.includeTimers">false</boolProp>
          <boolProp name="TransactionController.parent">true</boolProp>
        </TransactionController>
        <hashTree>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET /account/signin" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/account/signin</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree>
            <RegexExtractor guiclass="RegexExtractorGui" testclass="RegexExtractor" testname="Get csrf" enabled="true">
              <stringProp name="RegexExtractor.useHeaders">false</stringProp>
              <stringProp name="RegexExtractor.refname">csrf</stringProp>
              <stringProp name="RegexExtractor.regex">name="__token" value="([^"]+)"</stringProp>
              <stringProp name="RegexExtractor.template">$1$</stringProp>
              <stringProp name="RegexExtractor.default">NOT_FOUND</stringProp>
              <stringProp name="RegexExtractor.match_number">1</stringProp>
            </RegexExtractor>
            <hashTree/>
          </hashTree>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="POST /account/signin" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments">
                <elementProp name="__token" elementType="HTTPArgument">
                  <boolProp name="HTTPArgument.always_encode">true</boolProp>
                  <stringProp name="Argument.value">${csrf}</stringProp>
                  <stringProp name="Argument.metadata">=</stringProp>
                  <boolProp name="HTTPArgument.use_equals">true</boolProp>
                  <stringProp name="Argument.name">__token</stringProp>
                </elementProp>
                <elementProp name="login" elementType="HTTPArgument">
                  <boolProp name="HTTPArgument.always_encode">true</boolProp>
                  <stringProp name="Argument.value">${login}</stringProp>
                  <stringProp name="Argument.metadata">=</stringProp>
                  <boolProp name="HTTPArgument.use_equals">true</boolProp>
                  <stringProp name="Argument.name">login</stringProp>
                </elementProp>
                <elementProp name="password" elementType="HTTPArgument">
                  <boolProp name="HTTPArgument.always_encode">true</boolProp>
                  <stringProp name="Argument.value">${password}</stringProp>
                  <stringProp name="Argument.metadata">=</stringProp>
                  <boolProp name="HTTPArgument.use_equals">true</boolProp>
                  <stringProp name="Argument.name">password</stringProp>
                </elementProp>
              </collectionProp>
            </elementProp>
            <stringProp name="HTTPSampler.path">/account/signin</stringProp>
            <stringProp name="HTTPSampler.method">POST</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree>
            <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Page contains: Sign out" enabled="true">
              <collectionProp name="Asserion.test_strings">
                <stringProp name="49586">Sign out</stringProp>
              </collectionProp>
              <stringProp name="Assertion.custom_message"/>
              <stringProp name="Assertion.test_field">Assertion.response_data</stringProp>
              <boolProp name="Assertion.assume_success">false</boolProp>
              <intProp name="Assertion.test_type">16</intProp>
            </ResponseAssertion>
            <hashTree/>
          </hashTree>
        </hashTree>
        <TestAction guiclass="TestActionGui" testclass="TestAction" testname="Think time 20 to 50 s" enabled="true">
          <intProp name="ActionProcessor.action">1</intProp>
          <intProp name="ActionProcessor.target">0</intProp>
          <stringProp name="ActionProcessor.duration">${__Random(20000,50000)}</stringProp>
        </TestAction>
        <hashTree/>
        <TransactionController guiclass="TransactionControllerGui" testclass="TransactionController" testname="T03 Parcel search" enabled="true">
          <boolProp name="TransactionController.includeTimers">false</boolProp>
          <boolProp name="TransactionController.parent">true</boolProp>
        </TransactionController>
        <hashTree>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET /parcels" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/parcels</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree>
            <RegexExtractor guiclass="RegexExtractorGui" testclass="RegexExtractor" testname="Get csrf" enabled="true">
              <stringProp name="RegexExtractor.useHeaders">false</stringProp>
              <stringProp name="RegexExtractor.refname">csrf</stringProp>
              <stringProp name="RegexExtractor.regex">name="__token" value="([^"]+)"</stringProp>
              <stringProp name="RegexExtractor.template">$1$</stringProp>
              <stringProp name="RegexExtractor.default">NOT_FOUND</stringProp>
              <stringProp name="RegexExtractor.match_number">1</stringProp>
            </RegexExtractor>
            <hashTree/>
          </hashTree>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="POST /parcels/search" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments">
                <elementProp name="__token" elementType="HTTPArgument">
                  <boolProp name="HTTPArgument.always_encode">true</boolProp>
                  <stringProp name="Argument.value">${csrf}</stringProp>
                  <stringProp name="Argument.metadata">=</stringProp>
                  <boolProp name="HTTPArgument.use_equals">true</boolProp>
                  <stringProp name="Argument.name">__token</stringProp>
                </elementProp>
                <elementProp name="parcel" elementType="HTTPArgument">
                  <boolProp name="HTTPArgument.always_encode">true</boolProp>
                  <stringProp name="Argument.value">${parcel_id}</stringProp>
                  <stringProp name="Argument.metadata">=</stringProp>
                  <boolProp name="HTTPArgument.use_equals">true</boolProp>
                  <stringProp name="Argument.name">parcel</stringProp>
                </elementProp>
              </collectionProp>
            </elementProp>
            <stringProp name="HTTPSampler.path">/parcels/search</stringProp>
            <stringProp name="HTTPSampler.method">POST</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree>
            <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Page contains: Amount due" enabled="true">
              <collectionProp name="Asserion.test_strings">
                <stringProp name="49586">Amount due</stringProp>
              </collectionProp>
              <stringProp name="Assertion.custom_message"/>
              <stringProp name="Assertion.test_field">Assertion.response_data</stringProp>
              <boolProp name="Assertion.assume_success">false</boolProp>
              <intProp name="Assertion.test_type">16</intProp>
            </ResponseAssertion>
            <hashTree/>
          </hashTree>
        </hashTree>
        <TestAction guiclass="TestActionGui" testclass="TestAction" testname="Think time 20 to 50 s" enabled="true">
          <intProp name="ActionProcessor.action">1</intProp>
          <intProp name="ActionProcessor.target">0</intProp>
          <stringProp name="ActionProcessor.duration">${__Random(20000,50000)}</stringProp>
        </TestAction>
        <hashTree/>
        <TransactionController guiclass="TransactionControllerGui" testclass="TransactionController" testname="T04 View bill" enabled="true">
          <boolProp name="TransactionController.includeTimers">false</boolProp>
          <boolProp name="TransactionController.parent">true</boolProp>
        </TransactionController>
        <hashTree>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET /bills/{parcel}" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/bills/${parcel_id}/2026</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree>
            <RegexExtractor guiclass="RegexExtractorGui" testclass="RegexExtractor" testname="Get bill_id" enabled="true">
              <stringProp name="RegexExtractor.useHeaders">false</stringProp>
              <stringProp name="RegexExtractor.refname">bill_id</stringProp>
              <stringProp name="RegexExtractor.regex">data-bill="(\d+)"</stringProp>
              <stringProp name="RegexExtractor.template">$1$</stringProp>
              <stringProp name="RegexExtractor.default">NOT_FOUND</stringProp>
              <stringProp name="RegexExtractor.match_number">1</stringProp>
            </RegexExtractor>
            <hashTree/>
          </hashTree>
          <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET /bills/{parcel}/bill.pdf" enabled="true">
            <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
              <collectionProp name="Arguments.arguments"/>
            </elementProp>
            <stringProp name="HTTPSampler.path">/bills/${parcel_id}/2026/bill.pdf</stringProp>
            <stringProp name="HTTPSampler.method">GET</stringProp>
            <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
            <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
          </HTTPSamplerProxy>
          <hashTree>
            <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Page contains: %PDF-" enabled="true">
              <collectionProp name="Asserion.test_strings">
                <stringProp name="49586">%PDF-</stringProp>
              </collectionProp>
              <stringProp name="Assertion.custom_message"/>
              <stringProp name="Assertion.test_field">Assertion.response_data</stringProp>
              <boolProp name="Assertion.assume_success">false</boolProp>
              <intProp name="Assertion.test_type">16</intProp>
            </ResponseAssertion>
            <hashTree/>
          </hashTree>
        </hashTree>
        <TestAction guiclass="TestActionGui" testclass="TestAction" testname="Think time 20 to 50 s" enabled="true">
          <intProp name="ActionProcessor.action">1</intProp>
          <intProp name="ActionProcessor.target">0</intProp>
          <stringProp name="ActionProcessor.duration">${__Random(20000,50000)}</stringProp>
        </TestAction>
        <hashTree/>
        <ThroughputController guiclass="ThroughputControllerGui" testclass="ThroughputController" testname="35 percent go on to pay" enabled="true">
          <boolProp name="ThroughputController.perThread">false</boolProp>
          <intProp name="ThroughputController.style">1</intProp>
          <intProp name="ThroughputController.maxThroughput">1</intProp>
          <FloatProperty>
            <name>ThroughputController.percentThroughput</name>
            <value>35.0</value>
            <savedValue>0.0</savedValue>
          </FloatProperty>
        </ThroughputController>
        <hashTree>
          <TransactionController guiclass="TransactionControllerGui" testclass="TransactionController" testname="T05 Payment entry" enabled="true">
            <boolProp name="TransactionController.includeTimers">false</boolProp>
            <boolProp name="TransactionController.parent">true</boolProp>
          </TransactionController>
          <hashTree>
            <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET /pay" enabled="true">
              <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
                <collectionProp name="Arguments.arguments"/>
              </elementProp>
              <stringProp name="HTTPSampler.path">/pay/${parcel_id}/2026</stringProp>
              <stringProp name="HTTPSampler.method">GET</stringProp>
              <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
              <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
            </HTTPSamplerProxy>
            <hashTree>
              <RegexExtractor guiclass="RegexExtractorGui" testclass="RegexExtractor" testname="Get csrf" enabled="true">
                <stringProp name="RegexExtractor.useHeaders">false</stringProp>
                <stringProp name="RegexExtractor.refname">csrf</stringProp>
                <stringProp name="RegexExtractor.regex">name="__token" value="([^"]+)"</stringProp>
                <stringProp name="RegexExtractor.template">$1$</stringProp>
                <stringProp name="RegexExtractor.default">NOT_FOUND</stringProp>
                <stringProp name="RegexExtractor.match_number">1</stringProp>
              </RegexExtractor>
              <hashTree/>
            </hashTree>
            <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="POST /pay/method" enabled="true">
              <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
                <collectionProp name="Arguments.arguments">
                  <elementProp name="__token" elementType="HTTPArgument">
                    <boolProp name="HTTPArgument.always_encode">true</boolProp>
                    <stringProp name="Argument.value">${csrf}</stringProp>
                    <stringProp name="Argument.metadata">=</stringProp>
                    <boolProp name="HTTPArgument.use_equals">true</boolProp>
                    <stringProp name="Argument.name">__token</stringProp>
                  </elementProp>
                  <elementProp name="method" elementType="HTTPArgument">
                    <boolProp name="HTTPArgument.always_encode">true</boolProp>
                    <stringProp name="Argument.value">${pay_method}</stringProp>
                    <stringProp name="Argument.metadata">=</stringProp>
                    <boolProp name="HTTPArgument.use_equals">true</boolProp>
                    <stringProp name="Argument.name">method</stringProp>
                  </elementProp>
                  <elementProp name="plan" elementType="HTTPArgument">
                    <boolProp name="HTTPArgument.always_encode">true</boolProp>
                    <stringProp name="Argument.value">discount</stringProp>
                    <stringProp name="Argument.metadata">=</stringProp>
                    <boolProp name="HTTPArgument.use_equals">true</boolProp>
                    <stringProp name="Argument.name">plan</stringProp>
                  </elementProp>
                </collectionProp>
              </elementProp>
              <stringProp name="HTTPSampler.path">/pay/method</stringProp>
              <stringProp name="HTTPSampler.method">POST</stringProp>
              <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
              <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
            </HTTPSamplerProxy>
            <hashTree>
              <RegexExtractor guiclass="RegexExtractorGui" testclass="RegexExtractor" testname="Get csrf" enabled="true">
                <stringProp name="RegexExtractor.useHeaders">false</stringProp>
                <stringProp name="RegexExtractor.refname">csrf</stringProp>
                <stringProp name="RegexExtractor.regex">name="__token" value="([^"]+)"</stringProp>
                <stringProp name="RegexExtractor.template">$1$</stringProp>
                <stringProp name="RegexExtractor.default">NOT_FOUND</stringProp>
                <stringProp name="RegexExtractor.match_number">1</stringProp>
              </RegexExtractor>
              <hashTree/>
              <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Page contains: Review payment" enabled="true">
                <collectionProp name="Asserion.test_strings">
                  <stringProp name="49586">Review payment</stringProp>
                </collectionProp>
                <stringProp name="Assertion.custom_message"/>
                <stringProp name="Assertion.test_field">Assertion.response_data</stringProp>
                <boolProp name="Assertion.assume_success">false</boolProp>
                <intProp name="Assertion.test_type">16</intProp>
              </ResponseAssertion>
              <hashTree/>
            </hashTree>
          </hashTree>
          <TestAction guiclass="TestActionGui" testclass="TestAction" testname="Think time 20 to 50 s" enabled="true">
            <intProp name="ActionProcessor.action">1</intProp>
            <intProp name="ActionProcessor.target">0</intProp>
            <stringProp name="ActionProcessor.duration">${__Random(20000,50000)}</stringProp>
          </TestAction>
          <hashTree/>
          <TransactionController guiclass="TransactionControllerGui" testclass="TransactionController" testname="T06 Submit payment" enabled="true">
            <boolProp name="TransactionController.includeTimers">false</boolProp>
            <boolProp name="TransactionController.parent">true</boolProp>
          </TransactionController>
          <hashTree>
            <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="POST /pay/submit" enabled="true">
              <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
                <collectionProp name="Arguments.arguments">
                  <elementProp name="__token" elementType="HTTPArgument">
                    <boolProp name="HTTPArgument.always_encode">true</boolProp>
                    <stringProp name="Argument.value">${csrf}</stringProp>
                    <stringProp name="Argument.metadata">=</stringProp>
                    <boolProp name="HTTPArgument.use_equals">true</boolProp>
                    <stringProp name="Argument.name">__token</stringProp>
                  </elementProp>
                  <elementProp name="confirm" elementType="HTTPArgument">
                    <boolProp name="HTTPArgument.always_encode">true</boolProp>
                    <stringProp name="Argument.value">1</stringProp>
                    <stringProp name="Argument.metadata">=</stringProp>
                    <boolProp name="HTTPArgument.use_equals">true</boolProp>
                    <stringProp name="Argument.name">confirm</stringProp>
                  </elementProp>
                </collectionProp>
              </elementProp>
              <stringProp name="HTTPSampler.path">/pay/submit</stringProp>
              <stringProp name="HTTPSampler.method">POST</stringProp>
              <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
              <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
            </HTTPSamplerProxy>
            <hashTree>
              <RegexExtractor guiclass="RegexExtractorGui" testclass="RegexExtractor" testname="Get receipt_id" enabled="true">
                <stringProp name="RegexExtractor.useHeaders">false</stringProp>
                <stringProp name="RegexExtractor.refname">receipt_id</stringProp>
                <stringProp name="RegexExtractor.regex">data-receipt="(\d+)"</stringProp>
                <stringProp name="RegexExtractor.template">$1$</stringProp>
                <stringProp name="RegexExtractor.default">NOT_FOUND</stringProp>
                <stringProp name="RegexExtractor.match_number">1</stringProp>
              </RegexExtractor>
              <hashTree/>
            </hashTree>
            <HTTPSamplerProxy guiclass="HttpTestSampleGui" testclass="HTTPSamplerProxy" testname="GET /pay/status" enabled="true">
              <elementProp name="HTTPsampler.Arguments" elementType="Arguments" guiclass="HTTPArgumentsPanel" testclass="Arguments" testname="User Defined Variables" enabled="true">
                <collectionProp name="Arguments.arguments"/>
              </elementProp>
              <stringProp name="HTTPSampler.path">/pay/status/${receipt_id}</stringProp>
              <stringProp name="HTTPSampler.method">GET</stringProp>
              <boolProp name="HTTPSampler.follow_redirects">true</boolProp>
              <boolProp name="HTTPSampler.use_keepalive">true</boolProp>
            </HTTPSamplerProxy>
            <hashTree>
              <ResponseAssertion guiclass="AssertionGui" testclass="ResponseAssertion" testname="Page contains: Payment accepted" enabled="true">
                <collectionProp name="Asserion.test_strings">
                  <stringProp name="49586">Payment accepted</stringProp>
                </collectionProp>
                <stringProp name="Assertion.custom_message"/>
                <stringProp name="Assertion.test_field">Assertion.response_data</stringProp>
                <boolProp name="Assertion.assume_success">false</boolProp>

… (the rest is in the original file)
```

## MP84\_run\_log.txt

[Open the file](inputs/MP84_run_log.txt) · text, 4 KB

```
MILLPOINT 8.4 ANNUAL PERFORMANCE TEST - RUN LOG
Client:      Three Runs Joint Tax Bureau (Agreement TR-2022-07, Schedule C)
Project:     MP84-PERF      PM: Tyrone Rodriguez      Runs by: Jose Woods
Build:       8.4.0.2217     Environment: MP-PERF (see MP84_environment.xlsx)
All times below are local (EDT). JMeter writes timeStamp in epoch milliseconds,
start of the transaction. Counter file is in EDT, one row per server per
minute; each row covers the minute that begins at the time shown.

WHAT CHANGED SINCE 8.2 THAT TOUCHES THIS TEST
  MP-3302  Tax bill PDF redesigned: two pages (was one), three installment
           coupons, a QR payment code on each coupon. Made on DOC1 each time a
           taxpayer opens the bill; nothing is kept for the next request.
  MP-3318  Document service on DOC1 upgraded 2.7.4 to 3.1.0 to support MP-3302.
  MP-3276  Counter screen: new keyboard shortcuts. No server change.

--------------------------------------------------------------------------------
Fri 2026-06-12
14:20  Environment checked against production list. Differences recorded.
15:05  Smoke test, 5 + 1 sessions, 10 min. All 11 transactions pass.

Mon 2026-06-15
10:00  Peak run started.
10:06  Stopped. Payment simulator still had the 2025 certificate, every T06
       failing. No measured period reached. Results file deleted.
13:40  New certificate on simulator. 5 + 1 sessions, T06 passes.

Tue 2026-06-16   PEAK RUN (100 percent)
       jmeter -n -t MP84_peak_step.jmx -Jramp=600 -Jduration=4260
              -l MP84_peak_20260616.jtl
10:00:00  Start. 300 taxpayer + 20 counter sessions, 10 min ramp.
10:10:00  All 320 running. Measured hour begins.
10:47:18  Payment simulator container restarted by the host's patch agent.
          Back at 10:47:30. 4 submits in flight got no answer, timed out at 30 s.
11:10:00  Measured hour ends.
11:11:00  Sessions stopped. No JMeter errors. LG1 processor under 30 percent.
11:40  Payments table checked against simulator log: no duplicates, no payment
       approved and not posted. Patch agent disabled on simulator host.

Wed 2026-06-17   STEP RUN (100, 150, 200 percent)
       jmeter -n -t MP84_peak_step.jmx -Jramp=300 -Jduration=3660
              -Jtp2=150 -Jct2=10 -Jtp3=150 -Jct3=10
              -l MP84_step_20260617.jtl
10:00:00  Start. 300 + 20, 5 min ramp.
10:05:00  All 320 running. Hold 15 min.
10:20:00  Adding 150 + 10.
10:25:00  All 480 running (450 + 30). Hold 15 min.
10:40:00  Adding 150 + 10.
10:45:00  All 640 running (600 + 40). Hold 15 min. For information only.
11:00:00  Hold ends.
11:01:00  Sessions stopped. LG1 processor under 45 percent.
11:20  DOC1 service log: "queue full, request refused" from 10:22 on, through to
       the end. No crash, no restart. Queue empty within a minute of stopping.

Thu 2026-06-18   CHECKS ON FAILED TRANSACTIONS
  T02 code 500   APP1 log, session table lock when two sign-ins land together.
                 Known, MP-3127, open since 8.2. Second try works.
  T03 code 200   Page came back complete. The test looks for the words "Amount
                 due". These parcels are tax exempt, page says "No tax due".
                 A fault in the test's check, not in MillPoint. To be changed in
                 the .jmx before next use (MP-3391). Results file left as is.
  T01 code 502   Dropped connection at WEB2, one in the peak run, four in the
                 step run. Nothing in the logs.
  DOC1           Looked at processor use by process for the peak hour: the render
                 workers account for nearly all of it. Disk and memory quiet.
  No fix for DOC1 has been decided or scheduled. (TR)
```

## MP84\_server\_counters.csv

[Open the file](inputs/MP84_server_counters.csv) · CSV table, 33 KB

| run | minute\_edt | host | cpu\_pct | mem\_used\_pct | disk\_busy\_pct | render\_queue\_max | db\_active\_conns |
|---|---|---|---|---|---|---|---|
| peak | 2026-06-16 09:55 | WEB1 | 3.1 | 51.5 | 0.5 |   |   |
| peak | 2026-06-16 09:55 | WEB2 | 3.6 | 52.6 | 1.0 |   |   |
| peak | 2026-06-16 09:55 | APP1 | 4.6 | 61.3 | 1.3 |   |   |
| peak | 2026-06-16 09:55 | DOC1 | 2.6 | 48.2 | 1.2 | 0 |   |
| peak | 2026-06-16 09:55 | DB1 | 6.8 | 71.4 | 3.5 |   | 6 |
| peak | 2026-06-16 09:56 | WEB1 | 2.4 | 51.8 | 0.7 |   |   |
| peak | 2026-06-16 09:56 | WEB2 | 3.3 | 52.8 | 1.1 |   |   |
| peak | 2026-06-16 09:56 | APP1 | 4.8 | 61.4 | 0.7 |   |   |
| peak | 2026-06-16 09:56 | DOC1 | 2.5 | 49.0 | 2.2 | 0 |   |
| peak | 2026-06-16 09:56 | DB1 | 5.5 | 71.4 | 4.2 |   | 5 |
| peak | 2026-06-16 09:57 | WEB1 | 3.5 | 51.7 | 0.5 |   |   |
| peak | 2026-06-16 09:57 | WEB2 | 2.4 | 52.6 | 0.9 |   |   |
| peak | 2026-06-16 09:57 | APP1 | 5.5 | 61.8 | 1.0 |   |   |
| peak | 2026-06-16 09:57 | DOC1 | 2.4 | 48.3 | 1.7 | 0 |   |
| peak | 2026-06-16 09:57 | DB1 | 5.8 | 71.1 | 3.1 |   | 4 |
| peak | 2026-06-16 09:58 | WEB1 | 3.5 | 51.0 | 0.4 |   |   |
| peak | 2026-06-16 09:58 | WEB2 | 2.2 | 52.1 | 0.5 |   |   |
| peak | 2026-06-16 09:58 | APP1 | 4.5 | 61.6 | 0.7 |   |   |
| peak | 2026-06-16 09:58 | DOC1 | 2.2 | 49.0 | 1.3 | 0 |   |
| peak | 2026-06-16 09:58 | DB1 | 5.9 | 71.2 | 4.3 |   | 8 |
| peak | 2026-06-16 09:59 | WEB1 | 3.7 | 52.5 | 1.4 |   |   |
| peak | 2026-06-16 09:59 | WEB2 | 2.7 | 52.7 | 0.7 |   |   |
| peak | 2026-06-16 09:59 | APP1 | 4.9 | 61.4 | 0.7 |   |   |
| peak | 2026-06-16 09:59 | DOC1 | 2.5 | 49.3 | 2.7 | 0 |   |
| peak | 2026-06-16 09:59 | DB1 | 6.5 | 70.9 | 3.1 |   | 4 |
| peak | 2026-06-16 10:00 | WEB1 | 3.3 | 54.5 | 0.6 |   |   |
| peak | 2026-06-16 10:00 | WEB2 | 5.0 | 55.1 | 0.6 |   |   |
| peak | 2026-06-16 10:00 | APP1 | 9.2 | 64.1 | 1.6 |   |   |
| peak | 2026-06-16 10:00 | DOC1 | 3.7 | 52.0 | 2.0 | 0 |   |
| peak | 2026-06-16 10:00 | DB1 | 9.1 | 74.5 | 4.5 |   | 7 |
| peak | 2026-06-16 10:01 | WEB1 | 10.2 | 54.8 | 0.9 |   |   |
| peak | 2026-06-16 10:01 | WEB2 | 8.9 | 54.5 | 2.3 |   |   |
| peak | 2026-06-16 10:01 | APP1 | 12.2 | 63.9 | 1.8 |   |   |
| peak | 2026-06-16 10:01 | DOC1 | 8.7 | 52.4 | 2.6 | 0 |   |
| peak | 2026-06-16 10:01 | DB1 | 12.0 | 73.9 | 5.5 |   | 11 |
| peak | 2026-06-16 10:02 | WEB1 | 10.5 | 55.3 | 1.1 |   |   |
| peak | 2026-06-16 10:02 | WEB2 | 10.4 | 55.5 | 1.3 |   |   |
| peak | 2026-06-16 10:02 | APP1 | 17.9 | 64.3 | 2.1 |   |   |
| peak | 2026-06-16 10:02 | DOC1 | 25.7 | 53.3 | 4.6 | 0 |   |
| peak | 2026-06-16 10:02 | DB1 | 15.5 | 74.5 | 8.1 |   | 13 |
| peak | 2026-06-16 10:03 | WEB1 | 12.0 | 54.8 | 1.5 |   |   |
| peak | 2026-06-16 10:03 | WEB2 | 11.3 | 55.5 | 2.7 |   |   |
| peak | 2026-06-16 10:03 | APP1 | 21.8 | 64.2 | 2.5 |   |   |
| peak | 2026-06-16 10:03 | DOC1 | 27.7 | 53.4 | 5.5 | 0 |   |
| peak | 2026-06-16 10:03 | DB1 | 19.6 | 73.0 | 9.3 |   | 16 |
| peak | 2026-06-16 10:04 | WEB1 | 15.3 | 54.9 | 2.2 |   |   |
| peak | 2026-06-16 10:04 | WEB2 | 15.5 | 56.0 | 2.0 |   |   |
| peak | 2026-06-16 10:04 | APP1 | 25.5 | 64.6 | 2.3 |   |   |
| peak | 2026-06-16 10:04 | DOC1 | 33.0 | 54.4 | 4.8 | 0 |   |
| peak | 2026-06-16 10:04 | DB1 | 24.7 | 75.0 | 9.9 |   | 19 |
| peak | 2026-06-16 10:05 | WEB1 | 18.0 | 55.2 | 2.7 |   |   |
| peak | 2026-06-16 10:05 | WEB2 | 16.8 | 56.0 | 1.6 |   |   |
| peak | 2026-06-16 10:05 | APP1 | 28.3 | 64.7 | 3.3 |   |   |
| peak | 2026-06-16 10:05 | DOC1 | 46.6 | 54.2 | 5.1 | 2 |   |
| peak | 2026-06-16 10:05 | DB1 | 27.1 | 74.8 | 12.0 |   | 22 |
| peak | 2026-06-16 10:06 | WEB1 | 20.0 | 55.6 | 1.9 |   |   |
| peak | 2026-06-16 10:06 | WEB2 | 19.8 | 55.7 | 2.1 |   |   |
| peak | 2026-06-16 10:06 | APP1 | 33.5 | 65.3 | 2.7 |   |   |
| peak | 2026-06-16 10:06 | DOC1 | 50.7 | 54.0 | 6.6 | 2 |   |

… (696 more rows in the original file)

## Schedule\_C\_Annual\_Performance\_Test.pdf

[Open the file](inputs/Schedule_C_Annual_Performance_Test.pdf) · PDF, 54 KB

```
--- page 1 of 2 ---
SOFTWARE SERVICES AGREEMENT NO. TR-2022-07
Three Runs Joint Tax Bureau and Fallowfield Municipal Software, Inc.
SCHEDULE C: ANNUAL PERFORMANCE TEST
As amended by Amendment 2, effective March 1, 2025
Before real estate tax bills are mailed each year, the Contractor shall test the release of MillPoint that will 
be in service on the mailing date and report the results to the Bureau under this Schedule.
C-1  Load
The test shall run 300 taxpayer sessions and 20 counter sessions at the same time, without falling below 
either number, for 60 consecutive minutes (the “measured hour”).
C-2  Response time
In the measured hour the 95th percentile response time of each transaction shall not exceed the limit 
below.
Code
Transaction
Limit, 95th percentile 
(seconds)
T01
Open home page
2.00
T02
Sign in
3.00
T03
Parcel search
3.00
T04
View bill
4.00
T05
Payment entry
3.00
T06
Submit payment
6.00
T07
Online receipt
4.00
T08
Sign out
2.00
K01
Counter lookup
2.00
K02
Post counter payment
3.00
K03
Print counter receipt
4.00
C-3  Failed transactions
In the measured hour, failed transactions shall not exceed 0.50 percent of all transactions. Failed payment 
transactions (T06 and K02 taken together) shall not exceed 0.25 percent of all payment transactions.
C-4  Payments completed
At least 1,500 online payments (T06) shall be completed successfully in the measured hour.
C-5  Load at 150 percent
With 450 taxpayer sessions and 30 counter sessions running for 15 minutes, the 95th percentile response 
time of each transaction shall not exceed one and one-half times its limit in C-2, and failed transactions 
shall not exceed 1.00 percent of all transactions. Load above 150 percent may be tested and reported for 
information; no limit applies to it.

--- page 2 of 2 ---
C-6  Servers
Averaged over the measured hour, no server shall exceed 70 percent processor use or 85 percent memory 
use.
C-7  How results are measured
(a) A measured period begins when every session called for is running. Start-up and shut-down time is 
left out.
(b) A transaction belongs to a measured period if it started in that period.
(c) Response time is the full time of the transaction as recorded by the test tool. Simulated user “think 
time” is not included.
(d) Percentiles are by nearest rank and are taken from successful transactions only.
(e) A transaction is failed if the test tool recorded it as failed. No failed transaction is left out of the count 
because of its cause.
(f) Response times are stated in seconds to two decimals and failure rates in percent to two decimals.
C-8  The report
The Contractor shall deliver a report and a results workbook. The report shall contain:
(a) on its first page, the overall result, and for each of C-1 to C-6 the requirement, the measured value, 
and “Met” or “Not met”;
(b) the build tested, the dates of testing, the test environment, and every way in which it differed from 
production;
(c) for the measured hour, for each transaction: number run, number failed, mean, median, 95th 
percentile and longest response time, and the C-2 limit;
(d) the failed transactions, by transaction and response code, with what is known of the cause;
(e) charts of response time and of processor use over the measured hour;
(f) the results of the 150 percent test, and of any higher load tested;
(g) a comparison of the measured hour with the preceding annual test;
(h) for each requirement not met, the cause as far as the evidence shows it, and what must be retested.
The results workbook shall hold the figures behind every table and chart in the report.
C-9  Overall result and retest
The overall result is “Meets Schedule C” only if C-1 to C-6 are all met. Otherwise it is “Does not meet 
Schedule C”. There is no conditional result. After a failed test, and once the software or a server has been 
changed to correct it, C-1 to C-6 shall all be tested again on the changed system.
```
