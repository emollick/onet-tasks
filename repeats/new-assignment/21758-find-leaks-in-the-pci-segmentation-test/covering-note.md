Angela, Ruben: the workbook has the pass/fail grid, the weaknesses and the hits. I added a check of the approved flows and a list of open items.

**Segmentation fails this year.** Of 34 source-to-zone pairs scanned, 25 pass and 9 fail. Eight causes account for all of it:

| ID | Rating | Leak | Firewall and policy |
|---|---|---|---|
| W1 | Critical | Yard 27 cameras to the POS controller, every port | YD27-FG60 15 |
| W2 | High | HQ users to Yard 27 POS controller and registers | YD27-FG60 6 and PIT-FG01 41 |
| W3 | High | Vendor VPN to the PCI jump host, around the MFA portal | PIT-FG01 72 |
| W4 | High | Dev/test to the card transaction database | PIT-FG01 88 |
| W5 | High | All general servers to the payment app over SSH | PIT-FG01 47 |
| W6 | High | Yard 14 office to the POS controller file share | YD14-FG60 7 |
| W7 | Medium | General servers and dev/test to the log database | PIT-FG01 55 |
| W8 | Low | HQ to the retired token console port, nothing listening | PIT-FG01 35 |

W1 is High on its own and Critical when strung together. The rules let vendors reach the camera recorder, Emeka got root on it with the factory password, and from there he reached the POS controller. He did that from inside the yard; the vendor-to-recorder step comes from the rules and was not tested.

**Ruben:** The changes edit or delete individual policies and leave every shared group alone. I checked your exported rules before and after the changes, and every active approved flow still gets through. That is a paper check, so Emeka's rerun has to confirm it.

**Needed from you**
1. **Can W1 go in before Sunday?** I recommend an emergency change. It deletes one rule, and no approved flow uses it.
2. **Who tells Malia Harvey about W6?** The fix stops Yard 14's promo sign file copy, which isn't an approved flow. She needs to know before Sunday.

**Angela, before 10/5**
- **Other yards:** Both sampled yards had drifted from the standard build, each in its own way. The other 29 are unchecked.
- **Not covered:** Yard 27 register 4 was powered off for every scan, so it needs one after the 9/22 replacement. Neither yard was scanned from the other.
- **Rerun:** PCI DSS also requires a retest after segmentation changes. I suggest repeating all 20 valid runs, about 2.3 hours of scanning, so the assessors get one clean grid.

The workbook is `output/PCI-SEG-2026_results.xlsx`.
