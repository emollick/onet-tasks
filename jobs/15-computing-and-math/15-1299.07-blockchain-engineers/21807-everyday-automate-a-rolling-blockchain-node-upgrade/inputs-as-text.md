# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-STD-031\_Automated\_Changes.pdf

[Open the file](inputs/ENG-STD-031_Automated_Changes.pdf) · PDF, 62 KB

```
--- page 1 of 2 ---
ENG-STD-031 Rev 4
Page 1
Bancroft Cold Logistics, Inc.   Ledger Platform Operations, Worcester, MA
ENG-STD-031 Automated Changes to Ledger Nodes
Revision
4, effective 1 June 2026
Owner
Mary Hoffman, Ledger Platform Operations
Approved
Katherine Estrada, Information Security; Curtis Dubois, Change Management
Applies to
All in-service TCL production nodes: validators, RPC nodes and bootnodes
1. Execution
1.1
Changes run from AWX in execution environment ee-ledger:2.16 (ansible-core 2.16,
community.general 9, ansible.posix 1.6). No other collections are available.
1.2
One AWX job per wave. A wave is the set of nodes changed at one site in one maintenance window.
The job template has concurrent jobs switched off.
1.3
Playbooks must support --limit and must complete under --check without changing a node.
1.4
Running the same job again on a node that is already complete changes nothing and does not restart
Besu.
2. Order of work
2.1
First node: one RPC node at Worcester, on its own. It soaks for 24 hours, counted from the end of its
slot.
2.2
Second node: one validator at a site that has two validators, on its own. It also soaks for 24 hours.
2.3
The remaining nodes follow in any order. One node at a time across the whole network: slots do not
overlap, including between sites, and a node is not started until the one before it has passed its health
gate.
2.4
Two validators at the same site are never changed in the same maintenance window.
2.5
The two bootnodes are changed at least 24 hours apart.
2.6
A slot starts early enough that the slot and the rollback reserve both fit before the site window closes.
The release bulletin gives both durations.
3. Checks before a node is stopped
3.1
The package is on the node and its SHA-256 matches the release bulletin. Staging does not touch the
running service, so it may be done outside the window at any time after CAB approval.
3.2
The current time is inside the approved window for that node, with the slot and rollback reserve still to
run. The job reads the clock and refuses to continue otherwise.
3.3
For a validator: count the validators that have proposed a block within the last two proposer rotations.
With the target node taken out, that count must be at least quorum plus one. The job works this out from
the live validator set.
3.4
For an RPC node: at least one other server in its load balancer pool is UP. The node is then drained
until it has no sessions or 120 seconds have passed.
3.5
At least 25 GB is free in the volume group that holds the data volume.
3.6
Alerts are silenced for that node only, for no more than 60 minutes.

--- page 2 of 2 ---
ENG-STD-031 Rev 4
Page 2
Bancroft Cold Logistics, Inc.   Ledger Platform Operations, Worcester, MA
4. Health gate
4.1
All of the following must be true within 15 minutes of the service start: the client reports the target
version; /readiness?minPeers=6&maxBlocksBehind=2 returns 200; the head block advances between
two readings 30 seconds apart; and, for a validator, it has proposed at least one block since the restart.
4.2
An RPC node goes back into its pool only after it passes. The job confirms that the pool shows it UP.
5. Failure
5.1
A node that fails its gate, or fails at any step after Besu is stopped, is rolled back by the same job
without operator input, to the version, configuration and unit file it had before. The job then checks that it
is healthy on that version.
5.2
After any failure, including one rolled back cleanly, the job ends as failed and no further node is started.
5.3
Operators also need a rollback they can launch by hand for a single named node.
6. Evidence
6.1
The job writes one JSON file per node to /var/lib/tcl-evidence/<change>/<node>.json on the
controller, whether the node succeeds or fails.
6.2
Required fields: change number, node, role, site, version before, version after, stop time and gate pass
time in UTC, head block before and after, peer count after, participating validators before stop
(validators only), result (upgraded, rolled_back or failed).
7. Keys and snapshots
7.1
The node key in /etc/besu/keys is never read, copied, printed or included in a backup. Secrets are
never written to the repository or to job output.
7.2
Pre-change snapshots are removed no sooner than 48 hours after the node passes its gate and no later
than 7 days. Removal is a separate job.
```

