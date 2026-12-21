# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DOR-01\_rev6\_blank.xlsx

[Open the file](inputs/DOR-01_rev6_blank.xlsx) · Excel workbook, 10 KB

**Sheet: DOR-01**

| Tanners Creek Renewable Gas LLC |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Daily Operating Report    Form DOR-01 rev 6 |   |   |   |   |   |   |
| Gas Day |   |   |   |   |   |   |
| Period start (local) |   |   |   |   |   |   |
| Period end (local) |   |   |   |   |   |   |
| Prepared by |   |   |   |   |   |   |
| A. Delivery to LGD, meter M-1 |   |   |   |   |   |   |
| A1 Nominated |   | Dth |   |   |   |   |
| A2 Metered volume |   | Mscf |   |   |   |   |
| A3 Metered energy |   | Dth |   |   |   |   |
| A4 Measurement adjustment |   | Dth |   |   |   |   |
| A5 Adjusted delivery (A3 + A4) |   | Dth |   |   |   |   |
| A6 Variance to nomination |   | Dth |   |   |   |   |
| A7 Variance to nomination |   | % |   |   |   |   |
| A8 Hours delivering |   | h |   |   |   |   |
| B. LFG received, FT-101 |   |   |   |   |   |   |
| B1 Volume |   | Mscf |   |   |   |   |
| B2 Methane, flow-weighted |   | mol % |   |   |   |   |
| B3 Methane energy |   | MMBtu |   |   |   |   |
| C. Plant |   |   |   |   |   |   |
| C1 Membrane feed, FT-201 + FT-202 |   | Mscf |   |   |   |   |
| C2 Product make, FT-401 |   | Mscf |   |   |   |   |
| C3 Methane recovery |   | % |   |   |   |   |
| C4 LFG flared, FT-501 |   | Mscf |   |   |   |   |
| C5 Product flared, FT-502 |   | Mscf |   |   |   |   |
| C6 Station power |   | kWh |   |   |   |   |
| C7 Condensate |   | gal |   |   |   |   |
| D. Run hours |   |   |   |   |   |   |
| D1 B-101 |   | h |   |   |   |   |
| D2 C-201 |   | h |   |   |   |   |
| D3 C-202 |   | h |   |   |   |   |
| D4 C-203 |   | h |   |   |   |   |
| D5 C-401 |   | h |   |   |   |   |
| E. Delivery outages |   |   |   |   |   |   |
| Event | Start (local) | End (local) | Hours | Cause code | Dth not delivered | Cause and evidence |
| E1 Plant availability |   | % |   |   |   |   |
| F. Product quality while delivering |   |   |   |   |   |   |
| Item | Day average | Minimum | Maximum | Limit | Minutes outside | Remarks |
| Heating value, Btu/scf |   |   |   | 950 min |   |   |
| Oxygen, mol % |   |   |   | 0.20 max |   |   |
| Carbon dioxide, mol % |   |   |   | 2.00 max |   |   |
| Nitrogen, mol % |   |   |   | none |   |   |
| Hydrogen sulfide, ppmv |   |   |   | 4.0 max |   |   |
| Moisture, lb/MMscf |   |   |   | 7.0 max |   |   |
| G. Permit parameters |   |   |   |   |   |   |
| TO-301, 3-hour block ending | Average, degF | Remarks |   |   |   |   |
| 1200 |   |   |   |   |   |   |
| 1500 |   |   |   |   |   |   |
| 1800 |   |   |   |   |   |   |
| 2100 |   |   |   |   |   |   |
| 2400 |   |   |   |   |   |   |
| 0300 |   |   |   |   |   |   |
| 0600 |   |   |   |   |   |   |
| 0900 |   |   |   |   |   |   |
| FL-501 minimum while routed |   | degF |   |   |   |   |
| Deviations |   | no. |   |   |   |   |
| Deviation detail and notification |   |   |   |   |   |   |
| H. Equipment condition |   |   |   |   |   |   |
| I. Open items |   |   |   |   |   |   |
| Item |   |   | Owner |   | Due (local) | Status |

**Sheet: Basis**

| DOR-01 rev 6, how each row is figured |   |
|---|---|
| Row | Basis |
| General | One sheet per Gas Day, named by date (MM-DD). Gas Day is the Gas Day of the Interconnect Agreement. All times local prevailing. Whole Dth, Mscf, MMBtu and degF; other rows as formatted. |
| A2, A3 | From LGD electronic flow measurement, as published. |
| A4 | Our estimate of the correction to LGD metered energy, plus or minus, with the basis in the remarks. Zero if none. |
| A6, A7 | A5 less A1; A7 is percent of A1. |
| B2, B3 | Weighted by FT-101. B3 uses 1,012.3 Btu/scf methane, dry, 14.73 psia. |
| B1 | Volume as received from the Authority at the Delivery Point. Note any difference from FT-101 in the remarks. |
| C3 | Methane in product make (FT-401 x AIT-401A) over methane in membrane feed ((FT-201 + FT-202) x AIT-101A). |
| D | From running status, fraction of interval. |
| E, delivery outage | Any period with no delivery to LGD. Start and end at ESV-1. The code follows the initiating cause and holds until delivery resumes. |
| E, Dth not delivered | Hours times the average delivery rate over the last full hour before the event. |
| E1 | (24 - excused hours - plant hours) / (24 - excused hours) x 100. Codes U and S and L are excused. Codes P are plant. |
| F | 5-minute averages while delivering. |
| G | Blocks and averaging per Permit Condition 14. A block is reported on the Gas Day in which it ends. |
| Cause code | Meaning |
| U-1 | Utility power interruption or voltage event. |
| S-1 | Authority LFG non-conforming at the Delivery Point. |
| S-2 | Authority LFG quantity short at the Delivery Point. |
| L-1 | LGD curtailment or shut-in for reasons on the LGD side. |
| P-1 | Plant equipment failure. |
| P-2 | Plant operating or maintenance activity. |
| P-3 | Planned plant outage, agreed with LGD in advance. |

## DOR\_2026-08-12\_filed.xlsx

[Open the file](inputs/DOR_2026-08-12_filed.xlsx) · Excel workbook, 8 KB

**Sheet: 08-12**

| Tanners Creek Renewable Gas LLC |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Daily Operating Report    Form DOR-01 rev 6 |   |   |   |   |   |   |
| Gas Day | 08/12/2026 |   |   |   |   |   |
| Period start (local) | 08/12/2026 1000 |   |   |   |   |   |
| Period end (local) | 08/13/2026 1000 |   |   |   |   |   |
| Prepared by | V. Tidwell |   |   |   |   |   |
| A. Delivery to LGD, meter M-1 |   |   |   |   |   |   |
| A1 Nominated | 1700 | Dth |   |   |   |   |
| A2 Metered volume | 1785 | Mscf |   |   |   |   |
| A3 Metered energy | 1713 | Dth |   |   |   |   |
| A4 Measurement adjustment | 0 | Dth |   |   |   |   |
| A5 Adjusted delivery (A3 + A4) | 1713 | Dth |   |   |   |   |
| A6 Variance to nomination | 13 | Dth |   |   |   |   |
| A7 Variance to nomination | 0.8 | % |   |   |   |   |
| A8 Hours delivering | 24 | h |   |   |   |   |
| B. LFG received, FT-101 |   |   |   |   |   |   |
| B1 Volume | 3309 | Mscf |   |   |   |   |
| B2 Methane, flow-weighted | 54.7 | mol % |   |   |   |   |
| B3 Methane energy | 1833 | MMBtu |   |   |   |   |
| C. Plant |   |   |   |   |   |   |
| C1 Membrane feed, FT-201 + FT-202 | 3309 | Mscf |   |   |   |   |
| C2 Product make, FT-401 | 1793 | Mscf |   |   |   |   |
| C3 Methane recovery | 93.9 | % |   |   |   |   |
| C4 LFG flared, FT-501 | 0 | Mscf |   |   |   |   |
| C5 Product flared, FT-502 | 0 | Mscf |   |   |   |   |
| C6 Station power | 15982 | kWh |   |   |   |   |
| C7 Condensate | 943 | gal |   |   |   |   |
| D. Run hours |   |   |   |   |   |   |
| D1 B-101 | 24 | h |   |   |   |   |
| D2 C-201 | 24 | h |   |   |   |   |
| D3 C-202 | 24 | h |   |   |   |   |
| D4 C-203 | 0 | h | Crankshaft out, LOTO since 07/28 |   |   |   |
| D5 C-401 | 24 | h |   |   |   |   |
| E. Delivery outages |   |   |   |   |   |   |
| Event | Start (local) | End (local) | Hours | Cause code | Dth not delivered | Cause and evidence |
| None |   |   | 0 |   |   |   |
| E1 Plant availability | 100 | % |   |   |   |   |
| F. Product quality while delivering |   |   |   |   |   |   |
| Item | Day average | Minimum | Maximum | Limit | Minutes outside | Remarks |
| Heating value, Btu/scf | 959.7 | 956.9 | 961.4 | 950 min | 0 |   |
| Oxygen, mol % | 0.15 | 0.13 | 0.17 | 0.20 max | 0 |   |
| Carbon dioxide, mol % | 1 | 0.9 | 1.09 | 2.00 max | 0 |   |
| Nitrogen, mol % | 4 | 3.9 | 4.3 | none | 0 |   |
| Hydrogen sulfide, ppmv | 1.4 | 1.2 | 1.7 | 4.0 max | 0 |   |
| Moisture, lb/MMscf | 2.6 | 2.2 | 2.9 | 7.0 max | 0 |   |
| G. Permit parameters |   |   |   |   |   |   |
| TO-301, 3-hour block ending | Average, degF | Remarks |   |   |   |   |
| 1200 | 1545 |   |   |   |   |   |
| 1500 | 1548 |   |   |   |   |   |
| 1800 | 1545 |   |   |   |   |   |
| 2100 | 1546 |   |   |   |   |   |
| 2400 | 1546 |   |   |   |   |   |
| 0300 | 1543 |   |   |   |   |   |
| 0600 | 1545 |   |   |   |   |   |
| 0900 | 1543 |   |   |   |   |   |
| FL-501 minimum while routed | n/a | degF | Nothing routed |   |   |   |
| Deviations | 0 | no. |   |   |   |   |
| Deviation detail and notification | None. |   |   |   |   |   |
| H. Equipment condition |   |   |   |   |   |   |
| C-201 and C-202 running normally, second stage discharge 286 and 282 degF at the 1400 round. C-203 crankshaft at the machine shop. H2S lead vessel outlet 1.5 ppm by tube. |   |   |   |   |   |   |

