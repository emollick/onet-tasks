# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DairyLedger\_Settlement\_Export\_3.1.docx

[Open the file](inputs/DairyLedger_Settlement_Export_3.1.docx) · Word document, 37 KB

Interface reference, schema settlement-export/3.1. Split Rock Dairy Systems, Sioux Falls, SD. Issued August 17, 2026.

The export is written when a settlement run is closed. There is one JSON file per plant, run type and period. The file is UTF-8 without a byte order mark. Producers are in name order.

#### File level

| **Field**                         | **Type** | **Description**                                 |
|-----------------------------------|----------|-------------------------------------------------|
| export.schema                     | string   | Always settlement-export/3.1                    |
| export.plantCode                  | string   | Three-digit plant code                          |
| export.exportId                   | string   | Unique to each export of a run                  |
| export.generatedAt                | string   | ISO 8601 with offset                            |
| settlement.runType                | string   | FINAL or ADVANCE                                |
| settlement.periodStart, periodEnd | string   | YYYY-MM-DD                                      |
| producers                         | array    | One object per producer with milk in the period |
| controlTotals.producerCount       | integer  | Objects in producers                            |
| controlTotals.deductionCount      | integer  | Objects in all deductions arrays                |
| controlTotals.pounds              | integer  | Sum of milk.pounds                              |
| controlTotals.netPay              | number   | Sum of netPay                                   |

#### Producer object

| **Field**                                     | **Type** | **Description**                                                       |
|-----------------------------------------------|----------|-----------------------------------------------------------------------|
| producerId                                    | string   | CRD- and the producer number, no leading zeros                        |
| name                                          | string   | Full legal or farm name, up to 60 characters                          |
| routeCode                                     | integer  | Hauling route                                                         |
| payMethod                                     | string   | ACH or CHECK                                                          |
| milk.pounds                                   | integer  | Pounds of milk in the period                                          |
| milk.butterfatPct, proteinPct, otherSolidsPct | number   | Weighted average test in percent, four decimals. Null on advance runs |
| milk.sccPerMl                                 | integer  | Average somatic cells per mL, full count. Null on advance runs        |
| earnings.butterfat, protein, otherSolids      | number   | Component value in dollars. Null on advance runs                      |
| earnings.producerPriceDiff                    | number   | PPD in dollars, may be negative. Null on advance runs                 |
| earnings.sccAdjustment                        | number   | SCC adjustment in dollars, may be negative. Null on advance runs      |
| earnings.qualityPremium                       | number   | Dollars. Null on advance runs                                         |
| earnings.advanceMilk                          | number   | Pounds at the advance rate. Null on final runs                        |
| earnings.gross                                | number   | Sum of the earnings above                                             |
| hauling                                       | number   | Hauling charge, shown as a negative amount                            |
| deductions                                    | array    | See below. May be empty                                               |
| deductionTotal                                | number   | Sum of deductions, not including hauling. Positive reduces net pay    |
| netPay                                        | number   | gross + hauling - deductionTotal                                      |

#### Deduction object

| **Field** | **Type** | **Description**                                              |
|-----------|----------|--------------------------------------------------------------|
| code      | string   | CAPRET, PROMO, ASSIGN, STORE, INSUR, MKTFEE, ADVANCE or MISC |
| payee     | string   | Payee name                                                   |
| amount    | number   | Dollars. Positive reduces net pay                            |

Store tickets are combined into one STORE deduction per producer. Assignments are listed separately for each payee.

Dollar amounts are exact to the cent. Trailing zeros are not written, so 185.50 appears as 185.5.

## PATRONPAY\_20261031\_F.DAT

[Open the file](inputs/PATRONPAY_20261031_F.DAT) · DAT file, 276 KB