## MOP-0147\_Besu\_manual\_upgrade.docx

[Open the file](inputs/MOP-0147_Besu_manual_upgrade.docx) · Word document, 38 KB

| **Revision** | 4, 6 May 2025 (Gdansk and Brisbane added)                               |
|--------------|-------------------------------------------------------------------------|
| **Author**   | Kevin Stewart, Blockchain Engineering                                   |
| **Used for** | 24.3.3 to 24.7.0, 23 September to 11 October 2024, 17 nodes, CHG0031960 |
| **Run from** | Jump host jmp-wor-02, as a named user with sudo on the node             |

One engineer, one node. Replace NODE, OLD and NEW throughout. The examples use a Worcester RPC node. Data mount and volume group differ at Stockton: use /data/besu and vg_data.

#### Before the window

##### Step 1. Fetch and unpack the package

[TABLE]

Use the euw mirror for Rotterdam and Gdansk, and the apse mirror for Brisbane.

#### In the window

##### Step 2. Record the starting state

[TABLE]

eth_syncing must be false. Peer count is normally one less than the number of nodes. Counts come back in hex.

##### Step 3. Check the other validators (validators only)

[TABLE]

Read lastProposedBlockNumber for each address against the current head. A validator that is up proposes once per rotation. Call the shift lead if any have stopped.

##### Step 4. Silence alerts

[TABLE]

##### Step 5. Drain the node (RPC only)

On lb-am-01 for Americas sites, lb-ea-01 for Rotterdam and Brisbane:

[TABLE]

Wait for current sessions (scur) to reach 0. Mobile scanners hold connections open, so give it two minutes and then carry on.

##### Step 6. Stop Besu

[TABLE]

A clean stop takes up to 90 seconds. Do not kill the process.

##### Step 7. Snapshot the data volume

[TABLE]

##### Step 8. Back up and change the configuration

[TABLE]

##### Step 9. Switch version and start

[TABLE]

##### Step 10. Confirm health

Repeat step 2. The version must show NEW and the block number must keep moving. For a validator, repeat step 3 until its own lastProposedBlockNumber is later than the restart.

##### Step 11. Return to service

RPC only: set the server to state ready on the load balancer and confirm it shows UP. Expire the silence. Note times in the change record.

| echo "set server tcl_rpc/NODE state ready" \| sudo socat stdio /run/haproxy/admin.sock |
|----------------------------------------------------------------------------------------|

#### If it goes wrong

##### Step 12. Roll back

[TABLE]

If the database will not open, restore the snapshot: unmount the data volume, run lvconvert --merge vg_ledger/lv_besu_pre_NEW, mount, start.

#### After

##### Step 13. Remove the snapshot

| sudo lvremove vg_ledger/lv_besu_pre_NEW |
|-----------------------------------------|

#### Notes from the 24.7.0 round

| **Date**    | **Node**   | **Note**                                                                                         |
|-------------|------------|--------------------------------------------------------------------------------------------------|
| 24 Sep 2024 | val-sav-01 | Checksum skipped on first attempt. Download was truncated and Besu would not start. 40 min lost. |
| 1 Oct 2024  | val-stk-01 | Snapshot command failed, wrong volume group. Text above corrected.                               |
| 3 Oct 2024  | rpc-jol-01 | Left in drain overnight. Found by the Joliet shift at 06:10.                                     |
| 8 Oct 2024  | val-rtm-02 | Times written up in local time and UTC in the same record. Change Management sent it back.       |
| 11 Oct 2024 | all        | Snapshot on val-hou-01 forgotten, filled 9 days later.                                           |

## RB-2026-19\_Besu\_25.9.0.pdf

[Open the file](inputs/RB-2026-19_Besu_25.9.0.pdf) · PDF, 62 KB

