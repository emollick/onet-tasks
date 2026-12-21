# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_smpe\_list\_zos\_zones.txt

[Open the file](inputs/01_smpe_list_zos_zones.txt) · text, 51 KB

```
 SET BDY(MVST100) .
 LIST SYSMODS .
 SET BDY(MVST200) .
 LIST SYSMODS .

1PAGE 0001  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 LCRAC01  TYPE            = USERMOD
          STATUS          = REC  APP
          FMID            = HRF77E0
          DATE/TIME REC   = 26.015   14:02:11
                    INS   = 26.015   14:02:11
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ95833
          SRC             = ICHRDSNT

 LCSMF01  TYPE            = USERMOD
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.015   14:02:11
                    INS   = 26.015   14:02:11
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ95718
          SRC             = IEFACTRT

 UJ94828  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   13:57:11
                    INS   = 26.015   13:29:12
          REWORK          = 2025193
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65726
          MOD             = EZBICLX2  EZAFGESD

 UJ94829  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   20:44:00
                    INS   = 26.015   13:04:33
          REWORK          = 2025194
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66595
          MOD             = IEAV2DAR  CSVLTGG3  CSVLT02M

 UJ94838  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   15:08:14
                    INS   = 26.015   13:25:43
          REWORK          = 2025195
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65739
          MOD             = IDA0CBPN  IGWNMNPK  IGWNMD31

1PAGE 0002  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ94840  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HRF77E0
          DATE/TIME REC   = 26.014   10:38:11
                    INS   = 26.015   13:11:44
          REWORK          = 2025195
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65817
          MOD             = IRRC1X2E

 UJ94854  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HRF77E0
          DATE/TIME REC   = 26.014   13:42:27
                    INS   = 26.015   13:32:26
          REWORK          = 2025197
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66513
          MOD             = IRRRD3NV  IRRRR2AK  ICHRCLDR

 UJ94859  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   10:07:29
                    INS   = 26.015   13:12:19
          REWORK          = 2025198
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65511
          MOD             = HASPNGKK  HASPA1E3

 UJ94868  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   10:57:15
                    INS   = 26.015   13:25:03
          REWORK          = 2025199
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66508
          MOD             = IGDADRDB  IDA02CEE

 UJ94874  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   11:14:11
                    INS   = 26.015   13:32:56
          REWORK          = 2025200
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94829
          SUPING  VER(001)= AA66486
          MOD             = IGVVLTXX  BPXNBBVB

1PAGE 0003  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ94934  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   18:33:29
                    INS   = 26.015   13:04:15
          REWORK          = 2025208
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65582
          MOD             = CSVLMPKN  IGVVTSKB

 UJ94935  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   21:31:45
                    INS   = 26.015   13:37:01
          REWORK          = 2025209
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66752
          MOD             = IDA0GAP0  IDA0TXEK  IDA0TGCN

 UJ94951  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   14:30:32
                    INS   = 26.015   13:28:32
          REWORK          = 2025211
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65428
          MOD             = BPXNG02M  ISGQXAX0

 UJ94962  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   10:24:00
                    INS   = 26.015   13:08:31
          REWORK          = 2025212
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66095
          MOD             = IGGPBPPS  IDA03M2G  IGWNPCB3

 UJ94972  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   14:56:19
                    INS   = 26.015   13:12:08
          REWORK          = 2025214
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65461
          MOD             = EZBT3LMS  EZBIRSGL

1PAGE 0004  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ94985  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   10:06:35
                    INS   = 26.015   13:05:56
          REWORK          = 2025216
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65624
          MOD             = HASJTXSS

 UJ94986  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   14:18:21
                    INS   = 26.015   13:37:05
          REWORK          = 2025216
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65796
          MOD             = HASPCVNG  HASPAP2T  HASJVCL3

 UJ95001  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   13:32:01
                    INS   = 26.015   13:17:27
          REWORK          = 2025218
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94838
          SUPING  VER(001)= AA65719
          MOD             = IGDAXXE1  IDA02RCM

 UJ95022  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   13:36:20
                    INS   = 26.015   13:33:45
          REWORK          = 2025221
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94829
          SUPING  VER(001)= AA66711
          MOD             = IXCLTPXC

 UJ95034  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   13:19:43
                    INS   = 26.015   13:28:10
          REWORK          = 2025223
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94828
          SUPING  VER(001)= AA66329
          MOD             = EZBTKNGR  EZBT31S3  EZAFENCC

1PAGE 0005  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ95068  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   20:36:50
                    INS   = 26.015   13:31:33
          REWORK          = 2025227
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65510
          MOD             = EZAF2TKL  EZAF0KER  EZBTNDLE

 UJ95087  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   15:02:40
                    INS   = 26.015   13:25:26
          REWORK          = 2025230
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94829
          SUPING  VER(001)= AA65927
          MOD             = CSVLV1BN  IXCLK0T2

 UJ95108  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   20:14:59
                    INS   = 26.015   13:23:27
          REWORK          = 2025233
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66833
          MOD             = EZBIDCLR  EZBTE3KK

 UJ95124  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   13:02:03
                    INS   = 26.015   13:30:52
          REWORK          = 2025235
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66667
          MOD             = IGWNVBAR  IGWNCVPA

 UJ95154  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   16:28:44
                    INS   = 26.015   13:24:15
          REWORK          = 2025240
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94985
          SUPING  VER(001)= AA66474
          MOD             = HASJ3VNE

1PAGE 0006  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ95167  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   16:03:47
                    INS   = 26.015   13:22:05
          REWORK          = 2025241
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ95068
          SUPING  VER(001)= AA65270
          MOD             = EZAFK2PD  EZBTSB12

 UJ95175  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   08:22:35
                    INS   = 26.015   13:23:09
          REWORK          = 2025243
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66295
          MOD             = EZAFBGXN  EZAFKLDL

 UJ95181  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   20:42:14
                    INS   = 26.015   13:16:59
          REWORK          = 2025243
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94859
          SUPING  VER(001)= AA66957
          MOD             = HASPBVKB  HASPLS2D

 UJ95212  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   15:58:08
                    INS   = 26.015   13:05:27
          REWORK          = 2025248
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65682
          MOD             = EZAFRKBK  EZBTBCN3  EZBTDTEE

 UJ95218  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   19:32:43
                    INS   = 26.015   13:28:02
          REWORK          = 2025249
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94985
          SUPING  VER(001)= AA66790
          MOD             = HASJKLDA  HASJLLRE

1PAGE 0007  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ95284  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   20:57:30
                    INS   = 26.015   13:12:47
          REWORK          = 2025258
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66179
          MOD             = IXCLKLPG  BPXNK1V0  IXCLPRED

 UJ95301  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   17:39:18
                    INS   = 26.015   13:23:43
          REWORK          = 2025260
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65707
          MOD             = IXCLK0SS

 UJ95354  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   19:18:33
                    INS   = 26.015   13:09:56
          REWORK          = 2025268
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65828
          MOD             = EZBIVVGX  EZAF2DLS

 UJ95367  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   15:12:17
                    INS   = 26.015   13:40:58
          REWORK          = 2025270
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65214
          MOD             = IEAVETSM  IGVVC3CC  ISGQTRGE

 UJ95375  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   21:20:10
                    INS   = 26.015   13:04:02
          REWORK          = 2025271
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66146
          MOD             = HASC33G2

1PAGE 0008  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ95379  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   14:58:38
                    INS   = 26.015   13:16:44
          REWORK          = 2025272
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66555
          MOD             = HASJXTMV  HASPMKES

 UJ95380  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   16:47:25
                    INS   = 26.015   13:15:30
          REWORK          = 2025272
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65621
          MOD             = EZBI3PKB  EZBTT21R

 UJ95398  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   21:44:24
                    INS   = 26.015   13:40:44
          REWORK          = 2025274
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94985
          SUPING  VER(001)= AA65562
          MOD             = HASCGGDD  HASCD1AV

 UJ95410  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   21:41:02
                    INS   = 26.015   13:19:43
          REWORK          = 2025276
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94874
          SUPING  VER(001)= AA65400
          MOD             = IXCLENDX  IEAV0L0T

 UJ95413  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   13:20:56
                    INS   = 26.015   13:23:58
          REWORK          = 2025276
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94962
          SUPING  VER(001)= AA66046
          MOD             = IGGPRTTG  IGGPEKN2

1PAGE 0009  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ95427  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   13:28:25
                    INS   = 26.015   13:29:23
          REWORK          = 2025278
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94868
          SUPING  VER(001)= AA66605
          MOD             = IGDAS3BV  IGGP0RVV

 UJ95479  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   20:34:21
                    INS   = 26.015   13:29:55
          REWORK          = 2025286
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ95218
          SUPING  VER(001)= AA65252
          MOD             = HASPMN10  HASPMRBK

 UJ95484  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   12:12:23
                    INS   = 26.015   13:29:10
          REWORK          = 2025286
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ94838
          SUPING  VER(001)= AA66908
          MOD             = IGGPCDBP  IGWN3T32

 UJ95501  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   12:31:20
                    INS   = 26.015   13:15:44
          REWORK          = 2025289
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66660
          MOD             = CSVL10KX  BPXND0BK

 UJ95512  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   19:43:49
                    INS   = 26.015   13:30:33
          REWORK          = 2025330
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66608
          MOD             = IGGPMED1

1PAGE 0010  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ95597  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HIP6310
          DATE/TIME REC   = 26.014   08:52:21
                    INS   = 26.015   13:30:13
          REWORK          = 2025302
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ95354
          SUPING  VER(001)= AA66942
          MOD             = EZBIMCGN  EZBTGK02  EZBTM01P

 UJ95604  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HJE77E0
          DATE/TIME REC   = 26.014   10:06:53
                    INS   = 26.015   13:12:01
          REWORK          = 2025330
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66920
          MOD             = HASJBCSB

 UJ95620  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   18:19:13
                    INS   = 26.015   13:32:25
          REWORK          = 2025306
          SREL    VER(001)= Z038
          PRE     VER(001)= UJ95413
          SUPING  VER(001)= AA65905
          MOD             = IGGPM3AT

 UJ95645  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HDZ3310
          DATE/TIME REC   = 26.014   10:30:41
                    INS   = 26.015   13:24:28
          REWORK          = 2025309
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA65729
          MOD             = IDA0LKCD

 UJ95671  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   20:50:10
                    INS   = 26.015   13:19:13
          REWORK          = 2025313
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA66938
          MOD             = BPXNRLSS  ISGQXLTK

1PAGE 0011  - NOW SET TO TARGET ZONE MVST100    DATE 05/12/26  TIME 06:31:08   SMP/E 37.04   SMPLIST  OUTPUT

 MVST100     SYSMOD ENTRIES

 NAME

 UJ95679  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = HBB77E0
          DATE/TIME REC   = 26.014   19:21:43
                    INS   = 26.015   13:23:10
          REWORK          = 2025314
          SREL    VER(001)= Z038

… (the rest is in the original file)
```

## 02\_smpe\_list\_mom\_zones.txt

[Open the file](inputs/02_smpe_list_mom_zones.txt) · text, 8 KB