```
H017PATRONPY2026100120261031F20261116143107                                                                                                                                                             
P000233GILBERTSON FARMS LLC     R06D00030875704290316058503840002301068000294108800008080440000129678 0000009238-000000000000000000000006170640 00001790790002766028 0003225533                         
A00023300110COOP CAPITAL RETAIN      0000030876                                                                                                                                                         
A00023300212NATL DAIRY PROMOTION     0000046314                                                                                                                                                         
A00023300320COTEAU STATE BANK        0000250000                                                                                                                                                         
A00023300430CRD FARM STORE TKT 44897 0000013051                                                                                                                                                         
A00023300545MARKETING SERVICE FEE    0000015438                                                                                                                                                         
A00023300650OCT ADVANCE PAID         0002410349                                                                                                                                                         
P000310DARRIN KASUSKE           R07C00000000000000000000000000000000000000000000000000000000000000000 0000000000 000000000000000000000000000000 00000000000000000000 0000000000                         
P000312KROGSTAD DAIRY, LLP      R05D00163389003840323057101640010902410001591419600041730530000686234 0000267435 000032677800000000000032270106 00009476560012959713 0018362737                         
A00031200110COOP CAPITAL RETAIN      0000163389                                                                                                                                                         
A00031200212NATL DAIRY PROMOTION     0000245084                                                                                                                                                         
A00031200345MARKETING SERVICE FEE    0000081695                                                                                                                                                         
A00031200450OCT ADVANCE PAID         0012469545                                                                                                                                                         
P000456LINDQUIST FARMS LLC      R18D00007287104310307057803880000546031000067367000001881840000030606 0000002437-000000000000000000000001436054 00000422650000615205 0000778584                         
A00045600110COOP CAPITAL RETAIN      0000007287                                                                                                                                                         
A00045600212NATL DAIRY PROMOTION     0000010931                                                                                                                                                         
A00045600340GROUP HEALTH PLAN        0000034200                                                                                                                                                         
A00045600445MARKETING SERVICE FEE    0000003644                                                                                                                                                         
A00045600550OCT ADVANCE PAID         0000559143                                                                                                                                                         
P000458DUANE DAHL               R18D00006433703730332058202290000417529000064399500001673940000027022 0000006851 000000643400000000000001269225 00000373150000626447 0000605463                         
A00045800110COOP CAPITAL RETAIN      0000006434                                                                                                                                                         
A00045800212NATL DAIRY PROMOTION     0000009651                                                                                                                                                         
A00045800330CRD FARM STORE TKT 46408 0000026947                                                                                                                                                         
A00045800430CRD FARM STORE TKT 45664 0000054001                                                                                                                                                         
A00045800531CRD FARM STORE TKT 43105 0000016999                                                                                                                                                         
A00045800640GROUP HEALTH PLAN        0000018500                                                                                                                                                         
A00045800745MARKETING SERVICE FEE    0000003217                                                                                                                                                         
A00045800850OCT ADVANCE PAID         0000490698                                                                                                                                                         
P000466MUELLER & SONS           R13D00012995204330340057203880000978702000133185400003323740000054580 0000004346-000000000000000000000002693164 00000753720001080355 0001537437                         
A00046600110COOP CAPITAL RETAIN      0000012995                                                                                                                                                         
A00046600212NATL DAIRY PROMOTION     0000019493                                                                                                                                                         
A00046600330CRD FARM STORE TKT 41962 0000009105                                                                                                                                                         
A00046600445MARKETING SERVICE FEE    0000006498                                                                                                                                                         
A00046600550OCT ADVANCE PAID         0001032264                                                                                                                                                         
P000574DUANE MOEN               R11C00025649404390324058204630001956882000250475900006672970000107727 0000025506-000000000000000000000005211159 00001487670002121429 0002940963                         
A00057400110COOP CAPITAL RETAIN      0000025649                                                                                                                                                         
A00057400212NATL DAIRY PROMOTION     0000038474                                                                                                                                                         
A00057400330CRD FARM STORE TKT 46358 0000048156                                                                                                                                                         
A00057400431CRD FARM STORE TKT 46124 0000055646                                                                                                                                                         
A00057400545MARKETING SERVICE FEE    0000012825                                                                                                                                                         
A00057400650OCT ADVANCE PAID         0001940679                                                                                                                                                         
P000587GORDON NOELDNER          R16C00007739604320322058501790000581251000075121700002024920000032506 0000011647 000001547900000000000001594592 00000448900000702012 0000847690                         
A00058700110COOP CAPITAL RETAIN      0000007740                                                                                                                                                         
A00058700212NATL DAIRY PROMOTION     0000011609                                                                                                                                                         
A00058700330CRD FARM STORE TKT 47640 0000047653                                                                                                                                                         
A00058700440GROUP HEALTH PLAN        0000041800                                                                                                                                                         
A00058700545MARKETING SERVICE FEE    0000003870                                                                                                                                                         
A00058700650OCT ADVANCE PAID         0000589340                                                                                                                                                         
P000604JOEL SIME                R23D00006942704170315058103900000503423000065845600001802260000029159 0000002444-000000000000000000000001368820 00000402680000585088 0000743464                         
A00060400110COOP CAPITAL RETAIN      0000006943                                                                                                                                                         
A00060400212NATL DAIRY PROMOTION     0000010414                                                                                                                                                         
A00060400330CRD FARM STORE TKT 41384 0000024784                                                                                                                                                         
A00060400445MARKETING SERVICE FEE    0000003471                                                                                                                                                         
A00060400550OCT ADVANCE PAID         0000539476                                                                                                                                                         
P000625DUANE BAARTMAN           R13D00376575104090322057502480026783216003655384200096750200001581615 0000338014 000037657500000000000075308282 00021841360031108555 0042015591                         
A00062500110COOP CAPITAL RETAIN      0000376575                                                                                                                                                         
A00062500212NATL DAIRY PROMOTION     0000564863                                                                                                                                                         
A00062500345MARKETING SERVICE FEE    0000188288                                                                                                                                                         
A00062500450OCT ADVANCE PAID         0029978829                                                                                                                                                         
P000686ZEMLICKA DAIRY, INC.     R12D00165036504180328058403550011983208001630238200043113410000693153 0000007262-000000000000000000000033282822 00009572120013725874 0018599736                         
A00068600110COOP CAPITAL RETAIN      0000165037                                                                                                                                                         
A00068600212NATL DAIRY PROMOTION     0000247555                                                                                                                                                         
A00068600331CRD FARM STORE TKT 44769 0000031733                                                                                                                                                         
A00068600445MARKETING SERVICE FEE    0000082518                                                                                                                                                         
A00068600550OCT ADVANCE PAID         0013199031                                                                                                                                                         
P000764RANDY GERDES             R17C00016137903940321057004420001104632000156220500004113320000067779 0000013065-000000000000000000000003132883 00000936000001362042 0001677241                         
A00076400110COOP CAPITAL RETAIN      0000016138                                                                                                                                                         
A00076400212NATL DAIRY PROMOTION     0000024207                                                                                                                                                         
A00076400331CRD FARM STORE TKT 46413 0000039012                                                                                                                                                         
A00076400440GROUP HEALTH PLAN        0000018500                                                                                                                                                         
A00076400545MARKETING SERVICE FEE    0000008069                                                                                                                                                         
A00076400650OCT ADVANCE PAID         0001256116                                                                                                                                                         
P000769KEVIN DEJONG             R18D00026846404360310057803610002034936000250379500006935420000112755 0000002599-000000000000000000000005342429 00001557090002294078 0002892642                         
A00076900110COOP CAPITAL RETAIN      0000026846                                                                                                                                                         
A00076900212NATL DAIRY PROMOTION     0000040270                                                                                                                                                         
A00076900320FARM CREDIT - WATERTOWN  0000100000                                                                                                                                                         
A00076900431CRD FARM STORE TKT 45896 0000030620                                                                                                                                                         
A00076900540GROUP HEALTH PLAN        0000041800                                                                                                                                                         
A00076900645MARKETING SERVICE FEE    0000013423                                                                                                                                                         
A00076900750OCT ADVANCE PAID         0002041119                                                                                                                                                         
P000773HANTEN DAIRY LLP         R21D00039808703710306057802250002566748000366943800010291790000167197 0000043790 000003980900000000000007516161 00002308900003401139 0003884132                         
A00077300110COOP CAPITAL RETAIN      0000039809                                                                                                                                                         
A00077300212NATL DAIRY PROMOTION     0000059713                                                                                                                                                         
A00077300321USDA FSA - CODINGTON CO  0000142200                                                                                                                                                         
A00077300440GROUP HEALTH PLAN        0000034200                                                                                                                                                         
A00077300545MARKETING SERVICE FEE    0000019904                                                                                                                                                         
A00077300650OCT ADVANCE PAID         0003105313                                                                                                                                                         
P000898DAHL FARMS LLC           R23C00036397304170329057102490002635762000360807000009294310000152869 0000032350 000003639700000000000007394879 00002111040002852289 0004331486                         
A00089800110COOP CAPITAL RETAIN      0000036397                                                                                                                                                         
A00089800212NATL DAIRY PROMOTION     0000054596                                                                                                                                                         
A00089800345MARKETING SERVICE FEE    0000018199                                                                                                                                                         
A00089800450OCT ADVANCE PAID         0002763315                                                                                                                                                         
A00089800590PRIOR PERIOD CORRECTION  0000020218-                                                                                                                                                        
P000937VANLAECKEN BROS. DAIRY   R17D00178705304150321057201910012882813001729455500045710160000750562 0000250044 000035741100000000000036106401 00010364910014327013 0020742897                         
A00093700110COOP CAPITAL RETAIN      0000178705                                                                                                                                                         
A00093700212NATL DAIRY PROMOTION     0000268058                                                                                                                                                         
A00093700330CRD FARM STORE TKT 42271 0000051775                                                                                                                                                         
A00093700430CRD FARM STORE TKT 43803 0000062110                                                                                                                                                         
A00093700540GROUP HEALTH PLAN        0000018500                                                                                                                                                         
A00093700645MARKETING SERVICE FEE    0000089353                                                                                                                                                         
A00093700750OCT ADVANCE PAID         0013658512                                                                                                                                                         
P000943NOELDNER HOLSTEINS       R04D00014902803980323058103170001030019000144925900003871890000062592 0000004328 000000000000000000000002933387 00000864360001231261 0001615690                         
A00094300110COOP CAPITAL RETAIN      0000014903                                                                                                                                                         
A00094300212NATL DAIRY PROMOTION     0000022354                                                                                                                                                         
A00094300345MARKETING SERVICE FEE    0000007451                                                                                                                                                         
A00094300450OCT ADVANCE PAID         0001186553                                                                                                                                                         
P001005NIELSON & SONS           R13D00083042104310311056600970006226549000778011700021003420000348777 0000184885 000029064700000000000016931317 00004816440006786353 0009663320                         
A00100500110COOP CAPITAL RETAIN      0000083042                                                                                                                                                         
A00100500212NATL DAIRY PROMOTION     0000124563                                                                                                                                                         
A00100500320COTEAU STATE BANK        0000100000                                                                                                                                                         
A00100500430CRD FARM STORE TKT 45956 0000026018                                                                                                                                                         
A00100500530CRD FARM STORE TKT 42181 0000025486                                                                                                                                                         
A00100500631CRD FARM STORE TKT 45581 0000022944                                                                                                                                                         
A00100500740GROUP HEALTH PLAN        0000034200                                                                                                                                                         
A00100500845MARKETING SERVICE FEE    0000041521                                                                                                                                                         
A00100500950OCT ADVANCE PAID         0006328579                                                                                                                                                         
P001235OSTHUS DAIRY             R13C00034122103840326056803000002278451000334644700008663460000143313 0000015014 000000000000000000000006649571 00001979080002980152 0003471511                         
A00123500110COOP CAPITAL RETAIN      0000034122                                                                                                                                                         
A00123500212NATL DAIRY PROMOTION     0000051183                                                                                                                                                         
A00123500320FIRST LAKE AREA BANK     0000250000                                                                                                                                                         
A00123500431CRD FARM STORE TKT 42807 0000004872                                                                                                                                                         
A00123500531CRD FARM STORE TKT 42632 0000003568                                                                                                                                                         
A00123500645MARKETING SERVICE FEE    0000017061                                                                                                                                                         
A00123500750OCT ADVANCE PAID         0002619346                                                                                                                                                         
P001259DUANE ZEMLICKA DAIRY     R05C00148948904120303056904390010669326001358914500037887700000625585 0000116657-000000000000000000000028556169 00008639040012045845 0015646420                         
A00125900110COOP CAPITAL RETAIN      0000148949                                                                                                                                                         
A00125900212NATL DAIRY PROMOTION     0000223423                                                                                                                                                         
A00125900340GROUP HEALTH PLAN        0000061100                                                                                                                                                         
A00125900445MARKETING SERVICE FEE    0000074474                                                                                                                                                         
A00125900550OCT ADVANCE PAID         0011537899                                                                                                                                                         
P001294SCOTT HAGEN              R02C00010122003680320058202130000647971000097454800002632520000042512 0000012203 000001012200000000000001950608 00000587080000795152 0001096748                         
A00129400110COOP CAPITAL RETAIN      0000010122                                                                                                                                                         
A00129400212NATL DAIRY PROMOTION     0000015183                                                                                                                                                         
A00129400345MARKETING SERVICE FEE    0000005061                                                                                                                                                         
A00129400450OCT ADVANCE PAID         0000764786                                                                                                                                                         
P001550LARRY & MYRON STEE       R11D00042916503740331057104550002793035000427707000010949480000180249 0000039655-000000000000000000000008305647 00002489160003401361 0004655370                         
A00155000110COOP CAPITAL RETAIN      0000042917                                                                                                                                                         
A00155000212NATL DAIRY PROMOTION     0000064375                                                                                                                                                         
A00155000345MARKETING SERVICE FEE    0000021458                                                                                                                                                         
A00155000450OCT ADVANCE PAID         0003272611                                                                                                                                                         
P001594PUNISHED WOMAN LAKE DAIRYR24D00009476103910328057701360000644321000093613600002442510000039800 0000017845 000003316600000000000001915519 00000549610000848092 0001012466                         
A00159400110COOP CAPITAL RETAIN      0000009476                                                                                                                                                         
A00159400212NATL DAIRY PROMOTION     0000014214                                                                                                                                                         
A00159400330CRD FARM STORE TKT 47744 0000036589                                                                                                                                                         
A00159400431CRD FARM STORE TKT 47057 0000042168                                                                                                                                                         
A00159400545MARKETING SERVICE FEE    0000004738                                                                                                                                                         
A00159400650OCT ADVANCE PAID         0000740907                                                                                                                                                         
P001607JEFF HALVORSON           R11D00008792104070307057803610000622434000081388100002273950000036927 0000000851-000000000000000000000001699786 00000509940000719525 0000929267                         
A00160700110COOP CAPITAL RETAIN      0000008792                                                                                                                                                         
A00160700212NATL DAIRY PROMOTION     0000013188                                                                                                                                                         
A00160700345MARKETING SERVICE FEE    0000004396                                                                                                                                                         
A00160700450OCT ADVANCE PAID         0000693149                                                                                                                                                         
P001687GILBERTSON DAIRY LLP     R03D00007225304310325057804090000541442000070699000001866200000030346 0000003751-000000000000000000000001461647 00000419070000643969 0000775771                         
A00168700110COOP CAPITAL RETAIN      0000007225                                                                                                                                                         
A00168700212NATL DAIRY PROMOTION     0000010838                                                                                                                                                         
A00168700330CRD FARM STORE TKT 45882 0000054823                                                                                                                                                         
A00168700445MARKETING SERVICE FEE    0000003613                                                                                                                                                         
A00168700550OCT ADVANCE PAID         0000567470                                                                                                                                                         
P001734PAULSON FARMS LLC        R14D00021133104250315057602330001562752000200808500005443890000088759 0000021759 000002113300000000000004246877 00001225720001672190 0002452115                         
A00173400110COOP CAPITAL RETAIN      0000021133                                                                                                                                                         
A00173400212NATL DAIRY PROMOTION     0000031700                                                                                                                                                         
A00173400345MARKETING SERVICE FEE    0000010567                                                                                                                                                         
A00173400450OCT ADVANCE PAID         0001608790                                                                                                                                                         
P001778GORDON & JEFF KAMPMANN   R21D00120072604300328057803810008970770001185539600031054670000504305 0000032756-000000000000000000000024403182 00006964210009882303 0013824458                         
A00177800110COOP CAPITAL RETAIN      0000120073                                                                                                                                                         
A00177800212NATL DAIRY PROMOTION     0000180109                                                                                                                                                         
A00177800345MARKETING SERVICE FEE    0000060036                                                                                                                                                         
A00177800450OCT ADVANCE PAID         0009522085                                                                                                                                                         
P001817WEGENER DAIRY            R02C00010651404140321056502170000767191000103034300002691540000044736 0000012466 000001065100000000000002134541 00000617780000916605 0001156158                         
A00181700110COOP CAPITAL RETAIN      0000010651                                                                                                                                                         
A00181700212NATL DAIRY PROMOTION     0000015977                                                                                                                                                         
A00181700340GROUP HEALTH PLAN        0000034200                                                                                                                                                         
A00181700445MARKETING SERVICE FEE    0000005326                                                                                                                                                         
A00181700550OCT ADVANCE PAID         0000850451                                                                                                                                                         
P001870KASUSKE HOLSTEINS        R17D00006049504160310058202680000437208000056470000001572900000025408 0000004365 000000000000000000000001188971 00000350870000657213 0000496671                         
A00187000110COOP CAPITAL RETAIN      0000006050                                                                                                                                                         
A00187000212NATL DAIRY PROMOTION     0000009074                                                                                                                                                         
A00187000330CRD FARM STORE TKT 42282 0000060145                                                                                                                                                         
A00187000431CRD FARM STORE TKT 42130 0000003137                                                                                                                                                         
A00187000531CRD FARM STORE TKT 48415 0000040767                                                                                                                                                         
A00187000640GROUP HEALTH PLAN        0000061100                                                                                                                                                         
A00187000745MARKETING SERVICE FEE    0000003025                                                                                                                                                         
A00187000850OCT ADVANCE PAID         0000473915                                                                                                                                                         
P001874ST OLAF TOWNSHIP DAIRY ASR18D00313199403910336058401310021308751003168905500081724960001315437 0000603598 000109619800000000000064185535 00018165570024615130 0037753848                         
A00187400110COOP CAPITAL RETAIN      0000313199                                                                                                                                                         
A00187400212NATL DAIRY PROMOTION     0000469799                                                                                                                                                         
A00187400331CRD FARM STORE TKT 41711 0000019109                                                                                                                                                         
A00187400445MARKETING SERVICE FEE    0000156600                                                                                                                                                         
A00187400550OCT ADVANCE PAID         0023656423                                                                                                                                                         
P001886HALVORSON DAIRY, LLP     R04D00018257203990315058201220001266772000173299500004754010000076680 0000036631 000006390000000000000003652379 00001058920001622258 0001924229                         
A00188600110COOP CAPITAL RETAIN      0000018257                                                                                                                                                         
A00188600212NATL DAIRY PROMOTION     0000027386                                                                                                                                                         
A00188600330CRD FARM STORE TKT 42971 0000025585                                                                                                                                                         
A00188600430CRD FARM STORE TKT 46137 0000044122                                                                                                                                                         
A00188600530CRD FARM STORE TKT 47205 0000030464                                                                                                                                                         
A00188600640GROUP HEALTH PLAN        0000018500                                                                                                                                                         
A00188600745MARKETING SERVICE FEE    0000009129                                                                                                                                                         

… (the rest is in the original file)
```