```
--- page 1 of 2 ---
RB-2026-19
Page 1
Bancroft Cold Logistics, Inc.   Ledger Platform Operations, Worcester, MA
RB-2026-19 Besu 25.9.0 for TCL
Issued
7 August 2026 by Brian Knight, Release Engineering
Replaces
Besu 24.7.0 (RB-2024-11)
Reason
24.7.0 leaves internal support on 31 August 2026 (audit item IA-26-0417)
Network effect
No genesis change and no fork block. 24.7.0 and 25.9.0 nodes run on the same network; mixed
running was exercised for 9 days on the staging ring.
1. Package
File
besu-25.9.0.tar.gz (unpacks to besu-25.9.0/)
Size
268 MB
SHA-256
e3160103fc1e4cc3ae775322fe9b6029cfde7cf102993f2c176d502516a09662
Path on mirror
/ledger/besu/25.9.0/besu-25.9.0.tar.gz
Mirrors
https://artifacts-use.bancroftcold.net
https://artifacts-euw.bancroftcold.net
https://artifacts-apse.bancroftcold.net
All three mirrors were in sync at 18:00 UTC on 6 August. They are open to the ledger subnets without
credentials.
2. Java
25.9.0 needs Java 21. Install package temurin-21-jdk from the internal apt mirror, which is already in sources
on every node. It installs to /usr/lib/jvm/temurin-21-jdk-amd64 and sits beside Temurin 17. Leave Temurin
17 in place until snapshots are removed.
3. Configuration
25.9.0 stops at startup if config.toml holds an option it does not know.
Option in use today
25.9.0
Action
host-whitelist
Removed
Rename to host-allowlist. Same values.
tx-pool-disable-locals
Removed
Rename to tx-pool-no-local-priority. Same
value.
rpc-gas-cap (not set)
Default is now 50,000,000. It
was unlimited.
Set rpc-gas-cap=0 on RPC nodes. The batch
close report makes an eth_call of about 85 million
gas. Other nodes take the new default.
24.7.0 accepts all of the new names as well.
4. Data directory and rollback
On first start 25.9.0 updates the database and records its version in VERSION_METADATA.json in the data
directory. After that, 24.7.0 refuses to start on the same data. The rollback in MOP-0147 step 12 (repoint the
symlink and restart) does not work for this release.
Take an LVM snapshot of the data volume after Besu has stopped and before 25.9.0 is started for the first time.
To roll back:
1.
Stop Besu and unmount the data volume.

--- page 2 of 2 ---
RB-2026-19
Page 2
Bancroft Cold Logistics, Inc.   Ledger Platform Operations, Worcester, MA
2.
Merge the snapshot into its origin with lvconvert --merge and mount the volume again. The merge uses
up the snapshot.
3.
Put back the previous config.toml, unit file and /opt/besu/current symlink, and reload systemd.
4.
Start 24.7.0 and let it catch up from its peers.
Switching off version protection (version-compatibility-protection=false) in order to downgrade in place is
not approved.
5. Timing on the staging ring
Step
Observed
Plan
Drain, stop, snapshot
4 to 6 min
Switch package, config and unit
2 to 3 min
First start until JSON-RPC answers
3 to 6 min
Catch-up and health gate
4 to 8 min
Slot for one node, any role
13 to 23 min
45 min
Rollback reserve
14 to 19 min
30 min
Staging the package took 1 to 4 minutes per node and is not part of the slot.
```

## TCL\_node\_register.xlsx

[Open the file](inputs/TCL_node_register.xlsx) · Excel workbook, 10 KB

**Sheet: Nodes**

