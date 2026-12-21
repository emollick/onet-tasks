# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TW-03.CR1X

[Open the file](output/TW-03.CR1X) · CR1X file, 9 KB

```
'TW-03.CR1X
'Knickerbocker Parks Conservancy - Landscape Research
'Station TW-03, Corlears Slip plaza: sap flow, stem radius, soil water,
'PAR, air T/RH, rain at four London planes
'Logger: CR1000X s/n 24310   Clock: EST all year, no daylight saving
'Wiring: see TW-03_wiring.xlsx
'
'Rev  Date        By   Change
' A   2026-03-17  __   First issue
'
'How the trees are numbered. The tree number is the index everywhere:
'  T1 KPC-18834 soil cells    T2 KPC-18835 soil cells
'  T3 KPC-18841 open bed      T4 KPC-18842 open bed
'So dT(3) and Stem(3) are tree T3. On the panel, tree n uses DIFF n
'(sap flow), VXn (dendrometer), heater OUTn, and its own SDI-12 port:
'T1 = C1, T2 = C3, T3 = C5, T4 = C7.

StationName(TW03)

'---- Calibration constants -------------------------------------------
'Sap flow probes, cert LS-26-0217: 0.0400 mV per deg C, all four probes
Const TDP_MULT   = 25.0        'deg C per mV = 1 / 0.0400

'Dendrometers, bench cal 2026-03-05, straight line through all 14 points
'Position (um) = PDn_M x ratio + PDn_B, ratio = wiper volts / excitation volts
Const PD1_M = 11310.3          'T1, s/n PD-118
Const PD1_B = -214.8
Const PD2_M = 11268.7          'T2, s/n PD-121
Const PD2_B = -189.7
Const PD3_M = 11402.3          'T3, s/n PD-122
Const PD3_B = -242.4
Const PD4_M = 11347.0          'T4, s/n PD-125
Const PD4_B = -165.7

Const PAR_MULT   = 203.39      'umol/m2/s per mV, QS-190 s/n Q-4506 + 604 ohm adapter
Const RAIN_MM    = 0.254       'mm per tip

'Soil water: T1 and T2 are in soil cell mix, T3 and T4 in mineral soil
Const VWC_M_CELL = 3.640E-4    'soil cell mix, our lab cal Nov 2025
Const VWC_B_CELL = -0.622
Const VWC_M_MIN  = 3.910E-4    'mineral soil, SM-12 factory equation
Const VWC_B_MIN  = -0.701

'Heater board HRB-07: IMON gives 1.000 V per A = 0.001 A per mV
Const IMON_MULT  = 0.001

'---- Heater rules ----------------------------------------------------
Const HTR_OFF_V  = 11.8        'heaters off below this battery voltage
Const HTR_ON_V   = 12.8        'heaters back on above this battery voltage
Const HTR_LIVE_A = 0.05        'less current than this = heaters not really running
Const SCAN_S     = 30          'main scan, seconds
Const WARM_SCANS = 2880        '24 h of 30 s scans

'---- Variables -------------------------------------------------------
Public BattV      : Units BattV = Volts
Public PTemp_C    : Units PTemp_C = Deg C
'Index 1 to 4 = trees T1 to T4
Public dT(4)      : Units dT = Deg C       'heated needle minus reference needle
Public PDratio(4) : Units PDratio = V/V    'for bench checks, not stored
Public Stem(4)    : Units Stem = um        'plunger position, rises as the stem grows
Public PAR        : Units PAR = umol/m2/s
Public PAR_mol    : Units PAR_mol = mol/m2 'PAR light sum for one scan
Public Rain       : Units Rain = mm
Public HtrAmps    : Units HtrAmps = Amps   'sum of the four heaters, about 0.380
Public HtrOn As Boolean                    'what the logger is asking for
Public HtrMin     : Units HtrMin = min     'minutes heated in this scan, 0.5 or 0
Public HtrScans As Long                    'scans in a row with the heaters running
Public HtrFlag                             '1 = do not use dT, 0 = dT good
Public THRH(2)
  Alias THRH(1) = AirT_C
  Alias THRH(2) = RH
  Units AirT_C = Deg C
  Units RH = %
Public VPD        : Units VPD = kPa
Dim SVP_kPa                                'saturation vapour pressure, kPa
'Soil(place, 1=RAW 2=temperature deg C 3=bulk EC uS/cm)
' 1=T1 15 cm  2=T1 45 cm  3=T2 15 cm  4=T2 45 cm
' 5=T3 15 cm  6=T3 45 cm  7=T4 15 cm  8=T4 45 cm
Public Soil(8,3)
Public VWC(8)     : Units VWC = m3/m3      'same order as Soil
'WP(tree, 1=matric potential kPa 2=temperature deg C), all at 30 cm
Public WP(4,2)
Dim i

'---- Tables ----------------------------------------------------------
'FP2 keeps 4 digits and stops at 7999. Dendrometer position goes to about
'11000 um and needs 1 um, so Stem is stored as IEEE4. So is dT.
'Size -1 shares the memory out. All tables together take about 24 kB a day,
'1.4 MB for 60 days. Check DataFillDays in the DataTableInfo table on loading.
DataTable(TW03_15,True,-1)
  DataInterval(0,15,Min,10)
  Average(4,dT(1),IEEE4,False)
  Average(4,Stem(1),IEEE4,False)
  Average(1,PAR,FP2,False)
  Average(1,HtrAmps,IEEE4,False)
  Totalize(1,Rain,FP2,False)
  Minimum(1,BattV,FP2,False,False)
  Average(1,PTemp_C,FP2,False)
  Totalize(1,HtrMin,FP2,False)
  Maximum(1,HtrFlag,FP2,False,False)       '1 if any scan in the 15 min was flagged
EndTable

'Called from the slow sequence so each record holds the readings just taken
DataTable(TW03_Soil,True,-1)
  DataInterval(0,15,Min,10)
  Sample(1,AirT_C,FP2)
  Sample(1,RH,FP2)
  Sample(1,VPD,FP2)
  Sample(8,VWC(1),IEEE4)
  Sample(24,Soil(1,1),IEEE4)               'RAW, temp, EC for place 1, then place 2 ...
  Sample(8,WP(1,1),IEEE4)                  'kPa, temp for T1, then T2 ...
EndTable

'Midnight to midnight EST. The record stamped 00:00 is the day just ended
DataTable(TW03_Day,True,-1)
  DataInterval(0,1440,Min,10)
  Maximum(4,dT(1),IEEE4,False,True)
  Minimum(4,dT(1),IEEE4,False,True)
  Maximum(4,Stem(1),IEEE4,False,True)
  Minimum(4,Stem(1),IEEE4,False,True)
  Totalize(1,PAR_mol,IEEE4,False)
  Totalize(1,Rain,FP2,False)
  Minimum(1,BattV,FP2,False,True)
  Totalize(1,HtrMin,FP2,False)
  Maximum(1,HtrFlag,FP2,False,False)       '1 = some dT that day was flagged
EndTable

'---- Program ---------------------------------------------------------
BeginProg
  'Start with the heaters on. If the battery is low the first scan turns them
  'off again. The 24 h warm-up is always counted from the start of the program,
  'because the board drops the heaters whenever the logger restarts.
  HtrOn = True
  HtrScans = 0
  HtrFlag = 1

  Scan(SCAN_S,Sec,3,0)
    PanelTemp(PTemp_C,60)
    Battery(BattV)

    'Sap flow probes T1-T4 on DIFF 1-4. Signal is under 1 mV, so the inputs are
    'reversed (RevDiff True) and mains hum is filtered out (60 Hz)
    VoltDiff(dT(1),4,mV200,1,True,0,60,TDP_MULT,0)

    'PAR on DIFF 5
    VoltDiff(PAR,1,mV200,5,True,0,60,PAR_MULT,0)
    If PAR < 0 Then PAR = 0
    PAR_mol = PAR * SCAN_S * 1E-6

    'Heater current on DIFF 6. 380 mV, so the 1000 mV range
    VoltDiff(HtrAmps,1,mV1000,6,True,0,60,IMON_MULT,0)

    'Dendrometers T1-T4: wipers on 7H, 7L, 8H, 8L (SE 13-16), each with its own
    'excitation VX1-VX4 at 4000 mV. BrHalf gives wiper / excitation, 0 to 1
    BrHalf(PDratio(1),4,mV5000,13,VX1,1,4000,True,0,60,1,0)
    Stem(1) = PD1_M * PDratio(1) + PD1_B
    Stem(2) = PD2_M * PDratio(2) + PD2_B
    Stem(3) = PD3_M * PDratio(3) + PD3_B
    Stem(4) = PD4_M * PDratio(4) + PD4_B

    'Rain on P1, switch closure
    PulseCount(Rain,1,P1,2,0,RAIN_MM,0)

    'Heaters off below 11.8 V, on again above 12.8 V, no change in between
    If BattV < HTR_OFF_V Then
      HtrOn = False
    ElseIf BattV > HTR_ON_V Then
      HtrOn = True
    EndIf
    'C8 high = heaters on. May act one scan (30 s) after the voltage crosses
    PortSet(C8,HtrOn)

    'Count heater time only when current is really flowing, so a blown heater
    'fuse or a failed board is caught as well as a battery cut-off.
    'dT is flagged until the heaters have run 24 h without a break
    If HtrOn AND HtrAmps > HTR_LIVE_A Then
      HtrMin = SCAN_S / 60
      HtrScans = HtrScans + 1
    Else
      HtrMin = 0
      HtrScans = 0
    EndIf
    If HtrScans > WARM_SCANS Then
      HtrFlag = 0
    Else
      HtrFlag = 1
    EndIf

    CallTable TW03_15
    CallTable TW03_Day
  NextScan

  SlowSequence
  Scan(15,Min,3,0)
    'One SDI-12 port per tree. Address 1 = 15 cm, 2 = 45 cm, 3 = matric potential
    'T1 on C1
    SDI12Recorder(Soil(1,1),C1,"1","M!",1,0)
    SDI12Recorder(Soil(2,1),C1,"2","M!",1,0)
    SDI12Recorder(WP(1,1),C1,"3","M!",1,0)
    'T2 on C3
    SDI12Recorder(Soil(3,1),C3,"1","M!",1,0)
    SDI12Recorder(Soil(4,1),C3,"2","M!",1,0)
    SDI12Recorder(WP(2,1),C3,"3","M!",1,0)
    'T3 on C5
    SDI12Recorder(Soil(5,1),C5,"1","M!",1,0)
    SDI12Recorder(Soil(6,1),C5,"2","M!",1,0)
    SDI12Recorder(WP(3,1),C5,"3","M!",1,0)
    'T4 on C7
    SDI12Recorder(Soil(7,1),C7,"1","M!",1,0)
    SDI12Recorder(Soil(8,1),C7,"2","M!",1,0)
    SDI12Recorder(WP(4,1),C7,"3","M!",1,0)
    'Air T/RH on C1, address 9 as at TW-02
    SDI12Recorder(THRH(),C1,"9","M!",1,0)

    'A sensor that does not answer gives NAN for its first value only.
    'Blank its other values too, so old readings are not stored as new
    For i = 1 To 8
      If Soil(i,1) = NAN Then
        Soil(i,2) = NAN
        Soil(i,3) = NAN
      EndIf
    Next i
    For i = 1 To 4
      If WP(i,1) = NAN Then WP(i,2) = NAN
    Next i
    If AirT_C = NAN Then RH = NAN

    'Places 1-4 are in soil cell mix, 5-8 in mineral soil
    For i = 1 To 4
      VWC(i) = VWC_M_CELL * Soil(i,1) + VWC_B_CELL
    Next i
    For i = 5 To 8
      VWC(i) = VWC_M_MIN * Soil(i,1) + VWC_B_MIN
    Next i

    'VPD from the spot air T and RH (Tetens equation)
    SVP_kPa = 0.6108 * EXP(17.27 * AirT_C / (AirT_C + 237.3))
    VPD = SVP_kPa * (1 - RH / 100)
    If VPD < 0 Then VPD = 0                'RH can read just over 100 %

    CallTable TW03_Soil
  NextScan
EndProg
```