```
 SET BDY(MOMT100) .
 LIST SYSMODS MOD .
 SET BDY(MOMT200) .
 LIST SYSMODS MOD .
 SET BDY(MOMD100) .
 LIST SYSMODS MOD .

1PAGE 0001  - NOW SET TO TARGET ZONE MOMT100    DATE 05/12/26  TIME 06:32:40   SMP/E 37.04   SMPLIST  OUTPUT

 MOMT100     SYSMOD ENTRIES

 NAME

 LCMOM01  TYPE            = USERMOD
          STATUS          = REC  APP
          FMID            = CMOM610
          DATE/TIME REC   = 26.015   15:20:06
                    INS   = 26.015   15:20:06
          SREL    VER(001)= Z038
          PRE     VER(001)= MP40105
          ZAP             = MOMDGRT

 MP40105  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = CMOM610
          DATE/TIME REC   = 26.014   19:30:52
                    INS   = 26.015   13:30:23
          REWORK          = 2026012
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA10388
          MOD             = MOMDGRT   MOMMAIN   MOMWTR

 MP40122  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = CMOM610
          DATE/TIME REC   = 26.014   22:12:27
                    INS   = 26.015   13:25:01
          REWORK          = 2026013
          SREL    VER(001)= Z038
          PRE     VER(001)= MP40105
          SUPING  VER(001)= AA10410
          MOD             = MOMOPER

 MP40198  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = CMOM610
          DATE/TIME REC   = 26.103   22:32:20
                    INS   = 26.106   10:17:31
          REWORK          = 2026082
          SREL    VER(001)= Z038
          PRE     VER(001)= MP40105
          SUPING  VER(001)= AA10502
          MOD             = MOMJ2IF

1PAGE 0002  - NOW SET TO TARGET ZONE MOMT100    DATE 05/12/26  TIME 06:32:40   SMP/E 37.04   SMPLIST  OUTPUT

 MOMT100     MOD ENTRIES

 NAME

 MOMCKRD  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMDGRT  LASTUPD         = LCMOM01  TYPE=UPD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40105
          UMID            = LCMOM01
          LMOD            = MOMROUTE

 MOMJ2IF  LASTUPD         = MP40198  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40198
          LMOD            = MOMJ2IF

 MOMMAIN  LASTUPD         = MP40105  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40105
          LMOD            = MOMMAIN

 MOMOPER  LASTUPD         = MP40122  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40122
          LMOD            = MOMMAIN

 MOMSSI80 LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMWTR   LASTUPD         = MP40105  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40105
          LMOD            = MOMMAIN

 GIM20501I    LIST PROCESSING IS COMPLETE. THE HIGHEST RETURN CODE WAS 00.

1PAGE 0003  - NOW SET TO TARGET ZONE MOMT200    DATE 05/12/26  TIME 06:32:40   SMP/E 37.04   SMPLIST  OUTPUT

 MOMT200     SYSMOD ENTRIES

 NAME

 LCMOM01  TYPE            = USERMOD
          STATUS          = REC  APP
          FMID            = CMOM610
          DATE/TIME REC   = 26.028   11:03:52
                    INS   = 26.028   11:03:52
          SREL    VER(001)= Z038
          PRE     VER(001)= MP40105
          ZAP             = MOMDGRT

 MP40105  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = CMOM610
          DATE/TIME REC   = 26.014   19:30:52
                    INS   = 26.028   09:28:28
          REWORK          = 2026012
          SREL    VER(001)= Z038
          SUPING  VER(001)= AA10388
          MOD             = MOMDGRT   MOMMAIN   MOMWTR

 MP40122  TYPE            = PTF
          STATUS          = REC  APP
          FMID            = CMOM610
          DATE/TIME REC   = 26.014   22:12:27
                    INS   = 26.028   09:18:00
          REWORK          = 2026013
          SREL    VER(001)= Z038
          PRE     VER(001)= MP40105
          SUPING  VER(001)= AA10410
          MOD             = MOMOPER

1PAGE 0004  - NOW SET TO TARGET ZONE MOMT200    DATE 05/12/26  TIME 06:32:40   SMP/E 37.04   SMPLIST  OUTPUT

 MOMT200     MOD ENTRIES

 NAME

 MOMCKRD  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMDGRT  LASTUPD         = LCMOM01  TYPE=UPD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40105
          UMID            = LCMOM01
          LMOD            = MOMROUTE

 MOMJ2IF  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMMAIN  LASTUPD         = MP40105  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40105
          LMOD            = MOMMAIN

 MOMOPER  LASTUPD         = MP40122  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40122
          LMOD            = MOMMAIN

 MOMSSI80 LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMWTR   LASTUPD         = MP40105  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = MP40105
          LMOD            = MOMMAIN

 GIM20501I    LIST PROCESSING IS COMPLETE. THE HIGHEST RETURN CODE WAS 00.

1PAGE 0005  - NOW SET TO DLIB ZONE MOMD100    DATE 05/12/26  TIME 06:32:41   SMP/E 37.04   SMPLIST  OUTPUT

 MOMD100     SYSMOD ENTRIES

 NAME

 CMOM610  TYPE            = FUNCTION
          STATUS          = REC  ACC
          DATE/TIME REC   = 25.297   10:44:19
                    INS   = 25.304   13:08:55
          SREL    VER(001)= Z038

1PAGE 0006  - NOW SET TO DLIB ZONE MOMD100    DATE 05/12/26  TIME 06:32:41   SMP/E 37.04   SMPLIST  OUTPUT

 MOMD100     MOD ENTRIES

 NAME

 MOMCKRD  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMDGRT  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMROUTE

 MOMJ2IF  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMMAIN  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMMAIN

 MOMOPER  LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMMAIN

 MOMSSI80 LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMJ2IF

 MOMWTR   LASTUPD         = CMOM610  TYPE=ADD
          LIBRARIES       = DISTLIB=AMOMMOD
          FMID            = CMOM610
          RMID            = CMOM610
          LMOD            = MOMMAIN

 GIM20501I    LIST PROCESSING IS COMPLETE. THE HIGHEST RETURN CODE WAS 00.
```

## 03\_received\_ptf\_mcs.txt

[Open the file](inputs/03_received_ptf_mcs.txt) · text, 31 KB

