Jean, the H2 workbook is finished, dated Monday the 14th, with one name for you to fill in before it goes to Kyle. 12 of the 24 segment pairs failed, against 5 in June. All six weaknesses come from firewall changes made since the June test.

| ID | Severity | Who gets in | Why | Fix by |
|---|---|---|---|---|
| SEG-26H2-01 | Critical | Dev reaches SSH on all seven app and database hosts | R133: the lab's address range was entered too wide | Dec 21 |
| SEG-26H2-02 | Critical | Venue VPN reaches the payment database replica | R131: the replica was added to the reports group | Dec 21 |
| SEG-26H2-03 | High | The cameras' segment (FACILITIES) reaches HTTPS on the payment gateway and terminal controller | R132: allows any destination, above the block rule | Jan 13 |
| SEG-26H2-04 | Medium | All of MGMT reaches SSH on the app and database hosts | R101 and R102: widened for the jump-02 build, never changed back | Feb 12 |
| SEG-26H2-05 | Medium | One finance desktop (fin-ws-07) is allowed to pay-app-02 | R130: temporary access that expired Oct 31 | Feb 12 |
| SEG-26H2-06 | Low | Phones reach every card host tested, but no service answers | R134: destination is the whole internal network | Mar 14 |

**June's two:** the guest wireless fix held. The MGMT one was fixed and passed retest, then an October 14 change (CHG-2334) undid it. It is marked Reopened and tracked as SEG-26H2-04.

**Jean, before it goes to Kyle**
- **Name needed:** on the Summary sheet, the Tester row has "[name to be added]" for who did the analysis.
- **One terminal is untested:** poi-09 was out for repair during the test and went back into service December 8. It needs testing from all eight segments, so please add it to the retest.
- **The load test lab (VLAN 96) isn't in your scope register:** it wasn't tested as a source. No firewall rule lets it into the card environment. I added a "Not covered" row to the Summary for this and poi-09.
- **Kyle may ask about testing after changes:** 11.4.6 also requires a test after segmentation changes. I found no record of one after the August to October changes.

**Tyler, for Wednesday**
- **Exact changes:** these are in "Firewall change needed" on the Weaknesses sheet, as now and change to. I checked them against the rule export: they close all six paths and still allow the cameras, softphones, dev's lab, settlement reports and both jump hosts.
- **Do the two Criticals sooner if you can:** each is a single object edit.
- **Reports:** before you edit the reports group, ask J. Hawkins to confirm no settlement report still connects to pay-db-02.
- **Cameras:** leave R132 where it is and change only its destination zone to `wan`. The August ticket says uploads failed lower down.
- **Logs:** please check R131 and R133 for anyone besides Ruben's laptop (10.99.0.200 and 10.40.60.240) reaching the card hosts. Those paths have been open since October 22 and September 3.

The "Fixed by" and "Retest result" columns are blank.

The workbook is `output/CDE_segmentation_test_2026H2.xlsx`.
