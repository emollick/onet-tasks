# WO-2026-0418: AppLocker policy v15

| | |
|---|---|
| **Raised** | Thu 15 Oct 2026, Evelyn Wheeler, IT & Security Manager |
| **Assigned to** | Information Security Analyst |
| **Due** | Mon 19 Oct, noon |
| **Goes live** | Tue 20 Oct, evening window. Randy Kealoha imports it. |

v14 of the workstation policy needs a round of changes. Follow SEC-STD-07.

**Software**
- PASS and JAGS are approved and have no rules yet.
- R and RStudio move to the new releases. The old ones come off every laptop on the 20th.
- WinSCP: Randy's temporary path rule goes. Write the proper rules.
- FileZilla is retired. Take it out.

**Fixes**
- Randy rebuilt the APP-DataMgmt group on 8 Oct, so it has a new SID. Data Management has been blocked ever since.
- Go through the block events for 1 to 14 Oct. Where approved software is being blocked for someone who should have it, fix the rule. Everything else stays blocked.

**People**
- Mason Sanders' contract ended 30 Sept. Remove his access.
- Jin Martinez moved to Data Management on 5 Oct. His PyCharm exception goes.
- Kelly Lynch, Maria Carter and Sean Nelson: see Frances Matthews' email.

Group memberships in AD are already right. This ticket is the policy only.

**Send back**
1. `SEC-AppLocker-Workstations_v15.xml`: the complete policy, ready to import over v14.
2. `AppLocker_Register.xlsx`: brought up to date for v15 (Rules, Exceptions, Block review, Change log).

**Attached**
- SEC-AppLocker-Workstations_v14.xml (current policy)
- AppLocker_Register.xlsx
- SEC-STD-07_Application_Allowlisting.pdf
- AppLocker_Blocks_2026-10-01_to_2026-10-14.csv
- New_Software_FileInfo.csv (Randy's Get-AppLockerFileInformation export for the new releases)
- AD_Extract_2026-10-14.csv
- RE_AppLocker_exceptions_for_October.eml

Evelyn