## PATRONPAY\_20261115\_A.DAT

[Open the file](inputs/PATRONPAY_20261115_A.DAT) · DAT file, 95 KB

```
H017PATRONPY2026110120261115A20261123101552                                                                                                                                                             
P000233GILBERTSON FARMS LLC     R06D00015086200000000000000000000000000000000000000000000000000000000 0000000000 000000000000024439640002443964 00000875000000022629 0002333835                         
A00023300112NATL DAIRY PROMOTION     0000022629                                                                                                                                                         
P000310DARRIN KASUSKE           R07C00000000000000000000000000000000000000000000000000000000000000000 0000000000 000000000000000000000000000000 00000000000000000000 0000000000                         
P000312KROGSTAD DAIRY, LLP      R05D00078690500000000000000000000000000000000000000000000000000000000 0000000000 000000000000127478610012747861 00004564050000137437 0012154019                         
A00031200112NATL DAIRY PROMOTION     0000118036                                                                                                                                                         
A00031200230CRD FARM STORE TKT 50587 0000019401                                                                                                                                                         
P000456LINDQUIST FARMS LLC      R18D00003486500000000000000000000000000000000000000000000000000000000 0000000000 000000000000005648130000564813 00000202220000005230 0000539361                         
A00045600112NATL DAIRY PROMOTION     0000005230                                                                                                                                                         
P000458DUANE DAHL               R18D00003032200000000000000000000000000000000000000000000000000000000 0000000000 000000000000004912160000491216 00000175870000004548 0000469081                         
A00045800112NATL DAIRY PROMOTION     0000004548                                                                                                                                                         
P000466MUELLER & SONS           R13D00006548300000000000000000000000000000000000000000000000000000000 0000000000 000000000000010608250001060825 00000379800000018312 0001004533                         
A00046600112NATL DAIRY PROMOTION     0000009822                                                                                                                                                         
A00046600230CRD FARM STORE TKT 50371 0000008490                                                                                                                                                         
P000574DUANE MOEN               R11C00011909700000000000000000000000000000000000000000000000000000000 0000000000 000000000000019293710001929371 00000690760000017865 0001842430                         
A00057400112NATL DAIRY PROMOTION     0000017865                                                                                                                                                         
P000587GORDON NOELDNER          R16C00003817800000000000000000000000000000000000000000000000000000000 0000000000 000000000000006184840000618484 00000221430000005727 0000590614                         
A00058700112NATL DAIRY PROMOTION     0000005727                                                                                                                                                         
P000604JOEL SIME                R23D00003428200000000000000000000000000000000000000000000000000000000 0000000000 000000000000005553680000555368 00000198840000005142 0000530342                         
A00060400112NATL DAIRY PROMOTION     0000005142                                                                                                                                                         
P000625DUANE BAARTMAN           R13D00187747300000000000000000000000000000000000000000000000000000000 0000000000 000000000000304150630030415063 00010889340000281621 0029044508                         
A00062500112NATL DAIRY PROMOTION     0000281621                                                                                                                                                         
P000686ZEMLICKA DAIRY, INC.     R12D00085464300000000000000000000000000000000000000000000000000000000 0000000000 000000000000138452170013845217 00004956930000150764 0013198760                         
A00068600112NATL DAIRY PROMOTION     0000128196                                                                                                                                                         
A00068600230CRD FARM STORE TKT 51026 0000022568                                                                                                                                                         
P000764RANDY GERDES             R17C00007996400000000000000000000000000000000000000000000000000000000 0000000000 000000000000012954170001295417 00000463790000011995 0001237043                         
A00076400112NATL DAIRY PROMOTION     0000011995                                                                                                                                                         
P000769KEVIN DEJONG             R18D00013029700000000000000000000000000000000000000000000000000000000 0000000000 000000000000021108110002110811 00000755720000053969 0001981270                         
A00076900112NATL DAIRY PROMOTION     0000019545                                                                                                                                                         
A00076900230CRD FARM STORE TKT 49378 0000034424                                                                                                                                                         
P000773HANTEN DAIRY LLP         R21D00019920900000000000000000000000000000000000000000000000000000000 0000000000 000000000000032271860003227186 00001155410000029881 0003081764                         
A00077300112NATL DAIRY PROMOTION     0000029881                                                                                                                                                         
P000898DAHL FARMS LLC           R23C00017283100000000000000000000000000000000000000000000000000000000 0000000000 000000000000027998620002799862 00001002420000025925 0002673695                         
A00089800112NATL DAIRY PROMOTION     0000025925                                                                                                                                                         
P000937VANLAECKEN BROS. DAIRY   R17D00084850100000000000000000000000000000000000000000000000000000000 0000000000 000000000000137457160013745716 00004921310000127275 0013126310                         
A00093700112NATL DAIRY PROMOTION     0000127275                                                                                                                                                         
P000943NOELDNER HOLSTEINS       R04D00007480600000000000000000000000000000000000000000000000000000000 0000000000 000000000000012118570001211857 00000433870000011221 0001157249                         
A00094300112NATL DAIRY PROMOTION     0000011221                                                                                                                                                         
P001005NIELSON & SONS           R13D00039935500000000000000000000000000000000000000000000000000000000 0000000000 000000000000064695510006469551 00002316260000059903 0006178022                         
A00100500112NATL DAIRY PROMOTION     0000059903                                                                                                                                                         
P001235OSTHUS DAIRY             R13C00016985100000000000000000000000000000000000000000000000000000000 0000000000 000000000000027515860002751586 00000985140000066091 0002586981                         
A00123500112NATL DAIRY PROMOTION     0000025478                                                                                                                                                         
A00123500230CRD FARM STORE TKT 51749 0000040613                                                                                                                                                         
P001259DUANE ZEMLICKA DAIRY     R05C00071621300000000000000000000000000000000000000000000000000000000 0000000000 000000000000116026510011602651 00004154040000130622 0011056625                         
A00125900112NATL DAIRY PROMOTION     0000107432                                                                                                                                                         
A00125900230CRD FARM STORE TKT 51026 0000023190                                                                                                                                                         
P001294SCOTT HAGEN              R02C00004687300000000000000000000000000000000000000000000000000000000 0000000000 000000000000007593430000759343 00000271860000011554 0000720603                         
A00129400112NATL DAIRY PROMOTION     0000007031                                                                                                                                                         
A00129400230CRD FARM STORE TKT 49545 0000004523                                                                                                                                                         
P001550LARRY & MYRON STEE       R11D00020043800000000000000000000000000000000000000000000000000000000 0000000000 000000000000032470960003247096 00001162540000030066 0003100776                         
A00155000112NATL DAIRY PROMOTION     0000030066                                                                                                                                                         
P001594PUNISHED WOMAN LAKE DAIRYR24D00004770800000000000000000000000000000000000000000000000000000000 0000000000 000000000000007728700000772870 00000276710000007156 0000738043                         
A00159400112NATL DAIRY PROMOTION     0000007156                                                                                                                                                         
P001607JEFF HALVORSON           R11D00004373600000000000000000000000000000000000000000000000000000000 0000000000 000000000000007085230000708523 00000253670000006560 0000676596                         
A00160700112NATL DAIRY PROMOTION     0000006560                                                                                                                                                         
P001687GILBERTSON DAIRY LLP     R03D00003559200000000000000000000000000000000000000000000000000000000 0000000000 000000000000005765900000576590 00000206430000022635 0000533312                         
A00168700112NATL DAIRY PROMOTION     0000005339                                                                                                                                                         
A00168700230CRD FARM STORE TKT 50624 0000017296                                                                                                                                                         
P001734PAULSON FARMS LLC        R14D00009928200000000000000000000000000000000000000000000000000000000 0000000000 000000000000016083680001608368 00000575840000014892 0001535892                         
A00173400112NATL DAIRY PROMOTION     0000014892                                                                                                                                                         
P001778GORDON & JEFF KAMPMANN   R21D00059136400000000000000000000000000000000000000000000000000000000 0000000000 000000000000095800970009580097 00003429910000088705 0009148401                         
A00177800112NATL DAIRY PROMOTION     0000088705                                                                                                                                                         
P001817WEGENER DAIRY            R02C00005354100000000000000000000000000000000000000000000000000000000 0000000000 000000000000008673640000867364 00000310540000008031 0000828279                         
A00181700112NATL DAIRY PROMOTION     0000008031                                                                                                                                                         
P001870KASUSKE HOLSTEINS        R17D00003032400000000000000000000000000000000000000000000000000000000 0000000000 000000000000004912490000491249 00000175880000004549 0000469112                         
A00187000112NATL DAIRY PROMOTION     0000004549                                                                                                                                                         
P001874ST OLAF TOWNSHIP DAIRY ASR18D00152510800000000000000000000000000000000000000000000000000000000 0000000000 000000000000247067500024706750 00008845630000228766 0023593421                         
A00187400112NATL DAIRY PROMOTION     0000228766                                                                                                                                                         
P001886HALVORSON DAIRY, LLP     R04D00008993200000000000000000000000000000000000000000000000000000000 0000000000 000000000000014568980001456898 00000521610000013490 0001391247                         
A00188600112NATL DAIRY PROMOTION     0000013490                                                                                                                                                         
P001893KAMPMANN & SONS          R10D00006037000000000000000000000000000000000000000000000000000000000 0000000000 000000000000009779940000977994 00000350150000009056 0000933923                         
A00189300112NATL DAIRY PROMOTION     0000009056                                                                                                                                                         
P001910KENT KLEINSASSER DAIRY   R24D00017420500000000000000000000000000000000000000000000000000000000 0000000000 000000000000028221210002822121 00001010390000026131 0002694951                         
A00191000112NATL DAIRY PROMOTION     0000026131                                                                                                                                                         
P001937UECKER DAIRY, INC.       R10D00006482800000000000000000000000000000000000000000000000000000000 0000000000 000000000000010502140001050214 00000376000000009724 0001002890                         
A00193700112NATL DAIRY PROMOTION     0000009724                                                                                                                                                         
P002014BRENT OLERUD             R13D00021470700000000000000000000000000000000000000000000000000000000 0000000000 000000000000034782530003478253 00001245300000032206 0003321517                         
A00201400112NATL DAIRY PROMOTION     0000032206                                                                                                                                                         
P002122WAEGE DAIRY              R08D00092903500000000000000000000000000000000000000000000000000000000 0000000000 000000000000150503670015050367 00005388400000139355 0014372172                         
A00212200112NATL DAIRY PROMOTION     0000139355                                                                                                                                                         
P002123OLERUD HOLSTEINS         R21D00158639300000000000000000000000000000000000000000000000000000000 0000000000 000000000000256995670025699567 00009201080000237959 0024541500                         
A00212300112NATL DAIRY PROMOTION     0000237959                                                                                                                                                         
P002143OSTHUS HOLSTEINS         R09C00019639700000000000000000000000000000000000000000000000000000000 0000000000 000000000000031816310003181631 00001139100000029460 0003038261                         
A00214300112NATL DAIRY PROMOTION     0000029460                                                                                                                                                         
P002145HOEKSTRA DAIRY LLP       R12D00003932300000000000000000000000000000000000000000000000000000000 0000000000 000000000000006370330000637033 00000228070000033663 0000580563                         
A00214500112NATL DAIRY PROMOTION     0000005898                                                                                                                                                         
A00214500230CRD FARM STORE TKT 50008 0000027765                                                                                                                                                         
P002231OFARRELL DAIRY           R20D00003664200000000000000000000000000000000000000000000000000000000 0000000000 000000000000005936000000593600 00000212520000005496 0000566852                         
A00223100112NATL DAIRY PROMOTION     0000005496                                                                                                                                                         
P002322AARON WEGENER            R15D00011926100000000000000000000000000000000000000000000000000000000 0000000000 000000000000019320280001932028 00000691710000017889 0001844968                         
A00232200112NATL DAIRY PROMOTION     0000017889                                                                                                                                                         
P002328SIME DAIRY INC           R02D00014819700000000000000000000000000000000000000000000000000000000 0000000000 000000000000024007910002400791 00000859540000022230 0002292607                         
A00232800112NATL DAIRY PROMOTION     0000022230                                                                                                                                                         
P002362HAAK DAIRY, LLP          R03D00027064300000000000000000000000000000000000000000000000000000000 0000000000 000000000000043844170004384417 00001569730000040596 0004186848                         
A00236200112NATL DAIRY PROMOTION     0000040596                                                                                                                                                         
P002400KRANZ HOLSTEINS          R05D00164385500000000000000000000000000000000000000000000000000000000 0000000000 000000000000266304510026630451 00009534360000246578 0025430437                         
A00240000112NATL DAIRY PROMOTION     0000246578                                                                                                                                                         
P002447SCHAEFER & SONS          R10D00004856800000000000000000000000000000000000000000000000000000000 0000000000 000000000000007868020000786802 00000281690000007285 0000751348                         
A00244700112NATL DAIRY PROMOTION     0000007285                                                                                                                                                         
P002481MOEN BROS. DAIRY         R01C00010972000000000000000000000000000000000000000000000000000000000 0000000000 000000000000017774640001777464 00000636380000016458 0001697368                         
A00248100112NATL DAIRY PROMOTION     0000016458                                                                                                                                                         
P002491WAEGE HOLSTEINS          R11D00021913100000000000000000000000000000000000000000000000000000000 0000000000 000000000000035499220003549922 00001270960000040042 0003382784                         
A00249100112NATL DAIRY PROMOTION     0000032870                                                                                                                                                         
A00249100230CRD FARM STORE TKT 50797 0000007172                                                                                                                                                         
P002498DAHL DAIRY INC           R02D00013000300000000000000000000000000000000000000000000000000000000 0000000000 000000000000021060490002106049 00000754020000019500 0002011147                         
A00249800112NATL DAIRY PROMOTION     0000019500                                                                                                                                                         
P002506WES MAAG                 R19D00015094700000000000000000000000000000000000000000000000000000000 0000000000 000000000000024453410002445341 00000875490000022642 0002335150                         
A00250600112NATL DAIRY PROMOTION     0000022642                                                                                                                                                         
P002521SIME DAIRY, LLP          R17D00003182500000000000000000000000000000000000000000000000000000000 0000000000 000000000000005155650000515565 00000184590000004774 0000492332                         
A00252100112NATL DAIRY PROMOTION     0000004774                                                                                                                                                         
P002522RANDY & JOEL STEE        R12D00063644500000000000000000000000000000000000000000000000000000000 0000000000 000000000000103104090010310409 00003691380000095467 0009845804                         
A00252200112NATL DAIRY PROMOTION     0000095467                                                                                                                                                         
P002664MYRON & BRENT VANLAECKEN R14D00059285100000000000000000000000000000000000000000000000000000000 0000000000 000000000000096041860009604186 00003438540000103342 0009156990                         
A00266400112NATL DAIRY PROMOTION     0000088928                                                                                                                                                         
A00266400230CRD FARM STORE TKT 50749 0000014414                                                                                                                                                         
P002690DAHL BROS DAIRY          R07D00071191600000000000000000000000000000000000000000000000000000000 0000000000 000000000000115330390011533039 00004129110000123811 0010996317                         
A00269000112NATL DAIRY PROMOTION     0000106787                                                                                                                                                         
A00269000230CRD FARM STORE TKT 50328 0000017024                                                                                                                                                         
P002700GLEN WIARDA              R23D00088694200000000000000000000000000000000000000000000000000000000 0000000000 000000000000143684600014368460 00005144260000133041 0013720993                         
A00270000112NATL DAIRY PROMOTION     0000133041                                                                                                                                                         
P002727LAMERS & SONS            R13D00022025300000000000000000000000000000000000000000000000000000000 0000000000 000000000000035680990003568099 00001277470000033038 0003407314                         
A00272700112NATL DAIRY PROMOTION     0000033038                                                                                                                                                         
P002765HOEKSTRA DAIRY           R24D00004913700000000000000000000000000000000000000000000000000000000 0000000000 000000000000007960190000796019 00000284990000007371 0000760149                         
A00276500112NATL DAIRY PROMOTION     0000007371                                                                                                                                                         
P002794CARL HAGEN DAIRY         R08C00269707000000000000000000000000000000000000000000000000000000000 0000000000 000000000000436925340043692534 00015643010000404561 0041723672                         
A00279400112NATL DAIRY PROMOTION     0000404561                                                                                                                                                         
P002922OSTHUS BROS DAIRY        R17C00006556600000000000000000000000000000000000000000000000000000000 0000000000 000000000000010621690001062169 00000380280000035142 0000988999                         
A00292200112NATL DAIRY PROMOTION     0000009835                                                                                                                                                         
A00292200230CRD FARM STORE TKT 50308 0000025307                                                                                                                                                         
P002958ROGGENBUCK FAMILY DAIRY LR24D00003874900000000000000000000000000000000000000000000000000000000 0000000000 000000000000006277340000627734 00000224740000005812 0000599448                         
A00295800112NATL DAIRY PROMOTION     0000005812                                                                                                                                                         
P003039LAMERS FARMS LLC         R10D00003976900000000000000000000000000000000000000000000000000000000 0000000000 000000000000006442580000644258 00000230660000005965 0000615227                         
A00303900112NATL DAIRY PROMOTION     0000005965                                                                                                                                                         
P003061NIELSON DAIRY            R14C00004931500000000000000000000000000000000000000000000000000000000 0000000000 000000000000007989030000798903 00000286030000007397 0000762903                         
A00306100112NATL DAIRY PROMOTION     0000007397                                                                                                                                                         
P003074RONKE DAIRY, INC.        R23D00077083800000000000000000000000000000000000000000000000000000000 0000000000 000000000000124875760012487576 00004470860000115626 0011924864                         
A00307400112NATL DAIRY PROMOTION     0000115626                                                                                                                                                         
P003100JOHNKE FAMILY DAIRY LLC  R04D00000000000000000000000000000000000000000000000000000000000000000 0000000000 000000000000000000000000000000 00000000000000000000 0000000000                         
P003185HOFER HOLSTEINS          R19D00078948500000000000000000000000000000000000000000000000000000000 0000000000 000000000000127896570012789657 00004579010000118423 0012213333                         
A00318500112NATL DAIRY PROMOTION     0000118423                                                                                                                                                         
P003213KLEINSASSER DAIRY, INC.  R11D00005533800000000000000000000000000000000000000000000000000000000 0000000000 000000000000008964760000896476 00000320960000047458 0000816922                         
A00321300112NATL DAIRY PROMOTION     0000008301                                                                                                                                                         
A00321300230CRD FARM STORE TKT 50784 0000039157                                                                                                                                                         
P003222GERDES DAIRY, INC.       R22D00028384200000000000000000000000000000000000000000000000000000000 0000000000 000000000000045982400004598240 00001646280000042576 0004391036                         
A00322200112NATL DAIRY PROMOTION     0000042576                                                                                                                                                         
P003230SCHLECHT FARMS LLC       R23D00002417100000000000000000000000000000000000000000000000000000000 0000000000 000000000000003915700000391570 00000140190000003626 0000373925                         
A00323000112NATL DAIRY PROMOTION     0000003626                                                                                                                                                         
P003304VOSTAD DAIRY             R04C00006037900000000000000000000000000000000000000000000000000000000 0000000000 000000000000009781400000978140 00000350200000009057 0000934063                         
A00330400112NATL DAIRY PROMOTION     0000009057                                                                                                                                                         
P003361HALVORSON DAIRY INC      R19D00005070700000000000000000000000000000000000000000000000000000000 0000000000 000000000000008214530000821453 00000294100000007606 0000784437                         
A00336100112NATL DAIRY PROMOTION     0000007606                                                                                                                                                         
P003398GARY WIARDA              R17D00022588200000000000000000000000000000000000000000000000000000000 0000000000 000000000000036592880003659288 00001310120000033882 0003494394                         
A00339800112NATL DAIRY PROMOTION     0000033882                                                                                                                                                         
P003399NORTH BRANCH DAIRY, L.L.CR19D00014682200000000000000000000000000000000000000000000000000000000 0000000000 000000000000023785160002378516 00000851570000047483 0002245876                         
A00339900112NATL DAIRY PROMOTION     0000022023                                                                                                                                                         
A00339900230CRD FARM STORE TKT 49073 0000025460                                                                                                                                                         
P003408SKOGLUND DAIRY, LLP      R24D00279008900000000000000000000000000000000000000000000000000000000 0000000000 000000000000451994420045199442 00016182520000418513 0043162677                         
A00340800112NATL DAIRY PROMOTION     0000418513                                                                                                                                                         
P003486GROSZ FARMS LLC          R01D00006332000000000000000000000000000000000000000000000000000000000 0000000000 000000000000010257840001025784 00000367260000009498 0000979560                         
A00348600112NATL DAIRY PROMOTION     0000009498                                                                                                                                                         
P003523OSTHUS DAIRY INC         R11D00013460400000000000000000000000000000000000000000000000000000000 0000000000 000000000000021805850002180585 00000780700000057364 0002045151                         
A00352300112NATL DAIRY PROMOTION     0000020191                                                                                                                                                         
A00352300230CRD FARM STORE TKT 49694 0000037173                                                                                                                                                         
P003529SCHMELING BROTHERS HOLSTER09D00004146400000000000000000000000000000000000000000000000000000000 0000000000 000000000000006717170000671717 00000240490000006220 0000641448                         
A00352900112NATL DAIRY PROMOTION     0000006220                                                                                                                                                         
P003548GREG & ROGER REDLIN      R24D00000000000000000000000000000000000000000000000000000000000000000 0000000000 000000000000000000000000000000 00000000000000000000 0000000000                         
P003585JARED & MERLE BAARTMAN   R01C00010800900000000000000000000000000000000000000000000000000000000 0000000000 000000000000017497460001749746 00000626450000016201 0001670900                         
A00358500112NATL DAIRY PROMOTION     0000016201                                                                                                                                                         
P003595HAAK DAIRY               R01D00021231100000000000000000000000000000000000000000000000000000000 0000000000 000000000000034394380003439438 00001231400000060212 0003256086                         
A00359500112NATL DAIRY PROMOTION     0000031847                                                                                                                                                         
A00359500230CRD FARM STORE TKT 51327 0000028365                                                                                                                                                         
P003661PE�A & SONS DAIRY        R09D00082316500000000000000000000000000000000000000000000000000000000 0000000000 000000000000133352730013335273 00004774360000123475 0012734362                         
A00366100112NATL DAIRY PROMOTION     0000123475                                                                                                                                                         
P003663LOES DAIRY, INC.         R23C00004789600000000000000000000000000000000000000000000000000000000 0000000000 000000000000007759150000775915 00000277800000007184 0000740951                         
A00366300112NATL DAIRY PROMOTION     0000007184                                                                                                                                                         
P003701HOFER FARMS LLC          R22D00009992900000000000000000000000000000000000000000000000000000000 0000000000 000000000000016188500001618850 00000579590000014989 0001545902                         
A00370100112NATL DAIRY PROMOTION     0000014989                                                                                                                                                         
P003724VANDERWAL & SONS         R08D00004007100000000000000000000000000000000000000000000000000000000 0000000000 000000000000006491500000649150 00000232410000006011 0000619898                         
A00372400112NATL DAIRY PROMOTION     0000006011                                                                                                                                                         
P003829ALAN BOERSMA             R02D00212371600000000000000000000000000000000000000000000000000000000 0000000000 000000000000344041990034404199 00012317550000318557 0032853887                         
A00382900112NATL DAIRY PROMOTION     0000318557                                                                                                                                                         
P003887BRIAN JENSEN             R05C00019641300000000000000000000000000000000000000000000000000000000 0000000000 000000000000031818910003181891 00001139200000029462 0003038509                         
A00388700112NATL DAIRY PROMOTION     0000029462                                                                                                                                                         
P004007STEE FARMS LLC           R03D00018943900000000000000000000000000000000000000000000000000000000 0000000000 000000000000030689120003068912 00001098750000028416 0002930621                         
A00400700112NATL DAIRY PROMOTION     0000028416                                                                                                                                                         
P004069WAYNE SIME               R14D00004426100000000000000000000000000000000000000000000000000000000 0000000000 000000000000007170280000717028 00000256710000006639 0000684718                         
A00406900112NATL DAIRY PROMOTION     0000006639                                                                                                                                                         
P004108CARL & MERLE KAMPMANN    R03C00054700100000000000000000000000000000000000000000000000000000000 0000000000 000000000000088614160008861416 00003172610000112348 0008431807                         
A00410800112NATL DAIRY PROMOTION     0000082050                                                                                                                                                         
A00410800230CRD FARM STORE TKT 49125 0000030298                                                                                                                                                         
P004123JEFF HAGEN DAIRY         R24D00014217400000000000000000000000000000000000000000000000000000000 0000000000 000000000000023032190002303219 00000824610000048856 0002171902                         
A00412300112NATL DAIRY PROMOTION     0000021326                                                                                                                                                         
A00412300230CRD FARM STORE TKT 49609 0000027530                                                                                                                                                         
P004217CHRISTENSEN DAIRY LLP    R18D00020500100000000000000000000000000000000000000000000000000000000 0000000000 000000000000033210160003321016 00001189010000030750 0003171365                         
A00421700112NATL DAIRY PROMOTION     0000030750                                                                                                                                                         
P004255GROSZ FAMILY DAIRY LLC   R05D00017806200000000000000000000000000000000000000000000000000000000 0000000000 000000000000028846040002884604 00001032760000026709 0002754619                         
A00425500112NATL DAIRY PROMOTION     0000026709                                                                                                                                                         
P004262HALVORSON HOLSTEINS      R05C00021723600000000000000000000000000000000000000000000000000000000 0000000000 000000000000035192230003519223 00001259970000053356 0003339870                         

… (the rest is in the original file)
```