```
 SMPPTS PRINT - SERVICE RECEIVED SINCE THE JANUARY REFRESH          SMPE.MIA.GLOBAL.CSI
 12 MAY 2026 06:22   44 MEMBERS   ELEMENT TEXT IS IN RELFILES AND IS NOT PRINTED

++PTF(UJ95877)  REWORK(2026051).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67015 - PDSE MEMBER DIRECTORY DAMAGED WHEN TWO
                SYSTEMS EXTEND THE SAME DATA SET
                Two systems extending one PDSE at the same moment
                could write the same index page. ABEND0F4 RSN at next
                OPEN.
     COMPONENT: 5695DF115
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HDZ3310)
            PRE(UJ95512)
            SUP(AA67015).
++HOLD(UJ95877) SYSTEM FMID(HDZ3310) REASON(IPL) DATE(26051)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(IGWBITE1) RELFILE(1).
++MOD(IGWDADDX) RELFILE(1).

++PTF(UJ95990)  REWORK(2026071).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67188 - JES2 OUTPUT GROUP SELECTION LOOP WHEN
                WRITER NAME CHANGED BY $TO
                A $TO command that changed the writer name of a group
                being selected could leave the selection chain
                circular.
     COMPONENT: 5752SC1BH
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HJE77E0)
            PRE(UJ95604)
            SUP(AA67188).
++HOLD(UJ95990) SYSTEM FMID(HJE77E0) REASON(IPL) DATE(26071)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(HASPPSO) RELFILE(1).
++MOD(HASCSRJO) RELFILE(1).

++PTF(UJ96050)  REWORK(2026079).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67290 - XCF SIGNALLING PATH NOT RESTARTED AFTER CF
                STRUCTURE REBUILD
                After a signalling structure rebuild a PATHIN could
                stay in REBUILDING status until the next IPL.
     COMPONENT: 5752SC1C5
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HBB77E0)
            PRE(UJ95718)
            SUP(AA67290).
++HOLD(UJ96050) SYSTEM FMID(HBB77E0) REASON(IPL) DATE(26079)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(IXCS2PTH) RELFILE(1).
++MOD(IXCC3RBD) RELFILE(1).

++PTF(UJ96051)  REWORK(2026079).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67888 - HIGH CPU IN BPXNXDVK WITH LARGE NUMBER OF
                ENCLAVES
     COMPONENT: 5752SC1C5
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HBB77E0)
            PRE(UJ95893)
            SUP(AA67888).
++HOLD(UJ96051) SYSTEM FMID(HBB77E0) REASON(IPL) DATE(26079)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(BPXNXDVK) RELFILE(1).
++MOD(BPXNKPKG) RELFILE(1).
++MOD(CSVLRA1E) RELFILE(1).

++PTF(UJ96083)  REWORK(2026080).
  /* ------------------------------------------------------------------
     PROBLEM:   OA68061 - FTP SERVER EZYFT RETURNS 426 (EZBTN0XE)
     COMPONENT: 5655HAL00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HIP6310)
            PRE(UJ95175)
            SUP(AA68061).
++HOLD(UJ96083) SYSTEM FMID(HIP6310) REASON(RESTART) DATE(26080)
  COMMENT(Restart the TCPIP address space, or IPL.).
++MOD(EZBTN0XE) RELFILE(1).

++PTF(UJ96087)  REWORK(2026081).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67778 - IEC161I RC 254 FROM IGDAX0LK WITH EXTENDED
                ADDRESSABILITY
     COMPONENT: 5695DF115
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HDZ3310)
            PRE(UJ95955)
            SUP(AA67778).
++HOLD(UJ96087) SYSTEM FMID(HDZ3310) REASON(IPL) DATE(26081)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(IGDAX0LK) RELFILE(1).
++MOD(IGGPGGTA) RELFILE(1).
++MOD(IGDAA2NE) RELFILE(1).

++PTF(UJ96118)  REWORK(2026083).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67402 - TOLERATION OF BERT ACCOUNTING RECORDS
                (COEXISTENCE FOR OA67812)
                Coexistence support only. No change in function.
     COMPONENT: 5752SC1BH
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HJE77E0)
            PRE(UJ95604,UJ95990)
            SUP(AA67402).
++IF FMID(HJE77D0) THEN REQ(UJ96119).
++HOLD(UJ96118) SYSTEM FMID(HJE77E0) REASON(IPL) DATE(26083)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96118) SYSTEM FMID(HJE77E0) REASON(MULTSYS) DATE(26083)
  COMMENT(This PTF lets a member share a checkpoint with members
          that write the BERT accounting records added by OA67812.
          It writes no new records itself. It can be put on one
          member at a time, in any order, alongside members that do
          not have it.).
++MOD(HASPCKPT) RELFILE(1).
++MOD(HASCSRBT) RELFILE(1).

++PTF(UJ96205)  REWORK(2026086).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67771 - SPOOL OFFLOAD SKIPS GROUPS WITH HOLD=JES
                (HASP102P)
     COMPONENT: 5752SC1BH
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HJE77E0)
            PRE(UJ94986)
            SUP(AA67771).
++HOLD(UJ96205) SYSTEM FMID(HJE77E0) REASON(IPL) DATE(26086)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(HASP102P) RELFILE(1).
++MOD(HASCBALN) RELFILE(1).

++PTF(UJ96207)  REWORK(2026088).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67333 - PDSE EXTEND SERIALIZATION HELD ACROSS STOW.
                INCLUDES OA67015
                Replaces the correction shipped for OA67015 with one
                that does not hold the extend latch across STOW.
     COMPONENT: 5695DF115
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HDZ3310)
            PRE(UJ95512)
            SUP(UJ95877,AA67015,AA67333).
++HOLD(UJ96207) SYSTEM FMID(HDZ3310) REASON(IPL) DATE(26088)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96207) SYSTEM FMID(HDZ3310) REASON(DOC) DATE(26088)
  COMMENT(Message IGW038A can be issued where none was issued
          before. See the APAR text.).
++MOD(IGWBITE1) RELFILE(1).
++MOD(IGWDADDX) RELFILE(1).
++MOD(IGWLHSER) RELFILE(1).

++PTF(UJ96227)  REWORK(2026087).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67453 - RACDCERT LIST SHOWS WRONG EXPIRY DATE
                (IRRCB2KP)
     COMPONENT: 5752XXH00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HRF77E0)
            PRE(UJ94854)
            SUP(AA67453).
++HOLD(UJ96227) SYSTEM FMID(HRF77E0) REASON(IPL) DATE(26087)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(IRRCB2KP) RELFILE(1).
++MOD(IRRRT0AD) RELFILE(1).

++PTF(UJ96228)  REWORK(2026087).
  /* ------------------------------------------------------------------
     PROBLEM:   OA68167 - SEARCH FILTER RETURNS TOO MANY PROFILES
                (IRRRSECL)
     COMPONENT: 5752XXH00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HRF77E0)
            PRE(UJ95975)
            SUP(AA68167).
++HOLD(UJ96228) SYSTEM FMID(HRF77E0) REASON(IPL) DATE(26087)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(IRRRSECL) RELFILE(1).

++PTF(UJ96273)  REWORK(2026089).
  /* ------------------------------------------------------------------
     PROBLEM:   OA68170 - LATCH CONTENTION IN IEAV1KSP DURING FORK
     COMPONENT: 5752SC1C5
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HBB77E0)
            PRE(UJ95679)
            SUP(AA68170).
++HOLD(UJ96273) SYSTEM FMID(HBB77E0) REASON(IPL) DATE(26089)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(IEAV1KSP) RELFILE(1).

++PTF(UJ96275)  REWORK(2026089).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67751 - INCORROUT D GRS,C WHEN ISGQLBKL IS ACTIVE
     COMPONENT: 5752SC1C5
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HBB77E0)
            PRE(UJ95679)
            SUP(AA67751).
++HOLD(UJ96275) SYSTEM FMID(HBB77E0) REASON(IPL) DATE(26089)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(ISGQLBKL) RELFILE(1).
++MOD(IXCL1GCG) RELFILE(1).
++MOD(BPXN22MK) RELFILE(1).

++PTF(UJ96301)  REWORK(2026094).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67541 - RACROUTE REQUEST=AUTH RESULT NOT CACHED FOR
                NESTED GROUPS
                Repeated database reads for users connected through
                nested groups.
     COMPONENT: 5752XXH00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HRF77E0)
            PRE(UJ95833)
            SUP(AA67541).
++HOLD(UJ96301) SYSTEM FMID(HRF77E0) REASON(IPL) DATE(26094)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96301) SYSTEM FMID(HRF77E0) REASON(DOC) DATE(26094)
  COMMENT(New explanation for message ICH408I.).
++MOD(ICHRCK01) RELFILE(1).
++MOD(IRRRGN00) RELFILE(1).

++PTF(UJ96412)  REWORK(2026100).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67812 - $HASP050 BERT SHORTAGE. BERTS NOT RETURNED
                WHEN MULTI-GROUP OUTPUT IS PURGED ON ANOTHER MEMBER
                BERTs for the second and later output groups of a job
                are lost when the job is purged on a member other
                than the one that created the output. JES2 stops
                accepting work when no BERTs are left.
     COMPONENT: 5752SC1BH
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HJE77E0)
            PRE(UJ95604,UJ95990,UJ96118)
            SUP(AA67812).
++IF FMID(HJE77D0) THEN REQ(UJ96413).
++HOLD(UJ96412) SYSTEM FMID(HJE77E0) REASON(IPL) DATE(26100)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96412) SYSTEM FMID(HJE77E0) REASON(MULTSYS) DATE(26100)
  COMMENT(All members of the MAS must be RUNNING with UJ96118
          (OA67402) before ANY member is started with this PTF. The
          first member started with this PTF writes BERT accounting
          records to the checkpoint. Members running without UJ96118
          will then terminate with $HASP095, and cannot rejoin the
          MAS except by a cold start. Members at the UJ96118 level
          and members with this PTF can share the MAS for as long as
          needed, and UJ96118 is a supported fallback level. The
          change takes effect when the member starts. There is no
          activation command.).
++MOD(HASPBERT) RELFILE(1).
++MOD(HASCSRBT) RELFILE(1).

++PTF(UJ96428)  REWORK(2026096).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67978 - FTP SERVER EZYFT RETURNS 426 (EZBTCASV)
     COMPONENT: 5655HAL00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HIP6310)
            PRE(UJ94972)
            SUP(AA67978).
++HOLD(UJ96428) SYSTEM FMID(HIP6310) REASON(RESTART) DATE(26096)
  COMMENT(Restart the TCPIP address space, or IPL.).
++HOLD(UJ96428) SYSTEM FMID(HIP6310) REASON(DOC) DATE(26096)
  COMMENT(See the APAR text for a changed message explanation.).
++MOD(EZBTCASV) RELFILE(1).

++PTF(UJ96461)  REWORK(2026097).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67523 - INCORROUT D GRS,C WHEN IGVVLKGS IS ACTIVE
     COMPONENT: 5752SC1C5
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HBB77E0)
            PRE(UJ95087)
            SUP(AA67523).
++HOLD(UJ96461) SYSTEM FMID(HBB77E0) REASON(IPL) DATE(26097)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(IGVVLKGS) RELFILE(1).

++PTF(UJ96491)  REWORK(2026099).
  /* ------------------------------------------------------------------
     PROBLEM:   OA68227 - EZBTX33S TCP CONNECTION HANG AFTER PASS
                TICKET LOGON
     COMPONENT: 5655HAL00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HIP6310)
            PRE(UJ95851)
            SUP(AA68227).
++HOLD(UJ96491) SYSTEM FMID(HIP6310) REASON(RESTART) DATE(26099)
  COMMENT(Restart the TCPIP address space, or IPL.).
++MOD(EZBTX33S) RELFILE(1).
++MOD(EZAF2TSN) RELFILE(1).

++PTF(UJ96535)  REWORK(2026101).
  /* ------------------------------------------------------------------
     PROBLEM:   OA68235 - HIGH CPU IN IXCLKEPV WITH LARGE NUMBER OF
                ENCLAVES
     COMPONENT: 5752SC1C5
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HBB77E0)
            PRE(UJ94829)
            SUP(AA68235).
++HOLD(UJ96535) SYSTEM FMID(HBB77E0) REASON(IPL) DATE(26101)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96535) SYSTEM FMID(HBB77E0) REASON(DOC) DATE(26101)
  COMMENT(See the APAR text for a changed message explanation.).
++MOD(IXCLKEPV) RELFILE(1).
++MOD(CSVLGNK3) RELFILE(1).

++PTF(UJ96599)  REWORK(2026108).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67702 - TCPIP MEMTERM RESOURCE MANAGER ENTRY
                SEQUENCE
                Needed on systems with the changed MEMTERM sequence
                in the base control program. Also correct without it.
     COMPONENT: 5655HAL00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HIP6310)
            PRE(UJ96344)
            SUP(AA67702).
++HOLD(UJ96599) SYSTEM FMID(HIP6310) REASON(RESTART) DATE(26108)
  COMMENT(Restart the TCPIP address space, or IPL.).
++MOD(EZBTMRMT) RELFILE(1).

++PTF(UJ96617)  REWORK(2026104).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67783 - EZBTS3L2 TCP CONNECTION HANG AFTER PASS
                TICKET LOGON
     COMPONENT: 5655HAL00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HIP6310)
            PRE(UJ95108)
            SUP(AA67783).
++HOLD(UJ96617) SYSTEM FMID(HIP6310) REASON(RESTART) DATE(26104)
  COMMENT(Restart the TCPIP address space, or IPL.).
++MOD(EZBTS3L2) RELFILE(1).

++PTF(UJ96620)  REWORK(2026105).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67903 - ABEND0C4 IN IXCL3MCV DURING SUBSPACE
                CLEANUP
     COMPONENT: 5752SC1C5
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HBB77E0)
            PRE(UJ94829)
            SUP(AA67903).
++HOLD(UJ96620) SYSTEM FMID(HBB77E0) REASON(IPL) DATE(26105)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96620) SYSTEM FMID(HBB77E0) REASON(DOC) DATE(26105)
  COMMENT(See the APAR text for a changed message explanation.).
++MOD(IXCL3MCV) RELFILE(1).
++MOD(ISGQEBLD) RELFILE(1).

++PTF(UJ96655)  REWORK(2026113).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67930 - INTEGRITY
                Text is available to entitled customers on the
                security portal.
     COMPONENT: 5752XXH00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HRF77E0)
            PRE(UJ95833,UJ96301)
            SUP(AA67930).
++IF FMID(HBB77E0) THEN REQ(UJ96871).
++IF FMID(HRF77D0) THEN REQ(UJ96654).
++HOLD(UJ96655) SYSTEM FMID(HRF77E0) REASON(IPL) DATE(26113)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96655) SYSTEM FMID(HRF77E0) REASON(ACTION) DATE(26113)
  COMMENT(This PTF raises the RACF template level. Before the first
          IPL with this PTF, run IRRMIN00 with PARM=UPDATE against
          the primary and the backup RACF data sets, using the
          IRRMIN00 shipped in this PTF (STEPLIB to the SYS1.LINKLIB
          on the new resident volume). Run it once for data sets
          shared by several systems. Systems without this PTF are
          not affected by the new templates, and there is no need to
          put the old templates back when falling back.).
++MOD(ICHRFR01) RELFILE(1).
++MOD(IRRTEMP1) RELFILE(1).
++MOD(IRRMIN00) RELFILE(1).

++PTF(UJ96702)  REWORK(2026115).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67955 - ABEND0C4 IN ICHRCK01 AFTER UJ96301
                PE fix for OA67541. Contains all of UJ96301.
     COMPONENT: 5752XXH00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HRF77E0)
            PRE(UJ95833)
            SUP(UJ96301,AA67541,AA67955).
++HOLD(UJ96702) SYSTEM FMID(HRF77E0) REASON(IPL) DATE(26115)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96702) SYSTEM FMID(HRF77E0) REASON(DOC) DATE(26115)
  COMMENT(New explanation for message ICH408I (from UJ96301).).
++MOD(ICHRCK01) RELFILE(1).
++MOD(IRRRGN00) RELFILE(1).

++PTF(UJ96711)  REWORK(2026109).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67531 - SMS ACS ROUTINE TRACE TRUNCATED BY IGGPAPCR
     COMPONENT: 5695DF115
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HDZ3310)
            PRE(UJ95413)
            SUP(AA67531).
++HOLD(UJ96711) SYSTEM FMID(HDZ3310) REASON(IPL) DATE(26109)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++HOLD(UJ96711) SYSTEM FMID(HDZ3310) REASON(DOC) DATE(26109)
  COMMENT(See the APAR text for a changed message explanation.).
++MOD(IGGPAPCR) RELFILE(1).

++PTF(UJ96735)  REWORK(2026110).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67946 - $D O COMMAND SHOWS WRONG COUNT (HASJLLGX)
     COMPONENT: 5752SC1BH
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HJE77E0)
            PRE(UJ95379)
            SUP(AA67946).
++HOLD(UJ96735) SYSTEM FMID(HJE77E0) REASON(IPL) DATE(26110)
  COMMENT(Install on the alternate resident volume and IPL to
          activate.).
++MOD(HASJLLGX) RELFILE(1).
++MOD(HASJLS03) RELFILE(1).
++MOD(HASCCTXA) RELFILE(1).

++PTF(UJ96813)  REWORK(2026113).
  /* ------------------------------------------------------------------
     PROBLEM:   OA67455 - AT-TLS HANDSHAKE FAILS WITH LONG
                CERTIFICATE CHAIN (EZBTGPXX)
     COMPONENT: 5655HAL00
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HIP6310)
            PRE(UJ95034)
            SUP(AA67455).
++HOLD(UJ96813) SYSTEM FMID(HIP6310) REASON(RESTART) DATE(26113)
  COMMENT(Restart the TCPIP address space, or IPL.).
++MOD(EZBTGPXX) RELFILE(1).
++MOD(EZBTNTT1) RELFILE(1).

++PTF(UJ96820)  REWORK(2026122).
  /* ------------------------------------------------------------------
     PROBLEM:   OA68199 - ABEND0F4 IN IGWLHSER DURING PDSE CLOSE
                AFTER UJ96207
                PE fix for OA67333.
     COMPONENT: 5695DF115
  ------------------------------------------------------------------ */.
++VER(Z038) FMID(HDZ3310)
            PRE(UJ96207)
            SUP(AA68199).
++IF FMID(HDZ2250) THEN REQ(UJ96819).
++HOLD(UJ96820) SYSTEM FMID(HDZ3310) REASON(IPL) DATE(26122)
  COMMENT(Install on the alternate resident volume and IPL to

… (the rest is in the original file)
```