## TW-03\_wiring.xlsx

[Open the file](output/TW-03_wiring.xlsx) · Excel workbook, 34 KB

**Sheet: Wiring**

| TW-03 wiring schedule - Corlears Slip plaza |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev A  2026-03-17  \|  CR1000X s/n 24310  \|  Program TW-03.CR1X rev A  \|  Bench build: P. Ferguson |   |   |   |   |   |   |
| From (terminal) | To (device) | Tag | Serial | Wire / terminal at device | Program variable | Notes |
| Sap flow probes (signal). Tree n is on DIFF n. Extension SC-22-2 |   |   |   |   |   |   |
| 1H (DIFF 1 H) | Sap flow probe, tree T1 | TDP-T1 | TDP-2611 | Blue (signal +), via ext red | dT(1) | Ext SC-22-2, 12.5 m |
| 1L (DIFF 1 L) | Sap flow probe, tree T1 | TDP-T1 | TDP-2611 | Red (signal -), via ext black |   | Jumper 1L to AG. Probe RED joins ext BLACK |
| AG | Sap flow probe, tree T1 | TDP-T1 | TDP-2611 | Bare (shield), via ext shield |   | With 1L jumper |
| 2H (DIFF 2 H) | Sap flow probe, tree T2 | TDP-T2 | TDP-2612 | Blue (signal +), via ext red | dT(2) | Ext SC-22-2, 19.5 m |
| 2L (DIFF 2 L) | Sap flow probe, tree T2 | TDP-T2 | TDP-2612 | Red (signal -), via ext black |   | Jumper 2L to AG. Probe RED joins ext BLACK |
| AG | Sap flow probe, tree T2 | TDP-T2 | TDP-2612 | Bare (shield), via ext shield |   | With 2L jumper |
| 3H (DIFF 3 H) | Sap flow probe, tree T3 | TDP-T3 | TDP-2614 | Blue (signal +), via ext red | dT(3) | Ext SC-22-2, 27.5 m |
| 3L (DIFF 3 L) | Sap flow probe, tree T3 | TDP-T3 | TDP-2614 | Red (signal -), via ext black |   | Jumper 3L to AG. Probe RED joins ext BLACK |
| AG | Sap flow probe, tree T3 | TDP-T3 | TDP-2614 | Bare (shield), via ext shield |   | With 3L jumper |
| 4H (DIFF 4 H) | Sap flow probe, tree T4 | TDP-T4 | TDP-2617 | Blue (signal +), via ext red | dT(4) | Ext SC-22-2, 35.5 m |
| 4L (DIFF 4 L) | Sap flow probe, tree T4 | TDP-T4 | TDP-2617 | Red (signal -), via ext black |   | Jumper 4L to AG. Probe RED joins ext BLACK |
| AG | Sap flow probe, tree T4 | TDP-T4 | TDP-2617 | Bare (shield), via ext shield |   | With 4L jumper |
| PAR sensor, on its own 8 m lead |   |   |   |   |   |   |
| 5H (DIFF 5 H) | Quantum sensor, via 604 ohm adapter | PAR | Q-4506 | Green (+) | PAR | Adapter s/n A-2207 |
| 5L (DIFF 5 L) | Quantum sensor, via 604 ohm adapter | PAR | Q-4506 | Blue (-) |   | Jumper 5L to AG |
| AG | Quantum sensor | PAR | Q-4506 | Bare (shield) |   | With 5L jumper |
| Heater regulator board: current reading and on/off |   |   |   |   |   |   |
| 6H (DIFF 6 H) | Heater board | HRB | HRB-07 | IMON | HtrAmps | Twisted pair with AGND |
| 6L (DIFF 6 L) | Heater board | HRB | HRB-07 | AGND |   | NO jumper to AG. See choice 3 |
| C8 | Heater board | HRB | HRB-07 | EN | HtrOn | 5 V = heaters on. Never SW12 |
| Dendrometers. Tree n is on VXn. Extension SC-22-3 |   |   |   |   |   |   |
| 7H (DIFF 7 H, SE 13) | Dendrometer, tree T1 | PD-T1 | PD-118 | White (wiper), via ext white | PDratio(1), Stem(1) | Ext SC-22-3, 12.5 m |
| VX1 | Dendrometer, tree T1 | PD-T1 | PD-118 | Red (excitation), via ext red |   | 4000 mV, pulsed |
| AG | Dendrometer, tree T1 | PD-T1 | PD-118 | Black (0 V) + shield, via ext black + shield |   |   |
| 7L (DIFF 7 L, SE 14) | Dendrometer, tree T2 | PD-T2 | PD-121 | White (wiper), via ext white | PDratio(2), Stem(2) | Ext SC-22-3, 19.5 m |
| VX2 | Dendrometer, tree T2 | PD-T2 | PD-121 | Red (excitation), via ext red |   | 4000 mV, pulsed |
| AG | Dendrometer, tree T2 | PD-T2 | PD-121 | Black (0 V) + shield, via ext black + shield |   |   |
| 8H (DIFF 8 H, SE 15) | Dendrometer, tree T3 | PD-T3 | PD-122 | White (wiper), via ext white | PDratio(3), Stem(3) | Ext SC-22-3, 27.5 m |
| VX3 | Dendrometer, tree T3 | PD-T3 | PD-122 | Red (excitation), via ext red |   | 4000 mV, pulsed |
| AG | Dendrometer, tree T3 | PD-T3 | PD-122 | Black (0 V) + shield, via ext black + shield |   |   |
| 8L (DIFF 8 L, SE 16) | Dendrometer, tree T4 | PD-T4 | PD-125 | White (wiper), via ext white | PDratio(4), Stem(4) | Ext SC-22-3, 35.5 m |
| VX4 | Dendrometer, tree T4 | PD-T4 | PD-125 | Red (excitation), via ext red |   | 4000 mV, pulsed |
| AG | Dendrometer, tree T4 | PD-T4 | PD-125 | Black (0 V) + shield, via ext black + shield |   |   |
| Rain gauge, on its own 8 m lead |   |   |   |   |   |   |
| P1 | Rain gauge | RAIN | RG-1017 | Black | Rain | Reed switch, no polarity |
| G | Rain gauge | RAIN | RG-1017 | White + bare |   |   |
| SDI-12 data. One port and one SC-22-3 per tree, sensors joined in the tree box |   |   |   |   |   |   |
| C1 | Soil water sensor, T1, 15 cm | SM-T1-15 | SM-31907 | Orange (data), via ext white | Soil(1,1..3), VWC(1) | SDI-12 address 1. Set with 0A1! |
| C1 | Soil water sensor, T1, 45 cm | SM-T1-45 | SM-31908 | Orange (data), via ext white | Soil(2,1..3), VWC(2) | SDI-12 address 2. Set with 0A2! |
| C1 | Matric potential sensor, T1, 30 cm | WP-T1 | WP-5520 | Orange (data), via ext white | WP(1,1..2) | SDI-12 address 3. Set with 0A3! |
| C3 | Soil water sensor, T2, 15 cm | SM-T2-15 | SM-31910 | Orange (data), via ext white | Soil(3,1..3), VWC(3) | SDI-12 address 1. Set with 0A1! |
| C3 | Soil water sensor, T2, 45 cm | SM-T2-45 | SM-31911 | Orange (data), via ext white | Soil(4,1..3), VWC(4) | SDI-12 address 2. Set with 0A2! |
| C3 | Matric potential sensor, T2, 30 cm | WP-T2 | WP-5521 | Orange (data), via ext white | WP(2,1..2) | SDI-12 address 3. Set with 0A3! |
| C5 | Soil water sensor, T3, 15 cm | SM-T3-15 | SM-31913 | Orange (data), via ext white | Soil(5,1..3), VWC(5) | SDI-12 address 1. Set with 0A1! |
| C5 | Soil water sensor, T3, 45 cm | SM-T3-45 | SM-31914 | Orange (data), via ext white | Soil(6,1..3), VWC(6) | SDI-12 address 2. Set with 0A2! |
| C5 | Matric potential sensor, T3, 30 cm | WP-T3 | WP-5524 | Orange (data), via ext white | WP(3,1..2) | SDI-12 address 3. Set with 0A3! |
| C7 | Soil water sensor, T4, 15 cm | SM-T4-15 | SM-31915 | Orange (data), via ext white | Soil(7,1..3), VWC(7) | SDI-12 address 1. Set with 0A1! |
| C7 | Soil water sensor, T4, 45 cm | SM-T4-45 | SM-31918 | Orange (data), via ext white | Soil(8,1..3), VWC(8) | SDI-12 address 2. Set with 0A2! |
| C7 | Matric potential sensor, T4, 30 cm | WP-T4 | WP-5526 | Orange (data), via ext white | WP(4,1..2) | SDI-12 address 3. Set with 0A3! |
| C1 | Air T/RH sensor | TRH | TH-2231 | White (data) | AirT\_C, RH, VPD | SDI-12 address 9. Set with 0A9! |
| Heater outputs. Extension HC-18 |   |   |   |   |   |   |
| HRB OUT1+ | Sap flow probe heater, T1 | TDP-T1 | TDP-2611 | Orange (either), via ext red |   | Ext HC-18, 12.5 m. Set 2.22 V |
| HRB OUT1- | Sap flow probe heater, T1 | TDP-T1 | TDP-2611 | Orange (other), via ext black |   | Back to OUT1-, not TB2 |
| HRB OUT2+ | Sap flow probe heater, T2 | TDP-T2 | TDP-2612 | Orange (either), via ext red |   | Ext HC-18, 19.5 m. Set 2.28 V |
| HRB OUT2- | Sap flow probe heater, T2 | TDP-T2 | TDP-2612 | Orange (other), via ext black |   | Back to OUT2-, not TB2 |
| HRB OUT3+ | Sap flow probe heater, T3 | TDP-T3 | TDP-2614 | Orange (either), via ext red |   | Ext HC-18, 27.5 m. Set 2.27 V |

