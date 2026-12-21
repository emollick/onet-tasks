# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cleveland\_Works\_Network\_Design.xlsx

[Open the file](output/Cleveland_Works_Network_Design.xlsx) · Excel workbook, 83 KB

**Sheet: Start here**

| Cleveland Works network replacement: design workbook |   |
|---|---|
| Design for the July 23, 2026 steering review. Dated July 21, 2026. Companion files: the two-sheet drawing set and the steering memo. |   |
| The design in ten lines |   |
| Cores | Core A stays in B1 (1-B04 data room, feeder F-1). Core B goes in B25 (25-01 old dispatch office, feeder F-3). Not B21: it was moved to feeder F-1 in November 2023, the same feeder as B1. |
| Core-to-core | Two 100G links with nothing in common between the two buildings. CC-1 runs by B10, CC-2 by the Powerhouse (B27). |
| August pulls | F-120: B10 to B25.  F-121: B18 to B16.  F-122: B1 to B27.  Each is one 48-strand single-mode cable, each fits one 2,500 ft reel. The pipe bridge is not used. |
| Tier A that meet rule 3 | B10, B12 and B16. Their two uplinks share nothing outside the building. |
| Exception 1: B14 Ring Mill | Once Project 27-003 cuts DB-03 on March 1, 2027, the only way out of B14 is manhole MH-9. No cable pull can fix that. New duct in DB-03 can, and it has to be on the civil drawings by September 30. |
| Exception 2: B27 Powerhouse | Two uplinks to two cores, but both use the last 120 ft of duct (EN-27) and manhole MH-12. Left out because on May 9 it ran a full shift with no network. The alternative is worked out on "Why this layout". |
| 35K press line | The B12 to B16 PROFINET moves off the network core onto its own fiber (PRESS-1, cable F-112). Core restarts and uplink moves can no longer stop it. A cut to that fiber still can, so a second route (PRESS-2) is patched and left unplugged as a by-hand spare. |
| Separation | Office IT, Plant floor and Building systems run as three separate routed networks (VRFs) over the same fiber, everywhere. They meet only at a hand-off reserved for Security. |
| Addresses | 10.41.128.0/18 is the one summary route to the corporate WAN. Not the rest of 10.41: Ashtabula, Erie and the ERP landing zone are in it. |
| Furnace recorders | Keep their 10.2.x.x addresses, masks and blank gateways until Dana has requalified each one (end of April 2027). The building switches answer on their behalf. They get moved, not changed. |
| What is on each sheet |   |
| Links | One row per link: where it starts and ends, every cable and strand, every duct and manhole. |
| Patching | One row per cable segment, in patching order, with strand colors and ports. Patch from this one. |
| Link checks | Loss, limit, margin and distance for every link. Live formulas. |
| August pulls | Three pulls, section by section, with the reel check and what stays vacant. |
| Separation | Rule 3 and rule 6 proof: every item each pair of links touches, and what they share. |
| What-if | Every manhole, duct, entrance, building, core and feeder: what goes dark if it fails. |
| Strand ledger | Each cable: good dark strands, who uses them, what is left. |
| Subnets | Groups, VLANs and subnets, with the 30 percent growth check. |
| Point-to-point | Every /31 and loopback, plus WAN, hand-off and old-network addresses. |
| Routing | How it hangs together and why. |
| Special cases | Press line, machine cells and furnace recorders. Includes the written reason for the one two-building subnet. |
| Why this layout | Core B choice, the pull options, the fiber that looks usable and is not. |
| Optics and ports | Count of each optic and port, to check against the order. |
| Dates and assumptions | Cutover limits, who owes what by when, what was assumed and what to confirm. |
| Link names |   |
| B10-A is the B10 uplink to Core A. B10-B is the B10 uplink to Core B. CC is core-to-core. PRESS is the 35K press line. |   |

**Sheet: Links**

| Links: every link end to end |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Read left to right, from the building to the core. Strand numbers are in brackets after each cable. Nothing in service is touched, and every existing strand used is dark with a 2026 pass on its test. New cables are F-120, F-121 and F-122. |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | Building | Tier | To | Speed | Optic (each end) | Cables and strands, end to end | Panels passed through | Duct sections in order ( \| = building panel) | Manholes | Meets its rule? | Building-end port | Core-end port |
| CC-1 | Core A, B1 | Core | Core B | 100G | O-100-LR4 | B1 &gt; F-102 (3,4) &gt; B10 &gt; F-120 (1,2) &gt; B25 | B10 | EN-1N, DB-01, EN-10W \| EN-10S, DB-06, DB-07, EN-25N | MH-1, MH-2, MH-7, MH-8, MH-9 | Rule 6: yes | Core A Q1 | Core B Q1 |
| CC-2 | Core A, B1 | Core | Core B | 100G | O-100-LR4 | B1 &gt; F-122 (1,2) &gt; B27 &gt; F-118 (3,4) &gt; B25 | B27 | EN-1S, DB-13, DB-08, DB-09, EN-27 \| EN-27, DB-10, EN-25 | MH-5, MH-10, MH-11, MH-12, MH-13 | Rule 6: yes | Core A Q2 | Core B Q2 |
| B10-A | B10 Open-Die Forge | A | Core A | 25G | O-25-LR | B10 &gt; F-102 (5,6) &gt; B1 | None | EN-10W, DB-01, EN-1N | MH-2, MH-1 | Rule 3: yes | B10 switch U1 | Core A S1 |
| B10-B | B10 Open-Die Forge | A | Core B | 25G | O-25-LR | B10 &gt; F-120 (3,4) &gt; B25 | None | EN-10S, DB-06, DB-07, EN-25N | MH-7, MH-8, MH-9 | Rule 3: yes | B10 switch U2 | Core B S1 |
| B12-A | B12 35K Press Shop | A | Core A | 25G | O-25-LR | B12 &gt; F-103 (3,4) &gt; B1 | None | EN-12N, DB-02, DB-01, EN-1N | MH-3, MH-2, MH-1 | Rule 3: yes | B12 switch U1 | Core A S2 |
| B12-B | B12 35K Press Shop | A | Core B | 25G | O-25-LR | B12 &gt; F-116 (5,6) &gt; B21 &gt; F-114 (5,6) &gt; B25 | B21 | EN-12S, EN-21 \| EN-21S, EN-25 | MH-8, MH-13 | Rule 3: yes | B12 switch U2 | Core B S2 |
| B14-A | B14 Ring Mill | A | Core A | 25G | O-25-LR | B14 &gt; F-115 (3,4) &gt; B22 &gt; F-113 (3,4) &gt; B21 &gt; F-108 (35,36) &gt; B1 | B22, B21 | EN-14S, EN-22 \| EN-22, DB-07, EN-21 \| EN-21, DB-06, DB-05, DB-04, EN-1S | MH-9, MH-8, MH-7, MH-6, MH-5 | Rule 3: EXCEPTION | B14 switch U1 | Core A S3 |
| B14-B | B14 Ring Mill | A | Core B | 25G | O-25-LR | B14 &gt; F-115 (5,6) &gt; B22 &gt; F-113 (7,8) &gt; B21 &gt; F-114 (7,8) &gt; B25 | B22, B21 | EN-14S, EN-22 \| EN-22, DB-07, EN-21 \| EN-21S, EN-25 | MH-9, MH-8, MH-13 | Rule 3: EXCEPTION | B14 switch U2 | Core B S3 |
| B16-A | B16 Heat Treat | A | Core A | 25G | O-25-LR | B16 &gt; F-121 (1,2) &gt; B18 &gt; F-106 (23,24) &gt; B1 | B18 | EN-16N, DB-05, EN-18 \| EN-18, DB-04, EN-1S | MH-7, MH-6, MH-5 | Rule 3: yes | B16 switch U1 | Core A S4 |
| B16-B | B16 Heat Treat | A | Core B | 25G | O-25-LR | B16 &gt; F-119 (5,6) &gt; B27 &gt; F-118 (5,6) &gt; B25 | B27 | EN-16S, EN-27 \| EN-27, DB-10, EN-25 | MH-12, MH-13 | Rule 3: yes | B16 switch U2 | Core B S4 |
| B27-A | B27 Powerhouse | A | Core A | 25G | O-25-LR | B27 &gt; F-122 (3,4) &gt; B1 | None | EN-27, DB-09, DB-08, DB-13, EN-1S | MH-12, MH-11, MH-10, MH-5 | Rule 3: EXCEPTION | B27 switch U1 | Core A S5 |
| B27-B | B27 Powerhouse | A | Core B | 25G | O-25-LR | B27 &gt; F-118 (9,10) &gt; B25 | None | EN-27, DB-10, EN-25 | MH-12, MH-13 | Rule 3: EXCEPTION | B27 switch U2 | Core B S5 |
| B7-A | B7 Die Shop | B | Core A | 10G | O-10-LR | B7 &gt; F-101 (5,6) &gt; B1 | None | EN-7, DB-01, EN-1N | MH-2, MH-1 | Rule 4: yes | B7 switch U1 | Core A S13 |
| B7-B | B7 Die Shop | B | Core B | 10G | O-10-BXU building end, O-10-BXD core end | B7 &gt; F-101 (15) &gt; B1 &gt; F-103 (17) &gt; B12 &gt; F-116 (11) &gt; B21 &gt; F-114 (15) &gt; B25 | B1, B12, B21 | EN-7, DB-01, EN-1N \| EN-1N, DB-01, DB-02, EN-12N \| EN-12S, EN-21 \| EN-21S, EN-25 | MH-2, MH-1, MH-3, MH-8, MH-13 | Rule 4: yes | B7 switch U2 | Core B S13 |
| B18-A | B18 Billet Storage &amp; Saw | B | Core A | 10G | O-10-LR | B18 &gt; F-106 (15,16) &gt; B1 | None | EN-18, DB-04, EN-1S | MH-6, MH-5 | Rule 4: yes | B18 switch U1 | Core A S14 |
| B18-B | B18 Billet Storage &amp; Saw | B | Core B | 10G | O-10-BXU building end, O-10-BXD core end | B18 &gt; F-106 (17) &gt; B1 &gt; F-108 (14) &gt; B21 &gt; F-114 (17) &gt; B25 | B1, B21 | EN-18, DB-04, EN-1S \| EN-1S, DB-04, DB-05, DB-06, EN-21 \| EN-21S, EN-25 | MH-6, MH-5, MH-7, MH-8, MH-13 | Rule 4: yes | B18 switch U2 | Core B S14 |
| B21-A | B21 Machining Center | B | Core A | 10G | O-10-BXU building end, O-10-BXD core end | B21 &gt; F-108 (22) &gt; B1 | None | EN-21, DB-06, DB-05, DB-04, EN-1S | MH-8, MH-7, MH-6, MH-5 | Rule 4: yes | B21 switch U1 | Core A S15 |
| B21-B | B21 Machining Center | B | Core B | 10G | O-10-LR | B21 &gt; F-114 (13,14) &gt; B25 | None | EN-21S, EN-25 | MH-13 | Rule 4: yes | B21 switch U2 | Core B S15 |
| B22-A | B22 NDT &amp; Inspection | B | Core A | 10G | O-10-BXU building end, O-10-BXD core end | B22 &gt; F-113 (9) &gt; B21 &gt; F-108 (40) &gt; B1 | B21 | EN-22, DB-07, EN-21 \| EN-21, DB-06, DB-05, DB-04, EN-1S | MH-9, MH-8, MH-7, MH-6, MH-5 | Rule 4: yes | B22 switch U1 | Core A S16 |
| B22-B | B22 NDT &amp; Inspection | B | Core B | 10G | O-10-SR | B22 &gt; F-117 (3,4) &gt; B25 | None | EN-22, EN-25N | MH-9 | Rule 4: yes | B22 switch U2 | Core B S16 |
| B25-A | B25 Shipping &amp; Receiving | B | Core A | 10G | O-10-BXU building end, O-10-BXD core end | B25 &gt; F-114 (18) &gt; B21 &gt; F-108 (5) &gt; B1 | B21 | EN-25, EN-21S \| EN-21, DB-06, DB-05, DB-04, EN-1S | MH-13, MH-8, MH-7, MH-6, MH-5 | Rule 4: yes | B25 switch U1 | Core A S17 |
| B25-B | B25 Shipping &amp; Receiving | B | Core B | 10G | O-10-SR | In-room OM3/OM4 patch cord, B25 | None | None, stays in the room | - | Rule 4: yes | B25 switch U2 | Core B S17 |
| B1-A | B1 Main Office | Core bldg | Core A | 10G | O-10-SR | In-room OM3/OM4 patch cord, B1 | None | None, stays in the room | - | No tier given; built like Tier B | B1 switch U1 | Core A S18 |
| B1-B | B1 Main Office | Core bldg | Core B | 10G | O-10-BXU building end, O-10-BXD core end | B1 &gt; F-103 (18) &gt; B12 &gt; F-116 (12) &gt; B21 &gt; F-114 (16) &gt; B25 | B12, B21 | EN-1N, DB-01, DB-02, EN-12N \| EN-12S, EN-21 \| EN-21S, EN-25 | MH-1, MH-2, MH-3, MH-8, MH-13 | No tier given; built like Tier B | B1 switch U2 | Core B S18 |
| B3-A | B3 Engineering &amp; Met Lab | C | Core A | 10G | O-10-SR | B3 &gt; F-105 (3,4) &gt; B1 | None | EN-3, EN-1S | MH-5 | Rule 5: yes | B3 switch U1 | Core A S19 |
| B30-A | B30 Maintenance Garage | C | Core A | 10G | O-10-LR | B30 &gt; F-111 (3,4) &gt; B27 &gt; F-122 (5,6) &gt; B1 | B27 | EN-30, DB-09, EN-27 \| EN-27, DB-09, DB-08, DB-13, EN-1S | MH-11, MH-12, MH-10, MH-5 | Rule 5: yes | B30 switch U1 | Core A S20 |
| B33-A | B33 Truck Gate &amp; Scale | C | Core A | 10G | O-10-LR | B33 &gt; F-109 (5,6) &gt; B1 | None | EN-33, DB-13, EN-1S | MH-10, MH-5 | Rule 5: yes | B33 switch U1 | Core A S21 |
| PRESS-1 | B12 35K Press Shop | Press | B16 | 100M | O-01-FX | B12 &gt; F-112 (7,8) &gt; B16 | None | EN-12S, DB-06, EN-16N | MH-8, MH-7 | Not an uplink; see Special cases | B12 press IE-210, SFP 1 | B16 press IE-210, SFP 1 |
| PRESS-2 | B12 35K Press Shop | Press standby | B16 | 1G | O-1-LX | B12 &gt; F-103 (13,14) &gt; B1 &gt; F-122 (7,8) &gt; B27 &gt; F-119 (7,8) &gt; B16 | B1, B27 | EN-12N, DB-02, DB-01, EN-1N \| EN-1S, DB-13, DB-08, DB-09, EN-27 \| EN-27, EN-16S | MH-3, MH-2, MH-1, MH-5, MH-10, MH-11, MH-12 | Not an uplink; see Special cases | B12 press IE-210, SFP 2 (port disabled) | LEAVE UNPLUGGED at B16; label for press IE-210 SFP 2 |
| Panels passed through are fiber patches only. No uplink goes through another building's switch (rule 2). |   |   |   |   |   |   |   |   |   |   |   |   |
| Port names: U1 and U2 are the 25G-capable uplink ports on the building switch. Put them on different stack members where there is more than one. S ports are the core's SFP28 ports, Q ports are its 100G ports. 25G uses S1 up and 10G uses S13 up, so speeds stay in separate port groups. Brittany may … |   |   |   |   |   |   |   |   |   |   |   |   |
| B14: if MH-9 or B21 is lost before March 1, 2027, B14-A can be moved by hand to F-104 strands 3,4 (B14 straight to B1, 1.37 dB). That spare dies with DB-03. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Patching**