## 04\_holddata\_20260512.txt

[Open the file](inputs/04_holddata_20260512.txt) · text, 12 KB

```
/* ENHANCED HOLDDATA FOR Z/OS   SREL Z038   CREATED 2026-05-12 05:00   INSTALLED AND RELATED FMIDS ONLY */
/* ---- FMID HBB77C0 ---- */
++HOLD(UJ95013) FMID(HBB77C0) REASON(AA65868) ERROR DATE(26074)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ95073) CHGDT(260331)))
  CLASS(PE).
++HOLD(UJ95037) FMID(HBB77C0) REASON(AA66118) ERROR DATE(26021)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ95091) CHGDT(260207)))
  CLASS(PE).
++HOLD(UJ95182) FMID(HBB77C0) REASON(AA65207) ERROR DATE(26032)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95419) CHGDT(260211)))
  CLASS(PE).
++HOLD(UJ95781) FMID(HBB77C0) REASON(AA66439) ERROR DATE(26002)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ96010) CHGDT(260106)))
  CLASS(PE).
++HOLD(UJ96685) FMID(HBB77C0) REASON(AA66312) ERROR DATE(26078)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ96712) CHGDT(260328)))
  CLASS(PE).
/* ---- FMID HBB77D0 ---- */
++HOLD(HBB77D0) FMID(HBB77D0) REASON(AA65109) ERROR DATE(26091)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95556) CHGDT(260424)))
  CLASS(HIPER).
++HOLD(HBB77D0) FMID(HBB77D0) REASON(AA65366) ERROR DATE(26079)
  COMMENT(SMRTDATA(SYMP(PRV,FUL) FIX(UJ96544) CHGDT(260403)))
  CLASS(HIPER).
++HOLD(HBB77D0) FMID(HBB77D0) REASON(AA67156) ERROR DATE(26117)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95744) CHGDT(260429)))
  CLASS(HIPER).
++HOLD(UJ94969) FMID(HBB77D0) REASON(AA67314) ERROR DATE(26051)
  COMMENT(SMRTDATA(SYMP(PRV,FUL) FIX(UJ95046) CHGDT(260313)))
  CLASS(PE).
++HOLD(UJ95862) FMID(HBB77D0) REASON(AA65368) ERROR DATE(26077)
  COMMENT(SMRTDATA(SYMP(MSG) FIX(UJ95964) CHGDT(260327)))
  CLASS(PE).
++HOLD(UJ96191) FMID(HBB77D0) REASON(AA67896) ERROR DATE(26040)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ96434) CHGDT(260302)))
  CLASS(PE).
++HOLD(UJ96340) FMID(HBB77D0) REASON(AA66298) ERROR DATE(26090)
  COMMENT(SMRTDATA(SYMP(ABN,FUL) FIX(UJ96520) CHGDT(260418)))
  CLASS(PE).
++HOLD(UJ96687) FMID(HBB77D0) REASON(AA67038) ERROR DATE(26069)
  COMMENT(SMRTDATA(SYMP(MSG) FIX(UJ96848) CHGDT(260312)))
  CLASS(PE).
++HOLD(UJ96719) FMID(HBB77D0) REASON(AA66791) ERROR DATE(26098)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ96991) CHGDT(260428)))
  CLASS(PE).
/* ---- FMID HBB77E0 ---- */
++HOLD(HBB77E0) FMID(HBB77E0) REASON(AA65707) ERROR DATE(25347)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95301) CHGDT(251224)))
  CLASS(HIPER).
++HOLD(HBB77E0) FMID(HBB77E0) REASON(AA66523) ERROR DATE(25293)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95718) CHGDT(251105)))
  CLASS(HIPER).
++HOLD(UJ94874) FMID(HBB77E0) REASON(AA65927) ERROR DATE(25203)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ95087) CHGDT(250816)))
  CLASS(PE).
++HOLD(UJ94934) FMID(HBB77E0) REASON(AA66711) ERROR DATE(25274)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95022) CHGDT(251012)))
  CLASS(PE).
++HOLD(UJ96535) FMID(HBB77E0) REASON(AA68292) ERROR DATE(26107)
  COMMENT(SMRTDATA(SYMP(ABN) CHGDT(260428)))
  CLASS(PE).
++HOLD(UJ96871) FMID(HBB77E0) REASON(AA68244) ERROR DATE(26119)
  COMMENT(SMRTDATA(SYMP(SYS,WAT) FIX(UJ97101) CHGDT(260510)))
  CLASS(PE).
++HOLD(UJ96904) FMID(HBB77E0) REASON(AA68082) ERROR DATE(26113)
  COMMENT(SMRTDATA(SYMP(ABN) CHGDT(260503)))
  CLASS(PE).
/* ---- FMID HCR77D2 ---- */
++HOLD(HCR77D2) FMID(HCR77D2) REASON(AA65475) ERROR DATE(26116)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ95632) CHGDT(260509)))
  CLASS(HIPER).
++HOLD(HCR77D2) FMID(HCR77D2) REASON(AA65932) ERROR DATE(26008)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ95431) CHGDT(260202)))
  CLASS(HIPER).
++HOLD(HCR77D2) FMID(HCR77D2) REASON(AA67037) ERROR DATE(26009)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95589) CHGDT(260129)))
  CLASS(HIPER).
++HOLD(UJ96474) FMID(HCR77D2) REASON(AA65703) ERROR DATE(26061)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ96760) CHGDT(260311)))
  CLASS(PE).
/* ---- FMID HDBDD10 ---- */
++HOLD(HDBDD10) FMID(HDBDD10) REASON(AA66695) ERROR DATE(26078)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UI95493) CHGDT(260330)))
  CLASS(HIPER).
++HOLD(HDBDD10) FMID(HDBDD10) REASON(AA66992) ERROR DATE(26029)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UI96923) CHGDT(260212)))
  CLASS(HIPER).
++HOLD(HDBDD10) FMID(HDBDD10) REASON(AA67128) ERROR DATE(26128)
  COMMENT(SMRTDATA(SYMP(ABN,FUL) FIX(UI95331) CHGDT(260512)))
  CLASS(HIPER).
++HOLD(UI95602) FMID(HDBDD10) REASON(AA65057) ERROR DATE(26123)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UI95633) CHGDT(260512)))
  CLASS(PE).
/* ---- FMID HDZ2250 ---- */
++HOLD(HDZ2250) FMID(HDZ2250) REASON(AA65572) ERROR DATE(26052)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ96806) CHGDT(260303)))
  CLASS(HIPER).
++HOLD(HDZ2250) FMID(HDZ2250) REASON(AA67407) ERROR DATE(26118)
  COMMENT(SMRTDATA(SYMP(MSG) FIX(UJ96270) CHGDT(260512)))
  CLASS(HIPER).
++HOLD(HDZ2250) FMID(HDZ2250) REASON(AA68282) ERROR DATE(26015)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ95147) CHGDT(260208)))
  CLASS(HIPER).
++HOLD(UJ96462) FMID(HDZ2250) REASON(AA65516) ERROR DATE(26066)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ96482) CHGDT(260329)))
  CLASS(PE).
++HOLD(UJ96525) FMID(HDZ2250) REASON(AA67592) ERROR DATE(26078)
  COMMENT(SMRTDATA(SYMP(MSG) FIX(UJ96819) CHGDT(260405)))
  CLASS(PE).
/* ---- FMID HDZ3310 ---- */
++HOLD(HDZ3310) FMID(HDZ3310) REASON(AA66567) ERROR DATE(25341)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ95768) CHGDT(251213)))
  CLASS(HIPER).
++HOLD(HDZ3310) FMID(HDZ3310) REASON(AA67015) ERROR DATE(26049)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95877) CHGDT(260313)))
  CLASS(HIPER).
++HOLD(UJ95512) FMID(HDZ3310) REASON(AA65905) ERROR DATE(25270)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95620) CHGDT(251001)))
  CLASS(PE).
++HOLD(UJ96087) FMID(HDZ3310) REASON(AA67952) ERROR DATE(26111)
  COMMENT(SMRTDATA(SYMP(PRV) CHGDT(260508)))
  CLASS(PE).
++HOLD(UJ96207) FMID(HDZ3310) REASON(AA68199) ERROR DATE(26112)
  COMMENT(SMRTDATA(SYMP(ABN,DAL) FIX(UJ96820) CHGDT(260430)))
  CLASS(PE).
++HOLD(UJ96711) FMID(HDZ3310) REASON(AA68201) ERROR DATE(26124)
  COMMENT(SMRTDATA(SYMP(PRV) CHGDT(260512)))
  CLASS(PE).
/* ---- FMID HIMSF10 ---- */
++HOLD(HIMSF10) FMID(HIMSF10) REASON(AA65376) ERROR DATE(26075)
  COMMENT(SMRTDATA(SYMP(MSG) FIX(UJ96761) CHGDT(260320)))
  CLASS(HIPER).
++HOLD(HIMSF10) FMID(HIMSF10) REASON(AA66211) ERROR DATE(26086)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ97207) CHGDT(260403)))
  CLASS(HIPER).
++HOLD(HIMSF10) FMID(HIMSF10) REASON(AA66386) ERROR DATE(26057)
  COMMENT(SMRTDATA(SYMP(ABN,FUL) FIX(UJ95521) CHGDT(260310)))
  CLASS(HIPER).
++HOLD(HIMSF10) FMID(HIMSF10) REASON(AA66579) ERROR DATE(26063)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95206) CHGDT(260305)))
  CLASS(HIPER).
++HOLD(UJ95551) FMID(HIMSF10) REASON(AA66005) ERROR DATE(26103)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ95733) CHGDT(260508)))
  CLASS(PE).
++HOLD(UJ95759) FMID(HIMSF10) REASON(AA65129) ERROR DATE(26111)
  COMMENT(SMRTDATA(SYMP(MSG) FIX(UJ95789) CHGDT(260430)))
  CLASS(PE).
++HOLD(UJ95835) FMID(HIMSF10) REASON(AA68054) ERROR DATE(26087)
  COMMENT(SMRTDATA(SYMP(MSG) FIX(UJ96048) CHGDT(260414)))
  CLASS(PE).
++HOLD(UJ96167) FMID(HIMSF10) REASON(AA66223) ERROR DATE(26080)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ96335) CHGDT(260402)))
  CLASS(PE).
++HOLD(UJ96799) FMID(HIMSF10) REASON(AA66467) ERROR DATE(26076)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ96822) CHGDT(260324)))
  CLASS(PE).
++HOLD(UJ96835) FMID(HIMSF10) REASON(AA65021) ERROR DATE(26035)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ97047) CHGDT(260210)))
  CLASS(PE).
/* ---- FMID HIP6250 ---- */
++HOLD(HIP6250) FMID(HIP6250) REASON(AA66075) ERROR DATE(26071)
  COMMENT(SMRTDATA(SYMP(PRV,FUL) FIX(UJ96805) CHGDT(260325)))
  CLASS(HIPER).
++HOLD(UJ95180) FMID(HIP6250) REASON(AA67808) ERROR DATE(26024)
  COMMENT(SMRTDATA(SYMP(ABN,FUL) FIX(UJ95326) CHGDT(260217)))
  CLASS(PE).
++HOLD(UJ95327) FMID(HIP6250) REASON(AA66116) ERROR DATE(26129)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ95380) CHGDT(260512)))
  CLASS(PE).
++HOLD(UJ96018) FMID(HIP6250) REASON(AA67193) ERROR DATE(26099)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ96208) CHGDT(260425)))
  CLASS(PE).
++HOLD(UJ96030) FMID(HIP6250) REASON(AA67397) ERROR DATE(26065)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ96308) CHGDT(260320)))
  CLASS(PE).
++HOLD(UJ96436) FMID(HIP6250) REASON(AA66034) ERROR DATE(26080)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ96593) CHGDT(260408)))
  CLASS(PE).
++HOLD(UJ96477) FMID(HIP6250) REASON(AA67449) ERROR DATE(26102)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ96558) CHGDT(260415)))
  CLASS(PE).
/* ---- FMID HIP6310 ---- */
++HOLD(HIP6310) FMID(HIP6310) REASON(AA66942) ERROR DATE(25215)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ95597) CHGDT(250805)))
  CLASS(HIPER).
++HOLD(UJ94828) FMID(HIP6310) REASON(AA65621) ERROR DATE(25226)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ95380) CHGDT(250905)))
  CLASS(PE).
/* ---- FMID HJE77D0 ---- */
++HOLD(HJE77D0) FMID(HJE77D0) REASON(AA66774) ERROR DATE(26018)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ96114) CHGDT(260205)))
  CLASS(HIPER).
++HOLD(HJE77D0) FMID(HJE77D0) REASON(AA67848) ERROR DATE(26074)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ96347) CHGDT(260403)))
  CLASS(HIPER).
++HOLD(HJE77D0) FMID(HJE77D0) REASON(AA67925) ERROR DATE(26036)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ96370) CHGDT(260302)))
  CLASS(HIPER).
++HOLD(UJ95159) FMID(HJE77D0) REASON(AA66741) ERROR DATE(26115)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ95435) CHGDT(260508)))
  CLASS(PE).
++HOLD(UJ95199) FMID(HJE77D0) REASON(AA67647) ERROR DATE(26131)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95242) CHGDT(260512)))
  CLASS(PE).
++HOLD(UJ95250) FMID(HJE77D0) REASON(AA66466) ERROR DATE(26060)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95435) CHGDT(260310)))
  CLASS(PE).
++HOLD(UJ96130) FMID(HJE77D0) REASON(AA67227) ERROR DATE(26122)
  COMMENT(SMRTDATA(SYMP(ABN,FUL) FIX(UJ96372) CHGDT(260512)))
  CLASS(PE).
/* ---- FMID HJE77E0 ---- */
++HOLD(HJE77E0) FMID(HJE77E0) REASON(AA67812) ERROR DATE(26098)
  COMMENT(SMRTDATA(SYMP(SYS,FUL) FIX(UJ96412) CHGDT(260502)))
  CLASS(HIPER).
++HOLD(UJ96412) FMID(HJE77E0) REASON(AA68120) ERROR DATE(26130)
  COMMENT(SMRTDATA(SYMP(SYS,IPL) FIX(UJ97055) CHGDT(260511)))
  CLASS(PE).
++HOLD(UJ96735) FMID(HJE77E0) REASON(AA67916) ERROR DATE(26125)
  COMMENT(SMRTDATA(SYMP(ABN) CHGDT(260512)))
  CLASS(PE).
++HOLD(UJ97055) FMID(HJE77E0) REASON(AA68377) ERROR DATE(26132)
  COMMENT(SMRTDATA(SYMP(SYS) CHGDT(260512)))
  CLASS(PE).
/* ---- FMID HRF77D0 ---- */
++HOLD(HRF77D0) FMID(HRF77D0) REASON(AA65046) ERROR DATE(26105)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ96335) CHGDT(260425)))
  CLASS(HIPER).
++HOLD(HRF77D0) FMID(HRF77D0) REASON(AA68108) ERROR DATE(26108)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95787) CHGDT(260511)))
  CLASS(HIPER).
++HOLD(UJ95489) FMID(HRF77D0) REASON(AA66022) ERROR DATE(26131)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95546) CHGDT(260512)))
  CLASS(PE).
++HOLD(UJ95533) FMID(HRF77D0) REASON(AA68197) ERROR DATE(26049)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ95639) CHGDT(260311)))
  CLASS(PE).
++HOLD(UJ95871) FMID(HRF77D0) REASON(AA65357) ERROR DATE(26122)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ95894) CHGDT(260512)))
  CLASS(PE).
++HOLD(UJ95875) FMID(HRF77D0) REASON(AA67616) ERROR DATE(26021)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ96124) CHGDT(260202)))
  CLASS(PE).
++HOLD(UJ96827) FMID(HRF77D0) REASON(AA67884) ERROR DATE(26047)
  COMMENT(SMRTDATA(SYMP(ABN,FUL) FIX(UJ96940) CHGDT(260309)))
  CLASS(PE).
/* ---- FMID HRF77E0 ---- */
++HOLD(HRF77E0) FMID(HRF77E0) REASON(AA66635) ERROR DATE(25258)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95975) CHGDT(251009)))
  CLASS(HIPER).
++HOLD(UJ94840) FMID(HRF77E0) REASON(AA66513) ERROR DATE(25241)
  COMMENT(SMRTDATA(SYMP(SYS) FIX(UJ94854) CHGDT(250911)))
  CLASS(PE).
++HOLD(UJ94854) FMID(HRF77E0) REASON(AA66562) ERROR DATE(25255)
  COMMENT(SMRTDATA(SYMP(DAL) FIX(UJ95833) CHGDT(250915)))
  CLASS(PE).
++HOLD(UJ96301) FMID(HRF77E0) REASON(AA67955) ERROR DATE(26104)
  COMMENT(SMRTDATA(SYMP(ABN) FIX(UJ96702) CHGDT(260504)))
  CLASS(PE).
++HOLD(UJ96952) FMID(HRF77E0) REASON(AA68052) ERROR DATE(26128)
  COMMENT(SMRTDATA(SYMP(ABN) CHGDT(260512)))
  CLASS(PE).
++HOLD(UJ97109) FMID(HRF77E0) REASON(AA68125) ERROR DATE(26114)
  COMMENT(SMRTDATA(SYMP(FUL) CHGDT(260426)))
  CLASS(PE).
/* ---- FMID HSWS3H0 ---- */
++HOLD(UJ95188) FMID(HSWS3H0) REASON(AA67438) ERROR DATE(26117)
  COMMENT(SMRTDATA(SYMP(IPL) FIX(UJ95412) CHGDT(260512)))
  CLASS(PE).
++HOLD(UJ95660) FMID(HSWS3H0) REASON(AA67970) ERROR DATE(26051)
  COMMENT(SMRTDATA(SYMP(FUL) FIX(UJ95949) CHGDT(260303)))
  CLASS(PE).
```

