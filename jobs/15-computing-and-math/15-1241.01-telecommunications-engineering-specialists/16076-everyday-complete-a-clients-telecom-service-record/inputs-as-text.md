# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TS-14\_Telecom\_Service\_Record\_blank.xlsx

[Open the file](inputs/TS-14_Telecom_Service_Record_blank.xlsx) · Excel workbook, 16 KB

**Sheet: Cover**

| GLASSELL YARD STUDIOS |   |   |   |   |
|---|---|---|---|---|
| Telecom Service Record |   |   |   |   |
| Support activity and completed installations for one client, one period |   |   |   |   |
| Client and period |   |   |   |   |
| Client |   |   |   |   |
| Production |   |   |   |   |
| Location(s) |   |   |   |   |
| Period covered |   |   |   |   |
| Work orders |   |   |   |   |
| Prepared by |   |   |   |   |
| Date prepared |   |   |   |   |
| Totals for the period |   |   |   |   |
| Tickets logged |   | Equipment in service at period end |   |   |
| Closed |   | Equipment removed or replaced |   |   |
| Resolved |   | Cable runs new or repaired |   |   |
| Temporary |   | Number of outages |   |   |
| Open |   | Total outage time (h:mm) |   |   |
| Duplicate |   | Longest outage (ticket, h:mm) |   |   |
| Items outstanding at period end |   |   |   |   |
| Ticket | Location | What is outstanding | Who has it | Due / next update |
| Client acknowledgment of equipment listed |   |   |   |   |
| Name and title |   |   |   |   |
| Signature |   |   |   |   |
| Date |   |   |   |   |

**Sheet: Support Log**

| Support Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per helpdesk ticket, in ticket order. All times Pacific. Codes and rules are on the last sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Opened | Reported by | Location | Service | Problem reported | Cause found | Cause code | Corrective action | Technician | Service effect | Outage start | Service restored / work done | Outage (h:mm) | Status at period end | Follow-up, owner, date |

**Sheet: Equipment**

| Installed Equipment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per item issued to the client, including items since removed or replaced. All equipment remains the property of Glassell Yard Studios. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Room | Position | Equipment | Model | Serial no. | MAC address | Ext. / name | Jack | Switch / port | Work order / ticket | In service | Acceptance test | Status at period end | Removed | Remarks |

**Sheet: Cabling**

| Cable Runs New or Repaired |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per run, showing the final test. |   |   |   |   |   |   |   |   |   |   |
| Jack / cable ID | Room | New / repaired | Work order / ticket | Length (ft) | Test limit | NEXT margin (dB) | Final result | Test date | In use for | Remarks |

**Sheet: Codes**

| Codes and Rules |   |
|---|---|
| Cause code |   |
| CFG | Wrong or leftover setting in our equipment |
| CAB | Cabling, patching or termination |
| RF | Wi-Fi coverage or access point placement |
| EQP | Failure of equipment issued to the client |
| INF | Failure of lot infrastructure (switches, optics, fiber, power) |
| DMG | Physical damage after installation |
| CAR | Carrier or other outside provider |
| REQ | Request for new or changed service, no fault |
| Service effect |   |
| Outage | The service could not be used at all at that location |
| Degraded | The service worked, but with a fault the user could notice |
| None | No loss of service |
| Outage time |   |
| Start | First loss shown in the switch log. If the log does not show it, the time the ticket was opened. |
| End | Time the technician recorded the service working again. |
| Rounding | Drop the seconds. Outages only; leave blank for Degraded and None. |
| Duplicates | Outage time goes on the first ticket only. |
| Status at period end |   |
| Closed | Work finished and the client has confirmed it. |
| Resolved | Work finished and tested, client has not confirmed yet. |
| Temporary | Service is running on a temporary fix, permanent work still to come. |
| Open | Fault or request still outstanding. |
| Duplicate | Same fault as an earlier ticket. Give the earlier ticket number. |
| Equipment status |   |
| In service | Installed and working at period end |
| In service - temporary | Loaner standing in for a failed item |
| Removed - returned | Taken back in good order |
| Removed - failed | Taken back defective |
| What goes on the sheets |   |
| Equipment | Phones, fax adapters and access points issued to the client. Moved items keep one row, showing where they are now. Lot infrastructure and client-owned or rented devices are not listed. |
| Cabling | Runs added for the client, and any existing run we repaired. |

## cable\_tests\_LinkWare\_export.csv

[Open the file](inputs/cable_tests_LinkWare_export.csv) · CSV table, 2 KB

| Cable ID | Date &amp; Time | Test Limit | Cable Type | Length (ft) | NEXT Margin (dB) | Result | Operator | Tester S/N | Comments |
|---|---|---|---|---|---|---|---|---|---|
| CLG-C2-01 | 01/05/2026 10:41 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 118 | 7.9 | PASS | CMARQUEZ | 2931047 |   |
| CLG-C2-02 | 01/05/2026 10:52 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 96 | 8.3 | PASS | CMARQUEZ | 2931047 |   |
| CLG-C2-03 | 01/05/2026 11:07 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 171 | 6.8 | PASS | CMARQUEZ | 2931047 |   |
| C202-3 | 01/05/2026 13:05 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 104 | 7.4 | PASS | CMARQUEZ | 2931047 |   |
| C209-1 | 01/05/2026 13:19 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 163 | 6.1 | PASS | CMARQUEZ | 2931047 |   |
| C212-1 | 01/05/2026 13:33 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 182 | 5.7 | PASS | CMARQUEZ | 2931047 |   |
| C214-1 | 01/05/2026 13:46 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 197 | -1.8 | FAIL | CMARQUEZ | 2931047 | NEXT 3,6-4,5 at jack end |
| C214-1 | 01/05/2026 14:02 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 197 | 5.2 | PASS | CMARQUEZ | 2931047 | Retest, jack re-terminated |
| CLG-C2-04 | 01/09/2026 13:26 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 158 | 6.6 | PASS | CMARQUEZ | 2931047 |   |
| S4-03 | 01/12/2026 09:38 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 142 | 7.0 | PASS | CMARQUEZ | 2931047 |   |
| CLG-S4-01 | 01/12/2026 09:55 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 128 | 7.7 | PASS | CMARQUEZ | 2931047 |   |
| CLG-S4-02 | 01/12/2026 10:10 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 211 | 5.5 | PASS | CMARQUEZ | 2931047 |   |
| C213-1 | 01/21/2026 09:14 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 189 | 5.9 | PASS | TCARROLL | 2931047 |   |
| C212-2 | 01/22/2026 16:38 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 180 |   | FAIL | TCARROLL | 2931047 | Wire map: open, pin 8 at jack end (3 ft) |
| C212-2 | 01/22/2026 16:56 | TIA Cat 6 Perm. Link | Cat 6 U/UTP | 179 | 4.8 | PASS | TCARROLL | 2931047 | Retest, jack re-terminated |

## endpoint\_check\_2026-01-23.txt

[Open the file](inputs/endpoint_check_2026-01-23.txt) · text, 11 KB

