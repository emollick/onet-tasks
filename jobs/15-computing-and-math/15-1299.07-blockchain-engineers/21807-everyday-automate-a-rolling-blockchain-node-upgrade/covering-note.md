Mary,

Both files are ready: `tcl-besu-rollout.zip` for merging into tcl-ansible, and `CHG0048812-schedule.xlsx` for Curtis. The schedule puts all 19 nodes in 11 waves. The first slot is Tue 18 Aug at 22:00 in Worcester and the last is Wed 26 Aug at 23:00 in Joliet. It meets every ENG-STD-031 ordering rule.

**Testing:** I ran the project on ansible-core 2.16 against a simulated 19-node network.
- All 11 waves completed in order.
- I also tested about 20 failure cases, including bad config, failed snapshot, lost connection, killed job and too few validators. Automatic or manual rollback recovered every stopped node.
- The simulation used stand-ins for Besu, LVM, systemd and HAProxy. Jorge's staging run will be the first on the real ones and should include a rollback. `-e rollout_drill=true` forces one.

**Tell CAB**
- **There is little slack.** The second 24-hour soak runs into Saturday, so 17 nodes fall between Mon 24 and Wed 26 Aug.
    - If wave 1 or 2 fails, the retry needs the Thu 27 Aug reserve.
    - Rotterdam and Joliet have no window on 27 Aug. If one of their validators fails, the work runs to Mon 31 Aug (Rotterdam) or Tue 1 Sep (Joliet). Internal support for 24.7.0 ends on 31 Aug.
- **The last slot shows as Thu 27 Aug 04:00 in UTC.** It is still the Wednesday window in Joliet. The workbook's Notes sheet explains this.

**Changes to your existing files**
- **Stockton:** its data path and volume group were set in `hosts.yml`, where `group_vars/all.yml` overrides them. The job would have used the wrong volume there. I moved them to `group_vars/site_stk.yml`.
- **Java:** version 21 is now the default for every node, so I removed the separate Gdansk and Brisbane settings.

**Before wave 1**
- AWX needs one job template per playbook, with concurrent jobs off.
- Until wave 11 is done, nobody should run another playbook that applies the `besu_node` role to production. The inventory already describes 25.9.0.

After any failure, later waves refuse to start until that node passes. If you move a node, change its entry in `ledger_nodes.yml` as well as in the change record, because the job enforces that file. The zip also holds a two-page PDF of the README for printing.
