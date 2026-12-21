Jean, the H2 workbook is ready for Kyle, dated Monday the 14th. Segmentation did not hold: 12 of the 24 segment pairs passed and 12 failed. There are six weaknesses, all from firewall rules or the objects they use.

| ID | Severity | Who gets in | Why | Fix by |
|---|---|---|---|---|
| SEG-26H2-01 | Critical | Venue VPN to the database on pay-db-02 | pay-db-02 was added to the settlement reports group | Dec 21 |
| SEG-26H2-02 | Critical | Dev to SSH on all seven app and database hosts, plus tok-svc-01 on 8080 | The load test lab object covers far more than the lab | Dec 21 |
| SEG-26H2-03 | High | Facilities to all three card segments on HTTPS | The camera rule allows any destination, above the block rule | Jan 13 |
| SEG-26H2-04 | Medium | Any management address to SSH on the same seven hosts | R101 and R102 were widened for the jump-02 build and never put back | Feb 12 |
| SEG-26H2-05 | Medium | One finance desktop, fin-ws-07, to pay-app-02 | Temporary rule R130 expired October 31 and is still on | Feb 12 |
| SEG-26H2-06 | Low | Phones to all three card segments; nothing answers as open | The softphone rule covers every internal network | Mar 14 |

**June's two:** the guest wireless fix held. The management SSH one came back on October 14 and is now SEG-26H2-04.

**Tyler:**
- Each change gives the rule, what it says now and what it should say. For R131 and R133 you edit the object, not the rule.
- I checked the changes against the exported rules. Cameras, softphones, dev's lab and settlement reports all stay allowed, and only the approved connections still get into the card environment.
- Before you take pay-db-02 out of the reports group, please check with J. Hawkins that no venue report connects to it directly. The files don't show that.

**Jean, before it goes to Kyle:**
- **Terminal poi-09:** it was out for repair during the test and went back into use on December 8, so it is untested. It needs testing from all eight segments at the retest.
- **Load test lab (vlan 96):** it isn't in your scope register and wasn't tested as a source. No rule lets it into the card environment, but the register needs an entry.
- **Testing after changes:** Kyle may ask about this. Six firewall changes between August and October caused these weaknesses, and I found no segmentation test after any of them.
- **Tester line:** it says Ruben ran the tests and the results were worked up from his files. Add a name for the write-up if Kyle needs one.

I added one row to the June layout, "Not covered" on the Summary sheet, for poi-09 and the lab. "Fixed by" and "Retest result" are blank.

The workbook is `output/CDE_segmentation_test_2026H2.xlsx`.
