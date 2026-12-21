# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## spice/UFX4\_SN0001\_buildB\_m10C.cir

[Open the file](output/spice/UFX4_SN0001_buildB_m10C.cir) · CIR file, 7 KB

```
* UFX4 FRONT END, SERIAL 0001, RELEASED BUILD B, -10 C, ALL FOUR PATHS BOTH WAYS
* File UFX4_SN0001_buildB_m10C.cir. One of five, one file per temperature.
* Runs as it stands in LTspice or ngspice. No other file is needed.
*   LTspice: open and run, results are in the SPICE error log (Ctrl+L).
*   ngspice: ngspice -b UFX4_SN0001_buildB_m10C.cir
*
* Build B:  R14 = 820 ohm   C21 = 10 nF C0G   R17 = 820 ohm   C22 = 15 nF C0G
* Refs per DWG-4471 sheet 3. Harness per sheet 7 at 110 pF/m.
* Transducers fitted to LR-2611-07 sweeps at this temperature, with the
* 190 pF of uncompensated RG-178 test lead taken off C0.
*
* NODES FOR THE 4.6 CORRELATOR (volts across R17, node RX of each channel)
*   rx_a_up  path A, downstream unit transmits, upstream unit receives (t_up)
*   rx_a_dn  path A, upstream unit transmits, downstream unit receives (t_dn)
*   and the same for b, c, d.
* Time of flight is left out (same both ways at zero flow), so each arrival
* starts at t=0. dT = t_up - t_dn is then the whole zero error.
*
* dt_a .. dt_d are the same dT worked out inside the deck, 1 V = 1 ns. They
* use the first-order form of the correlation peak,
*   dT = -INT(up * dn') / INT(up' * dn'),
* good to better than 0.01 ns at these sizes. Read them at 400 us.
*
* LTspice users exporting records: add the line  .options plotwinsize=0
* so that the waveforms are not compressed. ngspice does not know that option.
*
* ---- build values, every channel
.param R14=820 C21=10n R17=820 C22=15n
* ---- fixed parts. Switch resistance is the typical value at -10 C
.param RDRV=4 RONT=14.0615 RONR=39.5077 COFFT=12p COFFR=8p
.param CIN=68p CCL=330p R9=68
* ---- acoustic transfer, received force per motional ampere, 100 psig
*      (FL-26-118 section 6, power-law fit carried down from 150 psig)
.param KHA=0.1947 KHB=0.1270 KHC=0.1286 KHD=0.1885
* ---- harness capacitance
.param CHAU=99p CHAD=264p
.param CHBU=121p CHBD=286p
.param CHCU=143p CHCD=308p
.param CHDU=165p CHDD=330p
* ---- transducers
* path A upstream   UT-26-0413: fs 125.579 kHz, Q 20.42
.param C0AU=976.49p RMAU=395.940 LMAU=10.245522m CMAU=156.77442p
* path A downstream UT-26-0429: fs 125.873 kHz, Q 19.26
.param C0AD=1012.54p RMAD=414.307 LMAD=10.091440m CMAD=158.42450p
* path B upstream   UT-26-0415: fs 126.078 kHz, Q 21.25
.param C0BU=994.30p RMBU=380.746 LMBU=10.211270m CMBU=156.05598p
* path B downstream UT-26-0422: fs 126.293 kHz, Q 18.31
.param C0BD=1021.61p RMBD=432.463 LMBD=9.981100m CMBD=159.11104p
* path C upstream   UT-26-0416: fs 125.388 kHz, Q 18.55
.param C0CU=1039.67p RMCU=424.821 LMCU=10.004656m CMCU=161.03833p
* path C downstream UT-26-0421: fs 125.156 kHz, Q 20.90
.param C0CD=985.55p RMCD=390.047 LMCD=10.364286m CMCD=156.02522p
* path D upstream   UT-26-0426: fs 126.291 kHz, Q 21.60
.param C0DU=967.08p RMDU=387.275 LMDU=10.543171m CMDU=150.63517p
* path D downstream UT-26-0418: fs 126.460 kHz, Q 19.96
.param C0DD=958.02p RMDD=404.202 LMDD=10.153652m CMDD=155.99602p
*
* ---- burst, 4 cycles at 125 kHz, 100 ns edges (one ideal source, the
*      output resistance of each U4 channel is inside its subcircuit)
VDRV src 0 PWL(
+ 0 0 0.1u 12 4u 12 4.1u -12
+ 8u -12 8.1u 12 12u 12 12.1u -12
+ 16u -12 16.1u 12 20u 12 20.1u -12
+ 24u -12 24.1u 12 28u 12 28.1u -12
+ 32u -12 32.1u 0 )
*
* ---- one firing: channel and transducer 1 transmit, 2 receive
* drv = burst, rx = receiver node across R17
.subckt FIRING drv rx PARAMS: H1=100p Q1=1n S1=400 M1=9m N1=170p H2=100p Q2=1n S2=400 M2=9m N2=170p KH=0.1
* transmitting channel (U5A closed, U5B open)
RDRVT drv t1 {RDRV}
R14T  t1 t2 {R14}
C21T  t2 t3 {C21}
RU5AT t3 tcl {RONT}
CU5BT tcl t5 {COFFR}
C22T  t5 t6 {C22}
R17T  t6 0 {R17}
CINT  t6 0 {CIN}
CCLT  tcl 0 {CCL}
R9T   tcl tj {R9}
CHART tj 0 {H1}
* transmitting transducer
C0T   tj 0 {Q1}
RMT   tj tm1 {S1}
LMT   tm1 tm2 {M1}
CMT   tm2 tm3 {N1}
VSEN  tm3 0 0
* receiving channel (U5A open, U5B closed, U4 held low)
RDRVR 0 r1 {RDRV}
R14R  r1 r2 {R14}
C21R  r2 r3 {C21}
CU5AR r3 rcl {COFFT}
RU5BR rcl r5 {RONR}
C22R  r5 rx {C22}
R17R  rx 0 {R17}
CINR  rx 0 {CIN}
CCLR  rcl 0 {CCL}
R9R   rcl rj {R9}
CHARR rj 0 {H2}
* receiving transducer, received force in the motional arm
C0R   rj 0 {Q2}
RMR   rj rm1 {S2}
LMR   rm1 rm2 {M2}
CMR   rm2 rm3 {N2}
HHOP  rm3 0 VSEN {KH}
* bleeds so every node has a DC path
RB1 t3 0 1G
RB2 t5 0 1G
RB3 tm2 0 1G
RB4 r3 0 1G
RB5 r5 0 1G
RB6 rm2 0 1G
RB7 tcl 0 1G
RB8 rcl 0 1G
.ends FIRING
*
* ---- dT from the two records, 1 V = 1 ns
.subckt DTCALC up dn out
EU ue 0 up 0 1000
ED de 0 dn 0 1000
CU ue u1 1n
VU u1 0 0
CD de d1 1n
VD d1 0 0
* integrators, 1 nF each
BN 0 n1 I=V(ue)*I(VD)
CN n1 0 1n
RN n1 0 1G
BD 0 n2 I=1000*I(VU)*I(VD)
CDD n2 0 1n
RD n2 0 1G
BO out 0 V=-1000*V(n1)/(V(n2)+1e-3)
RO out 0 1k
.ends DTCALC
*
* ---- path A
XAup src rx_a_up FIRING H1={CHAD} Q1={C0AD} S1={RMAD} M1={LMAD} N1={CMAD}
+ H2={CHAU} Q2={C0AU} S2={RMAU} M2={LMAU} N2={CMAU} KH={KHA}
XAdn src rx_a_dn FIRING H1={CHAU} Q1={C0AU} S1={RMAU} M1={LMAU} N1={CMAU}
+ H2={CHAD} Q2={C0AD} S2={RMAD} M2={LMAD} N2={CMAD} KH={KHA}
XDTA rx_a_up rx_a_dn dt_a DTCALC
* ---- path B
XBup src rx_b_up FIRING H1={CHBD} Q1={C0BD} S1={RMBD} M1={LMBD} N1={CMBD}
+ H2={CHBU} Q2={C0BU} S2={RMBU} M2={LMBU} N2={CMBU} KH={KHB}
XBdn src rx_b_dn FIRING H1={CHBU} Q1={C0BU} S1={RMBU} M1={LMBU} N1={CMBU}
+ H2={CHBD} Q2={C0BD} S2={RMBD} M2={LMBD} N2={CMBD} KH={KHB}
XDTB rx_b_up rx_b_dn dt_b DTCALC
* ---- path C
XCup src rx_c_up FIRING H1={CHCD} Q1={C0CD} S1={RMCD} M1={LMCD} N1={CMCD}
+ H2={CHCU} Q2={C0CU} S2={RMCU} M2={LMCU} N2={CMCU} KH={KHC}
XCdn src rx_c_dn FIRING H1={CHCU} Q1={C0CU} S1={RMCU} M1={LMCU} N1={CMCU}
+ H2={CHCD} Q2={C0CD} S2={RMCD} M2={LMCD} N2={CMCD} KH={KHC}
XDTC rx_c_up rx_c_dn dt_c DTCALC
* ---- path D
XDup src rx_d_up FIRING H1={CHDD} Q1={C0DD} S1={RMDD} M1={LMDD} N1={CMDD}
+ H2={CHDU} Q2={C0DU} S2={RMDU} M2={LMDU} N2={CMDU} KH={KHD}
XDdn src rx_d_dn FIRING H1={CHDU} Q1={C0DU} S1={RMDU} M1={LMDU} N1={CMDU}
+ H2={CHDD} Q2={C0DD} S2={RMDD} M2={LMDD} N2={CMDD} KH={KHD}
XDTD rx_d_up rx_d_dn dt_d DTCALC
*
.tran 20n 440u 0 20n
.options reltol=1e-5
.meas tran DT_A_NS FIND V(dt_a) AT=400u
.meas tran DT_B_NS FIND V(dt_b) AT=400u
.meas tran DT_C_NS FIND V(dt_c) AT=400u
.meas tran DT_D_NS FIND V(dt_d) AT=400u
.meas tran RXPK_A_UP MAX V(rx_a_up)
.meas tran RXPK_A_DN MAX V(rx_a_dn)
.meas tran RXPK_B_UP MAX V(rx_b_up)
.meas tran RXPK_B_DN MAX V(rx_b_dn)
.meas tran RXPK_C_UP MAX V(rx_c_up)
.meas tran RXPK_C_DN MAX V(rx_c_dn)
.meas tran RXPK_D_UP MAX V(rx_d_up)
.meas tran RXPK_D_DN MAX V(rx_d_dn)
* ---- expected from the workbook solver
* path A: dT -1.04 ns, peak 654 uV up, 654 uV dn (larger of the two polarities)
* path B: dT -1.17 ns, peak 418 uV up, 418 uV dn (larger of the two polarities)
* path C: dT -0.23 ns, peak 426 uV up, 426 uV dn (larger of the two polarities)
* path D: dT -0.73 ns, peak 616 uV up, 616 uV dn (larger of the two polarities)
.end
```

## spice/UFX4\_SN0001\_buildB\_m40C.cir

[Open the file](output/spice/UFX4_SN0001_buildB_m40C.cir) · CIR file, 7 KB

