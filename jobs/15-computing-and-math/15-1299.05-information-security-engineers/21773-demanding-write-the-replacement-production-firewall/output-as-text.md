# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cutover-note.docx

[Open the file](output/cutover-note.docx) · Word document, 40 KB

For Deborah Rice and the change board, Tuesday 18 August 2026. Change CHG-26-0833, 22 to 23 August, 22:00 to 02:00.

The ruleset is finished and loads without errors. It is **not safe to cut over until three things are done**: the renewed exception for the water bills (decision 1), two missing public addresses on the new hosts, and the FTP helper modules. All three are small. Without them, files to or from Housatonic Water, Harborline Bank and four other receivers fail.

#### What works differently on Sunday morning

- **Remote desktop from IT desks to servers stops.** Use the jump hosts. One desk, 10.10.5.23, opens BPTSPOOL1 about once a week. SSH from desks to the firewall also ends.

- **Kernbach support** can reach the fourteen inserters and nothing else, and only from 192.168.150.10. Inserter reporting and firmware carry on as today. In July another Kernbach machine, .47, tried a press. That is now blocked.

- **Three old Internet paths close:** Stratfield Dental's old upload, the retired portal, and Greenfield Hill, whose contract ended in June but whose machine still connects.

- **Tunnels are no longer open.** Allentown, Nutmeg Shoreline and Kernbach get only the connections we know of. The same goes for servers that could reach anything before. A new connection now needs a rule.

- **Logs get thinner.** The ASA logged every connection. The new hosts log what they drop, plus the direct Harborline path.

#### What we need you to decide

|     | **Decision**                                                                                                                                                                                                                                                                                                                                                                                                                   | **What the file does now**                                                                                                      | **By**     |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|------------|
| 1   | **Renew the Housatonic Water FTP exception?** EX-25-031 ran out on 30 June, so the nightly file has had no authority since then. They cannot use SFTP before 9 November. I suggest 19 November, the day before the peak freeze.                                                                                                                                                                                                | Allowed, from their one address, marked to end 19 November. If you say no, I take it out and Sunday's water bills do not print. | Fri 21 Aug |
| 2   | **Close Stratfield's old path on the ASA now, and open an incident?** The old print server's address was given to the key server in May. Stratfield's forgotten script has reached the key server's admin console from the Internet since, 64 times in July.                                                                                                                                                                   | Closed. On the ASA it stays open until Saturday unless Soo-ah removes it.                                                       | At once    |
| 3   | **Keep unexplained traffic blocked?** (a) BPTDC03, BPTSQL1 and BPTNAS1 all contact 192.0.2.221 and .222 on the same days, every fourth day. Treat this as a possible intrusion until Scott can explain it; next due 18 and 22 August. (b) BPTCCM2 contacts 192.0.2.210 on Sundays at 03:00, perhaps a licence check (Svetlana). (c) Allentown desk 10.30.10.57 read about 5 MB from the job database on 8 and 22 July (Aaron). | All blocked. If an owner shows a business need by Friday, I add a rule before the load.                                         | Fri 21 Aug |
| 4   | **Remove the direct Harborline path on Wed 26 August,** once Svetlana confirms Tuesday's file came through the relay? EX-26-011 and the bank's acceptance of our old address both end on 31 August, so there is no fallback after that.                                                                                                                                                                                        | Both paths allowed. Direct path marked to end 31 August.                                                                        | Tue 18 Aug |
| 5   | **Renew two exceptions before the freeze starts on 20 November?** VNC for Kernbach ends 31 December, inserter boot (TFTP) ends 31 January. Inserters cannot start without TFTP.                                                                                                                                                                                                                                                | Both allowed, with those end dates.                                                                                             | Mid-Nov    |

#### What has to be done before we load the file

| **What**                                                                                                         | **Why**                                                                                                                                                                                   | **Who**                | **By** |
|------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|--------|
| Add **203.0.113.12 and 203.0.113.14** to V_OUTSIDE in keepalived, on both hosts                                  | Without .14 Sunday's 05:00 card archive to Harborline fails. Without .12 the pushes to Naugatuck River, Candlewood, Lordship and Tri-State fail. Both would show only after you say keep. | Scott                  | Wed 19 |
| Load nf_conntrack, nf_conntrack_ftp, nf_nat_ftp and nf_conntrack_tftp at boot (/etc/modules-load.d)              | The file loads without nf_nat_ftp, but the water file would not arrive. Without nf_conntrack at boot, our connection timeouts are not applied after a restart.                            | Scott                  | Wed 19 |
| Lab run with this file: all three tunnels up, traffic through them, one failover                                 | I could not test real tunnel encryption or failover. The lab has only run with an empty ruleset.                                                                                          | Scott                  | Thu 20 |
| Switch monitoring from the ASA to the new hosts (port 9100), and add both hosts to the inventory                 | They do not answer SNMP, and the ASA's flow export to BPTLOG1 ends.                                                                                                                       | Soo-ah                 | Fri 21 |
| Tell Stratfield and Greenfield Hill to switch off their old jobs. Book the people named below for Saturday night | Their jobs will start to fail. The floor closes at 21:30, so nothing there runs unless somebody starts it.                                                                                | Linda, Carol, Svetlana | Fri 21 |

#### What we test before you say keep (decision at 00:30)

| **When** | **Test**                                                                                                                                                                                                                                 | **Who**                |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| 22:40    | One host is master, the other standby. Master holds all eight outside addresses. Three tunnels up; job database mirror in step; BPTCCM1 logs in to Nutmeg Shoreline.                                                                     | Scott, Aaron, Svetlana |
| 22:50    | **Floor:** restart one inserter of each model and let it boot. One handheld gets an address and scans a job. One press prints. One camera image is saved. Inserter reporting shows at Kernbach, and their engineer can log in.           | Carol, Aaron           |
| 23:00    | **Files out:** BPTCXFR1 logs in to Harborline by the direct path. BPTPUSH1 logs in to Naugatuck River, Candlewood and Long Ridge. Card files are collected from the edge. One card statement reaches the spool.                          | Svetlana, Tiffany      |
| 23:00    | **ERP:** open the job costing session. The connection table must show 12 hours for it, not one.                                                                                                                                          | ERP team, Scott        |
| 23:15    | **Portal** opens from outside and from an office desk. One proof notice goes out by mail. Jump hosts reach a server in each network.                                                                                                     | Svetlana, Scott        |
| 23:30    | **Housatonic Water file arrives** and reaches the MFT core. It is the real file for Sunday's print; in July it came between 23:00 and midnight. Merritt's hourly file arrives at 23:00 and 00:00, and their return file leaves at 00:20. | Svetlana               |
| 00:05    | **Failover** to the second host and back, with a session open. Then read the drop log: nothing in it that we cannot explain. Expected: the presses calling 198.51.100.240, which the ASA blocks today too.                               | Scott, Soo-ah          |

**Roll back** if any of these fails and is not fixed by 00:30. Some things can only be seen later, so somebody should watch them: backup copy to Allentown Sunday 03:00, Harborline archive and floor restart Sunday 05:00, first scheduled pushes Monday from 02:30, all inserters Monday 05:00, ERP Monday 06:00.

**Harborline relay.** The bank accepts our new address from Monday 24 August 08:00. Svetlana tests a login then, and moves the job for Tuesday 05:00. I issue a new file on 26 August without the direct path, and another by 9 November when Housatonic Water moves to SFTP.

**What I assumed.** The inventory lists no SSH for inserters INS-10 to 14, but Kernbach used it on two of them in July and Carol asks for it, so it is open to all fourteen. Allentown staff use our job tracker, which no register shows; I allowed their network, 10.30.10.0/24. The July summary does not record ping; I allowed it from monitoring and the jump hosts, not into card data.

**How the file was checked.** I loaded it on a test machine and sent it 135 test connections, then replayed the July connection summary against it. All that worked in July still works with the same addresses, except what this note and the disposition sheet list as removed. The test machine runs nftables 1.0.9, not the 1.1.3 on our hosts, and tunnel traffic was simulated.

## nftables.conf

[Open the file](output/nftables.conf) · CONF file, 33 KB