… (51 more rows in the original file)

**Sheet: Channels and cal**

| TW-03 measurements and calibration constants |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev A  2026-03-17  \|  CR1000X s/n 24310  \|  Program TW-03.CR1X rev A |   |   |   |   |   |   |   |
| Measurement | Tag | Instruction | Range | Multiplier | Offset | Units | Source of constant |
| Sap flow dT, T1 to T4 | TDP-T1..T4 | VoltDiff, DIFF 1 - 4 | mV200 | 25 | 0 | deg C per mV | Cert LS-26-0217: 0.0400 mV per deg C, same for TDP-2611, -2612, -2614, -2617 |
| Stem radius position, T1 | PD-T1 | BrHalf, SE 13, VX1 4000 mV | mV5000 | 11310.3 | -214.8 | um per (V/V) | Bench cal 2026-03-05, PD-118. Ratio uses the measured excitation, not 4.000 V |
| Stem radius position, T2 | PD-T2 | BrHalf, SE 14, VX2 4000 mV | mV5000 | 11268.7 | -189.7 | um per (V/V) | Bench cal 2026-03-05, PD-121. Ratio uses the measured excitation, not 4.000 V |
| Stem radius position, T3 | PD-T3 | BrHalf, SE 15, VX3 4000 mV | mV5000 | 11402.3 | -242.4 | um per (V/V) | Bench cal 2026-03-05, PD-122. Ratio uses the measured excitation, not 4.000 V |
| Stem radius position, T4 | PD-T4 | BrHalf, SE 16, VX4 4000 mV | mV5000 | 11347 | -165.7 | um per (V/V) | Bench cal 2026-03-05, PD-125. Ratio uses the measured excitation, not 4.000 V |
| PAR | PAR | VoltDiff, DIFF 5 | mV200 | 203.39 | 0 | umol/m2/s per mV | Cert OLM-115920, Q-4506: 8.14 uA per 1000 umol, 604 ohm. The old value, 8.22, is not used |
| PAR light sum | PAR | PAR x 30 s x 1E-6 |   | 0 | 0 | mol/m2 per scan | Added up over the day in TW03\_Day |
| Heater current, all four | HRB | VoltDiff, DIFF 6 | mV1000 | 0.001 | 0 | A per mV | HRB-4 IMON, 1.000 V per A. Expect 380 mV, which is over the 200 mV range |
| Rain | RAIN | PulseCount, P1 | switch closure | 0.254 | 0 | mm per tip | Maker. The +0.6 % found in February is inside gauge error and is not applied |
| Battery voltage |   | Battery |   | 1 | 0 | V | At the logger, after F1 and F3 |
| Panel temperature |   | PanelTemp, 60 Hz |   | 1 | 0 | deg C |   |
| Volumetric water content, T1 and T2 | SM-T1-15 .. SM-T2-45 | SDI-12 M!, value 1 (RAW) |   | 0.0004 | -0.622 | m3/m3 | Soil cell mix, our lab cal, Nov 2025, 5 cores |
| Volumetric water content, T3 and T4 | SM-T3-15 .. SM-T4-45 | SDI-12 M!, value 1 (RAW) |   | 0.0004 | -0.701 | m3/m3 | SM-12 mineral soil equation |
| RAW | SM, all 8 | SDI-12 M!, value 1 |   | 1 | 0 | counts | Stored as read |
| Soil temperature | SM, all 8 | SDI-12 M!, value 2 |   | 1 | 0 | deg C |   |
| Bulk EC | SM, all 8 | SDI-12 M!, value 3 |   | 1 | 0 | uS/cm |   |
| Soil matric potential | WP-T1..T4 | SDI-12 M!, value 1 |   | 1 | 0 | kPa | Negative |
| Soil temperature at 30 cm | WP-T1..T4 | SDI-12 M!, value 2 |   | 1 | 0 | deg C |   |
| Air temperature | TRH | SDI-12 M!, value 1 |   | 1 | 0 | deg C |   |
| Relative humidity | TRH | SDI-12 M!, value 2 |   | 1 | 0 | % |   |
| Vapour pressure deficit | TRH | worked out on the logger |   |   |   | kPa | 0.6108 x EXP(17.27 T / (T + 237.3)) x (1 - RH/100) |
| Choices the plan does not settle |   |   |   |   |   |   |   |
| 1. Stem position is logged as the reading from the bench calibration and is not zeroed on the logger, because the plan says it is zeroed in the office. |   |   |   |   |   |   |   |
| 2. Stem and dT are stored as IEEE4, not FP2. FP2 keeps four digits and stops at 7999, so it cannot hold a position of 8000 to 11 000 um, or 1 um steps there. |   |   |   |   |   |   |   |
| 3. The flag HtrFlag is 1 if any scan in the record had the heaters off, or on for less than 24 h. It also starts at 1 after a logger restart, since that drops the heaters. dT is still stored while the flag is 1. |   |   |   |   |   |   |   |
| 4. "Heaters on" means the logger is asking for heat and the board shows more than 0.05 A. A blown heater fuse therefore counts as off. One dead probe does not raise the flag: look for HtrAmps near 0.285 instead of 0.380. |   |   |   |   |   |   |   |
| 5. HtrFlag is also added to TW03\_Day. The daily maximum and minimum dT are not screened, so skip days where it is 1. |   |   |   |   |   |   |   |
| 6. If a sensor gives no answer, all its values are stored as NAN, so an old reading is never repeated. |   |   |   |   |   |   |   |
| 7. Extension cable adds at most 0.08 % to dendrometer resistance (T4). That is a fixed shift of about 4 um, removed when you zero, and under 1 um per mm of growth. No correction is made. |   |   |   |   |   |   |   |