```
* UFX4 FRONT END, SERIAL 0001, RELEASED BUILD B, -40 C, ALL FOUR PATHS BOTH WAYS
* File UFX4_SN0001_buildB_m40C.cir. One of five, one file per temperature.
* Runs as it stands in LTspice or ngspice. No other file is needed.
*   LTspice: open and run, results are in the SPICE error log (Ctrl+L).
*   ngspice: ngspice -b UFX4_SN0001_buildB_m40C.cir
*
* Build B:  R14 = 820 ohm   C21 = 10 nF C0G   R17 = 820 ohm   C22 = 15 nF C0G
* Refs per DWG-4471 sheet 3. Harness per sheet 7 at 110 pF/m.
* Transducers fitted to LR-2611-07 sweeps at this temperature, with the
* 190 pF of uncompensated RG-178 test lead taken off C0.
*
* NODES FOR THE 4.6 CORRELATOR (volts across R17, node RX of each channel)
*   rx_a_up  path A, downstream unit transmits, upstream unit receives (t_up)
*   rx_a_dn  path A, upstream unit transmits, downstream unit receives (t_dn)
*   and the same for b, c, d.
* Time of flight is left out (same both ways at zero flow), so each arrival
* starts at t=0. dT = t_up - t_dn is then the whole zero error.
*
* dt_a .. dt_d are the same dT worked out inside the deck, 1 V = 1 ns. They
* use the first-order form of the correlation peak,
*   dT = -INT(up * dn') / INT(up' * dn'),
* good to better than 0.01 ns at these sizes. Read them at 400 us.
*
* LTspice users exporting records: add the line  .options plotwinsize=0
* so that the waveforms are not compressed. ngspice does not know that option.
*
* ---- build values, every channel
.param R14=820 C21=10n R17=820 C22=15n
* ---- fixed parts. Switch resistance is the typical value at -40 C
.param RDRV=4 RONT=12.4000 RONR=34.8000 COFFT=12p COFFR=8p
.param CIN=68p CCL=330p R9=68
* ---- acoustic transfer, received force per motional ampere, 100 psig
*      (FL-26-118 section 6, power-law fit carried down from 150 psig)
.param KHA=0.1947 KHB=0.1270 KHC=0.1286 KHD=0.1885
* ---- harness capacitance
.param CHAU=99p CHAD=264p
.param CHBU=121p CHBD=286p
.param CHCU=143p CHCD=308p
.param CHDU=165p CHDD=330p
* ---- transducers
* path A upstream   UT-26-0413: fs 126.074 kHz, Q 23.77
.param C0AU=872.75p RMAU=370.536 LMAU=11.117035m CMAU=143.35032p
* path A downstream UT-26-0429: fs 126.670 kHz, Q 22.40
.param C0AD=905.03p RMAD=388.092 LMAD=10.923451m CMAD=144.52070p
* path B upstream   UT-26-0415: fs 126.692 kHz, Q 24.72
.param C0BU=888.67p RMBU=356.415 LMBU=11.068820m CMBU=142.57333p
* path B downstream UT-26-0422: fs 127.177 kHz, Q 21.31
.param C0BD=912.96p RMBD=404.790 LMBD=10.796174m CMBD=145.06291p
* path C upstream   UT-26-0416: fs 126.224 kHz, Q 21.59
.param C0CU=929.17p RMCU=397.695 LMCU=10.826246m CMCU=146.85209p
* path C downstream UT-26-0421: fs 125.714 kHz, Q 24.32
.param C0CD=880.73p RMCD=365.136 LMCD=11.242085m CMCD=142.56980p
* path D upstream   UT-26-0426: fs 126.814 kHz, Q 25.13
.param C0DU=864.46p RMDU=362.573 LMDU=11.436665m CMDU=137.72324p
* path D downstream UT-26-0418: fs 127.234 kHz, Q 23.23
.param C0DD=856.44p RMDD=378.281 LMDD=10.991634m CMDD=142.35524p
*
* ---- burst, 4 cycles at 125 kHz, 100 ns edges (one ideal source, the
*      output resistance of each U4 channel is inside its subcircuit)
VDRV src 0 PWL(
+ 0 0 0.1u 12 4u 12 4.1u -12
+ 8u -12 8.1u 12 12u 12 12.1u -12
+ 16u -12 16.1u 12 20u 12 20.1u -12
+ 24u -12 24.1u 12 28u 12 28.1u -12
+ 32u -12 32.1u 0 )
*
* ---- one firing: channel and transducer 1 transmit, 2 receive
* drv = burst, rx = receiver node across R17
.subckt FIRING drv rx PARAMS: H1=100p Q1=1n S1=400 M1=9m N1=170p H2=100p Q2=1n S2=400 M2=9m N2=170p KH=0.1
* transmitting channel (U5A closed, U5B open)
RDRVT drv t1 {RDRV}
R14T  t1 t2 {R14}
C21T  t2 t3 {C21}
RU5AT t3 tcl {RONT}
CU5BT tcl t5 {COFFR}
C22T  t5 t6 {C22}
R17T  t6 0 {R17}
CINT  t6 0 {CIN}
CCLT  tcl 0 {CCL}
R9T   tcl tj {R9}
CHART tj 0 {H1}
* transmitting transducer
C0T   tj 0 {Q1}
RMT   tj tm1 {S1}
LMT   tm1 tm2 {M1}
CMT   tm2 tm3 {N1}
VSEN  tm3 0 0
* receiving channel (U5A open, U5B closed, U4 held low)
RDRVR 0 r1 {RDRV}
R14R  r1 r2 {R14}
C21R  r2 r3 {C21}
CU5AR r3 rcl {COFFT}
RU5BR rcl r5 {RONR}
C22R  r5 rx {C22}
R17R  rx 0 {R17}
CINR  rx 0 {CIN}
CCLR  rcl 0 {CCL}
R9R   rcl rj {R9}
CHARR rj 0 {H2}
* receiving transducer, received force in the motional arm
C0R   rj 0 {Q2}
RMR   rj rm1 {S2}
LMR   rm1 rm2 {M2}
CMR   rm2 rm3 {N2}
HHOP  rm3 0 VSEN {KH}
* bleeds so every node has a DC path
RB1 t3 0 1G
RB2 t5 0 1G
RB3 tm2 0 1G
RB4 r3 0 1G
RB5 r5 0 1G
RB6 rm2 0 1G
RB7 tcl 0 1G
RB8 rcl 0 1G
.ends FIRING
*
* ---- dT from the two records, 1 V = 1 ns
.subckt DTCALC up dn out
EU ue 0 up 0 1000
ED de 0 dn 0 1000
CU ue u1 1n
VU u1 0 0
CD de d1 1n
VD d1 0 0
* integrators, 1 nF each
BN 0 n1 I=V(ue)*I(VD)
CN n1 0 1n
RN n1 0 1G
BD 0 n2 I=1000*I(VU)*I(VD)
CDD n2 0 1n
RD n2 0 1G
BO out 0 V=-1000*V(n1)/(V(n2)+1e-3)
RO out 0 1k
.ends DTCALC
*
* ---- path A
XAup src rx_a_up FIRING H1={CHAD} Q1={C0AD} S1={RMAD} M1={LMAD} N1={CMAD}
+ H2={CHAU} Q2={C0AU} S2={RMAU} M2={LMAU} N2={CMAU} KH={KHA}
XAdn src rx_a_dn FIRING H1={CHAU} Q1={C0AU} S1={RMAU} M1={LMAU} N1={CMAU}
+ H2={CHAD} Q2={C0AD} S2={RMAD} M2={LMAD} N2={CMAD} KH={KHA}
XDTA rx_a_up rx_a_dn dt_a DTCALC
* ---- path B
XBup src rx_b_up FIRING H1={CHBD} Q1={C0BD} S1={RMBD} M1={LMBD} N1={CMBD}
+ H2={CHBU} Q2={C0BU} S2={RMBU} M2={LMBU} N2={CMBU} KH={KHB}
XBdn src rx_b_dn FIRING H1={CHBU} Q1={C0BU} S1={RMBU} M1={LMBU} N1={CMBU}
+ H2={CHBD} Q2={C0BD} S2={RMBD} M2={LMBD} N2={CMBD} KH={KHB}
XDTB rx_b_up rx_b_dn dt_b DTCALC
* ---- path C
XCup src rx_c_up FIRING H1={CHCD} Q1={C0CD} S1={RMCD} M1={LMCD} N1={CMCD}
+ H2={CHCU} Q2={C0CU} S2={RMCU} M2={LMCU} N2={CMCU} KH={KHC}
XCdn src rx_c_dn FIRING H1={CHCU} Q1={C0CU} S1={RMCU} M1={LMCU} N1={CMCU}
+ H2={CHCD} Q2={C0CD} S2={RMCD} M2={LMCD} N2={CMCD} KH={KHC}
XDTC rx_c_up rx_c_dn dt_c DTCALC
* ---- path D
XDup src rx_d_up FIRING H1={CHDD} Q1={C0DD} S1={RMDD} M1={LMDD} N1={CMDD}
+ H2={CHDU} Q2={C0DU} S2={RMDU} M2={LMDU} N2={CMDU} KH={KHD}
XDdn src rx_d_dn FIRING H1={CHDU} Q1={C0DU} S1={RMDU} M1={LMDU} N1={CMDU}
+ H2={CHDD} Q2={C0DD} S2={RMDD} M2={LMDD} N2={CMDD} KH={KHD}
XDTD rx_d_up rx_d_dn dt_d DTCALC
*
.tran 20n 440u 0 20n
.options reltol=1e-5
.meas tran DT_A_NS FIND V(dt_a) AT=400u
.meas tran DT_B_NS FIND V(dt_b) AT=400u
.meas tran DT_C_NS FIND V(dt_c) AT=400u
.meas tran DT_D_NS FIND V(dt_d) AT=400u
.meas tran RXPK_A_UP MAX V(rx_a_up)
.meas tran RXPK_A_DN MAX V(rx_a_dn)
.meas tran RXPK_B_UP MAX V(rx_b_up)
.meas tran RXPK_B_DN MAX V(rx_b_dn)
.meas tran RXPK_C_UP MAX V(rx_c_up)
.meas tran RXPK_C_DN MAX V(rx_c_dn)
.meas tran RXPK_D_UP MAX V(rx_d_up)
.meas tran RXPK_D_DN MAX V(rx_d_dn)
* ---- expected from the workbook solver
* path A: dT -1.00 ns, peak 649 uV up, 649 uV dn (larger of the two polarities)
* path B: dT -1.08 ns, peak 415 uV up, 414 uV dn (larger of the two polarities)
* path C: dT -0.15 ns, peak 423 uV up, 423 uV dn (larger of the two polarities)
* path D: dT -0.72 ns, peak 609 uV up, 608 uV dn (larger of the two polarities)
.end
```

## spice/UFX4\_SN0001\_buildB\_p20C.cir

[Open the file](output/spice/UFX4_SN0001_buildB_p20C.cir) · CIR file, 7 KB

```
* UFX4 FRONT END, SERIAL 0001, RELEASED BUILD B, +20 C, ALL FOUR PATHS BOTH WAYS
* File UFX4_SN0001_buildB_p20C.cir. One of five, one file per temperature.
* Runs as it stands in LTspice or ngspice. No other file is needed.
*   LTspice: open and run, results are in the SPICE error log (Ctrl+L).
*   ngspice: ngspice -b UFX4_SN0001_buildB_p20C.cir
*
* Build B:  R14 = 820 ohm   C21 = 10 nF C0G   R17 = 820 ohm   C22 = 15 nF C0G
* Refs per DWG-4471 sheet 3. Harness per sheet 7 at 110 pF/m.
* Transducers fitted to LR-2611-07 sweeps at this temperature, with the
* 190 pF of uncompensated RG-178 test lead taken off C0.
*
* NODES FOR THE 4.6 CORRELATOR (volts across R17, node RX of each channel)
*   rx_a_up  path A, downstream unit transmits, upstream unit receives (t_up)
*   rx_a_dn  path A, upstream unit transmits, downstream unit receives (t_dn)
*   and the same for b, c, d.
* Time of flight is left out (same both ways at zero flow), so each arrival
* starts at t=0. dT = t_up - t_dn is then the whole zero error.
*
* dt_a .. dt_d are the same dT worked out inside the deck, 1 V = 1 ns. They
* use the first-order form of the correlation peak,
*   dT = -INT(up * dn') / INT(up' * dn'),
* good to better than 0.01 ns at these sizes. Read them at 400 us.
*
* LTspice users exporting records: add the line  .options plotwinsize=0
* so that the waveforms are not compressed. ngspice does not know that option.
*
* ---- build values, every channel
.param R14=820 C21=10n R17=820 C22=15n
* ---- fixed parts. Switch resistance is the typical value at +20 C
.param RDRV=4 RONT=15.7231 RONR=44.2154 COFFT=12p COFFR=8p
.param CIN=68p CCL=330p R9=68
* ---- acoustic transfer, received force per motional ampere, 100 psig
*      (FL-26-118 section 6, power-law fit carried down from 150 psig)
.param KHA=0.1947 KHB=0.1270 KHC=0.1286 KHD=0.1885
* ---- harness capacitance
.param CHAU=99p CHAD=264p
.param CHBU=121p CHBD=286p
.param CHCU=143p CHCD=308p
.param CHDU=165p CHDD=330p
* ---- transducers
* path A upstream   UT-26-0413: fs 125.061 kHz, Q 17.40
.param C0AU=1080.05p RMAU=421.036 LMAU=9.322896m CMAU=173.71932p
* path A downstream UT-26-0429: fs 125.101 kHz, Q 16.41
.param C0AD=1120.11p RMAD=440.963 LMAD=9.203577m CMAD=175.85672p
* path B upstream   UT-26-0415: fs 125.481 kHz, Q 18.09
.param C0BU=1099.98p RMBU=405.215 LMBU=9.299296m CMBU=172.99422p
* path B downstream UT-26-0422: fs 125.399 kHz, Q 15.60
.param C0BD=1129.80p RMBD=460.044 LMBD=9.108897m CMBD=176.84166p
* path C upstream   UT-26-0416: fs 124.549 kHz, Q 15.80
.param C0CU=1149.63p RMCU=452.139 LMCU=9.127881m CMCU=178.89047p
* path C downstream UT-26-0421: fs 124.599 kHz, Q 17.80
.param C0CD=1090.22p RMCD=414.917 LMCD=9.434151m CMCD=172.94415p
* path D upstream   UT-26-0426: fs 125.780 kHz, Q 18.40
.param C0DU=1069.97p RMDU=412.060 LMDU=9.591867m CMDU=166.92282p
* path D downstream UT-26-0418: fs 125.711 kHz, Q 17.01
.param C0DD=1060.13p RMDD=429.915 LMDD=9.256101m CMDD=173.16810p
*
* ---- burst, 4 cycles at 125 kHz, 100 ns edges (one ideal source, the
*      output resistance of each U4 channel is inside its subcircuit)
VDRV src 0 PWL(
+ 0 0 0.1u 12 4u 12 4.1u -12
+ 8u -12 8.1u 12 12u 12 12.1u -12
+ 16u -12 16.1u 12 20u 12 20.1u -12
+ 24u -12 24.1u 12 28u 12 28.1u -12
+ 32u -12 32.1u 0 )
*
* ---- one firing: channel and transducer 1 transmit, 2 receive
* drv = burst, rx = receiver node across R17
.subckt FIRING drv rx PARAMS: H1=100p Q1=1n S1=400 M1=9m N1=170p H2=100p Q2=1n S2=400 M2=9m N2=170p KH=0.1
* transmitting channel (U5A closed, U5B open)
RDRVT drv t1 {RDRV}
R14T  t1 t2 {R14}
C21T  t2 t3 {C21}
RU5AT t3 tcl {RONT}
CU5BT tcl t5 {COFFR}
C22T  t5 t6 {C22}
R17T  t6 0 {R17}
CINT  t6 0 {CIN}
CCLT  tcl 0 {CCL}
R9T   tcl tj {R9}
CHART tj 0 {H1}
* transmitting transducer
C0T   tj 0 {Q1}
RMT   tj tm1 {S1}
LMT   tm1 tm2 {M1}
CMT   tm2 tm3 {N1}
VSEN  tm3 0 0
* receiving channel (U5A open, U5B closed, U4 held low)
RDRVR 0 r1 {RDRV}
R14R  r1 r2 {R14}
C21R  r2 r3 {C21}
CU5AR r3 rcl {COFFT}
RU5BR rcl r5 {RONR}
C22R  r5 rx {C22}
R17R  rx 0 {R17}
CINR  rx 0 {CIN}
CCLR  rcl 0 {CCL}
R9R   rcl rj {R9}
CHARR rj 0 {H2}
* receiving transducer, received force in the motional arm
C0R   rj 0 {Q2}
RMR   rj rm1 {S2}
LMR   rm1 rm2 {M2}
CMR   rm2 rm3 {N2}
HHOP  rm3 0 VSEN {KH}
* bleeds so every node has a DC path
RB1 t3 0 1G
RB2 t5 0 1G
RB3 tm2 0 1G
RB4 r3 0 1G
RB5 r5 0 1G
RB6 rm2 0 1G
RB7 tcl 0 1G
RB8 rcl 0 1G
.ends FIRING
*
* ---- dT from the two records, 1 V = 1 ns
.subckt DTCALC up dn out
EU ue 0 up 0 1000
ED de 0 dn 0 1000
CU ue u1 1n
VU u1 0 0
CD de d1 1n
VD d1 0 0
* integrators, 1 nF each
BN 0 n1 I=V(ue)*I(VD)
CN n1 0 1n
RN n1 0 1G
BD 0 n2 I=1000*I(VU)*I(VD)
CDD n2 0 1n
RD n2 0 1G
BO out 0 V=-1000*V(n1)/(V(n2)+1e-3)
RO out 0 1k
.ends DTCALC
*
* ---- path A
XAup src rx_a_up FIRING H1={CHAD} Q1={C0AD} S1={RMAD} M1={LMAD} N1={CMAD}
+ H2={CHAU} Q2={C0AU} S2={RMAU} M2={LMAU} N2={CMAU} KH={KHA}
XAdn src rx_a_dn FIRING H1={CHAU} Q1={C0AU} S1={RMAU} M1={LMAU} N1={CMAU}
+ H2={CHAD} Q2={C0AD} S2={RMAD} M2={LMAD} N2={CMAD} KH={KHA}
XDTA rx_a_up rx_a_dn dt_a DTCALC
* ---- path B
XBup src rx_b_up FIRING H1={CHBD} Q1={C0BD} S1={RMBD} M1={LMBD} N1={CMBD}
+ H2={CHBU} Q2={C0BU} S2={RMBU} M2={LMBU} N2={CMBU} KH={KHB}
XBdn src rx_b_dn FIRING H1={CHBU} Q1={C0BU} S1={RMBU} M1={LMBU} N1={CMBU}
+ H2={CHBD} Q2={C0BD} S2={RMBD} M2={LMBD} N2={CMBD} KH={KHB}
XDTB rx_b_up rx_b_dn dt_b DTCALC
* ---- path C
XCup src rx_c_up FIRING H1={CHCD} Q1={C0CD} S1={RMCD} M1={LMCD} N1={CMCD}
+ H2={CHCU} Q2={C0CU} S2={RMCU} M2={LMCU} N2={CMCU} KH={KHC}
XCdn src rx_c_dn FIRING H1={CHCU} Q1={C0CU} S1={RMCU} M1={LMCU} N1={CMCU}
+ H2={CHCD} Q2={C0CD} S2={RMCD} M2={LMCD} N2={CMCD} KH={KHC}
XDTC rx_c_up rx_c_dn dt_c DTCALC
* ---- path D
XDup src rx_d_up FIRING H1={CHDD} Q1={C0DD} S1={RMDD} M1={LMDD} N1={CMDD}
+ H2={CHDU} Q2={C0DU} S2={RMDU} M2={LMDU} N2={CMDU} KH={KHD}
XDdn src rx_d_dn FIRING H1={CHDU} Q1={C0DU} S1={RMDU} M1={LMDU} N1={CMDU}
+ H2={CHDD} Q2={C0DD} S2={RMDD} M2={LMDD} N2={CMDD} KH={KHD}
XDTD rx_d_up rx_d_dn dt_d DTCALC
*
.tran 20n 440u 0 20n
.options reltol=1e-5
.meas tran DT_A_NS FIND V(dt_a) AT=400u
.meas tran DT_B_NS FIND V(dt_b) AT=400u
.meas tran DT_C_NS FIND V(dt_c) AT=400u
.meas tran DT_D_NS FIND V(dt_d) AT=400u
.meas tran RXPK_A_UP MAX V(rx_a_up)
.meas tran RXPK_A_DN MAX V(rx_a_dn)
.meas tran RXPK_B_UP MAX V(rx_b_up)
.meas tran RXPK_B_DN MAX V(rx_b_dn)
.meas tran RXPK_C_UP MAX V(rx_c_up)
.meas tran RXPK_C_DN MAX V(rx_c_dn)
.meas tran RXPK_D_UP MAX V(rx_d_up)
.meas tran RXPK_D_DN MAX V(rx_d_dn)
* ---- expected from the workbook solver
* path A: dT -1.09 ns, peak 663 uV up, 662 uV dn (larger of the two polarities)
* path B: dT -1.25 ns, peak 424 uV up, 424 uV dn (larger of the two polarities)
* path C: dT -0.27 ns, peak 430 uV up, 430 uV dn (larger of the two polarities)
* path D: dT -0.74 ns, peak 624 uV up, 623 uV dn (larger of the two polarities)
.end
```