## Parallel\_Compare\_Rules.xlsx

[Open the file](inputs/Parallel_Compare_Rules.xlsx) · Excel workbook, 12 KB

**Sheet: Rules**

| Parallel run compare - rules agreed 12/04/2026 (J. Campbell, L. Powell, R. Garza / D. Yazzie, Split Rock) |   |   |
|---|---|---|
| No. | Subject | Rule |
| 1 | Files | One run compares one PatronPay extract (old) with one DairyLedger settlement export (new). The two file paths are given on the command line, plus where to put the output. |
| 2 | Control check | Before comparing, check each file against its own control totals: PatronPay T record, DairyLedger controlTotals. Then check both files are for the same plant, run type and period. If anything fails, say what failed and stop. No comparison report for a file that does not balance. |
| 3 | Matching | Match on producer. New ID is CRD- plus the old patron number without leading zeros, except for the producers on the Crosswalk tab. |
| 4 | Zero activity | PatronPay writes a record for every open patron, even with no milk. DairyLedger leaves them out. A patron only in PatronPay with zero pounds, zero net and no deductions is not a difference. Count them in the summary. |
| 5 | Missing producers | Any other producer on one side only gets one line: MISSING IN NEW or MISSING IN OLD. Field shows PRODUCER and the value is the net pay on the side that has it. Do not list every field. A missing producer is never an accepted difference. |
| 6 | Fields | Compare the fields on the Field Map tab, for the run types shown there (F = final, A = advance). Difference is always new minus old, after conversion. |
| 7 | Tolerance | A difference up to and including the tolerance is a match. Text and code fields have no tolerance. |
| 8 | Names | Ignore upper/lower case, periods, commas, apostrophes and extra spaces. PatronPay cuts names at 25 characters, so when the old name fills all 25 it is enough that the new name starts with it. |
| 9 | Deductions | Add up each side by DairyLedger code (Deduction Codes tab) for each producer, then compare the totals code by code. A code on one side only compares against 0.00. Show the field as DED:ASSIGN, DED:STORE and so on. Payee is not compared. |
| 10 | Accepted differences | A difference over tolerance is ACCEPTED if an entry on the Accepted tab covers that producer (or ALL), field and run type, the size of the difference (up or down) is no more than Max difference, and the period end date is on or before Valid through. Blank max = any difference. One matching entry is … |
| 11 | Report | CSV that opens in Excel, one line per difference. Columns: Period End, Run Type, Producer ID, Old Patron No, Name, Field, Old Value, New Value, Difference, Tolerance, Status, Accepted ID. DIFFERENCE and MISSING lines first, then ACCEPTED lines. Within each, by producer, then in Field Map order with … |
| 12 | Summary | On screen and saved next to the report: the two file names, producers read on each side, matched, zero activity, missing each way, count of DIFFERENCE and ACCEPTED lines by field, and old and new totals for pounds, gross, hauling, deductions and net. Last line PASS or FAIL. |
| 13 | Exit code | 0 = no DIFFERENCE or MISSING lines. 1 = at least one. 2 = the comparison could not be run (rule 2, file not found, file or settings not readable). |