## 05\_LCMOM01\_usermod.txt

[Open the file](inputs/05_LCMOM01_usermod.txt) · text, 2 KB

```
//LCMOM01  JOB (BLCS,4410),'J BOYD',CLASS=S,MSGCLASS=X,NOTIFY=&SYSUID
//*------------------------------------------------------------------
//* LOCAL MODIFICATION LCMOM01   MERIDIAN OUTPUT MANAGER 6.1
//* J. BOYD  2026-01-15   CHANGE CHG0048112   REPLACES PAPER FORM LM-07
//*------------------------------------------------------------------
//RECV    EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(GLOBAL).
  RECEIVE SELECT(LCMOM01) SYSMODS.
/*
//SMPPTFIN DD DATA,DLM=$$
++USERMOD(LCMOM01) REWORK(2026015).
  /* MODULE MOMDGRT PICKS THE DESTINATION AND HOLD TIME FOR AN OUTPUT
     GROUP FROM ITS FORM NAME.  ANDES PACIFIC (CLIENT ID X'4A') HAS A
     CONTRACT RULE FOR DANGEROUS GOODS DECLARATIONS, FORM DGD1 ONLY.
     1. DGD1 HOLD TIME IS 240 MINUTES, NOT 30.  ALL CLIENTS.
     2. WHEN THE DG PRINTER IS NOT READY, MOM SENDS DGD1 TO THE
        DEFAULT DESTINATION.  FOR ANDES PACIFIC IT MUST STAY ON THE DG
        DESTINATION AND WAIT.  OTHER CLIENTS ARE LEFT ALONE.
     HOOK IS THE NOT-READY BRANCH.  CODE IS IN THE PATCH AREA:
            JO   PRINTER-READY PATH
            CLI  CLIENT-ID,X'4A'
            JNE  DEFAULT-DESTINATION PATH
            OI   STATUS-FLAGS,X'10'      WAITING FOR DG PRINTER
            J    PRINTER-READY PATH
     R4 = MOMWRK.  TESTED WITH THE DG PRINTER DRAINED 2026-01-16. */.
++VER(Z038) FMID(CMOM610) PRE(MP40105).
++ZAP(MOMDGRT) DISTLIB(AMOMMOD).
 NAME MOMDGRT
 VER  009C A778001E
 VER  00A8 A7E40008
 VER  0158 00000000,00000000,00000000,00000000,00000000
 REP  009C A77800F0
 REP  00A8 A7F40058
 REP  0158 A714FFAA,954A4020,A774FFAC,96104014,A7F4FFA2
$$
//APPLY   EXEC SMPEPROC
//SMPCNTL  DD *
  SET BDY(MOMT100).
  APPLY SELECT(LCMOM01) CHECK.
/*
//*  APPLY RUN WITHOUT CHECK 15 JAN, MOMT100.  REPEATED FOR MOMT200 ON 28 JAN.
```