## spice/UFX4\_SN0001\_buildB\_p40C.cir

[Open the file](output/spice/UFX4_SN0001_buildB_p40C.cir) · CIR file, 7 KB

```
* UFX4 FRONT END, SERIAL 0001, RELEASED BUILD B, +40 C, ALL FOUR PATHS BOTH WAYS
* File UFX4_SN0001_buildB_p40C.cir. One of five, one file per temperature.
* Runs as it stands in LTspice or ngspice. No other file is needed.
*   LTspice: open and run, results are in the SPICE error log (Ctrl+L).
*   ngspice: ngspice -b UFX4_SN0001_buildB_p40C.cir
*
* Build B:  R14 = 820 ohm   C21 = 10 nF C0G   R17 = 820 ohm   C22 = 15 nF C0G
* Refs per DWG-4471 sheet 3. Harness per sheet 7 at 110 pF/m.
* Transducers fitted to LR-2611-07 sweeps at this temperature, with the
* 190 pF of uncompensated RG-178 test lead taken off C0.
*
* NODES FOR THE 4.6 CORRELATOR (volts across R17, node RX of each channel)
*   rx_a_up  path A, downstream unit transmits, upstream unit receives (t_up)
*   rx_a_dn  path A, upstream unit transmits, downstream unit receives (t_dn)
*   and the same for b, c, d.
* Time of flight is left out (same both ways at zero flow), so each arrival
* starts at t=0. dT = t_up - t_dn is then the whole zero error.
*
* dt_a .. dt_d are the same dT worked out inside the deck, 1 V = 1 ns. They
* use the first-order form of the correlation peak,
*   dT = -INT(up * dn') / INT(up' * dn'),
* good to better than 0.01 ns at these sizes. Read them at 400 us.
*
* LTspice users exporting records: add the line  .options plotwinsize=0
* so that the waveforms are not compressed. ngspice does not know that option.
*
* ---- build values, every channel
.param R14=820 C21=10n R17=820 C22=15n
* ---- fixed parts. Switch resistance is the typical value at +40 C
.param RDRV=4 RONT=16.8500 RONR=47.3750 COFFT=12p COFFR=8p
.param CIN=68p CCL=330p R9=68
* ---- acoustic transfer, received force per motional ampere, 100 psig
*      (FL-26-118 section 6, power-law fit carried down from 150 psig)
.param KHA=0.1947 KHB=0.1270 KHC=0.1286 KHD=0.1885
* ---- harness capacitance
.param CHAU=99p CHAD=264p
.param CHBU=121p CHBD=286p
.param CHCU=143p CHCD=308p
.param CHDU=165p CHDD=330p
* ---- transducers
* path A upstream   UT-26-0413: fs 124.702 kHz, Q 15.55
.param C0AU=1149.09p RMAU=437.864 LMAU=8.690835m CMAU=187.42816p
* path A downstream UT-26-0429: fs 124.596 kHz, Q 14.66
.param C0AD=1191.52p RMAD=458.747 LMAD=8.591627m CMAD=189.91256p
* path B upstream   UT-26-0415: fs 125.086 kHz, Q 16.18
.param C0BU=1170.31p RMBU=421.349 LMBU=8.671853m CMBU=186.68464p
* path B downstream UT-26-0422: fs 124.798 kHz, Q 13.94
.param C0BD=1202.26p RMBD=478.498 LMBD=8.505966m CMBD=191.20730p
* path C upstream   UT-26-0416: fs 123.998 kHz, Q 14.13
.param C0CU=1223.87p RMCU=470.039 LMCU=8.526098m CMCU=193.22478p
* path C downstream UT-26-0421: fs 124.228 kHz, Q 15.92
.param C0CD=1159.90p RMCD=431.540 LMCD=8.800577m CMCD=186.50352p
* path D upstream   UT-26-0426: fs 125.447 kHz, Q 16.45
.param C0DU=1138.33p RMDU=428.548 LMDU=8.946316m CMDU=179.91924p
* path D downstream UT-26-0418: fs 125.224 kHz, Q 15.21
.param C0DD=1127.82p RMDD=447.012 LMDD=8.639569m CMDD=186.97107p
*
* ---- burst, 4 cycles at 125 kHz, 100 ns edges (one ideal source, the
*      output resistance of each U4 channel is inside its subcircuit)
VDRV src 0 PWL(
+ 0 0 0.1u 12 4u 12 4.1u -12
+ 8u -12 8.1u 12 12u 12 12.1u -12
+ 16u -12 16.1u 12 20u 12 20.1u -12
+ 24u -12 24.1u 12 28u 12 28.1u -12
+ 32u -12 32.1u 0 )
*
* ---- one firing: channel and transducer 1 transmit, 2 receive
* drv = burst, rx = receiver node across R17
.subckt FIRING drv rx PARAMS: H1=100p Q1=1n S1=400 M1=9m N1=170p H2=100p Q2=1n S2=400 M2=9m N2=170p KH=0.1
* transmitting channel (U5A closed, U5B open)
RDRVT drv t1 {RDRV}
R14T  t1 t2 {R14}
C21T  t2 t3 {C21}
RU5AT t3 tcl {RONT}
CU5BT tcl t5 {COFFR}
C22T  t5 t6 {C22}
R17T  t6 0 {R17}
CINT  t6 0 {CIN}
CCLT  tcl 0 {CCL}
R9T   tcl tj {R9}
CHART tj 0 {H1}
* transmitting transducer
C0T   tj 0 {Q1}
RMT   tj tm1 {S1}
LMT   tm1 tm2 {M1}
CMT   tm2 tm3 {N1}
VSEN  tm3 0 0
* receiving channel (U5A open, U5B closed, U4 held low)
RDRVR 0 r1 {RDRV}
R14R  r1 r2 {R14}
C21R  r2 r3 {C21}
CU5AR r3 rcl {COFFT}
RU5BR rcl r5 {RONR}
C22R  r5 rx {C22}
R17R  rx 0 {R17}
CINR  rx 0 {CIN}
CCLR  rcl 0 {CCL}
R9R   rcl rj {R9}
CHARR rj 0 {H2}
* receiving transducer, received force in the motional arm
C0R   rj 0 {Q2}
RMR   rj rm1 {S2}
LMR   rm1 rm2 {M2}
CMR   rm2 rm3 {N2}
HHOP  rm3 0 VSEN {KH}
* bleeds so every node has a DC path
RB1 t3 0 1G
RB2 t5 0 1G
RB3 tm2 0 1G
RB4 r3 0 1G
RB5 r5 0 1G
RB6 rm2 0 1G
RB7 tcl 0 1G
RB8 rcl 0 1G
.ends FIRING
*
* ---- dT from the two records, 1 V = 1 ns
.subckt DTCALC up dn out
EU ue 0 up 0 1000
ED de 0 dn 0 1000
CU ue u1 1n
VU u1 0 0
CD de d1 1n
VD d1 0 0
* integrators, 1 nF each
BN 0 n1 I=V(ue)*I(VD)
CN n1 0 1n
RN n1 0 1G
BD 0 n2 I=1000*I(VU)*I(VD)
CDD n2 0 1n
RD n2 0 1G
BO out 0 V=-1000*V(n1)/(V(n2)+1e-3)
RO out 0 1k
.ends DTCALC
*
* ---- path A
XAup src rx_a_up FIRING H1={CHAD} Q1={C0AD} S1={RMAD} M1={LMAD} N1={CMAD}
+ H2={CHAU} Q2={C0AU} S2={RMAU} M2={LMAU} N2={CMAU} KH={KHA}
XAdn src rx_a_dn FIRING H1={CHAU} Q1={C0AU} S1={RMAU} M1={LMAU} N1={CMAU}
+ H2={CHAD} Q2={C0AD} S2={RMAD} M2={LMAD} N2={CMAD} KH={KHA}
XDTA rx_a_up rx_a_dn dt_a DTCALC
* ---- path B
XBup src rx_b_up FIRING H1={CHBD} Q1={C0BD} S1={RMBD} M1={LMBD} N1={CMBD}
+ H2={CHBU} Q2={C0BU} S2={RMBU} M2={LMBU} N2={CMBU} KH={KHB}
XBdn src rx_b_dn FIRING H1={CHBU} Q1={C0BU} S1={RMBU} M1={LMBU} N1={CMBU}
+ H2={CHBD} Q2={C0BD} S2={RMBD} M2={LMBD} N2={CMBD} KH={KHB}
XDTB rx_b_up rx_b_dn dt_b DTCALC
* ---- path C
XCup src rx_c_up FIRING H1={CHCD} Q1={C0CD} S1={RMCD} M1={LMCD} N1={CMCD}
+ H2={CHCU} Q2={C0CU} S2={RMCU} M2={LMCU} N2={CMCU} KH={KHC}
XCdn src rx_c_dn FIRING H1={CHCU} Q1={C0CU} S1={RMCU} M1={LMCU} N1={CMCU}
+ H2={CHCD} Q2={C0CD} S2={RMCD} M2={LMCD} N2={CMCD} KH={KHC}
XDTC rx_c_up rx_c_dn dt_c DTCALC
* ---- path D
XDup src rx_d_up FIRING H1={CHDD} Q1={C0DD} S1={RMDD} M1={LMDD} N1={CMDD}
+ H2={CHDU} Q2={C0DU} S2={RMDU} M2={LMDU} N2={CMDU} KH={KHD}
XDdn src rx_d_dn FIRING H1={CHDU} Q1={C0DU} S1={RMDU} M1={LMDU} N1={CMDU}
+ H2={CHDD} Q2={C0DD} S2={RMDD} M2={LMDD} N2={CMDD} KH={KHD}
XDTD rx_d_up rx_d_dn dt_d DTCALC
*
.tran 20n 440u 0 20n
.options reltol=1e-5
.meas tran DT_A_NS FIND V(dt_a) AT=400u
.meas tran DT_B_NS FIND V(dt_b) AT=400u
.meas tran DT_C_NS FIND V(dt_c) AT=400u
.meas tran DT_D_NS FIND V(dt_d) AT=400u
.meas tran RXPK_A_UP MAX V(rx_a_up)
.meas tran RXPK_A_DN MAX V(rx_a_dn)
.meas tran RXPK_B_UP MAX V(rx_b_up)
.meas tran RXPK_B_DN MAX V(rx_b_dn)
.meas tran RXPK_C_UP MAX V(rx_c_up)
.meas tran RXPK_C_DN MAX V(rx_c_dn)
.meas tran RXPK_D_UP MAX V(rx_d_up)
.meas tran RXPK_D_DN MAX V(rx_d_dn)
* ---- expected from the workbook solver
* path A: dT -1.12 ns, peak 671 uV up, 670 uV dn (larger of the two polarities)
* path B: dT -1.30 ns, peak 429 uV up, 429 uV dn (larger of the two polarities)
* path C: dT -0.26 ns, peak 435 uV up, 435 uV dn (larger of the two polarities)
* path D: dT -0.75 ns, peak 634 uV up, 634 uV dn (larger of the two polarities)
.end
```

## spice/UFX4\_SN0001\_buildB\_p60C.cir

[Open the file](output/spice/UFX4_SN0001_buildB_p60C.cir) · CIR file, 7 KB