| TCL production node register |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Register owner: Kelly Harris. Last reviewed 10 Aug 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | Role | Site | Location | Mgmt IP | LB pool | Data mount | VG/LV | JDK | Commissioned | Status | Site ops owner | Remarks |
| val-wor-01 | Validator | WOR | Worcester, MA | 10.41.12.21 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-03-06 | In service | Kelly Harris |   |
| val-wor-02 | Validator | WOR | Worcester, MA | 10.41.12.22 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-03-06 | In service | Kelly Harris |   |
| val-sav-01 | Validator | SAV | Savannah, GA | 10.43.12.21 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-05-22 | In service | Kelly Harris |   |
| val-jol-01 | Validator | JOL | Joliet, IL | 10.44.12.21 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-05-23 | In service | Kelly Harris |   |
| val-jol-02 | Validator | JOL | Joliet, IL | 10.44.12.22 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2024-01-16 | In service | Kelly Harris |   |
| val-stk-01 | Validator | STK | Stockton, CA | 10.46.12.21 |   | /data/besu | vg\_data/lv\_besu | 17 | 2023-09-18 | In service | Kelly Harris | Old storage layout |
| val-rtm-01 | Validator | RTM | Rotterdam, NL | 10.61.12.21 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-11-07 | In service | Hassan Stephens |   |
| val-rtm-02 | Validator | RTM | Rotterdam, NL | 10.61.12.22 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2024-01-30 | In service | Hassan Stephens |   |
| val-gdn-01 | Validator | GDN | Gdansk, PL | 10.63.12.21 |   | /var/lib/besu | vg\_ledger/lv\_besu | 21 | 2025-03-11 | In service | Hassan Stephens |   |
| val-bne-01 | Validator | BNE | Brisbane, QLD | 10.72.12.21 |   | /var/lib/besu | vg\_ledger/lv\_besu | 21 | 2025-04-29 | In service | Jeremy Kaplan |   |
| val-hou-01 | Validator | HOU | Houston, TX | 10.45.12.21 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-05-24 | Retired | Kelly Harris | Retired 14 Feb 2025, site closed. Voted out of validator set before shutdown. |
| rpc-wor-01 | RPC | WOR | Worcester, MA | 10.41.12.31 | lb-am-01 | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-03-06 | In service | Kelly Harris | Batch close report runs here 05:00 local |
| rpc-wor-02 | RPC | WOR | Worcester, MA | 10.41.12.32 | lb-am-01 | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2024-01-09 | In service | Kelly Harris |   |
| rpc-sav-01 | RPC | SAV | Savannah, GA | 10.43.12.31 | lb-am-01 | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-05-22 | In service | Kelly Harris |   |
| rpc-jol-01 | RPC | JOL | Joliet, IL | 10.44.12.31 | lb-am-01 | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-05-23 | In service | Kelly Harris |   |
| rpc-stk-01 | RPC | STK | Stockton, CA | 10.46.12.31 | lb-am-01 | /data/besu | vg\_data/lv\_besu | 17 | 2023-09-18 | In service | Kelly Harris | Old storage layout |
| rpc-rtm-01 | RPC | RTM | Rotterdam, NL | 10.61.12.31 | lb-ea-01 | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-11-07 | In service | Hassan Stephens |   |
| rpc-bne-01 | RPC | BNE | Brisbane, QLD | 10.72.12.31 | lb-ea-01 | /var/lib/besu | vg\_ledger/lv\_besu | 21 | 2025-04-30 | In service | Jeremy Kaplan |   |
| boot-wor-01 | Bootnode | WOR | Worcester, MA | 10.41.12.11 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-03-06 | In service | Kelly Harris |   |
| boot-rtm-01 | Bootnode | RTM | Rotterdam, NL | 10.61.12.11 |   | /var/lib/besu | vg\_ledger/lv\_besu | 17 | 2023-11-07 | In service | Hassan Stephens |   |
| rpc-gdn-01 | RPC | GDN | Gdansk, PL | 10.63.12.31 | lb-ea-01 | /var/lib/besu | vg\_ledger/lv\_besu | 21 |   | Planned | Hassan Stephens | Hardware on order, Q4 2026. Not built. |

**Sheet: Windows**