## 06\_MOMDGRT\_dumps.txt

[Open the file](inputs/06_MOMDGRT_dumps.txt) · text, 3 KB

```
  DUMP 1 OF 2.  RESIDENT SET B AS IT STANDS (RMID MP40105, UMID LCMOM01).  SET A IS IDENTICAL.
  SYSLIB = SYSB.MOM610.LOADLIB
1AMASPZAP  INSPECTS, MODIFIES, AND DUMPS CSECTS OR SPECIFIC DATA RECORDS ON DIRECT ACCESS STORAGE.   05/12/26 07:05

  DUMP MOMROUTE MOMDGRT

  **CCHHR- 0004000307    RECORD LENGTH- 0001A0          MEMBER NAME  MOMROUTE   CSECT NAME  MOMDGRT
   000000   A7F40012 1FD4D6D4 C4C7D9E3 4040F64B   F14BF040 D4D7F4F0 F1F0F540 F2F0F2F6
   000020   4BF0F1F2 90ECD00C C0C00000 00781841   58304010 1233A784 00549180 4014A714
   000040   00499102 4014A7E4 0004A7E5 0051D503   401CC000 A7840024 D503401C C004A784
   000060   000FD503 401CC008 A7840012 A778003C   50704028 5850400C A7F40024 A778001E
   000080   50704028 5850402C A7F4001C A778000F   50704028 58504030 A7F40014 A77800F0
   0000A0   50704028 91404014 A7F40058 58504024   96204014 A7F40006 5850400C 96084014
   0000C0   1255A784 000AD207 30085000 96804014   1FFFA7F4 0008A7F8 000CA7F4 0004A7F8
   0000E0   000858E0 D00C980C D01407FE 58804008   1288078E D2078000 3008A778 001ED203
   000100   8008401C 5070800C 41808010 50804008   07FE0000 00000000 C4C7C4F1 C1E6C2F1
   000120   D3C2D3F1 C3D6D7E8 D9C9C7C8 E340E3C9   C4C5D4C1 D9D240E2 D6C6E3E6 C1D9C540
   000140   F2F0F0F9 6BF2F0F2 F6400000 00000000   D7C1E3C3 C85C5C5C A714FFAA 954A4020
   000160   A774FFAC 96104014 A7F4FFA2 00000000   00000000 00000000 00000000 00000000
   000180   00000000 00000000 00000000 00000000   00000000 00000000 D4D6D4C4 C7D9E35C
 AMA113I COMPLETED DUMP REQUIREMENTS
 AMA100I AMASPZAP PROCESSING COMPLETED


  DUMP 2 OF 2.  MP40231 AS SHIPPED, LINKED TO A WORK LIBRARY FROM THE RELFILE.  NOT IN ANY RESIDENT SET.
  SYSLIB = SMPE.WORK.MP40231.LOADLIB
1AMASPZAP  INSPECTS, MODIFIES, AND DUMPS CSECTS OR SPECIFIC DATA RECORDS ON DIRECT ACCESS STORAGE.   05/12/26 07:09

  DUMP MOMROUTE MOMDGRT

  **CCHHR- 0004000307    RECORD LENGTH- 0001C0          MEMBER NAME  MOMROUTE   CSECT NAME  MOMDGRT
   000000   A7F40012 1FD4D6D4 C4C7D9E3 4040F64B   F14BF040 D4D7F4F0 F2F3F140 F2F0F2F6
   000020   4BF1F3F1 90ECD00C C0C00000 00981841   58304010 1233A784 00789180 4014A714
   000040   006DD203 40043000 91024014 A7E40006   A778001E A7E50070 58604018 5A60C000
   000060   50604018 D5034024 C008A784 0021D503   4024C004 A7840014 D5034024 C010A784
   000080   002DD503 4024C00C A7840020 A778003C   50704030 5850400C A7F40038 A778001E
   0000A0   50704030 58504034 A7F40030 A778001E   50704030 91404014 A7E4001E 5850403C
   0000C0   96204014 A7F40022 A778000F 50704030   58504038 A7F4001A A778001E 50704030
   0000E0   91404014 A7E40008 5850402C 96204014   A7F4000C 5850400C 96084014 5860401C
   000100   5A60C000 5060401C 1255A784 000AD207   30085000 96804014 1FFFA7F4 0008A7F8
   000120   000CA7F4 0004A7F8 000858E0 D00C980C   D01407FE 58804008 1288078E D2078000
   000140   3008D203 80084024 5070800C 41808010   50804008 07FE0000 00000001 C1E6C2F1
   000160   C3E2C4F1 D3C2D3F1 C4C7C4F1 C3D6D7E8   D9C9C7C8 E340E3C9 C4C5D4C1 D9D240E2
   000180   D6C6E3E6 C1D9C540 F2F0F0F9 6BF2F0F2   F6400000 00000000 D7C1E3C3 C85C5C5C
   0001A0   00000000 00000000 00000000 00000000   00000000 00000000 D4D6D4C4 C7D9E35C
 AMA113I COMPLETED DUMP REQUIREMENTS
 AMA100I AMASPZAP PROCESSING COMPLETED
```

## 07\_systems\_software\_runbook.docx

[Open the file](inputs/07_systems_software_runbook.docx) · Word document, 39 KB

#### Systems Software Runbook: z/OS service

Blue Lagoon Cargo Data Services, Inc. Document SS-RB-014, issue 10, 30 March 2026. Owner: Gary Guzman, Manager, Systems Software

##### 1 Systems

All three systems run z/OS 3.1 in parallel sysplex MIAPLEX, in the NW 12th Street data center.

| **System** | **Use**                                                                | **Who feels an outage** |
|------------|------------------------------------------------------------------------|-------------------------|
| MIA1       | Production. Waybill, manifest and customs message work. DB2P member 1. | All clients             |
| MIA2       | Production. Same work as MIA1. DB2P member 2.                          | All clients             |
| MIAT       | Test and proving. Own CICS regions and own Db2 (DB2T).                 | Internal only           |

The RACF database is shared by all three systems: SYS1.RACF.PRIM on MVSC01 and SYS1.RACF.BKUP on MVSC02. SMF, page and log data sets are per system. Parameter libraries are shared.

##### 2 Resident sets

There are two resident sets. Each has its own SYSRES volumes, its own root file system, its own Meridian Output Manager (MOM) load library and its own target zones. A system runs whichever set it was IPLed from.

| **Set** | **Volumes**    | **z/OS target zone** | **MOM target zone** | **MOM load library** |
|---------|----------------|----------------------|---------------------|----------------------|
| A       | MVSRA1, MVSRA2 | MVST100              | MOMT100             | SYSA.MOM610.LOADLIB  |
| B       | MVSRB1, MVSRB2 | MVST200              | MOMT200             | SYSB.MOM610.LOADLIB  |

Both sets share distribution zones MVSD100 (z/OS) and MOMD100 (MOM). The global zone is in SMPE.MIA.GLOBAL.CSI.

Both sets are rebuilt to the same level at the quarterly refresh. Between refreshes they are not copied to each other. All service goes on through SMP/E so that the zones and the volumes agree. The next refresh is planned for July 2026.

##### 3 Putting service on

1.  Service goes only on the set that no system is running from.

2.  Corrective service only between refreshes. We do not take service that no one asked for and nothing selected needs.

3.  MIAT IPLs from the changed set first. It must run for at least 48 hours before the first production system IPLs from that set. MIAT can be IPLed Monday to Thursday, 19:00 to 23:00, without client notice.

4.  Production systems then move to the changed set in the next production window.

5.  The set that production has just left is the fallback. Leave it alone for ten days.

6.  ACCEPT is run at the quarterly refresh and at no other time.

##### 4 Production recycle

Times are the averages of the last six production IPLs. Falling back is another recycle, from the old set, and takes the same time.

| **Step**                                      | **Minutes** |
|-----------------------------------------------|-------------|
| Drain work to the other system                | 20          |
| Shut down and IPL                             | 25          |
| Start subsystems, rejoin data sharing         | 25          |
| Checks by operations and the application team | 15          |
| Total for one system                          | 85          |

Recycle MIA1 and MIA2 one after the other, never together. The second system does not start its drain until the first has passed its checks.

##### 5 Local modifications

| **USERMOD** | **Element**       | **What it does**                                      | **Author** |
|-------------|-------------------|-------------------------------------------------------|------------|
| LCSMF01     | IEFACTRT (source) | Step and job end messages                             | J. Boyd    |
| LCRAC01     | ICHRDSNT (source) | RACF data set name table                              | J. Boyd    |
| LCMOM01     | MOMDGRT (zap)     | Dangerous goods declaration routing for Andes Pacific | J. Boyd    |

When service replaces an element that carries a local modification, the normal order is: RESTORE the modification, APPLY the service, rework the modification, APPLY the reworked one. A reworked modification takes the next number (LCMOM02 after LCMOM01) and supersedes the old one.

Jeremy Boyd left the company on 27 March 2026. Systems Software now owns his modifications.

##### 6 Job standards

Job names start with SSMP. Use the SMPEPROC procedure. Keep the job and its output in SYSS.CHANGE.CNTL under the change number.

//SSMPnnnn JOB (BLCS,4410),'SYSTEMS SOFTWARE',CLASS=S,MSGCLASS=X,

// NOTIFY=&SYSUID

//APPLY EXEC SMPEPROC

//SMPCNTL DD \*

SET BDY(zone).

...

/\*

//SMPEPROC PROC

//SMPE EXEC PGM=GIMSMP,REGION=0M,PARM='DATE=U'

//SMPCSI DD DISP=SHR,DSN=SMPE.MIA.GLOBAL.CSI

//SMPHOLD DD DUMMY

//SYSPRINT DD SYSOUT=\*

Work, log and library data sets come from DDDEF entries. The DDDEFs in each target zone point to that set's own volumes.

##### 7 Automation rules that read JES2 messages