```
* UFX4 FRONT END, SERIAL 0001, RELEASED BUILD B, +60 C, ALL FOUR PATHS BOTH WAYS
* File UFX4_SN0001_buildB_p60C.cir. One of five, one file per temperature.
* Runs as it stands in LTspice or ngspice. No other file is needed.
*   LTspice: open and run, results are in the SPICE error log (Ctrl+L).
*   ngspice: ngspice -b UFX4_SN0001_buildB_p60C.cir
*
* Build B:  R14 = 820 ohm   C21 = 10 nF C0G   R17 = 820 ohm   C22 = 15 nF C0G
* Refs per DWG-4471 sheet 3. Harness per sheet 7 at 110 pF/m.
* Transducers fitted to LR-2611-07 sweeps at this temperature, with the
* 190 pF of uncompensated RG-178 test lead taken off C0.
*
* NODES FOR THE 4.6 CORRELATOR (volts across R17, node RX of each channel)
*   rx_a_up  path A, downstream unit transmits, upstream unit receives (t_up)
*   rx_a_dn  path A, upstream unit transmits, downstream unit receives (t_dn)
*   and the same for b, c, d.
* Time of flight is left out (same both ways at zero flow), so each arrival
* starts at t=0. dT = t_up - t_dn is then the whole zero error.
*
* dt_a .. dt_d are the same dT worked out inside the deck, 1 V = 1 ns. They
* use the first-order form of the correlation peak,
*   dT = -INT(up * dn') / INT(up' * dn'),
* good to better than 0.01 ns at these sizes. Read them at 400 us.
*
* LTspice users exporting records: add the line  .options plotwinsize=0
* so that the waveforms are not compressed. ngspice does not know that option.
*
* ---- build values, every channel
.param R14=820 C21=10n R17=820 C22=15n
* ---- fixed parts. Switch resistance is the typical value at +60 C
.param RDRV=4 RONT=17.9833 RONR=50.5417 COFFT=12p COFFR=8p
.param CIN=68p CCL=330p R9=68
* ---- acoustic transfer, received force per motional ampere, 100 psig
*      (FL-26-118 section 6, power-law fit carried down from 150 psig)
.param KHA=0.1947 KHB=0.1270 KHC=0.1286 KHD=0.1885
* ---- harness capacitance
.param CHAU=99p CHAD=264p
.param CHBU=121p CHBD=286p
.param CHCU=143p CHCD=308p
.param CHDU=165p CHDD=330p
* ---- transducers
* path A upstream   UT-26-0413: fs 124.335 kHz, Q 13.85
.param C0AU=1218.43p RMAU=454.553 LMAU=8.060893m CMAU=203.26824p
* path A downstream UT-26-0429: fs 124.103 kHz, Q 13.05
.param C0AD=1263.52p RMAD=476.233 LMAD=7.970454m CMAD=206.34423p
* path B upstream   UT-26-0415: fs 124.696 kHz, Q 14.41
.param C0BU=1240.63p RMBU=437.278 LMBU=8.044599m CMBU=202.50426p
* path B downstream UT-26-0422: fs 124.192 kHz, Q 12.42
.param C0BD=1274.70p RMBD=496.691 LMBD=7.905519m CMBD=207.74117p
* path C upstream   UT-26-0416: fs 123.435 kHz, Q 12.57
.param C0CU=1297.49p RMCU=488.126 LMCU=7.913906m CMCU=210.07512p
* path C downstream UT-26-0421: fs 123.857 kHz, Q 14.17
.param C0CD=1229.30p RMCD=448.261 LMCD=8.162714m CMCD=202.28643p
* path D upstream   UT-26-0426: fs 125.116 kHz, Q 14.64
.param C0DU=1206.91p RMDU=445.073 LMDU=8.290016m CMDU=195.19141p
* path D downstream UT-26-0418: fs 124.744 kHz, Q 13.54
.param C0DD=1195.84p RMDD=464.233 LMDD=8.018415m CMDD=203.00618p
*
* ---- burst, 4 cycles at 125 kHz, 100 ns edges (one ideal source, the
*      output resistance of each U4 channel is inside its subcircuit)
VDRV src 0 PWL(
+ 0 0 0.1u 12 4u 12 4.1u -12
+ 8u -12 8.1u 12 12u 12 12.1u -12
+ 16u -12 16.1u 12 20u 12 20.1u -12
+ 24u -12 24.1u 12 28u 12 28.1u -12
+ 32u -12 32.1u 0 )
*
* ---- one firing: channel and transducer 1 transmit, 2 receive
* drv = burst, rx = receiver node across R17
.subckt FIRING drv rx PARAMS: H1=100p Q1=1n S1=400 M1=9m N1=170p H2=100p Q2=1n S2=400 M2=9m N2=170p KH=0.1
* transmitting channel (U5A closed, U5B open)
RDRVT drv t1 {RDRV}
R14T  t1 t2 {R14}
C21T  t2 t3 {C21}
RU5AT t3 tcl {RONT}
CU5BT tcl t5 {COFFR}
C22T  t5 t6 {C22}
R17T  t6 0 {R17}
CINT  t6 0 {CIN}
CCLT  tcl 0 {CCL}
R9T   tcl tj {R9}
CHART tj 0 {H1}
* transmitting transducer
C0T   tj 0 {Q1}
RMT   tj tm1 {S1}
LMT   tm1 tm2 {M1}
CMT   tm2 tm3 {N1}
VSEN  tm3 0 0
* receiving channel (U5A open, U5B closed, U4 held low)
RDRVR 0 r1 {RDRV}
R14R  r1 r2 {R14}
C21R  r2 r3 {C21}
CU5AR r3 rcl {COFFT}
RU5BR rcl r5 {RONR}
C22R  r5 rx {C22}
R17R  rx 0 {R17}
CINR  rx 0 {CIN}
CCLR  rcl 0 {CCL}
R9R   rcl rj {R9}
CHARR rj 0 {H2}
* receiving transducer, received force in the motional arm
C0R   rj 0 {Q2}
RMR   rj rm1 {S2}
LMR   rm1 rm2 {M2}
CMR   rm2 rm3 {N2}
HHOP  rm3 0 VSEN {KH}
* bleeds so every node has a DC path
RB1 t3 0 1G
RB2 t5 0 1G
RB3 tm2 0 1G
RB4 r3 0 1G
RB5 r5 0 1G
RB6 rm2 0 1G
RB7 tcl 0 1G
RB8 rcl 0 1G
.ends FIRING
*
* ---- dT from the two records, 1 V = 1 ns
.subckt DTCALC up dn out
EU ue 0 up 0 1000
ED de 0 dn 0 1000
CU ue u1 1n
VU u1 0 0
CD de d1 1n
VD d1 0 0
* integrators, 1 nF each
BN 0 n1 I=V(ue)*I(VD)
CN n1 0 1n
RN n1 0 1G
BD 0 n2 I=1000*I(VU)*I(VD)
CDD n2 0 1n
RD n2 0 1G
BO out 0 V=-1000*V(n1)/(V(n2)+1e-3)
RO out 0 1k
.ends DTCALC
*
* ---- path A
XAup src rx_a_up FIRING H1={CHAD} Q1={C0AD} S1={RMAD} M1={LMAD} N1={CMAD}
+ H2={CHAU} Q2={C0AU} S2={RMAU} M2={LMAU} N2={CMAU} KH={KHA}
XAdn src rx_a_dn FIRING H1={CHAU} Q1={C0AU} S1={RMAU} M1={LMAU} N1={CMAU}
+ H2={CHAD} Q2={C0AD} S2={RMAD} M2={LMAD} N2={CMAD} KH={KHA}
XDTA rx_a_up rx_a_dn dt_a DTCALC
* ---- path B
XBup src rx_b_up FIRING H1={CHBD} Q1={C0BD} S1={RMBD} M1={LMBD} N1={CMBD}
+ H2={CHBU} Q2={C0BU} S2={RMBU} M2={LMBU} N2={CMBU} KH={KHB}
XBdn src rx_b_dn FIRING H1={CHBU} Q1={C0BU} S1={RMBU} M1={LMBU} N1={CMBU}
+ H2={CHBD} Q2={C0BD} S2={RMBD} M2={LMBD} N2={CMBD} KH={KHB}
XDTB rx_b_up rx_b_dn dt_b DTCALC
* ---- path C
XCup src rx_c_up FIRING H1={CHCD} Q1={C0CD} S1={RMCD} M1={LMCD} N1={CMCD}
+ H2={CHCU} Q2={C0CU} S2={RMCU} M2={LMCU} N2={CMCU} KH={KHC}
XCdn src rx_c_dn FIRING H1={CHCU} Q1={C0CU} S1={RMCU} M1={LMCU} N1={CMCU}
+ H2={CHCD} Q2={C0CD} S2={RMCD} M2={LMCD} N2={CMCD} KH={KHC}
XDTC rx_c_up rx_c_dn dt_c DTCALC
* ---- path D
XDup src rx_d_up FIRING H1={CHDD} Q1={C0DD} S1={RMDD} M1={LMDD} N1={CMDD}
+ H2={CHDU} Q2={C0DU} S2={RMDU} M2={LMDU} N2={CMDU} KH={KHD}
XDdn src rx_d_dn FIRING H1={CHDU} Q1={C0DU} S1={RMDU} M1={LMDU} N1={CMDU}
+ H2={CHDD} Q2={C0DD} S2={RMDD} M2={LMDD} N2={CMDD} KH={KHD}
XDTD rx_d_up rx_d_dn dt_d DTCALC
*
.tran 20n 440u 0 20n
.options reltol=1e-5
.meas tran DT_A_NS FIND V(dt_a) AT=400u
.meas tran DT_B_NS FIND V(dt_b) AT=400u
.meas tran DT_C_NS FIND V(dt_c) AT=400u
.meas tran DT_D_NS FIND V(dt_d) AT=400u
.meas tran RXPK_A_UP MAX V(rx_a_up)
.meas tran RXPK_A_DN MAX V(rx_a_dn)
.meas tran RXPK_B_UP MAX V(rx_b_up)
.meas tran RXPK_B_DN MAX V(rx_b_dn)
.meas tran RXPK_C_UP MAX V(rx_c_up)
.meas tran RXPK_C_DN MAX V(rx_c_dn)
.meas tran RXPK_D_UP MAX V(rx_d_up)
.meas tran RXPK_D_DN MAX V(rx_d_dn)
* ---- expected from the workbook solver
* path A: dT -1.16 ns, peak 677 uV up, 677 uV dn (larger of the two polarities)
* path B: dT -1.36 ns, peak 434 uV up, 434 uV dn (larger of the two polarities)
* path C: dT -0.24 ns, peak 439 uV up, 439 uV dn (larger of the two polarities)
* path D: dT -0.76 ns, peak 642 uV up, 642 uV dn (larger of the two polarities)
.end
```

## UFX4\_frontend\_memo.docx

[Open the file](output/UFX4_frontend_memo.docx) · Word document, 83 KB

**To:** Mary Hunt **From:** Keoni Nichols **Date:** 13 November 2026 **For signature:** Michelle Lewis

#### Decision

**Release the 4471-02 order on Monday 16 November with these four values in every channel.** They remove the cold-soak drift at its source. Do not order build A: in simulation it fails SPEC-310 5.2 and 5.4 on every board.

| **Ref**                      | **Build A, on the drawing now** | **Release (build B)** | **P/N**  | **On hand**    |
|------------------------------|---------------------------------|-----------------------|----------|----------------|
| **R14, transmit series**     | 22 Ω                            | 820 Ω, 1 %            | 210-8200 | 5200, with R17 |
| **C21, transmit coupling**   | 22 nF X7R                       | 10 nF C0G, 5 %, 100 V | 225-1035 | 8200           |
| **R17, receive termination** | 10 kΩ                           | 820 Ω, 1 %            | 210-8200 | as R14         |
| **C22, receive coupling**    | 10 nF C0G                       | 15 nF C0G, 5 %, 100 V | 225-1535 | 4400           |

**What Michelle is signing for**

- **Four part changes, nothing else on the board.** Same 0805 footprints. C21 + C22 + clamp is 26.6 nF against the CERT-0917 limit of 36 nF, so no certificate amendment. The BOM and DWG-4471 sheet 3 still show build A and must be revised before the order goes. Stock covers 325 boards; I do not have the order quantity.

- **SPEC-310 5.2 to 5.5 met, in simulation.** The oven test on serial 0001 that section 7 requires is still to come.

- **One goal missed, reported here to Product Management.** At 100 psig the signal clears the detection floor on every path, but paths B and C fall 1.6 dB and 1.4 dB short of the 6 dB goal in 5.3. No stocked set meets both the goal and 5.4. The best one that reaches the goal lets a field replacement move the zero by 12.5 mm/s, against a limit of 6.

- **Two of the twelve transducers withdrawn.** That leaves two spares until February.

#### Serial 0001: transducers, zero offset and compliance

| **Path**  | **Upstream** | **Downstream** | **Zero offset at dry cal, ns** | **5.2 drift, mm/s: nominal / 99 % of boards** | **5.3 signal at 100 psig, µV (dB over floor)** | **5.4 worst replacement, mm/s: nominal / 99 % of boards** |
|-----------|--------------|----------------|--------------------------------|-----------------------------------------------|------------------------------------------------|-----------------------------------------------------------|
| **A**     | UT-26-0413   | UT-26-0429     | -1.1                           | 0.06 / 0.99                                   | 649 (8.3)                                      | 0.48 / 1.67                                               |
| **B**     | UT-26-0415   | UT-26-0422     | -1.2                           | 0.07 / 0.62                                   | 414 (4.4)                                      | 0.38 / 1.10                                               |
| **C**     | UT-26-0416   | UT-26-0421     | -0.3                           | 0.05 / 0.61                                   | 423 (4.6)                                      | 0.30 / 0.98                                               |
| **D**     | UT-26-0426   | UT-26-0418     | -0.7                           | 0.02 / 0.98                                   | 608 (7.7)                                      | 0.50 / 1.82                                               |
| **Limit** |              |                | ±999.9                         | 1.5                                           | 250, goal 499 (6)                              | 6.0                                                       |

**5.5:** 5000 of 5000 simulated boards passed 5.2 and 5.4, against the 99 % required. They also passed with any two of the ten sound units on any path. **5.3 upper limit:** 8.9 mV at 1480 psig against 60 mV. **Zero offset:** part tolerance can put one board about ±10 ns either side of the figures above. A reading beyond ±18 ns at dry cal points to a wrong part, unit or harness.

**Pairing.** John’s pairs for A and C stand. I withdrew two units. **0430** splits into two resonances in the cold (125.8 and 134.1 kHz at -40 °C). **0433** changed for good during the cold step: back at 20 °C its resonance was 0.78 kHz lower and its resistance 9 % higher. TP-114 passes both because it looks only at the first 20 °C sweep. On D, 0426 replaces 0433. On B both units change, because 0412 has no sound partner within the 100 Hz rule. Spares are 0412 and 0424.

#### Why the prototype drifted

**The simulation reproduces both of Floyd’s runs.** All ten readings agree within 2.4 ns, with nothing adjusted to fit.

(picture)

*Path B zero-flow dT. Dots are measured (FL-26-118), lines are simulated.*

**I do not agree that the cause is convection. It is the front end.** In build A the transducer sees about 70 Ω when its channel transmits and about 9 kΩ when it receives. With that mismatch, any difference between the two ends of a path becomes a timing error, and it moves with temperature because the transducers do. On path B the units differ, and so does the harness: 1.1 m upstream, 2.6 m downstream.

Floyd swapped the units but not the harness. The harness part kept its sign and the units’ part reversed, which is why the drift to -40 °C fell from -26.1 to -10.8 ns instead of changing sign. His long soak points the same way: the temperature difference across the bore fell from 0.9 to under 0.1 °C and dT moved only 1.2 ns.

**DR2 could not have shown this.** It used one transducer model and 200 pF at both ends. A circuit that is the same at both ends gives zero dT whatever the board values are.

**Why the new values work.** The transducer now sees about 850 to 870 Ω in both roles, so the two directions match and the differences cancel. It also holds with 10 m of harness at one end, for the larger bodies (0.3 mm/s at nominal values). The cost is about 10 dB less signal than build A.

#### What is not yet proven, and who closes it

- **AGA 9 limit (Mary).** There is no copy in the folder. I used 0.02 ft/s, taken as 6 mm/s, per path from my knowledge of the standard, so 1.5 mm/s for 5.2. Please check it against the edition we certify to.

- **Decks (Mei).** Two independent solvers of mine agree on the decks, but they have not been run in LTspice or ngspice. Please run them against the 4.6 correlator before Monday.

- **Hardware check (Floyd).** The flange insulation is not needed for this fault. A better test is to fit the new values to the two path B channels of P1 and soak at +20 and -40 °C. Drift should be under 2 ns, not 26. Chamber 2 is booked from the 16th to the 27th, so this means the weekend or after.

- **Signal at 100 psig (Floyd).** No reading exists below 150 psig, so this is an extrapolation, on the lower of the two fits I tried. A further 6 % allowance still leaves path B 3.9 dB over the floor.

- **Model error.** In run 2 the simulated drift to -40 °C is -14.7 ns against -10.8 measured. A harness capacitance that rises about 5 % from cold to hot would explain it, but I have no data. The new values are not sensitive to it.

- **TP-114 (John).** Quarantine 0430 and 0433, and add a -40 °C sweep and a return sweep at 20 °C to acceptance.

## UFX4\_frontend\_results.xlsx

[Open the file](output/UFX4_frontend_results.xlsx) · Excel workbook, 419 KB

**Sheet: Summary**