```
End-of-period check, Second Lantern Productions
Pulled Fri 01/23/2026 17:05-17:15 PST   T. Carroll

SW-C2-01#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      C201-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/2      C202-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/3      C202-2             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/4      C202-3             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/5      C203-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/6      C204-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/7      C205-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/8      C206-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/9      C206-2             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/10     C208-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/11     C208-2             disabled     110          auto   auto 10/100/1000BaseTX
Gi1/0/12     C209-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/13     C211-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/14     C212-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/15     C212-2             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/16     C214-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/17     C215-1             connected    120        a-full  a-100 10/100/1000BaseTX
Gi1/0/18     C215-2             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/19     C207-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/20     C213-1             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/21     C203-2             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/22     C204-2             notconnect   110          auto   auto 10/100/1000BaseTX
Gi1/0/23     C206-3             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/24     C206-4             notconnect   110          auto   auto 10/100/1000BaseTX
Gi1/0/25     C209-2             notconnect   110          auto   auto 10/100/1000BaseTX
Gi1/0/26     C211-2             notconnect   110          auto   auto 10/100/1000BaseTX
Gi1/0/27     C202-4             notconnect   110          auto   auto 10/100/1000BaseTX
Gi1/0/28                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/29                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/30                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/31                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/32                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/33                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/34                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/35                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/36                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/37                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/38                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/39                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/40                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/41     CLG-C2-01          connected    140        a-full a-1000 10/100/1000BaseTX
Gi1/0/42     CLG-C2-02          connected    140        a-full a-1000 10/100/1000BaseTX
Gi1/0/43     CLG-C2-03 CAPPED   notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/44     CLG-C2-04          connected    140        a-full a-1000 10/100/1000BaseTX
Gi1/0/45                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/46                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/47                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/48                        notconnect   1            auto   auto 10/100/1000BaseTX
Te1/1/1      UPLINK MDF         connected    trunk        full    10G SFP-10GBase-LR

SW-C2-01#show lldp neighbors
Device ID           Local Intf     Hold-time  Capability      Port ID
Poly VVX 450        Gi1/0/1        180        B,T             6416.7f3b.23a4
Poly VVX 250        Gi1/0/2        180        B,T             6416.7f3e.9bd7
Poly VVX 250        Gi1/0/3        180        B,T             6416.7f27.1d71
Poly VVX 250        Gi1/0/4        180        B,T             6416.7f59.48d4
Poly VVX 450        Gi1/0/5        180        B,T             6416.7f6d.5912
Poly VVX 450        Gi1/0/6        180        B,T             6416.7f36.0ea5
Poly Trio 8500      Gi1/0/7        180        T               6416.7f30.ce34
Poly VVX 250        Gi1/0/8        180        B,T             6416.7f62.0219
Poly VVX 250        Gi1/0/9        180        B,T             6416.7ff7.4569
Poly VVX 250        Gi1/0/10       180        B,T             6416.7f4a.6706
Poly VVX 250        Gi1/0/12       180        B,T             6416.7f33.f418
Poly VVX 250        Gi1/0/13       180        B,T             6416.7f3b.3ee6
Poly VVX 250        Gi1/0/14       180        B,T             6416.7fd9.7aea
Poly VVX 250        Gi1/0/16       180        B,T             6416.7f7f.cb21
Poly VVX 250        Gi1/0/19       180        B,T             6416.7f36.146b
Poly VVX 250        Gi1/0/20       180        B,T             6416.7f4a.7d2b
AP-C2-01            Gi1/0/41       120        B               Gi0
AP-C2-02            Gi1/0/42       120        B               Gi0
AP-C2-03            Gi1/0/44       120        B               Gi0
SW-MDF-CORE         Te1/1/1        120        B,R             Te1/0/14

Total entries displayed: 20

SW-S4-01#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      S4-01              connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/2      S4-02              connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/3      S4-03              connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/4                         notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/5                         notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/6                         notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/7                         notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/8                         notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/9      S4-05 DIT          notconnect   110          auto   auto 10/100/1000BaseTX
Gi1/0/10                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/11                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/12                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/13     CLG-S4-01          connected    140        a-full a-1000 10/100/1000BaseTX
Gi1/0/14     CLG-S4-02          connected    140        a-full a-1000 10/100/1000BaseTX
Gi1/0/15                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/16                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/17                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/18                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/19                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/20                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/21                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/22                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/23                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/24                        notconnect   1            auto   auto 10/100/1000BaseTX
Te1/1/1      UPLINK MDF         connected    trunk        full    10G SFP-10GBase-LR

SW-S4-01#show lldp neighbors
Device ID           Local Intf     Hold-time  Capability      Port ID
Poly VVX 250        Gi1/0/1        180        B,T             6416.7f14.da0a
Poly VVX 250        Gi1/0/2        180        B,T             6416.7fa7.682d
Poly VVX 250        Gi1/0/3        180        B,T             6416.7f45.3604
AP-S4-01            Gi1/0/13       120        B               Gi0
AP-S4-02T           Gi1/0/14       120        B               Gi0
SW-MDF-CORE         Te1/1/1        120        B,R             Te1/0/19

Total entries displayed: 6

WLC-GYS#show ap summary | include C2-|S4-
AP Name      AP Model     Ethernet MAC    Location                                State
AP-C2-01     C9120AXI-B   5ce1.76eb.ea87  C2 corridor, Ceiling outside C202       Registered
AP-C2-02     C9120AXI-B   5ce1.769f.8412  C2 corridor, Ceiling outside C206       Registered
AP-C2-03     C9120AXI-B   5ce1.7674.2d60  C2 corridor, Ceiling outside C209       Registered
AP-S4-01     C9120AXI-B   5ce1.7624.5856  Stage 4, East wall, 14 ft               Registered
AP-S4-02T    C9115AXI-B   5ce1.76e6.7c62  Stage 4, West wall above video village  Registered

CALL SERVER  >  Endpoints  >  filter: tenant = SECOND LANTERN
Ext   Display name        Model      MAC                IP             Status      Registered since
7201  HN Reception        VVX 450    64:16:7F:3B:23:A4  10.20.120.21   Registered  01/14/26 10:37
7202  R Howard            VVX 450    64:16:7F:6D:59:12  10.20.120.22   Registered  01/14/26 10:37
7203  F Santiago          VVX 450    64:16:7F:36:0E:A5  10.20.120.23   Registered  01/14/26 10:35
7204  HN Prod Office 1    VVX 250    64:16:7F:3E:9B:D7  10.20.120.24   Registered  01/14/26 10:35
7205  HN Prod Office 2    VVX 250    64:16:7F:27:1D:71  10.20.120.25   Registered  01/14/26 10:37
7206  HN Prod Office 3    VVX 250    64:16:7F:59:48:D4  10.20.120.26   Registered  01/14/26 10:34
7207  J Daniels           VVX 250    64:16:7F:62:02:19  10.20.120.27   Registered  01/14/26 10:37
7208  HN Accounting 2     VVX 250    64:16:7F:F7:45:69  10.20.120.28   Registered  01/14/26 10:35
7209  HN Locations 1      VVX 250    64:16:7F:4A:67:06  10.20.120.29   Registered  01/14/26 10:35
7211  HN Art Dept         VVX 250    64:16:7F:33:F4:18  10.20.120.31   Registered  01/14/26 10:34
7212  HN Casting          VVX 250    64:16:7F:3B:3E:E6  10.20.120.32   Registered  01/14/26 10:36
7213  A Banks             VVX 250    64:16:7F:D9:7A:EA  10.20.120.33   Registered  01/16/26 11:08
7214  HN Writers Room     VVX 250    64:16:7F:7F:CB:21  10.20.120.34   Registered  01/14/26 10:34
7215  HN Fax              HT802      C0:74:AD:39:25:AE  10.20.120.35   Registered  01/14/26 10:37
7216  HN Conference       Trio 8500  64:16:7F:30:CE:34  10.20.120.36   Registered  01/14/26 10:36
7217  HN Payroll          VVX 250    64:16:7F:36:14:6B  10.20.120.37   Registered  01/21/26 10:22
7218  HN VFX              VVX 250    64:16:7F:4A:7D:2B  10.20.120.38   Registered  01/21/26 11:36
7240  Stage 4 SM Desk     VVX 250    64:16:7F:14:DA:0A  10.20.121.21   Registered  01/13/26 08:48
7241  Stage 4 Video Vlg   VVX 250    64:16:7F:45:36:04  10.20.121.22   Registered  01/12/26 11:34
7242  Stage 4 Office      VVX 250    64:16:7F:A7:68:2D  10.20.121.23   Registered  01/12/26 11:41

20 endpoints, 20 registered
```