**Sheet: Field Map**

| Fields to compare |   |   |   |   |   |
|---|---|---|---|---|---|
| Field | PatronPay record and position | DairyLedger field | Conversion | Run types | Tolerance (+/-) |
| NAME | P 8-32 | name | Text, see rule 8 | A, F |   |
| ROUTE | P 33-35 | routeCode | Old R07 = new 7 | A, F |   |
| PAY\_METHOD | P 36 | payMethod | Old D = ACH, old C = CHECK | A, F |   |
| POUNDS | P 37-45 | milk.pounds |   | A, F | 0 |
| BF\_TEST | P 46-49 | milk.butterfatPct |   | F | 0.005 |
| PROT\_TEST | P 50-53 | milk.proteinPct |   | F | 0.005 |
| OSOL\_TEST | P 54-57 | milk.otherSolidsPct |   | F | 0.005 |
| SCC | P 58-61 | milk.sccPerMl | Old is in thousands. Divide new by 1,000 | F | 1 |
| BF\_VALUE | P 62-71 | earnings.butterfat |   | F | 0.02 |
| PROT\_VALUE | P 72-81 | earnings.protein |   | F | 0.02 |
| OSOL\_VALUE | P 82-91 | earnings.otherSolids |   | F | 0.1 |
| PPD\_VALUE | P 92-102 | earnings.producerPriceDiff |   | F | 0.02 |
| SCC\_ADJ | P 103-113 | earnings.sccAdjustment |   | F | 0.02 |
| QUAL\_PREM | P 114-123 | earnings.qualityPremium |   | F | 0.02 |
| ADV\_MILK | P 124-133 | earnings.advanceMilk |   | A | 0.02 |
| GROSS | P 134-144 | earnings.gross |   | A, F | 0.15 |
| HAULING | P 145-154 | hauling | New is negative. Flip the sign of new | A, F | 0.01 |
| DEDUCT\_TOTAL | P 155-165 | deductionTotal |   | A, F | 0.02 |
| NET | P 166-176 | netPay |   | A, F | 0.15 |