| UFX4 front end, serial 0001: released build and results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Released values, every channel, board 4471-02 |   |   |   |   |   |   |
| Ref | Build A | Build B | P/N | On hand | Per board | Note |
| R14 | 22 Ω | 820 Ω 1 % | 210-8200 | 5200 | 8 | R14 and R17 share this stock: enough for 325 boards |
| C21 | 22 nF X7R | 10 nF C0G 5 % | 225-1035 | 8200 | 8 | 100 V |
| R17 | 10 kΩ | 820 Ω 1 % | 210-8200 | 5200 | 8 | Same part as R14 |
| C22 | 10 nF C0G | 15 nF C0G 5 % | 225-1535 | 4400 | 8 | 100 V. Enough for 550 boards |
| Results by path, serial 0001 |   |   |   |   |   |   |
|   | Path A | Path B | Path C | Path D | Limit | Source |
| Upstream unit | UT-26-0413 | UT-26-0415 | UT-26-0416 | UT-26-0426 |   | Pairing |
| Downstream unit | UT-26-0429 | UT-26-0422 | UT-26-0421 | UT-26-0418 |   | Pairing |
| Zero offset expected at dry cal, ns | -1.0874 | -1.2467 | -0.2686 | -0.7404 |   | 5.2 Zero stability. One board may be ±10 ns from this |
| 5.2 change with temperature, nominal, mm/s | 0.0642 | 0.0664 | 0.049 | 0.0186 | 1.5 | 5.2 Zero stability |
| 5.2, 99 % of boards below, mm/s | 0.9925 | 0.6176 | 0.614 | 0.9784 | 1.5 | 5.5 Tolerance |
| 5.3 lowest signal, 100 psig, µV | 648.755 | 414.442 | 422.976 | 608.462 | 250 | 5.3 Signal. Required floor |
| 5.3 margin over floor, dB | 8.2828 | 4.3905 | 4.5675 | 7.7259 | 6 | 5.3 Signal. Goal, missed on B and C |
| 5.3 highest signal, 1480 psig, mV | 8.9361 | 5.6721 | 5.7656 | 8.4856 | 60 | 5.3 Signal |
| 5.4 worst replacement, nominal, mm/s | 0.4829 | 0.3795 | 0.2987 | 0.4969 | 6 | 5.4 Replacement |
| 5.4, 99 % of boards below, mm/s | 1.6674 | 1.0957 | 0.9791 | 1.8203 | 6 | 5.5 Tolerance |
| 5.5 boards passing 5.2 and 5.4 | 1 |   |   |   | 0.99 | 5.5 Tolerance. Any sound pairing: also 100 % |
| CERT-0917 C21 + C22 + clamp, nF | 26.58 |   |   |   | 36 | Options tried |
| Soak runs, build A, path B: change from 20 to -40 °C, ns |   |   |   |   |   |   |
|   | Measured | Simulated |   |   |   |   |
| Run 1, P03 up | -26.1 | -28.0898 |   |   |   |   |
| Run 2, P07 up | -10.8 | -14.7374 |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = taken from the folder or assumed. The compliance sheets calculate from these cells. |   |   |   |   |   |   |
| Path geometry and harness (DWG-4471 sheet 7) | L, mm | X, mm | Harness up, m | Harness down, m |   |   |
| Path A | 189 | 113.8 | 0.9 | 2.4 |   |   |
| Path B | 288.5 | 184.2 | 1.1 | 2.6 |   |   |
| Path C | 288.5 | 184.2 | 1.3 | 2.8 |   |   |
| Path D | 189 | 113.8 | 1.5 | 3 |   |   |
| Harness capacitance, pF/m | 110 |   |   |   |   |   |
| SPEC-310 Table 2 and switch resistance | -40 °C | -10 °C | 20 °C | 40 °C | 60 °C |   |
| Temperature, °C | -40 | -10 | 20 | 40 | 60 |   |
| Speed of sound, m/s | 385 | 409 | 431 | 445 | 458 | Reference gas, 100 psig. Used for all section 5 conversions |
| U5A on resistance, typical, Ω | 12.4 | 14.0615 | 15.7231 | 16.85 | 17.9833 | Straight line between the vendor points at -40, 25 and 85 °C |
| U5B on resistance, typical, Ω | 34.8 | 39.5077 | 44.2154 | 47.375 | 50.5417 |   |
| Limit | Value | Unit |   |   |   |   |
| AGA 9 zero-flow limit, individual path | 6 | mm/s |   |   |   | 0.02 ft/s (6.1 mm/s), rounded down. AGA 9 is not in the folder: this is from knowledge of the standard. Check against the edition in force. |
| 5.2 limit = one quarter | 1.5 | mm/s |   |   |   | SPEC-310 5.2 |
| 5.3 detection floor | 250 | µV |   |   |   | SPEC-310 5.3 |
| 5.3 goal = floor + 6 dB | 498.816 | µV |   |   |   | SPEC-310 5.3, "should" |
| 5.3 upper limit at 1480 psig | 60 | mV |   |   |   | SPEC-310 5.3 |
| C21 + C22 + clamp, maximum | 36 | nF |   |   |   | CERT-0917, at nominal plus tolerance |
| Clamp capacitance | 0.33 | nF |   |   |   | Options sheet, D7 and D8 total |
| Acoustic transfer K (received force per motional ampere) | 150 psig | 300 psig | 600 psig | 1000 psig | exponent n | Derived from FL-26-118 section 6: measured peak divided by the solver peak at K = 1 for build A with P03 up and P07 down (mean of the two directions) |
| Path A | 0.289 | 0.5486 | 1.0944 | 1.7609 | 0.9575 |   |
| Path B | 0.1877 | 0.3606 | 0.6998 | 1.1468 | 0.9539 |   |
| Path C | 0.1914 | 0.3632 | 0.7057 | 1.1749 | 0.9556 |   |
| Path D | 0.2814 | 0.5324 | 1.0383 | 1.7337 | 0.958 |   |
| K used | 100 psig | 1480 psig | 100 psig, straight line |   |   |   |
| Path A | 0.1947 | 2.5691 | 0.2067 | Power law used. It is extrapolated below 150 psig; the straight-line alternative gives 2 to 6 % more signal. |   |   |
| Path B | 0.127 | 1.6606 | 0.1337 |   |   |   |
| Path C | 0.1286 | 1.6891 | 0.1317 |   |   |   |
| Path D | 0.1885 | 2.4917 | 0.1916 |   |   |   |
| Assumptions |   |   |   |   |   |   |
| Drive: 4 cycles at 125.000 kHz, ±12 V, 100 ns edges (fw 4.6 email). 0 V between bursts as in the DR2 deck; idling at -12 V changes nothing for build B (see Cross-checks). |   |   |   |   |   |   |
| dT = lag at the peak of the cross-correlation of the two whole 400 µs records (fw 4.6). dT = t\_up - t\_dn; t\_up is downstream unit transmitting. |   |   |   |   |   |   |
| Zero velocity error = (dT - dT at 20 °C) x c² / (2X). Same as the firmware formula with t\_up = t\_dn = L/c. |   |   |   |   |   |   |
| Transducer C0 = fitted C0 less 190 pF. The analyzer was compensated at its BNC with port extension off, so the 2.0 m, 95 pF/m RG-178 lead is in every sweep. |   |   |   |   |   |   |
| 20 °C models come from the START sweep. The RETURN sweep is used only to check that the unit came back. |   |   |   |   |   |   |
| Switch, driver and typical values from the options sheet. Both ends of a path share one U4 and one U5 package. CIN, clamp and off capacitances have no tolerance in the sheet; they are varied in Cross-checks. |   |   |   |   |   |   |
| Acoustic transfer is taken as flat with frequency and the same both ways. FL-26-118 gives it constant within 3 % over temperature. |   |   |   |   |   |   |
| Wall echoes and gas-path noise are not modelled. |   |   |   |   |   |   |

**Sheet: Transducer models**

| Fitted transducer models, LR-2611-07 sweeps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C0 in parallel with one series R-L-C arm (two arms for 0430 cold). Fit on log impedance, 80 to 180 kHz. The aborted 0422 block at +40 °C is left out; the repeat is used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Seq | Step | Pot °C | C0 as swept, pF | C0 less lead, pF | Rm, Ω | Lm, mH | Cm, pF | fs, kHz | Q | Fit rms, % | R2, Ω | L2, mH | C2, pF | fs2, kHz |
| UT-25-P03 | 1 | START | 20.1 | 1290.05 | 1100.05 | 417.812 | 9.2883 | 173.615 | 125.331 | 17.5063 | 0.122 |   |   |   |   |
| UT-25-P03 | 2 | SOAK | -39.9 | 1078.65 | 888.652 | 367.941 | 11.0709 | 143.147 | 126.427 | 23.9013 | 0.126 |   |   |   |   |
| UT-25-P03 | 3 | SOAK | -10.1 | 1184.4 | 994.4 | 392.961 | 10.2091 | 156.583 | 125.88 | 20.5481 | 0.1321 |   |   |   |   |
| UT-25-P03 | 4 | SOAK | 40.2 | 1360.44 | 1170.44 | 434.745 | 8.6599 | 187.312 | 124.963 | 15.64 | 0.1219 |   |   |   |   |
| UT-25-P03 | 5 | SOAK | 60 | 1430.88 | 1240.88 | 451.293 | 8.0331 | 203.103 | 124.6 | 13.9356 | 0.1222 |   |   |   |   |
| UT-25-P03 | 6 | RETURN | 20.1 | 1290.07 | 1100.07 | 417.955 | 9.2881 | 173.622 | 125.329 | 17.4998 | 0.132 |   |   |   |   |
| UT-25-P07 | 1 | START | 20.2 | 1320.03 | 1130.03 | 447.118 | 9.0987 | 177.833 | 125.119 | 15.9978 | 0.1347 |   |   |   |   |
| UT-25-P07 | 2 | SOAK | -39.8 | 1103.04 | 913.043 | 393.228 | 10.7816 | 145.859 | 126.915 | 21.864 | 0.1362 |   |   |   |   |
| UT-25-P07 | 3 | SOAK | -10.2 | 1211.68 | 1021.68 | 420.136 | 9.9665 | 160.061 | 126.01 | 18.7818 | 0.1271 |   |   |   |   |
| UT-25-P07 | 4 | SOAK | 40 | 1392.14 | 1202.14 | 465.194 | 8.4998 | 192.161 | 124.533 | 14.2967 | 0.127 |   |   |   |   |
| UT-25-P07 | 5 | SOAK | 59.9 | 1464.78 | 1274.78 | 482.47 | 7.8921 | 208.908 | 123.95 | 12.7394 | 0.1354 |   |   |   |   |
| UT-25-P07 | 6 | RETURN | 20.1 | 1319.79 | 1129.79 | 446.992 | 9.1031 | 177.742 | 125.121 | 16.0104 | 0.1231 |   |   |   |   |
| UT-26-0412 | 1 | START | 20 | 1310.16 | 1120.16 | 437.935 | 9.2031 | 176.382 | 124.918 | 16.4941 | 0.1376 |   |   |   |   |
| UT-26-0412 | 2 | SOAK | -40 | 1094.97 | 904.968 | 385.375 | 10.9128 | 144.583 | 126.704 | 22.5437 | 0.1256 |   |   |   |   |
| UT-26-0412 | 3 | SOAK | -10 | 1202.47 | 1012.47 | 411.746 | 10.09 | 158.628 | 125.801 | 19.3698 | 0.1347 |   |   |   |   |
| UT-26-0412 | 4 | SOAK | 40.1 | 1381.62 | 1191.62 | 455.589 | 8.5978 | 190.543 | 124.345 | 14.7443 | 0.1291 |   |   |   |   |
| UT-26-0412 | 5 | SOAK | 60 | 1453.29 | 1263.29 | 473.032 | 7.9923 | 206.846 | 123.783 | 13.1408 | 0.1287 |   |   |   |   |
| UT-26-0412 | 6 | RETURN | 20 | 1310.05 | 1120.05 | 438.081 | 9.2092 | 176.253 | 124.923 | 16.5002 | 0.1166 |   |   |   |   |
| UT-26-0413 | 1 | START | 20 | 1270.05 | 1080.05 | 421.036 | 9.3229 | 173.719 | 125.061 | 17.3993 | 0.1248 |   |   |   |   |
| UT-26-0413 | 2 | SOAK | -39.9 | 1062.75 | 872.751 | 370.536 | 11.117 | 143.35 | 126.074 | 23.7665 | 0.1199 |   |   |   |   |
| UT-26-0413 | 3 | SOAK | -10 | 1166.49 | 976.49 | 395.94 | 10.2455 | 156.774 | 125.579 | 20.4174 | 0.1349 |   |   |   |   |
| UT-26-0413 | 4 | SOAK | 40 | 1339.09 | 1149.09 | 437.863 | 8.6908 | 187.428 | 124.702 | 15.5516 | 0.1227 |   |   |   |   |
| UT-26-0413 | 5 | SOAK | 60.2 | 1408.43 | 1218.43 | 454.553 | 8.0609 | 203.268 | 124.335 | 13.8539 | 0.1324 |   |   |   |   |
| UT-26-0413 | 6 | RETURN | 20 | 1270.11 | 1080.11 | 420.827 | 9.3223 | 173.733 | 125.06 | 17.4067 | 0.1235 |   |   |   |   |
| UT-26-0415 | 1 | START | 19.9 | 1289.98 | 1099.98 | 405.215 | 9.2993 | 172.994 | 125.481 | 18.0935 | 0.128 |   |   |   |   |
| UT-26-0415 | 2 | SOAK | -40.1 | 1078.67 | 888.666 | 356.415 | 11.0688 | 142.573 | 126.692 | 24.7215 | 0.1297 |   |   |   |   |
| UT-26-0415 | 3 | SOAK | -10.1 | 1184.3 | 994.298 | 380.746 | 10.2113 | 156.056 | 126.078 | 21.2454 | 0.1237 |   |   |   |   |
| UT-26-0415 | 4 | SOAK | 40.1 | 1360.31 | 1170.31 | 421.349 | 8.6719 | 186.685 | 125.086 | 16.1756 | 0.1284 |   |   |   |   |
| UT-26-0415 | 5 | SOAK | 60.2 | 1430.63 | 1240.63 | 437.278 | 8.0446 | 202.504 | 124.695 | 14.4138 | 0.1341 |   |   |   |   |
| UT-26-0415 | 6 | RETURN | 20 | 1289.82 | 1099.82 | 405.062 | 9.2981 | 173.022 | 125.479 | 18.0978 | 0.1329 |   |   |   |   |
| UT-26-0416 | 1 | START | 19.8 | 1339.63 | 1149.63 | 452.139 | 9.1279 | 178.891 | 124.549 | 15.7986 | 0.1309 |   |   |   |   |
| UT-26-0416 | 2 | SOAK | -40 | 1119.17 | 929.17 | 397.695 | 10.8262 | 146.852 | 126.224 | 21.5898 | 0.1355 |   |   |   |   |
| UT-26-0416 | 3 | SOAK | -10.1 | 1229.67 | 1039.67 | 424.821 | 10.0047 | 161.038 | 125.388 | 18.5537 | 0.1248 |   |   |   |   |
| UT-26-0416 | 4 | SOAK | 39.9 | 1413.87 | 1223.87 | 470.039 | 8.5261 | 193.225 | 123.998 | 14.1322 | 0.1221 |   |   |   |   |
| UT-26-0416 | 5 | SOAK | 60.1 | 1487.49 | 1297.49 | 488.126 | 7.9139 | 210.075 | 123.435 | 12.5741 | 0.1227 |   |   |   |   |
| UT-26-0416 | 6 | RETURN | 20.1 | 1339.82 | 1149.82 | 451.987 | 9.126 | 178.928 | 124.55 | 15.8006 | 0.1391 |   |   |   |   |
| UT-26-0418 | 1 | START | 19.8 | 1250.13 | 1060.13 | 429.915 | 9.2561 | 173.168 | 125.711 | 17.0058 | 0.1279 |   |   |   |   |
| UT-26-0418 | 2 | SOAK | -40 | 1046.44 | 856.439 | 378.281 | 10.9916 | 142.355 | 127.234 | 23.229 | 0.1241 |   |   |   |   |
| UT-26-0418 | 3 | SOAK | -10.1 | 1148.02 | 958.016 | 404.202 | 10.1537 | 155.996 | 126.46 | 19.9598 | 0.1325 |   |   |   |   |
| UT-26-0418 | 4 | SOAK | 40.2 | 1317.82 | 1127.82 | 447.012 | 8.6396 | 186.971 | 125.224 | 15.2069 | 0.1216 |   |   |   |   |
| UT-26-0418 | 5 | SOAK | 60.2 | 1385.84 | 1195.84 | 464.233 | 8.0184 | 203.006 | 124.745 | 13.538 | 0.1355 |   |   |   |   |
| UT-26-0418 | 6 | RETURN | 20.2 | 1250.13 | 1060.13 | 430.138 | 9.2537 | 173.216 | 125.709 | 16.9924 | 0.1253 |   |   |   |   |
| UT-26-0421 | 1 | START | 19.9 | 1280.22 | 1090.22 | 414.917 | 9.4342 | 172.944 | 124.599 | 17.8007 | 0.1269 |   |   |   |   |
| UT-26-0421 | 2 | SOAK | -39.9 | 1070.73 | 880.735 | 365.136 | 11.2421 | 142.57 | 125.714 | 24.3195 | 0.1272 |   |   |   |   |
| UT-26-0421 | 3 | SOAK | -10.2 | 1175.55 | 985.551 | 390.047 | 10.3643 | 156.025 | 125.156 | 20.8956 | 0.1271 |   |   |   |   |
| UT-26-0421 | 4 | SOAK | 40.2 | 1349.9 | 1159.9 | 431.54 | 8.8006 | 186.504 | 124.228 | 15.9181 | 0.1184 |   |   |   |   |
| UT-26-0421 | 5 | SOAK | 60.1 | 1419.3 | 1229.3 | 448.26 | 8.1627 | 202.286 | 123.857 | 14.1711 | 0.134 |   |   |   |   |
| UT-26-0421 | 6 | RETURN | 20.1 | 1279.98 | 1089.98 | 414.936 | 9.4346 | 172.939 | 124.598 | 17.8006 | 0.1384 |   |   |   |   |
| UT-26-0422 | 1 | START | 19.8 | 1319.8 | 1129.8 | 460.044 | 9.1089 | 176.842 | 125.399 | 15.6006 | 0.1346 |   |   |   |   |
| UT-26-0422 | 2 | SOAK | -40 | 1102.96 | 912.964 | 404.79 | 10.7962 | 145.063 | 127.177 | 21.3121 | 0.1339 |   |   |   |   |
| UT-26-0422 | 3 | SOAK | -9.9 | 1211.61 | 1021.61 | 432.463 | 9.9811 | 159.111 | 126.293 | 18.3143 | 0.1289 |   |   |   |   |
| UT-26-0422 | 4 | SOAK | 40.1 | 1392.26 | 1202.26 | 478.498 | 8.506 | 191.207 | 124.798 | 13.9389 | 0.125 |   |   |   |   |
| UT-26-0422 | 5 | SOAK | 59.8 | 1464.7 | 1274.7 | 496.691 | 7.9055 | 207.741 | 124.192 | 12.4199 | 0.1285 |   |   |   |   |
| UT-26-0422 | 6 | RETURN | 20.1 | 1320 | 1130 | 459.972 | 9.1085 | 176.84 | 125.403 | 15.6028 | 0.1265 |   |   |   |   |
| UT-26-0424 | 1 | START | 20 | 1300.15 | 1110.15 | 427.718 | 9.2062 | 176.036 | 125.02 | 16.9076 | 0.1345 |   |   |   |   |
| UT-26-0424 | 2 | SOAK | -39.9 | 1087 | 896.998 | 376.814 | 10.9461 | 144.766 | 126.432 | 23.0765 | 0.1268 |   |   |   |   |
| UT-26-0424 | 3 | SOAK | -9.9 | 1193.24 | 1003.24 | 402.306 | 10.1044 | 158.597 | 125.724 | 19.8404 | 0.1329 |   |   |   |   |