| Patching: one row per cable, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Start at the building, work toward the core. At each row, patch the item in "Patch from" to the strands shown, at the panel named. "Then" says what those strands get patched to at the far end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Strand A carries transmit from the building end. Run A to A and B to B at every panel between, then cross once, at the core end: strand A to core receive, strand B to core transmit. Links with one strand use the BX optics: BXU at the building, BXD at the core. No crossing. New cables are entered at … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | Step | At panel in | Patch from | Cable | Strand A | Tube, color | Strand B | Tube, color | Runs to panel in | Then | Loss A, dB | Loss B, dB | Length, ft | New cable? | Test date (older of two) |
| CC-1 | 1 | B1 | Core A Q1 | F-102 | 3 | T1 Green | 4 | T1 Brown | B10 | To F-120 strands 1,2 | 1.04 | 1.02 | 715 |   | 2026-04-29 |
| CC-1 | 2 | B10 | F-102 strands 3,4 | F-120 | 1 | T1 Blue | 2 | T1 Orange | B25 | To Core B Q1 | 1.5 | 1.5 | 1837 | New | Test in August |
| CC-2 | 1 | B1 | Core A Q2 | F-122 | 1 | T1 Blue | 2 | T1 Orange | B27 | To F-118 strands 3,4 | 1.5 | 1.5 | 2145 | New | Test in August |
| CC-2 | 2 | B27 | F-122 strands 1,2 | F-118 | 3 | T1 Green | 4 | T1 Brown | B25 | To Core B Q2 | 1.3 | 1.35 | 1000 |   | 2026-04-12 |
| B10-A | 1 | B10 | B10 switch U1 | F-102 | 5 | T1 Slate | 6 | T1 White | B1 | To Core A S1 | 1.04 | 0.95 | 715 |   | 2026-04-08 |
| B10-B | 1 | B10 | B10 switch U2 | F-120 | 3 | T1 Green | 4 | T1 Brown | B25 | To Core B S1 | 1.5 | 1.5 | 1837 | New | Test in August |
| B12-A | 1 | B12 | B12 switch U1 | F-103 | 3 | T1 Green | 4 | T1 Brown | B1 | To Core A S2 | 1.25 | 1.35 | 1265 |   | 2026-04-09 |
| B12-B | 1 | B12 | B12 switch U2 | F-116 | 5 | T1 Slate | 6 | T1 White | B21 | To F-114 strands 5,6 | 0.9 | 0.85 | 295 |   | 2026-04-18 |
| B12-B | 2 | B21 | F-116 strands 5,6 | F-114 | 5 | T1 Slate | 6 | T1 White | B25 | To Core B S2 | 1.24 | 1.24 | 265 |   | 2026-05-17 |
| B14-A | 1 | B14 | B14 switch U1 | F-115 | 3 | T1 Green | 4 | T1 Brown | B22 | To F-113 strands 3,4 | 0.95 | 0.85 | 295 |   | 2026-04-10 |
| B14-A | 2 | B22 | F-115 strands 3,4 | F-113 | 3 | T1 Green | 4 | T1 Brown | B21 | To F-108 strands 35,36 | 1.1 | 1.1 | 845 |   | 2026-04-25 |
| B14-A | 3 | B21 | F-113 strands 3,4 | F-108 | 35 | T3 Rose | 36 | T3 Aqua | B1 | To Core A S3 | 1.95 | 1.87 | 2015 |   | 2026-04-16 |
| B14-B | 1 | B14 | B14 switch U2 | F-115 | 5 | T1 Slate | 6 | T1 White | B22 | To F-113 strands 7,8 | 0.85 | 0.92 | 295 |   | 2026-04-11 |
| B14-B | 2 | B22 | F-115 strands 5,6 | F-113 | 7 | T1 Red | 8 | T1 Black | B21 | To F-114 strands 7,8 | 1.14 | 1.14 | 845 |   | 2026-04-25 |
| B14-B | 3 | B21 | F-113 strands 7,8 | F-114 | 7 | T1 Red | 8 | T1 Black | B25 | To Core B S3 | 1.22 | 1.25 | 265 |   | 2026-04-16 |
| B16-A | 1 | B16 | B16 switch U1 | F-121 | 1 | T1 Blue | 2 | T1 Orange | B18 | To F-106 strands 23,24 | 1.5 | 1.5 | 759 | New | Test in August |
| B16-A | 2 | B18 | F-121 strands 1,2 | F-106 | 23 | T2 Rose | 24 | T2 Aqua | B1 | To Core A S4 | 1.04 | 1.04 | 970 |   | 2026-04-23 |
| B16-B | 1 | B16 | B16 switch U2 | F-119 | 5 | T1 Slate | 6 | T1 White | B27 | To F-118 strands 5,6 | 0.95 | 0.95 | 255 |   | 2026-04-27 |
| B16-B | 2 | B27 | F-119 strands 5,6 | F-118 | 5 | T1 Slate | 6 | T1 White | B25 | To Core B S4 | 1.34 | 1.3 | 1000 |   | 2026-04-18 |
| B27-A | 1 | B27 | B27 switch U1 | F-122 | 3 | T1 Green | 4 | T1 Brown | B1 | To Core A S5 | 1.5 | 1.5 | 2145 | New | Test in August |
| B27-B | 1 | B27 | B27 switch U2 | F-118 | 9 | T1 Yellow | 10 | T1 Violet | B25 | To Core B S5 | 1.34 | 1.25 | 1000 |   | 2026-05-12 |
| B7-A | 1 | B7 | B7 switch U1 | F-101 | 5 | T1 Slate | 6 | T1 White | B1 | To Core A S13 | 0.87 | 0.92 | 725 |   | 2026-04-08 |
| B7-B | 1 | B7 | B7 switch U2 | F-101 | 15 | T2 Green | - | - | B1 | To F-103 strands 17 | 0.92 | 0.92 | 725 |   | 2026-04-23 |
| B7-B | 2 | B1 | F-101 strands 15 | F-103 | 17 | T2 Slate | - | - | B12 | To F-116 strands 11 | 1.25 | 1.25 | 1265 |   | 2026-04-15 |
| B7-B | 3 | B12 | F-103 strands 17 | F-116 | 11 | T1 Rose | - | - | B21 | To F-114 strands 15 | 0.9 | 0.9 | 295 |   | 2026-05-07 |
| B7-B | 4 | B21 | F-116 strands 11 | F-114 | 15 | T2 Green | - | - | B25 | To Core B S13 | 1.2 | 1.2 | 265 |   | 2026-05-07 |
| B18-A | 1 | B18 | B18 switch U1 | F-106 | 15 | T2 Green | 16 | T2 Brown | B1 | To Core A S14 | 1.05 | 1.02 | 970 |   | 2026-05-12 |
| B18-B | 1 | B18 | B18 switch U2 | F-106 | 17 | T2 Slate | - | - | B1 | To F-108 strands 14 | 1.05 | 1.05 | 970 |   | 2026-05-13 |
| B18-B | 2 | B1 | F-106 strands 17 | F-108 | 14 | T2 Orange | - | - | B21 | To F-114 strands 17 | 1.95 | 1.95 | 2015 |   | 2026-05-29 |
| B18-B | 3 | B21 | F-108 strands 14 | F-114 | 17 | T2 Slate | - | - | B25 | To Core B S14 | 1.2 | 1.2 | 265 |   | 2026-05-08 |
| B21-A | 1 | B21 | B21 switch U1 | F-108 | 22 | T2 Violet | - | - | B1 | To Core A S15 | 1.95 | 1.95 | 2015 |   | 2026-04-07 |
| B21-B | 1 | B21 | B21 switch U2 | F-114 | 13 | T2 Blue | 14 | T2 Orange | B25 | To Core B S15 | 1.17 | 1.15 | 265 |   | 2026-04-09 |
| B22-A | 1 | B22 | B22 switch U1 | F-113 | 9 | T1 Yellow | - | - | B21 | To F-108 strands 40 | 1.1 | 1.1 | 845 |   | 2026-05-27 |
| B22-A | 2 | B21 | F-113 strands 9 | F-108 | 40 | T4 Brown | - | - | B1 | To Core A S16 | 1.95 | 1.95 | 2015 |   | 2026-04-08 |
| B22-B | 1 | B22 | B22 switch U2 | F-117 | 3 | T1 Green | 4 | T1 Brown | B25 | To Core B S16 | 1.12 | 1.1 | 605 |   | 2026-04-10 |
| B25-A | 1 | B25 | B25 switch U1 | F-114 | 18 | T2 White | - | - | B21 | To F-108 strands 5 | 1.17 | 1.17 | 265 |   | 2026-04-12 |
| B25-A | 2 | B21 | F-114 strands 18 | F-108 | 5 | T1 Slate | - | - | B1 | To Core A S17 | 1.92 | 1.92 | 2015 |   | 2026-04-17 |
| B25-B | 1 | B25 | B25 switch U2 | Patch cord | - | - | - | - | B25 | To Core B S17, same room | 0 | 0 | 0 |   |   |
| B1-A | 1 | B1 | B1 switch U1 | Patch cord | - | - | - | - | B1 | To Core A S18, same room | 0 | 0 | 0 |   |   |
| B1-B | 1 | B1 | B1 switch U2 | F-103 | 18 | T2 White | - | - | B12 | To F-116 strands 12 | 1.32 | 1.32 | 1265 |   | 2026-04-24 |
| B1-B | 2 | B12 | F-103 strands 18 | F-116 | 12 | T1 Aqua | - | - | B21 | To F-114 strands 16 | 0.92 | 0.92 | 295 |   | 2026-04-18 |
| B1-B | 3 | B21 | F-116 strands 12 | F-114 | 16 | T2 Brown | - | - | B25 | To Core B S18 | 1.17 | 1.17 | 265 |   | 2026-05-08 |
| B3-A | 1 | B3 | B3 switch U1 | F-105 | 3 | T1 Green | 4 | T1 Brown | B1 | To Core A S19 | 0.8 | 0.84 | 405 |   | 2026-04-19 |
| B30-A | 1 | B30 | B30 switch U1 | F-111 | 3 | T1 Green | 4 | T1 Brown | B27 | To F-122 strands 5,6 | 1.45 | 1.42 | 925 |   | 2026-05-18 |
| B30-A | 2 | B27 | F-111 strands 3,4 | F-122 | 5 | T1 Slate | 6 | T1 White | B1 | To Core A S20 | 1.5 | 1.5 | 2145 | New | Test in August |
| B33-A | 1 | B33 | B33 switch U1 | F-109 | 5 | T1 Slate | 6 | T1 White | B1 | To Core A S21 | 1.67 | 1.74 | 990 |   | 2026-05-08 |
| PRESS-1 | 1 | B12 | B12 press IE-210, SFP 1 | F-112 | 7 | T1 Red | 8 | T1 Black | B16 | To B16 press IE-210, SFP 1 | 1.87 | 1.94 | 870 |   | 2026-04-29 |
| PRESS-2 | 1 | B12 | B12 press IE-210, SFP 2 (port disabled) | F-103 | 13 | T2 Blue | 14 | T2 Orange | B1 | To F-122 strands 7,8 | 1.27 | 1.27 | 1265 |   | 2026-05-07 |
| PRESS-2 | 2 | B1 | F-103 strands 13,14 | F-122 | 7 | T1 Red | 8 | T1 Black | B27 | To F-119 strands 7,8 | 1.5 | 1.5 | 2145 | New | Test in August |
| PRESS-2 | 3 | B27 | F-122 strands 7,8 | F-119 | 7 | T1 Red | 8 | T1 Black | B16 | LEAVE UNPLUGGED. Label: press IE-210 SFP 2 | 0.87 | 0.94 | 255 |   | 2026-05-06 |

**Sheet: Link checks**