## helpdesk\_tickets\_SecondLantern\_0105-0123.csv

[Open the file](inputs/helpdesk_tickets_SecondLantern_0105-0123.csv) · CSV table, 5 KB

| Ticket | Opened | Reported By | Client | Location | Category | Priority | Subject | Description | Assigned To | Linked WO | Parent Ticket | HD Status | Last Updated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TS-26-0118 | 01/06/2026 17:20 | Santiago, F | Second Lantern Productions | C202 | Voice | P3 | Phone dead C202 | 3rd desk in the bullpen (by the door) phone has no screen, nothing. Other two are fine. x7206 | Carroll, T | WO-26-0011 |   | Closed | 01/07/2026 08:40 |
| TS-26-0121 | 01/07/2026 09:12 | Daniels, J | Second Lantern Productions | C206 | Voice | P2 | Cant call long distance | Calling our payroll house in New York, get a fast busy as soon as I finish dialing. Local calls and calls inside the lot go through. Same on the clerks phone next to me | Carroll, T |   |   | Closed | 01/07/2026 10:05 |
| TS-26-0126 | 01/07/2026 14:30 | Howard, R | Second Lantern Productions | C205 | Voice | P2 | Conf room phone choppy | Network call this afternoon, they kept saying we were cutting in and out. We could hear them breaking up also. Happened on both calls today | Carroll, T |   |   | Closed | 01/08/2026 09:20 |
| TS-26-0133 | 01/08/2026 11:05 | Santiago, F | Second Lantern Productions | C209 | Wi-Fi | P3 | Wifi bad in Art Dept | Art dept laptops drop off wifi or crawl, worst at the back desks. OK if they walk down to the bullpen | Marquez, C |   |   | Closed | 01/12/2026 10:15 |
| TS-26-0139 | 01/09/2026 09:48 | Daniels, J | Second Lantern Productions | C215 | Voice | P3 | Fax not sending | Receives fine. Sending anything more than a page errors out, tried 4 times to 2 diff numbers. A one page cover went thru once | Carroll, T |   |   | Closed | 01/09/2026 14:30 |
| TS-26-0147 | 01/12/2026 15:50 | Santiago, F | Second Lantern Productions | C215 | Data | P4 | New copier needs network | Rental co. dropped off the copier. Needs to be on the network so everybody can print to it. Jack next to the fax | Carroll, T |   |   | Closed | 01/13/2026 09:30 |
| TS-26-0151 | 01/13/2026 08:15 | Santiago, F | Second Lantern Productions | Stage 4 | Voice | P2 | Stage mgr phone dead | AD says the stage managers desk phone on 4 is dead, was working last night. Shooting today | Marquez, C |   |   | Closed | 01/13/2026 11:10 |
| TS-26-0158 | 01/14/2026 09:47 | Howard, R | Second Lantern Productions | Bldg C 2nd fl | Multiple | P1 | Everything down | Phones and internet are out on the whole floor. Called from my cell | Marquez, C |   |   | Closed | 01/20/2026 09:10 |
| TS-26-0159 | 01/14/2026 09:49 | Daniels, J | Second Lantern Productions | C206 | Voice | P2 | phones + internet out | No phone no internet in accounting, payroll is due today | Marquez, C |   | TS-26-0158 | Duplicate | 01/14/2026 09:56 |
| TS-26-0160 | 01/14/2026 09:55 | Banks, A | Second Lantern Productions | C212 | Data | P2 | Upload died | Dailies upload stopped partway, no network on the workstation | Marquez, C |   | TS-26-0158 | Duplicate | 01/14/2026 09:57 |
| TS-26-0163 | 01/14/2026 14:20 | Howard, R | Second Lantern Productions | C201 | Voice | P4 | Main line rollover | When reception steps away the main number just rings. Can it roll to the bullpen after 4 rings and then voicemail | Carroll, T |   |   | Closed | 01/15/2026 10:50 |
| TS-26-0170 | 01/16/2026 10:30 | Banks, A | Second Lantern Productions | C212 | Voice | P3 | Desk phone went dark | x7213 screen went blank while I was away from the desk, no dial tone. Unplugged and replugged it, nothing | Carroll, T |   |   | Closed | 01/16/2026 13:15 |
| TS-26-0174 | 01/20/2026 08:05 | Santiago, F | Second Lantern Productions | Stage 4 | Wi-Fi | P2 | No wifi at video village | DIT and script supervisor have no wifi at video village since crew call. Other end of the stage works | Marquez, C |   |   | Pending Parts | 01/23/2026 14:05 |
| TS-26-0178 | 01/20/2026 13:40 | Daniels, J | Second Lantern Productions | C207 | Voice | P4 | Two more phones | Need a phone for payroll in 207, starts Wed. Rebecca also wants one for VFX in 213 - same visit if you can | Carroll, T | WO-26-0034 |   | Closed | 01/21/2026 15:20 |
| TS-26-0181 | 01/21/2026 16:10 | Howard, R | Second Lantern Productions | C203 | Voice | P2 | Calls dropping | Long calls drop. Three today, every one at about 15 minutes. All were people calling in to me from outside. Calls I make out seem fine | Carroll, T |   |   | Pending Carrier | 01/23/2026 16:20 |
| TS-26-0185 | 01/22/2026 09:20 | Santiago, F | Second Lantern Productions | C208 | Voice | P4 | Take out a phone | Locations is down to one person. Please pick up the 2nd phone x7210 so we are not on the hook for it | Carroll, T |   |   | Closed | 01/22/2026 11:00 |
| TS-26-0188 | 01/22/2026 15:45 | Banks, A | Second Lantern Productions | C212 | Data | P3 | Slow uploads | Workstation uploads about a tenth of what I get on the machine in 213. Wired. Been that way a few days, thought it was the server | Carroll, T |   |   | Resolved | 01/22/2026 17:10 |
| TS-26-0190 | 01/23/2026 11:30 | Howard, R | Second Lantern Productions | C201 | Voice | P3 | Wrong name on caller ID | Two agents told me our calls come up as MERIDIAN POINT PICTURES. That must be whoever had the office before us | Carroll, T |   |   | Pending Carrier | 01/23/2026 15:35 |