```
#!/usr/sbin/nft -f
#
# /etc/nftables.conf   bpt-fw-a and bpt-fw-b (same file on both)
# Change CHG-26-0833. Written to SEC-STD-014 v3.1. Replaces bpt-prod-fw (ASA 5525-X).
#
# How to read it
#   Everything is dropped unless a rule below allows it, to the firewall and through it.
#   Each rule has an ID. rule-disposition.xlsx uses the same IDs.
#     FW    plumbing        IN    to the firewall itself      DNAT / SNAT  address translation
#     INET  from Internet   ALT   from Allentown tunnel       NSCU / KERN  from those tunnels
#     DMZ, CORP, FLR, PRD, CDE, MGT   from that network
#   Filter rules see real server addresses (after DNAT, before SNAT).
#   "ENDS date" in a comment: the rule must be removed or its exception renewed by that date.
#
# Rules that end
#   2026-08-31  CDE-01 and SNAT-06 (EX-26-011). Remove once the relay has delivered one file.
#   2026-11-19  DNAT-02, FW-11, INET-04, PRD-02 (EX-25-031, expired 2026-06-30, needs renewal)
#   2026-12-31  KERN-02 (EX-26-007)
#   2027-01-31  FW-12, FLR-03 (EX-26-002)
#   2027-03-31  FLR-05 (EX-26-004)
#
# Needs on the host before this file is used:
#   /etc/modules-load.d/bpt-fw.conf: nf_conntrack nf_conntrack_ftp nf_nat_ftp nf_conntrack_tftp
#   keepalived V_OUTSIDE must also hold 203.0.113.12 and 203.0.113.14

flush ruleset

define IF_OUT   = "ens1f0"
define IF_DMZ   = "bond0.40"
define IF_FLOOR = "bond0.60"
define IF_CORP  = "bond0.70"
define IF_PROD  = "bond0.80"
define IF_CDE   = "bond0.90"
define IF_MGMT  = "bond0.99"
define IF_SYNC  = "ens3f1"

# DMZ
define MFTE1   = 10.20.40.10
define FTP1    = 10.20.40.12
define PRF1    = 10.20.40.20
define SMTPR1  = 10.20.40.25
# prod
define SQL1    = 10.20.80.21
define JOBT1   = 10.20.80.22
define PUSH1   = 10.20.80.31
define MFTC1   = 10.20.80.35
define TFTP1   = 10.20.80.40
define SPOOL1  = 10.20.80.41
define KMS1    = 10.20.80.44      # was called RIP2 on the ASA; address reused 12 May 2026
define CCM1    = 10.20.80.50
define NAS1    = 10.20.80.60
define WSUS1   = 10.20.80.65
define ADR1    = 10.20.80.70
# card data
define CXFR1   = 10.20.90.15
define CCMP1   = 10.20.90.20
define CWEB1   = 10.20.90.30
# management
define MON1    = 10.20.99.20
define LOG1    = 10.20.99.25
define BKP1    = 10.20.99.30
define MIR1    = 10.20.99.35
define VUL1    = 10.20.99.40
# corporate
define CORP_DHCP = 10.10.1.10
define CORP_MAIL = 10.10.1.25
define ERP1      = 10.10.1.60
# Allentown
define ALTDC01   = 10.30.80.11
define ALTSQL1   = 10.30.80.21
define ALTBKP1   = 10.30.80.30
define ALTMFTC1  = 10.30.80.35
define ALTNAS1   = 10.30.80.60
# clients, partners, suppliers
define HVRW      = 198.51.100.58
define HARBORLINE = 192.0.2.66
define MAILFILTER = 198.51.100.77
define IDP       = 192.0.2.200
define CCM1_NSCU = 172.31.250.10
define KERN_ENG  = 192.168.150.10
define KERN_IOT  = 192.168.150.20
define KERN_FIRM = 192.168.150.22

table inet fw {

    # ---------------------------------------------------------------- objects

    ct helper ftp_hvrw {
        type "ftp" protocol tcp
        l3proto ip
    }

    ct helper tftp_boot {
        type "tftp" protocol udp
        l3proto ip
    }

    # ERP job costing session sits idle for most of a shift (ASA class CM-LONG-IDLE)
    ct timeout erp_idle {
        protocol tcp
        l3proto ip
        policy = { established : 43200 }
    }

    # ---------------------------------------------------------------- groups

    set private_nets {
        type ipv4_addr; flags interval
        comment "RFC 1918, loopback, link-local"
        elements = { 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 127.0.0.0/8, 169.254.0.0/16 }
    }
    set vpn_peers {
        type ipv4_addr
        comment "Allentown, Nutmeg Shoreline, Kernbach"
        elements = { 198.51.100.66, 192.0.2.130, 198.51.100.200 }
    }
    set fw_nodes {
        type ifname . ipv4_addr
        comment "bpt-fw-a and bpt-fw-b own addresses, for VRRP"
        elements = { "ens1f0"   . 203.0.113.61, "ens1f0"   . 203.0.113.62,
                     "bond0.40" . 10.20.40.4,   "bond0.40" . 10.20.40.5,
                     "bond0.60" . 10.20.60.4,   "bond0.60" . 10.20.60.5,
                     "bond0.70" . 10.20.70.4,   "bond0.70" . 10.20.70.5,
                     "bond0.80" . 10.20.80.4,   "bond0.80" . 10.20.80.5,
                     "bond0.90" . 10.20.90.4,   "bond0.90" . 10.20.90.5,
                     "bond0.99" . 10.20.99.4,   "bond0.99" . 10.20.99.5 }
    }

    set clients_sftp {
        type ipv4_addr
        comment "FSSB NREC SDP ASBT MTPS LROA SPTC CWG TMBC SCF"
        elements = { 198.51.100.10, 198.51.100.18, 198.51.100.26, 198.51.100.42, 198.51.100.50,
                     192.0.2.10, 192.0.2.18, 192.0.2.26, 192.0.2.34, 192.0.2.42 }
    }
    set clients_ftps {
        type ipv4_addr
        comment "KHA RLA"
        elements = { 192.0.2.50, 192.0.2.58 }
    }
    set clients_return {
        type ipv4_addr
        comment "return files: FSSB MTPS RLA"
        elements = { 198.51.100.11, 198.51.100.51, 192.0.2.59 }
    }
    set push_from_12 {
        type ipv4_addr
        comment "accept us only from 203.0.113.12: NREC CWG TSUP LPB"
        elements = { 198.51.100.19, 192.0.2.27, 198.51.100.210, 198.51.100.220 }
    }

    set dmz_servers {
        type ipv4_addr
        comment "MFTE1 FTP1 PRF1 SMTPR1"
        elements = { 10.20.40.10, 10.20.40.12, 10.20.40.20, 10.20.40.25 }
    }
    set prod_servers {
        type ipv4_addr
        comment "DC03 DC04 SQL1 JOBT1 PUSH1 MFTC1 TFTP1 SPOOL1 KMS1 CCM1 CCM2 NAS1 WSUS1 ADR1"
        elements = { 10.20.80.11, 10.20.80.12, 10.20.80.21, 10.20.80.22, 10.20.80.31,
                     10.20.80.35, 10.20.80.40, 10.20.80.41, 10.20.80.44, 10.20.80.50,
                     10.20.80.51, 10.20.80.60, 10.20.80.65, 10.20.80.70 }
    }
    set cde_servers {
        type ipv4_addr
        comment "CXFR1 CCMP1 CSQL1 CWEB1"
        elements = { 10.20.90.15, 10.20.90.20, 10.20.90.21, 10.20.90.30 }
    }
    set mgmt_hosts {
        type ipv4_addr
        comment "JMP1 JMP2 MON1 LOG1 BKP1 MIR1 VUL1"
        elements = { 10.20.99.10, 10.20.99.11, 10.20.99.20, 10.20.99.25, 10.20.99.30,
                     10.20.99.35, 10.20.99.40 }
    }
    set jump_hosts {
        type ipv4_addr
        comment "JMP1 JMP2"
        elements = { 10.20.99.10, 10.20.99.11 }
    }
    set dcs {
        type ipv4_addr
        comment "DC03 DC04: prod domain, DNS, time"
        elements = { 10.20.80.11, 10.20.80.12 }
    }
    set ccm {
        type ipv4_addr
        comment "CCM1 CCM2: composition"
        elements = { 10.20.80.50, 10.20.80.51 }
    }
    set mail_senders {
        type ipv4_addr
        comment "JOBT1 PUSH1 CCM1 CCM2 WSUS1"
        elements = { 10.20.80.22, 10.20.80.31, 10.20.80.50, 10.20.80.51, 10.20.80.65 }
    }
    set hide_behind_5 {
        type ipv4_addr
        comment "PRF1 DC03 DC04 PUSH1 WSUS1 ADR1 MIR1"
        elements = { 10.20.40.20, 10.20.80.11, 10.20.80.12, 10.20.80.31, 10.20.80.65,
                     10.20.80.70, 10.20.99.35 }
    }
    set corp_dns {
        type ipv4_addr
        comment "corporate DNS"
        elements = { 10.10.1.10, 10.10.1.11 }
    }
    set alt_hosts {
        type ipv4_addr
        comment "Allentown servers and floor switches in the inventory"
        elements = { 10.30.80.11, 10.30.80.21, 10.30.80.30, 10.30.80.35, 10.30.80.60,
                     10.30.60.21, 10.30.60.22 }
    }
    set alt_monitored {
        type ipv4_addr
        comment "ALTDC01 ALTSQL1 ALTNAS1 ALT-SW1 ALT-SW2"
        elements = { 10.30.80.11, 10.30.80.21, 10.30.80.60, 10.30.60.21, 10.30.60.22 }
    }

    set inserters {
        type ipv4_addr
        comment "INS-01 to INS-14, Kernbach"
        elements = { 10.20.60.21, 10.20.60.22, 10.20.60.23, 10.20.60.24, 10.20.60.25,
                     10.20.60.26, 10.20.60.27, 10.20.60.28, 10.20.60.29, 10.20.60.30,
                     10.20.60.31, 10.20.60.32, 10.20.60.33, 10.20.60.34 }
    }
    set presses {
        type ipv4_addr
        comment "PRS-01 to PRS-08"
        elements = { 10.20.60.51, 10.20.60.52, 10.20.60.53, 10.20.60.54,
                     10.20.60.55, 10.20.60.56, 10.20.60.57, 10.20.60.58 }
    }
    set cameras {
        type ipv4_addr
        comment "CAM-01 to CAM-06"
        elements = { 10.20.60.71, 10.20.60.72, 10.20.60.73, 10.20.60.74, 10.20.60.75, 10.20.60.76 }
    }
    set floor_devices {
        type ipv4_addr; flags interval
        comment "inserters, presses, cameras"
        elements = { 10.20.60.21-10.20.60.34, 10.20.60.51-10.20.60.58, 10.20.60.71-10.20.60.76 }
    }
    set handhelds {
        type ipv4_addr; flags interval
        comment "handheld scanner DHCP range"
        elements = { 10.20.61.100-10.20.61.180 }
    }

    # ---------------------------------------------------------------- before connection tracking

    chain raw_pre {
        type filter hook prerouting priority raw; policy accept;

        meta nfproto ipv6 limit rate 2/second burst 10 packets log prefix "FW-DROP-V6 " comment "FW-01 log, owner S Singh: IPv6 is not used"
        meta nfproto ipv6 counter drop comment "FW-01 owner S Singh: IPv6 is not used (std 2.3)"

        # Tunnel traffic comes in on ens1f0 too, with private addresses, after decryption. It must pass here.
        iifname $IF_OUT meta ipsec missing ip saddr @private_nets limit rate 5/second burst 20 packets log prefix "FW-DROP-SPOOF " comment "FW-02 log, owner S Singh: private source from Internet"
        iifname $IF_OUT meta ipsec missing ip saddr @private_nets counter drop comment "FW-02 owner S Singh: private source from Internet (std 2.4)"

        # JOBT1 has a second NIC on the floor (10.20.61.22) and answers there, so replies never pass this box.
        # Tracked, the second packet of every session would be 'invalid'. ASA class CM-JOBT did the same.
        iifname $IF_FLOOR ip saddr 10.20.60.0/23 ip daddr $JOBT1 tcp dport { 443, 7310 } counter notrack comment "FW-03 owner A Pruitt: job tracker answers direct on floor NIC, do not track"
    }

    # ---------------------------------------------------------------- translation, inbound

    chain nat_pre {
        type nat hook prerouting priority dstnat; policy accept;

        iifname $IF_OUT ip daddr 203.0.113.10 tcp dport { 21, 22, 50000-50199 } counter dnat ip to $MFTE1 comment "DNAT-01 owner S Kaplan: client SFTP and FTPS to MFT edge"
        iifname $IF_OUT ip saddr $HVRW ip daddr 203.0.113.21 tcp dport 21 counter dnat ip to $FTP1 comment "DNAT-02 owner S Kaplan: HVRW FTP. EX-25-031 renewal pending, ENDS 2026-11-19"
        iifname $IF_OUT ip daddr 203.0.113.20 tcp dport 443 counter dnat ip to $PRF1:8443 comment "DNAT-03 owner S Kaplan: proof portal, public"
        iifname $IF_CORP ip saddr 10.10.0.0/16 ip daddr 203.0.113.20 tcp dport 443 counter dnat ip to $PRF1:8443 comment "DNAT-04 owner S Kaplan: proof portal by public name from corporate"
        iifname $IF_OUT ip saddr $MAILFILTER ip daddr 203.0.113.25 tcp dport 25 counter dnat ip to $SMTPR1 comment "DNAT-05 owner S Singh: bounces from mail filter"
        iifname $IF_OUT meta ipsec exists ip saddr { 172.22.5.18, 172.22.5.19 } ip daddr $CCM1_NSCU tcp dport 8443 counter dnat ip to $CCM1 comment "DNAT-06 owner S Kaplan: NSCU knows CCM1 as 172.31.250.10"
    }

    # ---------------------------------------------------------------- to the firewall itself

    chain input {
        type filter hook input priority filter; policy drop;

        iifname "lo" counter accept comment "IN-01 owner S Ryan: loopback"
        ct state established counter accept comment "IN-02 owner S Ryan: replies to the firewall's own traffic"
        ct state related icmp type { destination-unreachable, time-exceeded, parameter-problem } counter accept comment "IN-03 owner S Ryan: ICMP errors for own traffic, incl. tunnel path MTU"
        ct state invalid counter drop comment "IN-04 owner S Ryan: packets that fit no connection"

        iifname . ip saddr @fw_nodes ip daddr 224.0.0.18 ip protocol vrrp counter accept comment "IN-05 owner S Ryan: VRRP between the two nodes. Blocked = both go master"
        iifname $IF_SYNC ip saddr { 192.168.254.1, 192.168.254.2 } ip daddr { 192.168.254.1, 192.168.254.2 } udp dport 3780 counter accept comment "IN-06 owner S Ryan: conntrackd state sync"

        # 4500 as well as 500: strongSwan moves to 4500 by default even where there is no NAT
        iifname $IF_OUT ip saddr @vpn_peers ip daddr 203.0.113.2 udp dport { 500, 4500 } counter accept comment "IN-07 owner S Singh: IKE, three tunnel peers only"
        iifname $IF_OUT ip saddr @vpn_peers ip daddr 203.0.113.2 ip protocol esp counter accept comment "IN-08 owner S Singh: ESP, three tunnel peers only"

        iifname $IF_MGMT ip saddr @jump_hosts ip daddr { 10.20.99.1, 10.20.99.4, 10.20.99.5 } tcp dport 22 counter accept comment "IN-09 owner S Ryan: SSH admin from jump hosts only (std 5.1, 5.2)"
        iifname $IF_MGMT ip saddr $MON1 ip daddr { 10.20.99.4, 10.20.99.5 } tcp dport 9100 counter accept comment "IN-10 owner S Singh: node exporter to monitoring"
        iifname $IF_MGMT ip saddr { 10.20.99.10, 10.20.99.11, $MON1 } ip daddr { 10.20.99.1, 10.20.99.4, 10.20.99.5 } icmp type echo-request counter accept comment "IN-11 owner S Singh: ping from jump hosts and monitoring"

        iifname $IF_FLOOR ip saddr 0.0.0.0 ip daddr 255.255.255.255 udp sport 68 udp dport 67 counter accept comment "IN-12 owner S Ryan: handheld DHCP request to relay"
        iifname $IF_FLOOR ip saddr @handhelds ip daddr { 255.255.255.255, 10.20.60.1 } udp sport 68 udp dport 67 counter accept comment "IN-13 owner S Ryan: handheld DHCP rebind to relay"
        iifname $IF_CORP ip saddr $CORP_DHCP ip daddr { 10.20.60.1, 10.20.60.4, 10.20.60.5, 10.20.70.2, 10.20.70.4, 10.20.70.5 } udp sport 67 udp dport 67 counter accept comment "IN-14 owner S Ryan: DHCP server answers to relay"

        iifname $IF_OUT limit rate 5/second burst 20 packets log prefix "FW-DROP-IN-OUT " comment "IN-98 log, owner S Singh: dropped, from Internet (std 2.5)"
        iifname != $IF_OUT limit rate 10/second burst 40 packets log prefix "FW-DROP-IN-INT " comment "IN-98 log, owner S Singh: dropped, from inside (std 2.5)"
        counter drop comment "IN-99 owner S Singh: default drop to the firewall (std 2.1)"
    }

    chain output {
        type filter hook output priority filter; policy accept;
        meta nfproto ipv6 counter drop comment "FW-04 owner S Ryan: no IPv6 out. Other own traffic allowed (std 2.2)"
    }

    # ---------------------------------------------------------------- through the firewall

    chain mss {
        type filter hook forward priority mangle; policy accept;
        # ASA: sysopt connection tcpmss 1350. Keeps large copies whole inside the tunnels.
        oifname $IF_OUT tcp flags & (syn | rst) == syn tcp option maxseg size > 1350 counter tcp option maxseg size set 1350 comment "FW-05 owner S Singh: TCP MSS 1350 outbound and tunnels"
        iifname $IF_OUT tcp flags & (syn | rst) == syn tcp option maxseg size > 1350 counter tcp option maxseg size set 1350 comment "FW-06 owner S Singh: TCP MSS 1350 inbound and tunnels"
    }

    chain forward {
        type filter hook forward priority filter; policy drop;

        ct state established counter accept comment "FW-10 owner S Singh: packets of connections already allowed"
        ct state related ct helper "ftp" ip saddr { $HVRW, $FTP1 } ip daddr { $HVRW, $FTP1 } counter accept comment "FW-11 owner S Kaplan: HVRW FTP data. EX-25-031 renewal pending, ENDS 2026-11-19"
        ct state related ct helper "tftp" ip saddr $TFTP1 ip daddr @inserters counter accept comment "FW-12 owner C Lynch: inserter boot data. EX-26-002 ENDS 2027-01-31"
        ct state related icmp type { destination-unreachable, time-exceeded, parameter-problem } counter accept comment "FW-13 owner S Singh: ICMP errors for allowed connections"
        ct state invalid limit rate 2/second burst 10 packets log prefix "FW-DROP-INVALID " comment "FW-14 log, owner S Singh: packets that fit no connection"
        ct state invalid counter drop comment "FW-14 owner S Singh: packets that fit no connection"

        # Internet side. Only packets that came through a DNAT rule get as far as INET rules.
        iifname $IF_OUT meta ipsec missing ct status dnat jump from_internet comment "FW-15 owner S Singh: published services"
        # Tunnels. A tunnel is transport; each flow still needs a rule (std 7.2).
        iifname $IF_OUT meta ipsec exists ip saddr 10.30.0.0/16 jump from_allentown comment "FW-16 owner S Singh: Allentown tunnel"
        iifname $IF_OUT meta ipsec exists ip saddr 172.22.5.0/24 jump from_nscu comment "FW-17 owner S Singh: Nutmeg Shoreline tunnel"
        iifname $IF_OUT meta ipsec exists ip saddr 192.168.150.0/24 jump from_kernbach comment "FW-18 owner S Singh: Kernbach tunnel"

        iifname vmap { $IF_DMZ : jump from_dmz, $IF_CORP : jump from_corp, $IF_FLOOR : jump from_floor, $IF_PROD : jump from_prod, $IF_CDE : jump from_cde, $IF_MGMT : jump from_mgmt } comment "FW-19 owner S Singh: one chain per internal network"

        iifname $IF_OUT limit rate 5/second burst 20 packets log prefix "FW-DROP-FWD-OUT " comment "FW-98 log, owner S Singh: dropped, from Internet (std 2.5)"
        iifname != $IF_OUT limit rate 10/second burst 40 packets log prefix "FW-DROP-FWD-INT " comment "FW-98 log, owner S Singh: dropped, from inside (std 2.5)"
        counter drop comment "FW-99 owner S Singh: default drop through the firewall (std 2.1)"
    }

    chain from_internet {
        ip saddr @clients_sftp ip daddr $MFTE1 tcp dport 22 counter accept comment "INET-01 owner S Kaplan: client deliveries, SFTP"
        ip saddr @clients_ftps ip daddr $MFTE1 tcp dport 21 counter accept comment "INET-02 owner S Kaplan: client deliveries, FTPS control"
        ip saddr @clients_ftps ip daddr $MFTE1 tcp dport 50000-50199 counter accept comment "INET-03 owner S Kaplan: client deliveries, FTPS passive data"
        ip saddr $HVRW ip daddr $FTP1 tcp dport 21 ct helper set "ftp_hvrw" counter accept comment "INET-04 owner S Kaplan: HVRW nightly FTP. EX-25-031 renewal pending, ENDS 2026-11-19"
        ip daddr $PRF1 tcp dport 8443 counter accept comment "INET-05 owner S Kaplan: proof portal, public"
        ip saddr $MAILFILTER ip daddr $SMTPR1 tcp dport 25 counter accept comment "INET-06 owner S Singh: bounces from mail filter"
    }

    chain from_allentown {
        ip saddr $ALTDC01 ip daddr @dcs tcp dport { 53, 88, 135, 389, 445, 3268, 49152-65535 } counter accept comment "ALT-01 owner S Ryan: domain controller replication, TCP and RPC"
        ip saddr $ALTDC01 ip daddr @dcs udp dport { 53, 88, 123, 389 } counter accept comment "ALT-02 owner S Ryan: domain controller replication, UDP"
        ip saddr $ALTSQL1 ip daddr $SQL1 tcp dport 5022 counter accept comment "ALT-03 owner A Pruitt: job database mirror, TX-170"
        ip saddr 10.30.10.0/24 ip daddr $JOBT1 tcp dport 443 counter accept comment "ALT-04 owner A Pruitt: Allentown staff use the job tracker"
        ip saddr $ALTMFTC1 ip daddr $MFTC1 tcp dport 22 counter accept comment "ALT-05 owner S Kaplan: DR failback copy, TX-174, next 17 Oct 2026"
    }

    chain from_nscu {
        ip saddr { 172.22.5.18, 172.22.5.19 } ip daddr $CCM1 tcp dport 8443 counter accept comment "NSCU-01 owner S Kaplan: composition status queries, TX-146"
    }

    chain from_kernbach {
        ip saddr $KERN_ENG ip daddr @inserters tcp dport 3389 counter accept comment "KERN-01 owner C Lynch: Kernbach support, inserter controllers"
        ip saddr $KERN_ENG ip daddr @inserters tcp dport 5900 counter accept comment "KERN-02 owner C Lynch: Kernbach support, operator screens. EX-26-007 ENDS 2026-12-31"
        ip saddr $KERN_ENG ip daddr @inserters tcp dport 22 counter accept comment "KERN-03 owner C Lynch: Kernbach support, inserter drives"
    }

    chain from_dmz {
        ip saddr $MFTE1 ip daddr $MFTC1 tcp dport 8022 counter accept comment "DMZ-01 owner S Kaplan: MFT edge to core"
        ip saddr $PRF1 ip daddr @ccm tcp dport 8443 counter accept comment "DMZ-02 owner S Kaplan: portal to composition API"
        ip saddr @dmz_servers ip daddr @dcs udp dport { 53, 123 } counter accept comment "DMZ-03 owner S Ryan: DNS and time"
        ip saddr @dmz_servers ip daddr @dcs tcp dport 53 counter accept comment "DMZ-04 owner S Ryan: DNS over TCP"
        ip saddr @dmz_servers ip daddr $LOG1 tcp dport 6514 counter accept comment "DMZ-05 owner S Singh: logs to collector"
        ip saddr @dmz_servers ip daddr $MIR1 tcp dport 443 counter accept comment "DMZ-06 owner S Ryan: Linux packages"
        oifname $IF_OUT ip saddr $MFTE1 ip daddr @clients_return tcp dport 22 counter accept comment "DMZ-07 owner S Kaplan: return files to clients, TX-102 116 133"
        oifname $IF_OUT ip saddr $MFTE1 ip daddr $HARBORLINE tcp dport 22 counter accept comment "DMZ-08 owner S Kaplan: Harborline relay, edge to bank"
        oifname $IF_OUT ip saddr $SMTPR1 ip daddr != @private_nets tcp dport 25 counter accept comment "DMZ-09 owner S Singh: outbound proof notices"
        oifname $IF_OUT ip saddr $PRF1 ip daddr $IDP tcp dport 443 counter accept comment "DMZ-10 owner S Kaplan: portal sign-on provider"
    }

    chain from_corp {
        ip saddr 10.10.40.0/24 ip daddr $CWEB1 tcp dport 443 counter accept comment "CORP-01 owner T Duncan: card operations console"
        ip saddr $ERP1 ip daddr $SQL1 tcp dport 1433 ct timeout set "erp_idle" counter accept comment "CORP-02 owner A Pruitt: ERP job costing, 12 h idle allowed, TX-186"
        ip saddr 10.10.20.0/24 ip daddr $JOBT1 tcp dport 443 counter accept comment "CORP-03 owner A Pruitt: client services use the job tracker"
        ip saddr 10.10.30.0/24 ip daddr @ccm tcp dport 8443 counter accept comment "CORP-04 owner S Kaplan: prepress to composition"
        ip saddr 10.10.30.0/24 ip daddr $NAS1 tcp dport 445 counter accept comment "CORP-05 owner S Ryan: prepress to print archive"
        ip saddr 10.10.5.0/24 ip daddr @jump_hosts tcp dport { 22, 3389 } counter accept comment "CORP-06 owner S Ryan: IT desks to jump hosts"
        ct status dnat ip saddr 10.10.0.0/16 ip daddr $PRF1 tcp dport 8443 counter accept comment "CORP-07 owner S Kaplan: staff use the portal by its public name"
        ip saddr 10.10.6.0/24 ip daddr @cameras tcp dport 443 counter accept comment "CORP-08 owner C Lynch: QA camera review"
    }

    chain from_floor {
        ct state untracked ip saddr @floor_devices ip daddr $JOBT1 tcp dport 7310 counter accept comment "FLR-01 owner A Pruitt: device events to job tracker"
        ct state untracked ip saddr { 10.20.60.21-10.20.60.34, 10.20.60.51-10.20.60.58, 10.20.60.71-10.20.60.76, 10.20.61.100-10.20.61.180 } ip daddr $JOBT1 tcp dport 443 counter accept comment "FLR-02 owner A Pruitt: job tracker web page, devices and handhelds"
        ip saddr @inserters ip daddr $TFTP1 udp dport 69 ct helper set "tftp_boot" counter accept comment "FLR-03 owner C Lynch: inserter boot, TX-180. EX-26-002 ENDS 2027-01-31"
        ip saddr @presses ip daddr $SPOOL1 tcp dport 8010 counter accept comment "FLR-04 owner A Pruitt: press status to spool"
        ip saddr @cameras ip daddr $NAS1 tcp dport 445 counter accept comment "FLR-05 owner C Lynch: camera images, SMBv1, TX-184. EX-26-004 ENDS 2027-03-31"
        ip saddr { 10.20.60.21-10.20.60.34, 10.20.60.51-10.20.60.58, 10.20.60.71-10.20.60.76, 10.20.61.100-10.20.61.180 } ip daddr @dcs udp dport { 53, 123 } counter accept comment "FLR-06 owner S Ryan: DNS and time, devices and handhelds"
        ip saddr @floor_devices ip daddr $LOG1 udp dport 514 counter accept comment "FLR-07 owner S Singh: device logs to collector"
        ip saddr @presses ip daddr $CORP_MAIL tcp dport 25 counter accept comment "FLR-08 owner S Singh: press alerts by mail"
        oifname $IF_OUT ip saddr @inserters ip daddr $KERN_IOT tcp dport 8883 counter accept comment "FLR-09 owner C Lynch: inserter reporting to Kernbach broker"
        oifname $IF_OUT ip saddr @inserters ip daddr $KERN_FIRM tcp dport 443 counter accept comment "FLR-10 owner C Lynch: inserter firmware from Kernbach"
        ip saddr @handhelds ip daddr $CORP_DHCP udp sport 68 udp dport 67 counter accept comment "FLR-11 owner S Ryan: handheld DHCP renewal goes direct to server"
    }

    chain from_prod {
        ip saddr $MFTC1 ip daddr $MFTE1 tcp dport 8022 counter accept comment "PRD-01 owner S Kaplan: MFT core to edge"
        ip saddr $MFTC1 ip daddr $FTP1 tcp dport 22 counter accept comment "PRD-02 owner S Kaplan: core collects HVRW files. Ends with HVRW FTP, ENDS 2026-11-19"
        ip saddr $SPOOL1 ip daddr @presses tcp dport 5001 counter accept comment "PRD-03 owner A Pruitt: print streams to presses, TX-182"
        ip saddr @dcs ip daddr @corp_dns meta l4proto { tcp, udp } th dport 53 counter accept comment "PRD-04 owner S Ryan: DNS forwarding to corporate"
        ip saddr @mail_senders ip daddr $CORP_MAIL tcp dport 25 counter accept comment "PRD-05 owner S Singh: server notices by mail"
        oifname $IF_OUT ip saddr @dcs ip daddr 192.0.2.123 udp dport 123 counter accept comment "PRD-06 owner S Ryan: time source for the whole plant"
        oifname $IF_OUT ip saddr $WSUS1 ip daddr { 198.51.100.180, 198.51.100.181 } tcp dport 443 counter accept comment "PRD-07 owner S Ryan: Windows patch upstream"
        oifname $IF_OUT ip saddr $ADR1 ip daddr 198.51.100.150 tcp dport 443 counter accept comment "PRD-08 owner A Pruitt: monthly address update, TX-152"
        oifname $IF_OUT ip saddr $PUSH1 ip daddr { 198.51.100.19, 192.0.2.27, 198.51.100.220 } tcp dport 22 counter accept comment "PRD-09 owner S Kaplan: pushes to NREC, CWG, Lordship, TX-105 124 150"
        oifname $IF_OUT ip saddr $PUSH1 ip daddr 198.51.100.210 tcp dport 2222 counter accept comment "PRD-10 owner S Kaplan: unclaimed property filing, quarterly, TX-160"
        oifname $IF_OUT ip saddr $PUSH1 ip daddr 192.0.2.11 tcp dport 22 counter accept comment "PRD-11 owner S Kaplan: push to LROA, leaves as .5, TX-119"
        oifname $IF_OUT ip saddr $PUSH1 ip daddr 192.0.2.180 tcp dport 22 counter accept comment "PRD-12 owner S Kaplan: year-end tax e-file, 15 Jan to 31 Mar, TX-162"
        oifname $IF_OUT ip saddr $CCM1 ip daddr 172.22.5.40 tcp dport 22 counter accept comment "PRD-13 owner S Kaplan: NSCU statement push by tunnel, TX-145"
        oifname $IF_OUT ip saddr @dcs ip daddr $ALTDC01 tcp dport { 53, 88, 135, 389, 445, 3268, 49152-65535 } counter accept comment "PRD-14 owner S Ryan: domain controller replication, TCP and RPC"
        oifname $IF_OUT ip saddr @dcs ip daddr $ALTDC01 udp dport { 53, 88, 123, 389 } counter accept comment "PRD-15 owner S Ryan: domain controller replication, UDP"
        oifname $IF_OUT ip saddr $SQL1 ip daddr $ALTSQL1 tcp dport 5022 counter accept comment "PRD-16 owner A Pruitt: job database mirror, TX-170"
        oifname $IF_OUT ip saddr $NAS1 ip daddr $ALTNAS1 tcp dport 445 counter accept comment "PRD-17 owner S Ryan: print archive copy, TX-171"
    }

    chain from_cde {
        # EX-26-011 requires this path to be logged
        oifname $IF_OUT ip saddr $CXFR1 ip daddr $HARBORLINE tcp dport 22 limit rate 10/second burst 20 packets log prefix "FW-EX-26-011 " comment "CDE-01 log, owner T Duncan: EX-26-011 ENDS 2026-08-31"
        oifname $IF_OUT ip saddr $CXFR1 ip daddr $HARBORLINE tcp dport 22 counter accept comment "CDE-01 owner T Duncan: Harborline direct, until relay proven. EX-26-011 ENDS 2026-08-31"
        ip saddr $CXFR1 ip daddr $MFTE1 tcp dport 8022 counter accept comment "CDE-02 owner T Duncan: collect card files from the edge, TX-141"
        ip saddr $CXFR1 ip daddr $MFTE1 tcp dport 22 counter accept comment "CDE-03 owner T Duncan: Harborline relay, card archive to edge"
        ip saddr $CCMP1 ip daddr $SPOOL1 tcp dport 631 counter accept comment "CDE-04 owner T Duncan: card statements to spool, TX-183"
        ip saddr @cde_servers ip daddr $KMS1 tcp dport 5696 counter accept comment "CDE-05 owner T Duncan: key server, KMIP"
        ip saddr @cde_servers ip daddr @dcs udp dport { 53, 123 } counter accept comment "CDE-06 owner S Ryan: DNS and time"
        ip saddr @cde_servers ip daddr @dcs tcp dport { 88, 135, 389, 445 } counter accept comment "CDE-07 owner S Ryan: domain logon"
        ip saddr @cde_servers ip daddr $WSUS1 tcp dport 8531 counter accept comment "CDE-08 owner S Ryan: Windows patches"
        ip saddr @cde_servers ip daddr $LOG1 tcp dport 6514 counter accept comment "CDE-09 owner S Singh: logs to collector"
        ip saddr $CXFR1 ip daddr $MIR1 tcp dport 443 counter accept comment "CDE-10 owner S Ryan: Linux packages, CXFR1 is the only Linux host"
    }

    chain from_mgmt {
        ip saddr @jump_hosts ip daddr @prod_servers tcp dport { 22, 3389, 5985 } counter accept comment "MGT-01 owner S Ryan: admin of prod servers (std 5.1)"
        ip saddr @jump_hosts ip daddr @dmz_servers tcp dport 22 counter accept comment "MGT-02 owner S Ryan: admin of DMZ servers (std 5.1)"
        ip saddr @jump_hosts ip daddr @cde_servers tcp dport { 22, 3389, 5985 } counter accept comment "MGT-03 owner T Duncan: admin of CDE servers (std 4.3)"
        ip saddr @jump_hosts ip daddr @inserters tcp dport 3389 counter accept comment "MGT-04 owner C Lynch: admin of inserter controllers (std 5.1)"
        oifname $IF_OUT ip saddr @jump_hosts ip daddr @alt_hosts tcp dport { 22, 3389, 5985 } counter accept comment "MGT-05 owner S Ryan: admin of Allentown servers and switches (std 5.1)"
        ip saddr @jump_hosts ip daddr $KMS1 tcp dport 8443 counter accept comment "MGT-06 owner T Duncan: key server admin console"
        ip saddr @jump_hosts ip daddr @dcs tcp dport { 88, 135, 389, 445 } counter accept comment "MGT-07 owner S Ryan: domain logon, jump hosts"
        ip saddr @mgmt_hosts ip daddr @dcs udp dport { 53, 123 } counter accept comment "MGT-08 owner S Ryan: DNS and time, management hosts"
        ip saddr $MON1 ip daddr { 10.20.40.10, 10.20.40.12, 10.20.40.20, 10.20.40.25, 10.20.60.21-10.20.60.34, 10.20.60.51-10.20.60.58, 10.20.60.71-10.20.60.76 } udp dport 161 counter accept comment "MGT-09 owner S Singh: SNMPv3, DMZ servers and floor devices"
        ip saddr $MON1 ip daddr @prod_servers udp dport 161 counter accept comment "MGT-10 owner S Singh: SNMPv3, prod servers"
        ip saddr $MON1 ip daddr @cde_servers udp dport 161 counter accept comment "MGT-11 owner S Singh: SNMPv3, CDE servers"
        oifname $IF_OUT ip saddr $MON1 ip daddr @alt_monitored udp dport 161 counter accept comment "MGT-12 owner S Singh: SNMPv3, Allentown"
        ip saddr $BKP1 ip daddr @cde_servers tcp dport { 1556, 13724 } counter accept comment "MGT-13 owner S Ryan: backup, CDE servers"
        ip saddr $BKP1 ip daddr @prod_servers tcp dport { 1556, 13724 } counter accept comment "MGT-14 owner S Ryan: backup, prod servers"
        ip saddr $BKP1 ip daddr { $MFTE1, $PRF1, $SMTPR1 } tcp dport { 1556, 13724 } counter accept comment "MGT-15 owner S Ryan: backup, DMZ servers"
        oifname $IF_OUT ip saddr $BKP1 ip daddr $ALTBKP1 tcp dport { 1556, 13724 } counter accept comment "MGT-16 owner S Ryan: weekly backup copy to Allentown, TX-172"
        oifname $IF_OUT ip saddr $MIR1 ip daddr 198.51.100.190 tcp dport 443 counter accept comment "MGT-17 owner S Ryan: Linux package upstream"
        ip saddr $VUL1 ip daddr 10.20.90.0/24 counter accept comment "MGT-18 owner T Duncan: vulnerability scanner, CDE (std 5.4)"
        ip saddr $VUL1 ip daddr { 10.20.40.0/24, 10.20.60.0/23, 10.20.70.0/29, 10.20.80.0/24, 10.10.0.0/16, 10.30.0.0/16 } counter accept comment "MGT-19 owner T Duncan: vulnerability scanner, other internal networks (std 5.4)"
        ip saddr { 10.20.99.10, 10.20.99.11, $MON1 } ip daddr { 10.20.40.0/24, 10.20.60.0/23, 10.20.80.0/24, 10.30.0.0/16 } icmp type echo-request counter accept comment "MGT-20 owner S Singh: ping from jump hosts and monitoring, not into CDE"
    }

    # ---------------------------------------------------------------- translation, outbound

    chain nat_post {
        type nat hook postrouting priority srcnat; policy accept;

        oifname $IF_OUT ip daddr { 10.30.0.0/16, 192.168.150.0/24 } counter accept comment "SNAT-01 owner S Singh: no translation to Allentown and Kernbach tunnels"
        oifname $IF_OUT ip saddr $CCM1 ip daddr 172.22.5.0/24 counter snat ip to $CCM1_NSCU comment "SNAT-02 owner S Kaplan: NSCU knows CCM1 as 172.31.250.10"
        oifname $IF_OUT ip saddr $MFTE1 counter snat ip to 203.0.113.10 comment "SNAT-03 owner S Kaplan: MFT edge, address on client allowlists"
        oifname $IF_OUT ip saddr $SMTPR1 counter snat ip to 203.0.113.25 comment "SNAT-04 owner S Singh: mail relay, address in SPF record"
        oifname $IF_OUT ip saddr $PUSH1 ip daddr @push_from_12 counter snat ip to 203.0.113.12 comment "SNAT-05 owner S Kaplan: four receivers accept us only from .12"
        oifname $IF_OUT ip saddr $CXFR1 ip daddr $HARBORLINE counter snat ip to 203.0.113.14 comment "SNAT-06 owner T Duncan: Harborline direct. EX-26-011 ENDS 2026-08-31"
        oifname $IF_OUT ip saddr @hide_behind_5 counter snat ip to 203.0.113.5 comment "SNAT-07 owner S Singh: general outbound address, listed hosts only"
    }

    chain guard_post {
        type filter hook postrouting priority srcnat + 10; policy accept;
        # If a tunnel is down, or an address was not translated, nothing private goes out to the ISP in clear.
        oifname $IF_OUT rt ipsec missing ip daddr @private_nets limit rate 2/second burst 10 packets log prefix "FW-DROP-NOTUNNEL " comment "FW-20 log, owner S Singh: tunnel traffic with no tunnel"
        oifname $IF_OUT rt ipsec missing ip daddr @private_nets counter drop comment "FW-20 owner S Singh: never send tunnel traffic in clear"
        oifname $IF_OUT rt ipsec missing ip saddr @private_nets counter drop comment "FW-21 owner S Singh: never send an untranslated private source"
    }
}
```

