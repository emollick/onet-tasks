**From:** Denise Ross, Director of Vendor Oversight, Monon Settlement & Title, Inc.
**To:** Andrew Hunt, Database Architect, White River Title Plant, LLC (andrew.hunt@whiteriverplant.com)
**Cc:** Josiah Hunter; Carl West
**Date:** Friday, December 11, 2026
**Subject:** Schedule C: backup setup script and recovery runbook

Andrew,

Our new agreement starts January 1. Schedule C sets out how your databases must be backed up and recovered, and your present jobs do not meet it. I need the replacement from you in finished form, two files:

1. **WRP-SQL1_backup_setup.sql**. One T-SQL script that sets up everything Schedule C asks for on WRP-SQL1 and retires the old backup jobs. It must be ready to run as it stands, apart from passwords, which are supplied when it is run. It must be safe to run a second time. Comment it well enough that a reader can match each part to its clause.

2. **WRP_recovery_runbook.docx**. The runbook described in section 7, covering both events, with the opening table in 7.4. Work the restore times and the space from your own measurements, and show the arithmetic briefly beneath the table.

Carl West, our consulting DBA, will read both line by line before anything is run. Josiah plans to run the script on Sunday, December 20, between 08:00 and 18:00, so December 31 will be the first month-end copy. Please have both files to me by noon on Thursday, December 17.

Please use the two servers, the vault and the licenses you have now. I am not asking for new equipment or for a standby that is kept in step.

Josiah sent me the inventory, backup history, log and change volumes, November restore test, current job script and site notes. They are attached with Schedule C, so that we all work from the same figures. Where a clause gives a number, I expect that number to be met. "Approximately" will not do.

Denise Ross
Monon Settlement & Title, Inc.