## helpdesk\_worklog\_SecondLantern.txt

[Open the file](inputs/helpdesk_worklog_SecondLantern.txt) · text, 9 KB

```
GLASSELL YARD STUDIOS  -  TELECOM SERVICES HELPDESK
WORKLOG EXPORT
Client: Second Lantern Productions ("Harbor Nine")     Tickets opened 01/05/2026 - 01/23/2026
Exported 01/26/2026 07:52 PST     All times Pacific
SD = S. Dominguez (helpdesk)   CM = C. Marquez   TC = T. Carroll   OA = O. Anderson
================================================================================

TS-26-0118   Phone dead C202
  01/06 17:24 SD  Assigned TC, still on site.
  01/06 17:41 TC  No PoE, no link on Gi1/0/4. Phone OK on desk 2's cord. C202-3 is one of the
                  new drops, never got patched at the C2 panel. Patched C202-3 > Gi1/0/4.
  01/06 17:52 TC  Up and registered as 7206. Called in and out OK, 933 OK.
  01/07 08:40 SD  Santiago says good. Closed.

TS-26-0121   Cant call long distance
  01/07 09:15 SD  Assigned TC.
  01/07 09:31 TC  7207 + 7208 were built COS-LOCAL, rest of the office is COS-DOMESTIC. My typo on
                  the import sheet. Changed both. Checked the other 14 exts, all DOMESTIC.
  01/07 09:40 TC  Test call to a 212 number from both phones OK.
  01/07 10:05 TC  Daniels got through to payroll house. Closed.

TS-26-0126   Conf room phone choppy
  01/07 14:36 SD  Assigned TC.
  01/07 15:02 TC  Trio has a 10.20.110.x address, so it's on the data vlan. Gi1/0/7 still had the
                  last tenant's port config, no voice vlan = no QoS. 4% loss + high jitter on
                  the 2 pm call record.
  01/07 15:10 TC  Put the standard phone template on Gi1/0/7 (voice vlan 120, trust dscp).
                  Rebooted Trio, came up 10.20.120.x.
  01/07 15:25 TC  10 min test call to my cell, clean, 0 loss.
  01/08 09:20 SD  Howard: this morning's call was fine. Closed.

TS-26-0133   Wifi bad in Art Dept
  01/08 11:12 SD  Assigned CM.
  01/08 14:20 CM  Walked it. -74 to -78 dBm at the back desks in C209. AP-C2-03 is outside C211
                  right up against the supply duct, duct is between it and Art. Needs to move
                  to the corridor ceiling outside C209. New drop needed. Told Santiago tomorrow.
  01/09 13:30 CM  Pulled + tested CLG-C2-04. Old drop CLG-C2-03 capped and left above ceiling.
  01/09 13:55 CM  AP-C2-03 (same unit) rehung outside C209 on CLG-C2-04, Gi1/0/44. Joined WLC.
                  -56 to -59 dBm at the back desks. Roams OK to C2-02.
  01/12 10:15 SD  Santiago: Art has had no drops since Friday. Closed.

TS-26-0139   Fax not sending
  01/09 09:55 SD  Assigned TC.
  01/09 11:20 TC  HT802 was on T.38. Our SIP trunk doesn't do T.38, carrier rejects the switchover
                  (488) and the fax errors out. Short ones sometimes squeak by.
  01/09 11:35 TC  FXS1 fax mode > pass-through, PCMU first, silence supp. + echo cancel off.
  01/09 11:50 TC  5 pg out to two outside numbers OK, 3 pg in OK.
  01/09 14:30 SD  Daniels sent a 12 pg with no error. Closed.

TS-26-0147   New copier needs network
  01/12 15:58 SD  Assigned TC. Copier belongs to their rental co., we only do the jack.
  01/12 17:20 TC  C215-2 patched to Gi1/0/18, data vlan 110. DHCP reservation 10.20.110.40.
  01/12 17:35 TC  Printed from a laptop in C202 and from wifi. 
  01/13 09:30 SD  Santiago: printing OK from all departments. Closed.

TS-26-0151   Stage mgr phone dead
  01/13 08:18 SD  Assigned CM, shoot day.
  01/13 08:36 CM  Patch cord from S4-01 to the desk is crushed, looks like a cart ran over it.
                  Jack and phone are fine.
  01/13 08:50 CM  New 25 ft cord, run around behind the desk and under cable ramp where it crosses
                  the walkway. Phone registered, in/out OK.
  01/13 11:10 SD  Santiago confirms w/ stage. Closed.

TS-26-0158   Everything down                                    ** P1 **
  01/14 09:49 SD  Assigned CM. OA told.
  01/14 09:56 SD  0159 (Daniels) and 0160 (Banks) are the same thing, linked here.
  01/14 10:02 CM  In IDF C2. Switch has power, phones are lit but "not registered". Uplink Te1/1/1
                  is down. 
  01/14 10:17 CM  In MDF. No light out of the 10G LR optic on the core end. Fiber is good, checked
                  with the meter. Optic is dead. 2 yrs old.
  01/14 10:31 CM  No spare 10G LR on the shelf. Put 1G LX optics on both ends to get them back up.
  01/14 10:38 CM  16 of 16 extensions registered, internet good from C203 + C212. Floor is running
                  on a 1G uplink for now. Called Howard, she's up.
  01/14 11:05 OA  Two 10G LR ordered, one for this and one for the shelf. Keep this open until the
                  10G is back in.
  01/20 06:04 CM  New 10G LR in both ends, before call time. Link down 2 min. Up at 10G, no errors.
                  16/16 registered.
  01/20 09:10 SD  Howard: no problems since Wed. Closed.

TS-26-0159   phones + internet out
  01/14 09:56 SD  Same as 0158.

TS-26-0160   Upload died
  01/14 09:57 SD  Same as 0158.

TS-26-0163   Main line rollover
  01/14 14:31 SD  Assigned TC.
  01/15 10:20 TC  Main 323-555-0140: 7201 rings 4x (20 sec), then 7204/7205/7206 ring together
                  4x, then 7201 voicemail.
  01/15 10:35 TC  Tested from cell, each leg works.
  01/15 10:50 TC  Showed Howard. Closed.

TS-26-0170   Desk phone went dark
  01/16 10:34 SD  Assigned TC.
  01/16 10:58 TC  Phone won't power on Gi1/0/14 or on my test port. Spare phone boots fine on
                  C212-1 so jack + port are good. Phone is dead.
  01/16 11:15 TC  Swapped. Same ext 7213, same jack.
                    OUT  VVX 250  S/N 64167FD35BC1
                    IN   VVX 250  S/N 64167FD97AEA   MAC 64:16:7F:D9:7A:EA
                  In/out OK, 933 OK. Bad one to the telecom store for RMA.
  01/16 13:15 SD  Banks OK. Closed.

TS-26-0174   No wifi at video village
  01/20 08:09 SD  Assigned CM.
  01/20 08:44 CM  AP-S4-02 is dark. Port Gi1/0/14 OK, cable OK w/ the tester at the AP end. AP
                  takes no power. Dead out of the box basically, 8 days.
  01/20 09:25 CM  Hung a loaner from the lot pool in its place, C9115AXI-B
                    S/N FGL2437LB8W   MAC 5C:E1:76:E6:7C:62   named AP-S4-02T
                  Joined WLC, -52 dBm at video village, DIT cart back on.
                  Failed AP S/N FGL2622L9R6 pulled, in the telecom store for RMA.
  01/20 10:40 SD  Santiago says wifi is fine now.
  01/21 09:05 OA  RMA 88120746 opened for the C9120. Loaner stays up until the new one is here, then
                  loaner comes back to the pool.
  01/23 14:05 CM  Vendor ship date 1/27, here 1/28. Booked swap Thu 1/29 05:30 before crew call.

TS-26-0178   Two more phones
  01/20 13:52 SD  WO-26-0034 raised, TC tomorrow a.m.
  01/21 11:50 TC  7217 in C207, 7218 in C213, both in/out OK. See WO field sheet.
  01/21 15:20 SD  Daniels OK on both. Closed.

TS-26-0181   Calls dropping
  01/21 16:18 SD  Assigned TC.
  01/21 17:05 TC  CDRs: 3 inbound today to 7202, all end 15:32. Also 2 inbound to 7203 on 1/20, same
                  15:32. Outbound calls over 15 min are OK.
  01/22 10:40 TC  Trace on a test call in from my cell. Session-Expires 1800. Our end sends the
                  refresh re-INVITE at 900 sec, carrier never answers it, our end gives up 32
                  sec later and sends BYE. Phone and lot network not involved.
  01/22 11:15 TC  Opened with Westhaven Communications (SIP trunk), their ref 4471902. Sent trace.
  01/22 11:25 TC  Told Howard: until fixed, call the person back if it's going to be a long one.
  01/23 16:20 TC  Westhaven confirms they see the re-INVITE at their edge, it's with their
                  engineering. Next update promised Mon 1/26.

TS-26-0185   Take out a phone
  01/22 09:26 SD  Assigned TC.
  01/22 10:35 TC  Picked up VVX 250 x7210 from C208, S/N 64167F555916. Good shape, cord and
                  stand with it. Back in telecom store. Ext 7210 deleted, Gi1/0/11 shut.
  01/22 11:00 SD  Santiago told, he's good. Closed.

TS-26-0188   Slow uploads
  01/22 15:52 SD  Assigned TC.
  01/22 16:30 TC  Gi1/0/15 is linked at 100. Should be 1000. Old jack C212-2 (not one of ours from
                  this job). 
  01/22 16:40 TC  Tester: open on pin 8 at the jack. 
  01/22 17:05 TC  Re-terminated C212-2, passes. Port is at 1000 full. Speed test 930 up.
  01/22 17:10 TC  Banks had left for the day. Left him a voicemail to try a real upload and let us
                  know. Will check with him Mon 1/26.

TS-26-0190   Wrong name on caller ID
  01/23 11:36 SD  Assigned TC.
  01/23 13:10 TC  Our side sends the number only. The name comes from the carrier's CNAM listing for
                  323-555-0140, still shows the last tenant.
  01/23 15:35 TC  Change sent to Westhaven, ref 4472388, new name SECOND LANTERN. They say 3 to 5
                  business days. Will call out to a few cell carriers and check on Fri 1/30.

================================================================================
END OF EXPORT   18 tickets
```

