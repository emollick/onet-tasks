Virginia,

The package for Tuesday's board is ready: `CHG0084127_orl-asmt-02.zip`. It has the config files, `apply.sh`, `rollback.sh`, the worksheet (275 rows), and a one-page `README.txt` with Billy's run order and new backup job settings.

**Where it ends up**
- Billy is the only one with root. Keoni and I can restart BloodHound, Keoni can edit `/etc/hosts`, and Kavita can restart Nessus and update its plugins. Each needs a password.
- Curtis, Keoni and I scan without sudo. The nightly upgrades would have broken that, so a small hook repairs the tools after each one.
- On the network it listens only for SSH, Nessus and Zabbix, plus our callback ports while a test is running.
- The cardholder range stays closed until Platform opens it. **The June 8 test needs its own change for that.** The command is in the README.
- masscan's packets bypass the host firewall, so I added a second filter to keep it out of the cardholder range and the storage controllers.

**Please act on these before the 21st**
1. **Elijah Arnold's account still has full root.** His contract ended April 30. Can Billy lock it now rather than wait?
2. **An unknown campus address, 10.70.41.16, needs the SOC.** It made six connections to our open engagements share on March 18. It also failed SSH logins as "admin" on March 9 and "root" on April 23. The script saves the Samba logs before removing Samba.
3. **Keoni used nmap OS detection ten times.** The register doesn't list it for him, and I can't block that one option. Will you add it, or should he stop?

**Who needs to hear first**
Column H has 24 notes. "OFF REGISTER" marks use in the logs that the register doesn't cover, including my own. No one has been told yet. The main ones:
- **Curtis:** logins from the campus network stop; he needs the OffSec VPN.
- **Brittany:** her password stops working, so she must use her key. Her folder path also changes.
- **Keoni, Kavita and me:** we should test our passwords, because sudo will now ask for them.
- **All three testers:** direct GitHub and PyPI access stops, so tools must point at the internal mirror.

**What is and isn't tested**
Nothing has run on the host. I tested the firewall rules on a simulated network. I ran apply, a repeat apply, a failure partway through and rollback on a mock-up built from Billy's capture, with stand-ins for most system commands.

The SSH file and the masscan filter still need checking by the host's own software. `./apply.sh --check` does that without changing anything, and the real run stops before making changes if either fails. I'd like Billy to run it a day or two early.

Rollback doesn't restore removed packages; those come from the snapshot.
