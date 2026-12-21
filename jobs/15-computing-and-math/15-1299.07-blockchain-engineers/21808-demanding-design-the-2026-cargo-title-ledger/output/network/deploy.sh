#!/usr/bin/env bash
# LakeTitle 2026: from new channel to committed chaincode, in order.
#
#   ./deploy.sh <step> [member]
#
#   step             who runs it                        what it does
#   1  preflight       every Member                     tools, files, certificates, clock
#   2  genesis         erieview                         makes the channel's first block and its hash
#   3  review          every Member                     checks that hash and prints the policies
#   4  join-orderers   erieview, lakesbank, nipigon     starts each ordering node on the channel
#   5  check-orderers  erieview, lakesbank, nipigon     each ordering node is active
#   6  join-peers      every Member                     joins its peers
#   7  package         erieview                         packages the chaincode and its hash
#   8  check-package   every Member                     compares the package with the source it reviewed
#   9  install         every Member                     installs on its peers
#   10 approve         every Member                     approves the definition for its organization
#   11 readiness       erieview                         shows who has approved
#   12 commit          erieview                         commits, endorsed by each Member that approved
#   13 verify          every Member                     reads back what is in force
#
# [member] is one of: erieview vermilion oldriver huronline superiorassay
# lakesbank nipigon. Each Member runs its own steps with its own administrator
# certificate. Network Operations runs erieview, vermilion, oldriver and
# huronline. Pass the files in $OUT from hand to hand between steps 2 and 3 and
# between steps 7 and 8; send the two hashes by another route.
#
# Before step 1, complete BEFORE_FIRST_STEP.md.
#
# Nothing here has been run against Fabric. Paths under ../organizations follow
# the 2025 layout; the users/ and tlsca/ names below are assumed. Check them.

set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

CHANNEL=orecustody26
PROFILE=OreCustody26
CC_NAME=oretitle
CC_VERSION=2026.1
CC_SEQUENCE=1
CC_SRC=../oretitle
# P1 lives in configtx.yaml. The definition points to it.
CC_POLICY=/Channel/Application/Endorsement
COLLECTIONS=collections_config.json

ORGS=../organizations
OUT=${OUT:-./artifacts}
ADMIN_PORT=${ADMIN_PORT:-9443}                        # ordering node admin endpoint
ORDERER=${ORDERER:-osn0.cle.laketitle.net:7050}      # any of the five will do
ORDERER_CA=${ORDERER_CA:-$ORGS/ordererOrganizations/erieview/tlsca/tlsca-cert.pem}
BLOCK=$OUT/$CHANNEL.block
PACKAGE=$OUT/${CC_NAME}_$CC_VERSION.tar.gz

export FABRIC_CFG_PATH=${FABRIC_CFG_PATH:-$PWD}      # must also hold the CLI's core.yaml

die()  { echo "deploy.sh: $*" >&2; exit 1; }
say()  { printf '\n== %s\n' "$*"; }
need() { [[ -e $1 ]] || die "missing: $1"; }

# member -> MSP ID, then its peers
msp_of() { case $1 in
  erieview) echo ErieviewMSP;;           vermilion) echo VermilionMSP;;
  oldriver) echo OldRiverMSP;;           huronline) echo HuronLineMSP;;
  superiorassay) echo SuperiorAssayMSP;; lakesbank) echo LakesBankMSP;;
  nipigon) echo NipigonMSP;;             *) die "unknown member '$1'";; esac; }
peers_of() { case $1 in
  erieview) echo peer0.esc peer1.esc;;   vermilion) echo peer0.vtc;;
  oldriver) echo peer0.ord;;             huronline) echo peer0.hls;;
  superiorassay) echo peer0.sas;;        lakesbank) echo peer0.clb peer1.clb;;
  nipigon) echo peer0.npp peer1.npp;;    *) die "unknown member '$1'";; esac; }
# member -> its ordering nodes, as host:directory
orderers_of() { case $1 in
  erieview) echo osn0.cle:osn0 osn3.stv:osn3;;
  lakesbank) echo osn0.clb:osn0 osn1.clb:osn1;;
  nipigon) echo osn0.npp:osn0;;
  *) die "$1 runs no ordering node on $CHANNEL";; esac; }

peer_tls_ca() { echo "$ORGS/peerOrganizations/$1/tlsca/tlsca-cert.pem"; }

as_peer() { # member host
  export CORE_PEER_TLS_ENABLED=true
  CORE_PEER_LOCALMSPID=$(msp_of "$1"); export CORE_PEER_LOCALMSPID
  export CORE_PEER_ADDRESS=$2.laketitle.net:7051
  CORE_PEER_TLS_ROOTCERT_FILE=$(peer_tls_ca "$1"); export CORE_PEER_TLS_ROOTCERT_FILE
  export CORE_PEER_MSPCONFIGPATH=$ORGS/peerOrganizations/$1/users/Admin/msp
  need "$CORE_PEER_TLS_ROOTCERT_FILE"; need "$CORE_PEER_MSPCONFIGPATH"
}
first_peer() { local p; read -r p _ <<<"$(peers_of "$1")"; echo "$p"; }
to_orderer() { echo -o "$ORDERER" --tls --cafile "$ORDERER_CA"; }
check_hash() { need "$1"; need "$1.sha256"; (cd "$(dirname "$1")" && sha256sum -c "$(basename "$1").sha256") || die "$1 is not the file whose hash was published"; }

