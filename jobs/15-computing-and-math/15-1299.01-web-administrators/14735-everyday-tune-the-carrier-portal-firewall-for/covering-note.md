Stephanie,

The four configuration files and the exclusion register are ready for Jacqueline. At the settings SEC-STD-031 requires for DrayLink (blocking level 2, threshold 5), no legitimate pilot request would be blocked, and all the hostile ones still would be.

| Flagged requests, Nov 30 to Dec 13 | Total | Reach 5 before tuning | Reach 5 after tuning |
|---|---|---|---|
| Legitimate | 867 | 851 | 0 (highest is 3) |
| Hostile | 66 | 66 | 66 |
| Information Security scanner | 33 | 33 | 33 |

**What changed**
- **Engine and level:** the engine is On and the blocking level goes from 1 to 2. Thresholds are unchanged.
- **CRS settings:** PUT, DELETE and `application/edi-x12` are now allowed.
- **Exclusions:** there are twelve new ones. Each excluded rule would have blocked at least one legitimate request on its own. Rules that fired without reaching 5 stay in place.
- **Removed from the staging files:** I took out the engine-off rule for `/tms-legacy/` and the `comment_html` exclusion. Those pages left the application in build 3.9. EXC-DL-001 meets the standard and stays.

**Before Thursday, 10:00 PM**
1. **Check the upload limit.** `SecRequestBodyLimit` is in `mod_security.conf`, which I did not have. The usual default is 12.5 MB, and DrayLink accepts files up to 15 MB. DetectionOnly does not enforce the limit, but blocking does, so a low value would start rejecting large uploads.
2. **Run `httpd -t` on both proxies.** I replayed the pilot requests against these exclusions in a ModSecurity 3 test setup with stand-in CRS rules. I had no httpd with ModSecurity 2.9 and CRS 4.10.
3. **Test a track search** such as `TEMU1234567 (PO #4410000) x`, and confirm 942440 does not fire. The log is inconsistent on EXC-DL-001: it worked for six legitimate searches, yet 942440 was logged for five sqlmap requests to the same field.

**For you and Jacqueline to decide**
- **Should 942131 also come off `notes` on the booking paths?** It misread "temp > 39F" on claims, so I excluded it there only. The same text in a booking note would be blocked, but the pilot has no such case, so the standard gives no basis for a wider exclusion. The freeze means it could not be fixed before January 4.
- **Should your score-logging rule, 90101 in `draylink.conf`, be renumbered?** Section 5.2 gives DrayLink 14200 to 14299. I left it because it is not an exclusion.

The register also lists three settings that differ from the CRS default but are not false positives: the two paranoia levels and the reporting level. The health check count of 112 comes from Jacob's thinned log.

William

Files are in output/:
- crs-setup.conf
- REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf
- RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf
- draylink.conf
- DrayLink_WAF_exclusion_register.xlsx
