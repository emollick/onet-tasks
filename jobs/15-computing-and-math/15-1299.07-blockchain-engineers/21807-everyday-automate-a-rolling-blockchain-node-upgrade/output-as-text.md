# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0048812-schedule.xlsx

[Open the file](output/CHG0048812-schedule.xlsx) · Excel workbook, 8 KB

**Sheet: Schedule**

| CHG0048812  Besu 24.7.0 to 25.9.0, TCL production |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 19 nodes in execution order. Each slot is 45 min, with a further 30 min kept for rollback before the window closes. One node at a time. |   |   |   |   |   |   |   |   |   |
| Order | Wave | Node | Role | Site | Slot start (UTC) | Slot end (UTC) | Slot start (site local) | Site time zone | Window close (UTC) |
| 1 | 1 | rpc-wor-02 | RPC | WOR, Worcester, MA | 2026-08-19 02:00 | 2026-08-19 02:45 | 2026-08-18 22:00 | America/New\_York | 2026-08-19 06:00 |
| 2 | 2 | val-wor-01 | Validator | WOR, Worcester, MA | 2026-08-21 02:00 | 2026-08-21 02:45 | 2026-08-20 22:00 | America/New\_York | 2026-08-21 06:00 |
| 3 | 3 | val-bne-01 | Validator | BNE, Brisbane, QLD | 2026-08-24 10:00 | 2026-08-24 10:45 | 2026-08-24 20:00 | Australia/Brisbane | 2026-08-24 13:00 |
| 4 | 3 | rpc-bne-01 | RPC | BNE, Brisbane, QLD | 2026-08-24 10:45 | 2026-08-24 11:30 | 2026-08-24 20:45 | Australia/Brisbane | 2026-08-24 13:00 |
| 5 | 4 | val-rtm-01 | Validator | RTM, Rotterdam, NL | 2026-08-24 18:00 | 2026-08-24 18:45 | 2026-08-24 20:00 | Europe/Amsterdam | 2026-08-24 21:00 |
| 6 | 4 | boot-rtm-01 | Bootnode | RTM, Rotterdam, NL | 2026-08-24 18:45 | 2026-08-24 19:30 | 2026-08-24 20:45 | Europe/Amsterdam | 2026-08-24 21:00 |
| 7 | 4 | rpc-rtm-01 | RPC | RTM, Rotterdam, NL | 2026-08-24 19:30 | 2026-08-24 20:15 | 2026-08-24 21:30 | Europe/Amsterdam | 2026-08-24 21:00 |
| 8 | 5 | val-sav-01 | Validator | SAV, Savannah, GA | 2026-08-25 02:00 | 2026-08-25 02:45 | 2026-08-24 22:00 | America/New\_York | 2026-08-25 05:00 |
| 9 | 5 | rpc-sav-01 | RPC | SAV, Savannah, GA | 2026-08-25 02:45 | 2026-08-25 03:30 | 2026-08-24 22:45 | America/New\_York | 2026-08-25 05:00 |
| 10 | 6 | val-stk-01 | Validator | STK, Stockton, CA | 2026-08-25 04:00 | 2026-08-25 04:45 | 2026-08-24 21:00 | America/Los\_Angeles | 2026-08-25 07:00 |
| 11 | 6 | rpc-stk-01 | RPC | STK, Stockton, CA | 2026-08-25 04:45 | 2026-08-25 05:30 | 2026-08-24 21:45 | America/Los\_Angeles | 2026-08-25 07:00 |
| 12 | 7 | val-gdn-01 | Validator | GDN, Gdansk, PL | 2026-08-25 18:00 | 2026-08-25 18:45 | 2026-08-25 20:00 | Europe/Warsaw | 2026-08-25 21:00 |
| 13 | 8 | val-wor-02 | Validator | WOR, Worcester, MA | 2026-08-26 02:00 | 2026-08-26 02:45 | 2026-08-25 22:00 | America/New\_York | 2026-08-26 06:00 |
| 14 | 8 | rpc-wor-01 | RPC | WOR, Worcester, MA | 2026-08-26 02:45 | 2026-08-26 03:30 | 2026-08-25 22:45 | America/New\_York | 2026-08-26 06:00 |
| 15 | 8 | boot-wor-01 | Bootnode | WOR, Worcester, MA | 2026-08-26 03:30 | 2026-08-26 04:15 | 2026-08-25 23:30 | America/New\_York | 2026-08-26 06:00 |
| 16 | 9 | val-jol-01 | Validator | JOL, Joliet, IL | 2026-08-26 04:45 | 2026-08-26 05:30 | 2026-08-25 23:45 | America/Chicago | 2026-08-26 08:00 |
| 17 | 9 | rpc-jol-01 | RPC | JOL, Joliet, IL | 2026-08-26 05:30 | 2026-08-26 06:15 | 2026-08-26 00:30 | America/Chicago | 2026-08-26 08:00 |
| 18 | 10 | val-rtm-02 | Validator | RTM, Rotterdam, NL | 2026-08-26 18:00 | 2026-08-26 18:45 | 2026-08-26 20:00 | Europe/Amsterdam | 2026-08-26 21:00 |
| 19 | 11 | val-jol-02 | Validator | JOL, Joliet, IL | 2026-08-27 04:00 | 2026-08-27 04:45 | 2026-08-26 23:00 | America/Chicago | 2026-08-27 08:00 |

