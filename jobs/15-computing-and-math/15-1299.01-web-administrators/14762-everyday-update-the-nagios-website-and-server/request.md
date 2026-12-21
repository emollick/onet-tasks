**#web-operations** · Monday, April 20, 2026

**Lars Hall** 9:04 AM
Good morning, Alan. Our Nagios configuration has not been touched since before Earl's contract ended. It still watches servers we have since retired, it watches nothing on the new ones, and every alert goes to Earl and me. Please bring it up to date with the current inventory and the new monitoring standard, IT-07.

**Lars Hall** 9:06 AM
I have attached the five configuration files as they stand today (templates, commands, contacts, hosts_services and nrpe_tmr), the inventory, the standard, and two weeks of response times that I collected from tmr-mon01 for the limits in section 3. NRPE and the plugins are already installed on tmr-web02, tmr-app02 and tmr-stg01, and the firewall allows tmr-mon01 to reach every port listed.

**Tammy Andrews** 9:15 AM
Good morning. If I may add one request: please include Mary Guzman alongside me on the alerts for the client portal and the scheduling site. She covers for me when I am in depositions, and on April 7 we learned that the portal was slow from a client.

**Lars Hall** 9:18 AM
Agreed. Alan, please treat Mary as a second business owner for those two sites.

**Lars Hall** 9:21 AM
Please send me the five complete files in one .zip by Wednesday afternoon, under the same file names, so that nagios.cfg does not need to change. I will run the syntax check and load them on Thursday morning, then copy nrpe_tmr.cfg to the servers. Kindly take the retired entries out altogether rather than commenting them out; the old files are archived. Thank you.

*Attachments: templates.cfg, commands.cfg, contacts.cfg, hosts_services.cfg, nrpe_tmr.cfg, site_server_inventory.xlsx, IT-07_monitoring_standard.docx, probe_times_2026-04-06_to_04-19.csv*