**Sheet: Dendrometer fit**

| TW-03 dendrometer calibration, worked from the bench readings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Rev A  2026-03-17  \|  CR1000X s/n 24310  \|  Program TW-03.CR1X rev A  \|  Bench data: P. Ferguson, 2026-03-05 |   |   |   |   |   |   |
| Serial | Tree | Multiplier (um per V/V) | Offset (um) | Largest error (um) | Readings used | Going in to coming out, average (um) |
| PD-118 | T1 | 11310.3 | -214.8 | 3.8572 | 14 | 5.0115 |
| PD-121 | T2 | 11268.7 | -189.7 | 4.5993 | 14 | 4.3492 |
| PD-122 | T3 | 11402.3 | -242.4 | 6.7963 | 14 | 4.7262 |
| PD-125 | T4 | 11347 | -165.7 | 2.7549 | 14 | 2.8788 |
| Position = multiplier x (wiper volts / excitation volts) + offset. One straight line through the going-in and coming-out readings together, because stems both grow and shrink. Error = line minus gauge block. |   |   |   |   |   |   |
| Serial | Tree | Gauge block (um) | Excitation (V) | Wiper (V) | Ratio | Error (um) |
| PD-118 | T1 in | 500 | 3.9979 | 0.2513 | 0.0629 | -3.8572 |
| PD-118 | T1 in | 2000 | 3.9979 | 0.7819 | 0.1956 | -2.7578 |
| PD-118 | T1 in | 4000 | 3.9979 | 1.4891 | 0.3725 | -2.0464 |
| PD-118 | T1 in | 5000 | 3.9979 | 1.8421 | 0.4608 | -3.3881 |
| PD-118 | T1 in | 6000 | 3.9979 | 2.1962 | 0.5493 | -1.6179 |
| PD-118 | T1 in | 8000 | 3.9979 | 2.9029 | 0.7261 | -2.321 |
| PD-118 | T1 in | 10000 | 3.9979 | 3.6101 | 0.903 | -1.6096 |
| PD-118 | T1 out | 500 | 3.9979 | 0.2535 | 0.0634 | 2.3668 |
| PD-118 | T1 out | 2000 | 3.9979 | 0.7842 | 0.1962 | 3.7491 |
| PD-118 | T1 out | 4000 | 3.9979 | 1.4908 | 0.3729 | 2.763 |
| PD-118 | T1 out | 5000 | 3.9979 | 1.8443 | 0.4613 | 2.8358 |
| PD-118 | T1 out | 6000 | 3.9979 | 2.1976 | 0.5497 | 2.3428 |
| PD-118 | T1 out | 8000 | 3.9979 | 2.9048 | 0.7266 | 3.0542 |
| PD-118 | T1 out | 10000 | 3.9979 | 3.6108 | 0.9032 | 0.3708 |
| PD-121 | T2 in | 500 | 3.9975 | 0.245 | 0.0613 | 0.9395 |
| PD-121 | T2 in | 2000 | 3.9975 | 0.7755 | 0.194 | -3.6145 |
| PD-121 | T2 in | 4000 | 3.9975 | 1.4854 | 0.3716 | -2.4512 |
| PD-121 | T2 in | 5000 | 3.9975 | 1.84 | 0.4603 | -2.8562 |
| PD-121 | T2 in | 6000 | 3.9975 | 2.1951 | 0.5491 | -1.8518 |
| PD-121 | T2 in | 8000 | 3.9975 | 2.905 | 0.7267 | -0.6885 |
| PD-121 | T2 in | 10000 | 3.9975 | 3.6131 | 0.9038 | -4.5993 |
| PD-121 | T2 out | 500 | 3.9975 | 0.2452 | 0.0613 | 1.5033 |
| PD-121 | T2 out | 2000 | 3.9975 | 0.7769 | 0.1943 | 0.332 |
| PD-121 | T2 out | 4000 | 3.9975 | 1.4871 | 0.372 | 2.341 |
| PD-121 | T2 out | 5000 | 3.9975 | 1.8417 | 0.4607 | 1.936 |
| PD-121 | T2 out | 6000 | 3.9975 | 2.1969 | 0.5496 | 3.2223 |
| PD-121 | T2 out | 8000 | 3.9975 | 2.9062 | 0.727 | 2.6942 |
| PD-121 | T2 out | 10000 | 3.9975 | 3.6159 | 0.9045 | 3.2937 |
| PD-122 | T3 in | 500 | 3.998 | 0.2594 | 0.0649 | -2.5909 |
| PD-122 | T3 in | 2000 | 3.998 | 0.7853 | 0.1964 | -2.7236 |
| PD-122 | T3 in | 4000 | 3.998 | 1.4864 | 0.3718 | -3.1857 |
| PD-122 | T3 in | 5000 | 3.998 | 1.8381 | 0.4598 | -0.137 |
| PD-122 | T3 in | 6000 | 3.998 | 2.1877 | 0.5472 | -3.0774 |
| PD-122 | T3 in | 8000 | 3.998 | 2.8889 | 0.7226 | -3.2543 |
| PD-122 | T3 in | 10000 | 3.998 | 3.5907 | 0.8981 | -1.72 |
| PD-122 | T3 out | 500 | 3.998 | 0.2609 | 0.0653 | 1.6871 |
| PD-122 | T3 out | 2000 | 3.998 | 0.7867 | 0.1968 | 1.2692 |
| PD-122 | T3 out | 4000 | 3.998 | 1.4899 | 0.3727 | 6.7963 |
| PD-122 | T3 out | 5000 | 3.998 | 1.8388 | 0.4599 | 1.8594 |
| PD-122 | T3 out | 6000 | 3.998 | 2.189 | 0.5475 | 0.6302 |
| PD-122 | T3 out | 8000 | 3.998 | 2.8909 | 0.7231 | 2.4497 |
| PD-122 | T3 out | 10000 | 3.998 | 3.5919 | 0.8984 | 1.7024 |
| PD-125 | T4 in | 500 | 3.9979 | 0.2339 | 0.0585 | -1.8356 |
| PD-125 | T4 in | 2000 | 3.9979 | 0.763 | 0.1909 | -0.1228 |
| PD-125 | T4 in | 4000 | 3.9979 | 1.4671 | 0.367 | -1.718 |
| PD-125 | T4 in | 5000 | 3.9979 | 1.8195 | 0.4551 | -1.5222 |
| PD-125 | T4 in | 6000 | 3.9979 | 2.1719 | 0.5433 | -1.3264 |
| PD-125 | T4 in | 8000 | 3.9979 | 2.8767 | 0.7196 | -0.9348 |
| PD-125 | T4 in | 10000 | 3.9979 | 3.5808 | 0.8957 | -2.5299 |
| PD-125 | T4 out | 500 | 3.9979 | 0.2348 | 0.0587 | 0.7188 |
| PD-125 | T4 out | 2000 | 3.9979 | 0.7634 | 0.191 | 1.0125 |