| **Rule** | **Message** | **What it reads**                             | **Action**                                                                 |
|----------|-------------|-----------------------------------------------|----------------------------------------------------------------------------|
| J2001    | \$HASP050   | Resource name in word 6, percentage in word 8 | BERT, JOES, JQES or TGS at 80 or more: page the on-call systems programmer |
| J2004    | \$HASP095   | Whole message                                 | Page operations lead and systems programmer                                |
| J2007    | \$HASP263   | Data set name                                 | Log only                                                                   |
| J2011    | \$HASP479   | Member name                                   | Page operations lead                                                       |

##### 8 Contacts

| **Role**                  | **Name**            |
|---------------------------|---------------------|
| Manager, Systems Software | Gary Guzman         |
| Systems programmer        | Chidi Ferguson      |
| Change manager            | Susan Fields        |
| Operations shift lead     | Andre Thompson      |
| Client services director  | Elizabeth Boudreaux |

## 08\_services\_agreement\_schedule\_C.pdf

[Open the file](inputs/08_services_agreement_schedule_C.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
BL-2023-017 Schedule C
Page 1
Services Agreement BL-2023-017
Schedule C: Availability and Change Control (as amended 1 October 2025)
Between Blue Lagoon Cargo Data Services, Inc., Miami, Florida ("Provider") and Andes Pacific Cargo
Airlines ("Client").
C.1 Production systems
MIA1 and MIA2 are the Production Systems. Client work can run on either one.
C.2 Windows
Changes that stop a Production System are made on the first and third Sunday of each month, 00:00 to 06:00
Miami time. An extra window needs Client's written consent, asked for at least ten business days ahead.
C.3 Continuous service
At least one Production System shall be in service at all times, including during a window. Client does not
waive this for planned changes.
C.4 Going back
Provider shall plan each window so that every Production System can be put back to its previous level, and
be in service, before the window closes. The time this takes is part of the window.
C.5 Change package
Provider shall give Client the full change package at least two business days before the window. The
package shows each item of vendor service by number, the reason for it, the installation jobs as they will be
run, and the way back.
C.6 Freeze periods
No change is made to a Production System from 25 April to 11 May (flower season), from 22 to 26 May
(Memorial Day), or in a month-end settlement freeze (from 18:00 on the third-to-last day of the month to
06:00 on the third day of the next).
C.7 Dangerous goods declarations
Output on form DGD1 for Client shall be held for 240 minutes before it may be purged. If the dangerous
goods printer is not ready, the output shall wait for that printer. It shall not be sent to any other printer.
C.8 Security service
Provider shall install vendor service that the vendor classes as security or integrity within 45 days of release.
Provider shall tell Client the service number and the date. Provider is not required to pass on details the
vendor restricts.
C.9 Service credits
An outage of both Production Systems outside an agreed maintenance period earns Client a credit of 4% of
the monthly charge for each started half hour.
C.10 Test systems
Provider's test systems are not covered by this Schedule, so long as their use has no effect on a Production
System.

--- page 2 of 2 ---
BL-2023-017 Schedule C
Page 2
For Provider: Elizabeth Boudreaux
For Client: Winona Riley
Director, Client Services
Vice President, Technology Assurance
Signed 24 September 2025
Signed 26 September 2025
```

## 09\_miaplex\_console\_20260512.txt

[Open the file](inputs/09_miaplex_console_20260512.txt) · text, 4 KB

```
MIAPLEX OPERLOG EXTRACT   2026-05-12  07:40 TO 07:44   REQUESTED BY C FERGUSON

MIA1     07.40.10             ROUTE *ALL,D IPLINFO
MIA1     07.40.11             IEE254I  07.40.11 IPLINFO DISPLAY
 SYSTEM IPLED AT 16.21.01 ON 05/08/2026
 RELEASE z/OS 03.01.00    LICENSE = z/OS
 USED LOADM1 IN SYS0.IPLPARM ON 0A2F
 ARCHLVL = 2   MTLSHARE = N
 IEASYM LIST = (00,M1)
 IEASYS LIST = (00,M1) (OP)
 IODF DEVICE: ORIGINAL(0A2F) CURRENT(0A2F)
 IPL DEVICE: ORIGINAL(0A10) CURRENT(0A10) VOLUME(MVSRA1)
MIA2     07.40.12             IEE254I  07.40.12 IPLINFO DISPLAY
 SYSTEM IPLED AT 16.22.02 ON 05/08/2026
 RELEASE z/OS 03.01.00    LICENSE = z/OS
 USED LOADM2 IN SYS0.IPLPARM ON 0A2F
 ARCHLVL = 2   MTLSHARE = N
 IEASYM LIST = (00,M2)
 IEASYS LIST = (00,M2) (OP)
 IODF DEVICE: ORIGINAL(0A2F) CURRENT(0A2F)
 IPL DEVICE: ORIGINAL(0A10) CURRENT(0A10) VOLUME(MVSRA1)
MIAT     07.40.14             IEE254I  07.40.14 IPLINFO DISPLAY
 SYSTEM IPLED AT 16.24.04 ON 05/08/2026
 RELEASE z/OS 03.01.00    LICENSE = z/OS
 USED LOADMT IN SYS0.IPLPARM ON 0A2F
 ARCHLVL = 2   MTLSHARE = N
 IEASYM LIST = (00,MT)
 IEASYS LIST = (00,MT) (OP)
 IODF DEVICE: ORIGINAL(0A2F) CURRENT(0A2F)
 IPL DEVICE: ORIGINAL(0A10) CURRENT(0A10) VOLUME(MVSRA1)
MIA1     07.40.52             D XCF,S,ALL
MIA1     07.40.52             IXC335I  07.40.52  DISPLAY XCF
 SYSPLEX MIAPLEX
 SYSTEM   TYPE SERIAL LPAR STATUS TIME          SYSTEM STATUS
 MIA1     8561 4C1E   01   05/12/2026 07:40:51  ACTIVE  TM=STP
 MIA2     8561 4C1E   02   05/12/2026 07:40:50  ACTIVE  TM=STP
 MIAT     8561 4C1E   05   05/12/2026 07:40:51  ACTIVE  TM=STP
 SYSTEM STATUS DETECTION PARTITIONING PROTOCOL CONNECTION EXCEPTIONS:
   NONE
MIA1     07.41.20             D GRS,C
MIA1     07.41.20             ISG343I 07.41.20 GRS STATUS
 NO ENQ RESOURCE CONTENTION EXISTS
 NO REQUESTS PENDING FOR ISGLOCK STRUCTURE
 NO LATCH CONTENTION EXISTS
MIA1     07.41.44             $D MEMBER
MIA1     07.41.44             $HASP673 MEMBER(1)
$HASP673 MEMBER(1)  NAME=MIA1,STATUS=ACTIVE,IND=NO,LASTART=(2026.128,16:48:40),SSNAME=JES2,VERSION=z/OS 3.1
$HASP673 MEMBER(2)  NAME=MIA2,STATUS=ACTIVE,IND=NO,LASTART=(2026.128,16:53:07),SSNAME=JES2,VERSION=z/OS 3.1
$HASP673 MEMBER(3)  NAME=MIAT,STATUS=ACTIVE,IND=YES,LASTART=(2026.128,16:57:22),SSNAME=JES2,VERSION=z/OS 3.1
MIA1     07.42.05             $D CKPTDEF
MIA1     07.42.05             $HASP829 CKPTDEF
$HASP829 CKPTDEF  CKPT1=(STRNAME=MIAJ2CKPT1,INUSE=YES,VOLATILE=NO),
$HASP829          CKPT2=(DSNAME=SYS1.JES2.CKPT2,VOLSER=MVSC03,INUSE=YES,VOLATILE=NO),
$HASP829          NEWCKPT1=(DSNAME=SYS1.JES2.NEWCKPT1,VOLSER=MVSC01),
$HASP829          NEWCKPT2=(DSNAME=SYS1.JES2.NEWCKPT2,VOLSER=MVSC02),
$HASP829          MODE=DUPLEX,DUPLEX=ON,LOGSIZE=1,VERSIONS=(STATUS=ACTIVE,NUMBER=50),
$HASP829          RECONFIG=NO,VOLATILE=(ONECKPT=WTOR,ALLCKPT=WTOR),OPVERIFY=YES
MIA1     07.42.31             $D CKPTSPACE
MIA1     07.42.31             $HASP852 CKPTSPACE
$HASP852 CKPTSPACE  BERTNUM=30000,BERTFREE=18447,BERTWARN=80,
$HASP852            CKPT1=(CAPACITY=3583,UNUSED=1180),
$HASP852            CKPT2=(CAPACITY=3043,UNUSED=640)
MIA1     07.42.58             $D SPOOLDEF,TGSPACE
MIA1     07.42.58             $HASP844 SPOOLDEF  TGSPACE=(MAX=260640,DEFINED=195480,ACTIVE=195480,PERCENT=41.3862,FREE=114577,WARN=80)
MIA1     07.43.20             D A,MOM610
MIA1     07.43.20             IEE115I 07.43.20 2026.132 ACTIVITY
  MOM610   MOM610   STEP1    NSW  SO  A=0071   PER=NO   SMC=000
MIAT     07.43.41             D A,MOM610
MIAT     07.43.41             IEE115I 07.43.41 2026.132 ACTIVITY
  MOM610   MOM610   STEP1    NSW  SO  A=0052   PER=NO   SMC=000
```

## 10\_tidemark\_MOM\_compatibility\_bulletin.pdf

[Open the file](inputs/10_tidemark_MOM_compatibility_bulletin.pdf) · PDF, 4 KB

```
MOM-CB-61 rev 14   Tidemark Software, Reston, Virginia
Page 1
Tidemark Software
Meridian Output Manager: JES2 compatibility bulletin
MOM-CB-61 Revision 14 12 May 2026 Applies to releases 6.0 and 6.1 with z/OS 2.5 and 3.1
MOM reads the JES2 checkpoint and uses JES2 subsystem interface calls. Some JES2 service therefore needs
matching MOM service. Find your JES2 service in the table.
IBM service
What changes for MOM
MOM 6.0
MOM 6.1
OA65520 (UJ94120)
JOE token length
MP39870
In base
OA66031 (UJ94655)
SAPI browse return code
MP39902
In base
OA66788 (UJ95210)
None. Tested.
-
-
OA67188 (UJ95990)
Writer selection order
MP40197
MP40198
OA67402 (UJ96118)
None. Tested.
-
-
OA67812 (UJ96412)
New BERT accounting records in the
checkpoint
MP40216
MP40217
OA68120 (UJ97055)
As OA67812, and SSI function 80 output
changes
Not supported. Move
to 6.1.
MP40217 and
MP40231
OA67946 (UJ96735)
None. Tested.
-
-
Order of installation
MOM reads one checkpoint for the whole multi-access spool. For OA67812 and OA68120, the MOM service
must be active on every member where MOM runs before the first member starts with the JES2 service. MOM
with this service works with older JES2 levels, so it can go in at any earlier time.
If MOM without the service reads a changed checkpoint, it issues MOM0902E and stops selecting output. No
output is lost, but none is printed until MOM is restarted with the right service.
Customer zaps and exits
MP40231 is a full replacement for MOMDGRT, MOMCKRD and MOMSSI80. Zaps written for an earlier level of
these modules are not carried forward by Tidemark. Optional zaps that Tidemark supplied before revision 12 are
included in the base. Module MOMDGRT has a patch area, marked PATCH***, at the end of the CSECT.
Revision history
Rev 14, 12 May 2026: OA68120 added. Rev 13, 16 April 2026: OA67812, OA67946 added. Rev 12, 26 March
2026: OA67188, OA67402 added.
```

## 11\_change\_and\_capacity\_log.xlsx

[Open the file](inputs/11_change_and_capacity_log.xlsx) · Excel workbook, 10 KB

**Sheet: Changes**

| Change | Date | System | Set | Summary | Owner | Result |
|---|---|---|---|---|---|---|
| CHG0048112 | 2026-01-15 | (library only) | A | January refresh. Set A rebuilt. LCSMF01, LCRAC01, LCMOM01 applied. | Jeremy Boyd | Complete |
| CHG0048112 | 2026-01-15 | MIAT | A | IPL from set A for proving | Andre Thompson | Complete |
| CHG0048112 | 2026-01-18 | MIA1, MIA2 | A | Rolling IPL to set A | Andre Thompson | Complete 02:47 |
| CHG0048140 | 2026-01-28 | (library only) | B | January refresh. Set B rebuilt to the same level as set A, with the same local modifications. | Jeremy Boyd | Complete |
| CHG0048140 | 2026-01-29 | MIAT | B | IPL from set B for proving | Andre Thompson | Complete |
| CHG0048163 | 2026-02-01 | MIA1, MIA2 | B | Rolling IPL to set B, to prove it | Andre Thompson | Complete 02:56 |
| CHG0048171 | 2026-02-09 | MIA1 | - | OSA firmware, port 2A0 | Andre Thompson | Complete |
| CHG0048190 | 2026-02-15 | MIA1, MIA2 | - | CICS storage limits raised. CICS restart only. | Chidi Ferguson | Complete |
| CHG0048202 | 2026-02-24 | All | - | DASD microcode, box 2 | Andre Thompson | Complete |
| CHG0048215 | 2026-03-01 | MIA2 | - | Page data set added, dynamic | Chidi Ferguson | Complete |
| CHG0048238 | 2026-03-11 | MIAT | - | Db2 test member rebuilt | Chidi Ferguson | Complete |
| CHG0048251 | 2026-03-15 | MIA1, MIA2 | - | WLM policy BLC2026A activated | Chidi Ferguson | Complete |
| CHG0048266 | 2026-03-24 | All | - | Automation rule J2011 added | Chidi Ferguson | Complete |
| CHG0048270 | 2026-03-27 | - | - | Local modifications handed over from Jeremy Boyd | Gary Guzman | Complete |
| CHG0048297 | 2026-04-12 | All | B | Generator load test. All three systems down 02:00 to 05:10, client consents on file. JES2 all-member warm start at 04:22. | Andre Thompson | Complete |
| CHG0048305 | 2026-04-16 | (library only) | A | Corrective service: PDSE damage on shared data sets (INC0090114), output selection loop, XCF path restart. With the matching MOM service. | Chidi Ferguson | Complete |
| CHG0048305 | 2026-04-16 | MIAT | A | IPL from set A for proving | Andre Thompson | Complete |
| CHG0048305 | 2026-04-19 | MIA1, MIA2 | A | Rolling IPL to set A. Single-member JES2 warm starts. | Andre Thompson | Complete 02:49 |
| CHG0048322 | 2026-04-22 | MIAT | - | CICS test region COBOL runtime change | Chidi Ferguson | Complete |
| INC0090377 | 2026-05-08 | All | A | JES2 stopped taking work 14:06, no BERTs left. All systems re-IPLed from set A. JES2 all-member warm start 16:48. Service back 17:31. | Andre Thompson | Open, problem PRB0011802 |
| CHG0048351 | 2026-05-17 | MIA1, MIA2 |   | Reserved: follow-up to INC0090377 | Susan Fields | Awaiting package |

**Sheet: Windows**

| Date | Day | Window | Status | Note |
|---|---|---|---|---|
| 2026-05-03 | Sun | 00:00 to 06:00 | Not used | Flower season freeze, 25 April to 11 May |
| 2026-05-17 | Sun | 00:00 to 06:00 | Open | Held for CHG0048351 |
| 2026-05-24 | Sun | - | No window | Memorial Day freeze, 22 to 26 May |
| 2026-05-31 | Sun | - | No window | Month-end settlement freeze, 29 May 18:00 to 3 June 06:00 |
| 2026-06-07 | Sun | 00:00 to 06:00 | Open |   |
| 2026-06-21 | Sun | 00:00 to 06:00 | Open | CICS maintenance pencilled in, can move |
| 2026-07-05 | Sun | 00:00 to 06:00 | Not used | Independence Day weekend, staffing |
| 2026-07-19 | Sun | 00:00 to 06:00 | Open | July refresh |

**Sheet: BERT log**

| Date | BERTs in use at 05:00 | Highest in use that day | Time of highest | Multi-group jobs purged on another member | Remark |
|---|---|---|---|---|---|
| 2026-04-12 | 7910 | 10108 | 14:56 | 577 | First reading after the all-member warm start |
| 2026-04-13 | 8367 | 12098 | 15:50 | 1066 |   |
| 2026-04-14 | 9194 | 12834 | 14:00 | 1014 |   |
| 2026-04-15 | 9990 | 13767 | 15:07 | 1012 |   |
| 2026-04-16 | 10777 | 14683 | 14:52 | 1038 |   |
| 2026-04-17 | 11597 | 15438 | 14:01 | 1014 |   |
| 2026-04-18 | 12384 | 14410 | 14:23 | 631 |   |
| 2026-04-19 | 12870 | 15086 | 15:44 | 621 | Rolling IPL 00:00 to 02:49 |
| 2026-04-20 | 13347 | 16953 | 14:49 | 983 |   |
| 2026-04-21 | 14124 | 17829 | 14:33 | 1077 |   |
| 2026-04-22 | 14956 | 18574 | 14:38 | 1071 |   |
| 2026-04-23 | 15785 | 19668 | 13:35 | 1022 |   |
| 2026-04-24 | 16581 | 20195 | 14:24 | 1003 |   |
| 2026-04-25 | 17365 | 19691 | 14:49 | 592 |   |
| 2026-04-26 | 17835 | 19844 | 13:01 | 603 |   |
| 2026-04-27 | 18302 | 22081 | 13:23 | 1005 |   |
| 2026-04-28 | 19082 | 22709 | 14:20 | 1010 |   |
| 2026-04-29 | 19879 | 23572 | 14:32 | 1060 |   |
| 2026-04-30 | 20711 | 24344 | 13:04 | 996 |   |
| 2026-05-01 | 21490 | 25168 | 13:22 | 1056 |   |
| 2026-05-02 | 22310 | 24515 | 15:56 | 641 |   |
| 2026-05-03 | 22807 | 24812 | 13:36 | 628 |   |
| 2026-05-04 | 23292 | 27017 | 14:06 | 1022 |   |
| 2026-05-05 | 24099 | 27868 | 14:31 | 1059 |   |
| 2026-05-06 | 24934 | 28515 | 13:06 | 1034 |   |
| 2026-05-07 | 25748 | 29308 | 13:18 | 1036 |   |
| 2026-05-08 | 26555 | 30000 | 14:06 | 1025 | BERTNUM reached. INC0090377. |
| 2026-05-09 | 7940 | 10301 | 14:20 | 630 | First reading after the all-member warm start |
| 2026-05-10 | 8429 | 10699 | 14:17 | 585 |   |
| 2026-05-11 | 8888 | 12450 | 13:58 | 1009 |   |
| 2026-05-12 | 9667 |   |   |   | Extract taken 07:30 |

## 12\_ibm\_case\_TS021884907.txt

[Open the file](inputs/12_ibm_case_TS021884907.txt) · text, 3 KB

```
IBM SUPPORT   CASE TS021884907   SEVERITY 1, NOW 3
CUSTOMER  Blue Lagoon Cargo Data Services, Inc.     PRODUCT  z/OS 3.1 JES2 (5752SC1BH)
TITLE     JES2 stopped accepting work, $HASP050 BERT 100%
PRINTED   2026-05-12 07:15 by Chidi Ferguson

2026-05-08 14:31  CUSTOMER (A. Thompson)
  $HASP050 JES2 RESOURCE SHORTAGE OF BERT - 80% UTILIZATION REACHED came out on 30 April at
  13:01. It was logged and not followed up. At 14:06 today utilization reached 100% and
  no new work was accepted on any member. Need help getting back.

2026-05-08 15:02  IBM
  $D CKPTSPACE shows BERTFREE=0. Dump requested of JES2 and the checkpoint structure on
  MIA1. A raise of BERTNUM by command is not processed once BERTs are at zero. An
  all-member warm start will rebuild the BERT chains.

2026-05-08 17:40  CUSTOMER (A. Thompson)
  All-member warm start done at 16:48. Service restored 17:31. Dump uploaded.

2026-05-09 11:20  IBM
  Dump shows about 19,000 BERTs that belong to no job. They are second and later output
  groups of jobs that were purged on a member other than the one that made the output.
  This is OA67812. The fix is UJ96412. Please check current HOLDDATA and all ++HOLD
  text before you install it. We cannot supply a separate fix or a ++APAR for this one.

2026-05-11 09:48  CUSTOMER (C. Ferguson)
  Does restarting one member at a time give the lost BERTs back? What can we do until
  the service is on?

2026-05-11 16:05  IBM
  No. A single-member warm start or a hot start does not give them back. Only an
  all-member warm start does. The loss goes on at the same rate until the fix is active
  on all members. It follows the number of multi-group jobs purged on another member.
  BERTNUM can be raised while JES2 is running, with $T CKPTSPACE,BERTNUM=nnnnnn, as long
  as there is room. Allow 17 4K records for each 1,000 BERTs. A value of BERTNUM can not be
  made smaller again without an all-member warm start. There is no other way around it.
  The share of BERTs in use goes up and down with the working day, so look at the daily
  high as well as the overnight low.

2026-05-12 07:10  CUSTOMER (C. Ferguson)
  Please send the current JES2 APAR list for our release.

2026-05-12 07:14  IBM
  Search result, JES2 3.1, changed since 2026-04-01:

  OA67188  CLOSED  UJ95990  Output group selection loop when a writer name is changed by $TO.
  OA67402  CLOSED  UJ96118  Coexistence for OA67812.
  OA67812  CLOSED  UJ96412  BERTs not returned when multi-group output is purged on another
                            member.
  OA67916  OPEN    -        ABEND0C4 in $D O after UJ96735 when more than 9,999 groups match.
  OA67946  CLOSED  UJ96735  $D O shows a wrong count.
  OA68120  CLOSED  UJ97055  $HASP095 when a member is restarted while another member is
                            purging, after UJ96412. Affects any MAS with two or more members.
                            The whole MAS can go down.
  OA68377  OPEN    -        $HASP095 during a checkpoint reconfiguration dialog, after UJ97055.
                            Affects only users with both CKPT1 and CKPT2 in coupling facility
                            structures. Users with either checkpoint on DASD are not affected.
                            Estimated fix date end of June 2026.
```