definition=(--channelID "$CHANNEL" --name "$CC_NAME" --version "$CC_VERSION" --sequence "$CC_SEQUENCE"
            --channel-config-policy "$CC_POLICY" --collections-config "$COLLECTIONS")

preflight() {
  say "1 preflight for $M"
  local t v
  for t in peer configtxgen osnadmin jq go sha256sum; do command -v "$t" >/dev/null || die "$t is not on the path"; done
  v=$(peer version | sed -n 's/^ *Version: *v\{0,1\}//p' | head -1)
  [[ $v == 2.5.* ]] || die "this peer binary is '$v'; the channel needs 2.5"
  need configtx.yaml; need "$COLLECTIONS"; need "$FABRIC_CFG_PATH/core.yaml"
  jq -e 'length == 2 and all(.[]; .blockToLive == 0)' "$COLLECTIONS" >/dev/null || die "$COLLECTIONS is not the 2026 file"
  # .peer and .admin in the policies work only where the MSP tells roles apart
  local cfg=$ORGS/peerOrganizations/$M/msp/config.yaml
  need "$cfg"; grep -Eq '^ *Enable: *true' "$cfg" || die "NodeOUs are not enabled in $cfg"
  if command -v timedatectl >/dev/null; then
    [[ $(timedatectl show -p NTPSynchronized --value) == yes ]] || die "this machine's clock is not synchronized"
  else
    echo "timedatectl is not here: check by hand that this machine's clock is synchronized"
  fi
  need "$CC_SRC/go.sum"; need "$CC_SRC/vendor"
  (cd "$CC_SRC" && go vet -mod=vendor ./... && go test -mod=vendor ./...)
  echo "Check by hand: every peer of $M runs 2.5 (Superior Assay was at 2.4.9 on January 9)."
}

genesis() {
  say "2 first block of $CHANNEL"
  [[ ! -e $BLOCK ]] || die "$BLOCK exists; a second one would be a different channel"
  mkdir -p "$OUT"
  configtxgen -configPath . -profile "$PROFILE" -channelID "$CHANNEL" -outputBlock "$BLOCK"
  (cd "$OUT" && sha256sum "$CHANNEL.block" | tee "$CHANNEL.block.sha256")
}

