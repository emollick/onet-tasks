**SIM-4127: CF-120 air-path transient simulation, release CC-120-07**

| | |
|---|---|
| Organization | Dunmoor Flow Technologies, Fuel Cell Air Systems, Charlotte, NC |
| Requested by | Astrid Greene, Systems Simulation |
| Opened | Wed 14 January 2026 |
| Due | Wed 21 January 2026, 12:00 |
| Priority | 2 - customer review 23 January |

Build a dynamic model of the CF-120 cathode air path (compressor and motor, volumes, stack, back-pressure valve, anode pressure, controller) and use it to settle the calibration we release to Palisade Coach.

1. Correlate the model against R-0611 and E-2207. Report the error by channel and account for any channel that does not match.
2. Simulate the coach installation against PCC-ICD-0093 Rev C. Run CAL_A, CAL_B and CAL_C at both depots, at beginning and end of life, on the Route 9 segment and the 10-100-10 kW step. Report each case against every limit in section 4 and the response times in section 5.
3. Recommend one calibration and one value for each of the four open rates on the "Rates" sheet. State whether Virginia's proposed rates can go out. The tables are frozen. Do not edit them, and do not propose hardware.
4. If a requirement cannot be met, say which one, where, and by how much, in a form Jeanette can send to Isabella Perkins.

Hand over:

- **Model**: source code and parameter file in one .zip, running from a single command without a paid license, with a short readme. It must regenerate the results workbook.
- **Results workbook** (.xlsx): parameters used with their source, correlation, every case in item 2 with the worst value and the time it occurs, and the runs that support the rates you chose.
- **Memo** (.docx, three pages maximum, plots included): addressed to me, copied to Jeanette Baker, Virginia Lawrence and Emeka Kelley. Put the recommendation and the four values first.

I will check numbers in the memo against the workbook. State what the model does not cover. Values without a source will be sent back.

Attachments: 12 files in `inputs/`. The email thread of 12-13 January has the positions taken so far.

A. Greene