## install\_field\_sheets\_SecondLantern.xlsx

[Open the file](inputs/install_field_sheets_SecondLantern.xlsx) · Excel workbook, 11 KB

**Sheet: WO-26-0011**

| INSTALL FIELD SHEET   WO-26-0011 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Second Lantern Productions, Bldg C 2nd fl production offices |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Room | Position | Jack | Model | S/N | MAC | Ext / AP name | Display name | Switch port | PoE | Reg / joined | Call in | Call out | 933 | Tech |
| 1 | C201 | Reception | C201-1 | VVX 450 | 64167F3B23A4 | 64:16:7F:3B:23:A4 | 7201 | HN Reception | SW-C2-01 Gi1/0/1 | OK | 10:12 | OK | OK | OK | TC |
| 2 | C202 | Desk 1 (window) | C202-1 | VVX 250 | 64167F3E9BD7 | 64:16:7F:3E:9B:D7 | 7204 | HN Prod Office 1 | SW-C2-01 Gi1/0/2 | OK | 10:31 | OK | OK | OK | TC |
| 3 | C202 | Desk 2 | C202-2 | VVX 250 | 64167F271D71 | 64:16:7F:27:1D:71 | 7205 | HN Prod Office 2 | SW-C2-01 Gi1/0/3 | OK | 10:38 | OK | OK | OK | TC |
| 4 | C202 | Desk 3 (door) | C202-3 | VVX 250 | 64167F5948D4 | 64:16:7F:59:48:D4 | 7206 | HN Prod Office 3 | SW-C2-01 Gi1/0/4 | OK | 17:48 | OK | OK | OK | TC |
| 5 | C203 | R. Howard | C203-1 | VVX 450 | 64167F6D5912 | 64:16:7F:6D:59:12 | 7202 | R Howard | SW-C2-01 Gi1/0/5 | OK | 10:55 | OK | OK | OK | TC |
| 6 | C204 | F. Santiago | C204-1 | VVX 450 | 64167F360EA5 | 64:16:7F:36:0E:A5 | 7203 | F Santiago | SW-C2-01 Gi1/0/6 | OK | 11:04 | OK | OK | OK | TC |
| 7 | C205 | Conference table | C205-1 | Trio 8500 | 64167F30CE34 | 64:16:7F:30:CE:34 | 7216 | HN Conference | SW-C2-01 Gi1/0/7 | OK | 11:26 | OK | OK | OK | TC |
| 8 | C206 | J. Daniels | C206-1 | VVX 250 | 64167F620219 | 64:16:7F:62:02:19 | 7207 | J Daniels | SW-C2-01 Gi1/0/8 | OK | 11:41 | OK | OK | OK | TC |
| 9 | C206 | Acctg clerk | C206-2 | VVX 250 | 64167FF74569 | 64:16:7F:F7:45:69 | 7208 | HN Accounting 2 | SW-C2-01 Gi1/0/9 | OK | 11:47 | OK | OK | OK | TC |
| 10 | C208 | Locations desk 1 | C208-1 | VVX 250 | 64167F4A6706 | 64:16:7F:4A:67:06 | 7209 | HN Locations 1 | SW-C2-01 Gi1/0/10 | OK | 13:08 | OK | OK | OK | TC |
| 11 | C208 | Locations desk 2 | C208-2 | VVX 250 | 64167F555916 | 64:16:7F:55:59:16 | 7210 | HN Locations 2 | SW-C2-01 Gi1/0/11 | OK | 13:13 | OK | OK | OK | TC |
| 12 | C209 | Art Dept | C209-1 | VVX 250 | 64167F33F418 | 64:16:7F:33:F4:18 | 7211 | HN Art Dept | SW-C2-01 Gi1/0/12 | OK | 13:29 | OK | OK | OK | TC |
| 13 | C210 | Costume | C210-1 | VVX 250 |   |   | 7219 |   |   |   |   |   |   |   | TC |
| 14 | C211 | Casting | C211-1 | VVX 250 | 64167F3B3EE6 | 64:16:7F:3B:3E:E6 | 7212 | HN Casting | SW-C2-01 Gi1/0/13 | OK | 13:44 | OK | OK | OK | TC |
| 15 | C212 | A. Banks | C212-1 | VVX 250 | 64167FD35BC1 | 64:16:7F:D3:5B:C1 | 7213 | A Banks | SW-C2-01 Gi1/0/14 | OK | 13:58 | OK | OK | OK | TC |
| 16 | C214 | Writers room | C214-1 | VVX 250 | 64167F7FCB21 | 64:16:7F:7F:CB:21 | 7214 | HN Writers Room | SW-C2-01 Gi1/0/16 | OK | 14:17 | OK | OK | OK | TC |
| 17 | C215 | Copy room shelf (fax) | C215-1 | HT802 | 20EZ2N8K41C7D3F0 | C0:74:AD:39:25:AE | 7215 | HN Fax | SW-C2-01 Gi1/0/17 | n/a | 14:40 | OK | OK | OK | TC |
| 18 | C2 corridor | Ceiling outside C202 | CLG-C2-01 | C9120AXI-B | FGL2618LJ0R | 5C:E1:76:EB:EA:87 | AP-C2-01 |   | SW-C2-01 Gi1/0/41 | OK | 14:22 | - | - | - | CM |
| 19 | C2 corridor | Ceiling outside C206 | CLG-C2-02 | C9120AXI-B | FGL2618LJ3A | 5C:E1:76:9F:84:12 | AP-C2-02 |   | SW-C2-01 Gi1/0/42 | OK | 14:35 | - | - | - | CM |
| 20 | C2 corridor | Ceiling outside C211 | CLG-C2-03 | C9120AXI-B | FGL2618LJ3H | 5C:E1:76:74:2D:60 | AP-C2-03 |   | SW-C2-01 Gi1/0/43 | OK | 14:51 | - | - | - | CM |
| Access points + cabling CM 1/5, phones TC 1/6. All 2nd fl phones read back correct room on 933. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: WO-26-0019**

