The five change scripts and the filled-in checklist are ready for the July 18 window. I had no Cisco device to run them on, so I tested them in a simulator I wrote from the July 8 captures. After the changes, every control came out met. After each backout, the configuration matched the capture. That tests the logic, not Cisco's own behavior, so Hiroshi should read the scripts through before Saturday.

**As found:** 26 of the 81 checks are met and 55 are not. After the change we expect all 81 met, two of them under your approved exceptions: the training room switch and the diagnostic bench hub.

**Before the window**
1. **Wi-Fi controller port (CORE-01 Gi1/0/10):** the standard allows 3 addresses per port. If Wi-Fi clients pass through this port, the limit would cut most of them off. Hiroshi can check now with `show mac address-table interface GigabitEthernet1/0/10`. If it shows more than 3, Angela needs to approve an exception before July 21. The script marks which lines to leave out.
2. **ACC-01 carries every dispatch console and radio gateway.** Carl only asked for a call before CORE-01 and VGW-01. I suggest one before ACC-01 too, plus a radio check after it, and noted that in the script.
3. **Keys:** Hiroshi fills the placeholders from the vault. ACC-01 needs none.

**What will change for people**
- Office PCs lose SSH access to CORE-01. Its access list allowed the whole office network, which the standard does not.
- 900 numbers were going out through the long distance rule, so I split that rule to block only 900. All other area codes still work, and 911, 9911 and 933 are untouched.

**For Isabella**
- **Logging gap:** ACC-02 has been sending its logs to the server retired in March, and ACC-03 has no log server set. The insurer may ask about this.
- **Keep the scripts internal:** they contain the old SNMP community strings, because the commands that remove and restore them need them. The checklist does not.

Saving the configuration is a separate step Hiroshi types after the checks pass. On the checklist, I left "Completed by", "Date completed" and Hiroshi's column blank.

Files are in output/:
- CHG-2026-0147_ACM-ACC-03.txt
- CHG-2026-0147_ACM-ACC-02.txt
- CHG-2026-0147_ACM-ACC-01.txt
- CHG-2026-0147_ACM-CORE-01.txt
- CHG-2026-0147_ACM-VGW-01.txt
- NDS-03_checklist_CHG-2026-0147.xlsx