**Sheet: Notes**

| Point | Detail |
|---|---|
| Wave 11 and 27 August | val-jol-02 runs in the Joliet window that opens Wed 26 Aug at 23:00 local. In UTC that is already Thu 27 Aug, 04:00. Nothing is scheduled in the reserve windows that open on Thu 27 Aug. |
| Reserve | Only WOR, STK, GDN and BNE have a window on Thu 27 Aug. If val-rtm-02 (wave 10) or val-jol-02 (wave 11) has to be repeated, the next regular windows open Mon 31 Aug (RTM) and Tue 1 Sep (JOL). Internal support for 24.7.0 ends on 31 Aug. |
| First soak (2.1) | rpc-wor-02 soaks until Thu 20 Aug 02:45 UTC. The next node starts Fri 21 Aug 02:00 UTC. |
| Second soak (2.2) | val-wor-01 soaks until Sat 22 Aug 02:45 UTC. The next node starts Mon 24 Aug 10:00 UTC. |
| Validators at one site (2.4) | WOR: waves 2 and 8. RTM: waves 4 and 10. JOL: waves 9 and 11. Never in the same window. |
| Bootnodes (2.5) | boot-rtm-01 ends Mon 24 Aug 19:30 UTC. boot-wor-01 starts Wed 26 Aug 03:30 UTC, 32 hours later. |
| Room before close (2.6) | Tightest case: 15 min to spare after slot and rollback reserve (rpc-rtm-01, wave 4). |
| Left out | val-hou-01 (retired) and rpc-gdn-01 (planned, not built). |
| Snapshot removal | A separate job for each wave, no sooner than 48 hours and no later than 7 days after each node passes its health gate. It does not stop Besu. |

## tcl-besu-rollout.zip

[Open the file](output/tcl-besu-rollout.zip) · ZIP archive, 89 KB

```
README-besu-rollout.pdf  (95,278 bytes)
besu-rollback.yml  (633 bytes)
besu-upgrade.yml  (824 bytes)
roles/besu_node/templates/config.toml.j2  (1,222 bytes)
roles/besu_node/templates/besu.service.j2  (594 bytes)
roles/rollout/filter_plugins/rollout_schedule.py  (5,896 bytes)
roles/rollout/tasks/snapshot_remove.yml  (3,332 bytes)
roles/rollout/tasks/backup.yml  (712 bytes)
roles/rollout/tasks/silence_on.yml  (916 bytes)
roles/rollout/tasks/evidence.yml  (2,194 bytes)
roles/rollout/tasks/rollback.yml  (6,206 bytes)
roles/rollout/tasks/preflight.yml  (4,891 bytes)
roles/rollout/tasks/upgrade.yml  (7,764 bytes)
roles/rollout/tasks/inspect.yml  (1,689 bytes)
roles/rollout/tasks/pool_out.yml  (1,410 bytes)
roles/rollout/tasks/gate.yml  (1,075 bytes)
roles/rollout/tasks/config.yml  (752 bytes)
roles/rollout/tasks/stage.yml  (2,979 bytes)
roles/rollout/tasks/select.yml  (2,237 bytes)
roles/rollout/tasks/restore.yml  (2,973 bytes)
roles/rollout/tasks/pool_status.yml  (1,205 bytes)
roles/rollout/tasks/pool_in.yml  (1,299 bytes)
roles/rollout/tasks/silence_off.yml  (823 bytes)
roles/rollout/tasks/close.yml  (313 bytes)
roles/rollout/library/besu_gate.py  (3,806 bytes)
roles/rollout/library/besu_status.py  (2,680 bytes)
roles/rollout/vars/main.yml  (1,875 bytes)
roles/rollout/meta/main.yml  (220 bytes)
roles/rollout/module_utils/besu_rpc.py  (2,075 bytes)
roles/rollout/defaults/main.yml  (1,004 bytes)
besu-snapshot-remove.yml  (622 bytes)
README-besu-rollout.md  (7,130 bytes)
inventories/prod/group_vars/ledger_nodes.yml  (3,319 bytes)
inventories/prod/group_vars/all.yml  (1,900 bytes)
inventories/prod/group_vars/site_stk.yml  (304 bytes)
inventories/prod/hosts.yml  (4,329 bytes)
besu-stage.yml  (581 bytes)
```