| INSTALL FIELD SHEET   WO-26-0019 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Second Lantern Productions, Stage 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Room | Position | Jack | Model | S/N | MAC | Ext / AP name | Display name | Switch port | PoE | Reg / joined | Call in | Call out | 933 | Tech |
| 1 | Stage 4 | Stage mgr's desk | S4-01 | VVX 250 | 64167F14DA0A | 64:16:7F:14:DA:0A | 7240 | Stage 4 SM Desk | SW-S4-01 Gi1/0/1 | OK | 11:20 | OK | OK | OK (2nd) | CM |
| 2 | Stage 4 | Video village | S4-03 | VVX 250 | 64167F453604 | 64:16:7F:45:36:04 | 7241 | Stage 4 Video Vlg | SW-S4-01 Gi1/0/3 | OK | 11:34 | OK | OK | OK | CM |
| 3 | Stage 4 | Stage office | S4-02 | VVX 250 | 64167FA7682D | 64:16:7F:A7:68:2D | 7242 | Stage 4 Office | SW-S4-01 Gi1/0/2 | OK | 11:41 | OK | OK | OK | CM |
| 4 | Stage 4 | East wall, 14 ft | CLG-S4-01 | C9120AXI-B | FGL2622L9QT | 5C:E1:76:24:58:56 | AP-S4-01 |   | SW-S4-01 Gi1/0/13 | OK | 13:15 | - | - | - | CM |
| 5 | Stage 4 | West wall above video village, 14 ft | CLG-S4-02 | C9120AXI-B | FGL2622L9R6 | 5C:E1:76:15:A1:E1 | AP-S4-02 |   | SW-S4-01 Gi1/0/14 | OK | 13:27 | - | - | - | CM |
| S4-01 and S4-02 are existing jacks. S4-03 and both ceiling runs are new. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: WO-26-0034**

| INSTALL FIELD SHEET   WO-26-0034 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Second Lantern Productions, C207 and C213 add |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | Room | Position | Jack | Model | S/N | MAC | Ext / AP name | Display name | Switch port | PoE | Reg / joined | Call in | Call out | 933 | Tech |
| 1 | C207 | Payroll desk | C207-1 | VVX 250 | 64167F36146B | 64:16:7F:36:14:6B | 7217 | HN Payroll | SW-C2-01 Gi1/0/19 | OK | 10:22 | OK | OK | OK | TC |
| 2 | C213 | VFX | C213-1 | VVX 250 | 64167F4A7D2B | 64:16:7F:4A:7D:2B | 7218 | HN VFX | SW-C2-01 Gi1/0/20 | OK | 11:36 | OK | OK | OK | TC |
| Daniels + Howard shown speed dials and transfer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## switch\_logs\_C2\_S4\_Jan2026.txt

[Open the file](inputs/switch_logs_C2_S4_Jan2026.txt) · text, 41 KB