… (4 more rows in the original file)

## LGD\_M-1\_EFM\_prelim.xlsx

[Open the file](inputs/LGD_M-1_EFM_prelim.xlsx) · Excel workbook, 14 KB

**Sheet: Hourly**

| Lynnhaven Gas Distribution Company - Electronic Flow Measurement |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Station 0417 Tanners Creek RNG Receipt, meter M-1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Preliminary, not closed. Times Central Clock Time, hour beginning. Run 08/16/2026 09:12 |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Hour beg. | Flow min | DP, in. w.c. | Static, psig | Temp, degF | SG | Btu/scf, dry | CO2 % | N2 % | O2 % | Volume, Mscf | Energy, Dth |
| 08/13/2026 | 00:00 | 60 | 17.27 | 251.5 | 86.7 | 0.581 | 959.3 | 0.96 | 4.13 | 0.14 | 74.202 | 71.184 |
| 08/13/2026 | 01:00 | 60 | 17.45 | 251.8 | 86.8 | 0.5804 | 960.7 | 0.95 | 4 | 0.145 | 74.677 | 71.745 |
| 08/13/2026 | 02:00 | 60 | 17.58 | 251.2 | 86.7 | 0.5804 | 960.7 | 0.94 | 4.01 | 0.143 | 74.881 | 71.939 |
| 08/13/2026 | 03:00 | 60 | 17.53 | 251.1 | 86.7 | 0.582 | 958.2 | 1.04 | 4.16 | 0.15 | 74.654 | 71.53 |
| 08/13/2026 | 04:00 | 60 | 17.2 | 252 | 87 | 0.5815 | 959.3 | 1.05 | 4.04 | 0.151 | 74.062 | 71.046 |
| 08/13/2026 | 05:00 | 60 | 17.28 | 251.3 | 87.4 | 0.5811 | 959.7 | 0.99 | 4.06 | 0.148 | 74.149 | 71.157 |
| 08/13/2026 | 06:00 | 60 | 17.24 | 250.4 | 88.1 | 0.5808 | 960.1 | 0.97 | 4.03 | 0.147 | 73.901 | 70.956 |
| 08/13/2026 | 07:00 | 60 | 17.14 | 250.8 | 88.4 | 0.5805 | 960.5 | 0.94 | 4.03 | 0.151 | 73.748 | 70.831 |
| 08/13/2026 | 08:00 | 60 | 17.17 | 251.7 | 88.6 | 0.5814 | 959.2 | 1.01 | 4.09 | 0.149 | 73.87 | 70.855 |
| 08/13/2026 | 09:00 | 60 | 17.42 | 252.3 | 89.1 | 0.582 | 958.1 | 1.03 | 4.18 | 0.145 | 74.411 | 71.29 |
| 08/13/2026 | 10:00 | 60 | 17.37 | 251.6 | 89.2 | 0.5819 | 958.1 | 1.02 | 4.18 | 0.149 | 74.215 | 71.104 |
| 08/13/2026 | 11:00 | 60 | 17.53 | 250.5 | 89.5 | 0.5821 | 958.1 | 1.07 | 4.14 | 0.15 | 74.354 | 71.239 |
| 08/13/2026 | 12:00 | 60 | 17.35 | 251.7 | 89.7 | 0.5818 | 959.1 | 1.08 | 4.02 | 0.146 | 74.146 | 71.115 |
| 08/13/2026 | 13:00 | 60 | 17.06 | 252.9 | 89.8 | 0.5812 | 959.8 | 1.03 | 4.01 | 0.145 | 73.733 | 70.77 |
| 08/13/2026 | 14:00 | 60 | 17.33 | 252.1 | 90.1 | 0.5817 | 959.2 | 1.06 | 4.04 | 0.145 | 74.143 | 71.119 |
| 08/13/2026 | 15:00 | 42 | 17.29 | 252.8 | 89 | 0.581 | 960.3 | 1.02 | 3.97 | 0.147 | 51.992 | 49.927 |
| 08/13/2026 | 16:00 | 0 | 0 | 252.3 | 87.3 |   |   |   |   |   | 0 | 0 |
| 08/13/2026 | 17:00 | 40 | 17.16 | 251.9 | 87.4 | 0.5813 | 959.6 | 1.03 | 4.02 | 0.151 | 49.307 | 47.316 |
| 08/13/2026 | 18:00 | 60 | 17.15 | 252 | 87.3 | 0.5816 | 958.8 | 1.02 | 4.12 | 0.148 | 73.933 | 70.884 |
| 08/13/2026 | 19:00 | 60 | 17.09 | 250.7 | 87.6 | 0.5815 | 959.7 | 1.07 | 3.97 | 0.145 | 73.621 | 70.657 |
| 08/13/2026 | 20:00 | 60 | 16.87 | 251.1 | 87.7 | 0.5814 | 959.9 | 1.07 | 3.96 | 0.145 | 73.182 | 70.244 |
| 08/13/2026 | 21:00 | 60 | 16.98 | 250.6 | 87.3 | 0.5815 | 959.2 | 1.05 | 4.04 | 0.154 | 73.385 | 70.394 |
| 08/13/2026 | 22:00 | 60 | 16.94 | 252.2 | 87.2 | 0.5811 | 960.3 | 1.05 | 3.94 | 0.149 | 73.544 | 70.621 |
| 08/13/2026 | 23:00 | 60 | 16.77 | 252.2 | 86.7 | 0.581 | 960.9 | 1.06 | 3.87 | 0.149 | 73.233 | 70.368 |
| 08/14/2026 | 00:00 | 60 | 16.74 | 252.1 | 86.3 | 0.5813 | 959.7 | 1.03 | 4.02 | 0.152 | 73.143 | 70.193 |
| 08/14/2026 | 01:00 | 60 | 16.95 | 251.6 | 86.4 | 0.581 | 959.9 | 0.99 | 4.03 | 0.15 | 73.537 | 70.59 |
| 08/14/2026 | 02:00 | 60 | 16.79 | 251.7 | 86.4 | 0.5811 | 960.1 | 1.03 | 3.98 | 0.145 | 73.216 | 70.298 |
| 08/14/2026 | 03:00 | 60 | 16.7 | 251.9 | 86.6 | 0.5815 | 959.1 | 1.03 | 4.07 | 0.149 | 72.995 | 70.01 |
| 08/14/2026 | 04:00 | 60 | 16.85 | 251.5 | 87.2 | 0.581 | 960.1 | 1.01 | 4 | 0.146 | 73.268 | 70.344 |
| 08/14/2026 | 05:00 | 60 | 16.68 | 251.6 | 87.5 | 0.5805 | 960.7 | 0.98 | 3.97 | 0.148 | 72.923 | 70.059 |
| 08/14/2026 | 06:00 | 60 | 16.74 | 252.6 | 87.5 | 0.5806 | 961.1 | 1.02 | 3.89 | 0.148 | 73.176 | 70.333 |
| 08/14/2026 | 07:00 | 60 | 16.88 | 251.9 | 88.1 | 0.5815 | 959.2 | 1.04 | 4.05 | 0.149 | 73.294 | 70.306 |
| 08/14/2026 | 08:00 | 60 | 16.8 | 251.4 | 88.2 | 0.582 | 958.1 | 1.04 | 4.18 | 0.144 | 73.016 | 69.955 |
| 08/14/2026 | 09:00 | 60 | 16.75 | 251.9 | 87.9 | 0.5823 | 957.5 | 1.05 | 4.22 | 0.146 | 72.979 | 69.877 |
| 08/14/2026 | 10:00 | 60 | 25.6 | 253 | 88.7 | 0.5821 | 958.4 | 1.08 | 4.1 | 0.147 | 89.718 | 85.984 |
| 08/14/2026 | 11:00 | 60 | 29.6 | 252.9 | 89.2 | 0.5813 | 959.7 | 1.04 | 4 | 0.152 | 97.16 | 93.243 |
| 08/14/2026 | 12:00 | 60 | 29.59 | 252.5 | 89.8 | 0.5812 | 960.1 | 1.04 | 3.97 | 0.153 | 97.042 | 93.166 |
| 08/14/2026 | 13:00 | 60 | 29.58 | 252.4 | 90.1 | 0.5803 | 961.4 | 0.98 | 3.9 | 0.15 | 97.034 | 93.29 |
| 08/14/2026 | 14:00 | 60 | 29.58 | 251.7 | 89.9 | 0.5808 | 960.6 | 1.01 | 3.94 | 0.149 | 87.329 | 83.891 |
| 08/14/2026 | 15:00 | 60 | 29.22 | 252.1 | 89.9 | 0.5811 | 960.5 | 1.06 | 3.91 | 0.151 | 72.569 | 69.705 |
| 08/14/2026 | 16:00 | 60 | 29.17 | 251.3 | 89.8 | 0.5815 | 959.9 | 1.09 | 3.94 | 0.153 | 72.374 | 69.469 |
| 08/14/2026 | 17:00 | 60 | 28.89 | 251.6 | 88.9 | 0.5814 | 959.8 | 1.06 | 3.98 | 0.146 | 72.133 | 69.23 |
| 08/14/2026 | 18:00 | 60 | 28.88 | 252.5 | 88.9 | 0.5814 | 960 | 1.08 | 3.94 | 0.147 | 72.244 | 69.355 |
| 08/14/2026 | 19:00 | 60 | 29.04 | 251.4 | 88.7 | 0.581 | 960.4 | 1.03 | 3.94 | 0.149 | 72.342 | 69.479 |
| 08/14/2026 | 20:00 | 60 | 28.69 | 251.2 | 88.2 | 0.5806 | 960.9 | 0.99 | 3.94 | 0.15 | 71.919 | 69.104 |
| 08/14/2026 | 21:00 | 60 | 28.4 | 251.5 | 87.6 | 0.5814 | 958.7 | 0.99 | 4.16 | 0.147 | 71.589 | 68.634 |
| 08/14/2026 | 22:00 | 60 | 28.35 | 251.7 | 87.7 | 0.5818 | 958.6 | 1.04 | 4.11 | 0.154 | 71.53 | 68.568 |
| 08/14/2026 | 23:00 | 60 | 28.26 | 251.6 | 86.9 | 0.5814 | 959 | 1.01 | 4.1 | 0.153 | 71.466 | 68.538 |
| 08/15/2026 | 00:00 | 60 | 28.35 | 250.9 | 86.6 | 0.5822 | 958.1 | 1.08 | 4.12 | 0.154 | 71.468 | 68.476 |
| 08/15/2026 | 01:00 | 60 | 27.87 | 251.7 | 86.3 | 0.5807 | 960.5 | 0.99 | 3.98 | 0.149 | 71.077 | 68.268 |
| 08/15/2026 | 02:00 | 60 | 28.26 | 251.5 | 86.7 | 0.5805 | 960.6 | 0.96 | 3.99 | 0.154 | 71.525 | 68.71 |
| 08/15/2026 | 03:00 | 60 | 28.1 | 252.3 | 86.6 | 0.5804 | 960.8 | 0.95 | 3.99 | 0.147 | 71.445 | 68.641 |
| 08/15/2026 | 04:00 | 60 | 28.09 | 251.6 | 86.6 | 0.5807 | 960 | 0.96 | 4.06 | 0.148 | 71.315 | 68.464 |
| 08/15/2026 | 05:00 | 60 | 28.31 | 251.6 | 86.7 | 0.5815 | 958.7 | 1 | 4.14 | 0.15 | 71.544 | 68.59 |
| 08/15/2026 | 06:00 | 60 | 28.45 | 252.2 | 87 | 0.5814 | 959.7 | 1.06 | 4 | 0.148 | 71.784 | 68.888 |
| 08/15/2026 | 07:00 | 60 | 28.36 | 251.9 | 87.5 | 0.5815 | 958.9 | 1.02 | 4.11 | 0.147 | 71.585 | 68.645 |