**Sheet: Deduction Codes**

| Old deduction code to DairyLedger code |   |   |   |
|---|---|---|---|
| Old code | Description | DairyLedger code | Tolerance (+/-) |
| 10 | Co-op capital retain | CAPRET | 0.01 |
| 12 | National dairy promotion | PROMO | 0.01 |
| 20 | Bank assignment | ASSIGN | 0 |
| 21 | FSA assignment | ASSIGN | 0 |
| 30 | Farm store | STORE | 0 |
| 31 | Farm store - vet and teat dip | STORE | 0 |
| 40 | Group health plan | INSUR | 0 |
| 45 | Marketing service fee | MKTFEE | 0.01 |
| 50 | Advance already paid | ADVANCE | 0 |
| 90 | Miscellaneous | MISC | 0 |

**Sheet: Crosswalk**

| Producers that got a new number at conversion |   |   |   |
|---|---|---|---|
| Old patron no. | DairyLedger ID | Reason | Entered |
| 006218 | CRD-10008 | Partnership split, new tax ID | 2026-09-14 |
| 002122 | CRD-10011 | Sold to son, new patron file | 2026-09-14 |
| 005446 | CRD-10023 | New tax ID | 2026-09-14 |
| 001294 | CRD-10028 | Duplicate W-9 cleaned up at conversion | 2026-09-15 |
| 000686 | CRD-10040 | LLC formed 2026, new tax ID | 2026-09-15 |
| 003213 | CRD-10044 | New tax ID | 2026-09-15 |
| 007579 | CRD-10052 | Duplicate W-9 cleaned up at conversion | 2026-09-16 |
| 003663 | CRD-10053 | Estate settled, new patron file | 2026-09-16 |

**Sheet: Accepted**

| Accepted differences as of 12/04/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ID | Producer | Field | Run types | Max difference | Valid through | Reason | Agreed by | Date agreed |
| AD-01 | ALL | OSOL\_VALUE | F | 0.3 | 2026-12-31 | New carries other solids pounds to a tenth, old rounds to whole pounds | J. Campbell | 2026-11-20 |
| AD-02 | ALL | GROSS | F | 0.3 | 2026-12-31 | Follows AD-01 | J. Campbell | 2026-11-20 |
| AD-03 | ALL | NET | F | 0.3 | 2026-12-31 | Follows AD-01 | J. Campbell | 2026-11-20 |
| AD-04 | CRD-2700 | NAME | A, F |   | 2026-12-31 | Farm changed its name, PatronPay not updated | L. Powell | 2026-09-22 |
| AD-05 | CRD-7570 | NAME | A, F |   | 2026-12-31 | Son took over, PatronPay not updated | L. Powell | 2026-09-22 |
| AD-06 | CRD-8799 | PAY\_METHOD | A, F |   | 2026-09-30 | Signed up for ACH 9/21, PatronPay to be updated for October | L. Powell | 2026-09-22 |
| AD-07 | CRD-4281 | ROUTE | A, F |   | 2026-12-31 | Moved to new route 31, no such route in PatronPay | L. Powell | 2026-11-20 |
| AD-08 | CRD-2506 | HAULING | A, F | 40 | 2026-12-31 | Second hauler stop charge, new only | J. Campbell | 2026-12-04 |
| AD-09 | CRD-2506 | NET | A, F | 40 | 2026-12-31 | Follows AD-08 | J. Campbell | 2026-12-04 |
| AD-10 | CRD-7656 | HAULING | A, F | 40 | 2026-12-31 | Second hauler stop charge, new only | J. Campbell | 2026-12-04 |
| AD-11 | CRD-7656 | NET | A, F | 40 | 2026-12-31 | Follows AD-10 | J. Campbell | 2026-12-04 |

## PatronPay\_Extract\_Layout\_r7.pdf