| Link checks: loss and distance |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loss is the sum of the panel-to-panel test results on the Patching sheet. Each result already includes the connection at each end, so nothing extra is added at the panels in between. The worse of the two strands is judged. Limits are the IEEE channel loss and reach for each optic type (lower table). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A link passes if worst loss is at or under the limit and the distance is at or under the reach. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | Path | Speed | IEEE type | Cable segments | Strand A loss, dB | Strand B loss, dB | Worst, dB | Limit, dB | Margin, dB | Distance, ft | Distance, m | Reach, m | Result |
| CC-1 | B1 to B25 | 100G | 100GBASE-LR4 | 2 | 2.54 | 2.52 | 2.54 | 6.3 | 3.76 | 2552 | 777.85 | 10000 | PASS |
| CC-2 | B1 to B25 | 100G | 100GBASE-LR4 | 2 | 2.8 | 2.85 | 2.85 | 6.3 | 3.45 | 3145 | 958.596 | 10000 | PASS |
| B10-A | B10 to B1 | 25G | 25GBASE-LR | 1 | 1.04 | 0.95 | 1.04 | 6.3 | 5.26 | 715 | 217.932 | 10000 | PASS |
| B10-B | B10 to B25 | 25G | 25GBASE-LR | 1 | 1.5 | 1.5 | 1.5 | 6.3 | 4.8 | 1837 | 559.918 | 10000 | PASS |
| B12-A | B12 to B1 | 25G | 25GBASE-LR | 1 | 1.25 | 1.35 | 1.35 | 6.3 | 4.95 | 1265 | 385.572 | 10000 | PASS |
| B12-B | B12 to B25 | 25G | 25GBASE-LR | 2 | 2.14 | 2.09 | 2.14 | 6.3 | 4.16 | 560 | 170.688 | 10000 | PASS |
| B14-A | B14 to B1 | 25G | 25GBASE-LR | 3 | 4 | 3.82 | 4 | 6.3 | 2.3 | 3155 | 961.644 | 10000 | PASS |
| B14-B | B14 to B25 | 25G | 25GBASE-LR | 3 | 3.21 | 3.31 | 3.31 | 6.3 | 2.99 | 1405 | 428.244 | 10000 | PASS |
| B16-A | B16 to B1 | 25G | 25GBASE-LR | 2 | 2.54 | 2.54 | 2.54 | 6.3 | 3.76 | 1729 | 526.999 | 10000 | PASS |
| B16-B | B16 to B25 | 25G | 25GBASE-LR | 2 | 2.29 | 2.25 | 2.29 | 6.3 | 4.01 | 1255 | 382.524 | 10000 | PASS |
| B27-A | B27 to B1 | 25G | 25GBASE-LR | 1 | 1.5 | 1.5 | 1.5 | 6.3 | 4.8 | 2145 | 653.796 | 10000 | PASS |
| B27-B | B27 to B25 | 25G | 25GBASE-LR | 1 | 1.34 | 1.25 | 1.34 | 6.3 | 4.96 | 1000 | 304.8 | 10000 | PASS |
| B7-A | B7 to B1 | 10G | 10GBASE-LR | 1 | 0.87 | 0.92 | 0.92 | 6.2 | 5.28 | 725 | 220.98 | 10000 | PASS |
| B7-B | B7 to B25 | 10G | 10G bidirectional | 4 | 4.27 | 4.27 | 4.27 | 6.2 | 1.93 | 2550 | 777.24 | 10000 | PASS |
| B18-A | B18 to B1 | 10G | 10GBASE-LR | 1 | 1.05 | 1.02 | 1.05 | 6.2 | 5.15 | 970 | 295.656 | 10000 | PASS |
| B18-B | B18 to B25 | 10G | 10G bidirectional | 3 | 4.2 | 4.2 | 4.2 | 6.2 | 2 | 3250 | 990.6 | 10000 | PASS |
| B21-A | B21 to B1 | 10G | 10G bidirectional | 1 | 1.95 | 1.95 | 1.95 | 6.2 | 4.25 | 2015 | 614.172 | 10000 | PASS |
| B21-B | B21 to B25 | 10G | 10GBASE-LR | 1 | 1.17 | 1.15 | 1.17 | 6.2 | 5.03 | 265 | 80.772 | 10000 | PASS |
| B22-A | B22 to B1 | 10G | 10G bidirectional | 2 | 3.05 | 3.05 | 3.05 | 6.2 | 3.15 | 2860 | 871.728 | 10000 | PASS |
| B22-B | B22 to B25 | 10G | 10GBASE-SR on OM3 | 1 | 1.12 | 1.1 | 1.12 | 2.6 | 1.48 | 605 | 184.404 | 300 | PASS |
| B25-A | B25 to B1 | 10G | 10G bidirectional | 2 | 3.09 | 3.09 | 3.09 | 6.2 | 3.11 | 2280 | 694.944 | 10000 | PASS |
| B25-B | B25 to B25 | 10G | 10GBASE-SR on OM3 | 0 | 0 | 0 | 0 | 2.6 | 2.6 | 0 | 0 | 300 | PASS |
| B1-A | B1 to B1 | 10G | 10GBASE-SR on OM3 | 0 | 0 | 0 | 0 | 2.6 | 2.6 | 0 | 0 | 300 | PASS |
| B1-B | B1 to B25 | 10G | 10G bidirectional | 3 | 3.41 | 3.41 | 3.41 | 6.2 | 2.79 | 1825 | 556.26 | 10000 | PASS |
| B3-A | B3 to B1 | 10G | 10GBASE-SR on OM3 | 1 | 0.8 | 0.84 | 0.84 | 2.6 | 1.76 | 405 | 123.444 | 300 | PASS |
| B30-A | B30 to B1 | 10G | 10GBASE-LR | 2 | 2.95 | 2.92 | 2.95 | 6.2 | 3.25 | 3070 | 935.736 | 10000 | PASS |
| B33-A | B33 to B1 | 10G | 10GBASE-LR | 1 | 1.67 | 1.74 | 1.74 | 6.2 | 4.46 | 990 | 301.752 | 10000 | PASS |
| PRESS-1 | B12 to B16 | 100M | 100BASE-FX on 62.5/125 | 1 | 1.87 | 1.94 | 1.94 | 11 | 9.06 | 870 | 265.176 | 2000 | PASS |
| PRESS-2 | B12 to B16 | 1G | 1000BASE-LX on single-mode | 3 | 3.64 | 3.71 | 3.71 | 4.57 | 0.86 | 3665 | 1117.09 | 5000 | PASS |
| Limits used |   |   |   |   |   |   |   |   |   |   |   |   |   |
| NS-14 says vendor parts follow the IEEE type. These figures are from the IEEE standard, not from the project folder. Brittany should check them against the vendor sheets when the optics arrive. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | IEEE type | Loss limit, dB | Reach, m | Source |   |   |   |   |   |   |   |   |   |
| O-100-LR4 | 100GBASE-LR4 | 6.3 | 10000 | IEEE 802.3 clause 88 |   |   |   |   |   |   |   |   |   |
| O-25-LR | 25GBASE-LR | 6.3 | 10000 | IEEE 802.3 clause 114 |   |   |   |   |   |   |   |   |   |
| O-10-LR | 10GBASE-LR | 6.2 | 10000 | IEEE 802.3 clause 52 |   |   |   |   |   |   |   |   |   |
| O-10-BXD / O-10-BXU | 10G bidirectional | 6.2 | 10000 | NS-14: follows 10GBASE-LR loss |   |   |   |   |   |   |   |   |   |
| O-10-SR | 10GBASE-SR on OM3 | 2.6 | 300 | IEEE 802.3 clause 52 |   |   |   |   |   |   |   |   |   |
| O-1-LX | 1000BASE-LX on single-mode | 4.57 | 5000 | IEEE 802.3 clause 38 |   |   |   |   |   |   |   |   |   |
| O-01-FX | 100BASE-FX on 62.5/125 | 11 | 2000 | IEEE 802.3 clause 26 / FDDI PMD |   |   |   |   |   |   |   |   |   |
| Checks that ruled fiber out |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | Path | Speed | IEEE type |   |   |   | Figure | Limit | Margin |   |   |   | Why it fails |
| Powerhouse to Core A on existing fiber | B27, F-111, F-110, F-109, B1 | 25G | 25GBASE-LR |   |   |   | 6.59 | 6.3 | -0.29 | dB |   |   | Over the loss limit. The best single strands still add to 6.52 dB. F-110 is the crushed cable. |
| Core-to-core by the south on existing fiber | B1, F-109, F-110, F-111, F-118, B25 | 100G | 100GBASE-LR4 |   |   |   | 7.89 | 6.3 | -1.59 | dB |   |   | Over the loss limit. This is why F-122 is pulled. |
| B16 to B1 on F-107 | 62.5 micron multimode | 25G | 25GBASE-SR |   |   |   | 439 | 0 | -439 | m |   |   | 25GBASE-SR has no rating on 62.5 micron fiber. |
| B12 to B16 on F-112 | 62.5 micron multimode | 10G | 10GBASE-SR |   |   |   | 265 | 33 | -232 | m |   |   | Too far for 10G. Fine for the press line at 100M. |
| B22 to B25 on F-117 | OM3 multimode | 100G / 25G | SR4 / SR |   |   |   | 184 | 70 | -114 | m |   |   | Too far for 25G or 100G. Fine for B22-B at 10G (reach 300 m). |

**Sheet: August pulls**

| August pulls: three cables, August 10 to 21, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Each is one 48-strand OS2 single-mode cable, panel to panel, no splices, no pass-through of a building. Each uses one empty innerduct per section. No section is used twice. None uses DB-03, DB-11, DB-12, DB-14 or the crushed duct in DB-08. |   |   |   |   |   |   |   |   |   |   |
| Length rule from Dmitri: section lengths plus 10 percent, and it has to fit one 2,500 ft reel. |   |   |   |   |   |   |   |   |   |   |
| F-120: B10 Open-Die Forge to B25 Shipping &amp; Receiving |   |   |   |   |   |   |   |   |   |   |
| Carries core link CC-1 and the second uplink for B10. Gives B10 its first route that avoids MH-2, and B25 its first single-mode cable from the north side. |   |   |   |   |   |   |   |   |   |   |
| Order | Section | Kind | From | To | Length, ft | Innerducts | Occupied today | Vacant today | Vacant after pull | Note |
| 1 | EN-10S | Building entrance | B10 | MH-7 | 170 | 3 | 2 | 1 | 0 |   |
| 2 | DB-06 | Duct bank | MH-7 | MH-8 | 520 | 4 | 3 | 1 | 0 |   |
| 3 | DB-07 | Duct bank | MH-8 | MH-9 | 540 | 4 | 3 | 1 | 0 |   |
| 4 | EN-25N | Building entrance | MH-9 | B25 | 440 | 3 | 2 | 1 | 0 | Last vacant innerduct. B25 is then full on the north side. |
| Total |   |   |   |   | 1670 |   |   |   |   | Sum of sections |
| Plus 10% |   |   |   |   | 1837 |   |   |   |   | Order length |
| Reel |   |   |   |   | 2500 |   |   |   |   | PASS: 663 ft left on the reel |
| Strands |   |   |   |   |   |   |   |   |   | In use from day one: CC-1 (1,2), B10-B (3,4). The rest are spare. |
| F-121: B18 Billet Storage &amp; Saw to B16 Heat Treat |   |   |   |   |   |   |   |   |   |   |
| Carries the Core A uplink for B16, which today has only old multimode to the north. |   |   |   |   |   |   |   |   |   |   |
| Order | Section | Kind | From | To | Length, ft | Innerducts | Occupied today | Vacant today | Vacant after pull | Note |
| 1 | EN-18 | Building entrance | B18 | MH-6 | 130 | 3 | 2 | 1 | 0 |   |
| 2 | DB-05 | Duct bank | MH-6 | MH-7 | 440 | 4 | 3 | 1 | 0 |   |
| 3 | EN-16N | Building entrance | MH-7 | B16 | 120 | 3 | 2 | 1 | 0 |   |
| Total |   |   |   |   | 690 |   |   |   |   | Sum of sections |
| Plus 10% |   |   |   |   | 759 |   |   |   |   | Order length |
| Reel |   |   |   |   | 2500 |   |   |   |   | PASS: 1,741 ft left on the reel |
| Strands |   |   |   |   |   |   |   |   |   | In use from day one: B16-A (1,2). The rest are spare. |
| F-122: B1 Main Office to B27 Powerhouse |   |   |   |   |   |   |   |   |   |   |
| Carries core link CC-2, the Core A uplink for the Powerhouse, and B30. Replaces the route through the crushed F-110 cable without touching it. |   |   |   |   |   |   |   |   |   |   |
| Order | Section | Kind | From | To | Length, ft | Innerducts | Occupied today | Vacant today | Vacant after pull | Note |
| 1 | EN-1S | Building entrance | B1 | MH-5 | 280 | 6 | 5 | 1 | 0 | Last vacant innerduct on the B1 south entrance. |
| 2 | DB-13 | Duct bank | MH-5 | MH-10 | 470 | 4 | 3 | 1 | 0 |   |
| 3 | DB-08 | Duct bank | MH-10 | MH-11 | 490 | 4 | 3 | 1 | 0 | Use the good duct. F-110 sits in the flattened one, about 140 ft east of MH-10. Leave it alone. |
| 4 | DB-09 | Duct bank | MH-11 | MH-12 | 590 | 4 | 3 | 1 | 0 |   |
| 5 | EN-27 | Building entrance | MH-12 | B27 | 120 | 4 | 3 | 1 | 0 |   |
| Total |   |   |   |   | 1950 |   |   |   |   | Sum of sections |
| Plus 10% |   |   |   |   | 2145 |   |   |   |   | Order length |
| Reel |   |   |   |   | 2500 |   |   |   |   | PASS: 355 ft left on the reel |
| Strands |   |   |   |   |   |   |   |   |   | In use from day one: CC-2 (1,2), B27-A (3,4), B30-A (5,6), PRESS-2 (7,8). The rest are spare. |
| For the crew |   |   |   |   |   |   |   |   |   |   |
| • | Three reels. No two of the pulls fit on one reel. |   |   |   |   |   |   |   |   |   |
| • | Accept each strand at or under 1.5 dB, panel to panel, 1310 nm, worse of two directions. That is the figure the Link checks use. Send results to Austin before the crew leaves for the substation job on August 24. |   |   |   |   |   |   |   |   |   |
| • | Terminate LC/UPC. Single-mode only. B10, B18 and B27 have only a wall or column cabinet, so plan a separate sealed wall box for the 48-strand panel in each. B1, B16 and B25 have rack space. |   |   |   |   |   |   |   |   |   |
| • | B25 room 25-01 has to be empty of the pallets before August 10. |   |   |   |   |   |   |   |   |   |
| • | Keep the vacant innerducts in DB-01, DB-02, EN-1N and EN-14N empty. The future B14 fix needs all four. The tray on PB-1 is the future Powerhouse fix. |   |   |   |   |   |   |   |   |   |

**Sheet: Separation**

| Separation: do the two links share anything outside the building? |   |   |   |   |   |
|---|---|---|---|---|---|
| Every manhole, duct section, entrance, pipe bridge, and building each link touches after it leaves home, worked out from the cable routes. The core it lands in counts too. If the shared column is empty, no single dig, manhole or fire outside the building can take both. DB-03 is not used by anything … |   |   |   |   |   |
| Building | Tier | Link to Core A touches | Link to Core B touches | Shared | Result |
| Core to core | Core | EN-1N, MH-1, DB-01, MH-2, EN-10W, B10, EN-10S, MH-7, DB-06, MH-8, DB-07, MH-9, EN-25N | EN-1S, MH-5, DB-13, MH-10, DB-08, MH-11, DB-09, MH-12, EN-27, B27, DB-10, MH-13, EN-25 | Nothing | Meets rule 6 |
| B10 Open-Die Forge | A | EN-10W, MH-2, DB-01, MH-1, EN-1N, B1 | EN-10S, MH-7, DB-06, MH-8, DB-07, MH-9, EN-25N, B25 | Nothing | Meets rule 3 |
| B12 35K Press Shop | A | EN-12N, MH-3, DB-02, MH-2, DB-01, MH-1, EN-1N, B1 | EN-12S, MH-8, EN-21, B21, EN-21S, MH-13, EN-25, B25 | Nothing | Meets rule 3 |
| B16 Heat Treat | A | EN-16N, MH-7, DB-05, MH-6, EN-18, B18, DB-04, MH-5, EN-1S, B1 | EN-16S, MH-12, EN-27, B27, DB-10, MH-13, EN-25, B25 | Nothing | Meets rule 3 |
| B27 Powerhouse | A | EN-27, MH-12, DB-09, MH-11, DB-08, MH-10, DB-13, MH-5, EN-1S, B1 | EN-27, MH-12, DB-10, MH-13, EN-25, B25 | EN-27, MH-12 | EXCEPTION |
| B14 Ring Mill | A | EN-14S, MH-9, EN-22, B22, DB-07, MH-8, EN-21, B21, DB-06, MH-7, DB-05, MH-6, DB-04, MH-5, EN-1S, B1 | EN-14S, MH-9, EN-22, B22, DB-07, MH-8, EN-21, B21, EN-21S, MH-13, EN-25, B25 | B21, B22, DB-07, EN-14S, EN-21, EN-22, MH-8, MH-9 | EXCEPTION |
| B7 Die Shop | B | EN-7, MH-2, DB-01, MH-1, EN-1N, B1 | EN-7, MH-2, DB-01, MH-1, EN-1N, B1, DB-02, MH-3, EN-12N, B12, EN-12S, MH-8, EN-21, B21, EN-21S, MH-13, EN-25, B25 | B1, DB-01, EN-1N, EN-7, MH-1, MH-2 | Meets rule 4. Sharing is allowed. |
| B18 Billet Storage &amp; Saw | B | EN-18, MH-6, DB-04, MH-5, EN-1S, B1 | EN-18, MH-6, DB-04, MH-5, EN-1S, B1, DB-05, MH-7, DB-06, MH-8, EN-21, B21, EN-21S, MH-13, EN-25, B25 | B1, DB-04, EN-18, EN-1S, MH-5, MH-6 | Meets rule 4. Sharing is allowed. |
| B21 Machining Center | B | EN-21, MH-8, DB-06, MH-7, DB-05, MH-6, DB-04, MH-5, EN-1S, B1 | EN-21S, MH-13, EN-25, B25 | Nothing | Meets rule 4. Sharing is allowed. |
| B22 NDT &amp; Inspection | B | EN-22, MH-9, DB-07, MH-8, EN-21, B21, DB-06, MH-7, DB-05, MH-6, DB-04, MH-5, EN-1S, B1 | EN-22, MH-9, EN-25N, B25 | EN-22, MH-9 | Meets rule 4. Sharing is allowed. |
| B25 Shipping &amp; Receiving | B | EN-25, MH-13, EN-21S, B21, EN-21, MH-8, DB-06, MH-7, DB-05, MH-6, DB-04, MH-5, EN-1S, B1 | Same room as Core B | Nothing | Meets rule 4. Sharing is allowed. |
| 35K press line | - | EN-12S, MH-8, DB-06, MH-7, EN-16N (live) | EN-12N, MH-3, DB-02, MH-2, DB-01, MH-1, EN-1N, B1, EN-1S, MH-5, DB-13, MH-10, DB-08, MH-11, DB-09, MH-12, EN-27, B27, EN-16S (by-hand spare) | Nothing | Spare is fully separate |
| The two exceptions, for the record (rule 10) |   |   |   |   |   |
| Building | Tier | Exposed to | Why this one | What closes it | Until then |
| B14 Ring Mill | A | Entrance EN-14S, manhole MH-9, entrance EN-22, building B22, duct DB-07, manhole MH-8, entrance EN-21, building B21. Any one takes both uplinks. Finance puts the first hour at \$27,000. | It is not a choice. B14 has two entrances. The north one leads to MH-4, whose only other ways out are DB-03 (cut March 1, 2027) and DB-12 (full, and it also ends at MH-9). Every set of three pulls that fits the ducts was tested and none protects B14. | New duct between MH-3 and MH-4 in Project 27-003, on the drawings by September 30, then one spring pull B14 to B1 through EN-14N, DB-03, DB-02, DB-01, EN-1N (1,700 ft, 1,870 with slack). All but DB-03 have a vacant innerduct today. | F-104 strands 3,4 are a ready by-hand spare to Core A until February 28, 2027. |
| B27 Powerhouse | A | Entrance EN-27 (120 ft) and manhole MH-12. Either takes both uplinks. | With three pulls, either B10 or B27 is left out. On May 9 the Powerhouse ran all shift with no network: compressors, boilers and pumps talk on their own switch inside the building. B10 stopped inside ten minutes with six ingots sent back to the furnace (\$19,000 first hour). B10 would also have been … | One spring pull over the pipe bridge, B27 to B16 (PB-1, 240 ft). B27-A is then re-patched B27, bridge, B16, F-121, B18, F-106, B1: 1.5 + 1.5 + 1.05 = 4.05 dB. Needs two F-106 strands freed by the old switches. | Loss of both means no trends and no remote alarm page. Keep the operator-rounds procedure from May 9 written up and ready. |