| Ledger maintenance windows by site |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Times are site local. The day listed is the local day the window opens; a close time earlier than the open time falls on the next day. |   |   |   |   |   |   |   |   |
| Site | Location | Time zone (IANA) | Window days | Opens | Closes | Hours | Site ops owner | Remarks |
| WOR | Worcester, MA | America/New\_York | Tue, Thu | 22:00 | 02:00 | 4 | Kelly Harris |   |
| SAV | Savannah, GA | America/New\_York | Mon, Wed | 22:00 | 01:00 | 3 | Kelly Harris | Dock systems backup 01:30 |
| JOL | Joliet, IL | America/Chicago | Tue, Wed | 23:00 | 03:00 | 4 | Kelly Harris |   |
| STK | Stockton, CA | America/Los\_Angeles | Mon, Thu | 21:00 | 00:00 | 3 | Kelly Harris |   |
| RTM | Rotterdam, NL | Europe/Amsterdam | Mon, Wed | 20:00 | 23:00 | 3 | Hassan Stephens | No work during 23:00 gate reconciliation |
| GDN | Gdansk, PL | Europe/Warsaw | Tue, Thu | 20:00 | 23:00 | 3 | Hassan Stephens |   |
| BNE | Brisbane, QLD | Australia/Brisbane | Mon, Tue, Wed, Thu | 20:00 | 23:00 | 3 | Jeremy Kaplan |   |

**Sheet: Status 10-Aug**

| Read-only status sweep, 10 Aug 2026 13:05 UTC |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Signer columns from qbft\_getSignerMetrics over the last 100 blocks. Block period 5 s. |   |   |   |   |   |   |   |   |
| Node | web3\_clientVersion | Peers | Head block | Blocks behind | Data used (GB) | VG free (GB) | Last proposed block | Blocks proposed (last 100) |
| val-wor-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 101.8 | 64 | 21654312 | 10 |
| val-wor-02 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 103.7 | 48 | 21654311 | 10 |
| val-sav-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 101.1 | 56 | 21654309 | 10 |
| val-jol-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 103 | 64 | 21654310 | 10 |
| val-jol-02 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 106.3 | 48 | 21654317 | 10 |
| val-stk-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 105.3 | 41 | 21654316 | 10 |
| val-rtm-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 101.9 | 48 | 21654315 | 10 |
| val-rtm-02 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 106.4 | 56 | 21654314 | 10 |
| val-gdn-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-21 | 18 | 21654318 | 0 | 97 | 56 | 21654313 | 10 |
| val-bne-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-21 | 17 | 21654318 | 0 | 96.3 | 56 | 21654318 | 10 |
| rpc-wor-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 110.1 | 60 |   |   |
| rpc-wor-02 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 109.2 | 56 |   |   |
| rpc-sav-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 108.5 | 60 |   |   |
| rpc-jol-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 112.2 | 60 |   |   |
| rpc-stk-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 110.2 | 41 |   |   |
| rpc-rtm-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654317 | 1 | 112.9 | 56 |   |   |
| rpc-bne-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-21 | 17 | 21654317 | 1 | 105.3 | 56 |   |   |
| boot-wor-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 101.8 | 48 |   |   |
| boot-rtm-01 | besu/v24.7.0/linux-x86\_64/openjdk-java-17 | 18 | 21654318 | 0 | 105.9 | 48 |   |   |

## besu.service.j2

[Open the file](inputs/besu.service.j2) · J2 file, 1 KB

```
{# repo: tcl-ansible   path: roles/besu_node/templates/besu.service.j2 #}
# {{ ansible_managed }}
[Unit]
Description=Hyperledger Besu (TCL {{ inventory_hostname }})
Wants=network-online.target
After=network-online.target
RequiresMountsFor={{ besu_data_dir }}

[Service]
User={{ besu_user }}
Group={{ besu_group }}
Environment=JAVA_HOME={{ besu_java_home }}
Environment="BESU_OPTS=-Xms8g -Xmx8g"
ExecStart={{ besu_current_link }}/bin/besu --config-file={{ besu_config_dir }}/config.toml
Restart=on-failure
RestartSec=10
TimeoutStopSec=120
LimitNOFILE=65536

[Install]
WantedBy=multi-user.target
```

## config.toml.j2

[Open the file](inputs/config.toml.j2) · J2 file, 1 KB