## rule-disposition.xlsx

[Open the file](output/rule-disposition.xlsx) · Excel workbook, 24 KB

**Sheet: Old lines**

| Old firewall: what happened to each line |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| bpt-prod-fw, export of 10 August 2026. 93 access-list entries and 16 NAT statements, in config order. Remarks left out. Kept 29, Narrowed 35, Replaced 19, Removed 22, Moved 4. |   |   |   |   |   |   |   |   |   |   |
| Kept = same traffic. Narrowed = fewer hosts or ports. Replaced = same purpose, done differently on nftables. Removed = not carried. Moved = now set in strongSwan. |   |   |   |   |   |   |   |   |   |   |
| Hits are since the ASA last restarted in March 2026. "Config line" is the line number in the show-run file. A line whose rule ends shows the date in the last column. |   |   |   |   |   |   |   |   |   |   |
| No. | Access list | Where applied | Config line | Old statement | Hits | What happened | Why | New rule | Owner of new rule | Ends |
| A01 | outside\_in | in, outside | 363 | permit tcp object-group CLIENTS-SFTP object MFT-EDGE1 eq ssh | 7698 | Narrowed | Ten active clients still deliver by SFTP. Greenfield Hill (198.51.100.34) is left out: contract ended 30 June, account disabled 10 July. Its machine still connects (243 times in July) and will now be dropped. Aspetuck shows no hits because it sends once a year, in January. | INET-01 | Svetlana Kaplan |   |
| A02 | outside\_in | in, outside | 365 | permit tcp object-group CLIENTS-FTPS object MFT-EDGE1 eq ftp | 679 | Kept | Kettletown and Ripton deliver by FTPS. This is the control connection. | INET-02 | Svetlana Kaplan |   |
| A03 | outside\_in | in, outside | 366 | permit tcp object-group CLIENTS-FTPS object MFT-EDGE1 range 50000 50199 | 1069 | Kept | Passive data ports for the same two clients. The session is encrypted, so the firewall cannot read the port and the range has to stay open to them. | INET-03 | Svetlana Kaplan |   |
| A04 | outside\_in | in, outside | 368 | permit tcp object HVRW object FTP-LEGACY eq ftp | 151 | Kept | Water bills arrive every night and print at 05:00. FTP needs an exception (std 6.1) and EX-25-031 ran out on 30 June 2026. Kept on the condition that the Director renews it before the load. Ends 2026-11-19. | INET-04, FW-11 | Svetlana Kaplan | 2026-11-19 |
| A05 | outside\_in | in, outside | 370 | permit tcp any object PROOF-PORTAL eq 8443 | 39527 | Kept | The proof portal is a public service, so "any" is allowed (std 3.1). | INET-05 | Svetlana Kaplan |   |
| A06 | outside\_in | in, outside | 371 | permit tcp any object PROOF-PORTAL eq www | 0 | Removed | No hits. Only port 443 is translated to the portal, so port 80 was never reachable. | none |   |   |
| A07 | outside\_in | in, outside | 372 | permit tcp any object PORTAL-OLD eq https | 143 | Removed | Old portal, retired and recycled 27 February 2026. The hits are Internet scans. | none |   |   |
| A08 | outside\_in | in, outside | 374 | permit tcp object STRATFIELD object RIP2 eq 8443 | 202 | Removed | Stratfield moved to SFTP on 18 April 2026 (INET-01). The RIP server is retired and its address now belongs to the key server BPTKMS1, so this line lets Stratfield's old script reach the key server admin console: 64 connections in July. Must not be carried. | none |   |   |
| A09 | outside\_in | in, outside | 376 | permit tcp object MAILFILTER object SMTP-RELAY eq smtp | 893 | Kept | The hosted mail filter returns bounces to the relay. | INET-06 | Soo-ah Singh |   |
| A10 | outside\_in | in, outside | 378 | permit icmp any any echo | 0 | Removed | No hits. Nothing needs to ping us from the Internet. | none |   |   |
| A11 | outside\_in | in, outside | 379 | permit icmp any any unreachable | 0 | Replaced | Error messages are accepted only when they belong to a connection already allowed. Covers path MTU. | FW-13, IN-03 | Soo-ah Singh |   |
| A12 | outside\_in | in, outside | 380 | permit icmp any any time-exceeded | 0 | Replaced | As the line above. | FW-13, IN-03 | Soo-ah Singh |   |
| A13 | outside\_in | in, outside | 382 | permit udp host 198.51.100.90 object PROD-NET eq snmp time-range MSP-TRIAL | 0 | Removed | Supplier trial ended 31 December 2025. Time range inactive. | none |   |   |
| A14 | outside\_in | in, outside | 384 | permit esp any any | 0 | Replaced | ESP is accepted only from the three tunnel peers and only to 203.0.113.2. | IN-08 | Soo-ah Singh |   |
| A15 | outside\_in | in, outside | 385 | permit udp any any eq isakmp | 0 | Replaced | IKE is accepted only from the three tunnel peers. UDP 4500 is added because strongSwan moves to it by default. | IN-07 | Soo-ah Singh |   |
| A16 | outside\_in | in, outside | 386 | deny ip any any log | 8206 | Replaced | Default drop with rate-limited logging, for traffic through the firewall and to it. | FW-98, FW-99, IN-98, IN-99 | Soo-ah Singh |   |
| A17 | dmz\_in | in, dmz | 388 | permit tcp object MFT-EDGE1 object MFT-CORE eq 8022 | 14206 | Kept | MFT edge to MFT core. | DMZ-01 | Svetlana Kaplan |   |
| A18 | dmz\_in | in, dmz | 390 | permit tcp object PROOF-PORTAL object-group CCM-GRP eq 8443 | 286919 | Kept | Portal to both composition servers. | DMZ-02 | Svetlana Kaplan |   |
| A19 | dmz\_in | in, dmz | 391 | permit tcp object PROOF-PORTAL object SQL1 eq 1433 | 0 | Removed | SQL link was removed in portal R7, 22 February 2026. No hits. | none |   |   |
| A20 | dmz\_in | in, dmz | 393 | permit udp object DMZ-NET object-group DC-GRP eq domain | 360084 | Narrowed | Four DMZ servers by name instead of the whole network. DNS and time are in one rule. | DMZ-03 | Scott Ryan |   |
| A21 | dmz\_in | in, dmz | 394 | permit tcp object DMZ-NET object-group DC-GRP eq domain | 2479 | Narrowed | Four DMZ servers by name. | DMZ-04 | Scott Ryan |   |
| A22 | dmz\_in | in, dmz | 395 | permit udp object DMZ-NET object-group DC-GRP eq ntp | 48460 | Narrowed | Four DMZ servers by name. Same rule as DNS over UDP. | DMZ-03 | Scott Ryan |   |
| A23 | dmz\_in | in, dmz | 396 | permit tcp object DMZ-NET object LOG1 eq 6514 | 2384 | Narrowed | Four DMZ servers by name. | DMZ-05 | Soo-ah Singh |   |
| A24 | dmz\_in | in, dmz | 397 | permit tcp object DMZ-NET object MIR1 eq https | 1251 | Narrowed | Four DMZ servers by name. | DMZ-06 | Scott Ryan |   |
| A25 | dmz\_in | in, dmz | 399 | permit ip object PORTAL-OLD any | 0 | Removed | Old portal, retired and recycled 27 February 2026. No hits. | none |   |   |
| A26 | dmz\_in | in, dmz | 400 | deny ip any 10.0.0.0 255.0.0.0 log | 0 | Replaced | Covered by the default drop. The relay's mail rule (DMZ-09) also excludes private addresses. | FW-98, FW-99 | Soo-ah Singh |   |
| A27 | dmz\_in | in, dmz | 402 | permit tcp object MFT-EDGE1 object-group CLIENT-RETURN-SFTP eq ssh | 1321 | Narrowed | Fairfield, Merritt and Ripton keep their return files. Greenfield Hill (198.51.100.35) is left out: final data return was 3 July. | DMZ-07 | Svetlana Kaplan |   |
| A28 | dmz\_in | in, dmz | 404 | permit tcp object SMTP-RELAY any eq smtp | 18702 | Kept | Outbound mail from the relay. "Any" is allowed for this (std 3.1). | DMZ-09 | Soo-ah Singh |   |
| A29 | dmz\_in | in, dmz | 406 | permit tcp object DMZ-NET any eq https | 30641 | Narrowed | In July only the portal used this, for its sign-on provider. Now that host to that address only. Packages come from BPTMIR1 (DMZ-06). | DMZ-10 | Svetlana Kaplan |   |
| A30 | dmz\_in | in, dmz | 407 | deny ip any any log | 0 | Replaced | Default drop with logging. | FW-98, FW-99 | Soo-ah Singh |   |
| A31 | corp\_in | in, corp | 409 | permit tcp object CORP-CARDOPS object CWEB1 eq https | 13248 | Kept | Card operations console. | CORP-01 | Tiffany Duncan |   |
| A32 | corp\_in | in, corp | 410 | permit tcp object CORP-CARDOPS object CSQL1 eq 1433 | 1011 | Removed | This line allowed it but cde\_out drops it on the way in, so nothing changes. BPTCSQL1 holds PAN and the console is the only application open to users (std 4.3). One desk, 10.10.40.27, still tries: 214 times in July. | none |   |   |
| A33 | corp\_in | in, corp | 412 | permit ip object CORP-IT object CDE-NET | 23 | Removed | This line allowed it but cde\_out drops it on the way in, so nothing changes. Admin of the CDE is from the jump hosts (std 4.3), see MGT-03. | none |   |   |
| A34 | corp\_in | in, corp | 413 | deny ip any object CDE-NET log | 19 | Replaced | Covered by the default drop. | FW-98, FW-99 | Soo-ah Singh |   |
| A35 | corp\_in | in, corp | 415 | permit tcp object ERP1 object SQL1 eq 1433 | 380 | Kept | ERP job costing. Keeps its 12-hour idle time. | CORP-02 | Aaron Pruitt |   |
| A36 | corp\_in | in, corp | 417 | permit tcp object CORP-CSR object JOBT1 eq https | 45095 | Kept | Client services use the job tracker. | CORP-03 | Aaron Pruitt |   |
| A37 | corp\_in | in, corp | 419 | permit tcp object CORP-PREPRESS object-group CCM-GRP eq 8443 | 24897 | Kept | Prepress to composition. | CORP-04 | Svetlana Kaplan |   |
| A38 | corp\_in | in, corp | 420 | permit tcp object CORP-PREPRESS object NAS1 eq 445 | 8901 | Kept | Prepress to the print archive. | CORP-05 | Scott Ryan |   |
| A39 | corp\_in | in, corp | 422 | permit tcp object CORP-IT object-group JUMP-HOSTS object-group ADMIN-PORTS | 4783 | Narrowed | Desks reach the jump hosts by SSH and remote desktop. Port 5985 is dropped: no hits. | CORP-06 | Scott Ryan |   |
| A40 | corp\_in | in, corp | 423 | permit tcp object CORP-IT object PROD-NET object-group ADMIN-PORTS | 37 | Removed | Servers are administered only from the jump hosts (std 5.1), see MGT-01. One desk, 10.10.5.23, opens remote desktop to BPTSPOOL1 about every week and must change. | none |   |   |
| A41 | corp\_in | in, corp | 425 | permit tcp object CORP-NET object PROOF-PORTAL eq 8443 | 15859 | Narrowed | Staff reach the portal by its public name only. All July traffic did. | CORP-07 | Svetlana Kaplan |   |
| A42 | corp\_in | in, corp | 427 | permit tcp object CORP-QA object-group CAMERAS eq https | 3989 | Kept | QA reviews camera images. | CORP-08 | Carol Lynch |   |
| A43 | corp\_in | in, corp | 428 | deny ip any any log | 653 | Replaced | Default drop with logging. | FW-98, FW-99 | Soo-ah Singh |   |
| A44 | floor\_in | in, floor | 430 | permit tcp object FLOOR-NET object JOBT1 eq 7310 | 250007 | Narrowed | Inserters, presses and cameras by group. The rule does not track connections, see JOBT-ASYM below. | FLR-01 | Aaron Pruitt |   |
| A45 | floor\_in | in, floor | 431 | permit tcp object FLOOR-NET object JOBT1 eq https | 830702 | Narrowed | Inserters, presses and the handheld range. Not tracked, see JOBT-ASYM below. | FLR-02 | Aaron Pruitt |   |
| A46 | floor\_in | in, floor | 433 | permit udp object-group INSERTERS object TFTP1 eq tftp | 269 | Kept | Inserters cannot start without it. EX-26-002, ends 2027-01-31. | FLR-03, FW-12 | Carol Lynch | 2027-01-31 |
| A47 | floor\_in | in, floor | 435 | permit tcp object-group PRESSES object SPOOL1 eq 8010 | 168372 | Kept | Press status to spool. | FLR-04 | Aaron Pruitt |   |
| A48 | floor\_in | in, floor | 437 | permit tcp object-group CAMERAS object NAS1 eq 445 | 26785 | Kept | Cameras only speak SMB version 1. EX-26-004, ends 2027-03-31. | FLR-05 | Carol Lynch | 2027-03-31 |
| A49 | floor\_in | in, floor | 439 | permit udp object FLOOR-NET object-group DC-GRP eq domain | 499419 | Narrowed | Known floor devices and the handheld range. DNS and time in one rule. | FLR-06 | Scott Ryan |   |
| A50 | floor\_in | in, floor | 440 | permit udp object FLOOR-NET object-group DC-GRP eq ntp | 347206 | Narrowed | As the line above, same rule. | FLR-06 | Scott Ryan |   |
| A51 | floor\_in | in, floor | 441 | permit udp object FLOOR-NET object LOG1 eq syslog | 1703660 | Narrowed | Inserters, presses and cameras. Handhelds do not send logs. | FLR-07 | Soo-ah Singh |   |
| A52 | floor\_in | in, floor | 443 | permit tcp object-group PRESSES object CORP-MAIL eq smtp | 567 | Kept | Press alerts by mail. | FLR-08 | Soo-ah Singh |   |
| A53 | floor\_in | in, floor | 445 | permit tcp object-group INSERTERS object KERN-IOT eq 8883 | 2923 | Kept | Inserter reporting. Kernbach uptime credits depend on it. | FLR-09 | Carol Lynch |   |
| A54 | floor\_in | in, floor | 446 | permit tcp object-group INSERTERS object KERN-FW eq https | 425 | Kept | Inserter firmware. | FLR-10 | Carol Lynch |   |
| A55 | floor\_in | in, floor | 448 | permit ip host 10.20.60.90 any | 0 | Removed | Laptop went back to Kernbach 14 November 2024. EX-24-017 ended 31 December 2024. No hits. | none |   |   |