```
SW-C2-01#show clock
15:58:07.287 UTC Mon Jan 26 2026
SW-C2-01#show snmp location
IDF C2, Building C 2nd floor (C9200L-48P-4X)
SW-C2-01#show logging | begin Log Buffer
Log Buffer (512000 bytes):

Jan  5 17:12:17.706 UTC: %SYS-5-CONFIG_I: Configured from console by cmarquez on vty0 (10.20.9.21)
Jan  5 22:20:00.326 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/41: Power granted
Jan  5 22:20:02.986 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to up
Jan  5 22:20:03.937 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/41, changed state to up
Jan  5 22:33:20.464 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/42: Power granted
Jan  5 22:33:22.955 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/42, changed state to up
Jan  5 22:33:23.869 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/42, changed state to up
Jan  5 22:49:05.056 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/43: Power granted
Jan  5 22:49:07.040 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/43, changed state to up
Jan  5 22:49:08.096 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/43, changed state to up
Jan  6 17:40:11.210 UTC: %SYS-5-CONFIG_I: Configured from console by tcarroll on vty0 (10.20.9.24)
Jan  6 18:10:38.771 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/1: Power granted
Jan  6 18:10:40.257 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/1, changed state to up
Jan  6 18:10:41.792 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/1, changed state to up
Jan  6 18:29:50.530 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/2: Power granted
Jan  6 18:29:52.373 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to up
Jan  6 18:29:53.828 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/2, changed state to up
Jan  6 18:36:31.747 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/3: Power granted
Jan  6 18:36:33.869 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/3, changed state to up
Jan  6 18:36:34.889 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/3, changed state to up
Jan  6 18:53:07.262 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/5: Power granted
Jan  6 18:53:09.367 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to up
Jan  6 18:53:10.708 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/5, changed state to up
Jan  6 19:02:34.823 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/6: Power granted
Jan  6 19:02:36.517 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to up
Jan  6 19:02:37.208 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/6, changed state to up
Jan  6 19:24:09.666 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/7: Power granted
Jan  6 19:24:11.202 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to up
Jan  6 19:24:12.695 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/7, changed state to up
Jan  6 19:39:53.987 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/8: Power granted
Jan  6 19:39:55.493 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to up
Jan  6 19:39:56.851 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/8, changed state to up
Jan  6 19:45:43.276 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/9: Power granted
Jan  6 19:45:45.913 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
Jan  6 19:45:46.612 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/9, changed state to up
Jan  6 21:06:19.330 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/10: Power granted
Jan  6 21:06:21.540 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to up
Jan  6 21:06:22.459 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/10, changed state to up
Jan  6 21:11:15.596 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/11: Power granted
Jan  6 21:11:17.484 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to up
Jan  6 21:11:18.362 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/11, changed state to up
Jan  6 21:27:21.608 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/12: Power granted
Jan  6 21:27:23.432 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
Jan  6 21:27:24.482 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/12, changed state to up
Jan  6 21:42:27.481 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/13: Power granted
Jan  6 21:42:29.631 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to up
Jan  6 21:42:30.265 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/13, changed state to up
Jan  6 21:56:10.484 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/14: Power granted
Jan  6 21:56:12.896 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to up
Jan  6 21:56:13.278 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/14, changed state to up
Jan  6 22:15:07.329 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/16: Power granted
Jan  6 22:15:09.860 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/16, changed state to up
Jan  6 22:15:10.747 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/16, changed state to up
Jan  6 22:38:09.648 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to up
Jan  6 22:38:10.684 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/17, changed state to up
Jan  7 01:46:36.311 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/4: Power granted
Jan  7 01:46:38.051 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
Jan  7 01:46:39.871 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/4, changed state to up
Jan  7 15:05:31.158 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
Jan  7 15:05:32.174 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to up
Jan  7 15:10:40.837 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
Jan  7 15:10:41.190 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to up
Jan  7 16:09:07.073 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to up
Jan  7 16:09:08.267 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to up
Jan  7 16:27:02.041 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
Jan  7 16:27:03.895 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to up
Jan  7 16:52:44.209 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/15, changed state to up
Jan  7 16:52:45.133 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/15, changed state to up
Jan  7 23:09:38.178 UTC: %SYS-5-CONFIG_I: Configured from console by tcarroll on vty0 (10.20.9.24)
Jan  7 23:10:12.216 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/7, changed state to down
Jan  7 23:10:12.519 UTC: %ILPOWER-5-IEEE_DISCONNECT: Interface Gi1/0/7: PD removed
Jan  7 23:10:13.104 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to down
Jan  7 23:10:29.201 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/7: Power granted
Jan  7 23:10:31.109 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to up
Jan  7 23:10:32.506 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/7, changed state to up
Jan  8 02:03:36.992 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to down
Jan  8 02:03:37.507 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to down
Jan  8 02:37:31.767 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to down
Jan  8 02:37:32.264 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
Jan  8 02:53:06.258 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to down
Jan  8 02:53:07.171 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to down
Jan  8 03:09:51.343 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to down
Jan  8 03:09:52.046 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
Jan  8 15:02:11.276 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
Jan  8 15:02:12.239 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to up
Jan  8 16:06:37.660 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to up
Jan  8 16:06:38.162 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to up
Jan  8 16:08:18.424 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
Jan  8 16:08:19.544 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to up
Jan  8 16:19:07.033 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
Jan  8 16:19:08.443 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to up
Jan  8 16:22:26.025 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to up
Jan  8 16:22:27.234 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to up
Jan  8 17:16:47.164 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to up
Jan  8 17:16:48.564 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to up
Jan  9 01:44:26.534 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to down
Jan  9 01:44:27.247 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
Jan  9 01:47:25.269 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to down
Jan  9 01:47:26.996 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to down
Jan  9 02:27:20.485 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to down
Jan  9 02:27:21.888 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to down
Jan  9 02:58:29.506 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to down
Jan  9 02:58:30.265 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to down
Jan  9 03:01:16.715 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to down
Jan  9 03:01:17.684 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
Jan  9 03:12:18.199 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to down
Jan  9 03:12:19.127 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to down
Jan  9 15:17:38.698 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
Jan  9 15:17:39.449 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to up
Jan  9 15:21:40.616 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
Jan  9 15:21:41.723 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to up
Jan  9 16:05:22.081 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
Jan  9 16:05:23.492 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up
Jan  9 16:24:45.963 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
Jan  9 16:24:46.334 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to up
Jan  9 21:38:09.542 UTC: %ILPOWER-5-IEEE_DISCONNECT: Interface Gi1/0/43: PD removed
Jan  9 21:38:09.678 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/43, changed state to down
Jan  9 21:38:10.868 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/43, changed state to down
Jan  9 21:44:15.839 UTC: %SYS-5-CONFIG_I: Configured from console by cmarquez on vty0 (10.20.9.21)
Jan  9 21:49:05.504 UTC: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/44: Power granted
Jan  9 21:49:07.647 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to up
Jan  9 21:49:08.295 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/44, changed state to up
Jan 10 01:35:29.055 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to down
Jan 10 01:35:30.695 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to down
Jan 10 01:44:11.187 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down
Jan 10 01:44:12.874 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
Jan 10 02:22:12.952 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to down
Jan 10 02:22:13.580 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
Jan 10 02:56:39.945 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to down
Jan 10 02:56:40.046 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
Jan 12 15:11:55.923 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
Jan 12 15:11:56.648 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up
Jan 12 17:01:48.132 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to up
Jan 12 17:01:49.436 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to up
Jan 12 17:15:42.693 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
Jan 12 17:15:43.882 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to up
Jan 13 01:06:13.688 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to down
Jan 13 01:06:14.416 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to down
Jan 13 01:15:55.153 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down
Jan 13 01:15:56.835 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
Jan 13 01:16:52.619 UTC: %SYS-5-CONFIG_I: Configured from console by tcarroll on vty0 (10.20.9.24)
Jan 13 01:20:07.278 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to down
Jan 13 01:20:08.352 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
Jan 13 01:20:21.562 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
Jan 13 01:20:22.510 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/18, changed state to up
Jan 13 16:05:03.390 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
Jan 13 16:05:04.588 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up
Jan 13 16:24:46.821 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
Jan 13 16:24:47.046 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to up
Jan 13 16:25:29.030 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to up
Jan 13 16:25:30.775 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to up
Jan 13 17:05:39.430 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to up
Jan 13 17:05:40.284 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to up
Jan 13 17:25:05.444 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
Jan 13 17:25:06.671 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to up
Jan 14 01:57:04.150 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to down
Jan 14 01:57:05.437 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to down
Jan 14 02:16:14.529 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to down
Jan 14 02:16:15.887 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to down
Jan 14 02:16:29.392 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to down
Jan 14 02:16:30.026 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
Jan 14 02:48:40.045 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to down
Jan 14 02:48:41.823 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
Jan 14 02:56:28.632 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down
Jan 14 02:56:29.394 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
Jan 14 15:21:15.665 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
Jan 14 15:21:16.068 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to up
Jan 14 16:01:47.163 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
Jan 14 16:01:48.252 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to up
Jan 14 16:05:05.916 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to up
Jan 14 16:05:06.797 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to up
Jan 14 16:07:04.069 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to up
Jan 14 16:07:05.171 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to up
Jan 14 16:22:15.559 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
Jan 14 16:22:16.649 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to up
Jan 14 16:24:24.605 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to up
Jan 14 16:24:25.773 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to up
Jan 14 17:41:07.539 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface TenGigabitEthernet1/1/1, changed state to down
Jan 14 17:41:08.305 UTC: %LINK-3-UPDOWN: Interface TenGigabitEthernet1/1/1, changed state to down
Jan 14 18:29:18.000 UTC: %PLATFORM_PM-6-MODULE_REMOVED: SFP module with interface name Te1/1/1 removed
Jan 14 18:29:52.228 UTC: %PLATFORM_PM-6-MODULE_INSERTED: SFP module inserted with interface name Te1/1/1
Jan 14 18:33:40.943 UTC: %LINK-3-UPDOWN: Interface TenGigabitEthernet1/1/1, changed state to up
Jan 14 18:33:41.956 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface TenGigabitEthernet1/1/1, changed state to up
Jan 15 01:15:34.394 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/26, changed state to down
Jan 15 01:15:35.921 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
Jan 15 01:55:50.440 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to down
Jan 15 01:55:51.291 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to down
Jan 15 02:57:39.010 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to down
Jan 15 02:57:40.291 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to down
Jan 15 03:27:15.159 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to down
Jan 15 03:27:16.748 UTC: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
Jan 15 03:29:11.863 UTC: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to down

… (the rest is in the original file)
```