[Open the file](inputs/PatronPay_Extract_Layout_r7.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
PPX210 extract layout, rev 7
Page 1
PatronPay Settlement Extract: Record Layout
Coteau Ridge Dairy Cooperative, Plant 017. Program PPX210. Layout revision 7, 03/2014.
File name is PATRONPAY_yyyymmdd_r.DAT, where yyyymmdd is the period end and r is the run type. Windows-1252 text. Every record
is 200 characters followed by CR LF. Order is one H record, then each P record followed by its A records in patron number order, then one
T record.
Formats. X = text, left justified, blank filled. 9 = digits, zero filled, no sign. V = implied decimal point, not stored. S = signed amount: digits
first, and the last position holds the sign, "-" for negative or blank for positive. Example: S(8)V99 takes 11 positions, and 0000018550- is
-185.50.
H: Header
Pos
Len
Field
Format
Notes
1
1
Record type
X
H
2-4
3
Plant code
X
5-12
8
System ID
X
PATRONPY
13-20
8
Period start
9(8)
YYYYMMDD
21-28
8
Period end
9(8)
YYYYMMDD
29
1
Run type
X
F = final settlement, A = advance
30-37
8
Run date
9(8)
YYYYMMDD
38-43
6
Run time
9(6)
HHMMSS
44-200
157
Filler
X
P: Producer settlement
Pos
Len
Field
Format
Notes
1
1
Record type
X
P
2-7
6
Patron number
9(6)
8-32
25
Patron name
X
Cut at 25
33-35
3
Route
X
R and two digits
36
1
Pay method
X
D = direct deposit, C = check
37-45
9
Pounds of milk
9(9)
Whole pounds
46-49
4
Butterfat test
9(2)V99
Percent. Zero on advance runs
50-53
4
Protein test
9(2)V99
Percent. Zero on advance runs
54-57
4
Other solids test
9(2)V99
Percent. Zero on advance runs
58-61
4
Somatic cell count
9(4)
Thousands per mL. Zero on advance runs
62-71
10
Butterfat value
9(8)V99
72-81
10
Protein value
9(8)V99
82-91
10
Other solids value
9(8)V99
92-102
11
Producer price differential
S(8)V99
103-113
11
SCC adjustment
S(8)V99
114-123
10
Quality premium
9(8)V99
124-133
10
Advance milk value
9(8)V99
Pounds at advance rate. Zero on final runs
134-144
11
Gross milk value
S(8)V99
Sum of the seven values above
145-154
10
Hauling
9(8)V99
Charge to patron, stored without sign
155-165
11
Total deductions
S(8)V99
Sum of the A records. Does not include hauling
166-176
11
Net pay
S(8)V99
Gross less hauling less total deductions
177-200
24
Filler
X

--- page 2 of 2 ---
PPX210 extract layout, rev 7
Page 2
A: Assignment / deduction
Pos
Len
Field
Format
Notes
1
1
Record type
X
A
2-7
6
Patron number
9(6)
Same as the P record above it
8-10
3
Sequence
9(3)
Restarts at 001 for each patron
11-12
2
Deduction code
X
See PPT045 code table
13-37
25
Payee
X
38-48
11
Amount
S(8)V99
Positive reduces net pay
49-200
152
Filler
X
T: Trailer
Pos
Len
Field
Format
Notes
1
1
Record type
X
T
2-7
6
P record count
9(6)
8-13
6
A record count
9(6)
14-24
11
Total pounds
9(11)
25-37
13
Total net pay
S(10)V99
Sum of net pay on all P records
38-200
163
Filler
X
Revisions. Rev 5, 01/2000: dates to eight digits, component pricing values added. Rev 6, 08/2009: pay method added. Rev 7, 03/2014:
patron number on A records, record length 180 to 200.
```

## settlement\_export\_2026-10-31\_F.json

[Open the file](inputs/settlement_export_2026-10-31_F.json) · JSON data, 228 KB

```
{
 "export": {
  "schema": "settlement-export/3.1",
  "plantCode": "017",
  "exportId": "SE-017-2026-10-F-03",
  "generatedAt": "2026-11-16T15:02:44-06:00"
 },
 "settlement": {
  "runType": "FINAL",
  "periodStart": "2026-10-01",
  "periodEnd": "2026-10-31"
 },
 "producers": [
  {
   "producerId": "CRD-9134",
   "name": "Aadland Bros. Dairy",
   "routeCode": 7,
   "payMethod": "ACH",
   "milk": {
    "pounds": 2554227,
    "butterfatPct": 4.3454,
    "proteinPct": 3.2041,
    "otherSolidsPct": 5.6601,
    "sccPerMl": 369300
   },
   "earnings": {
    "butterfat": 192947.45,
    "protein": 246559.37,
    "otherSolids": 64638.05,
    "producerPriceDiff": 10727.75,
    "sccAdjustment": -427.07,
    "qualityPremium": 0.0,
    "advanceMilk": null,
    "gross": 514445.55
   },
   "hauling": -14814.52,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 195828.68
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 2554.23
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 1277.11
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 3831.34
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 903.92
    }
   ],
   "deductionTotal": 204395.28,
   "netPay": 295235.75
  },
  {
   "producerId": "CRD-9243",
   "name": "Aadland Dairy",
   "routeCode": 6,
   "payMethod": "ACH",
   "milk": {
    "pounds": 2709143,
    "butterfatPct": 3.8414,
    "proteinPct": 3.3582,
    "otherSolidsPct": 5.8049,
    "sccPerMl": 115900
   },
   "earnings": {
    "butterfat": 180913.55,
    "protein": 274090.63,
    "otherSolids": 70312.29,
    "producerPriceDiff": 11378.4,
    "sccAdjustment": 5578.67,
    "qualityPremium": 9482.0,
    "advanceMilk": null,
    "gross": 551755.54
   },
   "hauling": -15713.03,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 216849.47
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 2709.14
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 1354.57
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 4063.71
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 1310.93
    }
   ],
   "deductionTotal": 226287.82,
   "netPay": 309754.69
  },
  {
   "producerId": "CRD-7590",
   "name": "Aadland Farms LLC",
   "routeCode": 7,
   "payMethod": "ACH",
   "milk": {
    "pounds": 306758,
    "butterfatPct": 4.3171,
    "proteinPct": 3.3165,
    "otherSolidsPct": 5.7712,
    "sccPerMl": 454900
   },
   "earnings": {
    "butterfat": 23021.63,
    "protein": 30650.0,
    "otherSolids": 7915.28,
    "producerPriceDiff": 1288.38,
    "sccAdjustment": -283.44,
    "qualityPremium": 0.0,
    "advanceMilk": null,
    "gross": 62591.85
   },
   "hauling": -1779.2,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 23612.47
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 306.76
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 153.38
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 460.14
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 135.23
    }
   ],
   "deductionTotal": 24667.98,
   "netPay": 36144.67
  },
  {
   "producerId": "CRD-7274",
   "name": "Aaron Baartman",
   "routeCode": 12,
   "payMethod": "ACH",
   "milk": {
    "pounds": 80792,
    "butterfatPct": 3.8348,
    "proteinPct": 3.3128,
    "otherSolidsPct": 5.8136,
    "sccPerMl": 236700
   },
   "earnings": {
    "butterfat": 5385.91,
    "protein": 8063.49,
    "otherSolids": 2099.98,
    "producerPriceDiff": 339.33,
    "sccAdjustment": 80.34,
    "qualityPremium": 80.79,
    "advanceMilk": null,
    "gross": 16049.84
   },
   "hauling": -468.59,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 6109.83
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 80.79
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 40.4
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 121.2
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 571.08
    }
   ],
   "deductionTotal": 6923.3,
   "netPay": 8657.95
  },
  {
   "producerId": "CRD-2322",
   "name": "Aaron Wegener",
   "routeCode": 15,
   "payMethod": "ACH",
   "milk": {
    "pounds": 251625,
    "butterfatPct": 3.9295,
    "proteinPct": 3.3787,
    "otherSolidsPct": 5.7597,
    "sccPerMl": 250600
   },
   "earnings": {
    "butterfat": 17188.6,
    "protein": 25613.07,
    "otherSolids": 6479.73,
    "producerPriceDiff": 1056.83,
    "sccAdjustment": 219.22,
    "qualityPremium": 0.0,
    "advanceMilk": null,
    "gross": 50557.45
   },
   "hauling": -1459.43,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 19486.17
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 251.63
    },
    {
     "code": "INSUR",
     "payee": "Group Health Plan",
     "amount": 418.0
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 125.81
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 377.44
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 296.11
    }
   ],
   "deductionTotal": 20955.16,
   "netPay": 28142.86
  },
  {
   "producerId": "CRD-3829",
   "name": "Alan Boersma",
   "routeCode": 2,
   "payMethod": "ACH",
   "milk": {
    "pounds": 4411200,
    "butterfatPct": 4.0875,
    "proteinPct": 3.215,
    "otherSolidsPct": 5.8568,
    "sccPerMl": 170600
   },
   "earnings": {
    "butterfat": 313447.08,
    "protein": 427261.42,
    "otherSolids": 115510.61,
    "producerPriceDiff": 18527.04,
    "sccAdjustment": 6948.51,
    "qualityPremium": 8822.4,
    "advanceMilk": null,
    "gross": 890517.06
   },
   "hauling": -25584.97,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 339507.45
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 4411.2
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 2205.6
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 6616.8
    }
   ],
   "deductionTotal": 352741.05,
   "netPay": 512191.04
  },
  {
   "producerId": "CRD-8491",
   "name": "Big Stone Robotic Milking Co.",
   "routeCode": 19,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 78915,
    "butterfatPct": 4.2078,
    "proteinPct": 3.2769,
    "otherSolidsPct": 5.7588,
    "sccPerMl": 190900
   },
   "earnings": {
    "butterfat": 5772.53,
    "protein": 7790.84,
    "otherSolids": 2031.89,
    "producerPriceDiff": 331.44,
    "sccAdjustment": 110.42,
    "qualityPremium": 157.83,
    "advanceMilk": null,
    "gross": 16194.95
   },
   "hauling": -457.71,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 6078.73
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 78.92
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 39.46
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 118.37
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 120.08
    }
   ],
   "deductionTotal": 6435.56,
   "netPay": 9301.68
  },
  {
   "producerId": "CRD-5080",
   "name": "Boersma Holsteins",
   "routeCode": 21,
   "payMethod": "ACH",
   "milk": {
    "pounds": 73426,
    "butterfatPct": 4.308,
    "proteinPct": 3.3319,
    "otherSolidsPct": 5.7647,
    "sccPerMl": 307200
   },
   "earnings": {
    "butterfat": 5498.91,
    "protein": 7370.57,
    "otherSolids": 1892.48,
    "producerPriceDiff": 308.39,
    "sccAdjustment": 27.78,
    "qualityPremium": 0.0,
    "advanceMilk": null,
    "gross": 15098.13
   },
   "hauling": -425.87,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 5834.11
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 73.43
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 36.71
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 110.14
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 1072.33
    }
   ],
   "deductionTotal": 7126.72,
   "netPay": 7545.54
  },
  {
   "producerId": "CRD-6537",
   "name": "Brent Gilbertson Dairy",
   "routeCode": 13,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 1824478,
    "butterfatPct": 4.1521,
    "proteinPct": 3.2533,
    "otherSolidsPct": 5.8473,
    "sccPerMl": 408800
   },
   "earnings": {
    "butterfat": 131691.1,
    "protein": 178820.92,
    "otherSolids": 47697.84,
    "producerPriceDiff": 7662.81,
    "sccAdjustment": -947.27,
    "qualityPremium": 0.0,
    "advanceMilk": null,
    "gross": 364925.4
   },
   "hauling": -10581.97,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 140806.19
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 1824.48
    },
    {
     "code": "INSUR",
     "payee": "Group Health Plan",
     "amount": 185.0
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 912.24
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 2736.72
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 731.48
    }
   ],
   "deductionTotal": 147196.11,
   "netPay": 207147.32
  },
  {
   "producerId": "CRD-2014",
   "name": "Brent Olerud",
   "routeCode": 13,
   "payMethod": "ACH",
   "milk": {
    "pounds": 437233,
    "butterfatPct": 3.9595,
    "proteinPct": 3.3981,
    "otherSolidsPct": 5.6757,
    "sccPerMl": 455200
   },
   "earnings": {
    "butterfat": 30095.53,
    "protein": 44761.49,
    "otherSolids": 11095.23,
    "producerPriceDiff": 1836.38,
    "sccAdjustment": -404.0,
    "qualityPremium": 0.0,
    "advanceMilk": null,
    "gross": 87384.63
   },
   "hauling": -2535.95,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 34168.39
    },
    {
     "code": "ASSIGN",
     "payee": "Coteau State Bank",
     "amount": 1250.0
    },
    {
     "code": "CAPRET",
     "payee": "Coop Capital Retain",
     "amount": 437.23
    },
    {
     "code": "MKTFEE",
     "payee": "Marketing Service Fee",
     "amount": 218.62
    },
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 655.86
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 89.25
    }
   ],
   "deductionTotal": 36819.35,
   "netPay": 48029.33
  },
  {
   "producerId": "CRD-3887",
   "name": "Brian Jensen",
   "routeCode": 5,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 409313,
    "butterfatPct": 4.0062,
    "proteinPct": 3.3839,
    "otherSolidsPct": 5.8565,
    "sccPerMl": 181200
   },
   "earnings": {
    "butterfat": 28506.1,
    "protein": 41728.0,
    "otherSolids": 10717.61,
    "producerPriceDiff": 1719.11,
    "sccAdjustment": 608.73,
    "qualityPremium": 818.62,
    "advanceMilk": null,
    "gross": 84098.17
   },
   "hauling": -2374.02,
   "deductions": [
    {
     "code": "ADVANCE",
     "payee": "Oct Advance Paid",
     "amount": 32041.01
    },
    {
     "code": "ASSIGN",
     "payee": "First Lake Area Bank",
     "amount": 4250.0
    },
    {
     "code": "CAPRET",

… (the rest is in the original file)
```

## settlement\_export\_2026-11-15\_A.json

[Open the file](inputs/settlement_export_2026-11-15_A.json) · JSON data, 147 KB

```
{
 "export": {
  "schema": "settlement-export/3.1",
  "plantCode": "017",
  "exportId": "SE-017-2026-11-A-01",
  "generatedAt": "2026-11-23T10:40:18-06:00"
 },
 "settlement": {
  "runType": "ADVANCE",
  "periodStart": "2026-11-01",
  "periodEnd": "2026-11-15"
 },
 "producers": [
  {
   "producerId": "CRD-9134",
   "name": "Aadland Bros. Dairy",
   "routeCode": 7,
   "payMethod": "ACH",
   "milk": {
    "pounds": 1205762,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 195333.45,
    "gross": 195333.45
   },
   "hauling": -6993.43,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 1808.64
    }
   ],
   "deductionTotal": 1808.64,
   "netPay": 186531.38
  },
  {
   "producerId": "CRD-9243",
   "name": "Aadland Dairy",
   "routeCode": 6,
   "payMethod": "ACH",
   "milk": {
    "pounds": 1339445,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 216990.09,
    "gross": 216990.09
   },
   "hauling": -7768.78,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 2009.17
    }
   ],
   "deductionTotal": 2009.17,
   "netPay": 207212.14
  },
  {
   "producerId": "CRD-7590",
   "name": "Aadland Farms LLC",
   "routeCode": 7,
   "payMethod": "ACH",
   "milk": {
    "pounds": 145840,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 23626.08,
    "gross": 23626.08
   },
   "hauling": -845.87,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 218.76
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 420.53
    }
   ],
   "deductionTotal": 639.29,
   "netPay": 22140.92
  },
  {
   "producerId": "CRD-7274",
   "name": "Aaron Baartman",
   "routeCode": 12,
   "payMethod": "ACH",
   "milk": {
    "pounds": 37599,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 6091.04,
    "gross": 6091.04
   },
   "hauling": -218.07,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 56.4
    }
   ],
   "deductionTotal": 56.4,
   "netPay": 5816.57
  },
  {
   "producerId": "CRD-2322",
   "name": "Aaron Wegener",
   "routeCode": 15,
   "payMethod": "ACH",
   "milk": {
    "pounds": 119261,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 19320.28,
    "gross": 19320.28
   },
   "hauling": -691.71,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 178.89
    }
   ],
   "deductionTotal": 178.89,
   "netPay": 18449.68
  },
  {
   "producerId": "CRD-3829",
   "name": "Alan Boersma",
   "routeCode": 2,
   "payMethod": "ACH",
   "milk": {
    "pounds": 2123716,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 344041.99,
    "gross": 344041.99
   },
   "hauling": -12317.55,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 3185.57
    }
   ],
   "deductionTotal": 3185.57,
   "netPay": 328538.87
  },
  {
   "producerId": "CRD-8491",
   "name": "Big Stone Robotic Milking Co.",
   "routeCode": 19,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 38146,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 6179.65,
    "gross": 6179.65
   },
   "hauling": -221.25,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 57.22
    }
   ],
   "deductionTotal": 57.22,
   "netPay": 5901.18
  },
  {
   "producerId": "CRD-5080",
   "name": "Boersma Holsteins",
   "routeCode": 21,
   "payMethod": "ACH",
   "milk": {
    "pounds": 36164,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 5858.57,
    "gross": 5858.57
   },
   "hauling": -209.75,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 54.25
    }
   ],
   "deductionTotal": 54.25,
   "netPay": 5594.57
  },
  {
   "producerId": "CRD-6537",
   "name": "Brent Gilbertson Dairy",
   "routeCode": 13,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 868255,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 140657.31,
    "gross": 140657.31
   },
   "hauling": -5035.88,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 1302.38
    }
   ],
   "deductionTotal": 1302.38,
   "netPay": 134319.05
  },
  {
   "producerId": "CRD-2014",
   "name": "Brent Olerud",
   "routeCode": 13,
   "payMethod": "ACH",
   "milk": {
    "pounds": 214707,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 34782.53,
    "gross": 34782.53
   },
   "hauling": -1245.3,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 322.06
    }
   ],
   "deductionTotal": 322.06,
   "netPay": 33215.17
  },
  {
   "producerId": "CRD-3887",
   "name": "Brian Jensen",
   "routeCode": 5,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 196413,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 31818.9,
    "gross": 31818.9
   },
   "hauling": -1139.2,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 294.62
    }
   ],
   "deductionTotal": 294.62,
   "netPay": 30385.08
  },
  {
   "producerId": "CRD-5004",
   "name": "Bruns Dairy",
   "routeCode": 23,
   "payMethod": "ACH",
   "milk": {
    "pounds": 59111,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 9575.98,
    "gross": 9575.98
   },
   "hauling": -342.84,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 88.68
    }
   ],
   "deductionTotal": 88.68,
   "netPay": 9144.46
  },
  {
   "producerId": "CRD-8618",
   "name": "Buchholz Dairy",
   "routeCode": 19,
   "payMethod": "ACH",
   "milk": {
    "pounds": 209253,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 33898.99,
    "gross": 33898.99
   },
   "hauling": -1213.67,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 313.89
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 259.85
    }
   ],
   "deductionTotal": 573.74,
   "netPay": 32111.58
  },
  {
   "producerId": "CRD-4108",
   "name": "Carl & Merle Kampmann",
   "routeCode": 3,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 547001,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 88614.15,
    "gross": 88614.15
   },
   "hauling": -3172.61,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 820.5
    },
    {
     "code": "STORE",
     "payee": "CRD Farm Store",
     "amount": 302.98
    }
   ],
   "deductionTotal": 1123.48,
   "netPay": 84318.06
  },
  {
   "producerId": "CRD-8601",
   "name": "Carl & Ron Zemlicka",
   "routeCode": 11,
   "payMethod": "ACH",
   "milk": {
    "pounds": 41302,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 6690.92,
    "gross": 6690.92
   },
   "hauling": -239.55,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 61.95
    }
   ],
   "deductionTotal": 61.95,
   "netPay": 6389.42
  },
  {
   "producerId": "CRD-2794",
   "name": "Carl Hagen Dairy",
   "routeCode": 8,
   "payMethod": "CHECK",
   "milk": {
    "pounds": 2697070,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 436925.34,
    "gross": 436925.34
   },
   "hauling": -15643.01,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 4045.61
    }
   ],
   "deductionTotal": 4045.61,
   "netPay": 417236.72
  },
  {
   "producerId": "CRD-6577",
   "name": "Chad Tesch Dairy",
   "routeCode": 19,
   "payMethod": "ACH",
   "milk": {
    "pounds": 139841,
    "butterfatPct": null,
    "proteinPct": null,
    "otherSolidsPct": null,
    "sccPerMl": null
   },
   "earnings": {
    "butterfat": null,
    "protein": null,
    "otherSolids": null,
    "producerPriceDiff": null,
    "sccAdjustment": null,
    "qualityPremium": null,
    "advanceMilk": 22654.24,
    "gross": 22654.24
   },
   "hauling": -811.08,
   "deductions": [
    {
     "code": "PROMO",
     "payee": "Natl Dairy Promotion",
     "amount": 209.76
    },
    {
     "code": "STORE",

… (the rest is in the original file)
```