… (5 more rows in the original file)

**Sheet: Heater voltages**

| TW-03 heater board settings - HRB-07 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rev A  2026-03-17  \|  CR1000X s/n 24310  \|  Program TW-03.CR1X rev A |   |   |   |   |   |   |   |   |   |   |   |   |
| Tree | Output | Probe | Needle (ohm) | Probe lead (ohm) | Cable, one way (m) | Cable, out and back (ohm) | Total (ohm) | Current for 0.20 W (A) | Voltage, exact (V) | SET OUT TO (V) | Power in needle at that setting (W) | Heat in regulator at 16 V in (W) |
| T1 | OUT1 | TDP-2611 | 21.8 | 0.88 | 12.5 | 0.525 | 23.205 | 0.0958 | 2.2226 | 2.22 | 0.1995 | 1.3183 |
| T2 | OUT2 | TDP-2612 | 22.4 | 0.91 | 19.5 | 0.819 | 24.129 | 0.0945 | 2.28 | 2.28 | 0.2 | 1.2964 |
| T3 | OUT3 | TDP-2614 | 21.5 | 0.87 | 27.5 | 1.155 | 23.525 | 0.0964 | 2.269 | 2.27 | 0.2002 | 1.3249 |
| T4 | OUT4 | TDP-2617 | 22.9 | 0.9 | 35.5 | 1.491 | 25.291 | 0.0935 | 2.3635 | 2.36 | 0.1994 | 1.2728 |
|   |   |   |   |   |   |   | Heaters total (A) | 0.38 | IMON should read (mV) | 379.968 | One heater dead, about (mV) | 284.976 |
| Power wanted in each needle (W) |   |   | 0.2 | Plan section 5; probe certificate |   |   |   |   |   |   |   |   |
| HC-18 resistance, each conductor (ohm/km) |   |   | 21 | Cable stock sheet |   |   |   |   |   |   |   |   |
| How to set them |   |   |   |   |   |   |   |   |   |   |   |   |
| Set each trimpot with a voltmeter across OUTn+ and OUTn- on the board, heaters enabled (EN high), before the probes are connected. Check again with the probe and its extension connected. |   |   |   |   |   |   |   |   |   |   |   |   |
| The voltage is worked out so that 0.20 W reaches the needle itself. The needle, the 3 m probe lead and the extension cable are in series, so the setting covers all three. Setting for the needle resistance alone would give T4 only about 0.16 W. |   |   |   |   |   |   |   |   |   |   |   |   |
| Each setting belongs to one probe on one cable length. If a probe is swapped or a cable is cut to a different length, change columns D to F and reset that output. |   |   |   |   |   |   |   |   |   |   |   |   |
| Notes and choices |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings are rounded to 0.01 V, the finest the board can be set. Every needle stays within 0.5 % of 0.20 W. |   |   |   |   |   |   |   |   |   |   |   |   |
| Regulator heat is worked out at 16 V, the most the board can take. It is about half the 2.5 W limit per channel. Mount the board with free air around it; the four channels together give off about 5 W. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cable lengths are from sketch SK-0331 and include 3.5 m slack. 1 m more or less changes needle power by about 0.4 %, so trimming slack at install does not matter. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Power budget**