… (25 more rows in the original file)

**Sheet: Configuration**

| Item | Value |
|---|---|
| Calculation | AGA Report No. 3 (2012), flange taps; AGA 8 detail |
| Meter tube ID | 4.026 in. |
| Contract base | 14.73 psia, 60 degF, dry |
| DP transmitter span | 0 to 100 in. w.c. |
| Low-flow cutoff | 0.5 in. w.c. |
| Orifice bore in effect at report run | 1.7500 in. |
| Gas quality source | Online chromatograph and oxygen analyzer, 4 min cycle |

**Sheet: Event log**

| Date | Time (CCT) | Type | Item | Old | New | User |
|---|---|---|---|---|---|---|
| 08/13/2026 | 00:00:04 | System | Clock sync |   |   | SYS |
| 08/13/2026 | 09:00:00 | System | Contract day close |   |   | SYS |
| 08/13/2026 | 15:42:10 | Alarm | Low-flow cutoff active |   |   | SYS |
| 08/13/2026 | 15:43:30 | Event | ESV-1 position | Open | Closed | SYS |
| 08/13/2026 | 16:41:08 | Alarm | CO2 high |   | 2.71 % | SYS |
| 08/13/2026 | 17:04:40 | Clear | CO2 high |   |   | SYS |
| 08/13/2026 | 17:20:02 | Event | ESV-1 position | Closed | Open | SYS |
| 08/13/2026 | 17:20:15 | Clear | Low-flow cutoff active |   |   | SYS |
| 08/14/2026 | 00:00:03 | System | Clock sync |   |   | SYS |
| 08/14/2026 | 09:00:00 | System | Contract day close |   |   | SYS |
| 08/14/2026 | 09:52:17 | Event | Local login |   |   | JCARTER |
| 08/14/2026 | 10:04:31 | Event | Live inputs | Live | Hold last | JCARTER |
| 08/14/2026 | 10:17:20 | Event | Live inputs | Hold last | Live | JCARTER |
| 08/14/2026 | 10:26:44 | Event | DP calibration, 3 point | As found +0.03 % | As left 0.00 % | JCARTER |
| 08/14/2026 | 10:41:09 | Event | Static calibration | As found -0.02 % | No adjustment | JCARTER |
| 08/14/2026 | 10:58:37 | Alarm | Configuration download failed, checksum |   |   | JCARTER |
| 08/14/2026 | 11:09:50 | Event | Local logout |   |   | JCARTER |
| 08/14/2026 | 14:33:02 | Event | Remote login |   |   | MEASDESK2 |
| 08/14/2026 | 14:36:00 | Parameter | Orifice bore, in. | 2.0000 | 1.7500 | MEASDESK2 |
| 08/14/2026 | 14:37:21 | Event | Remote logout |   |   | MEASDESK2 |
| 08/15/2026 | 00:00:04 | System | Clock sync |   |   | SYS |
| 08/15/2026 | 09:00:00 | System | Contract day close |   |   | SYS |
| 08/15/2026 | 11:32:10 | Alarm | O2 high |   | 0.22 % | SYS |
| 08/15/2026 | 11:33:46 | Alarm | Btu low |   | 946.9 | SYS |
| 08/15/2026 | 12:02:40 | Event | ESV-1 position | Open | Closed | SYS |
| 08/15/2026 | 12:02:55 | Alarm | Low-flow cutoff active |   |   | SYS |
| 08/15/2026 | 18:52:12 | Clear | O2 high |   |   | SYS |
| 08/15/2026 | 18:54:20 | Clear | Btu low |   |   | SYS |
| 08/15/2026 | 19:10:05 | Event | ESV-1 position | Closed | Open | SYS |
| 08/15/2026 | 19:10:18 | Clear | Low-flow cutoff active |   |   | SYS |
| 08/16/2026 | 00:00:03 | System | Clock sync |   |   | SYS |
| 08/16/2026 | 09:00:00 | System | Contract day close |   |   | SYS |

## air\_permit\_extract.pdf

[Open the file](inputs/air_permit_extract.pdf) · PDF, 3 KB

```
Registration No. 61874
Page 1
Commonwealth of Virginia
Department of Environmental Quality
Tidewater Regional Office. Office hours 8:00 a.m. to 5:00 p.m., Monday through Friday, except state holidays.
STATIONARY SOURCE PERMIT TO OPERATE (extract, pages 4 to 6 of 11)
Permittee: Tanners Creek Renewable Gas LLC. Facility: Tanners Creek Station, Norfolk. Registration No. 61874.
Effective March 2, 2024.
11. Control of landfill gas. All landfill gas received shall be routed to the treatment system or to the enclosed
flare (FL-501). Landfill gas, product gas and tail gas shall not be vented to the atmosphere uncontrolled.
12. Tail gas. Membrane tail gas shall be routed to the thermal oxidizer (TO-301) whenever the treatment system
is operating.
13. Flare. The combustion chamber temperature of FL-501 shall be at least 1,400 degF, as a three-hour block
average, whenever gas is routed to it.
14. Thermal oxidizer. The combustion chamber temperature of TO-301 shall be at least 1,500 degF, as a
three-hour block average. Blocks begin at midnight local time. Averages shall be computed from all monitoring
data recorded while process gas is routed to the unit. Data recorded while no process gas is routed to the unit
shall not be used.
15. Assist fuel. TO-301 and FL-501 may be fired on pipeline natural gas or on product gas.
16. Monitoring. Temperature shall be measured continuously and recorded at least once every 15 minutes.
Monitors shall be calibrated annually.
17. Records. The permittee shall keep records of the three-hour averages, periods of startup, shutdown and
malfunction, gas volumes to each control device and monitor calibrations, on site, for five years.
21. Notification. The permittee shall notify the Tidewater Regional Office of any malfunction of a control
device, or any period in which a limit in Conditions 13 or 14 is not met, as soon as practicable but no later than
four daytime business hours after discovery, by telephone or electronic mail. A written statement giving the
cause, the duration, the estimated excess emissions and the corrective action shall follow within 14 days of
discovery.
22. Maintenance. The permittee shall maintain control and monitoring equipment in line with good air
pollution control practice, and shall have written operating procedures and trained operators.
```

## gas\_agreements\_station\_extracts.pdf

[Open the file](inputs/gas_agreements_station_extracts.pdf) · PDF, 4 KB