**Sheet: What-if**

| What-if: one thing fails, who goes dark? |   |   |   |   |   |
|---|---|---|---|---|---|
| One failure at a time, worked out from the cable routes for the finished network after March 1, 2027. "Off the network" means every uplink is gone. "Down to one" means it keeps running with no backup until repaired. A building that burns or loses power is gone itself; the columns show who else is … |   |   |   |   |   |
| If this fails | What it is | Buildings off the network | Buildings down to one uplink | Finance first hour | Also |
| MH-1 | Manhole | B7 Die Shop | B1, B10, B12 |   | CC-1 lost, CC-2 carries on. |
| MH-2 | Manhole | B7 Die Shop | B1, B10, B12 |   | CC-1 lost, CC-2 carries on. |
| MH-3 | Manhole | None | B1, B7, B12 |   |   |
| MH-4 | Manhole | None | None |   | Not used by any new link. |
| MH-5 | Manhole | B3 Engineering &amp; Met Lab, B18 Billet Storage &amp; Saw, B30 Maintenance Garage, B33 Truck Gate &amp; Scale | B14, B16, B21, B22, B25, B27 |   | CC-2 lost, CC-1 carries on. |
| MH-6 | Manhole | B18 Billet Storage &amp; Saw | B14, B16, B21, B22, B25 |   |   |
| MH-7 | Manhole | None | B10, B14, B16, B18, B21, B22, B25 |   | CC-1 lost, CC-2 carries on. 35K press line stops until PRESS-2 is plugged in at B16. |
| MH-8 | Manhole | B14 Ring Mill | B1, B7, B10, B12, B18, B21, B22, B25 | 27000 | CC-1 lost, CC-2 carries on. 35K press line stops until PRESS-2 is plugged in at B16. |
| MH-9 | Manhole | B14 Ring Mill, B22 NDT &amp; Inspection | B10 | 27000 | CC-1 lost, CC-2 carries on. |
| MH-10 | Manhole | B30 Maintenance Garage, B33 Truck Gate &amp; Scale | B27 |   | CC-2 lost, CC-1 carries on. |
| MH-11 | Manhole | B30 Maintenance Garage | B27 |   | CC-2 lost, CC-1 carries on. |
| MH-12 | Manhole | B27 Powerhouse, B30 Maintenance Garage | B16 |   | CC-2 lost, CC-1 carries on. |
| MH-13 | Manhole | None | B1, B7, B12, B14, B16, B18, B21, B25, B27 |   | CC-2 lost, CC-1 carries on. |
| DB-01 | Duct bank MH-1 to MH-2 | B7 Die Shop | B1, B10, B12 |   | CC-1 lost, CC-2 carries on. |
| DB-02 | Duct bank MH-2 to MH-3 | None | B1, B7, B12 |   |   |
| DB-03 | Duct bank MH-3 to MH-4 | None | None |   | Cut March 1, 2027 by Project 27-003. No new link uses it. Takes F-104, including two fire alarm strands. |
| DB-04 | Duct bank MH-5 to MH-6 | B18 Billet Storage &amp; Saw | B14, B16, B21, B22, B25 |   |   |
| DB-05 | Duct bank MH-6 to MH-7 | None | B14, B16, B18, B21, B22, B25 |   |   |
| DB-06 | Duct bank MH-7 to MH-8 | None | B10, B14, B18, B21, B22, B25 |   | CC-1 lost, CC-2 carries on. 35K press line stops until PRESS-2 is plugged in at B16. |
| DB-07 | Duct bank MH-8 to MH-9 | B14 Ring Mill | B10, B22 | 27000 | CC-1 lost, CC-2 carries on. |
| DB-08 | Duct bank MH-10 to MH-11 | B30 Maintenance Garage | B27 |   | CC-2 lost, CC-1 carries on. |
| DB-09 | Duct bank MH-11 to MH-12 | B30 Maintenance Garage | B27 |   | CC-2 lost, CC-1 carries on. |
| DB-10 | Duct bank MH-12 to MH-13 | None | B16, B27 |   | CC-2 lost, CC-1 carries on. |
| DB-11 | Duct bank MH-1 to MH-5 | None | None |   | Not used by any new link. |
| DB-12 | Duct bank MH-4 to MH-9 | None | None |   | Not used by any new link. |
| DB-13 | Duct bank MH-5 to MH-10 | B30 Maintenance Garage, B33 Truck Gate &amp; Scale | B27 |   | CC-2 lost, CC-1 carries on. |
| DB-15 | Duct bank MH-9 to MH-13 | None | None |   | Not used by any new link. |
| EN-1N | Entrance to B1 | B7 Die Shop | B1, B10, B12 |   | CC-1 lost, CC-2 carries on. |
| EN-1S | Entrance to B1 | B3 Engineering &amp; Met Lab, B18 Billet Storage &amp; Saw, B30 Maintenance Garage, B33 Truck Gate &amp; Scale | B14, B16, B21, B22, B25, B27 |   | CC-2 lost, CC-1 carries on. |
| EN-3 | Entrance to B3 | B3 Engineering &amp; Met Lab | None |   |   |
| EN-7 | Entrance to B7 | B7 Die Shop | None |   |   |
| EN-10W | Entrance to B10 | None | B10 |   | CC-1 lost, CC-2 carries on. |
| EN-10S | Entrance to B10 | None | B10 |   | CC-1 lost, CC-2 carries on. |
| EN-12N | Entrance to B12 | None | B1, B7, B12 |   |   |
| EN-12S | Entrance to B12 | None | B1, B7, B12 |   | 35K press line stops until PRESS-2 is plugged in at B16. |
| EN-14N | Entrance to B14 | None | None |   | Not used by any new link. |
| EN-14S | Entrance to B14 | B14 Ring Mill | None | 27000 |   |
| EN-16N | Entrance to B16 | None | B16 |   | 35K press line stops until PRESS-2 is plugged in at B16. |
| EN-16S | Entrance to B16 | None | B16 |   |   |
| EN-18 | Entrance to B18 | B18 Billet Storage &amp; Saw | B16 |   |   |
| EN-21 | Entrance to B21 | B14 Ring Mill | B1, B7, B12, B18, B21, B22, B25 | 27000 |   |
| EN-21S | Entrance to B21 | None | B1, B7, B12, B14, B18, B21, B25 |   |   |
| EN-22 | Entrance to B22 | B14 Ring Mill, B22 NDT &amp; Inspection | None | 27000 |   |
| EN-25 | Entrance to B25 | None | B1, B7, B12, B14, B16, B18, B21, B25, B27 |   | CC-2 lost, CC-1 carries on. |
| EN-25N | Entrance to B25 | None | B10, B22 |   | CC-1 lost, CC-2 carries on. |
| EN-27 | Entrance to B27 | B27 Powerhouse, B30 Maintenance Garage | B16 |   | CC-2 lost, CC-1 carries on. |
| EN-30 | Entrance to B30 | B30 Maintenance Garage | None |   |   |
| EN-33 | Entrance to B33 | B33 Truck Gate &amp; Scale | None |   |   |
| PB-1 | Pipe bridge | None | None |   | Not used. |
| B1 | Fire, whole building lost | B3 Engineering &amp; Met Lab, B7 Die Shop, B18 Billet Storage &amp; Saw, B30 Maintenance Garage, B33 Truck Gate &amp; Scale | B10, B12, B14, B16, B21, B22, B25, B27 |   | The two halves of the MES database lose each other. Both stop taking writes, which stops every building, until someone sorts it out by hand. Erie took three hours. Needs a tie-breaker in a third place. |
| B3 | Fire, whole building lost | None | None |   |   |
| B7 | Fire, whole building lost | None | None |   |   |
| B10 | Fire, whole building lost | None | None |   | CC-1 lost, CC-2 carries on. |
| B12 | Fire, whole building lost | None | B1, B7 |   |   |
| B14 | Fire, whole building lost | None | None |   |   |
| B16 | Fire, whole building lost | None | None |   |   |
| B18 | Fire, whole building lost | None | B16 |   |   |

… (11 more rows in the original file)

**Sheet: Strand ledger**

| Strand ledger: what each cable has left |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Good means dark with a pass on the 2026 test. Strands in service, broken, failed or held for the power company are not used anywhere in this design. LAN strands free up after the old switches come out, but they need a fresh test first. |   |   |   |   |   |   |   |
| Cable | Type | From, to | Strands | Good dark strands | Used by this design | Good strands left | Note |
| F-101 | Single-mode OS2 | B1 to B7 | 24 | 5, 6, 15, 16, 19, 20, 23, 24  (8) | B7-A: 5,6; B7-B: 15 | 16, 19, 20, 23, 24  (5) | Strands 3,4 broken. |
| F-102 | Single-mode OS2 | B1 to B10 | 12 | 3-6  (4) | CC-1: 3,4; B10-A: 5,6 | None  (0) | No good dark strand left until the old LAN strands (7,8,11,12) free up. |
| F-103 | Single-mode OS2 | B1 to B12 | 24 | 3, 4, 13, 14, 17, 18  (6) | B12-A: 3,4; B7-B: 17; B1-B: 18; PRESS-2: 13,14 | None  (0) |   |
| F-104 | Single-mode OS2 | B1 to B14 | 12 | 3-6  (4) | Not used | 3-6  (4) | Cut March 1, 2027. Not used. Carries B14 fire alarm (1,2), CCTV (7,8) and old LAN (9 to 12) today. |
| F-105 | Multimode 50/125 OM3 | B1 to B3 | 24 | 3-14, 21-24  (16) | B3-A: 3,4 | 5-14, 21-24  (14) |   |
| F-106 | Single-mode OS2 | B1 to B18 | 24 | 15-18, 23, 24  (6) | B16-A: 23,24; B18-A: 15,16; B18-B: 17 | 18  (1) | 19,20 failed (10.26 and 8.75 dB). Scale and CCTV strands stay. |
| F-107 | Multimode 62.5/125 | B1 to B16 | 24 | 7-10, 15-22  (12) | Not used | 7-10, 15-22  (12) | 62.5 micron. No use at 25G or 10G. Fire alarm strands stay. |
| F-108 | Single-mode OS2 | B1 to B21 | 48 | 5, 6, 14, 22, 35, 36, 40  (7) | B14-A: 35,36; B18-B: 14; B21-A: 22; B22-A: 40; B25-A: 5 | 6  (1) | 13, 21, 39 failed though dark. 9, 10, 17, 18, 29, 30 belong to the power company. Single-strand optics are used here because only seven good strands exist. |
| F-109 | Single-mode OS2 | B1 to B33 | 12 | 5-8  (4) | B33-A: 5,6 | 7, 8  (2) |   |
| F-110 | Single-mode OS2 | B33 to B30 | 12 | 7, 8, 11, 12  (4) | Not used | 7, 8, 11, 12  (4) | Crushed. 3.5 dB where 1.3 is normal. 5,6 broken. Not used. |
| F-111 | Single-mode OS2 | B30 to B27 | 12 | 3, 4, 7, 8  (4) | B30-A: 3,4 | 7, 8  (2) |   |
| F-112 | Multimode 62.5/125 | B12 to B16 | 12 | 7-12  (6) | PRESS-1: 7,8 | 9-12  (4) | Interlock strands 1 to 4 stay. 5,6 broken. |
| F-113 | Single-mode OS2 | B21 to B22 | 12 | 3, 4, 7-10  (6) | B14-A: 3,4; B14-B: 7,8; B22-A: 9 | 10  (1) |   |
| F-114 | Single-mode OS2 | B21 to B25 | 24 | 5-8, 13-18, 21, 22  (12) | B12-B: 5,6; B14-B: 7,8; B7-B: 15; B18-B: 17; B21-B: 13,14; B25-A: 18; B1-B: 16 | 21, 22  (2) |   |
| F-115 | Single-mode OS2 | B14 to B22 | 12 | 3-6, 9-12  (8) | B14-A: 3,4; B14-B: 5,6 | 9-12  (4) |   |
| F-116 | Single-mode OS2 | B12 to B21 | 12 | 5, 6, 11, 12  (4) | B12-B: 5,6; B7-B: 11; B1-B: 12 | None  (0) | No good dark strand left until the old LAN strands (3,4,9,10) free up. |
| F-117 | Multimode 50/125 OM3 | B22 to B25 | 12 | 3-6, 9, 10  (6) | B22-B: 3,4 | 5, 6, 9, 10  (4) |   |
| F-118 | Single-mode OS2 | B25 to B27 | 12 | 3-6, 9, 10  (6) | CC-2: 3,4; B16-B: 5,6; B27-B: 9,10 | None  (0) | No good dark strand left. SCADA strands (1,2,7,8) may free up after B27 and B25 cut over. |
| F-119 | Single-mode OS2 | B27 to B16 | 12 | 5-8  (4) | B16-B: 5,6; PRESS-2: 7,8 | None  (0) | SCADA strands stay until B27 cuts over. |
| F-120 | Single-mode OS2 (new) | B10 to B25 | 48 | 1-48  (48) | CC-1: 1,2; B10-B: 3,4 | 5-48  (44) | New. Counted at 1.5 dB. |
| F-121 | Single-mode OS2 (new) | B18 to B16 | 48 | 1-48  (48) | B16-A: 1,2 | 3-48  (46) | New. Counted at 1.5 dB. |
| F-122 | Single-mode OS2 (new) | B1 to B27 | 48 | 1-48  (48) | CC-2: 1,2; B27-A: 3,4; B30-A: 5,6; PRESS-2: 7,8 | 9-48  (40) | New. Counted at 1.5 dB. |

