**#certops-cutover** · National Board of Sterile Processing Examiners · Tuesday, January 20, 2026

**Tamika Webb** 9:06 AM
CertOps goes live Monday, February 2. The `certops` database is on pgprod02 (PostgreSQL 16) with all its tables in place and nobody granted anything yet. I need you to set out who gets in, to which segments, and at what level, and write the script that does it.

**Tamika Webb** 9:08 AM
All the segment owners have sent in what they want. Files:
- `certops_access_requests.xlsx`: owner requests, restricted sets, service accounts
- `hr_position_feed_2026-01-16.csv`: everyone in the departments that use CertOps
- `certops_schema.sql`: schema dump from production
- `pgprod02_roles_2026-01-20.csv`: roles on the cluster today. Some of our people are already there for other databases.
- `DS-07_database_access_standard.docx`: our standard

**Ashley Perez** 9:15 AM
One from me that isn't on my form. My accommodations coordinator is on leave until March 9, and e1187 is covering for her. Please give e1187 both jobs until then. She's still taking calls as a rep.

**Tamika Webb** 9:21 AM
Good, do that.

Two things back, please:
1. The access specification as an Excel workbook, with everything DS-07 section 9 lists. The owners will each check their own segment in it, so they need to be able to find it easily.
2. The grant script as one `.sql` file. I'll run it in psql as a superuser, on staging first and then production. Staging is a copy of pgprod02. It has to be safe to run twice, and I'd like some queries at the end that show me the access came out right.

End of day Thursday works. I'll run it on staging Friday morning.
