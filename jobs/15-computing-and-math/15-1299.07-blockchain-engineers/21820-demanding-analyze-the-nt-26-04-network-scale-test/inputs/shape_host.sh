#!/usr/bin/env bash
# shape_host.sh - WAN emulation for the gossip testbed. Run once per host, before compose up finishes.
# usage: shape_host.sh <run> ; reads /etc/nt/nodes.csv
# Link profile: June 2026 field survey (one-way ms, uplink), L. Shaw
# v1.4  2026-08-27  ccruz
set -euo pipefail
RUN=$1; UP=eth0; IFB=ifb0; BR=br-gossip
REGIONS=(CLT TRI EAST UPST MIDL)

declare -A ACC=([core]=1 [office]=7 [gateway]=45)            # access delay, ms one way
declare -A RATE=([core]=1gbit [office]=20mbit [gateway]=5mbit) # uplink
declare -A D                                                  # region to region, ms one way
#        CLT TRI EAST UPST MIDL
D[CLT]="2 6 9 5 6"
D[TRI]="6 2 5 10 10"
D[EAST]="9 5 3 14 12"
D[UPST]="5 10 14 2 7"
D[MIDL]="6 10 12 7 2"

# container network: every container gets 10.60.<host>.<n>/16 on $BR, $UP is the uplink member
docker network inspect $BR >/dev/null 2>&1 || \
  docker network create -d bridge --subnet 10.60.0.0/16 -o com.docker.network.bridge.name=$BR $BR
ip link set $UP master $BR
modprobe ifb numifbs=1; ip link set $IFB up
sysctl -qw net.bridge.bridge-nf-call-iptables=1

tc qdisc del dev $UP root 2>/dev/null || true
tc qdisc del dev $IFB root 2>/dev/null || true
tc qdisc add dev $UP root handle 1: htb default 1
tc qdisc add dev $UP handle ffff: ingress
tc filter add dev $UP parent ffff: protocol ip u32 match u32 0 0 action mirred egress redirect dev $IFB
tc qdisc add dev $IFB root handle 2: htb default 1

n=10
while IFS=, read -r node class region ip; do
  # sender side: uplink rate, own access delay + region delay
  tc class add dev $UP parent 1: classid 1:$n htb rate ${RATE[$class]}
  tc qdisc add dev $UP parent 1:$n handle $n: prio bands 5
  read -ra row <<< "${D[$region]}"
  for r in "${!REGIONS[@]}"; do
    ms=$(( ACC[$class] + row[r] ))
    tc qdisc add dev $UP parent $n:$((r+1)) netem delay ${ms}ms 1ms distribution normal limit 20000
    tc filter add dev $UP parent $n: protocol ip basic match "ipset(region_${REGIONS[$r]} dst)" flowid $n:$((r+1))
  done
  tc filter add dev $UP parent 1: protocol ip u32 match ip src $ip/32 flowid 1:$n
  # receiver side: own access delay
  tc class add dev $IFB parent 2: classid 2:$n htb rate 1gbit
  tc qdisc add dev $IFB parent 2:$n netem delay ${ACC[$class]}ms limit 20000
  tc filter add dev $IFB parent 2: protocol ip u32 match ip dst $ip/32 flowid 2:$n
  # LTE gateways sit behind carrier NAT
  if [[ $class == gateway ]]; then
    iptables -A FORWARD -m physdev --physdev-in $UP -d $ip -m conntrack --ctstate NEW -j DROP
  fi
  n=$((n+1))
done < <(nt-nodes --run "$RUN" --host "$(hostname -s)")

echo "$((n-10)) containers attached to $BR, qdisc installed on $UP/$IFB, cgnat rules $(iptables -S FORWARD | grep -c physdev) ok"