```
Station copy, issue 4
Page 1
Station Copy: Gas Agreements, Operating Extracts
For use at the control room. Full agreements are held by Commercial. Issue 4, January 2025.
Part 1. Interconnect and Receipt Agreement, Lynnhaven Gas Distribution Company (LGD) and Tanners
Creek Renewable Gas LLC (Producer)
1.4 Standards. "Gas Day", "Nomination" and the nomination cycles have the meanings and times given in the
NAESB Wholesale Gas Quadrant Standards in effect on the day.
3.1 Nominations. Producer shall nominate a daily quantity in Dth for each Gas Day on the Timely Cycle.
Producer may revise a nomination on any later cycle.
3.4 Daily tolerance. Deliveries within ten percent of the confirmed nomination are in balance for the Gas Day.
A quantity outside ten percent is charged at the Daily Imbalance Rate unless the variance results from force
majeure or an LGD outage. Deliveries are judged on measured quantities as finally corrected.
5.1 Quality. Gas delivered at meter M-1 shall have a heating value of at least 950 Btu per cubic foot, dry, at
14.73 psia and 60 degF, and shall contain not more than 2.00 mol percent carbon dioxide, 0.20 mol percent
oxygen, 4.0 ppmv hydrogen sulfide and 7.0 lb of water per MMcf.
5.3 Shut-in. LGD will close ESV-1 when gas has been outside 5.1 for 30 consecutive minutes, or at once on
loss of flow. LGD will reopen after the gas has met 5.1 for 15 consecutive minutes. Shut-in under this section is
for the account of Producer.
6.1 Measurement. LGD owns and operates M-1. Its record is the record of deliveries.
6.5 Corrections. If the record is found to be in error, the period and the amount of the error shall be established
from the best evidence available, in this order: by calculation where the cause is known; by the readings of
check measurement equipment; by comparison with deliveries under similar conditions. A request for correction
shall be made in writing and shall give the period, the cause and the estimated quantity. LGD will answer within
ten business days.
6.7 Closing. The month's record closes on the fifth business day of the following month.
Part 2. Landfill Gas Purchase Agreement, Elizabeth River Solid Waste Authority (Authority) and Tanners
Creek Renewable Gas LLC (Company)
2.1 Delivery Point. The Delivery Point is the upstream face of the inlet flange of Company's knockout drum
V-101. Sample tap DP-1 is on the Authority side of the flange. Title, risk and responsibility for the gas and for
all equipment pass at the Delivery Point.
4.1 Quality. Landfill gas at the Delivery Point shall contain at least 50 percent methane and not more than 0.5
percent oxygen, each as an hourly average. Landfill gas outside these limits is Non-Conforming Gas.
4.3 Notice. Company may give a Non-Conforming Gas notice within ten days of the event. The notice shall
include analyses taken at the Delivery Point and the hours affected. If the notice is well founded, the Authority
shall credit Company for product not delivered. If it is not, Company shall pay the Authority's reasonable cost of
investigation.
5.2 Vacuum. Company shall hold a vacuum of at least 30 inches water column at the Delivery Point. If the
vacuum is below 30 inches for more than 48 consecutive hours the Authority may take the gas to its own flare,
for as long as it judges necessary, without liability to Company.
5.5 Wellfield. The Authority alone adjusts wells. It will consider Company's requests in good faith.
7.2 Quantity. Company shall pay for methane energy received at the Delivery Point, measured at FT-101 and
AIT-101.
```

## historian\_export\_0813-0816.csv

[Open the file](inputs/historian_export_0813-0816.csv) · CSV table, 223 KB

| Historian trend export | Tanners Creek Station | interval 5 min | time-weighted average | stamp = start of interval |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Timestamp (EST) | JT-001 | TT-001 | PT-101 | FT-101 | AIT-101A | AIT-101B | AIT-101C | AIT-101D | ZS-101 | ZS-201 | ZS-202 | ZS-203 | ZS-401 | FT-201 | FT-202 |
| 08/13/2026 00:00 | 664 | 77.0 | -42.3 | 2295 | 54.68 | 42.79 | 0.19 | 2.34 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1144 | 1151 |
| 08/13/2026 00:05 | 665 | 76.7 | -42.4 | 2293 | 54.63 | 42.82 | 0.19 | 2.36 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1147 |
| 08/13/2026 00:10 | 664 | 76.8 | -42.3 | 2295 | 54.66 | 42.81 | 0.18 | 2.36 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1144 | 1151 |
| 08/13/2026 00:15 | 665 | 76.6 | -41.9 | 2293 | 54.68 | 42.77 | 0.18 | 2.37 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1147 |
| 08/13/2026 00:20 | 665 | 76.4 | -41.7 | 2295 | 54.73 | 42.67 | 0.19 | 2.41 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1149 | 1146 |
| 08/13/2026 00:25 | 666 | 76.4 | -41.8 | 2299 | 54.79 | 42.64 | 0.19 | 2.38 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1150 | 1149 |
| 08/13/2026 00:30 | 663 | 76.2 | -41.9 | 2297 | 54.77 | 42.66 | 0.19 | 2.38 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1150 |
| 08/13/2026 00:35 | 662 | 76.3 | -41.6 | 2289 | 54.76 | 42.69 | 0.19 | 2.36 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1142 | 1148 |
| 08/13/2026 00:40 | 663 | 76.5 | -42.0 | 2287 | 54.79 | 42.71 | 0.19 | 2.32 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1136 | 1151 |
| 08/13/2026 00:45 | 663 | 76.4 | -42.0 | 2287 | 54.82 | 42.71 | 0.19 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1136 | 1152 |
| 08/13/2026 00:50 | 664 | 76.4 | -42.0 | 2285 | 54.80 | 42.73 | 0.19 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1134 | 1151 |
| 08/13/2026 00:55 | 666 | 76.4 | -41.9 | 2287 | 54.79 | 42.74 | 0.19 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1139 | 1148 |
| 08/13/2026 01:00 | 665 | 76.4 | -42.3 | 2291 | 54.76 | 42.77 | 0.20 | 2.27 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1142 | 1149 |
| 08/13/2026 01:05 | 665 | 76.5 | -42.4 | 2287 | 54.79 | 42.73 | 0.20 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1138 | 1148 |
| 08/13/2026 01:10 | 666 | 76.5 | -42.5 | 2287 | 54.81 | 42.70 | 0.20 | 2.29 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1139 | 1148 |
| 08/13/2026 01:15 | 667 | 76.6 | -42.5 | 2296 | 54.82 | 42.70 | 0.20 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1145 | 1151 |
| 08/13/2026 01:20 | 666 | 76.2 | -42.4 | 2301 | 54.85 | 42.66 | 0.21 | 2.29 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1144 | 1157 |
| 08/13/2026 01:25 | 666 | 76.2 | -42.2 | 2300 | 54.85 | 42.66 | 0.20 | 2.29 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1141 | 1159 |
| 08/13/2026 01:30 | 665 | 76.4 | -42.3 | 2305 | 54.84 | 42.69 | 0.19 | 2.27 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1142 | 1162 |
| 08/13/2026 01:35 | 666 | 76.4 | -42.0 | 2307 | 54.85 | 42.67 | 0.19 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1160 |
| 08/13/2026 01:40 | 667 | 76.4 | -42.1 | 2306 | 54.91 | 42.63 | 0.20 | 2.26 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1160 |
| 08/13/2026 01:45 | 665 | 76.2 | -42.2 | 2307 | 54.96 | 42.57 | 0.19 | 2.27 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1160 |
| 08/13/2026 01:50 | 663 | 76.4 | -42.1 | 2307 | 54.96 | 42.56 | 0.20 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1151 | 1156 |
| 08/13/2026 01:55 | 666 | 76.5 | -42.0 | 2307 | 54.98 | 42.55 | 0.19 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1153 | 1154 |
| 08/13/2026 02:00 | 669 | 76.4 | -41.9 | 2303 | 55.04 | 42.48 | 0.19 | 2.29 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1156 |
| 08/13/2026 02:05 | 670 | 76.4 | -42.0 | 2305 | 55.03 | 42.48 | 0.19 | 2.30 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1158 |
| 08/13/2026 02:10 | 671 | 76.2 | -42.2 | 2307 | 55.06 | 42.43 | 0.19 | 2.32 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1160 |
| 08/13/2026 02:15 | 671 | 76.1 | -42.1 | 2303 | 55.03 | 42.50 | 0.19 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1144 | 1159 |
| 08/13/2026 02:20 | 671 | 76.1 | -42.0 | 2302 | 54.94 | 42.60 | 0.19 | 2.26 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1145 | 1157 |
| 08/13/2026 02:25 | 671 | 76.2 | -41.9 | 2309 | 54.90 | 42.67 | 0.19 | 2.24 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1148 | 1161 |
| 08/13/2026 02:30 | 671 | 76.1 | -41.8 | 2302 | 54.94 | 42.61 | 0.20 | 2.24 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1150 | 1152 |
| 08/13/2026 02:35 | 667 | 76.1 | -41.7 | 2300 | 54.93 | 42.57 | 0.20 | 2.29 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1153 |
| 08/13/2026 02:40 | 665 | 76.0 | -41.8 | 2301 | 54.86 | 42.64 | 0.20 | 2.31 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1145 | 1156 |
| 08/13/2026 02:45 | 666 | 76.1 | -42.0 | 2308 | 54.86 | 42.62 | 0.19 | 2.33 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1148 | 1159 |
| 08/13/2026 02:50 | 668 | 76.2 | -41.8 | 2302 | 54.83 | 42.67 | 0.20 | 2.30 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1148 | 1154 |
| 08/13/2026 02:55 | 667 | 76.3 | -41.6 | 2298 | 54.85 | 42.61 | 0.20 | 2.34 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1145 | 1153 |
| 08/13/2026 03:00 | 667 | 76.3 | -41.5 | 2302 | 54.81 | 42.68 | 0.20 | 2.30 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1154 |
| 08/13/2026 03:05 | 666 | 76.3 | -41.5 | 2301 | 54.83 | 42.63 | 0.20 | 2.34 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1154 |
| 08/13/2026 03:10 | 666 | 76.3 | -41.6 | 2305 | 54.88 | 42.56 | 0.20 | 2.36 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1145 | 1159 |
| 08/13/2026 03:15 | 664 | 76.3 | -41.6 | 2303 | 54.83 | 42.61 | 0.21 | 2.36 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1143 | 1160 |
| 08/13/2026 03:20 | 665 | 76.2 | -41.6 | 2297 | 54.88 | 42.54 | 0.21 | 2.37 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1144 | 1153 |
| 08/13/2026 03:25 | 666 | 76.2 | -41.7 | 2295 | 54.86 | 42.54 | 0.20 | 2.39 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1142 | 1152 |
| 08/13/2026 03:30 | 666 | 76.3 | -41.5 | 2299 | 54.80 | 42.58 | 0.20 | 2.42 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1149 | 1150 |
| 08/13/2026 03:35 | 664 | 76.3 | -41.3 | 2298 | 54.71 | 42.69 | 0.20 | 2.40 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1152 |
| 08/13/2026 03:40 | 663 | 76.2 | -41.3 | 2300 | 54.69 | 42.68 | 0.20 | 2.43 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1145 | 1155 |
| 08/13/2026 03:45 | 663 | 76.2 | -41.5 | 2297 | 54.73 | 42.68 | 0.21 | 2.38 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1151 |
| 08/13/2026 03:50 | 664 | 76.5 | -41.7 | 2291 | 54.85 | 42.59 | 0.21 | 2.35 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1144 |
| 08/13/2026 03:55 | 665 | 76.6 | -41.9 | 2285 | 54.78 | 42.66 | 0.22 | 2.34 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1143 | 1142 |
| 08/13/2026 04:00 | 664 | 76.9 | -42.0 | 2281 | CAL | CAL | CAL | CAL | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1141 | 1141 |
| 08/13/2026 04:05 | 663 | 77.2 | -41.8 | 2280 | 54.62 | 42.90 | 0.21 | 2.27 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1139 | 1141 |
| 08/13/2026 04:10 | 665 | 77.2 | -41.7 | 2282 | 54.65 | 42.85 | 0.21 | 2.30 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1138 | 1144 |
| 08/13/2026 04:15 | 666 | 77.2 | -41.5 | 2283 | 54.66 | 42.85 | 0.21 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1140 | 1143 |
| 08/13/2026 04:20 | 664 | 77.3 | -41.7 | 2289 | 54.66 | 42.85 | 0.20 | 2.29 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1143 | 1146 |
| 08/13/2026 04:25 | 663 | 77.4 | -41.9 | 2294 | 54.62 | 42.88 | 0.20 | 2.30 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1147 |
| 08/13/2026 04:30 | 665 | 77.5 | -41.8 | 2302 | 54.65 | 42.86 | 0.20 | 2.29 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1149 | 1153 |
| 08/13/2026 04:35 | 663 | 77.7 | -41.6 | 2303 | 54.63 | 42.91 | 0.20 | 2.26 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1147 | 1155 |
| 08/13/2026 04:40 | 662 | 77.8 | -41.6 | 2300 | 54.68 | 42.85 | 0.19 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1146 | 1154 |
| 08/13/2026 04:45 | 662 | 78.0 | -41.5 | 2293 | 54.74 | 42.79 | 0.20 | 2.28 | 1.00 | 1.00 | 1.00 | 0.00 | 1.00 | 1144 | 1148 |