## work\_orders\_0011\_0019\_0034.pdf

[Open the file](inputs/work_orders_0011_0019_0034.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
GLASSELL YARD STUDIOS   Telecom Services
Work Order WO-26-0011
Client
Second Lantern Productions, LLC ("Harbor Nine")
Location
Production offices, Building C 2nd floor
Requested by
R. Howard, 12/18/2025
Approved by
O. Anderson, 12/19/2025
Scheduled
Mon 01/05/2026 to Tue 01/06/2026
Assigned to
C. Marquez, T. Carroll
Scope of work
1.  Set up phones and Wi-Fi for the Harbor Nine production office, move-in 01/05/2026, through 04/30/2026.
2.  Pull, terminate and test seven new Cat 6 runs from IDF C2: C202-3, C209-1, C212-1, C214-1, and ceiling runs
CLG-C2-01, -02 and -03 for access points. All other jacks are existing.
3.  Install three access points in the C2 corridor: outside C202, C206 and C211.
4.  Program extensions 7201 to 7216 and 7219. Main number 323-555-0140 rings 7201. Fax 323-555-0147 on 7215.
Voicemail on all except 7215 and 7216.
5.  All phones domestic long distance. 933 check on every phone before handover.
Equipment to issue
Item
Qty
Where
VVX 450 desk phone
3
C201, C203, C204
VVX 250 desk phone
12
C202 (3), C206 (2), C208 (2), C209, C210, C211, C212, C214
Trio 8500 conference phone
1
C205
HT802 fax adapter
1
C215
C9120AXI-B access point
3
C2 corridor
Completion
Completed by
C. Marquez 01/05/2026 (cabling, access points). T. Carroll 01/06/2026 (phones).
Changes on site
VVX 250 for C210 not needed, returned to stock.
Serials and tests
See install field sheet, tab WO-26-0011, and LinkWare export.

--- page 2 of 3 ---
GLASSELL YARD STUDIOS   Telecom Services
Work Order WO-26-0019
Client
Second Lantern Productions, LLC ("Harbor Nine")
Location
Stage 4
Requested by
F. Santiago, 01/07/2026
Approved by
O. Anderson, 01/08/2026
Scheduled
Mon 01/12/2026
Assigned to
C. Marquez
Scope of work
1.  Phones and Wi-Fi for Stage 4, shooting from 01/13/2026.
2.  Pull, terminate and test three new Cat 6 runs from IDF S4: S4-03 (video village), CLG-S4-01 (east wall),
CLG-S4-02 (west wall). S4-01 and S4-02 are existing.
3.  Install two access points at 14 ft, east wall and west wall above video village.
4.  Program extensions 7240, 7241 and 7242, lot and local calling only. Ringers off on all three, flash only.
Equipment to issue
Item
Qty
Where
VVX 250 desk phone
3
Stage manager's desk, video village, stage office
C9120AXI-B access point
2
East wall, west wall
Completion
Completed by
C. Marquez 01/12/2026.
Changes on site
None
Serials and tests
See install field sheet, tab WO-26-0019, and LinkWare export.

--- page 3 of 3 ---
GLASSELL YARD STUDIOS   Telecom Services
Work Order WO-26-0034
Client
Second Lantern Productions, LLC ("Harbor Nine")
Location
Two added phones, C207 and C213
Requested by
J. Daniels, 01/20/2026 (ticket TS-26-0178)
Approved by
O. Anderson, 01/20/2026
Scheduled
Wed 01/21/2026
Assigned to
T. Carroll
Scope of work
1.  Payroll phone in C207 on existing jack C207-1, extension 7217.
2.  VFX phone in C213, extension 7218. Pull, terminate and test one new Cat 6 run from IDF C2: C213-1.
3.  Both domestic long distance with voicemail. 933 check on both.
Equipment to issue
Item
Qty
Where
VVX 250 desk phone
2
C207, C213
Completion
Completed by
T. Carroll 01/21/2026.
Changes on site
None
Serials and tests
See install field sheet, tab WO-26-0034, and LinkWare export.
```
