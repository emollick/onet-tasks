**From:** Noah Kealoha, Director, Database Engineering
**To:** Layla Howard, Senior Database Architect
**Date:** Friday, December 11, 2026, 8:42 AM
**Subject:** FW: Application outages for database backups

Ms. Howard,

Please see Ms. Hanson's message below. I have agreed to her request.

Please prepare the new weekly backup schedule for all 22 Oracle production databases. It should spread the work over the Allen standbys, the four media servers and the seven nights, so that no application is stopped or held for a backup. The new schedule must comply with revision 6.0 of DBA-STD-014. It will start on the night of Saturday, January 23, 2027.

I would be grateful for two items by noon on Wednesday, December 16, for the Change Advisory Board on Thursday:

1. The schedule workbook (.xlsx), as described in section 6 of the standard.
2. One .zip file with the shell driver, its configuration file, the RMAN command files and the crontab for each of the two control hosts.

The database inventory, RMAN job history, protected windows, throughput test, current scripts and the standard are attached.

Respectfully,
Noah Kealoha
nkealoha@caprockfoodservice.com

---

**From:** Denise Hanson, Vice President, Distribution Center Operations
**To:** Noah Kealoha
**Cc:** Adam Rose
**Date:** Thursday, December 10, 2026, 4:15 PM
**Subject:** Application outages for database backups

Mr. Kealoha,

Every Sunday from midnight to 6:00 AM, order management, warehouse management and the customer portal are held while backups run. The time clocks, the fleet shop system and broker commissions are closed every night for the same reason. Mr. Rose counts 35.5 hours of application outage a week.

Our distribution centers now receive and pick on Sundays, and I can no longer plan around these holds. I request that they end by the close of January.

Sincerely,
Denise Hanson
dhanson@caprockfoodservice.com
