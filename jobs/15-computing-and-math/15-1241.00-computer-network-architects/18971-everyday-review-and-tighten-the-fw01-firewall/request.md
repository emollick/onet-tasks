**MEMO**

**To:** Andre James, Network Architect
**From:** Kelly Hollis, Controller
**Date:** Monday, February 9, 2026
**Re:** February firewall review, FW01

Andre,

The February review is due. The insurer wants the record with our renewal on March 2, and the card self-assessment uses it too.

Abebe pulled everything Sunday morning:

- FW01 config backup
- Policy hit counts, November 10 to February 8
- Traffic summary for the four wide-open policies (41, 1, 2 and 3), same dates
- Outside port scan from February 3
- Services register, confirmed with the owners in January
- NS-04, our firewall standard

Two things to hand over:

1. **The review workbook (.xlsx).** A decision on every policy on the box, plus administrator logins, interface access and VPN accounts, as NS-04 section 3 asks. Then the new policy set, in order, complete enough that I can send it to the insurer as is. Add a tab with the checks Abebe should run before he goes home.
2. **The change script (.txt).** FortiOS commands that take FW01 from Sunday's backup to the new policy set. Abebe pastes it in at the MGMT console, top to bottom. If it goes wrong he restores the backup, so no undo script.

The window is Sunday, February 22, 2:00 to 5:00 a.m. Trucks load from 1:00 a.m. Monday, so scanners, labels, temperature logging and card terminals have to work when he is finished.

The ERP cutover policy has to go this time. The register decides what stays. If you see traffic that isn't in the register, leave it out of the new set and list it in the workbook with the machine and the owner. I'll chase those people before the 22nd.

I need both files by Friday the 13th.

Kelly