… (27 more rows and more columns in the original file)

**Sheet: Soak comparison**

| FL-26-118 soak runs against the simulation (build A, path B) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Nothing was adjusted to fit: harness from DWG-4471, transducers from the sweeps, board at nominal build A values. |   |   |   |   |   |   |
| dT, ns | -40 °C | -10 °C | 20 °C | 40 °C | 60 °C | Comment |
| Temperature, °C | -40 | -10 | 20 | 40 | 60 |   |
| Run 1 measured (P03 up, P07 down) | -154.7 | -140.3 | -128.6 | -121.7 | -115.5 |   |
| Run 1 simulated | -155.94 | -139.92 | -127.85 | -120.475 | -113.279 |   |
| Run 2 measured (P07 up, P03 down) | -58 | -54.4 | -47.2 | -40.2 | -35.5 |   |
| Run 2 simulated | -60.4322 | -54.9609 | -45.6948 | -39.5558 | -34.1301 |   |
| Run 1 simulated minus measured | -1.2401 | 0.3798 | 0.7496 | 1.2254 | 2.2213 | Largest error 2.4 ns on readings of 35 to 155 ns |
| Run 2 simulated minus measured | -2.4322 | -0.5609 | 1.5052 | 0.6442 | 1.3699 |   |
| Change from 20 °C, ns | -40 °C | -10 °C | 20 °C | 40 °C | 60 °C | Comment |
| Run 1 measured (P03 up, P07 down) | -26.1 | -11.7 | 0 | 6.9 | 13.1 |   |
| Run 1 simulated | -28.0898 | -12.0698 | 0 | 7.3758 | 14.5717 |   |
| Run 2 measured (P07 up, P03 down) | -10.8 | -7.2 | 0 | 7 | 11.7 |   |
| Run 2 simulated | -14.7374 | -9.2661 | 0 | 6.139 | 11.5647 | At -40 °C the simulated change is 2.0 ns larger than measured in run 1 and 3.9 ns larger in run 2. See note below. |
| Splitting the two runs: change from 20 °C, ns | -40 °C | -10 °C | 20 °C | 40 °C | 60 °C | Meaning |
| Stays with the spool end, measured | -18.45 | -9.45 | 0 | 6.95 | 12.4 | Half sum of the runs: harness and channel |
| Stays with the spool end, simulated | -21.4136 | -10.668 | 0 | 6.7574 | 13.0682 |   |
| Follows the transducers, measured | -7.65 | -2.25 | 0 | -0.05 | 0.7 | Half difference of the runs: the two units |
| Follows the transducers, simulated | -6.6762 | -1.4019 | 0 | 0.6184 | 1.5035 |   |
| What causes it: simulated dT, ns | -40 °C | -10 °C | 20 °C | 40 °C | 60 °C | Change, 20 to -40 °C, ns |
| As built: run 1 | -155.94 | -139.92 | -127.85 | -120.475 | -113.279 | -28.0898 |
| Harness made equal (1.85 m both), run 1 | -46.8264 | -42.3083 | -41.2339 | -40.6973 | -39.8382 | -5.5925 |
| Harness made equal, run 2: exact mirror of run 1 | 46.8264 | 42.3083 | 41.2339 | 40.6973 | 39.8382 | 5.5925 |
| Two P03 models, real harness 1.1 / 2.6 m | -112.295 | -100.513 | -89.4914 | -82.5962 | -76.15 | -22.8036 |
| Two P07 models, real harness | -105.611 | -94.6008 | -84.302 | -77.8996 | -71.9417 | -21.3094 |
| Same model and same 200 pF both ends (DR2) | 0 | 0 | 0 | 0 | 0 | 0 |
| Run 1 units and harness, build B values | -0.943 | -0.9761 | -1.0241 | -1.0587 | -1.0905 | 0.0811 |
| Run 2 units and harness, build B values | -0.2689 | -0.3959 | -0.4605 | -0.4739 | -0.4696 | 0.1916 |
| Why swapping the units did not flip the drift: the 1.5 m harness difference stayed where it was and gives most of the drift. The part that does belong to the units did flip, which is why the change fell from -26.1 to -10.8 ns. In the simulation with equal harness the drift reverses exactly on the … |   |   |   |   |   |   |
| Convection: in the long soak the top-to-bottom difference fell from 0.9 °C to under 0.1 °C and dT moved 1.2 ns (-155.1 to -153.9). A drift of 26 ns driven by that gradient would have gone with it. |   |   |   |   |   |   |
| Why DR2 gave zero: the deck uses one transducer model and 200 pF at both ends. Exchanging the ends of a circuit that is the same at both ends gives the same record, so dT is zero whatever the board values. The model is also the 20 °C one at every temperature. |   |   |   |   |   |   |
| Remaining error: the simulated common part changes about 10 % more with temperature than the measurement (3.6 ns over 100 °C). Board tolerance does not explain it (95 % band on the -40 °C change is -28.7 to -27.4 ns in run 1). A harness capacitance that rises about 5 % from -40 to +60 °C would; the … |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Options tried**

| Options for R14, C21, R17 and C22 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shortlist. The full search is on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Search: every R14 and R17 on the sheet (17 x 17) with every C21 / C22 pair that CERT-0917 allows (13 pairs, 3757 builds). Excluded: 100 nF (50 V part, CERT-0917 needs 100 V), 47 nF (51.7 nF alone), 22 + 22 nF and 22 + 15 nF (over 36 nF). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R14, Ω | C21, nF | R17, Ω | C22, nF | C21 + C22 + clamp, nF (max 36) | Signal, path B, 100 psig, worst, µV | dB over 250 µV floor | 5.2 nominal, worst path, mm/s | 5.4 nominal, worst path, mm/s | 5.2 99 % of boards, mm/s | 5.4 99 % of boards, mm/s | Boards passing 5.2 and 5.4, serial 0001 pairs | Boards passing, any two sound units paired | Monte Carlo boards | Verdict |
| 820 | 10 | 820 | 15 | 26.58 | 411.839 | 4.3358 | 0.0664 | 0.4969 | 1.0423 | 1.8354 | 1 | 1 | 5000 | RELEASED. Most signal of any build that passes 5.5 with any sound pair. All C0G |
| 22 | 22 | 10000 | 10 | 35.03 | 1350.38 | 14.6503 | 19.7844 | 75.5695 | 20.1508 | 75.9669 | 0 | 0 | 500 | Build A. Fails 5.2 and 5.4 on every board |
| 820 | 10 | 1000 | 22 | 35.03 | 455.22 | 5.2056 | 1.0284 | 5.2979 | 1.9222 | 6.5464 | 0.754 | 0 | 500 | More signal, fails 5.5 |
| 680 | 15 | 820 | 15 | 31.83 | 454.216 | 5.1864 | 0.6685 | 5.6841 | 1.261 | 6.7967 | 0.716 | 0.056 | 500 | More signal, fails 5.5 |
| 820 | 10 | 1000 | 15 | 26.58 | 452.904 | 5.1613 | 0.6899 | 5.9459 | 1.5753 | 7.1333 | 0.474 | 0.032 | 500 | More signal, fails 5.5 |
| 680 | 10 | 820 | 15 | 26.58 | 447.38 | 5.0547 | 1.2381 | 4.4561 | 2.0736 | 5.575 | 0.63 | 0 | 500 | More signal, fails 5.5 |
| 560 | 15 | 680 | 15 | 31.83 | 442.282 | 4.9552 | 0.9821 | 4.3493 | 1.753 | 5.4252 | 0.888 | 0 | 500 | More signal, fails 5.5 |
| 680 | 10 | 820 | 10 | 21.33 | 441.605 | 4.9419 | 0.5887 | 5.3755 | 1.4455 | 6.5439 | 0.862 | 0.194 | 500 | More signal, fails 5.5 |
| 560 | 10 | 680 | 10 | 21.33 | 429.672 | 4.7039 | 1.1263 | 4.3861 | 1.9481 | 5.5 | 0.778 | 0 | 500 | More signal, fails 5.5 |
| 470 | 15 | 560 | 15 | 31.83 | 420.985 | 4.5265 | 1.2937 | 3.9206 | 2.0157 | 4.9256 | 0.608 | 0 | 500 | More signal, fails 5.5 |
| 820 | 15 | 820 | 15 | 31.83 | 416.642 | 4.4365 | 0.7552 | 2.7132 | 1.6678 | 3.2576 | 0.958 | 0.222 | 500 | More signal, fails 5.5 |
| 820 | 10 | 820 | 22 | 35.03 | 414.721 | 4.3963 | 0.4455 | 1.6658 | 1.383 | 2.609 | 0.998 | 0.7 | 500 | 0.1 dB more signal, but passes only with the serial 0001 pairs. C21 + C22 near the limit, and X7R drift with temperature is not counted here |
| 470 | 15 | 560 | 10 | 26.58 | 414.009 | 4.3814 | 0.4836 | 4.8224 | 1.1598 | 5.8142 | 0.998 | 0.418 | 500 | 0.04 dB more signal, but passes only with the serial 0001 pairs. 5.4 has no margin |
| 1000 | 15 | 1000 | 15 | 31.83 | 413.448 | 4.3696 | 0.9402 | 3.702 | 1.892 | 4.1675 | 0.86 | 0 | 500 | More signal, fails 5.5 |
| 820 | 15 | 820 | 10 | 26.58 | 411.996 | 4.3391 | 1.438 | 5.0118 | 2.348 | 5.5246 | 0.316 | 0 | 500 | More signal, fails 5.5 |
| 1000 | 10 | 1000 | 22 | 35.03 | 411.589 | 4.3305 | 0.098 | 0.4867 | 1.0745 | 1.7008 | 1 | 1 | 500 | Passes. Same signal, no gain, and uses X7R in C22 |
| 1000 | 10 | 1000 | 15 | 26.58 | 408.651 | 4.2683 | 0.3565 | 1.5065 | 1.3464 | 2.2252 | 0.998 | 0.984 | 500 | Passes for serial 0001, 98 % with any pair |
| 470 | 15 | 470 | 15 | 31.83 | 375.971 | 3.5443 | 0.2151 | 0.9692 | 0.882 | 2.064 | 1 | 1 | 500 | Passes. 0.8 dB less signal. The fallback if 820 Ω runs short |
| 1500 | 4.7 | 1500 | 10 | 15.765 | 366.338 | 3.3188 | 0.0679 | 0.2599 | 1.2635 | 1.616 | 1 | 0.998 | 500 | Best nominal match, 1 dB less signal |
| The 6 dB goal (499 µV) and 5.4 cannot both be met. 1115 builds reach the goal. The best of them on 5.4 is R14 680, C21 15 nF, R17 1000, C22 15 nF at 12.5 mm/s against a limit of 6.0, at nominal values and before tolerance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why R14 = R17 works: the transducer then sees nearly the same impedance when its channel transmits (R14 + U4 + U5A + C21 = 840 - j127 Ω at 125 kHz) as when it receives (R17 with 68 pF, + U5B + C22 = 863 - j121 Ω). With the same network in both roles the two directions are reciprocal and dT cancels, … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Signal in this table is the worst of ten trial pairs of sound units, so that all builds compare on the same footing. The serial 0001 pairs give 414 µV on path B (5.3 Signal). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monte Carlo: uniform inside tolerance for R14, C21, R17, C22, R9 (each channel) and for the U4 and U5 package means and channel-to-channel limits. A board fails if any path fails at any temperature. 5.4 counts every accepted unit fitted at either end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Option grid**