**Sheet: Subnets**

| Groups, VLANs and subnets |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Three groups, kept apart everywhere. Each has its own routing table on every switch (VRF-lite, three of the 32 licensed) and one contiguous block, so a firewall rule can name a whole group with one prefix. The gateway is the first address, on the building switch, except the machine cells (.254) and … |   |   |   |   |   |   |   |   |   |   |   |   |
| Growth check: June count plus 30 percent, rounded up, plus the gateway, has to fit in the subnet. No subnet is bigger than a /23. One VLAN (2912) is in two buildings; the reason is on Special cases. |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | What is in it | Block |   | VRF name | Uplink tag | OSPF process |   |   |   |   |   |   |
| Office IT | Office PCs, printers, desk phones, office Wi-Fi, office servers, and management of every switch and AP (house rule) | 10.41.160.0/20 |   | OFFICE | 10 | 10 |   |   |   |   |   |   |
| Plant floor | Plant terminals, scanner docks, test stations, controls, machine cells, recorders, handhelds, crane tablets, MES and plant servers | 10.41.128.0/19 |   | PLANT | 20 | 20 |   |   |   |   |   |   |
| Building systems | Cameras, door access, clocks, HVAC, meters | 10.41.176.0/21 |   | BLDG | 30 | 30 |   |   |   |   |   |   |
| Infrastructure | Loopbacks and /31s for all three groups | 10.41.184.0/22 |   |   |   |   |   |   |   |   |   |   |
| Hand-off | Reserved for Security's design | 10.41.188.0/24 |   |   |   |   |   |   |   |   |   |   |
| Spare | Not assigned | 10.41.189.0/24 | and 10.41.190.0/23 |   |   |   |   |   |   |   |   |   |
| VLAN numbers |   |   |   |   |   |   |   |   |   |   |   |   |
| Four digits: group (1 office, 2 plant, 3 building systems), two for the building, one for the use. So 2122 is plant, B12, controls. Machine cells are 2901 to 2905 and the press line is 2912. |   |   |   |   |   |   |   |   |   |   |   |   |
| Group | Building | VLAN | Use | Subnet | Gateway | Count | Plus 30% | Plus gateway | Usable | Spare | Fits? | Note |
| Office IT | B1 Main Office | 1011 | PCs and printers | 10.41.160.0/23 | 10.41.160.1 | 210 | 273 | 274 | 510 | 236 | OK |   |
| Office IT | B1 Main Office | 1012 | Desk phones | 10.41.162.0/23 | 10.41.162.1 | 240 | 312 | 313 | 510 | 197 | OK |   |
| Office IT | B1 Main Office | 1013 | Network management: wireless APs, plant-floor switches, UPS cards | 10.41.168.0/26 | 10.41.168.1 | 26 | 34 | 35 | 62 | 27 | OK | 22 APs + allowance of 0 plant-floor switches (1 per 8 controls devices) + 4 UPS/other |
| Office IT | B1 Main Office | 1015 | Servers, office | 10.41.164.0/25 | 10.41.164.1 | 62 | 81 | 82 | 126 | 44 | OK | Sized so either room can hold all 62 servers in either group; the split is not in the survey |
| Office IT | B1 Main Office | 1016 | Office wireless clients | 10.41.164.128/25 | 10.41.164.129 | 90 | 117 | 118 | 126 | 8 | OK | Survey has no office Wi-Fi count. Allowance only. |
| Plant floor | B1 Main Office | 2015 | Servers, plant (MES and its database half) | 10.41.140.0/25 | 10.41.140.1 | 62 | 81 | 82 | 126 | 44 | OK | Sized so either room can hold all 62 servers in either group; the split is not in the survey |
| Plant floor | B1 Main Office | 2016 | Handheld scanners (wireless clients) | 10.41.128.0/23 | 10.41.128.1 | 320 | 416 | 417 | 510 | 93 | OK | Lives at the wireless controller in this room. Normal home for every handheld. |
| Plant floor | B1 Main Office | 2017 | Crane and truck tablets (wireless clients) | 10.41.140.128/25 | 10.41.140.129 | 48 | 63 | 64 | 126 | 62 | OK | Lives at the wireless controller in this room. Normal home. |
| Building systems | B1 Main Office | 3011 | Cameras, doors, clocks | 10.41.176.128/26 | 10.41.176.129 | 28 | 37 | 38 | 62 | 24 | OK |   |
| Building systems | B1 Main Office | 3012 | HVAC and meters | 10.41.176.192/26 | 10.41.176.193 | 36 | 47 | 48 | 62 | 14 | OK |   |
| Building systems | B1 Main Office | 3015 | Servers, building systems (cameras, doors, HVAC) | 10.41.178.192/27 | 10.41.178.193 | 10 | 13 | 14 | 30 | 16 | OK | Allowance |
| Office IT | B3 Engineering &amp; Met Lab | 1031 | PCs and printers | 10.41.165.0/25 | 10.41.165.1 | 84 | 110 | 111 | 126 | 15 | OK |   |
| Office IT | B3 Engineering &amp; Met Lab | 1032 | Desk phones | 10.41.165.128/25 | 10.41.165.129 | 60 | 78 | 79 | 126 | 47 | OK |   |
| Office IT | B3 Engineering &amp; Met Lab | 1033 | Network management: wireless APs, plant-floor switches, UPS cards | 10.41.171.64/27 | 10.41.171.65 | 17 | 23 | 24 | 30 | 6 | OK | 10 APs + allowance of 3 plant-floor switches (1 per 8 controls devices) + 4 UPS/other |
| Plant floor | B3 Engineering &amp; Met Lab | 2031 | Plant terminals, scanner docks, test stations | 10.41.144.128/26 | 10.41.144.129 | 38 | 50 | 51 | 62 | 11 | OK |   |
| Plant floor | B3 Engineering &amp; Met Lab | 2032 | Controls: PLCs, drives, HMIs, robots | 10.41.147.0/27 | 10.41.147.1 | 22 | 29 | 30 | 30 | 0 | OK |   |
| Plant floor | B3 Engineering &amp; Met Lab | 2033 | Met Lab recorders, permanent home | 10.41.147.32/27 | 10.41.147.33 | 4 | 6 | 7 | 30 | 23 | OK | Filled after the audit, with the B16 recorders |
| Building systems | B3 Engineering &amp; Met Lab | 3031 | Cameras, doors, clocks | 10.41.178.224/27 | 10.41.178.225 | 10 | 13 | 14 | 30 | 16 | OK |   |
| Building systems | B3 Engineering &amp; Met Lab | 3032 | HVAC and meters | 10.41.179.0/27 | 10.41.179.1 | 14 | 19 | 20 | 30 | 10 | OK |   |
| Office IT | B7 Die Shop | 1071 | PCs and printers | 10.41.168.64/26 | 10.41.168.65 | 26 | 34 | 35 | 62 | 27 | OK |   |
| Office IT | B7 Die Shop | 1072 | Desk phones | 10.41.171.96/27 | 10.41.171.97 | 18 | 24 | 25 | 30 | 5 | OK |   |
| Office IT | B7 Die Shop | 1073 | Network management: wireless APs, plant-floor switches, UPS cards | 10.41.171.128/27 | 10.41.171.129 | 19 | 25 | 26 | 30 | 4 | OK | 9 APs + allowance of 6 plant-floor switches (1 per 8 controls devices) + 4 UPS/other |
| Plant floor | B7 Die Shop | 2071 | Plant terminals, scanner docks, test stations | 10.41.144.192/26 | 10.41.144.193 | 30 | 39 | 40 | 62 | 22 | OK |   |
| Plant floor | B7 Die Shop | 2072 | Controls: PLCs, drives, HMIs, robots | 10.41.145.0/26 | 10.41.145.1 | 46 | 60 | 61 | 62 | 1 | OK |   |
| Building systems | B7 Die Shop | 3071 | Cameras, doors, clocks | 10.41.179.32/27 | 10.41.179.33 | 14 | 19 | 20 | 30 | 10 | OK |   |
| Building systems | B7 Die Shop | 3072 | HVAC and meters | 10.41.179.64/27 | 10.41.179.65 | 10 | 13 | 14 | 30 | 16 | OK |   |
| Office IT | B10 Open-Die Forge | 1101 | PCs and printers | 10.41.171.160/27 | 10.41.171.161 | 14 | 19 | 20 | 30 | 10 | OK |   |
| Office IT | B10 Open-Die Forge | 1102 | Desk phones | 10.41.171.192/27 | 10.41.171.193 | 12 | 16 | 17 | 30 | 13 | OK |   |
| Office IT | B10 Open-Die Forge | 1103 | Network management: wireless APs, plant-floor switches, UPS cards | 10.41.168.128/26 | 10.41.168.129 | 37 | 49 | 50 | 62 | 12 | OK | 14 APs + allowance of 19 plant-floor switches (1 per 8 controls devices) + 4 UPS/other |
| Plant floor | B10 Open-Die Forge | 2101 | Plant terminals, scanner docks, test stations | 10.41.145.64/26 | 10.41.145.65 | 34 | 45 | 46 | 62 | 16 | OK |   |
| Plant floor | B10 Open-Die Forge | 2102 | Controls: PLCs, drives, HMIs, robots | 10.41.136.0/24 | 10.41.136.1 | 148 | 193 | 194 | 254 | 60 | OK |   |
| Building systems | B10 Open-Die Forge | 3101 | Cameras, doors, clocks | 10.41.179.96/27 | 10.41.179.97 | 22 | 29 | 30 | 30 | 0 | OK |   |
| Building systems | B10 Open-Die Forge | 3102 | HVAC and meters | 10.41.179.128/27 | 10.41.179.129 | 16 | 21 | 22 | 30 | 8 | OK |   |
| Office IT | B12 35K Press Shop | 1121 | PCs and printers | 10.41.171.224/27 | 10.41.171.225 | 22 | 29 | 30 | 30 | 0 | OK |   |
| Office IT | B12 35K Press Shop | 1122 | Desk phones | 10.41.172.0/27 | 10.41.172.1 | 20 | 26 | 27 | 30 | 3 | OK |   |
| Office IT | B12 35K Press Shop | 1123 | Network management: wireless APs, plant-floor switches, UPS cards | 10.41.166.0/25 | 10.41.166.1 | 74 | 97 | 98 | 126 | 28 | OK | 22 APs + allowance of 48 plant-floor switches (1 per 8 controls devices) + 4 UPS/other |
| Plant floor | B12 35K Press Shop | 2121 | Plant terminals, scanner docks, test stations | 10.41.141.0/25 | 10.41.141.1 | 58 | 76 | 77 | 126 | 49 | OK |   |
| Plant floor | B12 35K Press Shop | 2122 | Controls: PLCs, drives, HMIs, robots | 10.41.130.0/23 | 10.41.130.1 | 384 | 500 | 501 | 510 | 9 | OK |   |
| Plant floor | B12 and B16 | 2912 | 35K press line (B12 controller, 14 stations in B16) | 10.41.147.64/27 | 10.41.147.65 | 15 | 20 | 21 | 30 | 9 | OK | Spans B12 and B16. Written reason on Special cases. |
| Building systems | B12 35K Press Shop | 3121 | Cameras, doors, clocks | 10.41.177.0/26 | 10.41.177.1 | 36 | 47 | 48 | 62 | 14 | OK |   |
| Building systems | B12 35K Press Shop | 3122 | HVAC and meters | 10.41.177.64/26 | 10.41.177.65 | 28 | 37 | 38 | 62 | 24 | OK |   |
| Office IT | B14 Ring Mill | 1141 | PCs and printers | 10.41.172.32/27 | 10.41.172.33 | 20 | 26 | 27 | 30 | 3 | OK |   |
| Office IT | B14 Ring Mill | 1142 | Desk phones | 10.41.172.64/27 | 10.41.172.65 | 18 | 24 | 25 | 30 | 5 | OK |   |
| Office IT | B14 Ring Mill | 1143 | Network management: wireless APs, plant-floor switches, UPS cards | 10.41.166.128/25 | 10.41.166.129 | 52 | 68 | 69 | 126 | 57 | OK | 18 APs + allowance of 30 plant-floor switches (1 per 8 controls devices) + 4 UPS/other |
| Plant floor | B14 Ring Mill | 2141 | Plant terminals, scanner docks, test stations | 10.41.145.128/26 | 10.41.145.129 | 46 | 60 | 61 | 62 | 1 | OK |   |
| Plant floor | B14 Ring Mill | 2142 | Controls: PLCs, drives, HMIs, robots | 10.41.132.0/23 | 10.41.132.1 | 236 | 307 | 308 | 510 | 202 | OK |   |
| Building systems | B14 Ring Mill | 3141 | Cameras, doors, clocks | 10.41.177.128/26 | 10.41.177.129 | 30 | 39 | 40 | 62 | 22 | OK |   |

… (76 more rows in the original file)

**Sheet: Point-to-point**

