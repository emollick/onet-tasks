Deborah, the ruleset, the disposition sheet and the two-page cutover note are ready. `nftables.conf` passes `nft -c` with no errors or warnings here, on nftables 1.0.9. Scott's hosts run 1.1.3, so his check this afternoon still counts.

**Act on this today:** Stratfield Dental's old upload script can reach the admin console of our card-data key server from the Internet. The key server was given the retired print server's address in May, and the script connected 64 times in July. The new file closes the path, but it stays open on the ASA until Saturday unless Soo-ah removes it now. I would open an incident.

**The cutover is not safe until three things are done:**
1. **Housatonic Water exception:** their FTP exception ran out on 30 June. I kept the rule, because Sunday's bills depend on it, and marked it to end 19 November. It needs your renewal by Friday.
2. **Missing addresses:** Scott's failover config lacks 203.0.113.12 and .14. Without them the card archive to Harborline fails on Sunday at 05:00, and the pushes to four other receivers fail after that.
3. **FTP modules:** they must load at boot on both hosts, or the water file will not arrive even though the ruleset loads cleanly.

**Traffic I blocked because nothing in the files explains it:**
- Three servers, including a domain controller and the job database, contact the same two Internet addresses every fourth day. Treat this as a possible intrusion until Scott can explain it.
- One composition server contacts an unknown address early on Sundays.
- One Allentown desk reads the job database directly.

If an owner shows a business need by Friday, I will add a rule before the load.

**What I tested:** I sent test connections through the ruleset and replayed the July connection summary. Everything that worked in July still works, except what the note and the sheet list as removed. I could not test real tunnel encryption or failover, so Scott needs a lab run with this file by Thursday.

The disposition sheet covers all 93 access-list entries and 16 NAT statements, plus 71 new rules with reasons. The note has the other decisions, my assumptions and the tests for the night.

Files are in /work/output:
- nftables.conf
- rule-disposition.xlsx
- cutover-note.docx