| All 3757 builds at nominal values |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| mm/s at Table 2 speed of sound. Any two of the ten sound units, any path, any temperature. Sorted by signal. |   |   |   |   |   |   |   |   |   |   |
| R14, Ω | C21, nF | R17, Ω | C22, nF | C sum with tolerance, nF | Signal, path B, 100 psig, worst, µV | 5.2 worst pair, mm/s | 5.2 median pair, mm/s | 5.4 worst replacement, mm/s | Peak at 1480 psig, path A, mV | Meets 5.2, 5.3 floor and 5.4 at nominal, any pair |
| 22 | 22 | 10000 | 10 | 35.03 | 1350.38 | 23.6645 | 14.6908 | 82.3834 | 30.8202 | no |
| 22 | 22 | 10000 | 4.7 | 29.465 | 1340.44 | 23.4678 | 14.8058 | 82.5534 | 30.5832 | no |
| 22 | 15 | 10000 | 15 | 31.83 | 1321.69 | 24.447 | 15.0826 | 81.5735 | 30.1866 | no |
| 47 | 22 | 10000 | 10 | 35.03 | 1319.7 | 20.9921 | 14.9586 | 85.0672 | 30.1422 | no |
| 22 | 15 | 10000 | 10 | 26.58 | 1318.76 | 24.389 | 15.0914 | 81.622 | 30.1252 | no |
| 47 | 22 | 10000 | 4.7 | 29.465 | 1310.35 | 20.9404 | 14.9639 | 85.3463 | 29.918 | no |
| 22 | 15 | 10000 | 4.7 | 21.015 | 1308.66 | 24.1931 | 15.1212 | 81.788 | 29.9226 | no |
| 47 | 15 | 10000 | 15 | 31.83 | 1293.81 | 21.2204 | 14.9967 | 83.5856 | 29.5685 | no |
| 47 | 15 | 10000 | 10 | 26.58 | 1291.04 | 21.2051 | 15.0404 | 83.6674 | 29.5021 | no |
| 47 | 15 | 10000 | 4.7 | 21.015 | 1281.51 | 21.1541 | 15.189 | 83.9461 | 29.274 | no |
| 22 | 10 | 10000 | 22 | 35.03 | 1274.67 | 25.7091 | 15.1031 | 80.2984 | 29.2787 | no |
| 22 | 10 | 10000 | 15 | 26.58 | 1272.78 | 25.6727 | 15.1172 | 80.3291 | 29.2402 | no |
| 22 | 10 | 10000 | 10 | 21.33 | 1269.78 | 25.6156 | 15.1394 | 80.3774 | 29.1793 | no |
| 100 | 22 | 10000 | 10 | 35.03 | 1264.66 | 23.3228 | 15.3441 | 89.8614 | 28.7236 | no |
| 22 | 10 | 10000 | 4.7 | 15.765 | 1260.62 | 25.4227 | 15.215 | 80.5429 | 28.9696 | no |
| 22 | 22 | 4700 | 10 | 35.03 | 1256.63 | 32.2966 | 11.6542 | 82.896 | 28.6101 | no |
| 100 | 22 | 10000 | 4.7 | 29.465 | 1254.57 | 23.4216 | 15.3908 | 90.1354 | 28.5241 | no |
| 47 | 10 | 10000 | 22 | 35.03 | 1250.82 | 22.114 | 15.6785 | 81.4033 | 28.6565 | no |
| 47 | 10 | 10000 | 15 | 26.58 | 1249.03 | 22.0772 | 15.6868 | 81.4551 | 28.6201 | no |
| 47 | 10 | 10000 | 10 | 21.33 | 1246.19 | 22.0195 | 15.6998 | 81.5366 | 28.5625 | no |
| 22 | 22 | 4700 | 4.7 | 29.465 | 1243.51 | 31.8262 | 11.3584 | 82.0736 | 28.316 | no |
| 100 | 15 | 10000 | 15 | 31.83 | 1239.54 | 22.5639 | 15.0178 | 88.1407 | 28.264 | no |
| 47 | 10 | 10000 | 4.7 | 15.765 | 1236.69 | 21.8247 | 15.7441 | 81.8148 | 28.364 | no |
| 100 | 15 | 10000 | 10 | 26.58 | 1236.56 | 22.5928 | 15.0723 | 88.2209 | 28.2047 | no |
| 47 | 22 | 4700 | 10 | 35.03 | 1230.85 | 28.5722 | 11.3787 | 74.7814 | 27.968 | no |
| 22 | 15 | 4700 | 15 | 31.83 | 1230.3 | 33.1102 | 11.5931 | 84.5278 | 27.8737 | no |
| 22 | 15 | 4700 | 10 | 26.58 | 1226.54 | 32.9729 | 11.4996 | 84.2854 | 27.7897 | no |
| 100 | 15 | 10000 | 4.7 | 21.015 | 1226.35 | 22.6916 | 15.2451 | 88.4947 | 28.0005 | no |
| 47 | 22 | 4700 | 4.7 | 29.465 | 1218.64 | 28.1003 | 11.4826 | 73.9514 | 27.6986 | no |
| 22 | 15 | 4700 | 4.7 | 21.015 | 1215.2 | 32.5042 | 11.5391 | 83.4621 | 27.4869 | no |
| 150 | 22 | 10000 | 10 | 35.03 | 1212.9 | 27.4028 | 16.0375 | 94.872 | 27.4331 | no |
| 47 | 15 | 4700 | 15 | 31.83 | 1206.79 | 29.4791 | 11.2376 | 76.6589 | 27.2974 | no |
| 150 | 22 | 10000 | 4.7 | 29.465 | 1203.85 | 27.5967 | 16.1556 | 95.235 | 27.2529 | no |
| 47 | 15 | 4700 | 10 | 26.58 | 1203.29 | 29.3413 | 11.2608 | 76.4142 | 27.2204 | no |
| 100 | 10 | 10000 | 22 | 35.03 | 1199.71 | 21.4846 | 15.5821 | 85.6141 | 27.4752 | no |
| 100 | 10 | 10000 | 15 | 26.58 | 1198.11 | 21.5029 | 15.5846 | 85.6649 | 27.4365 | no |
| 100 | 10 | 10000 | 10 | 21.33 | 1195.58 | 21.5318 | 15.5886 | 85.7451 | 27.3754 | no |
| 150 | 15 | 10000 | 15 | 31.83 | 1192.09 | 26.315 | 16.015 | 92.6921 | 27.0638 | no |
| 47 | 15 | 4700 | 4.7 | 21.015 | 1190.68 | 28.8711 | 11.2942 | 75.5834 | 26.9412 | no |
| 150 | 15 | 10000 | 10 | 26.58 | 1189.39 | 26.3721 | 16.0394 | 92.7987 | 27.0104 | no |
| 22 | 10 | 4700 | 22 | 35.03 | 1188.01 | 34.4812 | 11.7943 | 86.5884 | 26.8455 | no |
| 100 | 10 | 10000 | 4.7 | 15.765 | 1186.86 | 21.6304 | 15.5817 | 86.0184 | 27.1654 | no |
| 22 | 10 | 4700 | 15 | 26.58 | 1186.67 | 34.3943 | 11.8063 | 86.4339 | 26.8114 | no |
| 22 | 10 | 4700 | 10 | 21.33 | 1184.47 | 34.2571 | 11.8257 | 86.1907 | 26.7558 | no |
| 150 | 15 | 10000 | 4.7 | 21.015 | 1180.14 | 26.566 | 16.1224 | 93.1616 | 26.8259 | no |
| 100 | 22 | 4700 | 10 | 35.03 | 1176.27 | 21.8277 | 11.1774 | 71.2397 | 26.594 | no |
| 22 | 10 | 4700 | 4.7 | 15.765 | 1175.19 | 33.7876 | 11.6695 | 85.3654 | 26.5501 | no |
| 47 | 10 | 4700 | 22 | 35.03 | 1166.51 | 30.7112 | 11.1228 | 79.0923 | 26.2737 | no |
| 100 | 22 | 4700 | 4.7 | 29.465 | 1165.8 | 21.3529 | 11.2435 | 71.8239 | 26.3713 | no |
| 47 | 10 | 4700 | 15 | 26.58 | 1164.23 | 30.6243 | 11.1369 | 78.9364 | 26.2428 | no |
| 47 | 10 | 4700 | 10 | 21.33 | 1160.57 | 30.4872 | 11.1598 | 78.691 | 26.1922 | no |
| 150 | 10 | 10000 | 22 | 35.03 | 1156.65 | 24.7717 | 15.9666 | 89.4946 | 26.4127 | no |
| 100 | 15 | 4700 | 15 | 31.83 | 1156.59 | 22.865 | 11.7095 | 69.3522 | 26.0506 | no |
| 150 | 10 | 10000 | 15 | 26.58 | 1154.91 | 24.808 | 15.9803 | 89.5623 | 26.3776 | no |
| 100 | 15 | 4700 | 10 | 26.58 | 1153.59 | 22.7261 | 11.6986 | 69.5159 | 25.9869 | no |
| 47 | 10 | 4700 | 4.7 | 15.765 | 1152.44 | 30.0194 | 11.2426 | 77.8584 | 26.0037 | no |
| 150 | 10 | 10000 | 10 | 21.33 | 1152.16 | 24.8651 | 16.0019 | 89.6688 | 26.3221 | no |

… (3,700 more rows in the original file)

**Sheet: Pairing**

| Transducer assignment, serial 0001 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| TP-114 section 4: 20 °C series resonances within 100 Hz. |   |   |   |   |   |   |   |
| Path | Upstream | Downstream | fs up, kHz | fs down, kHz | Difference, Hz | LR-2611-07 proposal | Reason |
| A | UT-26-0413 | UT-26-0429 | 125.061 | 125.101 | 40.8091 | 0413 / 0429 | As proposed |
| B | UT-26-0415 | UT-26-0422 | 125.481 | 125.399 | 82.1339 | 0412 / 0430 | 0430 rejected. 0412 has no sound partner within 100 Hz (0424 is 101 Hz away), so both units change |
| C | UT-26-0416 | UT-26-0421 | 124.549 | 124.599 | 49.9789 | 0416 / 0421 | As proposed |
| D | UT-26-0426 | UT-26-0418 | 125.78 | 125.711 | 69.0653 | 0418 / 0433 | 0433 rejected, 0426 takes its place. 0426 goes upstream: 5.2 is 0.02 mm/s that way and 0.17 the other, on a short path |
| Unit | Status | Evidence |   |   |   |   |   |
| 0430 | Do not fit | Second resonance in the cold: 125.8 and 134.1 kHz at -40 °C, 8.3 kHz apart, and still there at -10 °C. Absent at 20 °C and above, so the TP-114 20 °C sweep passes it. |   |   |   |   |   |
| 0433 | Do not fit | Changed for good on the way down to -40 °C and did not recover: at 20 °C fs 125.66 to 124.88 kHz, Q 17.6 to 15.5, Rm 418 to 456 Ω. The accepted sweep no longer describes this unit. A bond change is likely; that is an inference. |   |   |   |   |   |
| 0412, 0424 | Spares | Sound at all six steps. The only two spares until February. |   |   |   |   |   |
| With sound units only, 0416/0421, 0415/0422 and 0418/0426 are forced by the 100 Hz rule. The fourth pair can be any two of 0413, 0424 and 0429; 0413/0429 is kept as proposed. |   |   |   |   |   |   |   |
| The rejection rests on the condition of the units. Both would still pass 5.2 and 5.4 in build B on these sweeps, because the matched network hides the difference. I would not put a unit that has shifted once, or that splits in the cold, into a meter that is zeroed once. |   |   |   |   |   |   |   |
| Path | 5.2 worst, mm/s: build A, LR pairs | Build A, released pairs | Build B, LR pairs | Build B, released pairs |   |   |   |
| A | 19.7844 | 19.7844 | 0.0642 | 0.0642 |   |   |   |
| B | 17.9373 | 11.6374 | 0.1765 | 0.0664 |   |   |   |
| C | 6.8391 | 6.8391 | 0.0489 | 0.0489 |   |   |   |
| D | 20.0062 | 16.369 | 0.1978 | 0.0186 |   |   |   |

**Sheet: 5.2 Zero stability**

| Clause 5.2 and dry-cal zero offset, build B, serial 0001 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dT in ns from the solver. Conversions are formulas on the Inputs sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Path | Units up / down | dT -40 °C, ns | dT -10 °C, ns | dT 20 °C, ns | dT 40 °C, ns | dT 60 °C, ns | Zero offset at dry cal, ns (20 °C) |   |   |   |   |
| A | 0413 / 0429 | -1.0031 | -1.0354 | -1.0874 | -1.1239 | -1.157 | -1.0874 |   |   |   |   |
| B | 0415 / 0422 | -1.0817 | -1.17 | -1.2467 | -1.3012 | -1.356 | -1.2467 |   |   |   |   |
| C | 0416 / 0421 | -0.1469 | -0.2323 | -0.2686 | -0.2627 | -0.2414 | -0.2686 |   |   |   |   |
| D | 0426 / 0418 | -0.7185 | -0.7282 | -0.7404 | -0.7484 | -0.7606 | -0.7404 |   |   |   |   |
| Path | Limit, mm/s | Error -40 °C, mm/s | Error -10 °C, mm/s | Error 20 °C, mm/s | Error 40 °C, mm/s | Error 60 °C, mm/s | Worst, mm/s | Share of limit | 99 % of boards, mm/s | Worst of 5000 boards, mm/s | Result |
| A | 1.5 | 0.0549 | 0.0382 | 0 | -0.0318 | -0.0642 | 0.0642 | 0.0428 | 0.9925 | 1.1909 | PASS |
| B | 1.5 | 0.0664 | 0.0348 | 0 | -0.0293 | -0.0622 | 0.0664 | 0.0443 | 0.6176 | 0.9207 | PASS |
| C | 1.5 | 0.049 | 0.0165 | 0 | 0.0032 | 0.0155 | 0.049 | 0.0326 | 0.614 | 0.7864 | PASS |
| D | 1.5 | 0.0143 | 0.009 | 0 | -0.0069 | -0.0186 | 0.0186 | 0.0124 | 0.9784 | 1.301 | PASS |
| Path | 5.2 limit as ns | -40 °C, ± ns | -10 °C, ± ns | 20 °C, ± ns | 40 °C, ± ns | 60 °C, ± ns | Zero offset, low 2.5 % board, ns | Zero offset, high 97.5 % board, ns | Lowest of 5000, ns | Highest of 5000, ns |   |
| A |   | 2.3033 | 2.0409 | 1.8378 | 1.724 | 1.6275 | -10.688 | 8.4299 | -16.3672 | 12.7752 |   |
| B |   | 3.7281 | 3.3034 | 2.9748 | 2.7906 | 2.6344 | -10.9435 | 8.364 | -17.7594 | 15.6185 |   |
| C |   | 3.7281 | 3.3034 | 2.9748 | 2.7906 | 2.6344 | -10.2523 | 9.5868 | -16.9469 | 15.5633 |   |
| D |   | 2.3033 | 2.0409 | 1.8378 | 1.724 | 1.6275 | -10.628 | 8.9401 | -17.2973 | 16.2528 |   |
| Enter the offset with its sign: the register is subtracted from dT, and dT = t\_up - t\_dn. The nominal figure is about 1 ns, but part tolerance on one board can move it by about ±10 ns (95 %). A dry-cal reading outside about ±18 ns is beyond anything in 5000 simulated boards and points to a wrong … |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 5.3 Signal**

| Clause 5.3, peak across R17, build B, serial 0001, nominal parts |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Path | Direction | -40 °C, µV | -10 °C, µV | 20 °C, µV | 40 °C, µV | 60 °C, µV | Lowest, µV | dB over floor | Floor met? | Short of 6 dB goal by, dB | Highest at 1480 psig, mV (limit 60) |
| A | up receives | 649.114 | 654.444 | 662.826 | 670.679 | 677.107 | 649.114 | 8.2876 | PASS | 0 | 8.9361 |
| A | down receives | 648.755 | 654.043 | 662.372 | 670.228 | 676.601 | 648.755 | 8.2828 | PASS | 0 | 8.9361 |
| B | up receives | 414.658 | 418.02 | 424.336 | 429.488 | 433.918 | 414.658 | 4.395 | PASS | 1.605 | 5.6721 |
| B | down receives | 414.442 | 417.776 | 424.085 | 429.248 | 433.647 | 414.442 | 4.3905 | PASS | 1.6095 | 5.6721 |
| C | up receives | 423.043 | 425.792 | 430.352 | 435.279 | 439.028 | 423.043 | 4.5689 | PASS | 1.4311 | 5.7656 |
| C | down receives | 422.976 | 425.695 | 430.218 | 435.11 | 438.832 | 422.976 | 4.5675 | PASS | 1.4325 | 5.7656 |
| D | up receives | 608.747 | 615.955 | 623.65 | 633.935 | 642.106 | 608.747 | 7.7299 | PASS | 0 | 8.4856 |
| D | down receives | 608.462 | 615.638 | 623.331 | 633.607 | 641.804 | 608.462 | 7.7259 | PASS | 0 | 8.4856 |
| 100 psig columns. The loop could not go below 150 psig, so 100 psig is an extrapolation with the fitted power law. A straight-line fit would give path B 5 % more. |   |   |   |   |   |   |   |   |   |   |   |
| Direction of the FL-26-118 readings is not stated; the mean of the two directions was used. If he read the stronger one, signal is 3 % lower. With the 3 % temperature allowance as well, path B worst case is about 390 µV, still 3.9 dB over the floor. |   |   |   |   |   |   |   |   |   |   |   |
| Build A gave about 1300 to 1440 µV on path B with the same units, so build B has about 10 dB less signal at the same pressure. The AGC makes it up; random jitter will rise. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 5.4 Replacement**

