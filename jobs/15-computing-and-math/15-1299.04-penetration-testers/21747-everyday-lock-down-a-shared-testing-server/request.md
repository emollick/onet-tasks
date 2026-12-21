**From:** Virginia Armstrong
**To:** Dylan Ross
**Cc:** Billy Crawford
**Date:** Wednesday, May 13, 2026, 8:05 AM
**Subject:** orl-asmt-02 lockdown package, CHG0084127

Dylan,

orl-asmt-02 has to be down to what we actually use before the PCI segmentation test starts June 8. Right now eight people besides Billy have full root on it, it listens on far more than we use, and it has no host firewall. Please build the change package.

I need one zip, CHG0084127_orl-asmt-02.zip, with:

- the config files, laid out as they sit on the host: SSH, sudo, nftables, and whatever else has to change
- apply.sh and rollback.sh for Billy to run
- the change worksheet (.xlsx) in the ISS-214 Appendix B format

The access register says who needs what. I signed it off last Friday, so build to that. ISS-214 is the standard. If the logs show someone doing something the register doesn't cover, the register wins, but mark it on that row of the worksheet so they hear it from you before the change and not after.

Everyone who stays must still be able to do their job on Friday morning, you and Keoni included. I don't want to swap open root for a box nobody can scan from.

Don't run anything on the host. Billy applies it Thursday May 21 at 10 PM. His note covers what Platform needs.

Send it to me by end of day Monday the 18th. I'll attach it to the change for Tuesday's board.

Attached:
- orl-asmt-02_state_2026-05-11.txt
- AR-ASMT02-2026Q2_access_register.xlsx
- ISS-214_rev6.pdf
- Crawford_2026-05-12_platform_side.eml
- sudo, SSH login and flow exports, 90 days to May 10 (.csv)

Virginia