| Point-to-point and loopback addresses |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every routed link carries three tagged subinterfaces, one per group, each with its own /31. The last number is the same in all three groups: third number 185 is Office IT, 186 Plant floor, 187 Building systems. The core (Core A on CC links) always has the even address. |   |   |   |   |   |   |   |
| Link | Between | Office IT (tag 10), core side | Office IT, far side | Plant floor (tag 20), core side | Plant floor, far side | Building systems (tag 30), core side | Building systems, far side |
| CC-1 | Core A and Core B | 10.41.185.0/31 | 10.41.185.1/31 | 10.41.186.0/31 | 10.41.186.1/31 | 10.41.187.0/31 | 10.41.187.1/31 |
| CC-2 | Core A and Core B | 10.41.185.2/31 | 10.41.185.3/31 | 10.41.186.2/31 | 10.41.186.3/31 | 10.41.187.2/31 | 10.41.187.3/31 |
| B10-A | B10 switch and Core A | 10.41.185.4/31 | 10.41.185.5/31 | 10.41.186.4/31 | 10.41.186.5/31 | 10.41.187.4/31 | 10.41.187.5/31 |
| B10-B | B10 switch and Core B | 10.41.185.6/31 | 10.41.185.7/31 | 10.41.186.6/31 | 10.41.186.7/31 | 10.41.187.6/31 | 10.41.187.7/31 |
| B12-A | B12 switch and Core A | 10.41.185.8/31 | 10.41.185.9/31 | 10.41.186.8/31 | 10.41.186.9/31 | 10.41.187.8/31 | 10.41.187.9/31 |
| B12-B | B12 switch and Core B | 10.41.185.10/31 | 10.41.185.11/31 | 10.41.186.10/31 | 10.41.186.11/31 | 10.41.187.10/31 | 10.41.187.11/31 |
| B14-A | B14 switch and Core A | 10.41.185.12/31 | 10.41.185.13/31 | 10.41.186.12/31 | 10.41.186.13/31 | 10.41.187.12/31 | 10.41.187.13/31 |
| B14-B | B14 switch and Core B | 10.41.185.14/31 | 10.41.185.15/31 | 10.41.186.14/31 | 10.41.186.15/31 | 10.41.187.14/31 | 10.41.187.15/31 |
| B16-A | B16 switch and Core A | 10.41.185.16/31 | 10.41.185.17/31 | 10.41.186.16/31 | 10.41.186.17/31 | 10.41.187.16/31 | 10.41.187.17/31 |
| B16-B | B16 switch and Core B | 10.41.185.18/31 | 10.41.185.19/31 | 10.41.186.18/31 | 10.41.186.19/31 | 10.41.187.18/31 | 10.41.187.19/31 |
| B27-A | B27 switch and Core A | 10.41.185.20/31 | 10.41.185.21/31 | 10.41.186.20/31 | 10.41.186.21/31 | 10.41.187.20/31 | 10.41.187.21/31 |
| B27-B | B27 switch and Core B | 10.41.185.22/31 | 10.41.185.23/31 | 10.41.186.22/31 | 10.41.186.23/31 | 10.41.187.22/31 | 10.41.187.23/31 |
| B7-A | B7 switch and Core A | 10.41.185.24/31 | 10.41.185.25/31 | 10.41.186.24/31 | 10.41.186.25/31 | 10.41.187.24/31 | 10.41.187.25/31 |
| B7-B | B7 switch and Core B | 10.41.185.26/31 | 10.41.185.27/31 | 10.41.186.26/31 | 10.41.186.27/31 | 10.41.187.26/31 | 10.41.187.27/31 |
| B18-A | B18 switch and Core A | 10.41.185.28/31 | 10.41.185.29/31 | 10.41.186.28/31 | 10.41.186.29/31 | 10.41.187.28/31 | 10.41.187.29/31 |
| B18-B | B18 switch and Core B | 10.41.185.30/31 | 10.41.185.31/31 | 10.41.186.30/31 | 10.41.186.31/31 | 10.41.187.30/31 | 10.41.187.31/31 |
| B21-A | B21 switch and Core A | 10.41.185.32/31 | 10.41.185.33/31 | 10.41.186.32/31 | 10.41.186.33/31 | 10.41.187.32/31 | 10.41.187.33/31 |
| B21-B | B21 switch and Core B | 10.41.185.34/31 | 10.41.185.35/31 | 10.41.186.34/31 | 10.41.186.35/31 | 10.41.187.34/31 | 10.41.187.35/31 |
| B22-A | B22 switch and Core A | 10.41.185.36/31 | 10.41.185.37/31 | 10.41.186.36/31 | 10.41.186.37/31 | 10.41.187.36/31 | 10.41.187.37/31 |
| B22-B | B22 switch and Core B | 10.41.185.38/31 | 10.41.185.39/31 | 10.41.186.38/31 | 10.41.186.39/31 | 10.41.187.38/31 | 10.41.187.39/31 |
| B25-A | B25 switch and Core A | 10.41.185.40/31 | 10.41.185.41/31 | 10.41.186.40/31 | 10.41.186.41/31 | 10.41.187.40/31 | 10.41.187.41/31 |
| B25-B | B25 switch and Core B | 10.41.185.42/31 | 10.41.185.43/31 | 10.41.186.42/31 | 10.41.186.43/31 | 10.41.187.42/31 | 10.41.187.43/31 |
| B1-A | B1 switch and Core A | 10.41.185.44/31 | 10.41.185.45/31 | 10.41.186.44/31 | 10.41.186.45/31 | 10.41.187.44/31 | 10.41.187.45/31 |
| B1-B | B1 switch and Core B | 10.41.185.46/31 | 10.41.185.47/31 | 10.41.186.46/31 | 10.41.186.47/31 | 10.41.187.46/31 | 10.41.187.47/31 |
| B3-A | B3 switch and Core A | 10.41.185.48/31 | 10.41.185.49/31 | 10.41.186.48/31 | 10.41.186.49/31 | 10.41.187.48/31 | 10.41.187.49/31 |
| B30-A | B30 switch and Core A | 10.41.185.50/31 | 10.41.185.51/31 | 10.41.186.50/31 | 10.41.186.51/31 | 10.41.187.50/31 | 10.41.187.51/31 |
| B33-A | B33 switch and Core A | 10.41.185.52/31 | 10.41.185.53/31 | 10.41.186.52/31 | 10.41.186.53/31 | 10.41.187.52/31 | 10.41.187.53/31 |
| Loopbacks (/32) |   |   |   |   |   |   |   |
| Office IT loopback is the switch management address and OSPF router ID. Last number is the building number, plus 64 for Plant floor, plus 128 for Building systems. Core A is 61 and Core B is 62 before the offset. |   |   |   |   |   |   |   |
| Switch | Where | Office IT (management) | Plant floor | Building systems |   |   |   |
| Core A | B1 room 1-B04 | 10.41.184.61/32 | 10.41.184.125/32 | 10.41.184.189/32 |   |   |   |
| Core B | B25 room 25-01 | 10.41.184.62/32 | 10.41.184.126/32 | 10.41.184.190/32 |   |   |   |
| B1 switch | Main Office | 10.41.184.1/32 | 10.41.184.65/32 | 10.41.184.129/32 |   |   |   |
| B3 switch | Engineering &amp; Met Lab | 10.41.184.3/32 | 10.41.184.67/32 | 10.41.184.131/32 |   |   |   |
| B7 switch | Die Shop | 10.41.184.7/32 | 10.41.184.71/32 | 10.41.184.135/32 |   |   |   |
| B10 switch | Open-Die Forge | 10.41.184.10/32 | 10.41.184.74/32 | 10.41.184.138/32 |   |   |   |
| B12 switch | 35K Press Shop | 10.41.184.12/32 | 10.41.184.76/32 | 10.41.184.140/32 |   |   |   |
| B14 switch | Ring Mill | 10.41.184.14/32 | 10.41.184.78/32 | 10.41.184.142/32 |   |   |   |
| B16 switch | Heat Treat | 10.41.184.16/32 | 10.41.184.80/32 | 10.41.184.144/32 |   |   |   |
| B18 switch | Billet Storage &amp; Saw | 10.41.184.18/32 | 10.41.184.82/32 | 10.41.184.146/32 |   |   |   |
| B21 switch | Machining Center | 10.41.184.21/32 | 10.41.184.85/32 | 10.41.184.149/32 |   |   |   |
| B22 switch | NDT &amp; Inspection | 10.41.184.22/32 | 10.41.184.86/32 | 10.41.184.150/32 |   |   |   |
| B25 switch | Shipping &amp; Receiving | 10.41.184.25/32 | 10.41.184.89/32 | 10.41.184.153/32 |   |   |   |
| B27 switch | Powerhouse | 10.41.184.27/32 | 10.41.184.91/32 | 10.41.184.155/32 |   |   |   |
| B30 switch | Maintenance Garage | 10.41.184.30/32 | 10.41.184.94/32 | 10.41.184.158/32 |   |   |   |
| B33 switch | Truck Gate &amp; Scale | 10.41.184.33/32 | 10.41.184.97/32 | 10.41.184.161/32 |   |   |   |
| Edges |   |   |   |   |   |   |   |
| Not between new switches, so listed apart. |   |   |   |   |   |   |   |
| Use | Between | Group | Core side | Far side | How long |   |   |
| WAN A | Core A and clev-wan-01 | Office IT | 10.41.185.240/31 | 10.41.185.241/31 | Permanent |   |   |
| WAN B | Core B and the second carrier's router | Office IT | 10.41.185.242/31 | 10.41.185.243/31 | Permanent |   |   |
| Old network | Core A and the old core, B1 | Office IT | 10.41.185.244/31 | 10.41.185.245/31 | Until the old core is off |   |   |
| Old network | Core A and the old core, B1 | Plant floor | 10.41.186.244/31 | 10.41.186.245/31 | Until the old core is off |   |   |
| Old network | Core A and the old core, B1 | Building systems | 10.41.187.244/31 | 10.41.187.245/31 | Until the old core is off |   |   |
| Hand-off | Core A and Security's firewall | Office IT | 10.41.188.0/28 | Security assigns | Reserved, not designed here |   |   |
| Hand-off | Core A and Security's firewall | Plant floor | 10.41.188.16/28 | Security assigns | Reserved, not designed here |   |   |
| Hand-off | Core A and Security's firewall | Building systems | 10.41.188.32/28 | Security assigns | Reserved, not designed here |   |   |

… (3 more rows in the original file)

**Sheet: Routing**

| Routing plan |   |   |
|---|---|---|
| Everything here is on the licensed feature list in NS-14. Nothing needs VXLAN, MPLS, multi-chassis link aggregation, PRP or HSR. |   |   |
| Topic | Decision | Why |
| Layer 3 to the building | Every building switch has routed uplinks to the cores. No VLAN crosses an uplink. Spanning tree stays inside each building. | Rule 2. A loop or a bad switch in one building cannot spread. |
| Three groups | VRF OFFICE, PLANT and BLDG on every core and building switch. Each routed uplink has three 802.1Q subinterfaces, tags 10, 20 and 30. No route leaks between them on any switch. | Rule 11. Separation holds in every building and on every fiber, not just at the core. |
| Between groups | Only through the hand-off reserved at each core. Security designs what sits there. Each group's default route is learned from its hand-off; Office IT's default comes from the WAN. | Rule 11 and Charlotte's request. The drawings show the hand-off as reserved addresses and nothing more. |
| OSPF | OSPFv2, one process per VRF, single area 0, point-to-point network type on every /31. User-facing VLANs are passive. Router ID is the loopback. | 16 routers. One area is simple and needs no summaries inside the site. |
| OSPF cost | 100G core link 10. 25G uplink 40. 10G uplink 100. Set by hand on both ends. | Both uplinks of a building have equal cost, so both carry traffic, and the core links are always preferred for core-to-core. |
| No transit through buildings | Building switches advertise the maximum metric on their uplinks (OSPF stub router). They are never a normal path between cores. Their own subnets are unaffected. | Keeps traffic off building switches. If both core links were ever down at once, this still leaves a last-ditch path, so the MES halves would stay in touch. |
| Failure detection | BFD on every routed link at 100 ms x 3, tied to OSPF. | A dead link is noticed in 0.3 seconds and traffic moves in about a second. Jerry's ordinary traffic tolerates one to two seconds. The press line does not; see Special cases. |
| Default route | Core A sends the default into OSPF at metric 10, Core B at metric 20, both as type E2, and only while that core really has one. Same for the Plant and Building hand-offs. | Core A handles all WAN and inter-group traffic while it is healthy, so traffic goes out and comes back through the same firewall. Core B takes over by itself. |
| WAN: BGP | Each core runs eBGP with its own WAN router, in OFFICE. Core A to clev-wan-01 (first carrier, B1). Core B to the second carrier's router (B25). iBGP between the cores on loopbacks. Local preference 200 on circuit A, 100 on circuit B. Circuit B advertises with the AS path prepended twice. | Two carriers, two buildings, two feeders. Primary and backup rather than load-shared, to match the firewall path. |
| WAN: what is advertised | One route from each core: 10.41.128.0/18. Built as a BGP summary-only aggregate, fed by the Office subnets of B10, B12, B14 and B16 as learned from OSPF, so a core that has lost the site stops advertising it. Outbound filter permits the /18 and nothing else. Traffic from the WAN for the Plant and … | Rule 13 and the edge filter. |
| WAN: old route | clev-wan-01 keeps its static 10.2.0.0/16 to the old core until the old core is off. The new cores never advertise any 10.2 route. | NS-14 permits it until then. The last recorder addresses (10.2.16.0/26, 10.2.16.128/29, 10.2.1.32/28) outlive it, inside the Plant group only. |
| BGP AS number | 65002 assumed for the Works. Brittany to confirm. | Ashtabula is 65003, Erie 65004, Wadsworth 65005, HQ 65000. |
| Old and new side by side | Core A has three /31s to the old core, one per group, with a static 10.2.0.0/16 in each. The old core gets three statics back: 10.41.160.0/20, 10.41.128.0/19 and 10.41.176.0/21. Core A is the only place old and new meet. | A moved building can still reach MES and servers that have not moved. Because no new VRF has a route to another group by way of the old core, the groups stay apart. All of it is deleted with the old core. |
| Wireless | One controller in each core room. Every AP uses the B1 controller and falls back to B25. Each controller has its own client subnets, with the gateway on the core it sits beside (Plant or Office VRF). | Handhelds roam the whole site without changing address. If the B1 controller dies they reconnect and get a new address, so no subnet spans two buildings. |
| MES database pair | One half on the B1 building switch (VLAN 2015), one on the B25 building switch (VLAN 2255). Separate subnets. The halves have four ways to reach each other: CC-1, CC-2, B1-B and B25-A. | If the halves lose each other, both stop. No single cable or switch failure between them does that. Losing either building does. Brittany needs to confirm the pair works across two subnets, and put a tie-breaker in a third place on neither F-1 nor F-3. |
| DHCP | Relay on the building switch, per VLAN, to a server in each core room. | Feature is licensed. Server design is not part of this work. |
| Proxy ARP | Off everywhere except VLANs 2164, 2034 and 2014 (furnace recorders and their server). | See Special cases. |
| Never routed | 192.168.0.0/16 is blocked in all three VRFs. | Machine cells all use 192.168.1.0/24. |
| Why 10.41.128.0/18 |   |   |
| Block in 10.41.0.0/16 | What the records say | Verdict |
| 10.41.0.0/18 | IPAM: in use, Ashtabula. Route table agrees (10.41.0.0/20, .16.0/20, .32.0/21, .40.0/24). | Taken |
| 10.41.64.0/19 | Free in both. | Clean but only a /19, too small alone |
| 10.41.96.0/19 | IPAM says free. The route table has 10.41.104.0/21 live from Erie. | Taken. IPAM is wrong; Brittany to correct it |
| 10.41.128.0/18 | Free in both. | USE THIS. 16,384 addresses, the only clean block of that size |
| 10.41.192.0/19 and 10.41.224.0/20 | Free in both. | Left free |
| 10.41.240.0/20 | IPAM: reserved for ERP cloud, go-live September 2026, not yet advertised. | Taken. Summarizing 10.41.128.0/17 would swallow it |

**Sheet: Special cases**