show_policies() { jq -r '
  def rule: if .policy.type == 1
      then "signature \(.policy.value.rule | tostring) over \([.policy.value.identities[].principal | "\(.msp_identifier).\(.role)"] | join(", "))"
      else "\(.policy.value.rule) \(.policy.value.sub_policy)" end;
  .. | objects | select(has("channel_group")) | .channel_group
  | {"/Channel": .policies, "/Channel/Application": .groups.Application.policies, "/Channel/Orderer": .groups.Orderer.policies}
  | to_entries[] | .key as $at | .value | to_entries[] | "\($at)/\(.key): \(.value | rule)"'; }

review() {
  say "3 review by $M"
  check_hash "$BLOCK"
  configtxgen -configPath . -inspectBlock "$BLOCK" | show_policies
  echo "Compare with configtx.yaml and Appendix A of the design paper before step 4."
}

join_orderers() {
  say "4 ordering nodes of $M"
  check_hash "$BLOCK"
  local o h d
  for o in $(orderers_of "$M"); do h=${o%%:*}; d=$ORGS/ordererOrganizations/$M/orderers/${o##*:}/tls
    osnadmin channel join --channelID "$CHANNEL" --config-block "$BLOCK" -o "$h.laketitle.net:$ADMIN_PORT" \
      --ca-file "$d/ca.crt" --client-cert "$d/server.crt" --client-key "$d/server.key"
  done
}

check_orderers() {
  say "5 ordering nodes of $M"
  local o h d r
  for o in $(orderers_of "$M"); do h=${o%%:*}; d=$ORGS/ordererOrganizations/$M/orderers/${o##*:}/tls
    r=$(osnadmin channel list --channelID "$CHANNEL" -o "$h.laketitle.net:$ADMIN_PORT" \
      --ca-file "$d/ca.crt" --client-cert "$d/server.crt" --client-key "$d/server.key")
    echo "$h: $r"
    [[ $r == *'"active"'* && $r == *'"consenter"'* ]] || die "$h is not an active consenter"
  done
}

join_peers() {
  say "6 peers of $M"
  check_hash "$BLOCK"
  local p
  for p in $(peers_of "$M"); do as_peer "$M" "$p"; peer channel join -b "$BLOCK"; peer channel getinfo -c "$CHANNEL"; done
}

package() {
  say "7 package"
  [[ ! -e $PACKAGE ]] || die "$PACKAGE exists; a different package needs a different version"
  mkdir -p "$OUT"
  peer lifecycle chaincode package "$PACKAGE" --path "$CC_SRC" --lang golang --label "${CC_NAME}_$CC_VERSION"
  (cd "$OUT" && sha256sum "$(basename "$PACKAGE")" | tee "$(basename "$PACKAGE").sha256")
  peer lifecycle chaincode calculatepackageid "$PACKAGE"
}

check_package() {
  say "8 package checked by $M"
  check_hash "$PACKAGE"
  local tmp f rel n=0
  tmp=$(mktemp -d)
  tar -xzf "$PACKAGE" -C "$tmp"; mkdir "$tmp/code"; tar -xzf "$tmp/code.tar.gz" -C "$tmp/code"
  while IFS= read -r -d '' f; do
    rel=${f#"$tmp/code/src/"}
    cmp -s "$f" "$CC_SRC/$rel" || die "$rel in the package is not the file in $CC_SRC"
    n=$((n + 1))
  done < <(find "$tmp/code" -type f -print0)
  for f in "$CC_SRC"/*.go; do
    [[ $f == *_test.go || -e $tmp/code/src/$(basename "$f") ]] || die "$(basename "$f") is not in the package"
  done
  rm -rf "$tmp"
  [[ $n -gt 0 ]] || die "the package is empty"
  echo "$n files in the package are the files in $CC_SRC"
}

install() {
  say "9 install on the peers of $M"
  check_hash "$PACKAGE"
  local p
  for p in $(peers_of "$M"); do as_peer "$M" "$p"; peer lifecycle chaincode install "$PACKAGE"; done
}

approve() {
  say "10 approval by $M"
  local id
  id=$(peer lifecycle chaincode calculatepackageid "$PACKAGE")
  as_peer "$M" "$(first_peer "$M")"
  # shellcheck disable=SC2046
  peer lifecycle chaincode approveformyorg $(to_orderer) "${definition[@]}" --package-id "$id"
}

readiness() {
  say "11 who has approved"
  as_peer "$M" "$(first_peer "$M")"
  peer lifecycle chaincode checkcommitreadiness "${definition[@]}" --output json | tee "$OUT/readiness.json"
}

approved() { jq -e --arg m "$(msp_of "$1")" '.approvals[$m] == true' "$OUT/readiness.json" >/dev/null; }

commit() {
  readiness
  say "12 commit"
  local at=() m missing=() n=0
  for m in erieview vermilion oldriver huronline superiorassay lakesbank nipigon; do
    approved "$m" || missing+=("$m")
  done
  # One peer for each Member of Article 2.3 that has approved. P5 needs three.
  for m in erieview superiorassay lakesbank nipigon; do
    approved "$m" || continue
    at+=(--peerAddresses "$(first_peer "$m").laketitle.net:7051" --tlsRootCertFiles "$(peer_tls_ca "$m")")
    n=$((n + 1))
  done
  [[ $n -ge 3 ]] || die "$n of four Members have approved; P5 needs three"
  # Three Members are enough to change the Rules. But a peer whose organization
  # has not approved cannot run the code, so going ahead without one is a choice.
  [[ ${#missing[@]} -eq 0 || ${WITHOUT_ALL:-no} == yes ]] ||
    die "not yet approved by: ${missing[*]}. To commit without them, set WITHOUT_ALL=yes"
  # shellcheck disable=SC2046
  peer lifecycle chaincode commit $(to_orderer) "${definition[@]}" "${at[@]}"
}

verify() {
  say "13 what is in force, as $M's peers see it"
  local p got
  for p in $(peers_of "$M"); do
    as_peer "$M" "$p"
    got=$(peer lifecycle chaincode querycommitted --channelID "$CHANNEL" --name "$CC_NAME" --output json)
    jq -e --arg v "$CC_VERSION" --argjson s "$CC_SEQUENCE" '.version == $v and .sequence == $s' <<<"$got" >/dev/null || die "$p: $got"
    # A read starts the chaincode and changes nothing. A new channel answers [].
    got=$(peer chaincode query -C "$CHANNEL" -n "$CC_NAME" -c '{"Args":["erasureCalendar"]}')
    echo "$p: $CC_NAME $CC_VERSION sequence $CC_SEQUENCE, answers $got"
  done
}

[[ $# -ge 1 ]] || { sed -n '2,31p' "$0"; exit 1; }
STEP=$1
M=${2:-erieview}
msp_of "$M" >/dev/null
case $STEP in
  genesis|package|readiness|commit)
    [[ $M == erieview ]] || die "$STEP is run once, by erieview";;
  *) [[ $# -eq 2 ]] || die "say which member: ./deploy.sh $STEP <member>";;
esac
case $STEP in
  preflight|genesis|review|package|install|approve|readiness|commit|verify) "$STEP";;
  join-orderers|check-orderers|join-peers|check-package) "${STEP//-/_}";;
  *) die "unknown step '$STEP'";;
esac
