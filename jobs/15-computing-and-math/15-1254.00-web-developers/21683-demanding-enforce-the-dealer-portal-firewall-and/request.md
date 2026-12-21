**WORK ORDER WO-2026-11873**

| | |
|---|---|
| Submitted | Monday, November 16, 2026, 08:12 ET |
| Requested by | Beverly Dean, Director, Digital Platform Engineering |
| Assigned to | Web Platform, edge and front end |
| Property | dealerlane.com (dealer portal) |
| Priority | High |
| Change window | Sunday, November 22, 2026, 02:00–05:00 ET |

**Request**

DealerLane has run its application firewall in detection and its content security policy in report-only since June. The payment card assessor arrives on Monday, December 7. Please prepare the change that puts these protections into enforcement and restores a limit on sign-in attempts. The change must comply with WEB-SEC-014.

The portal must work normally for the Thanksgiving Week Closeout on Tuesday, November 24. A repeat of the March incident is not acceptable.

**Please deliver**

1. A zip archive, laid out so that Network Operations can copy it to both edge nodes and the web team can merge it:
   - the complete replacement nginx site file and any files it includes
   - the complete ModSecurity and Core Rule Set setup files, and both exclusion files
   - every web template and static file that has to change
2. A change memorandum in Word, no more than five pages, addressed to Vernon King for the Change Advisory Board. It should state what will be enforced and when, the effect on legitimate and hostile traffic when the new configuration is applied to the attached records, each firewall exclusion and its reason, exceptions to the standard, residual risks, how the change is verified and reversed, and any decision the Board has to make.

Vernon will present from the memorandum on Thursday, so it has to stand on its own.

**Attached**

- current nginx, ModSecurity and Core Rule Set setup files
- firewall, sign-in and policy report records, November 2–15
- web template export, release 2026.11.1
- Integration Register, and the auction site network and sale calendar workbook
- WEB-SEC-014 version 3.2, and the March post-incident review
- correspondence with Marketing Technology

Client addresses in the records have been replaced one for one by Information Security. Auction site, CDN and internal addresses are unchanged.

The environment cannot be reached from this ticket. Network Operations will run the syntax check on a staging node before the Board meets.

Beverly Dean
Digital Platform Engineering, Crossline Remarketing Group, Indianapolis
