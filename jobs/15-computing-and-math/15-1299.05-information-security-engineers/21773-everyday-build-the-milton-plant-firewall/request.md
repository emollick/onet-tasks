**From:** Silvia Olson <solson@whitedeerstatement.com>
**Date:** Tuesday, November 17, 2026, 8:12 AM
**Subject:** Milton firewall config, need it Friday

Milton's circuit comes up Monday and Sean installs the new FortiGate (wds-mil-fw01) on Tuesday, December 1, 6 to 9 PM. I need the config from you by end of day Friday so I can read it before it goes to change control.

Send me three files:

1. **wds-mil-fw01.txt**: the full CLI script for the new box, from factory default to finished. Sean loads it over the console.
2. **wds-mfb-fw01_milton.txt**: the CLI additions for the Mifflinburg firewall, so the tunnel and the Milton traffic work from this end. That box is live. Add what Milton needs and leave the rest alone.
3. **Install sheet**, Word, two pages at most. Sean will be at the Milton rack and Henry will load the Mifflinburg side, on the phone with each other. Give them the order of work, the checks to run with the result they should see, and how to back out each side.

Build what's approved on the flow list and nothing else. The list is final. Follow the build standard, rev 3. Use vault placeholders for every secret.

Attached:

- Milton_network_plan.xlsx: Henry's plan, with VLANs, hosts, ports and vault entries
- Milton_flow_list_final.xlsx
- ITS-014_Firewall_Build_Standard_r3.docx
- wds-mfb-fw01_show_2026-11-16.conf: running config from Mifflinburg, the sections that matter here
- wds-mil-fw01_factory_show.conf: what Sean pulled off the new box after the firmware update
- RVF-118204_service_confirmation.pdf: the Milton circuit
- AIS_network_needs_2026-11-09.eml: what the inserter vendor needs

Silvia
