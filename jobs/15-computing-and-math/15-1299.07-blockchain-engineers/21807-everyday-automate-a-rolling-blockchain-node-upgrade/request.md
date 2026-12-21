**WORK ORDER WO-2026-08841**
Bancroft Cold Logistics, Inc. | Ledger Platform Operations, Worcester
**Opened:** Mon 10 Aug 2026 by Mary Hoffman
**Assigned to:** Blockchain Engineering
**Due:** Fri 14 Aug 2026, 12:00 ET
**Change record:** CHG0048812
**Subject:** Automated Besu upgrade, 24.7.0 to 25.9.0, TCL production

The last client upgrade was done by hand from MOP-0147 and took three weeks. This one runs from AWX. Build the automation and the schedule for all 19 in-service nodes.

**Hand over two files**

1. `tcl-besu-rollout.zip`: the Ansible project, ready to merge into tcl-ansible. It covers staging, upgrade, health gate, automatic rollback, single-node manual rollback and snapshot removal. Include the updated inventory, variables and templates, and a README of no more than two pages for Jorge Carlson's shift operators, with the exact command for each stage and wave.
2. `CHG0048812-schedule.xlsx`: one row per node in execution order. Show wave, node, role, site, slot start and end in UTC, slot start in site local time, and window close in UTC. Curtis Dubois attaches it to the change record for CAB on Mon 17 Aug.

**Conditions**

- ENG-STD-031 applies in full. Where RB-2026-19 and MOP-0147 differ, the bulletin governs.
- The first usable window is Tue 18 Aug. The last node must be done in a window that opens on or before Wed 26 Aug. Thu 27 Aug is held in reserve; schedule nothing in it.
- Site windows are in the node register.
- Target version and change number are variables. I want to use the playbooks again for the next release.
- You will not have access to the nodes. Jorge runs the project on the staging ring, with his own inventory, before CAB. Keep production node names in the inventory and schedule data, not in tasks.

**Attached:** hosts.yml, group_vars_all.yml, config.toml.j2, besu.service.j2 (current repo files, path in each header), TCL_node_register.xlsx, MOP-0147, RB-2026-19, ENG-STD-031.

Mary Hoffman
Manager, Ledger Platform Operations
