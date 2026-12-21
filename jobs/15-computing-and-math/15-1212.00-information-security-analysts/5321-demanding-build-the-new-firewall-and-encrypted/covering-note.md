Jamal, all six items are finished.

**Call Olivia today; don't wait for Monday's memo.** The ASA log shows comp-ws7 (10.40.30.77) sent 35.8 GB to 203.0.113.203 between November 14 and December 2. It happens every night between 2:10 and 3:00 AM, and the address isn't in any record. IT-021 says traffic like this is reported the day it is noticed. I recommend unplugging its network cable and leaving it powered on.

**Before Monday's notices go out**
- **Masked addresses:** the Connections sheet has the masked addresses. Walter has to run his swap on it before Isabella sends anything, or clients get addresses that don't work.
- **Key fingerprints:** Walter fills in six yellow cells with the new server key fingerprints. Brazos Valley's notice isn't valid without them.
- **PGP key:** Walter gives Isabella our public PGP key for Sunnybrook's notice.

**What the plan comes down to**
- **Elm Fork:** five connections can't move before the circuit ends on December 31, and the bank is last on January 12. Olivia has to order January ($2,350) by 5:00 PM on Friday, December 11.
- **SFTP:** there are three separate services. Brazos Valley's contract forbids the encryption Northgate needs, and Sunnybrook needs a signed exception, which is ready to sign in the memo.
- **Production floor:** it wasn't in the plan, but it loses its job files when the ASA goes off. I put it on December 17.

**My calls, for someone to check**
- **Lakewood:** I allowed a second address, 198.51.100.140, which they used three times in November. Walter deletes that rule if they haven't confirmed it by December 15.
- **Press 2:** its weekly contact with an unlisted address stays blocked until Production identifies it.
- **Crestline, Harwood and Bluebonnet:** the logs can't show whether their logins will work on mft02. Each has a question or a test file before its first real file.

**What I tested**
- **Firewall rules:** I loaded them on a test machine and replayed the traffic in the ASA log. Everything meant to pass did, and everything else was refused. That machine had nftables 1.0.9 (gw2 has 1.0.6) and no working VPN, so the tunnels are untested.
- **SSH, FTPS and VPN files:** I could not run these here. I checked the SSH settings against each client's logged connections. Walter should run the check commands at the top of the SSH and FTPS files first.
- **Before Tuesday's load:** Walter should take gw2's internet side down now, because it has been live with no rules since December 1. He also has to change the mft02 routes first; the steps are at the top of `nftables.conf`.

Files are in `output/`:
- nftables.conf
- ssh/sftp-standard.conf
- ssh/sftp-bvhp.conf
- ssh/sftp-sunnybrook.conf
- ssh/sftp@.service
- proftpd.conf
- swanctl.conf
- cutover.xlsx
- memo.docx