| Special cases: press line, machine cells, furnace recorders |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Three things on the floor that do not fit a normal routed network, and how each is handled. |   |   |   |   |   |   |
| 1. 35K press line: B12 controller, 14 stations in B16 |   |   |   |   |   |   |
| Written reason for one subnet in two buildings (rule 12): PROFINET real-time is layer 2 and cannot be routed. The controller is in B12 and the furnace discharge end it runs is in B16. VLAN 2912 covers those two ends and nothing else. |   |   |   |   |   |   |
| What would have to react | Time to react | Press gives up at | Fast enough? |   |   | Note |
| Routed uplinks with BFD | 300 ms to detect, about 1 s in all | 24 ms (8 ms x 3) | No |   |   | So the line cannot depend on the cores |
| MRP ring on the plant-floor switches | 200 ms | 24 ms (8 ms x 3) | No |   |   | So a ring of two fibers does not help either |
| Spanning tree | 1 s or more | 24 ms (8 ms x 3) | No |   |   |   |
| Zero-loss redundancy (PRP, HSR) | 0 ms | 24 ms (8 ms x 3) | Not licensed |   |   | NS-14 |
| • Design: one IE-210 in B12 and one in B16, joined directly by PRESS-1 (F-112 strands 7,8, 100BASE-FX). No core, uplink or building switch is in the path. 10 Mb of traffic on a 100 Mb link. The interlock on strands 1 to 4 is not touched. |   |   |   |   |   |   |
| • MES reads the line at B12 only: one copper cable from the B12 press IE-210 to the B12 building switch, access port, VLAN 2912 gateway there. That port is an edge port with spanning tree filtered, so nothing the building switch does can pause the press VLAN. If the cable comes out, MES loses its … |   |   |   |   |   |   |
| • The B16 press IE-210 connects to the stations and to F-112. Do not connect it to the B16 building switch. Both IE-210s are managed on B12's VLAN 1123, carried on the same fiber for the same reason. |   |   |   |   |   |   |
| • What can still stop it: a cut to F-112 (EN-12S, MH-8, DB-06, MH-7, EN-16N), either IE-210, or power. No equipment on the list can switch to a second fiber inside 24 ms, so the press will stop if F-112 is cut. PRESS-2 gets it going again: strands patched and tested by a route that shares nothing … |   |   |   |   |   |   |
| • Timing: moves when both B12 and B16 have cut over. B16 has to wait until after the audit, so plan both for the holiday shutdown. |   |   |   |   |   |   |
| 2. B21 machine cells |   |   |   |   |   |   |
| All five use 192.168.1.0/24 inside and cannot be changed. Each cell's little router is replaced by one IE-210 doing one-to-one address translation on its uplink port. MES then reaches every device directly and the Windows 7 PCs come out. |   |   |   |   |   |   |
| Cell | Machine | Devices | Plus 30%, plus gateway | Limit per switch | MES sees it as | Detail |
| Cell 1 | Grob 5-axis, landing gear | 18 | 25 | 128 | 10.41.151.N | VLAN 2901. 192.168.1.N becomes 10.41.151.N, same last number. |
| Cell 2 | Grob 5-axis, landing gear | 22 | 30 | 128 | 10.41.152.N | VLAN 2902. 192.168.1.N becomes 10.41.152.N, same last number. |
| Cell 3 | Mazak turn-mill, rings | 14 | 20 | 128 | 10.41.153.N | VLAN 2903. 192.168.1.N becomes 10.41.153.N, same last number. |
| Cell 4 | Deburr robots | 27 | 37 | 128 | 10.41.154.N | VLAN 2904. 192.168.1.N becomes 10.41.154.N, same last number. |
| Cell 5 | Hermle + pallet pool | 19 | 26 | 128 | 10.41.155.N | VLAN 2905. 192.168.1.N becomes 10.41.155.N, same last number. |
| • The outside gateway 10.41.15x.254 is translated to whatever address the little router has inside today, so nothing inside the cell is changed. Read that address off each router first, and check nothing inside uses .254. If a device has no gateway set, the MES server also needs a translated inside … |   |   |   |   |   |   |
| • Jerry to list each device's 192.168.1 address before cutover. Cell 4 has no project file, so scan it. |   |   |   |   |   |   |
| 3. Furnace recorders: 46 in B16, 4 in B3, one server in B1 |   |   |   |   |   |   |
| Each recorder believes the whole site is one local network: mask 255.255.0.0 and no gateway. So it calls for its server, 10.2.1.40, as if it were next door. Changing that means a system accuracy test on the furnace. |   |   |   |   |   |   |
| Step | What happens | When |   |   |   | Detail |
| Move | Recorder and server cables go to the new building switches. No setting changes. | Holiday shutdown, Dec 24 to Jan 3 |   |   |   | All three buildings in one window: B16, B3 and the server in B1. Each recorder buffers for four hours, so keep every move under that. The old network must not be answering for these addresses afterward. |
| Hold | The switch in B16 answers for 10.2.1.40 (proxy ARP) and routes to B1. The B1 switch answers for the recorders on the way back. Subnets are cut to fit: 10.2.16.0/26, 10.2.16.128/29, 10.2.1.32/28. | From the move to April 2027 |   |   |   | The server's block is a /28 because .40 is the network address of any smaller one. Bench-test this with one spare recorder, or a PC set the same way, before the holiday. |
| Server first | Add a second network port on PYROSRV in VLAN 2015, with a new address and a gateway. Keep 10.2.1.40 alive on the first port. | After Nov 20, Dana sets the date |   |   |   | Recorders on new addresses cannot reach a server that has no gateway. One requalification for the server. |
| Furnace by furnace | New address, mask, gateway and server address together, one accuracy test each. VLANs 2163 and 2033. | January to end of April 2027 |   |   |   | 15 tagged furnaces and tanks in B16 and 4 lab units. Dana can do a few a week. |
| Close out | Remove 10.2.1.40 and VLANs 2164, 2034, 2014. Retire 10.2.0.0/16 in IPAM. | After the last one |   |   |   | IPAM must not hand out 10.2 space before this, even though the old core is gone. |
| • PCs that read PYROSRV: the server has no gateway, so once office PCs have 10.41 addresses they cannot open it until the second server address exists. Dana to say who needs it between January and then. A viewing PC can keep a 10.2.1.32/28 address in VLAN 2014. |   |   |   |   |   |   |

… (3 more sheets in the original file: Why this layout, Optics and ports, Dates and assumptions)

## Cleveland\_Works\_Network\_Drawings.pdf

[Open the file](output/Cleveland_Works_Network_Drawings.pdf) · PDF, 23 KB