```
{# repo: tcl-ansible   path: roles/besu_node/templates/config.toml.j2 #}
# {{ ansible_managed }}
# TCL node {{ inventory_hostname }}

data-path="{{ besu_data_dir }}"
data-storage-format="BONSAI"
genesis-file="{{ besu_config_dir }}/genesis.json"
node-private-key-file="{{ besu_config_dir }}/keys/nodekey"
network-id={{ tcl_chain_id }}
sync-mode="FULL"

# P2P
p2p-host="{{ ansible_host }}"
p2p-port={{ besu_p2p_port }}
max-peers=40
bootnodes={{ besu_bootnodes | to_json }}

# JSON-RPC: RPC nodes listen on the site VLAN, everything else on loopback
rpc-http-enabled=true
{% if 'rpc' in group_names %}
rpc-http-host="0.0.0.0"
host-whitelist=["localhost","127.0.0.1","{{ ansible_host }}","{{ inventory_hostname }}","{{ lb_host }}","tcl-rpc.bancroftcold.net"]
{% else %}
rpc-http-host="127.0.0.1"
host-whitelist=["localhost","127.0.0.1"]
{% endif %}
rpc-http-port={{ besu_rpc_port }}
rpc-http-api=["ETH","NET","WEB3","QBFT","TXPOOL"]

# Metrics, scraped by Prometheus
metrics-enabled=true
metrics-host="0.0.0.0"
metrics-port={{ besu_metrics_port }}

# Free-gas network
min-gas-price=0
tx-pool-disable-locals=true
```

## group\_vars\_all.yml

[Open the file](inputs/group_vars_all.yml) · YAML, 2 KB

```
# repo: tcl-ansible   path: inventories/prod/group_vars/all.yml
---
ansible_user: svc_ansible        # SSH key and become are supplied by the AWX credential
ansible_become: true
ansible_python_interpreter: /usr/bin/python3

tcl_chain_id: 20417

# Besu install
besu_version: "24.7.0"
besu_install_root: /opt/besu                 # unpacked to /opt/besu/besu-<version>
besu_current_link: /opt/besu/current         # symlink used by the systemd unit
besu_staging_dir: /var/tmp/besu-staging
besu_user: besu
besu_group: besu
besu_service: besu
besu_config_dir: /etc/besu
besu_data_dir: /var/lib/besu                 # mount point of the data LV
besu_java_home: /usr/lib/jvm/temurin-17-jdk-amd64

# Data volume
besu_vg: vg_ledger
besu_lv: lv_besu
besu_snapshot_size: 20g

# JSON-RPC and metrics
besu_rpc_port: 8545
besu_metrics_port: 9545
besu_p2p_port: 30303

# Bootnodes
besu_bootnodes:
  - "enode://74ee0bb52c4b80da7800c5fc846b310ca048c7e323c5ee942b72a226aaa74205ab18d861ccda36e7e1e835e912246c1e920534728a342d27548bb1d666b00c4f@10.41.12.11:30303"
  - "enode://e1b6d91b59b16c60bd32774cbf763d9ee8cf381376312e585d0427bd1d58bc031f40f3eee8df1d2c8718a8bfde65f548f327af7ff937b59159bca01125a482f3@10.61.12.11:30303"

# HAProxy in front of the RPC nodes (server name = inventory hostname)
haproxy_backend: tcl_rpc
haproxy_socket: /run/haproxy/admin.sock

# Alertmanager v2 API, reachable from the AWX controller, no auth on the management VLAN
alertmanager_url: http://alertmanager.tcl.bancroftcold.net:9093

# Mounted read-write into the execution environment
evidence_root: /var/lib/tcl-evidence
```

## hosts.yml

[Open the file](inputs/hosts.yml) · YAML, 4 KB