| TW-03 power budget: battery, charger and fuses |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Rev A  2026-03-17  \|  CR1000X s/n 24310  \|  Program TW-03.CR1X rev A |   |   |   |   |   |   |   |
| Use: battery DC100, charger BC-5, fuses F1 5 A, F2 7.5 A, F3 1 A, F4 1 A, F5 2 A, F6 1 A. All are in stock. |   |   |   |   |   |   |   |
| 1. Load from the battery |   |   |   |   |   |   |   |
| Item | Quantity | Each (mA) | Share of time on | Average (mA) | Ah per day | Basis |   |
| Sap flow heaters | 1 | 379.968 | 1 | 379.968 | 9.1192 | Sum of the four outputs. The regulators are linear, so the battery gives the same current |   |
| Heater board itself | 1 | 20 | 1 | 20 | 0.48 | HRB-4 data |   |
| Cell modem, on all day | 1 | 45 | 1 | 45 | 1.08 | CM-4G data. See choice 1 |   |
| Logger | 1 | 5 | 1 | 5 | 0.12 | Measured at TW-02, same scan and 60 Hz filter |   |
| Air T/RH sensor | 1 | 1 | 1 | 1 | 0.024 | TH-7 data, continuous |   |
| SDI-12 soil sensors, idle | 12 | 0.03 | 1 | 0.36 | 0.0086 | 8 SM-12 and 4 WP-21 |   |
| SM-12, reading | 8 | 12 | 0.0002 | 0.0213 | 0.0005 | 0.2 s every 15 min |   |
| WP-21, reading | 4 | 10 | 0.0002 | 0.0089 | 0.0002 | 0.2 s every 15 min |   |
| Total |   |   |   | 451.358 | 10.8326 | Heaters and their board are about 89 % of it |   |
| 2. Two missed nights: the longest the battery can be alone |   |   |   |   |   |   |   |
| From the 2025 lighting log, 7 Apr to 30 Nov | Date | Time | Hours | Ah |   | Basis |   |
| Lights off, last charge ends | 2025-06-23 | 05:02 |   |   |   | Morning after the night of 22 June |   |
| Lights on again, nights of 23 and 24 June missed | 2025-06-25 | 20:52 |   |   |   | Worst of every pair of nights in the season. August 2025 was 62.6 h |   |
| Time on battery |   |   | 63.8333 | 28.8117 |   | Two nights missed means three days and two nights on battery, not 48 h |   |
| Next three nights, charging |   |   | 24.81 |   |   | Log: 25, 26, 27 June |   |
| Two days between them, on battery |   |   | 31.45 | 14.1952 |   | Log: 26 and 27 June, lights off to lights on |   |
| Ah to put back by the end of night 3 |   |   |   | 43.0069 |   | Outage plus the two days between |   |
| 3. Battery |   |   |   |   |   |   |   |
| Battery | Capacity (Ah) | Used (Ah) | Charge left | Left if aged to 80 % capacity | Days to 50 % | Result | Why |
| DC35 | 35 | 28.8117 | 0.1768 | -0.029 | 1.6155 | Fails | Below 50 % |
| DC55 | 55 | 28.8117 | 0.4762 | 0.3452 | 2.5386 | Fails | Just below 50 % even when new |
| DC100 | 100 | 28.8117 | 0.7119 | 0.6399 | 4.6157 | OK | Passes with room for ageing and cold. A third missed night in a row (87.8 h) still leaves about 60 %. Fits the battery box. 30 kg: two people to lift |
| 4. Charger, with the DC100 |   |   |   |   |   |   |   |
| Charger | Output (A) | AC input (W) | Pole allowance (W) | Put back in three nights (Ah) | Needed (Ah) | Result | Why |
| BC-2 | 2 | 40 | 120 | 32.6585 | 43.0069 | Fails | Too slow: puts back about three quarters |
| BC-5 | 5 | 90 | 120 | 95.924 | 43.0069 | OK | Full by the end of the second night even when the current tapers near full charge. 5 A is under the battery limit of 25 A (0.25 C). Weatherproof |
| BC-10 | 10 | 175 | 120 | 201.367 | 43.0069 | Fails | Over the 120 W allowed on the pole |
| Put back = hours x (charger output - station load) x 85 % charge efficiency. On an ordinary June day the battery gives about 7 Ah and the BC-5 can return about 32 Ah the next night. |   |   |   |   |   |   |   |
| 5. Fuses (ATC, six holders, six used) |   |   |   |   |   |   |   |
| Fuse and place | Rating (A) | Normal (A) | Most expected (A) | Normal / rating | Feeds | Why this size |   |
| F1, battery box, at battery + | 5 | 0.4514 | 1.5514 | 0.0903 | TB1 | Above the branch fuses, so a branch fault blows its own fuse first. Protects the 14 AWG lead up the pole |   |
| F2, battery box, at battery + | 7.5 | 5 | 5 | 0.6667 | Charger | Carries 5 A all night, so a 5 A fuse is too small. Next size up |   |
| F3, enclosure | 1 | 0.005 | 0.2 | 0.005 | Logger | Smallest in stock. Logger draws little; nothing runs from SW12. 0.2 A is an allowance |   |
| F4, enclosure | 1 | 0.4 | 0.72 | 0.4 | Heater board | Carries 0.40 A. Holds with two outputs at their 250 mA limit, so one shorted heater does not stop the rest |   |
| F5, enclosure | 2 | 0.045 | 1.1 | 0.0225 | Modem | 1.1 A on transmit would trip a 1 A fuse |   |
| F6, enclosure | 1 | 0.0014 | 0.137 | 0.0014 | TB1-6 to 11, SDI-12 sensors | Protects the 22 AWG cables in the conduit. Most expected = all 12 reading at once |   |
| Choices and points to decide |   |   |   |   |   |   |   |
| 1. The modem is left on all day, as the equipment sheet gives it. The battery and charger are sized for that, so there is no need to switch it. |   |   |   |   |   |   |   |
| 2. Heater cut-off at 11.8 V. The program follows the plan: off below 11.8 V, on above 12.8 V. But by the stock sheet 11.9 V at rest is already 25 % charge, and 50 % is 12.2 V. So the cut-off does not protect the 50 % limit. It would take about 5 days without lights to reach 50 % and about 7 to … |   |   |   |   |   |   |   |
| 3. Starting up. Between 11.8 and 12.8 V the plan does not say whether heaters start on or off. The program starts them on. Otherwise a daytime restart would leave them off until the lights come on, since a resting full battery is only 12.8 V. |   |   |   |   |   |   |   |
| 4. Charge the DC100 fully in the shop before 6 April. The pole is dead by day, so the first charge on site is that evening. |   |   |   |   |   |   |   |
| 5. The BC-5 charging voltage is not on the stock sheet. Check it stays below 15.0 V (wiring sheet, check 3). |   |   |   |   |   |   |   |
| 6. The method assumes a full battery before the two missed nights. From 7 April to 30 November 2025 every ordinary night was long enough for the BC-5 to refill the battery. |   |   |   |   |   |   |   |