```
--- page 1 of 2 ---
PROJECT 27-003
excavation Mar 1, 2027
DB-03 cut that day
B1
Main Office
CORE A
B3
Engineering
& Met Lab
Tier C
B7
Die Shop
Tier B
B10
Open-Die Forge
Tier A
B12
35K Press Shop
Tier A
B14
Ring Mill
EXCEPTION: MH-9, B21, B22
see note 3
B16
Heat Treat
Tier A
B18
Billet Storage
& Saw
Tier B
B21
Machining Center
Tier B
B22
NDT &
Inspection
Tier B
B25
Shipping
& Receiving
CORE B
B27
Powerhouse
EXCEPTION
MH-12, EN-27
B30
Maintenance
Garage
Tier C
B33
Truck Gate
Tier C
1
2
3
4
5
6
7
8
9
10
11
12
13
DB-01
DB-02
DB-04
DB-05
DB-06
DB-07
DB-08
DB-09
DB-10
DB-12 full
DB-11 full
DB-13
DB-15
DB-14 collapsed
EN-1N
EN-1S
EN-3
EN-7
EN-10W
EN-10S
EN-12N
EN-12S
EN-14N
EN-14S
EN-16N
EN-16S
EN-18
EN-21
EN-21S
EN-22
EN-25
EN-25N
EN-27
EN-30
EN-33
PB-1, not used
F-101
F-102
F-103
F-101
F-102
F-103
F-105
F-106
F-108
F-109
F-111
F-111
F-112
F-113
F-114
F-115
F-116
F-112
F-117
F-118
F-119
F-108
F-108
F-109
F-120
F-121
F-122
F-120
F-122
F-122
F-120
F-121
F-121
CC-1
CC-1
CC-1
CC-2
CC-2
CC-2
CC-2
CC-1
N
LEGEND
AUGUST PULL  F-120  B10 to B25, 1,837 ft
AUGUST PULL  F-121  B18 to B16, 759 ft
AUGUST PULL  F-122  B1 to B27, 2,145 ft
Existing single-mode cable this design uses
Existing multimode cable this design uses
Duct. Dashed gray: not usable
CC-1
Core-to-core link riding on that cable
Manhole, with its number
Core building
Tier A building that needs a signed exception
Base: U-101 Rev 9. Ducts are diagrammatic, not to scale.
NOTES
1. Pulls are 48-strand OS2, panel to panel, one empty innerduct per section, no splices. Accept at 1.5 dB or
better at 1310 nm. All three done by August 21.
2. Core links: CC-1 runs on F-102 and F-120 (by B10). CC-2 runs on F-122 and F-118 (by B27). They share
nothing outside B1 and B25.
3. B14: once DB-03 is cut, both uplinks go EN-14S, MH-9, B22, DB-07, MH-8, B21. Closing it needs new duct
between MH-3 and MH-4, on the 27-003 drawings by September 30.
4. B27: both uplinks use EN-27 and MH-12. Closing it needs one spring pull over PB-1 to B16.
5. Keep the empty innerducts in EN-1N, DB-01, DB-02 and EN-14N, and the PB-1 tray, for those two fixes.
6. DB-08: pull F-122 in the good duct. Leave the flattened one and F-110 alone. F-110, F-104 and F-107 are
not used by this design.
7. F-104 strands 1,2 are the B14 fire alarm. They are cut with DB-03. Alarm company to be called.
8. PRESS-2 is a by-hand spare. It stays unplugged at B16 unless F-112 is cut.
9. Protect MH-3 and EN-12N during the 27-003 dig. B12-A, B7-B and B1-B run there, and so does the
PRESS-2 spare.
LINKS, CABLES AND STRANDS
In order from the building to the core. F-120, F-121, F-122 are new.
Core to core, 100G
CC-1
B1 > F-102 (3,4) > B10 > F-120 (1,2) > B25
CC-2
B1 > F-122 (1,2) > B27 > F-118 (3,4) > B25
Tier A, 25G
B10-A
B10 > F-102 (5,6) > B1
B10-B
B10 > F-120 (3,4) > B25
B12-A
B12 > F-103 (3,4) > B1
B12-B
B12 > F-116 (5,6) > B21 > F-114 (5,6) > B25
B14-A
B14 > F-115 (3,4) > B22 > F-113 (3,4) > B21 > F-108 (35,36) > B1
B14-B
B14 > F-115 (5,6) > B22 > F-113 (7,8) > B21 > F-114 (7,8) > B25
B16-A
B16 > F-121 (1,2) > B18 > F-106 (23,24) > B1
B16-B
B16 > F-119 (5,6) > B27 > F-118 (5,6) > B25
B27-A
B27 > F-122 (3,4) > B1
B27-B
B27 > F-118 (9,10) > B25
Tier B, 10G
B7-A
B7 > F-101 (5,6) > B1
B7-B
B7 > F-101 (15) > B1 > F-103 (17) > B12 > F-116 (11) > B21 > F-114 (15) >
B25
B18-A
B18 > F-106 (15,16) > B1
B18-B
B18 > F-106 (17) > B1 > F-108 (14) > B21 > F-114 (17) > B25
B21-A
B21 > F-108 (22) > B1
B21-B
B21 > F-114 (13,14) > B25
B22-A
B22 > F-113 (9) > B21 > F-108 (40) > B1
B22-B
B22 > F-117 (3,4) > B25
B25-A
B25 > F-114 (18) > B21 > F-108 (5) > B1
B25-B
Patch cord in B25
Core A building, 10G
B1-A
Patch cord in B1
B1-B
B1 > F-103 (18) > B12 > F-116 (12) > B21 > F-114 (16) > B25
Tier C, 10G
B3-A
B3 > F-105 (3,4) > B1
B30-A
B30 > F-111 (3,4) > B27 > F-122 (5,6) > B1
B33-A
B33 > F-109 (5,6) > B1
35K press line, direct fiber
PRESS-1
B12 > F-112 (7,8) > B16
PRESS-2
B12 > F-103 (13,14) > B1 > F-122 (7,8) > B27 > F-119 (7,8) > B16
-A goes to Core A, -B to Core B. One strand = two-way (BX) optic.
AUGUST PULL ROUTES, WITH SECTION LENGTHS IN FEET
F-120
B10 > EN-10S 170 > MH-7 > DB-06 520 > MH-8 > DB-07 540 > MH-9 > EN-25N
440 > B25
Total 1,670, plus 10% = 1,837 of a 2,500 ft reel
F-121
B18 > EN-18 130 > MH-6 > DB-05 440 > MH-7 > EN-16N 120 > B16
Total 690, plus 10% = 759 of a 2,500 ft reel
F-122
B1 > EN-1S 280 > MH-5 > DB-13 470 > MH-10 > DB-08 490 > MH-11 > DB-09
590 > MH-12 > EN-27 120 > B27
Total 1,950, plus 10% = 2,145 of a 2,500 ft reel
INNERDUCT LEFT AFTER THE PULLS
None: DB-05, DB-06, DB-07, DB-08, DB-09, DB-11, DB-12, DB-13, EN-1S, EN-10S,
EN-16N, EN-18, EN-25N, EN-27
One: DB-01, DB-02, DB-04, DB-10, DB-15, EN-1N, EN-3, EN-7, EN-10W, EN-12N,
EN-12S, EN-14N, EN-14S, EN-16S, EN-21, EN-21S, EN-22, EN-25, EN-30, EN-33, PB-1
WHAT RUNS IN EACH DUCT
DB-01
CC-1, B10-A, B12-A, B7-A, B7-B, B1-B, PRESS-2
DB-02
B12-A, B7-B, B1-B, PRESS-2
DB-04
B14-A, B16-A, B18-A, B18-B, B21-A, B22-A, B25-A
DB-05
B14-A, B16-A, B18-B, B21-A, B22-A, B25-A
DB-06
CC-1, B10-B, B14-A, B18-B, B21-A, B22-A, B25-A, PRESS-1
DB-07
CC-1, B10-B, B14-A, B14-B, B22-A
DB-08
CC-2, B27-A, B30-A, PRESS-2
DB-09
CC-2, B27-A, B30-A, PRESS-2
DB-10
CC-2, B16-B, B27-B
DB-13
CC-2, B27-A, B30-A, B33-A, PRESS-2
KINGSBURY RUN FORGE COMPANY
Cleveland Works, Cleveland, Ohio
SITE LINKS AND AUGUST 2026 FIBER PULLS
DRAWING
N-1
For review 07/23/2026
Sheet 1 of 2

--- page 2 of 2 ---
CLEVELAND WORKS LOGICAL NETWORK
Every uplink is routed and carries all three groups, each in its own routing table (VRF). Tags on every uplink: 10 Office IT, 20 Plant floor, 30 Building systems.
CORE A
B1, room 1-B04, feeder F-1.  C-7032.  Management 10.41.184.61
WAN A: first carrier, clev-wan-01
eBGP, Office IT group. Sends 10.41.128.0/18 only. Preferred.
Wireless controller (normal home)
Handhelds 10.41.128.0/23  Tablets 10.41.140.128/25
Hand-off reserved for Security
10.41.188.0 to .47, one /28 per group. Not designed here.
Old core, until the last building moves
10.2.0.0/16. One /31 per group, B1 only.
CORE B
B25, room 25-01, feeder F-3.  C-7032.  Management 10.41.184.62
WAN B: second carrier
eBGP, Office IT group. Sends 10.41.128.0/18 only. Backup.
Wireless controller (fallback)
Handhelds 10.41.134.0/23  Tablets 10.41.144.0/25
Hand-off reserved for Security
10.41.188.48 to .95, one /28 per group. Not designed here.
MES second half
On the B25 building switch, VLAN 2255
CC-1  100G  /31 ending .0, .1
CC-2  100G  /31 ending .2, .3
B1-A
10G
.44 / .45
B1-B
10G
.46 / .47
B1
Main Office
holds Core A
OFFICE IT
1011 PCs
10.41.160.0/23
1012 Phones
10.41.162.0/23
1013 Mgmt, APs
10.41.168.0/26
1015 Servers
10.41.164.0/25
1016 Wi-Fi
10.41.164.128/25
PLANT FLOOR
2015 MES, servers
10.41.140.0/25
2014 old address
10.2.1.32/28
BUILDING SYS.
3011 Cameras, doors
10.41.176.128/26
3012 HVAC, meters
10.41.176.192/26
3015 Servers
10.41.178.192/27
B3-A
10G
.48 / .49
none (Tier C)
B3
Eng. & Met Lab
Tier C
OFFICE IT
1031 PCs
10.41.165.0/25
1032 Phones
10.41.165.128/25
1033 Mgmt, APs
10.41.171.64/27
PLANT FLOOR
2031 Terminals
10.41.144.128/26
2032 Controls
10.41.147.0/27
2033 Recorders
10.41.147.32/27
2034 old address
10.2.16.128/29
BUILDING SYS.
3031 Cameras, doors
10.41.178.224/27
3032 HVAC, meters
10.41.179.0/27
B7-A
10G
.24 / .25
B7-B
10G
.26 / .27
B7
Die Shop
Tier B
OFFICE IT
1071 PCs
10.41.168.64/26
1072 Phones
10.41.171.96/27
1073 Mgmt, APs
10.41.171.128/27
PLANT FLOOR
2071 Terminals
10.41.144.192/26
2072 Controls
10.41.145.0/26
BUILDING SYS.
3071 Cameras, doors
10.41.179.32/27
3072 HVAC, meters
10.41.179.64/27
B10-A
25G
.4 / .5
B10-B
25G
.6 / .7
B10
Open-Die Forge
Tier A
OFFICE IT
1101 PCs
10.41.171.160/27
1102 Phones
10.41.171.192/27
1103 Mgmt, APs
10.41.168.128/26
PLANT FLOOR
2101 Terminals
10.41.145.64/26
2102 Controls
10.41.136.0/24
BUILDING SYS.
3101 Cameras, doors
10.41.179.96/27
3102 HVAC, meters
10.41.179.128/27
B14-A
25G
.12 / .13
B14-B
25G
.14 / .15
B14 *
Ring Mill
Tier A
OFFICE IT
1141 PCs
10.41.172.32/27
1142 Phones
10.41.172.64/27
1143 Mgmt, APs
10.41.166.128/25
PLANT FLOOR
2141 Terminals
10.41.145.128/26
2142 Controls
10.41.132.0/23
BUILDING SYS.
3141 Cameras, doors
10.41.177.128/26
3142 HVAC, meters
10.41.179.160/27
B12-A
25G
.8 / .9
B12-B
25G
.10 / .11
B12
35K Press Shop
Tier A
OFFICE IT
1121 PCs
10.41.171.224/27
1122 Phones
10.41.172.0/27
1123 Mgmt, APs
10.41.166.0/25
PLANT FLOOR
2121 Terminals
10.41.141.0/25
2122 Controls
10.41.130.0/23
BUILDING SYS.
3121 Cameras, doors
10.41.177.0/26
3122 HVAC, meters
10.41.177.64/26
B16-A
25G
.16 / .17
B16-B
25G
.18 / .19
B16
Heat Treat
Tier A
OFFICE IT
1161 PCs
10.41.172.96/27
1162 Phones
10.41.172.128/27
1163 Mgmt, APs
10.41.168.192/26
PLANT FLOOR
2161 Terminals
10.41.145.192/26
2162 Controls
10.41.137.0/24
2163 Recorders
10.41.146.0/26
2164 old address
10.2.16.0/26
BUILDING SYS.
3161 Cameras, doors
10.41.179.192/27
3162 HVAC, meters
10.41.177.192/26
B18-A
10G
.28 / .29
B18-B
10G
.30 / .31
B18
Billet & Saw
Tier B
OFFICE IT
1181 PCs
10.41.172.160/27
1182 Phones
10.41.172.192/27
1183 Mgmt, APs
10.41.169.0/26
PLANT FLOOR
2181 Terminals
10.41.146.64/26
2182 Controls
10.41.141.128/25
BUILDING SYS.
3181 Cameras, doors
10.41.179.224/27
3182 HVAC, meters
10.41.180.0/27
B21-A
10G
.32 / .33
B21-B
10G
.34 / .35
B21
Machining Center
Tier B
OFFICE IT
1211 PCs
10.41.169.64/26
1212 Phones
10.41.169.128/26
1213 Mgmt, APs
10.41.169.192/26
PLANT FLOOR
2211 Terminals
10.41.142.0/25
2212 Controls
10.41.138.0/24
2901-2905 Cells 1-5
10.41.151-155.0/24
BUILDING SYS.
3211 Cameras, doors
10.41.178.0/26
3212 HVAC, meters
10.41.178.64/26
B22-A
10G
.36 / .37
B22-B
10G
.38 / .39
B22
NDT & Inspection
Tier B
OFFICE IT
1221 PCs
10.41.170.0/26
1222 Phones
10.41.172.224/27
1223 Mgmt, APs
10.41.173.0/27
PLANT FLOOR
2221 Terminals
10.41.142.128/25
2222 Controls
10.41.146.128/26
BUILDING SYS.
3221 Cameras, doors
10.41.180.32/27
3222 HVAC, meters
10.41.180.64/27
B25-A
10G
.40 / .41
B25-B
10G
.42 / .43
B25
Shipping & Receiving
Tier B
OFFICE IT
1251 PCs
10.41.170.64/26
1252 Phones
10.41.170.128/26
1253 Mgmt, APs
10.41.170.192/26
1255 Servers
10.41.167.0/25
1256 Wi-Fi
10.41.167.128/25
PLANT FLOOR
2251 Terminals
10.41.143.0/25
2252 Controls
10.41.146.192/26
2255 MES, servers
10.41.143.128/25
BUILDING SYS.
3251 Cameras, doors
10.41.178.128/26
3252 HVAC, meters
10.41.180.96/27
3255 Servers
10.41.180.128/27
B27-A
25G
.20 / .21
B27-B
25G
.22 / .23
B27 *
Powerhouse
Tier A
OFFICE IT
1271 PCs
10.41.173.32/27
1272 Phones
10.41.173.64/27
1273 Mgmt, APs
10.41.171.0/26
PLANT FLOOR
2271 Terminals
10.41.147.96/27
2272 Controls
10.41.139.0/24
BUILDING SYS.
3271 Cameras, doors
10.41.180.160/27
3272 HVAC, meters
10.41.176.0/25
B30-A
10G
.50 / .51
none (Tier C)
B30
Maint. Garage
Tier C
OFFICE IT
1301 PCs
10.41.173.96/27
1302 Phones
10.41.173.128/27
1303 Mgmt, APs
10.41.173.160/27
PLANT FLOOR
2301 Terminals
10.41.147.128/27
2302 Controls
10.41.147.160/27
BUILDING SYS.
3301 Cameras, doors
10.41.180.192/27
3302 HVAC, meters
10.41.180.224/27
B33-A
10G
.52 / .53
none (Tier C)
B33
Truck Gate & Scale
Tier C
OFFICE IT
1331 PCs
10.41.173.192/27
1332 Phones
10.41.173.224/27
1333 Mgmt, APs
10.41.174.0/27
PLANT FLOOR
2331 Terminals
10.41.147.192/27
2332 Controls
10.41.147.224/27
BUILDING SYS.
3331 Cameras, doors
10.41.181.0/27
3332 HVAC, meters
10.41.181.32/27
PRESS LINE: VLAN 2912, fiber PRESS-1
IE-210 to IE-210. 10.41.147.64/27
No core, no uplink, no building switch in it
ADDRESSES
• One summary to the WAN: 10.41.128.0/18
• Plant floor 10.41.128.0/19. Office IT 10.41.160.0/20. Building systems
10.41.176.0/21
• Uplink numbers shown under each link (.4 / .5) are the last number of the /31, core
end first. Same in all three groups: 10.41.185.x Office IT, 10.41.186.x Plant floor,
10.41.187.x Building systems.
• Switch management is 10.41.184.(building number). B12 is 10.41.184.12.
• Gateway is the first address in each subnet, on the building switch. Machine cells
use .254.
• VLAN number: group, building, use. 2122 is plant, B12, controls.
• WAN links: A 10.41.185.240/31, B 10.41.185.242/31. Old core: .244/31 in each
group.
ROUTING
• OSPF area 0 in each group, all uplinks and core links. BFD 100 ms x 3.
• Cost: core links 10, 25G uplinks 40, 10G uplinks 100. Both uplinks carry traffic.
Building switches are never a path between cores.
• Groups do not touch on any switch. Traffic between groups goes through the
hand-off at a core, Core A first, Core B if A is down.
• BGP to each WAN router. AS 65002 assumed. No 10.2 route is ever sent by the
new cores.
• 192.168.0.0/16 is never routed.
• MES pair: B1 VLAN 2015 and B25 VLAN 2255. Four paths between them. Needs a
tie-breaker in a third place.
SPECIAL CASES
• Press line: layer 2, B12 and B16 only. Gives up after 24 ms, so nothing that reroutes
can be in its path. MES reads it through one copper cable at B12. PRESS-2 spare
stays unplugged.
• Machine cells: one IE-210 per cell translates 192.168.1.N to 10.41.(150 + cell).N.
Nothing inside the cell changes.
• Furnace recorders (red): keep 10.2 address, /16 mask and no gateway. The building
switch answers for far addresses (proxy ARP on VLANs 2164, 2034, 2014 only). 2163
and 2033 are their later homes, filled by the end of April 2027.
• * B14 and B27 have two uplinks to two cores, but the fiber shares part of its route.
See sheet N-1.
LEGEND
100G core link, routed
25G uplink, Tier A, routed
10G uplink, Tier B and core buildings, routed
10G uplink, Tier C, routed
Direct fiber, layer 2, outside the routed network
Reserved or temporary
KINGSBURY RUN FORGE COMPANY
Cleveland Works, Cleveland, Ohio
LOGICAL NETWORK, GROUPS AND SUBNETS
DRAWING
N-2
For review 07/23/2026
Sheet 2 of 2
```

## Cleveland\_Works\_Network\_Memo.docx

[Open the file](output/Cleveland_Works_Network_Memo.docx) · Word document, 132 KB

**To:** Agnieszka Kennedy and the steering group  
**From:** Ryan Jensen, IT Infrastructure  
**Date:** July 21, 2026, for the July 23 review

On May 9 one switch restarted twice and every production building lost something. After this project the same failure costs three small buildings their network (the lab, the garage and the truck gate) and the forge keeps running. We need four decisions on Thursday:

1.  **Put the second core in B25,** the old dispatch office in Shipping.

2.  **Approve three cable pulls for August,** and with them the choice to protect Open-Die (B10) ahead of the Powerhouse (B27).

3.  **Sign two exceptions,** for the Ring Mill (B14) and the Powerhouse.

4.  **Have Project 27-003 put duct back** after the press foundation dig. The drawings freeze September 30.

#### What we are building

Today everything hangs off one switch in B1. We will have two, called cores, in two buildings on two different power feeders. Each production building gets two fiber links, one to each core. If one core or one link fails, traffic moves to the other in about a second.

Two heavy links tie the cores together and run on opposite sides of the site, so no single dig or fire between them can cut both. That matters because the MES database will run as a matched pair, half at each core. If the halves lose sight of each other, both stop, and every building stops with them.

(picture)

#### Why the second core goes in B25

B21 has the nicest room on site and was the early favorite. It does not work. Since November 2023 it has been on the same power feeder as B1, the one that was down five hours in February, and both cores would go dark together. B22 has space but only one way in for fiber, so one manhole would cut both core links. B25 is on a different feeder, has fiber from two sides, and has room. It does need work: it is full of pallets, and it has no cooling and no battery backup.

#### The hard choice: Open-Die or the Powerhouse

We can pull three cables in August, not four. That is enough to keep the two cores apart and fully protect the 35K Press Shop and Heat Treat, plus **one** of Open-Die or the Powerhouse. We tested every set of three pulls that fits the empty duct, and none does both.

We recommend Open-Die. The group put the Powerhouse first because no air means no forge. That is true of the compressors, but not of their network. On May 9 the Powerhouse had no network for a full shift and never stopped making air; it lost its trend charts and its remote alarm page, and the operator did rounds with a clipboard. Open-Die stopped inside ten minutes with six ingots back in the furnace, and Finance puts its first hour at \$19,000.

The Powerhouse still gets two links to two cores. They share only the last 120 feet of duct and one manhole. One more pull next spring, over the pipe bridge, closes that gap. If you would rather protect the Powerhouse now, the other set of pulls is worked out and it fits. Open-Die then takes the exception, and we need to know on Thursday.

#### What can still take a building down when we are finished

[TABLE]

A fire inside any building still takes down that building. Open-Die, the 35K Press Shop and Heat Treat have no single point outside their walls that takes them off the network.

#### What we need, from whom, by when

| **By**             | **Who**             | **What**                                                                                                                                                                                   |
|--------------------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Thu July 23**    | Steering            | The four decisions on page 1.                                                                                                                                                              |
| **Fri July 24**    | Brittany            | Order the second WAN circuit to **B25**, room 25-01.                                                                                                                                       |
| **Fri Aug 7**      | Dmitri, Shipping    | Pallets out of the B25 room. The cable crew is here August 10 to 21, then gone until spring.                                                                                               |
| **Fri Sept 25**    | Dmitri              | Cooling, battery backup and power working in the B25 room. We cannot start the October cutovers without it.                                                                                |
| **Fri Sept 25**    | Brittany, Charlotte | Brittany: a tie-breaker plan for MES, and the new address block recorded and allowed on the WAN. Charlotte: her firewall design, ready for the first cutover October 10.                   |
| **Wed Sept 30**    | Steering, Dmitri    | New duct between manholes 3 and 4 on the Project 27-003 drawings. After this it is a change order. Without it, the Ring Mill exception is permanent.                                       |
| **Before Dec 24**  | Steering            | More cutover time. Four of 14 buildings fit the October weekends, which leaves ten for the holiday shutdown. One or two more weekends between November 21 and December 20 would ease that. |
| **Before March 1** | Dmitri              | The alarm company moves the Ring Mill fire alarm. Its fiber is in the duct being dug up.                                                                                                   |
| **Spring 2027**    | Steering, Dmitri    | Fund two pulls: Powerhouse over the pipe bridge, and Ring Mill through the new duct.                                                                                                       |

**The audit is safe.** No furnace recorder moves before the Nadcap audit ends November 20. Heat Treat and the Met Lab move over the holiday shutdown with no recorder settings changed. Dana then requalifies them a few a week, through the end of April.