```
# repo: tcl-ansible   path: inventories/prod/hosts.yml
# Temperature Custody Ledger (TCL), production, chain ID 20417
# 2025-02-14 kharris  removed val-hou-01, site closed
# 2025-05-06 kharris  added bne, gdn (Temurin 21 from first build)
# 2026-07-21 jcarlson moved lb_host to site groups
---
all:
  children:
    validators:
      hosts:
        val-wor-01:
          ansible_host: 10.41.12.21
          validator_address: "0x30f0a5cf5aed52305f1ffa76f2e1ea96cb317caf"
        val-wor-02:
          ansible_host: 10.41.12.22
          validator_address: "0x96efa2a3abf05484c86e2cb54a956ba998a0044c"
        val-sav-01:
          ansible_host: 10.43.12.21
          validator_address: "0x11eeae8fb5cc505722d3e7751c632eba6f260e93"
        val-jol-01:
          ansible_host: 10.44.12.21
          validator_address: "0x1ed193cbb13e0d1796a5b304a5bf9988d899f605"
        val-jol-02:
          ansible_host: 10.44.12.22
          validator_address: "0xb3f967672316c91ad8612be07af9d4fa45e821cd"
        val-stk-01:
          ansible_host: 10.46.12.21
          validator_address: "0xac451d81f91c57850205f812232953555c595108"
        val-rtm-01:
          ansible_host: 10.61.12.21
          validator_address: "0x36eda4ca21d1086b1e6b7e7bc22f928c5867841c"
        val-rtm-02:
          ansible_host: 10.61.12.22
          validator_address: "0x260678d1468bd405d2b4f503e99f368036711c53"
        val-gdn-01:
          ansible_host: 10.63.12.21
          validator_address: "0x65e0f68a2caa666213b5954cbc87775490abbc9b"
        val-bne-01:
          ansible_host: 10.72.12.21
          validator_address: "0x126130b393f007fe65f5a665d63773e5ff7c1be1"
    rpc:
      hosts:
        rpc-wor-01:
          ansible_host: 10.41.12.31
        rpc-wor-02:
          ansible_host: 10.41.12.32
        rpc-sav-01:
          ansible_host: 10.43.12.31
        rpc-jol-01:
          ansible_host: 10.44.12.31
        rpc-stk-01:
          ansible_host: 10.46.12.31
        rpc-rtm-01:
          ansible_host: 10.61.12.31
        rpc-bne-01:
          ansible_host: 10.72.12.31
    bootnodes:
      hosts:
        boot-wor-01:
          ansible_host: 10.41.12.11
        boot-rtm-01:
          ansible_host: 10.61.12.11
    ledger_nodes:
      children:
        validators:
        rpc:
        bootnodes:
    loadbalancers:
      hosts:
        lb-am-01:
          ansible_host: 10.41.10.8
        lb-ea-01:
          ansible_host: 10.61.10.8
    site_wor:
      hosts:
        val-wor-01:
        val-wor-02:
        rpc-wor-01:
        rpc-wor-02:
        boot-wor-01:
      vars:
        site: wor
        site_tz: America/New_York
        artifact_mirror: https://artifacts-use.bancroftcold.net
        lb_host: lb-am-01
    site_sav:
      hosts:
        val-sav-01:
        rpc-sav-01:
      vars:
        site: sav
        site_tz: America/New_York
        artifact_mirror: https://artifacts-use.bancroftcold.net
        lb_host: lb-am-01
    site_jol:
      hosts:
        val-jol-01:
        val-jol-02:
        rpc-jol-01:
      vars:
        site: jol
        site_tz: America/Chicago
        artifact_mirror: https://artifacts-use.bancroftcold.net
        lb_host: lb-am-01
    site_stk:
      hosts:
        val-stk-01:
        rpc-stk-01:
      vars:
        site: stk
        site_tz: America/Los_Angeles
        artifact_mirror: https://artifacts-use.bancroftcold.net
        lb_host: lb-am-01
        # built on the old storage layout
        besu_data_dir: /data/besu
        besu_vg: vg_data
    site_rtm:
      hosts:
        val-rtm-01:
        val-rtm-02:
        rpc-rtm-01:
        boot-rtm-01:
      vars:
        site: rtm
        site_tz: Europe/Amsterdam
        artifact_mirror: https://artifacts-euw.bancroftcold.net
        lb_host: lb-ea-01
    site_gdn:
      hosts:
        val-gdn-01:
      vars:
        site: gdn
        site_tz: Europe/Warsaw
        artifact_mirror: https://artifacts-euw.bancroftcold.net
        besu_java_home: /usr/lib/jvm/temurin-21-jdk-amd64
    site_bne:
      hosts:
        val-bne-01:
        rpc-bne-01:
      vars:
        site: bne
        site_tz: Australia/Brisbane
        artifact_mirror: https://artifacts-apse.bancroftcold.net
        lb_host: lb-ea-01
        besu_java_home: /usr/lib/jvm/temurin-21-jdk-amd64
```
