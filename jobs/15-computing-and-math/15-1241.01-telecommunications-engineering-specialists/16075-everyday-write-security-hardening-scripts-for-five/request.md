# Network and phones meeting, Thursday July 9, 2026

Present: Angela Crawford, Carl Warren (Dispatch), Isabella Burke (Compliance), Hiroshi Myers, Wei Armstrong

- The cyber insurance renewal requires all five network devices to meet NDS-03 rev 4 by July 21. Software upgrades and the account review are finished, so this is configuration only.
- Change window approved: CHG-2026-0147, Saturday July 18, 10 p.m. to 2 a.m. Hiroshi will run it from the jump host in this order: ACC-03, ACC-02, ACC-01, CORE-01, VGW-01.
- Dispatch is staffed all night. Carl wants a call before CORE-01 and VGW-01 are touched, and a radio check and phone test after each of them.
- Carl and billing confirmed nobody needs international or 900 calls.
- Hiroshi captured all five configurations on July 8 and walked every port the same day. The network record is current.
- The monitoring server already has the SNMPv3 user, and both time servers have key 10.

## Action item: Wei, due Tuesday July 14

Write the configuration changes that bring all five devices up to NDS-03, ready for Hiroshi to paste in.

Hand over:

1. Five change scripts, one .txt per device, laid out as in section 8 of the standard.
2. The NDS-03 checklist (.xlsx), filled in for every device and control: what the July 8 capture shows, which ports or lines are affected, and what we expect after the change. Leave the last column for Hiroshi. Isabella sends this to the insurer after the window.

## Files

- Five captures, `ACM-*_2026-07-08.txt`
- `NDS-03_Network_Device_Security_Standard_r4.docx`
- `ACM_network_record.xlsx` (ports, VLANs, trunks, hosts, allowed flows, SIP trunk)
- `NDS-03_checklist_CHG-2026-0147.xlsx`

Angela Crawford
Communications and IT Manager, Alum Creek Mobility
acrawford@alumcreekmobility.com
