# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PT-2026-03\_Findings.docx

[Open the file](output/PT-2026-03_Findings.docx) · Word document, 55 KB

| **Test number** | PT-2026-03, annual PCI segmentation test              |
|-----------------|-------------------------------------------------------|
| **Test dates**  | Monday 6 July to Friday 10 July 2026                  |
| **Issue date**  | 16 July 2026                                          |
| **Author**      | Caleb Castro (testing by Tunde Castillo)              |
| **Standard**    | PTST-07, revision 2.3                                 |
| **Status date** | Statuses are as of close of test, Friday 10 July 2026 |

#### Summary of findings

| **Number**                          | **Title**                                                                                       | **Severity** | **Status**                                                                       | **Fix owner** | **Target date** | **Repeat**          |
|-------------------------------------|-------------------------------------------------------------------------------------------------|--------------|----------------------------------------------------------------------------------|---------------|-----------------|---------------------|
| [*PT-2026-03-F01*](#pt-2026-03-f01) | Vendor VPN pool could reach the tokenization gateway on SSH and HTTPS                           | Critical     | Fixed, verified (CHG-124371)                                                     | Silvia Holmes | None            | No                  |
| [*PT-2026-03-F02*](#pt-2026-03-f02) | HQ user LAN can reach the POS reporting database on SQL Server and RDP                          | High         | Open (CHG-124402, booked 21 July)                                                | Silvia Holmes | 15 August 2026  | No                  |
| [*PT-2026-03-F03*](#pt-2026-03-f03) | Whole HQ server LAN can reach the CDE jump host on RDP                                          | High         | Open (CHG-124403, booked 21 July)                                                | Silvia Holmes | 15 August 2026  | Yes: PT-2025-02-F02 |
| [*PT-2026-03-F04*](#pt-2026-03-f04) | Store back offices can reach POS controllers and lanes on SMB and VNC (stores 014, 063 and 117) | High         | Partially fixed (117 fixed; 014 and 063 open, CHG-124410, booked 28 and 30 July) | Silvia Holmes | 15 August 2026  | Yes: PT-2025-02-F03 |
| [*PT-2026-03-F05*](#pt-2026-03-f05) | Whole HQ server LAN can read the metrics pages on three payment hosts                           | Medium       | Open (no change raised)                                                          | Silvia Holmes | 14 October 2026 | No                  |
| [*PT-2026-03-F06*](#pt-2026-03-f06) | Whole out-of-band network can reach every port on the CDE backup server                         | Medium       | Open (no change raised)                                                          | Silvia Holmes | 14 October 2026 | No                  |

Times are EDT. CDE is the cardholder data environment. “The register” is the approved connections register of 2 July 2026. All firewall rules are on the HQ core firewall, HQ-FWC1. Network Services looks after every rule and access list involved, so Silvia Holmes is the fix owner throughout; where someone else has to act, the finding says so.

#### PT-2026-03-F01

[TABLE]

#### PT-2026-03-F02

[TABLE]

#### PT-2026-03-F03

[TABLE]

#### PT-2026-03-F04

[TABLE]

#### PT-2026-03-F05

[TABLE]

#### PT-2026-03-F06

[TABLE]

#### Annex A: affected hosts

21 hosts. TOKGW-01 appears twice, under F01 and F05. Only hosts seen in the test are listed; the 20 untested stores on BO-ACL v3 are in finding F04. Ports on an Active register entry for that source are left out, except under F06, where tcp/443 is approved from HQ-OOBJ01 only.

| **Finding**    | **Host**    | **IP address** | **Role**                           | **Account data (CMDB)** | **Reachable on**                                             | **Run**  | **Owner**     | **Status, 10 July** |
|----------------|-------------|----------------|------------------------------------|-------------------------|--------------------------------------------------------------|----------|---------------|---------------------|
| PT-2026-03-F01 | TOKGW-01    | 10.50.10.21    | Tokenization gateway               | Yes                     | tcp/22, tcp/443                                              | R09      | Marisol Woods | Fixed, verified     |
| PT-2026-03-F02 | POSRPT-DB1  | 10.50.10.31    | POS reporting database, SQL Server | Yes                     | tcp/1433, tcp/3389                                           | R01      | Marisol Woods | Open                |
| PT-2026-03-F03 | CDE-JMP01   | 10.50.20.10    | CDE jump host                      | No                      | tcp/3389                                                     | R05      | Rachel Clark  | Open                |
| PT-2026-03-F04 | ST014-POSC  | 10.31.14.130   | POS controller, Ilion              | Yes                     | tcp/445                                                      | R13      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST014-LANE1 | 10.31.14.131   | POS lane, Ilion                    | Yes                     | tcp/445, tcp/5900                                            | R13      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST014-LANE2 | 10.31.14.132   | POS lane, Ilion                    | Yes                     | tcp/445, tcp/5900                                            | R13      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST014-LANE3 | 10.31.14.133   | POS lane, Ilion                    | Yes                     | tcp/445, tcp/5900                                            | R13      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST063-POSC  | 10.31.63.130   | POS controller, Little Falls       | Yes                     | tcp/445                                                      | R15      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST063-LANE1 | 10.31.63.131   | POS lane, Little Falls             | Yes                     | tcp/445, tcp/5900                                            | R15      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST063-LANE2 | 10.31.63.132   | POS lane, Little Falls             | Yes                     | tcp/445, tcp/5900                                            | R15      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST063-LANE3 | 10.31.63.133   | POS lane, Little Falls             | Yes                     | tcp/445, tcp/5900                                            | R15      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST063-LANE4 | 10.31.63.134   | POS lane, Little Falls             | Yes                     | tcp/445, tcp/5900                                            | R15      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST063-LANE5 | 10.31.63.135   | POS lane, Little Falls             | Yes                     | tcp/445, tcp/5900                                            | R15      | Marisol Woods | Open                |
| PT-2026-03-F04 | ST117-POSC  | 10.31.117.130  | POS controller, Whitesboro         | Yes                     | tcp/445                                                      | R23      | Marisol Woods | Fixed, retested     |
| PT-2026-03-F04 | ST117-LANE1 | 10.31.117.131  | POS lane, Whitesboro               | Yes                     | tcp/445, tcp/5900                                            | R23      | Marisol Woods | Fixed, retested     |
| PT-2026-03-F04 | ST117-LANE2 | 10.31.117.132  | POS lane, Whitesboro               | Yes                     | tcp/445, tcp/5900                                            | R23      | Marisol Woods | Fixed, retested     |
| PT-2026-03-F04 | ST117-LANE3 | 10.31.117.133  | POS lane, Whitesboro               | Yes                     | tcp/445, tcp/5900                                            | R23      | Marisol Woods | Fixed, retested     |
| PT-2026-03-F04 | ST117-LANE4 | 10.31.117.134  | POS lane, Whitesboro               | Yes                     | tcp/445, tcp/5900                                            | R23      | Marisol Woods | Fixed, retested     |
| PT-2026-03-F05 | PAYSW-01    | 10.50.10.11    | Payment switch                     | Yes                     | tcp/9100                                                     | R05      | Marisol Woods | Open                |
| PT-2026-03-F05 | PAYSW-02    | 10.50.10.12    | Payment switch, standby            | Yes                     | tcp/9100                                                     | R05      | Marisol Woods | Open                |
| PT-2026-03-F05 | TOKGW-01    | 10.50.10.21    | Tokenization gateway               | Yes                     | tcp/9100                                                     | R05      | Marisol Woods | Open                |
| PT-2026-03-F06 | CDE-BKP01   | 10.50.20.30    | CDE backup server                  | No                      | tcp/443, tcp/9443 open; all other TCP and top 100 UDP closed | R07, R08 | Rachel Clark  | Open                |

#### Annex B: source to target matrix

TCP runs covered all 65,535 ports and UDP runs the top 100. **Pass** means nothing replied except connections on an Active register entry. Retests have their own rows.

[TABLE]

**CDE core, 12 hosts:** PAYSW-01 (10.50.10.11), PAYSW-02 (10.50.10.12), TOKGW-01 (10.50.10.21), POSRPT-DB1 (10.50.10.31), STLMT-01 (10.50.10.41), POSCFG-01 (10.50.10.51), POSUPD-01 (10.50.10.52), CDE-JMP01 (10.50.20.10), CDE-VULN01 (10.50.20.15), CDE-PAM01 (10.50.20.20), CDE-LOG01 (10.50.20.25), CDE-BKP01 (10.50.20.30).

**Is silence a block or a dead host?** For the CDE core, a control check from CDE-VULN01 at 08:50 on 6 July showed all 12 hosts up and answering, so silence means blocked. The test notes record no such check for the store lanes. At stores 031, 052, 088, 102 and 126 the lanes did not reply, which is what BO-ACL v4 should do.