… (54 more rows in the original file)

**Sheet: New rules**

| New rules that do not come from an old line |   |   |   |   |   |
|---|---|---|---|---|---|
| Most of these flows worked on the ASA without a line: higher-security networks could open anything to lower ones, tunnels were not filtered, and some services ran inside the ASA. |   |   |   |   |   |
| July connections = how many connections in the July summary this rule would have matched. TX numbers are jobs in the transmission calendar. Std = SEC-STD-014 v3.1. |   |   |   |   |   |
| New rule | What it does | Why we need it | July connections | Owner | Ends |
| FW-01 | Drop IPv6 | Std 2.3. The ASA had no IPv6 rule. | not measured | Soo-ah Singh |   |
| FW-02 | Drop private, loopback and link-local sources arriving on the Internet side, unless they came out of a tunnel | Std 2.4. Tunnel traffic arrives on the same interface after decryption, so it is exempt. | not measured | Soo-ah Singh |   |
| FW-04 | Firewall sends no IPv6; its other own traffic is allowed | Std 2.2 and 2.3. | not measured | Scott Ryan |   |
| FW-05 | Limit TCP segment size to 1350, outbound | The ASA did this with "sysopt connection tcpmss 1350". Without it large copies through the tunnels can hang. | not measured | Soo-ah Singh |   |
| FW-06 | Limit TCP segment size to 1350, inbound | As FW-05, other direction. | not measured | Soo-ah Singh |   |
| FW-10 | Accept packets of connections already allowed | The ASA did this by itself. nftables needs it written. | not measured | Soo-ah Singh |   |
| FW-11 | HVRW FTP data connections | The ASA opened these through "inspect ftp". FTP picks a new data port each time, so the nightly file needs this. Ends 2026-11-19. | 81 | Svetlana Kaplan | 2026-11-19 |
| FW-12 | Inserter boot data from BPTTFTP1 | The ASA opened these through "inspect tftp". The server answers from a new port each time. Ends 2027-01-31. | 156 | Carol Lynch | 2027-01-31 |
| FW-13 | ICMP errors for allowed connections | Keeps path MTU discovery working. | not measured | Soo-ah Singh |   |
| FW-14 | Drop and log packets that fit no connection | The ASA did this by itself. | not measured | Soo-ah Singh |   |
| FW-15 | Send Internet traffic to the INET rules, only if a DNAT rule matched | Stops anyone on the ISP segment reaching a DMZ address directly. | not measured | Soo-ah Singh |   |
| FW-16 | Send decrypted Allentown traffic to the ALT rules | The ASA let everything in a tunnel pass. Std 7.2 asks for a rule per flow. | not measured | Soo-ah Singh |   |
| FW-17 | Send decrypted Nutmeg Shoreline traffic to the NSCU rules | As FW-16. | not measured | Soo-ah Singh |   |
| FW-18 | Send decrypted Kernbach traffic to the KERN rules | As FW-16. | not measured | Soo-ah Singh |   |
| FW-19 | Send each internal network to its own chain | Layout. Replaces the interface access groups. | not measured | Soo-ah Singh |   |
| FW-20 | Drop traffic for a private address leaving to the ISP outside a tunnel | If a tunnel is down, job data, backups or statements must not go out in clear. | not measured | Soo-ah Singh |   |
| FW-21 | Drop an untranslated private source leaving to the ISP | Same reason, for hosts without a translation. | not measured | Soo-ah Singh |   |
| IN-01 | Loopback | Needed by the hosts' own services. | not measured | Scott Ryan |   |
| IN-02 | Answers to the firewall's own traffic | DNS, time, logs, LDAP and packages (std 2.2). | not measured | Scott Ryan |   |
| IN-03 | ICMP errors for own traffic | Path MTU for the tunnels. | not measured | Scott Ryan |   |
| IN-04 | Drop packets that fit no connection | Housekeeping. | not measured | Scott Ryan |   |
| IN-05 | VRRP between the two nodes, all seven networks | If it is blocked both nodes become master. The ASA used its own failover cables. | not measured | Scott Ryan |   |
| IN-06 | conntrackd state copy, UDP 3780 on ens3f1 | The standby needs the connection table to take over without cutting sessions. | not measured | Scott Ryan |   |
| IN-09 | SSH to the firewall from the two jump hosts, management network only | Std 5.1 and 5.2. Replaces the ASA "ssh" lines. The IT desk network is not carried over. | not measured | Scott Ryan |   |
| IN-10 | Node exporter, TCP 9100, from BPTMON1 | These hosts run no SNMP. Monitoring needs this to see them. | not measured | Soo-ah Singh |   |
| IN-11 | Ping to the firewall from jump hosts and BPTMON1 | Fault finding. | not measured | Soo-ah Singh |   |
| IN-12 | Handheld DHCP requests to the relay | The relay ran inside the ASA and needed no rule. 46 handhelds depend on it. | not measured | Scott Ryan |   |
| IN-13 | Handheld DHCP rebind to the relay | As IN-12, when a handheld already has an address. | not measured | Scott Ryan |   |
| IN-14 | DHCP server 10.10.1.10 answers to the relay | As IN-12. | not measured | Scott Ryan |   |
| ALT-01 | ALTDC01 to BPTDC03/04, TCP 53 88 135 389 445 3268 and 49152-65535 | Domain controller replication. Windows picks the high ports, seen in July between 49281 and 64598. | 5122 | Scott Ryan |   |
| ALT-02 | ALTDC01 to BPTDC03/04, UDP 53 88 123 389 | Domain controller replication. | 4472 | Scott Ryan |   |
| ALT-03 | ALTSQL1 to BPTSQL1, TCP 5022 | TX-170. Either end can open the mirror. | 61 | Aaron Pruitt |   |
| ALT-04 | Allentown staff network 10.30.10.0/24 to BPTJOBT1, TCP 443 | 24 Allentown desks used the job tracker in July. It appears in no register. Network size is assumed. | 4983 | Aaron Pruitt |   |
| ALT-05 | ALTMFTC1 to BPTMFTC1, TCP 22 | TX-174, DR exercise 17-18 October. Contracted evidence for eleven clients. Runs once a year, so no July traffic. | 0 | Svetlana Kaplan |   |
| NSCU-01 | 172.22.5.18 and .19 to BPTCCM1, TCP 8443 | TX-146. The two addresses in the calendar, not their whole network. | 2466 | Svetlana Kaplan |   |
| DMZ-08 | BPTMFTE1 to Harborline 192.0.2.66, TCP 22 | Second leg of the relay. Svetlana Kaplan, 12 August. Leaves as 203.0.113.10, accepted by the bank from 24 August 08:00. | 0 | Svetlana Kaplan |   |
| FLR-11 | Handhelds to 10.10.1.10, UDP 67 | A handheld renews its address direct with the server, not through the relay. | 0 | Scott Ryan |   |
| PRD-01 | BPTMFTC1 to BPTMFTE1, TCP 8022 | The core and the edge talk both ways. The ASA prod interface had no access list, so this passed without a line. | 4234 | Svetlana Kaplan |   |
| PRD-02 | BPTMFTC1 to BPTFTP1, TCP 22 | Collects the HVRW files. Ends with HVRW FTP, 2026-11-19. | 743 | Svetlana Kaplan | 2026-11-19 |
| PRD-03 | BPTSPOOL1 to the eight presses, TCP 5001 | TX-182. Nothing prints without it. | 17500 | Aaron Pruitt |   |
| PRD-04 | BPTDC03/04 to corporate DNS, port 53 | Name resolution for the whole plant. | 111021 | Scott Ryan |   |
| PRD-05 | Five prod servers to corporate mail relay, TCP 25 | Job and alert mail from BPTJOBT1, PUSH1, CCM1, CCM2 and WSUS1. | 770 | Soo-ah Singh |   |
| PRD-06 | BPTDC03/04 to 192.0.2.123, UDP 123 | Time source for both domain controllers and through them the plant. | 1482 | Scott Ryan |   |
| PRD-07 | BPTWSUS1 to 198.51.100.180 and .181, TCP 443 | Patch upstream in the inventory. | 551 | Scott Ryan |   |
| PRD-08 | BPTADR1 to 198.51.100.150, TCP 443 | TX-152, first Monday of the month, next 8 September. | 32 | Aaron Pruitt |   |
| PRD-09 | BPTPUSH1 to Naugatuck River, Candlewood and Lordship, TCP 22 | TX-105, TX-124, TX-150. | 199 | Svetlana Kaplan |   |
| PRD-10 | BPTPUSH1 to Tri-State 198.51.100.210, TCP 2222 | TX-160, quarterly, next 30 September. Statutory deadline. No July traffic. | 0 | Svetlana Kaplan |   |
| PRD-11 | BPTPUSH1 to Long Ridge 192.0.2.11, TCP 22 | TX-119. They expect 203.0.113.5, not .12. | 24 | Svetlana Kaplan |   |
| PRD-12 | BPTPUSH1 to Cornerstone 192.0.2.180, TCP 22 | TX-162, 15 January to 31 March. No July traffic, but it starts inside the freeze, so the rule has to be there now. | 0 | Svetlana Kaplan |   |
| PRD-13 | BPTCCM1 to 172.22.5.40, TCP 22 | TX-145. | 23 | Svetlana Kaplan |   |
| PRD-14 | BPTDC03/04 to ALTDC01, TCP | Domain controller replication, other direction of ALT-01. | 5228 | Scott Ryan |   |
| PRD-15 | BPTDC03/04 to ALTDC01, UDP | Domain controller replication, other direction of ALT-02. | 4465 | Scott Ryan |   |
| PRD-16 | BPTSQL1 to ALTSQL1, TCP 5022 | TX-170. | 98 | Aaron Pruitt |   |
| PRD-17 | BPTNAS1 to ALTNAS1, TCP 445 | TX-171. | 122 | Scott Ryan |   |
| CDE-03 | BPTCXFR1 to BPTMFTE1, TCP 22 | First leg of the relay. Svetlana Kaplan, 12 August. Replaces the direct path from the CDE to the Internet (std 4.2). | 0 | Tiffany Duncan |   |
| MGT-01 | Jump hosts to the 14 prod servers, TCP 22 3389 5985 | Std 5.1. The ASA mgmt interface had no access list, so this passed without a line. | 373 | Scott Ryan |   |

… (15 more rows in the original file)