… (920 more rows and more columns in the original file)

## operator\_log\_0813-0816.pdf

[Open the file](inputs/operator_log_0813-0816.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Tanners Creek Renewable Gas LLC  |  Operator Log
Page 1
Tanners Creek Station - Operator Log
Electronic log, exported 08/16/2026 1018. Entries in local time.
Thursday 08/13/2026, day shift 0600-1800    Operator: V. Tidwell
Time
Entry
0600
Relieved T. Little. C-201, C-202, C-401, B-101 running. Delivering. C-203 LOTO.
0610
Round.
0735
H2S tube, lead vessel outlet, 1.5 ppm. Lag outlet ND.
0820
Crane truck for C-203 crank crate, 25 min at the gate. Escorted.
1005
Round.
1030
AIT-101 span check with bottle (50.0 CH4 / 35.0 CO2 / 0.50 O2). Read 49.9 / 35.1 / 0.50. No adjust.
1130
Greased B-101 outboard, 4 strokes.
1410
Round. C-201 2nd stage discharge 285, C-202 281. 93 outside.
1555
Sky going black to the west. Closed up the C-203 bay.
1642
Lights dipped hard, then came back. B-101, C-201, C-202, C-401 and TO-301 tripped on undervoltage.
PLC held on UPS. ESV-1 went shut.
1651
Flare proven. B-101 back on, LFG to flare.
1702
TO-301 relit on utility gas.
1727
TO-301 over 1500.
1731
C-202 and C-401 loaded, tail gas to TO-301. Product to flare, CO2 still high.
1758
C-201 loaded. Off LFG flare by 1806.
1800
Turned over to T. Little. Told her LGD will open when CO2 has held under 2 for 15 min.
Thursday 08/13 to Friday 08/14, night shift 1800-0600    Operator: T. Little
Time
Entry
1800
On. Round.
1806
All LFG to compressors.
1820
ESV-1 open, delivering.
1845
Called utility trouble line. They logged a voltage dip from lightning on the feeder, nothing on our side.
Ref 26-081377.
2005
Walked the yard after the storm. Water in the C-203 pit, pumped out. No damage.
2205
Round.
0205
Round. Quiet.
0310
AIT-402/403 comms fault about 15 min, cleared by itself.
0430
Swept MCC room. Emptied used oil drum 2 into tote.
0555
Turnover to V. Tidwell.

--- page 2 of 3 ---
Tanners Creek Renewable Gas LLC  |  Operator Log
Page 2
Friday 08/14/2026, day shift 0600-1800    Operator: V. Tidwell
Time
Entry
0600
On. Round.
0745
H2S tube, lead vessel outlet, 1.5 ppm.
0900
Fire extinguisher contractor in, 14 units tagged. Out 1015.
1010
Round. C-201 2nd stage discharge 291.
1045
J. Carter, LGD, on site for M-1. JSA signed.
1105
Plate up into the top chamber. Delivery not interrupted.
1117
New plate down and seated. She went on to the transmitters.
1212
J. Carter signed out.
1405
Round. C-201 2nd stage discharge 300. C-202 is 282. Cooler on C-201 looks furry, pollen and lint. 92
outside.
1515
Hosed C-201 cooler, fan side, until 1600. Dropped a few degrees, then came back by the end of shift.
1620
Entered WO 26-0831, clean C-201 cooler.
1655
Oil added: C-201 1.5 gal, C-202 1 gal.
1750
Turnover to T. Little. I am off until 08/24.
Friday 08/14 to Saturday 08/15, night shift 1800-0600    Operator: T. Little
Time
Entry
1800
On. Round.
2010
Trash pump battery on charger.
2205
Round.
2330
Gate alarm, raccoon. Reset.
0205
Round.
0415
Drained instrument air receiver, trace of water.
0550
Turnover to H. Carr. C-201 2nd stage running 20 over C-202.

--- page 3 of 3 ---
Tanners Creek Renewable Gas LLC  |  Operator Log
Page 3
Saturday 08/15/2026, day shift 0600-1800    Operator: H. Carr
Time
Entry
0600
On. Round.
0800
H2S tube, lead vessel outlet, 2 ppm.
1005
Round.
1130
V-101 trap slow. Condensate backing up in the boot, high level alarm in and out.
1142
Shut the trap inlet valve. Pulled the clean-out. About 2 gal of black sludge and scale. Rodded the leg.
1222
Clean-out back in, trap inlet open. Boot drained down right away. Good job.
1232
AIT-101 oxygen coming up, product oxygen alarm right behind it.
1240
Inlet O2 0.8. Landfill gas has gone bad. Wells are overpulled.
1302
LGD shut us in on O2. Product to flare.
1315
Called E. Webb at the Authority. Told her the wells are pulling air and to choke some back.
1410
Round. 2nd stage on C-201 at 312.
1550
E. Webb called back. Says her gas looks normal on her handheld. Ours is an online analyzer and it was
checked Thursday. Told her to keep trimming.
1620
Put TO-301 assist on product header, HS-303. No sense burning utility gas while product is going to the
flare.
1640
Left R. Sanders a message. Authority gas is off spec, they should be getting a notice from us.
1755
Turnover to T. Little. Still shut in. Outage code S-1.
Saturday 08/15 to Sunday 08/16, night shift 1800-0600    Operator: T. Little
Time
Entry
1800
On. Round. Inlet O2 0.8, no change since noon.
1855
TO-301 at 1478, assist wide open. Under 1500. Low alarm is set at 1450 so it has not come in.
1933
Backed B-101 down, header from -39 to -12 to ease off the wells.
1945
Inlet O2 0.2. Product clearing.
2010
ESV-1 open. Delivering at about 960 scfm.
2022
TO-301 assist back to utility gas.
2050
TO-301 at 1541.
2205
Round.
2240
E. Webb texted, vacuum is falling off in the south wells. Told her we are holding -12 until days decides.
0205
Round.
0330
Rain, light.
0555
Turnover to H. Carr.
Sunday 08/16/2026, day shift 0600-1800    Operator: H. Carr
Time
Entry
0600
On. Round.
0750
Called A. Whitfield about C-201 cooler, wants it done sooner. 2nd stage at 311.
0815
H2S tube, lead vessel outlet, 2 ppm.
0940
C-201 2nd stage high alarm, 315. Acknowledged.
1005
Round. Delivering, header -12.
```

## opsdesk\_mail\_0813-0816.pdf

[Open the file](inputs/opsdesk_mail_0813-0816.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Printed 08/16/2026 10:22
Page 1
Operations Desk mailbox, folder "DOR Aug 13-16", 5 messages
From:
Amanda Rice <arice@tannerscreekgas.com>
To:
Operations Desk <opsdesk@tannerscreekgas.com>
Sent:
Wednesday, August 12, 2026 4:48 PM
Subject:
Out of office
I am out from Thursday 8/13 and back at my desk Tuesday 8/18. No phone where I am going.
Keep the TO-301 and flare trends for me and leave anything environmental in my tray. I will go through it when I get
back. Rosemary has signature authority on the permit while I am gone.
Amanda Rice, Environmental Compliance
From:
Julie Carter <jcarter@lynnhavengas.com>
To:
Operations Desk <opsdesk@tannerscreekgas.com>
Sent:
Friday, August 14, 2026 4:22 PM
Subject:
Station 0417, M-1 work today
Orifice plate at M-1 changed this morning. 2.000 in. out, 1.750 in. in. New plate miked and inspected, edge sharp,
bevel downstream. DP is now sitting near the middle of the span, which is what we were after.
DP and static transmitters checked, as-found errors under 0.05 percent. The flow computer configuration was loaded
from our office and is verified. Nothing open on my side.
Hourly data posts to you on the usual schedule. It stays preliminary until the month closes.
Julie Carter, Measurement, Lynnhaven Gas Distribution
From:
Jennifer Flores <jflores@tannerscreekgas.com>
To:
Operations Desk <opsdesk@tannerscreekgas.com>
Cc:
Rosemary Sanders <rsanders@tannerscreekgas.com>
Sent:
Saturday, August 15, 2026 9:37 PM
Subject:
Landfill gas and the numbers for next week
Rosemary passed on Hector's message. If the Authority's gas put us off for seven hours I want a Non-Conforming Gas
notice in their hands at 9:00 Monday, with a claim for the Dth we did not deliver. I will attach your report to it, so the
outage line has to say what I am going to say.
On nominations, we have been in at 1,700 Dth every day this month and Monday 8/17 is already confirmed at 1,700. I
need a figure for Tuesday 8/18 to put in on the timely cycle Monday. If Monday's own number should move, tell me
that too, and which cycle you want it on.
Friday looks like our best day of the month on the LGD page, 1,759. If we can do that, should I be nominating higher?
Jennifer Flores, Commercial and Scheduling
From:
Ashley Whitfield <awhitfield@tannerscreekgas.com>
To:
Operations Desk <opsdesk@tannerscreekgas.com>
Sent:
Sunday, August 16, 2026 8:26 AM
Subject:
C-201 and C-203
Hector called about the C-201 cooler. The cleaning contractor can do it Wednesday 8/19, 8:00 to 12:00, under WO
26-0831. C-201 has to be down for it. If you want anything else done to the machine, give me the scope now so I can
stage it.
For planning:
Item
On the shelf
Note
C-200 series, stage 1 suction valve
2
Rebuilt June

--- page 2 of 2 ---
Printed 08/16/2026 10:22
Page 2
Item
On the shelf
Note
C-200 series, stage 1 discharge valve
1
C-200 series, stage 2 suction valve
1
New, with gaskets
C-200 series, stage 2 discharge valve
0
On order, due 9/4
HX-201 fan belts
1 set
A valve job on one end of one cylinder takes six hours from isolation to back on line. That counts the nitrogen purge
and the oxygen check before start. I have nobody today. Both mechanics are in Monday and Tuesday 7:00 to 3:30,
then they are on the C-203 crank with the machine shop Wednesday through Friday.
C-203 is still 8/28 at the earliest.
Ashley Whitfield, Maintenance Planning
From:
Emily Webb <ewebb@elizabethriverwaste.org>
To:
Operations Desk <opsdesk@tannerscreekgas.com>
Sent:
Sunday, August 16, 2026 8:58 AM
Subject:
Steamboat Creek header readings, wells trimmed
Here are my GEM readings at tap DP-1, on our side of your inlet flange. The meter was zeroed and gas checked
Saturday at 7:30.
Date
Time
CH4 %
CO2 %
O2 %
Balance %
Vacuum, in. w.c.
08/12
10:20
54.7
42.8
0.2
2.3
-41.2
08/14
09:50
54.6
42.9
0.2
2.3
-40.0
08/15
15:35
54.4
43.1
0.2
2.3
-38.2
08/15
17:10
54.5
43.0
0.2
2.3
-38.1
08/16
08:20
54.4
43.1
0.2
2.3
-11.4
As Hector asked, I closed EW-07, EW-11, EW-14, EW-15, EW-22 and EW-23 half a turn each at about 14:20
Saturday. They are still there. I can have them back in an hour if you call me, I am on site until 16:00 today and from
7:00 tomorrow.
With the header at 12 inches the south side is not under vacuum. Three wells had positive pressure this morning and I
can smell it at the fence. When do I get my vacuum back?
Emily Webb, Landfill Gas Technician, Elizabeth River Solid Waste Authority
```

## plant\_reference.xlsx

[Open the file](inputs/plant_reference.xlsx) · Excel workbook, 8 KB

**Sheet: Tags**

| Tanners Creek Station - historian tag list |   |   |   |   |   |
|---|---|---|---|---|---|
| Rev 11, 03/09/2026. Flows at 60 degF and 14.73 psia, dry. |   |   |   |   |   |
| Tag | Service | Units | Low alarm | High alarm | Trip |
| JT-001 | Station main meter | kW |   |   |   |
| TT-001 | Ambient temperature | degF |   |   |   |
| PT-101 | Inlet header pressure at V-101 outlet | in. w.c. |   |   |   |
| FT-101 | LFG flow, B-101 discharge | scfm |   |   |   |
| AIT-101A | Inlet LFG methane, B-101 discharge | mol % |   |   |   |
| AIT-101B | Inlet LFG carbon dioxide, B-101 discharge | mol % |   |   |   |
| AIT-101C | Inlet LFG oxygen, B-101 discharge | mol % |   | 1.5 | 2.5 |
| AIT-101D | Inlet LFG balance gas, B-101 discharge | mol % |   |   |   |
| ZS-101 | B-101 running | fraction of interval |   |   |   |
| ZS-201 | C-201 running | fraction of interval |   |   |   |
| ZS-202 | C-202 running | fraction of interval |   |   |   |
| ZS-203 | C-203 running | fraction of interval |   |   |   |
| ZS-401 | C-401 running | fraction of interval |   |   |   |
| FT-201 | C-201 net discharge flow | scfm |   |   |   |
| FT-202 | C-202 net discharge flow | scfm |   |   |   |
| PT-200 | Feed compressor suction header | psig |   |   |   |
| TT-200 | Feed compressor suction header | degF |   |   |   |
| PT-211 | C-201 stage 1 discharge | psig |   | 65 | 75 |
| TT-211 | C-201 stage 1 discharge | degF |   | 300 | 325 |
| TT-212 | C-201 stage 2 suction, after intercooler | degF |   | 130 |   |
| TT-213 | C-201 stage 2 discharge | degF |   | 315 | 335 |
| PT-221 | C-202 stage 1 discharge | psig |   | 65 | 75 |
| TT-221 | C-202 stage 1 discharge | degF |   | 300 | 325 |
| TT-222 | C-202 stage 2 suction, after intercooler | degF |   | 130 |   |
| TT-223 | C-202 stage 2 discharge | degF |   | 315 | 335 |
| PT-230 | Feed compressor final discharge header | psig |   |   |   |
| IT-201 | C-201 motor | A |   |   |   |
| IT-202 | C-202 motor | A |   |   |   |
| FT-301 | Membrane tail gas to thermal oxidizer TO-301 | scfm |   |   |   |
| TT-301 | TO-301 combustion chamber | degF | 1450 | 1700 | 1800 |
| FT-303 | TO-301 assist fuel drawn from product header | scfm |   |   |   |
| FT-401 | Product make, C-401 discharge | scfm |   |   |   |
| AIT-401A | Product methane | mol % |   |   |   |
| AIT-401B | Product carbon dioxide | mol % |   | 1.8 |   |
| AIT-401C | Product oxygen | mol % |   | 0.18 |   |
| AIT-401D | Product nitrogen | mol % |   |   |   |
| AIT-401E | Product heating value, dry, 14.73 psia | Btu/scf | 952 |   |   |
| AIT-402 | Product hydrogen sulfide | ppmv |   | 3.5 |   |
| AIT-403 | Product moisture | lb/MMscf |   |   |   |
| FT-501 | LFG to flare FL-501 | scfm |   |   |   |
| FT-502 | Product to flare FL-501 | scfm |   |   |   |
| TT-501 | FL-501 combustion chamber | degF | 1400 | 1800 | 1900 |
| FT-601 | LGD meter M-1 flow, repeated from LGD flow computer | scfm |   |   |   |

**Sheet: Equipment**

| Principal equipment |   |   |
|---|---|---|
| Item | Description | Data |
| V-101 | Inlet knockout drum | 60 in. dia. Upstream flange is the Delivery Point. Condensate leaves by gravity through trap T-101 to the sump. |
| T-101 | V-101 condensate trap | P-trap, open to sump, 60 in. liquid leg, sight glass, 1 in. fill connection with ball valve, service water hose bib adjacent. Clean-out plug at bottom. |
| B-101 | LFG blower | Centrifugal, VFD. Takes suction from V-101, discharges to feed compressor suction header at 3 psig. Normal header vacuum 38 to 42 in. w.c. |
| C-201 | Feed compressor | Two-stage reciprocating, one double-acting cylinder per stage, 300 hp electric, fixed speed. 1,150 scfm at design. One suction and one discharge valve on each end of each cylinder (HE, CE). |
| C-202 | Feed compressor | Same as C-201. |
| C-203 | Feed compressor | Same as C-201. Out of service since 07/28/2026, crankshaft. |
| HX-201/202/203 | Fin-fan coolers | One skid-mounted cooler per compressor: intercooler and aftercooler sections, common fan. |
| M-300 | Membrane skid | Two-stage. Product at about 165 psig, tail gas to TO-301. Removes carbon dioxide and part of the oxygen. Does not remove nitrogen. |
| TO-301 | Thermal oxidizer | Tail gas. Assist burner fuelled from LGD utility gas (normal) or product header; selected at HS-303. |
| C-401 | Product compressor | Single-stage reciprocating, 75 hp, to 255 psig. |
| FL-501 | Enclosed flare | 2,500 scfm LFG. Takes LFG from B-101 discharge and product from PV-402. |
| M-1 | LGD custody meter | Owned and operated by LGD. Dual-chamber orifice fitting, 4.026 in. tube, flow computer, chromatograph, shut-in valve ESV-1. |

## rounds\_0813-0816.xlsx

[Open the file](inputs/rounds_0813-0816.xlsx) · Excel workbook, 17 KB

**Sheet: 13 Aug**

| Operator rounds - Tanners Creek Station - 08/13/2026 (local time) |   |   |   |   |   |
|---|---|---|---|---|---|
| Reading | 0600 | 1000 | 1400 | 1800 | 2200 |
| Initials | VT | VT | VT | TL | TL |
| Ambient, degF | 78 | 87 | 92 | 81 | 80 |
| INLET |   |   |   |   |   |
| V-101 outlet vacuum, in. w.c. (PI-101) | -42 | -42.5 | -42 | -37.5 | -42 |
| T-101 sight glass, in. | 59.5 | 59.5 | 59.5 | 59.5 | 59.5 |
| V-101 DP / drain | ok | ok | ok | ok | ok |
| Condensate totalizer, gal | 62027 | 62183 | 62341 | 62485 | 62641 |
| B-101 hour meter | 48231.4 | 48235.4 | 48239.4 | 48243.3 | 48247.3 |
| B-101 bearing, degF | 143 | 143 | 142 | 141 | 140 |
| B-101 discharge, degF | 92 | 98 | 101 | 95 | 93 |
| C-201 |   |   |   |   |   |
| C-201 hour meter | 31427.2 | 31431.2 | 31435.2 | 31438 | 31442 |
| C-201 suction, psig | 3.1 | 3 | 3.1 | 3 | 3 |
| C-201 suction, degF | 90 | 92 | 93 | 91 | 91 |
| C-201 1st disch, psig | 42 | 42 | 42 | 44 | 45 |
| C-201 1st disch, degF | 252 | 255 | 256 | 257 | 260 |
| C-201 2nd suct, degF | 106 | 109 | 114 | 106 | 107 |
| C-201 2nd disch, psig | 171 | 170 | 170 | 172 | 170 |
| C-201 2nd disch, degF | 278 | 281 | 285 | 278 | 283 |
| C-201 oil, psig | 49 | 48 | 47 | 50 | 48 |
| C-201 oil, degF | 157 | 161 | 160 | 156 | 157 |
| C-201 frame, degF | 146 | 146 | 143 | 147 | 146 |
| C-201 lubricator | ok | ok | ok | ok | ok |
| C-201 IR cap 1st HE-S | 101 | 101 | 101 | 98 | 99 |
| C-201 IR cap 1st CE-S | 98 | 100 | 101 | 100 | 98 |
| C-201 IR cap 1st HE-D | 236 | 236 | 241 | 238 | 242 |
| C-201 IR cap 1st CE-D | 235 | 237 | 239 | 238 | 240 |
| C-201 IR cap 2nd HE-S | 114 | 118 | 124 | 117 | 117 |
| C-201 IR cap 2nd CE-S | 117 | 120 | 124 | 123 | 125 |
| C-201 IR cap 2nd HE-D | 257 | 266 | 264 | 262 | 264 |
| C-201 IR cap 2nd CE-D | 259 | 267 | 267 | 263 | 263 |
| C-202 |   |   |   |   |   |
| C-202 hour meter | 29886.9 | 29890.9 | 29894.9 | 29898.1 | 29902.1 |
| C-202 suction, psig | 3 | 3.1 | 3.1 | 2.9 | 3 |
| C-202 suction, degF | 91 | 92 | 94 | 91 | 91 |
| C-202 1st disch, psig | 42 | 42 | 42 | 43 | 42 |
| C-202 1st disch, degF | 253 | 252 | 254 | 256 | 254 |
| C-202 2nd suct, degF | 106 | 109 | 112 | 106 | 108 |
| C-202 2nd disch, psig | 170 | 171 | 170 | 172 | 170 |
| C-202 2nd disch, degF | 272 | 280 | 285 | 274 | 274 |
| C-202 oil, psig | 49 | 47 | 48 | 48 | 47 |
| C-202 oil, degF | 157 | 159 | 161 | 157 | 157 |
| C-202 frame, degF | 146 | 146 | 146 | 145 | 146 |
| C-202 lubricator | ok | ok | ok | ok | ok |
| C-202 IR cap 1st HE-S | 99 | 101 | 101 | 102 | 99 |
| C-202 IR cap 1st CE-S | 101 | 99 | 100 | 99 | 102 |
| C-202 IR cap 1st HE-D | 238 | 236 | 238 | 235 | 241 |
| C-202 IR cap 1st CE-D | 233 | 233 | 235 | 237 | 237 |
| C-202 IR cap 2nd HE-S | 115 | 121 | 122 | 113 | 116 |
| C-202 IR cap 2nd CE-S | 116 | 122 | 124 | 115 | 117 |
| C-202 IR cap 2nd HE-D | 254 | 260 | 268 | 255 | 255 |
| C-202 IR cap 2nd CE-D | 254 | 264 | 262 | 255 | 256 |
| C-203 |   |   |   |   |   |
| C-203 hour meter | 30190.5 | 30190.5 | 30190.5 | 30190.5 | 30190.5 |
| C-203 status | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 |
| C-401 |   |   |   |   |   |
| C-401 hour meter | 22074.8 | 22078.8 | 22082.8 | 22086 | 22090 |
| C-401 disch, psig | 254 | 253 | 254 | 252 | 253 |

… (12 more rows in the original file)

**Sheet: 14 Aug**

| Operator rounds - Tanners Creek Station - 08/14/2026 (local time) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reading | 0200 | 0600 | 1000 | 1400 | 1800 | 2200 |
| Initials | TL | VT | VT | VT | TL | TL |
| Ambient, degF | 74 | 77 | 86 | 94 | 91 | 83 |
| INLET |   |   |   |   |   |   |
| V-101 outlet vacuum, in. w.c. (PI-101) | -41 | -40.5 | -41 | -40.5 | -40 | -39 |
| T-101 sight glass, in. | 59 | 58.5 | 60 | 59.5 | 59 | 59.5 |
| V-101 DP / drain | ok | ok | ok | ok | ok | ok |
| Condensate totalizer, gal | 62796 | 62951 | 63105 | 63259 | 63412 | 63565 |
| B-101 hour meter | 48251.3 | 48255.3 | 48259.3 | 48263.3 | 48267.3 | 48271.3 |
| B-101 bearing, degF | 142 | 140 | 141 | 142 | 142 | 141 |
| B-101 discharge, degF | 92 | 92 | 97 | 100 | 99 | 97 |
| C-201 |   |   |   |   |   |   |
| C-201 hour meter | 31446 | 31450 | 31454 | 31458 | 31462 | 31466 |
| C-201 suction, psig | 2.9 | 3.1 | 2.9 | 2.8 | 3.1 | 2.9 |
| C-201 suction, degF | 91 | 91 | 93 | 93 | 93 | 92 |
| C-201 1st disch, psig | 45 | 45 | 46 | 46 | 47 | 47 |
| C-201 1st disch, degF | 257 | 259 | 263 | 267 | 266 | 268 |
| C-201 2nd suct, degF | 103 | 107 | 110 | 114 | 115 | 108 |
| C-201 2nd disch, psig | 170 | 169 | 170 | 170 | 170 | 171 |
| C-201 2nd disch, degF | 280 | 284 | 291 | 300 | 299 | 296 |
| C-201 oil, psig | 47 | 48 | 48 | 48 | 48 | 49 |
| C-201 oil, degF | 155 | 156 | 159 | 161 | 161 | 158 |
| C-201 frame, degF | 148 | 145 | 146 | 146 | 145 | 147 |
| C-201 lubricator | ok | ok | ok | ok | ok | ok |
| C-201 IR cap 1st HE-S | 101 | 101 | 101 | 102 | 103 | 102 |
| C-201 IR cap 1st CE-S | 98 | 101 | 101 | 102 | 101 | 98 |
| C-201 IR cap 1st HE-D | 242 | 245 | 251 | 249 | 249 | 250 |
| C-201 IR cap 1st CE-D | 241 | 245 | 246 | 246 | 252 | 249 |
| C-201 IR cap 2nd HE-S | 113 | 115 | 116 | 124 | 124 | 119 |
| C-201 IR cap 2nd CE-S | 126 | 128 | 137 | 144 | 148 | 148 |
| C-201 IR cap 2nd HE-D | 263 | 263 | 271 | 279 | 283 | 277 |
| C-201 IR cap 2nd CE-D | 259 | 261 | 269 | 279 | 281 | 274 |
| C-202 |   |   |   |   |   |   |
| C-202 hour meter | 29906.1 | 29910.1 | 29914.1 | 29918.1 | 29922.1 | 29926.1 |
| C-202 suction, psig | 3 | 3.1 | 3 | 3 | 3.1 | 3 |
| C-202 suction, degF | 91 | 90 | 92 | 93 | 93 | 91 |
| C-202 1st disch, psig | 42 | 43 | 42 | 44 | 42 | 42 |
| C-202 1st disch, degF | 248 | 252 | 256 | 257 | 255 | 255 |
| C-202 2nd suct, degF | 104 | 105 | 110 | 113 | 111 | 109 |
| C-202 2nd disch, psig | 170 | 169 | 171 | 169 | 170 | 171 |
| C-202 2nd disch, degF | 272 | 271 | 278 | 284 | 281 | 275 |
| C-202 oil, psig | 48 | 47 | 47 | 48 | 47 | 49 |
| C-202 oil, degF | 155 | 156 | 157 | 161 | 160 | 156 |
| C-202 frame, degF | 147 | 145 | 145 | 146 | 146 | 145 |
| C-202 lubricator | ok | ok | ok | ok | ok | ok |
| C-202 IR cap 1st HE-S | 98 | 101 | 101 | 102 | 102 | 101 |
| C-202 IR cap 1st CE-S | 98 | 101 | 98 | 102 | 100 | 98 |
| C-202 IR cap 1st HE-D | 232 | 237 | 238 | 238 | 237 | 236 |
| C-202 IR cap 1st CE-D | 233 | 234 | 239 | 237 | 235 | 238 |
| C-202 IR cap 2nd HE-S | 112 | 111 | 118 | 123 | 120 | 116 |
| C-202 IR cap 2nd CE-S | 114 | 113 | 120 | 122 | 119 | 118 |
| C-202 IR cap 2nd HE-D | 253 | 250 | 259 | 264 | 264 | 256 |
| C-202 IR cap 2nd CE-D | 258 | 254 | 261 | 266 | 262 | 258 |
| C-203 |   |   |   |   |   |   |
| C-203 hour meter | 30190.5 | 30190.5 | 30190.5 | 30190.5 | 30190.5 | 30190.5 |
| C-203 status | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 |
| C-401 |   |   |   |   |   |   |
| C-401 hour meter | 22094 | 22098 | 22102 | 22106 | 22110 | 22114 |
| C-401 disch, psig | 254 | 253 | 253 | 254 | 254 | 254 |

… (12 more rows in the original file)

**Sheet: 15 Aug**

| Operator rounds - Tanners Creek Station - 08/15/2026 (local time) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reading | 0200 | 0600 | 1000 | 1400 | 1800 | 2200 |
| Initials | TL | HC | HC | HC | TL | TL |
| Ambient, degF | 78 | 79 | 88 | 94 | 90 | 85 |
| INLET |   |   |   |   |   |   |
| V-101 outlet vacuum, in. w.c. (PI-101) | -39.5 | -39.5 | -39 | -38.5 | -39 | -12.5 |
| T-101 sight glass, in. | 59 | 59.5 | 60 | 13 | 13 | 13 |
| V-101 DP / drain | ok | ok | ok | ok | ok | ok |
| Condensate totalizer, gal | 63717 | 63868 | 64020 | 64170 | 64320 | 64453 |
| B-101 hour meter | 48275.3 | 48279.3 | 48283.3 | 48287.3 | 48291.3 | 48295.3 |
| B-101 bearing, degF | 141 | 142 | 142 | 144 | 143 | 143 |
| B-101 discharge, degF | 91 | 92 | 97 | 98 | 97 | 95 |
| C-201 |   |   |   |   |   |   |
| C-201 hour meter | 31470 | 31474 | 31478 | 31482 | 31486 | 31490 |
| C-201 suction, psig | 3.1 | 2.9 | 3.1 | 2.9 | 3 | 3 |
| C-201 suction, degF | 90 | 90 | 92 | 94 | 92 | 93 |
| C-201 1st disch, psig | 48 | 49 | 49 | 49 | 50 | 51 |
| C-201 1st disch, degF | 266 | 270 | 274 | 275 | 274 | 277 |
| C-201 2nd suct, degF | 105 | 105 | 109 | 115 | 114 | 109 |
| C-201 2nd disch, psig | 171 | 170 | 171 | 171 | 170 | 172 |
| C-201 2nd disch, degF | 293 | 296 | 305 | 312 | 312 | 307 |
| C-201 oil, psig | 47 | 48 | 47 | 48 | 49 | 48 |
| C-201 oil, degF | 155 | 155 | 159 | 161 | 160 | 158 |
| C-201 frame, degF | 147 | 145 | 145 | 147 | 149 | 148 |
| C-201 lubricator | ok | ok | ok | ok | ok | ok |
| C-201 IR cap 1st HE-S | 99 | 100 | 103 | 101 | 102 | 100 |
| C-201 IR cap 1st CE-S | 99 | 101 | 102 | 101 | 100 | 100 |
| C-201 IR cap 1st HE-D | 249 | 252 | 257 | 256 | 259 | 259 |
| C-201 IR cap 1st CE-D | 247 | 249 | 256 | 259 | 257 | 257 |
| C-201 IR cap 2nd HE-S | 114 | 116 | 120 | 125 | 124 | 119 |
| C-201 IR cap 2nd CE-S | 146 | 149 | 154 | 163 | 168 | 164 |
| C-201 IR cap 2nd HE-D | 274 | 274 | 285 | 292 | 291 | 290 |
| C-201 IR cap 2nd CE-D | 274 | 272 | 284 | 287 | 289 | 288 |
| C-202 |   |   |   |   |   |   |
| C-202 hour meter | 29930.1 | 29934.1 | 29938.1 | 29942.1 | 29946.1 | 29950.1 |
| C-202 suction, psig | 3 | 3 | 3 | 3 | 3.1 | 2.9 |
| C-202 suction, degF | 90 | 90 | 93 | 94 | 92 | 93 |
| C-202 1st disch, psig | 43 | 42 | 43 | 42 | 42 | 42 |
| C-202 1st disch, degF | 253 | 254 | 257 | 255 | 255 | 255 |
| C-202 2nd suct, degF | 105 | 106 | 110 | 115 | 112 | 108 |
| C-202 2nd disch, psig | 171 | 170 | 170 | 170 | 170 | 170 |
| C-202 2nd disch, degF | 272 | 273 | 280 | 284 | 282 | 277 |
| C-202 oil, psig | 48 | 48 | 48 | 48 | 49 | 48 |
| C-202 oil, degF | 156 | 155 | 159 | 162 | 160 | 157 |
| C-202 frame, degF | 146 | 147 | 148 | 145 | 147 | 147 |
| C-202 lubricator | ok | ok | ok | ok | ok | ok |
| C-202 IR cap 1st HE-S | 99 | 100 | 102 | 103 | 99 | 105 |
| C-202 IR cap 1st CE-S | 100 | 102 | 101 | 104 | 100 | 99 |
| C-202 IR cap 1st HE-D | 237 | 237 | 239 | 240 | 237 | 241 |
| C-202 IR cap 1st CE-D | 235 | 236 | 236 | 238 | 237 | 237 |
| C-202 IR cap 2nd HE-S | 115 | 114 | 118 | 122 | 123 | 117 |
| C-202 IR cap 2nd CE-S | 115 | 117 | 119 | 125 | 121 | 118 |
| C-202 IR cap 2nd HE-D | 256 | 254 | 262 | 266 | 263 | 259 |
| C-202 IR cap 2nd CE-D | 252 | 255 | 261 | 268 | 262 | 261 |
| C-203 |   |   |   |   |   |   |
| C-203 hour meter | 30190.5 | 30190.5 | 30190.5 | 30190.5 | 30190.5 | 30190.5 |
| C-203 status | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 | LOTO 0728 |
| C-401 |   |   |   |   |   |   |
| C-401 hour meter | 22118 | 22122 | 22126 | 22130 | 22134 | 22138 |
| C-401 disch, psig | 254 | 252 | 253 | 254 | 253 | 252 |

… (12 more rows in the original file)

**Sheet: 16 Aug**

| Operator rounds - Tanners Creek Station - 08/16/2026 (local time) |   |   |   |
|---|---|---|---|
| Reading | 0200 | 0600 | 1000 |
| Initials | TL | HC | HC |
| Ambient, degF | 77 | 78 | 85 |
| INLET |   |   |   |
| V-101 outlet vacuum, in. w.c. (PI-101) | -12.5 | -12 | -12 |
| T-101 sight glass, in. | 13.5 | 12.5 | 13 |
| V-101 DP / drain | ok | ok | ok |
| Condensate totalizer, gal | 64576 | 64699 | 64822 |
| B-101 hour meter | 48299.3 | 48303.3 | 48307.3 |
| B-101 bearing, degF | 142 | 141 | 142 |
| B-101 discharge, degF | 94 | 94 | 96 |
| C-201 |   |   |   |
| C-201 hour meter | 31494 | 31498 | 31502 |
| C-201 suction, psig | 3.1 | 2.9 | 3.1 |
| C-201 suction, degF | 92 | 90 | 93 |
| C-201 1st disch, psig | 51 | 52 | 52 |
| C-201 1st disch, degF | 274 | 279 | 280 |
| C-201 2nd suct, degF | 106 | 107 | 110 |
| C-201 2nd disch, psig | 169 | 171 | 172 |
| C-201 2nd disch, degF | 305 | 307 | 314 |
| C-201 oil, psig | 47 | 48 | 47 |
| C-201 oil, degF | 156 | 156 | 157 |
| C-201 frame, degF | 147 | 148 | 145 |
| C-201 lubricator | ok | ok | ok |
| C-201 IR cap 1st HE-S | 99 | 100 | 103 |
| C-201 IR cap 1st CE-S | 99 | 98 | 100 |
| C-201 IR cap 1st HE-D | 258 | 262 | 262 |
| C-201 IR cap 1st CE-D | 256 | 262 | 264 |
| C-201 IR cap 2nd HE-S | 115 | 117 | 121 |
| C-201 IR cap 2nd CE-S | 163 | 167 | 173 |
| C-201 IR cap 2nd HE-D | 283 | 289 | 295 |
| C-201 IR cap 2nd CE-D | 283 | 285 | 290 |
| C-202 |   |   |   |
| C-202 hour meter | 29954.1 | 29958.1 | 29962.1 |
| C-202 suction, psig | 3.1 | 2.9 | 3 |
| C-202 suction, degF | 91 | 91 | 92 |
| C-202 1st disch, psig | 43 | 42 | 43 |
| C-202 1st disch, degF | 251 | 253 | 252 |
| C-202 2nd suct, degF | 106 | 105 | 110 |
| C-202 2nd disch, psig | 171 | 170 | 169 |
| C-202 2nd disch, degF | 271 | 274 | 277 |
| C-202 oil, psig | 49 | 47 | 49 |
| C-202 oil, degF | 155 | 156 | 158 |
| C-202 frame, degF | 146 | 147 | 146 |
| C-202 lubricator | ok | ok | ok |
| C-202 IR cap 1st HE-S | 97 | 99 | 103 |
| C-202 IR cap 1st CE-S | 99 | 100 | 101 |
| C-202 IR cap 1st HE-D | 236 | 238 | 236 |
| C-202 IR cap 1st CE-D | 233 | 236 | 236 |
| C-202 IR cap 2nd HE-S | 114 | 114 | 116 |
| C-202 IR cap 2nd CE-S | 115 | 114 | 118 |
| C-202 IR cap 2nd HE-D | 254 | 256 | 260 |
| C-202 IR cap 2nd CE-D | 254 | 257 | 260 |
| C-203 |   |   |   |
| C-203 hour meter | 30190.5 | 30190.5 | 30190.5 |
| C-203 status | LOTO 0728 | LOTO 0728 | LOTO 0728 |
| C-401 |   |   |   |
| C-401 hour meter | 22142 | 22146 | 22150 |
| C-401 disch, psig | 253 | 252 | 253 |

… (12 more rows in the original file)