| Clause 5.4, one unit replaced without re-zeroing, build B |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Path reading after the change, mm/s, against the zero taken with the original pair at 20 °C. Limit 6.0 mm/s. All accepted units tried, including 0430 and 0433. |   |   |   |   |   |   |   |   |   |   |   |
| Path | End | Unit taken out | Unit fitted | -40 °C | -10 °C | 20 °C | 40 °C | 60 °C | Worst, mm/s | At, °C | Result |
| A | upstream | UT-26-0413 | UT-26-0412 | 0.3049 | 0.2637 | 0.2252 | 0.2123 | 0.2115 | 0.3049 | -40 | PASS |
| A | upstream | UT-26-0413 | UT-26-0415 | 0.1541 | 0.1019 | 0.0345 | -0.0171 | -0.0699 | 0.1541 | -40 | PASS |
| A | upstream | UT-26-0413 | UT-26-0416 | 0.318 | 0.3343 | 0.3599 | 0.3924 | 0.4305 | 0.4305 | 60 | PASS |
| A | upstream | UT-26-0413 | UT-26-0418 | 0.2682 | 0.1866 | 0.0888 | 0.0224 | -0.0375 | 0.2682 | -40 | PASS |
| A | upstream | UT-26-0413 | UT-26-0421 | -0.0115 | -0.0332 | -0.0626 | -0.0829 | -0.104 | 0.104 | 60 | PASS |
| A | upstream | UT-26-0413 | UT-26-0422 | 0.4759 | 0.4736 | 0.4652 | 0.4691 | 0.4829 | 0.4829 | 60 | PASS |
| A | upstream | UT-26-0413 | UT-26-0424 | 0.2002 | 0.1695 | 0.1336 | 0.1167 | 0.0986 | 0.2002 | -40 | PASS |
| A | upstream | UT-26-0413 | UT-26-0426 | 0.1817 | 0.1449 | 0.0847 | 0.0374 | -0.0142 | 0.1817 | -40 | PASS |
| A | upstream | UT-26-0413 | UT-26-0430 | 0.1934 | 0.2684 | 0.0612 | 0.0378 | 0.0162 | 0.2684 | -10 | PASS |
| A | upstream | UT-26-0413 | UT-26-0433 | 0.1462 | 0.1428 | 0.0868 | 0.129 | 0.1277 | 0.1462 | -40 | PASS |
| A | downstream | UT-26-0429 | UT-26-0412 | 0.0606 | 0.0644 | 0.0475 | 0.0224 | -0.0097 | 0.0644 | -10 | PASS |
| A | downstream | UT-26-0429 | UT-26-0415 | 0.2002 | 0.2137 | 0.2241 | 0.2369 | 0.2563 | 0.2563 | 60 | PASS |
| A | downstream | UT-26-0429 | UT-26-0416 | 0.0553 | 0.0049 | -0.0716 | -0.1378 | -0.204 | 0.204 | 60 | PASS |
| A | downstream | UT-26-0429 | UT-26-0418 | 0.0919 | 0.1346 | 0.1751 | 0.2018 | 0.2268 | 0.2268 | 60 | PASS |
| A | downstream | UT-26-0429 | UT-26-0421 | 0.3658 | 0.3438 | 0.3106 | 0.2881 | 0.2719 | 0.3658 | -40 | PASS |
| A | downstream | UT-26-0429 | UT-26-0422 | -0.0978 | -0.1296 | -0.1717 | -0.2092 | -0.2512 | 0.2512 | 60 | PASS |
| A | downstream | UT-26-0429 | UT-26-0424 | 0.16 | 0.1526 | 0.1323 | 0.111 | 0.0961 | 0.16 | -40 | PASS |
| A | downstream | UT-26-0429 | UT-26-0426 | 0.1661 | 0.1648 | 0.1692 | 0.179 | 0.1994 | 0.1994 | 60 | PASS |
| A | downstream | UT-26-0429 | UT-26-0430 | 0.3328 | 0.1376 | 0.197 | 0.1804 | 0.167 | 0.3328 | -40 | PASS |
| A | downstream | UT-26-0429 | UT-26-0433 | 0.2157 | 0.1806 | 0.1749 | 0.1041 | 0.0756 | 0.2157 | -40 | PASS |
| B | upstream | UT-26-0415 | UT-26-0412 | 0.1618 | 0.1388 | 0.1228 | 0.1173 | 0.1158 | 0.1618 | -40 | PASS |
| B | upstream | UT-26-0415 | UT-26-0413 | 0.0115 | 0.0004 | -0.0174 | -0.035 | -0.0555 | 0.0555 | 60 | PASS |
| B | upstream | UT-26-0415 | UT-26-0416 | 0.1756 | 0.1868 | 0.2086 | 0.2297 | 0.251 | 0.251 | 60 | PASS |
| B | upstream | UT-26-0415 | UT-26-0418 | 0.1319 | 0.0834 | 0.0319 | -0.0051 | -0.0407 | 0.1319 | -40 | PASS |
| B | upstream | UT-26-0415 | UT-26-0421 | -0.0259 | -0.0397 | -0.0523 | -0.0633 | -0.0777 | 0.0777 | 60 | PASS |
| B | upstream | UT-26-0415 | UT-26-0424 | 0.0989 | 0.0809 | 0.0654 | 0.0571 | 0.045 | 0.0989 | -40 | PASS |
| B | upstream | UT-26-0415 | UT-26-0426 | 0.0817 | 0.0589 | 0.0286 | 0.0021 | -0.0295 | 0.0817 | -40 | PASS |
| B | upstream | UT-26-0415 | UT-26-0429 | 0.166 | 0.1553 | 0.1527 | 0.1522 | 0.1524 | 0.166 | -40 | PASS |
| B | upstream | UT-26-0415 | UT-26-0430 | 0.0708 | 0.1371 | 0.0219 | 0.0096 | -0.0047 | 0.1371 | -10 | PASS |
| B | upstream | UT-26-0415 | UT-26-0433 | 0.0696 | 0.0672 | 0.031 | 0.0661 | 0.0646 | 0.0696 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0412 | 0.1648 | 0.1535 | 0.1329 | 0.1107 | 0.0836 | 0.1648 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0413 | 0.3115 | 0.2828 | 0.261 | 0.2504 | 0.2429 | 0.3115 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0416 | 0.1582 | 0.1136 | 0.0568 | 0.0098 | -0.0379 | 0.1582 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0418 | 0.1882 | 0.202 | 0.2176 | 0.2277 | 0.2359 | 0.2359 | 60 | PASS |
| B | downstream | UT-26-0422 | UT-26-0421 | 0.3527 | 0.3247 | 0.2941 | 0.2738 | 0.2571 | 0.3527 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0424 | 0.2264 | 0.2082 | 0.1862 | 0.1668 | 0.1507 | 0.2264 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0426 | 0.2341 | 0.2201 | 0.214 | 0.2144 | 0.2206 | 0.2341 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0429 | 0.161 | 0.1375 | 0.1047 | 0.0788 | 0.0522 | 0.161 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0430 | 0.3795 | 0.2148 | 0.2255 | 0.2087 | 0.1934 | 0.3795 | -40 | PASS |
| B | downstream | UT-26-0422 | UT-26-0433 | 0.2582 | 0.2237 | 0.217 | 0.1623 | 0.1386 | 0.2582 | -40 | PASS |
| C | upstream | UT-26-0416 | UT-26-0412 | 0.0443 | -0.0247 | -0.082 | -0.1073 | -0.1193 | 0.1193 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0413 | -0.1036 | -0.1581 | -0.2173 | -0.2564 | -0.2902 | 0.2902 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0415 | -0.0444 | -0.1222 | -0.2004 | -0.252 | -0.2987 | 0.2987 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0418 | 0.0277 | -0.0673 | -0.1639 | -0.2245 | -0.2753 | 0.2753 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0422 | 0.1462 | 0.1013 | 0.0622 | 0.0468 | 0.0433 | 0.1462 | -40 | PASS |
| C | upstream | UT-26-0416 | UT-26-0424 | -0.0182 | -0.0812 | -0.1381 | -0.1669 | -0.1907 | 0.1907 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0426 | -0.0238 | -0.0926 | -0.1672 | -0.217 | -0.264 | 0.264 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0429 | 0.0479 | -0.0079 | -0.0517 | -0.0724 | -0.0836 | 0.0836 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0430 | 0.0453 | 0.001 | -0.1806 | -0.2133 | -0.2392 | 0.2392 | 60 | PASS |
| C | upstream | UT-26-0416 | UT-26-0433 | -0.0509 | -0.0955 | -0.1669 | -0.1569 | -0.1711 | 0.1711 | 60 | PASS |
| C | downstream | UT-26-0421 | UT-26-0412 | -0.1208 | -0.1397 | -0.1513 | -0.154 | -0.1557 | 0.1557 | 60 | PASS |
| C | downstream | UT-26-0421 | UT-26-0413 | 0.0134 | -0.0183 | -0.026 | -0.0141 | 0.006 | 0.026 | 20 | PASS |
| C | downstream | UT-26-0421 | UT-26-0415 | -0.0335 | -0.0419 | -0.0308 | -0.0064 | 0.0267 | 0.0419 | -10 | PASS |
| C | downstream | UT-26-0421 | UT-26-0418 | -0.0927 | -0.0861 | -0.062 | -0.033 | -0.0006 | 0.0927 | -40 | PASS |
| C | downstream | UT-26-0421 | UT-26-0422 | -0.2116 | -0.2495 | -0.2757 | -0.2866 | -0.296 | 0.296 | 60 | PASS |
| C | downstream | UT-26-0421 | UT-26-0424 | -0.0641 | -0.0873 | -0.0976 | -0.0958 | -0.0853 | 0.0976 | 20 | PASS |
| C | downstream | UT-26-0421 | UT-26-0426 | -0.0534 | -0.0698 | -0.0614 | -0.0383 | -0.0046 | 0.0698 | -10 | PASS |

… (24 more rows in the original file)

**Sheet: 5.5 Tolerance**

| Clause 5.5, Monte Carlo, build B, 5000 boards |   |   |   |   |   |
|---|---|---|---|---|---|
| Seed 2026. Uniform inside tolerance. All paths, all five temperatures, all replacements on every board. |   |   |   |   |   |
| mm/s | Path A | Path B | Path C | Path D | Worst path |
| 5.2 median board | 0.295 | 0.183 | 0.1901 | 0.2717 | 0.4698 |
| 5.2 99 % of boards are below | 0.9925 | 0.6176 | 0.614 | 0.9784 | 1.0423 |
| 5.2 worst of 5000 | 1.1909 | 0.9207 | 0.7864 | 1.301 | 1.301 |
| 5.4 median board, worst replacement | 0.7979 | 0.5527 | 0.4672 | 0.8687 | 1.0294 |
| 5.4 99 % of boards are below | 1.6674 | 1.0957 | 0.9791 | 1.8203 | 1.8354 |
| 5.4 worst of 5000 | 2.1035 | 1.3682 | 1.2324 | 2.2003 | 2.2003 |
| Boards passing | Passing | Of | Yield | Limit | Result |
| 5.2 and 5.4, serial 0001 pairs | 5000 | 5000 | 1 | 0.99 | PASS |
| 5.2 and 5.4, any two of the ten sound units on any path | 5000 | 5000 | 1 | 0.99 | PASS |
| 5.2 and 5.4, any two of the twelve, 0430 and 0433 included | 4995 | 5000 | 0.999 | 0.99 | PASS |
| With no failures in 5000, the true yield is above 99.9 % at 95 % confidence for these tolerance assumptions. |   |   |   |   |   |
| Varied | Range |   |   |   | Applied |
| R14, R17 | ±1 % |   |   |   | each channel |
| C21, C22 (C0G) | ±5 % |   |   |   | each channel |
| R9 | ±1 % |   |   |   | each channel |
| U4 output resistance | 3 to 5 Ω |   |   |   | per path package, ±0.1 Ω channel |
| U5A on resistance at 25 °C | 13 to 20 Ω |   |   |   | per path package, ±0.25 Ω channel |
| U5B on resistance at 25 °C | 36 to 56 Ω |   |   |   | per path package, ±0.5 Ω channel |

**Sheet: Cross-checks**

| Cross-checks on build B |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 1. What the options sheet gives no tolerance for |   |   |   |   |   |   |   |   |
| Change | 5.2 A, mm/s | B | C | D | Zero A, ns | B | C | D |
| Nominal | 0.0642 | 0.0664 | 0.0489 | 0.0186 | -1.0874 | -1.2467 | -0.2686 | -0.7404 |
| Harness 110 pF/m +10 % | 0.0669 | 0.0717 | 0.051 | 0.0243 | -1.1526 | -1.3091 | -0.3365 | -0.8038 |
| Harness 110 pF/m -10 % | 0.061 | 0.0608 | 0.0467 | 0.0141 | -1.0205 | -1.1823 | -0.1988 | -0.6749 |
| U6 input 68 pF +30 % | 0.2494 | 0.1764 | 0.1173 | 0.2034 | -0.7964 | -0.9995 | -0.1794 | -0.5261 |
| U6 input 68 pF -30 % | 0.1383 | 0.0428 | 0.2158 | 0.1739 | -1.3727 | -1.4868 | -0.3569 | -0.9511 |
| Clamp 330 pF +20 % | 0.0617 | 0.067 | 0.0393 | 0.0207 | -1.0497 | -1.2128 | -0.2516 | -0.7137 |
| Clamp 330 pF -20 % | 0.0669 | 0.0657 | 0.0591 | 0.0164 | -1.1238 | -1.2788 | -0.2856 | -0.7664 |
| U5 off capacitance x 2 | 0.0978 | 0.0906 | 0.0327 | 0.0561 | -0.9953 | -1.1594 | -0.2421 | -0.674 |
| Harness 0.9 m upstream, 10 m downstream (larger bodies) | 0.2956 | 0.2078 | 0.1965 | 0.286 | -3.7448 | -3.8331 | -3.0996 | -3.5335 |
| Drive idles at -12 V instead of 0 V | 0.0642 | 0.0668 | 0.0482 | 0.019 | -1.0877 | -1.2466 | -0.2702 | -0.7408 |
| 2. The delivered SPICE decks, solved step by step in time, against the frequency-domain solver behind this workbook |   |   |   |   |   |   |   |   |
| Case | dT deck, ns | dT solver, ns | Difference, ns | Peak deck, µV | Peak solver, µV |   |   |   |
| Path A, -40 °C, 0413 / 0429 | -1.0021 | -1.0031 | 0.0009 | 649.539 | 649.114 |   |   |   |
| Path B, -40 °C, 0415 / 0422 | -1.0804 | -1.0817 | 0.0012 | 414.56 | 414.658 |   |   |   |
| Path C, -40 °C, 0416 / 0421 | -0.1462 | -0.1469 | 0.0007 | 423.006 | 423.043 |   |   |   |
| Path D, -40 °C, 0426 / 0418 | -0.7175 | -0.7185 | 0.0009 | 608.931 | 608.747 |   |   |   |
| Path A, -10 °C, 0413 / 0429 | -1.0345 | -1.0354 | 0.0009 | 654.577 | 654.444 |   |   |   |
| Path B, -10 °C, 0415 / 0422 | -1.1688 | -1.17 | 0.0013 | 418.392 | 418.02 |   |   |   |
| Path C, -10 °C, 0416 / 0421 | -0.2315 | -0.2323 | 0.0008 | 426.026 | 425.792 |   |   |   |
| Path D, -10 °C, 0426 / 0418 | -0.7273 | -0.7282 | 0.0009 | 615.971 | 615.955 |   |   |   |
| Path A, 20 °C, 0413 / 0429 | -1.0864 | -1.0874 | 0.001 | 663.201 | 662.826 |   |   |   |
| Path B, 20 °C, 0415 / 0422 | -1.2454 | -1.2467 | 0.0012 | 424.209 | 424.336 |   |   |   |
| Path C, 20 °C, 0416 / 0421 | -0.2678 | -0.2686 | 0.0008 | 430.727 | 430.352 |   |   |   |
| Path D, 20 °C, 0426 / 0418 | -0.7395 | -0.7404 | 0.0009 | 624.202 | 623.65 |   |   |   |
| Path A, 40 °C, 0413 / 0429 | -1.123 | -1.1239 | 0.0009 | 670.777 | 670.679 |   |   |   |
| Path B, 40 °C, 0415 / 0422 | -1.2999 | -1.3012 | 0.0013 | 429.429 | 429.488 |   |   |   |
| Path C, 40 °C, 0416 / 0421 | -0.2618 | -0.2627 | 0.0009 | 435.445 | 435.279 |   |   |   |
| Path D, 40 °C, 0426 / 0418 | -0.7475 | -0.7484 | 0.0009 | 633.928 | 633.935 |   |   |   |
| Path A, 60 °C, 0413 / 0429 | -1.156 | -1.157 | 0.0009 | 677.879 | 677.107 |   |   |   |
| Path B, 60 °C, 0415 / 0422 | -1.3547 | -1.356 | 0.0013 | 434.016 | 433.918 |   |   |   |
| Path C, 60 °C, 0416 / 0421 | -0.2406 | -0.2414 | 0.0008 | 439.156 | 439.028 |   |   |   |
| Path D, 60 °C, 0426 / 0418 | -0.7597 | -0.7606 | 0.0009 | 641.968 | 642.106 |   |   |   |
| The decks were run with a small netlist reader and trapezoidal solver that takes only the .cir text, at 20 ns steps. Neither LTspice nor ngspice was available. The same reader returns 1.48 mV from the DR2 deck, as noted in that file. |   |   |   |   |   |   |   |   |
| The frequency-domain solver also returns 1.48 mV peak and zero dT for the DR2 circuit. |   |   |   |   |   |   |   |   |