## TW-03\_wiring\_diagram.pdf

[Open the file](output/TW-03_wiring_diagram.pdf) · PDF, 14 KB

```
TW-03 wiring diagram
Corlears Slip plaza, pole LP-7-12
Rev A  2026-03-17   |   CR1000X s/n 24310   |   Program TW-03.CR1X rev A   |   Full detail: TW-03_wiring.xlsx
Logger
Heater board HRB-07
TB1  +12 V
TB2  0 V
shield
joint in tree box
AG = logger analog ground
TREE T1   KPC-18834   soil cells   -   each extension 12.5 m
1H
red
blue
1L
black
RED
AG
shield
bare
VX1
red
red
7H
white
white
AG
black + shield
black + bare
C1
white
orange x3
TB1-7
red
brown x3
TB2-5
black + shield
bare x3
OUT1+
red
orange
OUT1-
black
orange
jumper
SC-22-2
SC-22-3
SC-22-3
HC-18
TDP-T1  s/n TDP-2611
Sap flow signal. Blue +, red -
Probe RED joins ext BLACK
PD-T1  s/n PD-118
Dendrometer. White = wiper
Black = 0 V
SM-T1-15  SM-31907  addr 1
SM-T1-45  SM-31908  addr 2
WP-T1  WP-5520  addr 3
TDP-T1 heater
Set OUT1 to 2.22 V
TREE T2   KPC-18835   soil cells   -   each extension 19.5 m
2H
red
blue
2L
black
RED
AG
shield
bare
VX2
red
red
7L
white
white
AG
black + shield
black + bare
C3
white
orange x3
TB1-8
red
brown x3
TB2-6
black + shield
bare x3
OUT2+
red
orange
OUT2-
black
orange
jumper
SC-22-2
SC-22-3
SC-22-3
HC-18
TDP-T2  s/n TDP-2612
Sap flow signal. Blue +, red -
Probe RED joins ext BLACK
PD-T2  s/n PD-121
Dendrometer. White = wiper
Black = 0 V
SM-T2-15  SM-31910  addr 1
SM-T2-45  SM-31911  addr 2
WP-T2  WP-5521  addr 3
TDP-T2 heater
Set OUT2 to 2.28 V
TREE T3   KPC-18841   open bed   -   each extension 27.5 m
3H
red
blue
3L
black
RED
AG
shield
bare
VX3
red
red
8H
white
white
AG
black + shield
black + bare
C5
white
orange x3
TB1-9
red
brown x3
TB2-7
black + shield
bare x3
OUT3+
red
orange
OUT3-
black
orange
jumper
SC-22-2
SC-22-3
SC-22-3
HC-18
TDP-T3  s/n TDP-2614
Sap flow signal. Blue +, red -
Probe RED joins ext BLACK
PD-T3  s/n PD-122
Dendrometer. White = wiper
Black = 0 V
SM-T3-15  SM-31913  addr 1
SM-T3-45  SM-31914  addr 2
WP-T3  WP-5524  addr 3
TDP-T3 heater
Set OUT3 to 2.27 V
TREE T4   KPC-18842   open bed   -   each extension 35.5 m
4H
red
blue
4L
black
RED
AG
shield
bare
VX4
red
red
8L
white
white
AG
black + shield
black + bare
C7
white
orange x3
TB1-10
red
brown x3
TB2-8
black + shield
bare x3
OUT4+
red
orange
OUT4-
black
orange
jumper
SC-22-2
SC-22-3
SC-22-3
HC-18
TDP-T4  s/n TDP-2617
Sap flow signal. Blue +, red -
Probe RED joins ext BLACK
PD-T4  s/n PD-125
Dendrometer. White = wiper
Black = 0 V
SM-T4-15  SM-31915  addr 1
SM-T4-45  SM-31918  addr 2
WP-T4  WP-5526  addr 3
TDP-T4 heater
Set OUT4 to 2.36 V
POWER
Vented battery box,
pole base
Charger BC-5
120 V AC from GFCI outlet, LP-7-12
+
-
Battery DC100
12 V AGM, 100 Ah
+
-
F2  7.5 A
F1  5 A
Logger CR1000X
s/n 24310
12V
G
Heater board
HRB-07
IN+
IN-
Cell modem CM-4G
CM-0388. Red +, black -
+
-
TB1-1
TB2-1
F3  1 A
TB1-2
TB2-2
F4  1 A
TB1-3
TB2-3
F5  2 A
TB1-4
TB2-4
TB1-5
F6  1 A
TB1-6
from F6
TB1-7
T1
TB1-8
T2
TB1-9
T3
TB1-10
T4
TB1-11
TRH
TB2-5
T1
TB2-6
T2
TB2-7
T3
TB2-8
T4
TB2-9
TRH
Black lines between terminals
are strip jumpers. Keep TB1-1 to 5
and TB1-6 to 11 separate.
POLE ARM  (own 8 m leads, no extension)
5H
green
5L
blue
AG
bare
P1
black
G
white + bare
C1
white
TB1-11
red
TB2-9
black + shield
jumper
PAR  s/n Q-4506
Quantum sensor, through its 604 ohm adapter (A-2207)
Green +, blue -
RAIN  s/n RG-1017
Rain gauge, reed switch, no polarity
TRH  s/n TH-2231  SDI-12 addr 9
Air T/RH sensor. Shares C1 with tree T1
HEATER BOARD CONTROL, MODEM DATA AND GROUND
6H
signal
6L
signal return
C8
on / off
RS-232
data cable
LUG
green 14 AWG
IMON
Total heater current, about 380 mV
AGND
NO jumper from 6L to AG
EN
5 V = heaters on. Never connect 12 V
Cell modem RS-232. Antenna on modem antenna socket
Enclosure ground bar, then ground rod
FUSES (ATC) AND NOTES
F1
5 A
Battery to TB1, at battery post
F2
7.5 A
Battery to charger, at battery post
F3
1 A
Logger
F4
1 A
Heater board
F5
2 A
Modem
F6
1 A
All SDI-12 sensors
x3 = that colour wire from all three soil sensors, joined together.
New SM or WP sensors arrive at address 0. Set the address alone on C1 first.
Cut back and insulate the soil cable shield at the tree box.
Heater settings belong to the probe and its cable length. See the workbook if either changes.
To stop the heaters, pull F4. dT is then flagged until 24 h after they restart.
Spare: C2, C4, C6, P2, SW12-1, SW12-2. No analog or VX channels are free.
NORMAL READINGS
HtrAmps
0.380 A. About 0.285 A means one heater is dead
dT(1) to dT(4)
8 to 12 deg C at night. Negative means the red and blue joint is swapped
HtrFlag
0 = dT good. 1 = heaters off, or on for less than 24 h
BattV
Plaza lights off: 12.8 V full, 12.2 V half. Heaters go off below 11.8 V, on above 12.8 V
```
