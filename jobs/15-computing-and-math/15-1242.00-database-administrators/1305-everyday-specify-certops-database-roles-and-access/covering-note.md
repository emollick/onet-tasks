Tamika, the access specification and the grant script are ready for staging on Friday. I tested the script on a PostgreSQL 16 copy built from your schema dump and role list. All 11 of its checks passed, and a second run changed nothing. I had no access to the real staging server.

Of the 62 people on the feed, 52 get access, one starts later and nine get none, each with the reason shown. There are also six service accounts. No one holds both sides of a section 8 pair, including e1187 with both jobs.

In the workbook, "Start here" links each owner to a tab named for their segment. It shows who gets in, what to confirm, and yellow cells for their answer.

**Before you run it**
- **e1203 can still sign on.** They separated January 9, but the login is still active and can write to AMS. I left it to HR offboarding, as DS-07 says, but it shouldn't wait for go-live.
- **Production changes eight existing logins right away, including for AMS and LMS.** e1118 can't sign on anywhere on the cluster until she returns, e1149 loses CREATEDB, and c0207's expired login reopens. Six logins, e1149 among them, get the standard limit of five connections.
- **Try the desktop client on staging.** On `person`, `item`, `item_option` and `payment`, `SELECT *` is refused for anyone without the restricted set.
- **39 logins need a password from the help desk.** The script's last table lists them.

**Run it again on two dates**
- **February 17:** add `-v as_of=2026-02-17` to create e1291.
- **March 9:** use `-v as_of=2026-03-09` to end e1187's cover and turn e1118 back on. This doesn't happen by itself.

**Questions for owners**
1. **Dmitri:** should only you be able to release scores? Both psychometricians can also do it by editing the release date, because you asked for them to correct the whole segment. I granted that as asked; the fix is on his tab.
2. **Each owner:** is the Compliance Analyst's read access all right? Lars asked for it across ten segments, most of them not his. I granted it.
3. **Curtis and Christina:** does the portal account need everything on the January 16 list? It can delete in all of eligibility and create certificates directly.

The remaining points are on the "Points and dates" tab.

Files are in output/:
- certops_access_specification.xlsx
- certops_access.sql
