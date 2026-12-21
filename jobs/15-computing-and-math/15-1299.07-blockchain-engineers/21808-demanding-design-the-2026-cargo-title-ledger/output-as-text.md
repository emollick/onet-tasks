# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LakeTitle\_2026\_design.docx

[Open the file](output/LakeTitle_2026_design.docx) · Word document, 127 KB

January 23, 2026. For the Architecture Review Board on January 27, and then for approval by the Members. Capitalized terms are those of the 2026 Participation Agreement (LT-PA-2026-03). “LT” is long tons.

#### 1. Summary

The 2026 season runs on a new channel, orecustody26, on Hyperledger Fabric 2.5. Members are asked to approve the five policies in section 2, the sixteen decisions in section 4 and the exposures in section 6. The changes that matter most are these.

- **Members are counted as the Agreement counts them.** Erieview, Vermilion, Old River and Huron Line are Affiliates and count as one Member. There are four Members for voting and checking, not seven. No one of them can record title, settlement or a change of the Rules alone.

- **The lien is part of the bill of lading** from the moment the bill is issued. Title to an Encumbered Cargo moves only on a Release signed by a collateral officer, and only if a Node of Lakes Bank has itself checked the transfer.

- **Each scale ticket is its own record.** No ticket waits on another, is lost to another or is counted twice. A bill cannot issue while a ticket is missing.

- **Prices and amounts stay on the Nodes of the buyer and the seller,** and of Lakes Bank for Vermilion cargoes only. They are erased by date.

**The open tonnage in Case 1 is settled at 58,274.8 LT** (section 5). The open amount in Case 3 is settled to the cent in a restricted schedule to its buyer and seller; Article 7.1 keeps it out of this paper.

**Five provisions cannot be met in full on Fabric 2.5:** Article 4.3(a) on time, 4.3(c) if two Members conspire, 5.1 on each Member’s own certificates, 6.1 on who decides the order of entries, and 7.3 on erasure. Section 6 says what is left exposed. One request from the business is refused: the provisional amount cannot post in the same entry as title.

The chaincode has been tested on a simulated ledger. It has not yet been compiled against Fabric’s own libraries or run on a network (section 8). **The channel must be live by March 17,** because the boat that loads on March 25 is nominated five to seven days earlier.

#### 2. Members and policies

Article 2.3 counts a Member and its Affiliates as one. That leaves four: the **Erieview group** (Erieview, Vermilion, Old River, Huron Line), **Superior Assay**, **Lakes Bank** and **Nipigon**. A majority is three. Any organization in the group speaks for it, and all four together still count once. If control of any Member changes, these policies must change with it.

| **Policy** | **In words**                                             | **What it governs**                                                            | **Articles** | **Where it is set**                    |
|------------|----------------------------------------------------------|--------------------------------------------------------------------------------|--------------|----------------------------------------|
| **P1**     | Nodes of two different Members                           | Every record open to all Members, including bills, title and Releases          | 4.2, 4.4     | Channel                                |
| **P2**     | A Node of Lakes Bank and a Node of one other Member      | An Encumbered Cargo’s bill once issued, and its Release record from nomination | 4.2, 4.3(c)  | On the record itself, by the chaincode |
| **P3**     | A Node of Lakes Bank and a Node of Erieview or Vermilion | Commercial Terms and settlement, seller Vermilion                              | 4.2, 7.1     | Private collection                     |
| **P4**     | A Node of Erieview and a Node of Nipigon                 | Commercial Terms and settlement, seller Nipigon                                | 4.2, 7.1     | Private collection                     |
| **P5**     | Three of the four Members                                | Every change of the Rules, by any route                                        | 5.1, 5.2     | Channel                                |

P3 needs Lakes Bank because buyer and seller in a Vermilion sale are one Member, and Article 4.2 asks for two. With any one Member out of service, P1 can still be met by the other three, and so can P2 unless the one that is out is Lakes Bank. That is the exception Article 4.4 allows. Appendix A gives the exact text, which is the text in the code and the configuration.

#### 3. How a Vermilion cargo runs in 2026

(picture: Timeline of a Vermilion cargo from nomination to arrival, showing when the Release can be given and when title can pass)

| **Record**                 | **Signed by (Schedule B)**                                  | **What the ledger does**                                                                              | **Policy**               |
|----------------------------|-------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|--------------------------|
| **Nomination**             | Loadmaster of the producer                                  | Tests the stockpile floor. Opens an empty Release record for an Encumbered Cargo.                     | P1                       |
| **Ticket**                 | Scale terminal                                              | Records it once under its scale and number. The same ticket sent again changes nothing.               | P1                       |
| **Loading close**          | Loadmaster                                                  | Adds the tickets; refuses if one is missing. Moves the stockpile balance.                             | P1                       |
| **Bill of lading**         | Master (Huron Line)                                         | Takes the weight from the close. Marks the bill encumbered. Holder is the shipper.                    | P1                       |
| **Release**                | Collateral officer, Lakes Bank                              | Records the cargo, the most tons and the lapse.                                                       | P2                       |
| **Title transfer**         | Title desk of the Holder, then title desk of the transferee | Tests the Release, the tonnage and the time. Changes the Holder and uses up the Release in one entry. | P2; P1 if not encumbered |
| **Assay**                  | Certifying chemist                                          | Records the certificate. A correction names the one it replaces.                                      | P1                       |
| **Commercial Terms**       | Commercial desks, both sides                                | Both sides must state the same price. Only a salted fingerprint goes to other Members.                | P3 or P4                 |
| **Settlement, adjustment** | Commercial desks, both sides                                | Works out Article 9.1 and refuses any other figure. Others see only that it is settled.               | P3 or P4                 |
| **Stockpile**              | None; follows from the others                               | States the balance as of a named point.                                                               | P1                       |

#### 4. Decisions

**1. Count Members, not organizations.** Fabric’s usual majority rule counts organizations. With four of seven organizations in one Member, that Member alone is a majority. Every policy here names the Members and is written out; no counting rule is left to Fabric. *Articles 2.3, 4.2, 5.1.*

**2. Two Members check every open record (P1).** Two is what Article 4.2 requires, and three would weaken Article 4.4: with one Member out, every other would have to be up. Superior Assay, Lakes Bank and Nipigon can carry the ledger between them if the whole Erieview group is down. Each desk must be set up to reach a second Member’s Nodes. *Articles 4.2, 4.4.*


… (the rest is in the original file)

## network/BEFORE\_FIRST\_STEP.md

[Open the file](output/network/BEFORE_FIRST_STEP.md) · text, 4 KB

# Before step 1 of deploy.sh

Step 1 is planned for **Monday, March 2, 2026**. The channel has to be live by
**Tuesday, March 17**, not March 25: boats are nominated five to seven days
before they load, and the first one loads on the evening of March 25. Each item
below must be done before step 1 unless the last table says otherwise.

| # | What | Who | By |
|---|------|-----|----|
| 1 | Confirm in writing which Members are Affiliates (Articles 1.1 and 2.3). The policies count Erieview, Vermilion, Old River and Huron Line as one Member. | D. Perkins, as counsel to the Network Secretary | Mon Jan 26 |
| 2 | Give Superior Assay its three weeks' notice, once, for everything: peer to 2.5.9 and CouchDB to 3.3 by Feb 25, then steps 3 to 13 from March 2 to 6. | K. Mejia | Fri Jan 30 |
| 3 | Run `go mod tidy`, `go mod vendor`, `go build`, `go test` in `oretitle/` with the real Fabric modules. Confirm the versions in `go.mod`. Commit `go.sum` and `vendor/`. | Enterprise Platform Engineering | Fri Feb 6 |
| 4 | Run the chaincode and all 13 steps on a test network of four Members and five ordering nodes, including the loss of each Member in turn. | Enterprise Platform Engineering with K. Mejia | Fri Feb 20 |
| 5 | Approve the design paper and the source. Article 5.1 needs three of the four Members; aim for all seven signatories. | All Members | Fri Feb 13 |
| 6 | Build the new ordering nodes: `osn3.stv` at Strongsville; `osn0.clb` at Columbus and `osn1.clb` at Cincinnati; `osn0.npp` at Thunder Bay. Confirm host names (the new ones are proposed here), channel participation on, admin port 9443. | K. Mejia; Lakes Bank; Nipigon | Fri Feb 20 |
| 7 | Issue and exchange the MSP folders for `LakesBankOrdererMSP` and `NipigonOrdererMSP`, and TLS certificates for all five ordering nodes. Open port 7050 between the five and from every peer. | Lakes Bank; Nipigon; K. Mejia | Fri Feb 20 |
| 8 | Upgrade the Superior Assay peer (2.4.9 to 2.5.9, CouchDB 3.2 to 3.3). A 2.4 peer cannot run on the 2026 channel. Recommended at the same time: Lakes Bank peers 2.5.6 to 2.5.9. | Superior Assay's contractor; Lakes Bank | Wed Feb 25 |
| 9 | Move Erieview's outage off the third Saturday night: it overlaps Lakes Bank's Sunday outage from 01:00 to 04:00, and with both gone ordering stops. Patch the two Erieview ordering nodes on different days. Ask Lakes Bank to do the same with its two, and with its two peers. | K. Mejia; Lakes Bank | Fri Feb 20 |
| 10 | Synchronize every peer host to a time source that its own Member chooses. | Each Member; K. Mejia for the four she runs | Fri Feb 27 |
| 11 | Check that NodeOUs are enabled in every MSP. Enroll Authorized Signers with `lt.role` in the certificate. Send the list of names to all Members. | Each Member's certificate administrator | Fri Feb 27 |

## Not needed for step 1, but with their own dates

| # | What | Who | By |
|---|------|-----|----|
| 12 | Enter or discharge everything still open on `orecustody25`, then close it to new transactions (Article 10.1). | K. Mejia; D. Perkins for the open cases | 23:59 Fri Feb 27 |
| 13 | Change the scale terminals to call `postTicket` with the new arguments, and give the loadmaster a way to post missed tickets from the paper tape. Confirm the ID of every scale and its first ticket number. | J. Cole with Vermilion, Nipigon and Old River | Fri Mar 13 |
| 14 | Set every title desk, the masters' terminal and the Bank's desk to reach the peers of two Members, so that the loss of one does not stop them (Article 4.4). | Each Member; K. Mejia | Fri Mar 13 |
| 15 | Survey PILE_LMD-1. Vermilion and Lakes Bank agree the opening balance in writing. Do not carry over the 2025 ledger balance: the same fault that shortened the bill in Case 1 also misstated the stockpile. | Superior Assay; Vermilion; Lakes Bank | Mon Mar 16 |
| 16 | Submit `openStockpile` and `openScale`. | Loading producers; Old River | Tue Mar 17 |
| 17 | Schedule `recordLapse` fifteen minutes before each lapse, on two machines run by different Members, and the weekly look at `erasureCalendar`. | K. Mejia; Lakes Bank | Tue Mar 17 |

## network/collections\_config.json

[Open the file](output/network/collections_config.json) · JSON data, 1 KB

```
[
  {
    "name": "collTermsVermilionErieview",
    "policy": "OR('ErieviewMSP.member', 'VermilionMSP.member', 'LakesBankMSP.member')",
    "requiredPeerCount": 1,
    "maxPeerCount": 4,
    "blockToLive": 0,
    "memberOnlyRead": true,
    "memberOnlyWrite": true,
    "endorsementPolicy": {
      "signaturePolicy": "AND('LakesBankMSP.peer', OR('ErieviewMSP.peer', 'VermilionMSP.peer'))"
    }
  },
  {
    "name": "collTermsNipigonErieview",
    "policy": "OR('ErieviewMSP.member', 'NipigonMSP.member')",
    "requiredPeerCount": 1,
    "maxPeerCount": 3,
    "blockToLive": 0,
    "memberOnlyRead": true,
    "memberOnlyWrite": true,
    "endorsementPolicy": {
      "signaturePolicy": "AND('ErieviewMSP.peer', 'NipigonMSP.peer')"
    }
  }
]
```

## network/configtx.yaml

[Open the file](output/network/configtx.yaml) · YAML, 12 KB

```
# LakeTitle - channel configuration, 2026 season
# channel: orecustody26     Hyperledger Fabric 2.5
#
# Policies. The same text is in the design paper, Appendix A.
#
#   P1  Two Members             /Channel/Application/Endorsement
#   P2  Lakes Bank and another  key-level, set by the chaincode; not in this file
#   P3  Vermilion terms         collections_config.json
#   P4  Nipigon terms           collections_config.json
#   P5  Three of four Members   /Channel/Application/LifecycleEndorsement  (nodes)
#                               /Channel/Admins, /Channel/Application/Admins,
#                               /Channel/Orderer/Admins                    (administrators)
#
# Article 2.3 counts a Member and its Affiliates as one. ErieviewMSP,
# VermilionMSP, OldRiverMSP and HuronLineMSP are therefore one Member: any one
# of them speaks for it, and all four together still count once. That leaves
# four Members, of whom two make P1 and three make a majority (Article 5.1).
# An ImplicitMeta MAJORITY rule counts organizations, not Members. With four of
# seven organizations in one Member it must not be used here at any level.
---
Organizations:

  - &ErieviewOrderer
    Name: ErieviewOrdererMSP
    ID: ErieviewOrdererMSP
    MSPDir: ../organizations/ordererOrganizations/erieview/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('ErieviewOrdererMSP.member')"
      Writers:
        Type: Signature
        Rule: "OR('ErieviewOrdererMSP.member')"
      Admins:
        Type: Signature
        Rule: "OR('ErieviewOrdererMSP.admin')"
    OrdererEndpoints:
      - osn0.cle.laketitle.net:7050   # Cleveland data center, hall B; in service
      - osn3.stv.laketitle.net:7050   # Strongsville, OH; new

  - &LakesBankOrderer
    Name: LakesBankOrdererMSP
    ID: LakesBankOrdererMSP
    MSPDir: ../organizations/ordererOrganizations/lakesbank/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('LakesBankOrdererMSP.member')"
      Writers:
        Type: Signature
        Rule: "OR('LakesBankOrdererMSP.member')"
      Admins:
        Type: Signature
        Rule: "OR('LakesBankOrdererMSP.admin')"
    OrdererEndpoints:
      - osn0.clb.laketitle.net:7050   # Columbus, OH; new
      - osn1.clb.laketitle.net:7050   # Cincinnati, OH; new

  - &NipigonOrderer
    Name: NipigonOrdererMSP
    ID: NipigonOrdererMSP
    MSPDir: ../organizations/ordererOrganizations/nipigon/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('NipigonOrdererMSP.member')"
      Writers:
        Type: Signature
        Rule: "OR('NipigonOrdererMSP.member')"
      Admins:
        Type: Signature
        Rule: "OR('NipigonOrdererMSP.admin')"
    OrdererEndpoints:
      - osn0.npp.laketitle.net:7050   # Thunder Bay, ON; new

  - &Erieview
    Name: ErieviewMSP
    ID: ErieviewMSP
    MSPDir: ../organizations/peerOrganizations/erieview/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('ErieviewMSP.admin', 'ErieviewMSP.peer', 'ErieviewMSP.client')"
      Writers:
        Type: Signature
        Rule: "OR('ErieviewMSP.admin', 'ErieviewMSP.client')"
      Admins:
        Type: Signature
        Rule: "OR('ErieviewMSP.admin')"
      Endorsement:
        Type: Signature
        Rule: "OR('ErieviewMSP.peer')"
    AnchorPeers:
      - Host: peer0.esc.laketitle.net
        Port: 7051

  - &Vermilion
    Name: VermilionMSP
    ID: VermilionMSP
    MSPDir: ../organizations/peerOrganizations/vermilion/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('VermilionMSP.admin', 'VermilionMSP.peer', 'VermilionMSP.client')"
      Writers:
        Type: Signature
        Rule: "OR('VermilionMSP.admin', 'VermilionMSP.client')"
      Admins:
        Type: Signature
        Rule: "OR('VermilionMSP.admin')"
      Endorsement:
        Type: Signature
        Rule: "OR('VermilionMSP.peer')"
    AnchorPeers:
      - Host: peer0.vtc.laketitle.net
        Port: 7051

  - &OldRiver
    Name: OldRiverMSP
    ID: OldRiverMSP
    MSPDir: ../organizations/peerOrganizations/oldriver/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('OldRiverMSP.admin', 'OldRiverMSP.peer', 'OldRiverMSP.client')"
      Writers:
        Type: Signature
        Rule: "OR('OldRiverMSP.admin', 'OldRiverMSP.client')"
      Admins:
        Type: Signature
        Rule: "OR('OldRiverMSP.admin')"
      Endorsement:
        Type: Signature
        Rule: "OR('OldRiverMSP.peer')"
    AnchorPeers:
      - Host: peer0.ord.laketitle.net
        Port: 7051

  - &HuronLine
    Name: HuronLineMSP
    ID: HuronLineMSP
    MSPDir: ../organizations/peerOrganizations/huronline/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('HuronLineMSP.admin', 'HuronLineMSP.peer', 'HuronLineMSP.client')"
      Writers:
        Type: Signature
        Rule: "OR('HuronLineMSP.admin', 'HuronLineMSP.client')"
      Admins:
        Type: Signature
        Rule: "OR('HuronLineMSP.admin')"
      Endorsement:
        Type: Signature
        Rule: "OR('HuronLineMSP.peer')"
    AnchorPeers:
      - Host: peer0.hls.laketitle.net
        Port: 7051

  - &SuperiorAssay
    Name: SuperiorAssayMSP
    ID: SuperiorAssayMSP
    MSPDir: ../organizations/peerOrganizations/superiorassay/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('SuperiorAssayMSP.admin', 'SuperiorAssayMSP.peer', 'SuperiorAssayMSP.client')"
      Writers:
        Type: Signature
        Rule: "OR('SuperiorAssayMSP.admin', 'SuperiorAssayMSP.client')"
      Admins:
        Type: Signature
        Rule: "OR('SuperiorAssayMSP.admin')"
      Endorsement:
        Type: Signature
        Rule: "OR('SuperiorAssayMSP.peer')"
    AnchorPeers:
      - Host: peer0.sas.laketitle.net
        Port: 7051

  - &LakesBank
    Name: LakesBankMSP
    ID: LakesBankMSP
    MSPDir: ../organizations/peerOrganizations/lakesbank/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('LakesBankMSP.admin', 'LakesBankMSP.peer', 'LakesBankMSP.client')"
      Writers:
        Type: Signature
        Rule: "OR('LakesBankMSP.admin', 'LakesBankMSP.client')"
      Admins:
        Type: Signature
        Rule: "OR('LakesBankMSP.admin')"
      Endorsement:
        Type: Signature
        Rule: "OR('LakesBankMSP.peer')"
    AnchorPeers:
      - Host: peer0.clb.laketitle.net
        Port: 7051

  - &Nipigon
    Name: NipigonMSP
    ID: NipigonMSP
    MSPDir: ../organizations/peerOrganizations/nipigon/msp
    Policies:
      Readers:
        Type: Signature
        Rule: "OR('NipigonMSP.admin', 'NipigonMSP.peer', 'NipigonMSP.client')"
      Writers:
        Type: Signature
        Rule: "OR('NipigonMSP.admin', 'NipigonMSP.client')"
      Admins:
        Type: Signature
        Rule: "OR('NipigonMSP.admin')"
      Endorsement:
        Type: Signature
        Rule: "OR('NipigonMSP.peer')"
    AnchorPeers:
      - Host: peer0.npp.laketitle.net
        Port: 7051

# V2_5 at application level turns on PurgePrivateData, which Article 7.3 needs.
# A peer older than 2.5 cannot run on this channel.
Capabilities:
  Channel: &ChannelCapabilities
    V2_0: true
  Orderer: &OrdererCapabilities
    V2_0: true
  Application: &ApplicationCapabilities
    V2_5: true

Application: &ApplicationDefaults
  Organizations:
  Policies:
    Readers:
      Type: ImplicitMeta
      Rule: "ANY Readers"
    Writers:
      Type: ImplicitMeta
      Rule: "ANY Writers"
    # P5, administrators
    Admins:
      Type: Signature
      Rule: "OutOf(3, OR('ErieviewMSP.admin', 'VermilionMSP.admin', 'OldRiverMSP.admin', 'HuronLineMSP.admin'), 'SuperiorAssayMSP.admin', 'LakesBankMSP.admin', 'NipigonMSP.admin')"
    # P5, nodes. Governs every chaincode definition: code, policies, collections.
    LifecycleEndorsement:
      Type: Signature

… (the rest is in the original file)
```

## network/deploy.sh

[Open the file](output/network/deploy.sh) · shell script, 12 KB

```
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

… (the rest is in the original file)
```

## not\_for\_circulation/Case3\_restricted\_schedule.docx

[Open the file](output/not_for_circulation/Case3_restricted_schedule.docx) · Word document, 38 KB

January 23, 2026. Restricted to the commercial desks of Nipigon Pellet Partners LP (seller) and Erieview Steel Corporation (buyer). It contains Commercial Terms. Not for Vermilion, Old River, Huron Line, Superior Assay or Lakes Bank.

#### The amount

**Nipigon owes Erieview \$54,173.77.** The settlement of September 19, 2025 stands. The difference is recorded as an adjustment.

|                           | **As settled** | **As corrected** |
|---------------------------|----------------|------------------|
| Certificate               | SA-25-0933     | SA-25-0933R      |
| Bill of lading weight, LT | 52,480.0       | 52,480.0         |
| Moisture                  | 1.21%          | 2.12%            |
| Dry weight, LT            | 51,844.992     | 51,367.424       |
| Iron, dry basis           | 65.10%         | 65.10%           |
| Price, per dry LT unit    | \$1.7425       | \$1.7425         |
| Amount payable            | \$5,881,127.40 | \$5,826,953.63   |
| **Adjustment**            |                | **−\$54,173.77** |

Method: wet tons × (1 − moisture) × percent iron × price, rounded once to the cent, as in Article 9.1 of the 2026 Agreement. It gives the September 19 figure exactly on the first certificate. Nipigon does not contest the corrected moisture.

Article 9.2 makes an adjustment due in ten business days but does not say from when. Counted from the corrected certificate of September 26, 2025, that was October 10, 2025. The cargo was sold under the 2025 Season Terms, so the due date is for counsel.

#### How the terms became known to others

In 2025 the terms of this sale were open to other Members in three ways:

- the price was sent as an ordinary argument, and so stands in a block that every Member holds;

- the settled amount was written on the open channel, and the price can be worked out from it with the weight and the assay, which are open;

- one private collection for all sales was held by Erieview, Vermilion, Nipigon and Lakes Bank.

Those entries cannot be erased from the 2025 channel, which Article 10.1 keeps readable for seven years. The adjustment should therefore be settled by letter and not posted on that channel with the 2025 settle function.

In 2026 Nipigon’s terms and amounts rest only on the Nodes of Nipigon and Erieview. They are not sent as ordinary arguments and not written to the open ledger, and they are erased between 120 and 180 days after final settlement.

## not\_for\_circulation/Note\_to\_B\_Esposito.docx

[Open the file](output/not_for_circulation/Note_to_B_Esposito.docx) · Word document, 40 KB

To: Brenda Esposito. January 23, 2026. Not for the Review Board or the Members. It holds Nipigon’s commercial terms and facts about Erieview’s holdings.

#### Settle before the paper leaves Erieview

**1. Huron Line is now an Affiliate, and the paper says so.** Sharon Gilbert’s schedule of November 6 shows Erieview’s stake went from 35 to 60 percent on October 31, 2025. With 100 percent of Vermilion and sole management of Old River, four of the seven organizations are one Member. Nipigon (12 percent, no control) is not. The whole design rests on this count. I have seen no notice of the change under Article 2.2. Denise should confirm the count and deal with the notice before January 27, because the paper will be how the Bank and Nipigon learn of it. The paper gives no percentages. If she disagrees about any of the three, the policies have to be rewritten.

**2. Version 1.3 is still in force on the 2025 channel.** Until February 27 any certificate marked operator=true can release a Bank lien. Since October 31 our group alone has four approvals of seven, so it can pass any entry or change there by itself. I advise withdrawing version 1.3 now, with the Bank, Nipigon and Superior Assay approving: since January 1 Article 5.1 asks for three of four Members. The paper does not mention that 1.3 is still live. You should tell the Bank rather than let it find out.

**3. Denise should read section 5 before it goes out.** Cases 2 and 4 describe how title moved without the Bank’s consent, and the Bank has reserved its rights. The paper states what the ledger shows and takes no position. The Case 4 change was submitted by Erieview.

#### Case 3: the amount

| **NP-2025-0061, 52,480.0 LT, Fe 65.10%, \$1.7425** | **Moisture** | **Amount**      |
|----------------------------------------------------|--------------|-----------------|
| Settled September 19, certificate SA-25-0933       | 1.21%        | \$5,881,127.40  |
| Article 9.1 on certificate SA-25-0933R             | 2.12%        | \$5,826,953.63  |
| **Nipigon owes Erieview**                          |              | **\$54,173.77** |

The formula reproduces the September 19 figure exactly, so the only change is the moisture. The same sum is in Case3_restricted_schedule.docx, written to go to Nipigon’s and Erieview’s commercial desks and nobody else.

**How Vermilion got the price.** In 2025 the price was an ordinary argument of setTerms, so it is in a block every Member holds. The settled amount was also on the open channel, and dividing it by tons, moisture and iron gives the price. And Vermilion’s Node was in the shared price collection. **All of this is still readable,** and Article 10.1 keeps it so for seven years. It cannot be erased. The paper says only that terms were held too widely and points to the schedule, so as not to teach the method. Nipigon should hear it from us.

#### To finish on the 2025 channel by February 27

- **No cargo may be open across the change-over (Article 10.1).** Cases 1, 3 and 4 have money open, and the Bank holds that its lien in Case 4 still attaches. These need signed settlements by then.

- **Case 1.** The 2025 code cannot correct a bill. Use a correction signed by Vermilion, Huron Line and Erieview for 58,274.8 LT. First read tickets 48823 and 49955 (50.2 LT together) off the tape and file a copy. The scale house keeps tapes only 45 days, which ran out on September 28.

- **Case 1 price.** The private copy on the Nodes expired by block count no later than about December 19, if it was set on or before loading day. Pay from the contract.

- **Case 3.** Do not post the adjustment with settle. It would publish the price again.

- **Other bills are wrong too.** On the same day, to 15:59, LM-2025-0148 was 577.0 LT short (28 tickets dropped, 5 doubled) and rail receipts 1,440.1 LT short. Old River’s discharge count for NP-2025-0052 was 250.9 LT over (10 doubled). In every month but February 2025, about one transaction in five failed. Recount every 2025 bill from its tickets. The LMD-1 balance the Bank watches is wrong for the same reason, so open 2026 on a survey.

#### For Gary Andrews

His request, the provisional amount in the same entry as title, is refused; section 6 of the paper gives the reason. He still gets what he wants from it. The amount can be agreed as soon as the bill is issued, and payables’ clock starts from the title entry. For weekends, the answer is to ask the Bank for the Release on the last banking day before loading.

#### What I assumed

- Any one of the four group organizations can give the group’s approval.

- Limits I chose: five minutes between a stated time and a Node’s clock; no title in the last 15 minutes before a lapse.

- Names of the four new ordering nodes, channel name orecustody26, and some certificate paths in deploy.sh.

- Erieview is the buyer in every sale. Each rail dumper feeds one stockpile.

- The master alone signs a corrected bill, at a weight the ledger counts. After title has passed, it cannot exceed the Release. A dispute notice is closed by the side that gave it. Either commercial desk may submit the erasure.

- I added one record that is not on the 2026 sheet: each scale’s owner, direction and first ticket.

#### What I ran, and what I did not

| **Run here**                                                                                                                        | **Not run**                                                                                          |
|-------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| Chaincode built, vetted and tested with Go 1.24 against stand-in modules I typed from memory of the Fabric interfaces               | Any compile against the real modules. The versions in go.mod are from memory. There is no go.sum yet |
| Tests on a simulated ledger: all five cases, P1 to P4 against all 128 combinations of organizations, the floor, settlement, erasure | Any peer, ordering node, CouchDB or network. Erasure (PurgePrivateData) on a real Node               |
| All 7,248 ticket transactions of August 14 replayed                                                                                 | Load at 1,000 tickets an hour on real hardware, or the time a 2,331-ticket close takes               |
| A test that P1, P3 and P4 read the same in code and configuration; a comparison of the paper with both, P5 included                 | Reading a real certificate’s role (identify in call.go)                                              |
| deploy.sh, all 13 steps, with dummy Fabric tools; YAML and JSON parsed                                                              | configtxgen on configtx.yaml; deploy.sh with real tools                                              |

## oretitle/assay.go

[Open the file](output/oretitle/assay.go) · GO file, 3 KB

```
package main

import "fmt"

// Assay is written once per certificate at ASY_<certificate>. ASP_<cargo>
// names the one in effect. A corrected certificate names the one it replaces,
// and both stay readable (Articles 3.2 and 3.4).
type Assay struct {
	CertificateNo string  `json:"certificateNo"`
	CargoNo       string  `json:"cargoNo"`
	MoisturePct   Percent `json:"moisturePct"`
	IronPctDry    Percent `json:"ironPctDry"`
	Replaces      string  `json:"replaces,omitempty"`
	Reason        string  `json:"reason,omitempty"`
	Chemist       Stamp   `json:"chemist"`
}

type assayPointer struct {
	CargoNo       string   `json:"cargoNo"`
	CertificateNo string   `json:"certificateInEffect"`
	All           []string `json:"certificatesInOrder"`
}

func assayKey(cert string) string           { return "ASY_" + cert }
func assayPointerKey(cargoNo string) string { return "ASP_" + cargoNo }

func recordAssay(c *call) ([]byte, error) {
	var p assayPointer
	found, err := c.read(assayPointerKey(c.arg(0)), &p)
	if err != nil {
		return nil, err
	}
	if found {
		return nil, fmt.Errorf("certificate %s is in effect for %s; use correctAssay", p.CertificateNo, c.arg(0))
	}
	return nil, c.writeAssay(&p, c.arg(1), "", c.arg(2), c.arg(3), "")
}

func correctAssay(c *call) ([]byte, error) {
	if err := need(c.arg(5), "a reason"); err != nil {
		return nil, err
	}
	var p assayPointer
	if err := c.must(assayPointerKey(c.arg(0)), "assay for "+c.arg(0), &p); err != nil {
		return nil, err
	}
	if p.CertificateNo != c.arg(2) {
		return nil, fmt.Errorf("the certificate in effect for %s is %s, not %s", c.arg(0), p.CertificateNo, c.arg(2))
	}
	return nil, c.writeAssay(&p, c.arg(1), c.arg(2), c.arg(3), c.arg(4), c.arg(5))
}

func (c *call) writeAssay(p *assayPointer, cert, replaces, moisture, iron, reason string) error {
	if err := c.mustBe(roleChemist, superiorAssay); err != nil {
		return err
	}
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return err
	}
	if k.Status != statusLoading && k.Status != statusClosed {
		return fmt.Errorf("%s is %s and has no sample", k.CargoNo, k.Status)
	}
	if !certPattern.MatchString(cert) {
		return fmt.Errorf("%q is not a certificate number", cert)
	}
	m, err := parseFixed(moisture, 2)
	if err != nil {
		return err
	}
	fe, err := parseFixed(iron, 2)
	if err != nil {
		return err
	}
	if m < 0 || m >= 10000 || fe <= 0 || fe >= 10000 {
		return fmt.Errorf("moisture and iron must each lie between 0 and 100 percent")
	}
	s, err := c.stamp()
	if err != nil {
		return err
	}
	if err := c.writeOnce(assayKey(cert), &Assay{cert, k.CargoNo, Percent(m), Percent(fe), replaces, reason, s}); err != nil {
		return err
	}
	p.CargoNo, p.CertificateNo, p.All = k.CargoNo, cert, append(p.All, cert)
	return c.writePointer(assayPointerKey(k.CargoNo), p)
}

func (c *call) assayInEffect(cargoNo string) (*Assay, error) {
	var p assayPointer
	if err := c.must(assayPointerKey(cargoNo), "assay for "+cargoNo, &p); err != nil {
		return nil, err
	}
	var a Assay
	return &a, c.must(assayKey(p.CertificateNo), "certificate "+p.CertificateNo, &a)
}
```

## oretitle/bill.go

[Open the file](output/oretitle/bill.go) · GO file, 5 KB

```
package main

import (
	"encoding/json"
	"fmt"
)

// Bill is the electronic bill of lading. BL_<cargo> is the one authoritative
// copy and names the one Holder (Article 3.1). Every version is also kept,
// written once, at BLV_<cargo>_<version>, and every change of Holder at TRF_.
type Bill struct {
	CargoNo      string `json:"cargoNo"`
	Version      int    `json:"version"`
	CloseVersion int    `json:"loadingCloseVersion"`
	Vessel       string `json:"vessel"`
	WeightLT     Tons   `json:"weightLT"`
	Shipper      string `json:"shipper"`
	Consignee    string `json:"consignee"`
	Holder       string `json:"holder"`
	Encumbered   bool   `json:"encumbered"`
	TransferNo   int    `json:"lastTransferNo,omitempty"`
	Corrects     int    `json:"correctsVersion,omitempty"`
	Reason       string `json:"correctionReason,omitempty"`
	Issued       Stamp  `json:"issuedBy"`
}

func billKey(cargoNo string) string { return "BL_" + cargoNo }

func billVersionKey(cargoNo string, v int) string { return fmt.Sprintf("BLV_%s_%03d", cargoNo, v) }

func (c *call) bill(cargoNo string) (*Bill, error) {
	if !cargoPattern.MatchString(cargoNo) {
		return nil, fmt.Errorf("%q is not a %s cargo number", cargoNo, season)
	}
	var b Bill
	return &b, c.must(billKey(cargoNo), "bill of lading for "+cargoNo, &b)
}

// recount proves the close still stands at the moment a bill is written.
func (c *call) recount(k *Cargo) (*LoadingClose, error) {
	var l LoadingClose
	if err := c.must(closeKey(k.CargoNo, k.CloseVersion), "loading close", &l); err != nil {
		return nil, err
	}
	total, count, err := c.tally(k.CargoNo, l.Runs)
	if err != nil {
		return nil, err
	}
	if total != l.TotalLT || count != l.TicketCount {
		return nil, fmt.Errorf("the tickets now come to %s LT in %d tickets but loading closed at %s LT in %d; the loadmaster must correct the close",
			total, count, l.TotalLT, l.TicketCount)
	}
	return &l, nil
}

// issueBill takes no weight from the caller. The encumbrance is part of the
// bill from its first moment: there is no separate lien entry to come late.
func issueBill(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleMaster, huronLine); err != nil {
		return nil, err
	}
	if k.Status != statusClosed {
		return nil, fmt.Errorf("%s is %s; loading must be closed first", k.CargoNo, k.Status)
	}
	var old Bill
	if found, err := c.read(billKey(k.CargoNo), &old); err != nil || found {
		return nil, orElse(err, "a bill of lading for %s is already issued", k.CargoNo)
	}
	l, err := c.recount(k)
	if err != nil {
		return nil, err
	}
	var n Nomination
	if err := c.must(nominationKey(k.CargoNo), "nomination", &n); err != nil {
		return nil, err
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	b := &Bill{CargoNo: k.CargoNo, Version: 1, CloseVersion: l.Version, Vessel: n.Vessel, WeightLT: l.TotalLT,
		Shipper: k.Shipper, Consignee: k.Consignee, Holder: k.Shipper, Encumbered: creditParties[k.Shipper], Issued: s}
	return c.saveBill(b)
}

func (c *call) saveBill(b *Bill) ([]byte, error) {
	if err := c.writeOnce(billVersionKey(b.CargoNo, b.Version), b); err != nil {
		return nil, err
	}
	if err := c.writePointer(billKey(b.CargoNo), b); err != nil {
		return nil, err
	}
	policy := policyTwoMembers
	if b.Encumbered {
		policy = policyBankAndOther
	}
	if err := c.protect(billKey(b.CargoNo), policy); err != nil {
		return nil, err
	}
	return json.Marshal(b)
}

// correctBill issues a further version at the weight of a corrected close. The
// Holder does not change.
func correctBill(c *call) ([]byte, error) {
	b, err := c.bill(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleMaster, huronLine); err != nil {
		return nil, err
	}
	if err := need(c.arg(1), "a reason"); err != nil {
		return nil, err
	}
	k, err := c.cargo(b.CargoNo)
	if err != nil {
		return nil, err
	}
	if k.CloseVersion <= b.CloseVersion {
		return nil, fmt.Errorf("the bill already follows close version %d; the loadmaster must correct the close first", k.CloseVersion)
	}
	l, err := c.recount(k)
	if err != nil {
		return nil, err
	}
	if creditParties[b.Shipper] && !b.Encumbered {
		// Title has passed on a Release. Its tonnage still binds the bill.
		var r Release
		if err := c.must(releaseKey(b.CargoNo), "Release for "+b.CargoNo, &r); err != nil {
			return nil, err
		}
		if l.TotalLT > r.MostLT {
			return nil, fmt.Errorf("%s LT is more than the %s LT in the Release on which title passed", l.TotalLT, r.MostLT)
		}
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	b.Corrects = b.Version
	b.Version++
	b.CloseVersion, b.WeightLT, b.Reason, b.Issued = l.Version, l.TotalLT, c.arg(1), s
	return c.saveBill(b)
}
```

## oretitle/call.go

[Open the file](output/oretitle/call.go) · GO file, 7 KB

```
package main

// What every function shares: who is calling, what time it is, and the two
// ways of writing. A record is written once and never again (Article 3.2). A
// pointer says which record is now in effect and may move.

import (
	"bytes"
	"encoding/json"
	"errors"
	"fmt"
	"time"

	"github.com/hyperledger/fabric-chaincode-go/pkg/cid"
	"github.com/hyperledger/fabric-chaincode-go/shim"
)

// Signer is the enrolled certificate behind an entry.
type Signer struct {
	MSP    string `json:"msp"`
	Name   string `json:"name"`
	Serial string `json:"certificateSerial"`
	Role   string `json:"role"`
}

// Stamp is who made an entry, when, and in which transaction.
type Stamp struct {
	By   Signer `json:"by"`
	At   string `json:"at"`
	TxID string `json:"txId"`
}

// identify and nodeClock are variables only so that tests can stand in for a
// certificate and a clock.
var identify = func(stub shim.ChaincodeStubInterface) (Signer, error) {
	mspID, err := cid.GetMSPID(stub)
	if err != nil {
		return Signer{}, fmt.Errorf("cannot read the caller's Member: %w", err)
	}
	cert, err := cid.GetX509Certificate(stub)
	if err != nil || cert == nil {
		return Signer{}, fmt.Errorf("cannot read the caller's certificate: %v", err)
	}
	role, _, err := cid.GetAttributeValue(stub, roleAttribute)
	if err != nil {
		return Signer{}, fmt.Errorf("cannot read %s: %w", roleAttribute, err)
	}
	return Signer{MSP: mspID, Name: cert.Subject.CommonName, Serial: cert.SerialNumber.Text(16), Role: role}, nil
}

var nodeClock = time.Now

type call struct {
	stub shim.ChaincodeStubInterface
	who  Signer
	args []string
}

func (c *call) arg(i int) string { return c.args[i] }

// stated is the time written in the transaction. The caller sets it, so it is
// a claim and nothing more until checkedTime has tested it.
func (c *call) stated() (time.Time, error) {
	ts, err := c.stub.GetTxTimestamp()
	if err != nil {
		return time.Time{}, fmt.Errorf("cannot read the transaction time: %w", err)
	}
	return ts.AsTime().UTC(), nil
}

// checkedTime tests the stated time against the clock of the Node running
// this code. It returns both. Each endorsing Node does this with its own
// clock. The Node's clock is never written, so honest Nodes still agree on
// the result.
func (c *call) checkedTime() (stated, node time.Time, err error) {
	stated, err = c.stated()
	if err != nil {
		return
	}
	node = nodeClock().UTC()
	skew := node.Sub(stated)
	if skew < 0 {
		skew = -skew
	}
	if skew > maxClockSkew {
		err = fmt.Errorf("the transaction states the time as %s but this Node's clock differs by more than %s; correct the terminal clock and submit again",
			stated.Format(time.RFC3339), maxClockSkew)
	}
	return
}

// stamp marks an entry after testing the stated time.
func (c *call) stamp() (Stamp, error) {
	stated, _, err := c.checkedTime()
	if err != nil {
		return Stamp{}, err
	}
	return Stamp{By: c.who, At: stated.Format(time.RFC3339), TxID: c.stub.GetTxID()}, nil
}

// postedStamp marks an entry whose stated time is recorded but not relied on.
// Only scale tickets use it: a slow terminal clock must not lose a ticket.
func (c *call) postedStamp() (Stamp, error) {
	stated, err := c.stated()
	if err != nil {
		return Stamp{}, err
	}
	return Stamp{By: c.who, At: stated.Format(time.RFC3339), TxID: c.stub.GetTxID()}, nil
}

// mustBe checks the authority of Schedule B: the role and the Member.
func (c *call) mustBe(role, mspID string) error {
	if c.who.Role != role || c.who.MSP != mspID {
		return fmt.Errorf("this needs %s=%s enrolled by %s; the caller is %s with role %q",
			roleAttribute, role, mspID, c.who.MSP, c.who.Role)
	}
	return nil
}

// mustEnrol accepts any caller enrolled by a Member.
func (c *call) mustEnrol() error {
	if !members[c.who.MSP] {
		return fmt.Errorf("%s is not a Member", c.who.MSP)
	}
	return nil
}

func (c *call) read(key string, v interface{}) (bool, error) {
	b, err := c.stub.GetState(key)
	if err != nil {
		return false, fmt.Errorf("cannot read %s: %w", key, err)
	}
	if b == nil {
		return false, nil
	}
	if err := json.Unmarshal(b, v); err != nil {
		return false, fmt.Errorf("%s is not readable: %w", key, err)
	}
	return true, nil
}

// must reads a key that has to exist.
func (c *call) must(key, what string, v interface{}) error {
	ok, err := c.read(key, v)
	if err == nil && !ok {
		err = fmt.Errorf("there is no %s", what)
	}
	return err
}

// writeOnce writes a record and refuses if one is there. Reading the key puts
// it in the read set, so two such entries in one block cannot both commit.
func (c *call) writeOnce(key string, v interface{}) error {
	b, err := c.stub.GetState(key)
	if err != nil {
		return fmt.Errorf("cannot read %s: %w", key, err)
	}
	if b != nil {
		return fmt.Errorf("%s is already recorded and cannot be replaced", key)
	}
	return c.writePointer(key, v)
}

func (c *call) writePointer(key string, v interface{}) error {
	b, err := json.Marshal(v)
	if err != nil {
		return err
	}
	return c.stub.PutState(key, b)
}

// protect sets the policy that the next write of key must meet.
func (c *call) protect(key string, r rule) error {
	ep, err := r.envelope()
	if err != nil {
		return err
	}
	return c.stub.SetStateValidationParameter(key, ep)
}

// scan walks a key range in order. Fabric repeats the range at commit and
// refuses the transaction if a key was added, changed or removed in it. That
// is not true of a CouchDB query, so this package makes none.
func (c *call) scan(from, to string, each func(key string, value []byte) error) error {
	it, err := c.stub.GetStateByRange(from, to)
	if err != nil {
		return fmt.Errorf("cannot read %s: %w", from, err)
	}
	defer it.Close()
	for it.HasNext() {
		kv, err := it.Next()
		if err != nil {
			return err
		}
		if err := each(kv.Key, kv.Value); err != nil {
			return err
		}
	}
	return nil
}

// scanPrefix walks every key that starts with prefix, which must end in '_'.
func (c *call) scanPrefix(prefix string, each func(key string, value []byte) error) error {
	return c.scan(prefix, prefix[:len(prefix)-1]+"`", each) // '`' follows '_'
}

// secret reads one JSON document from the transient field, which Fabric does
// not write to the ledger.
func (c *call) secret(name string, v interface{}) error {
	m, err := c.stub.GetTransient()
	if err != nil {
		return errors.New("cannot read the transient field")
	}
	b, ok := m[name]
	if !ok {
		return fmt.Errorf("send %q in the transient field, not as an argument", name)
	}
	d := json.NewDecoder(bytes.NewReader(b))
	d.DisallowUnknownFields()
	if err := d.Decode(v); err != nil {
		// The cause may quote the value, so it is left out of the message.
		return fmt.Errorf("transient %q is not in the expected form", name)
	}
	return nil
}

func need(value, what string) error {
	if value == "" {
		return fmt.Errorf("%s is required", what)
	}
	return nil
}
```

## oretitle/fixed.go

[Open the file](output/oretitle/fixed.go) · GO file, 3 KB

```
package main

// Fixed-point quantities. No floating point is used anywhere in this package:
// two Nodes must reach the same bytes, and Article 9.1 rounds once.

import (
	"encoding/json"
	"fmt"
	"math/big"
	"strings"
)

type (
	Tons    int64 // tenths of a long ton
	Percent int64 // hundredths of one percent
	Price   int64 // ten-thousandths of a dollar, per dry long ton unit
	Dollars int64 // cents
)

// parseFixed reads a plain decimal with at most places digits after the point.
func parseFixed(s string, places int) (int64, error) {
	bad := fmt.Errorf("%q is not a number with at most %d decimal places", s, places)
	t, neg := s, false
	if strings.HasPrefix(t, "-") {
		t, neg = t[1:], true
	}
	whole, frac := t, ""
	if i := strings.IndexByte(t, '.'); i >= 0 {
		whole, frac = t[:i], t[i+1:]
		if frac == "" {
			return 0, bad
		}
	}
	if whole == "" || len(frac) > places || len(whole) > 12 {
		return 0, bad
	}
	var v int64
	for _, r := range whole + frac + strings.Repeat("0", places-len(frac)) {
		if r < '0' || r > '9' {
			return 0, bad
		}
		v = v*10 + int64(r-'0')
	}
	if neg {
		v = -v
	}
	return v, nil
}

func formatFixed(v int64, places int) string {
	sign := ""
	if v < 0 {
		sign, v = "-", -v
	}
	d := fmt.Sprintf("%0*d", places+1, v)
	return sign + d[:len(d)-places] + "." + d[len(d)-places:]
}

func unquoteFixed(b []byte, places int) (int64, error) {
	var s string
	if err := json.Unmarshal(b, &s); err != nil {
		return 0, err
	}
	return parseFixed(s, places)
}

func (v Tons) String() string    { return formatFixed(int64(v), 1) }
func (v Percent) String() string { return formatFixed(int64(v), 2) }
func (v Price) String() string   { return formatFixed(int64(v), 4) }
func (v Dollars) String() string { return formatFixed(int64(v), 2) }

func (v Tons) MarshalJSON() ([]byte, error)    { return json.Marshal(v.String()) }
func (v Percent) MarshalJSON() ([]byte, error) { return json.Marshal(v.String()) }
func (v Price) MarshalJSON() ([]byte, error)   { return json.Marshal(v.String()) }
func (v Dollars) MarshalJSON() ([]byte, error) { return json.Marshal(v.String()) }

func (v *Tons) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 1)
	*v = Tons(n)
	return err
}

func (v *Percent) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 2)
	*v = Percent(n)
	return err
}

func (v *Price) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 4)
	*v = Price(n)
	return err
}

func (v *Dollars) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 2)
	*v = Dollars(n)
	return err
}

func parseTons(s string) (Tons, error) {
	n, err := parseFixed(s, 1)
	if err == nil && n <= 0 {
		err = fmt.Errorf("weight must be more than zero, got %s", s)
	}
	return Tons(n), err
}

// amountPayable is Article 9.1: wet long tons, times one less the moisture
// fraction, times percent iron in the dry pellets, times dollars per dry long
// ton unit, rounded half up to the cent once, at the end.
func amountPayable(wet Tons, moisture, iron Percent, price Price) Dollars {
	x := big.NewInt(int64(wet))                 // x 10
	x.Mul(x, big.NewInt(10000-int64(moisture))) // x 10^4
	x.Mul(x, big.NewInt(int64(iron)))           // x 10^2
	x.Mul(x, big.NewInt(int64(price)))          // x 10^4
	// x is dollars times 10^11, so cents times 10^9.
	x.Add(x, big.NewInt(500000000))
	x.Quo(x, big.NewInt(1000000000))
	return Dollars(x.Int64())
}
```

## oretitle/go.mod

[Open the file](output/oretitle/go.mod) · MOD file, 1 KB

```
module laketitle.net/oretitle

go 1.18

// Pinned from memory on a machine with no module access. Run "go mod tidy"
// and "go mod vendor" once, confirm these are the versions you want, and
// commit go.sum and vendor/ so that every Member builds the same package.
require (
	github.com/golang/protobuf v1.5.3
	github.com/hyperledger/fabric-chaincode-go v0.0.0-20230731094759-d626e9ab09b9
	github.com/hyperledger/fabric-protos-go v0.3.0
)
```

## oretitle/ledger\_test.go

[Open the file](output/oretitle/ledger_test.go) · GO file, 8 KB

```
package main

// A small ledger for tests. It follows the Fabric 2.5 rules this chaincode
// leans on: a function sees committed state only, never its own writes; keys
// and ranges it read are tested again at commit; each written key must meet
// its own policy if it has one, else its collection's, else P1. It is not
// Fabric. It embeds the stub interface, so a call the chaincode makes that is
// not modelled here fails the test.

import (
	"encoding/json"
	"fmt"
	"sort"
	"strings"
	"testing"
	"time"

	"github.com/golang/protobuf/proto"
	"github.com/golang/protobuf/ptypes/timestamp"
	"github.com/hyperledger/fabric-chaincode-go/shim"
	"github.com/hyperledger/fabric-protos-go/common"
	"github.com/hyperledger/fabric-protos-go/ledger/queryresult"
	"github.com/hyperledger/fabric-protos-go/msp"
)

const (
	valid         = "VALID"
	mvccConflict  = "MVCC_READ_CONFLICT"
	phantom       = "PHANTOM_READ_CONFLICT"
	policyFailure = "ENDORSEMENT_POLICY_FAILURE"
)

type item struct {
	value   []byte
	version int
}

type ledger struct {
	t       *testing.T
	state   map[string]item
	policy  map[string][]byte
	private map[string]item // collection + "/" + key
	clock   time.Time
	n       int
	open    []string // everything a submitted entry shows to all Members
}

type entry struct {
	shim.ChaincodeStubInterface
	l         *ledger
	who       Signer
	stated    time.Time
	fn        string
	args      []string
	transient map[string][]byte
	id        string

	reads   map[string]int
	ranges  [][2]string
	seen    []string
	writes  map[string][]byte
	policy  map[string][]byte
	pwrites map[string][]byte // nil value is a purge
	event   []byte
	out     []byte
	err     string
}

var opening = time.Date(2026, 3, 18, 12, 0, 0, 0, time.UTC)

func newLedger(t *testing.T) *ledger {
	l := &ledger{t: t, state: map[string]item{}, policy: map[string][]byte{}, private: map[string]item{}, clock: opening}
	identify = func(s shim.ChaincodeStubInterface) (Signer, error) { return s.(*entry).who, nil }
	nodeClock = func() time.Time { return l.clock }
	return l
}

func (e *entry) GetFunctionAndParameters() (string, []string) { return e.fn, e.args }
func (e *entry) GetTxID() string                              { return e.id }
func (e *entry) GetTransient() (map[string][]byte, error)     { return e.transient, nil }
func (e *entry) SetEvent(_ string, b []byte) error            { e.event = b; return nil }
func (e *entry) GetTxTimestamp() (*timestamp.Timestamp, error) {
	return &timestamp.Timestamp{Seconds: e.stated.Unix(), Nanos: int32(e.stated.Nanosecond())}, nil
}

func (e *entry) GetState(k string) ([]byte, error) {
	it := e.l.state[k]
	e.reads[k] = it.version
	return it.value, nil
}

func (e *entry) PutState(k string, v []byte) error { e.writes[k] = v; return nil }

func (e *entry) SetStateValidationParameter(k string, p []byte) error { e.policy[k] = p; return nil }

func (e *entry) GetPrivateData(coll, k string) ([]byte, error) {
	it := e.l.private[coll+"/"+k]
	e.reads["private:"+coll+"/"+k] = it.version
	return it.value, nil
}

func (e *entry) PutPrivateData(coll, k string, v []byte) error {
	e.pwrites[coll+"/"+k] = v
	return nil
}

func (e *entry) PurgePrivateData(coll, k string) error { e.pwrites[coll+"/"+k] = nil; return nil }

type iterator struct {
	l    *ledger
	keys []string
}

func (i *iterator) HasNext() bool { return len(i.keys) > 0 }
func (i *iterator) Close() error  { return nil }
func (i *iterator) Next() (*queryresult.KV, error) {
	k := i.keys[0]
	i.keys = i.keys[1:]
	return &queryresult.KV{Key: k, Value: i.l.state[k].value}, nil
}

func (l *ledger) between(from, to string) (keys []string) {
	for k := range l.state {
		if k >= from && k < to {
			keys = append(keys, k)
		}
	}
	sort.Strings(keys)
	return
}

func (l *ledger) fingerprint(from, to string) string {
	var b strings.Builder
	for _, k := range l.between(from, to) {
		fmt.Fprintf(&b, "%s@%d ", k, l.state[k].version)
	}
	return b.String()
}

func (e *entry) GetStateByRange(from, to string) (shim.StateQueryIteratorInterface, error) {
	e.ranges = append(e.ranges, [2]string{from, to})
	e.seen = append(e.seen, e.l.fingerprint(from, to))
	return &iterator{e.l, e.l.between(from, to)}, nil
}

// check runs a function without committing it.
func (l *ledger) check(who Signer, fn string, args ...string) *entry {
	return l.checkWith(who, nil, l.clock, fn, args...)
}

func (l *ledger) checkWith(who Signer, secret map[string]string, stated time.Time, fn string, args ...string) *entry {
	l.n++
	e := &entry{l: l, who: who, stated: stated, fn: fn, args: args, id: fmt.Sprintf("tx%06d", l.n), transient: map[string][]byte{},
		reads: map[string]int{}, writes: map[string][]byte{}, policy: map[string][]byte{}, pwrites: map[string][]byte{}}
	for k, v := range secret {
		e.transient[k] = []byte(v)
	}
	r := OreTitle{}.Invoke(e)
	e.out, e.err = r.Payload, r.Message
	return e
}

var collectionPolicies = map[string]rule{collVermilion: policyVermilionTerms, collNipigon: policyNipigonTerms}

func (l *ledger) meets(ep []byte, nodes []string) bool {
	env := &common.SignaturePolicyEnvelope{}
	if err := proto.Unmarshal(ep, env); err != nil {
		l.t.Fatal(err)
	}
	var eval func(*common.SignaturePolicy) bool
	eval = func(p *common.SignaturePolicy) bool {
		if n := p.GetNOutOf(); n != nil {
			met := int32(0)
			for _, r := range n.Rules {
				if eval(r) {
					met++
				}
			}
			return met >= n.N
		}
		role := &msp.MSPRole{}
		if err := proto.Unmarshal(env.Identities[p.GetSignedBy()].Principal, role); err != nil {
			l.t.Fatal(err)
		}
		for _, n := range nodes {
			if n == role.MspIdentifier && role.Role == msp.MSPRole_PEER {
				return true
			}
		}
		return false
	}
	return eval(env.Rule)
}

func (l *ledger) meetsRule(r rule, nodes []string) bool {
	ep, err := r.envelope()
	if err != nil {
		l.t.Fatal(err)
	}
	return l.meets(ep, nodes)
}

func (e *entry) policyOK(nodes []string) bool {
	l, checked := e.l, false
	for _, set := range []map[string][]byte{e.writes, e.policy} {
		for k := range set {
			checked = true
			if ep := l.policy[k]; ep != nil {
				if !l.meets(ep, nodes) {
					return false
				}
			} else if !l.meetsRule(policyTwoMembers, nodes) {
				return false
			}
		}
	}
	for k := range e.pwrites {
		checked = true
		if !l.meetsRule(collectionPolicies[k[:strings.Index(k, "/")]], nodes) {
			return false
		}
	}
	return checked || l.meetsRule(policyTwoMembers, nodes)
}

// commit orders and validates one entry endorsed by the given Nodes.
func (l *ledger) commit(e *entry, nodes ...string) string {
	l.t.Helper()
	if e.err != "" {
		l.t.Fatalf("%s was refused: %s", e.fn, e.err)
	}
	if !e.policyOK(nodes) {
		return policyFailure
	}
	for k, v := range e.reads {
		have := l.state[k].version
		if strings.HasPrefix(k, "private:") {
			have = l.private[k[8:]].version
		}
		if have != v {
			return mvccConflict
		}
	}
	for i, r := range e.ranges {
		if l.fingerprint(r[0], r[1]) != e.seen[i] {
			return phantom
		}
	}
	l.n++
	for k, v := range e.writes {
		l.state[k] = item{v, l.n}
		l.open = append(l.open, k, string(v))
	}
	for k, p := range e.policy {
		l.policy[k] = p
	}
	for k, v := range e.pwrites {
		if v == nil {
			delete(l.private, k)
		} else {
			l.private[k] = item{v, l.n}
		}
	}
	l.open = append(l.open, e.fn, string(e.out), string(e.event))
	l.open = append(l.open, e.args...)
	return valid
}

// ok runs and commits, and fails the test unless the entry is VALID.
func (l *ledger) ok(nodes []string, who Signer, fn string, args ...string) []byte {
	l.t.Helper()
	return l.okWith(nodes, who, nil, fn, args...)
}

func (l *ledger) okWith(nodes []string, who Signer, secret map[string]string, fn string, args ...string) []byte {
	l.t.Helper()
	e := l.checkWith(who, secret, l.clock, fn, args...)
	if code := l.commit(e, nodes...); code != valid {
		l.t.Fatalf("%s %v: %s", fn, args, code)
	}
	return e.out
}

// refused fails the test unless the function refuses with text in its reason.
func (e *entry) refused(text string) {
	e.l.t.Helper()

… (the rest is in the original file)
```

## oretitle/loading.go

[Open the file](output/oretitle/loading.go) · GO file, 6 KB

```
package main

import (
	"encoding/json"
	"fmt"
	"sort"
	"strings"
)

// ScaleRun is the first and last ticket a cargo took on one scale, read by the
// loadmaster from the paper tape.
type ScaleRun struct {
	ScaleID string `json:"scaleId"`
	First   int64  `json:"firstTicketNo"`
	Last    int64  `json:"lastTicketNo"`
}

// LoadingClose is written once per version.
type LoadingClose struct {
	CargoNo       string     `json:"cargoNo"`
	Version       int        `json:"version"`
	Runs          []ScaleRun `json:"scaleRuns"`
	TicketCount   int        `json:"ticketCount"`
	TotalLT       Tons       `json:"totalLT"`
	OverTolerance bool       `json:"outsideNominationTolerance"`
	Replaces      int        `json:"correctsVersion,omitempty"`
	Reason        string     `json:"correctionReason,omitempty"`
	Closed        Stamp      `json:"closed"`
}

func closeKey(cargoNo string, version int) string {
	return fmt.Sprintf("LCL_%s_%03d", cargoNo, version)
}

func parseRuns(s string) ([]ScaleRun, error) {
	var runs []ScaleRun
	if err := json.Unmarshal([]byte(s), &runs); err != nil || len(runs) == 0 {
		return nil, fmt.Errorf(`runs must look like [{"scaleId":"LMD-S1","firstTicketNo":48211,"lastTicketNo":50541}]`)
	}
	sort.Slice(runs, func(i, j int) bool { return runs[i].ScaleID < runs[j].ScaleID })
	for i, r := range runs {
		if r.First < 1 || r.Last < r.First {
			return nil, fmt.Errorf("the run on %s is not a range", r.ScaleID)
		}
		if i > 0 && runs[i-1].ScaleID == r.ScaleID {
			return nil, fmt.Errorf("%s is listed twice; give its first and last ticket for this cargo", r.ScaleID)
		}
	}
	return runs, nil
}

// tally adds the tickets of a cargo and proves the count (Article 3.3). It
// refuses unless, on every scale that has a ticket for the cargo:
//   - the first and last tickets recorded are the first and last on the tape;
//   - every number between them is recorded, for this cargo or another;
//   - the ticket before the first is recorded, so the previous run has no
//     loose end that belongs here.
//
// Each ticket has one key, so none can be added twice. The range is repeated
// at commit, so a ticket that arrives meanwhile voids the result.
func (c *call) tally(cargoNo string, runs []ScaleRun) (total Tons, count int, err error) {
	byScale := map[string]map[int64]bool{}
	err = c.scanPrefix("ITK_"+cargoNo+"_", func(_ string, b []byte) error {
		var e indexEntry
		if err := unmarshal(b, &e); err != nil || !e.Counts {
			return err
		}
		if byScale[e.ScaleID] == nil {
			byScale[e.ScaleID] = map[int64]bool{}
		}
		byScale[e.ScaleID][e.TicketNo] = true
		total += e.GrossLT
		count++
		return nil
	})
	if err != nil {
		return 0, 0, err
	}
	var missing []string
	for _, r := range runs {
		have := byScale[r.ScaleID]
		delete(byScale, r.ScaleID)
		for no := range have {
			if no < r.First || no > r.Last {
				return 0, 0, fmt.Errorf("a ticket for %s lies outside the run given for %s (%d to %d)", cargoNo, r.ScaleID, r.First, r.Last)
			}
		}
		var s Scale
		if err := c.must(scaleKey(r.ScaleID), "open scale "+r.ScaleID, &s); err != nil {
			return 0, 0, err
		}
		from := r.First
		if r.First > s.FirstTicketNo {
			from--
		}
		for no := from; no <= r.Last; no++ {
			if have[no] {
				continue
			}
			b, err := c.stub.GetState(ticketKey(r.ScaleID, no, 1))
			if err != nil {
				return 0, 0, err
			}
			if b == nil {
				missing = append(missing, fmt.Sprintf("%s %d", r.ScaleID, no))
			} else if no == r.First || no == r.Last {
				return 0, 0, fmt.Errorf("ticket %d on %s is recorded for another cargo", no, r.ScaleID)
			}
		}
	}
	if len(byScale) > 0 {
		left := make([]string, 0, len(byScale))
		for id := range byScale {
			left = append(left, id)
		}
		sort.Strings(left)
		return 0, 0, fmt.Errorf("%s also has tickets on %s; give that run too", cargoNo, strings.Join(left, ", "))
	}
	if n := len(missing); n > 0 {
		shown := missing
		if n > 20 {
			shown = missing[:20]
		}
		return 0, 0, fmt.Errorf("%d ticket(s) not accounted for: %s; post them from the paper tape", n, strings.Join(shown, ", "))
	}
	return total, count, nil
}

func closeLoading(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleLoadmaster, k.Shipper); err != nil {
		return nil, err
	}
	if k.Status != statusLoading {
		return nil, fmt.Errorf("%s is %s", k.CargoNo, k.Status)
	}
	return c.recordClose(k, c.arg(1), "")
}

// correctLoadingClose counts again after a late or corrected ticket and adds a
// further close. It does not touch a bill already issued; correctBill does.
func correctLoadingClose(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleLoadmaster, k.Shipper); err != nil {
		return nil, err
	}
	if k.Status != statusClosed {
		return nil, fmt.Errorf("%s is %s", k.CargoNo, k.Status)
	}
	if err := need(c.arg(2), "a reason"); err != nil {
		return nil, err
	}
	return c.recordClose(k, c.arg(1), c.arg(2))
}

func (c *call) recordClose(k *Cargo, runsArg, reason string) ([]byte, error) {
	runs, err := parseRuns(runsArg)
	if err != nil {
		return nil, err
	}
	total, count, err := c.tally(k.CargoNo, runs)
	if err != nil {
		return nil, err
	}
	var n Nomination
	if err := c.must(nominationKey(k.CargoNo), "nomination", &n); err != nil {
		return nil, err
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	l := &LoadingClose{CargoNo: k.CargoNo, Version: k.CloseVersion + 1, Runs: runs, TicketCount: count, TotalLT: total,
		OverTolerance: total > n.MostLT || total*100 < n.NominatedLT*(100-tolerancePct),
		Replaces:      k.CloseVersion, Reason: reason, Closed: s}
	var before Tons
	if k.CloseVersion > 0 {
		var old LoadingClose
		if err := c.must(closeKey(k.CargoNo, k.CloseVersion), "earlier close", &old); err != nil {
			return nil, err
		}
		before = old.TotalLT
	}
	if err := c.writeOnce(closeKey(k.CargoNo, l.Version), l); err != nil {
		return nil, err
	}
	k.Status, k.CloseVersion = statusClosed, l.Version
	if err := c.writePointer(cargoKey(k.CargoNo), k); err != nil {
		return nil, err
	}
	var p Stockpile
	if err := c.must(pileKey(k.PileID), "stockpile "+k.PileID, &p); err != nil {
		return nil, err
	}
	p.BalanceLT -= total - before
	delete(p.Committed, k.CargoNo)
	if err := c.savePile(&p, fmt.Sprintf("%s closed, version %d", k.CargoNo, l.Version)); err != nil {
		return nil, err
	}
	return json.Marshal(l)
}
```

## oretitle/main.go

[Open the file](output/oretitle/main.go) · GO file, 4 KB

```
// Command oretitle is the LakeTitle 2026 chaincode for Hyperledger Fabric 2.5.
package main

import (
	"fmt"
	"os"
	"sort"
	"strings"

	"github.com/hyperledger/fabric-chaincode-go/shim"
	"github.com/hyperledger/fabric-protos-go/peer"
)

// OreTitle implements shim.Chaincode.
type OreTitle struct{}

type function struct {
	params string // names of the arguments, space separated
	run    func(*call) ([]byte, error)
}

var functions map[string]function

func init() {
	functions = map[string]function{
		// Stockpile and scales
		"openStockpile":  {"pileId balanceLT asOf basis", openStockpile},
		"openScale":      {"scaleId direction pileId firstTicketNo", openScale},
		"stateStockpile": {"pileId scaleId throughTicketNo", stateStockpile},
		// Nomination and loading
		"acceptNomination":    {"cargoNo pileId vessel consignee nominatedLT", acceptNomination},
		"withdrawNomination":  {"cargoNo reason", withdrawNomination},
		"openLoading":         {"cargoNo", openLoading},
		"closeLoading":        {"cargoNo runs", closeLoading},
		"correctLoadingClose": {"cargoNo runs reason", correctLoadingClose},
		// Tickets
		"postTicket":    {"scaleId ticketNo reference grossLT terminalTime", postTicket},
		"correctTicket": {"scaleId ticketNo reference grossLT orderedBy reason", correctTicket},
		// Bill of lading
		"issueBill":   {"cargoNo", issueBill},
		"correctBill": {"cargoNo reason", correctBill},
		// Release
		"giveRelease":     {"cargoNo mostLT lapse", giveRelease},
		"withdrawRelease": {"cargoNo reason", withdrawRelease},
		"recordLapse":     {"cargoNo", recordLapse},
		// Title
		"offerTitle":         {"cargoNo to", offerTitle},
		"withdrawTitleOffer": {"cargoNo offerNo", withdrawTitleOffer},
		"acceptTitle":        {"cargoNo offerNo", acceptTitle},
		// Assay
		"recordAssay":  {"cargoNo certificateNo moisturePct ironPct", recordAssay},
		"correctAssay": {"cargoNo certificateNo replaces moisturePct ironPct reason", correctAssay},
		// Commercial Terms, settlement, erasure. Figures go in the transient field.
		"proposeTerms":         {"cargoNo", proposeTerms},
		"agreeTerms":           {"cargoNo version", agreeTerms},
		"proposeSettlement":    {"cargoNo kind", proposeSettlement},
		"agreeSettlement":      {"cargoNo entryNo", agreeSettlement},
		"openDispute":          {"cargoNo noticeRef", openDispute},
		"closeDispute":         {"cargoNo closingRef", closeDispute},
		"eraseCommercialTerms": {"cargoNo", eraseCommercialTerms},
		// Reading. Evaluate these; do not submit them.
		"readCargo":            {"cargoNo", readCargo},
		"readStockpile":        {"pileId", readStockpile},
		"readTicket":           {"scaleId ticketNo", readTicket},
		"loadingProgress":      {"cargoNo", loadingProgress},
		"dischargeTotal":       {"cargoNo", dischargeTotal},
		"missingTickets":       {"scaleId fromTicketNo toTicketNo", missingTickets},
		"readSettlementStatus": {"cargoNo", readSettlementStatus},
		"erasureCalendar":      {"", erasureCalendar},
		"readCommercialTerms":  {"cargoNo", readCommercialTerms},
	}
}

// Init records nothing. The season starts with openStockpile and openScale.
func (OreTitle) Init(shim.ChaincodeStubInterface) peer.Response { return shim.Success(nil) }

// Invoke finds the function, checks the number of arguments and runs it.
func (OreTitle) Invoke(stub shim.ChaincodeStubInterface) peer.Response {
	name, args := stub.GetFunctionAndParameters()
	f, ok := functions[name]
	if !ok {
		names := make([]string, 0, len(functions))
		for n := range functions {
			names = append(names, n)
		}
		sort.Strings(names)
		return shim.Error(fmt.Sprintf("no function %q; there are: %s", name, strings.Join(names, ", ")))
	}
	if want := strings.Fields(f.params); len(args) != len(want) {
		return shim.Error(fmt.Sprintf("%s takes %d arguments (%s); got %d", name, len(want), f.params, len(args)))
	}
	who, err := identify(stub)
	if err != nil {
		return shim.Error(err.Error())
	}
	c := &call{stub: stub, who: who, args: args}
	if err := c.mustEnrol(); err != nil {
		return shim.Error(name + ": " + err.Error())
	}
	out, err := f.run(c)
	if err != nil {
		return shim.Error(name + ": " + err.Error())
	}
	return shim.Success(out)
}

func main() {
	if err := shim.Start(OreTitle{}); err != nil {
		fmt.Fprintf(os.Stderr, "oretitle did not start: %v\n", err)
		os.Exit(1)
	}
}
```

## oretitle/nomination.go

[Open the file](output/oretitle/nomination.go) · GO file, 10 KB

```
package main

import (
	"fmt"
	"time"
)

// Stockpile is the balance as of a stated point (2026 records sheet). It moves
// when a cargo closes and when rail tickets are brought into it, never with a
// single ticket. StatementNo counts the statements; each is also kept, once
// written, at PLS_<pile>_<no>.
type Stockpile struct {
	PileID      string           `json:"stockpileId"`
	Owner       string           `json:"owner"`
	FloorLT     *Tons            `json:"floorLT,omitempty"`
	BalanceLT   Tons             `json:"balanceLT"`
	AsOf        string           `json:"asOf"`
	RailThrough map[string]int64 `json:"railTicketsCountedThrough"`
	Committed   map[string]Tons  `json:"acceptedNotClosedAtMostLT"`
	StatementNo int              `json:"statementNo"`
	Entry       Stamp            `json:"entry"`
}

func pileKey(id string) string { return id }

func (c *call) savePile(p *Stockpile, asOf string) error {
	s, err := c.stamp()
	if err != nil {
		return err
	}
	p.StatementNo++
	p.AsOf, p.Entry = asOf, s
	if err := c.writeOnce(fmt.Sprintf("PLS_%s_%06d", p.PileID, p.StatementNo), p); err != nil {
		return err
	}
	return c.writePointer(pileKey(p.PileID), p)
}

func (p *Stockpile) committed() Tons {
	var sum Tons
	for _, t := range p.Committed {
		sum += t
	}
	return sum
}

// openStockpile records the opening balance once. The producer's loadmaster
// signs it; basis names the survey or the closing 2025 balance it rests on.
func openStockpile(c *call) ([]byte, error) {
	id, basis := c.arg(0), c.arg(3)
	if !pilePattern.MatchString(id) {
		return nil, fmt.Errorf("%q is not a stockpile ID", id)
	}
	if _, seller := collectionBySeller[c.who.MSP]; !seller {
		return nil, fmt.Errorf("%s is not a producer", c.who.MSP)
	}
	if err := c.mustBe(roleLoadmaster, c.who.MSP); err != nil {
		return nil, err
	}
	// Only the Credit Party may open the pledged stockpile.
	if _, pledged := pileFloors[id]; pledged && !creditParties[c.who.MSP] {
		return nil, fmt.Errorf("%s belongs to another producer", id)
	}
	bal, err := parseTons(c.arg(1))
	if err != nil {
		return nil, err
	}
	if _, err := time.Parse(time.RFC3339, c.arg(2)); err != nil {
		return nil, fmt.Errorf("asOf must be a time such as 2026-03-17T12:00:00-04:00")
	}
	if err := need(basis, "the basis of the balance"); err != nil {
		return nil, err
	}
	var old Stockpile
	if found, err := c.read(pileKey(id), &old); err != nil || found {
		return nil, orElse(err, "%s is already open", id)
	}
	p := &Stockpile{PileID: id, Owner: c.who.MSP, BalanceLT: bal,
		RailThrough: map[string]int64{}, Committed: map[string]Tons{}}
	if f, ok := pileFloors[id]; ok {
		p.FloorLT = &f
	}
	return nil, c.savePile(p, fmt.Sprintf("opening balance at %s; %s", c.arg(2), basis))
}

// stateStockpile brings rail tickets into the balance, in one unbroken run
// from the last one counted. It follows from the tickets, so any Member may
// ask for it.
func stateStockpile(c *call) ([]byte, error) {
	id, scaleID := c.arg(0), c.arg(1)
	through, err := parseTicketNo(c.arg(2))
	if err != nil {
		return nil, err
	}
	var p Stockpile
	if err := c.must(pileKey(id), "stockpile "+id, &p); err != nil {
		return nil, err
	}
	var s Scale
	if err := c.must(scaleKey(scaleID), "scale "+scaleID, &s); err != nil {
		return nil, err
	}
	if s.Direction != dirRail || s.PileID != id {
		return nil, fmt.Errorf("scale %s does not weigh rail cars onto %s", scaleID, id)
	}
	from := s.FirstTicketNo
	if done, ok := p.RailThrough[scaleID]; ok {
		from = done + 1
	}
	if through < from {
		return nil, fmt.Errorf("rail tickets on %s are already counted through %d", scaleID, from-1)
	}
	var sum Tons
	next := from
	err = c.scan(indexKey(id, scaleID, from), indexKey(id, scaleID, through+1), func(_ string, b []byte) error {
		var e indexEntry
		if err := unmarshal(b, &e); err != nil {
			return err
		}
		if e.TicketNo != next {
			return fmt.Errorf("ticket %d on %s is not recorded; post it from the paper tape first", next, scaleID)
		}
		next++
		sum += e.GrossLT
		return nil
	})
	if err != nil {
		return nil, err
	}
	if next != through+1 {
		return nil, fmt.Errorf("ticket %d on %s is not recorded; post it from the paper tape first", next, scaleID)
	}
	p.BalanceLT += sum
	p.RailThrough[scaleID] = through
	return nil, c.savePile(&p, fmt.Sprintf("rail tickets on %s through %d", scaleID, through))
}

// Nomination is written once, when the producer accepts it.
type Nomination struct {
	CargoNo      string     `json:"cargoNo"`
	PileID       string     `json:"stockpileId"`
	Vessel       string     `json:"vessel"`
	Shipper      string     `json:"shipper"`
	Consignee    string     `json:"consignee"`
	NominatedLT  Tons       `json:"nominatedLT"`
	TolerancePct int        `json:"tolerancePct"`
	MostLT       Tons       `json:"mostLT"`
	FloorTest    *FloorTest `json:"floorTest,omitempty"`
	Accepted     Stamp      `json:"accepted"`
}

// FloorTest shows the sum done under Article 8.1 when the cargo was accepted.
type FloorTest struct {
	BalanceLT     Tons   `json:"balanceLT"`
	BalanceAsOf   string `json:"balanceAsOf"`
	OtherCargoLT  Tons   `json:"otherCargoAtMostLT"`
	ThisCargoLT   Tons   `json:"thisCargoAtMostLT"`
	LeastLeftLT   Tons   `json:"leastLeftLT"`
	FloorLT       Tons   `json:"floorLT"`
	StatementUsed int    `json:"statementNo"`
}

// Cargo says where a cargo stands. Fields are added as it moves.
type Cargo struct {
	CargoNo      string `json:"cargoNo"`
	Status       string `json:"status"`
	Shipper      string `json:"shipper"`
	Consignee    string `json:"consignee"`
	PileID       string `json:"stockpileId"`
	CloseVersion int    `json:"closeVersion,omitempty"`
	LoadOpened   *Stamp `json:"loadingOpened,omitempty"`
	Withdrawn    *Stamp `json:"withdrawn,omitempty"`
	Reason       string `json:"withdrawnReason,omitempty"`
}

const (
	statusAccepted  = "ACCEPTED"
	statusLoading   = "LOADING"
	statusClosed    = "CLOSED"
	statusWithdrawn = "WITHDRAWN"
)

func nominationKey(cargoNo string) string { return "NOM_" + cargoNo }
func cargoKey(cargoNo string) string      { return "CGO_" + cargoNo }

func (c *call) cargo(cargoNo string) (*Cargo, error) {
	if !cargoPattern.MatchString(cargoNo) {
		return nil, fmt.Errorf("%q is not a %s cargo number", cargoNo, season)
	}
	var k Cargo
	return &k, c.must(cargoKey(cargoNo), "cargo "+cargoNo, &k)
}

// acceptNomination is the one place Article 8.1 is tested. It reads and
// writes the stockpile record, so when two nominations are accepted at once
// the second to be ordered fails and has to be tested again.
func acceptNomination(c *call) ([]byte, error) {
	cargoNo, pileID, vessel, consignee := c.arg(0), c.arg(1), c.arg(2), c.arg(3)
	if !cargoPattern.MatchString(cargoNo) {
		return nil, fmt.Errorf("%q is not a %s cargo number", cargoNo, season)
	}
	if err := need(vessel, "the vessel"); err != nil {
		return nil, err
	}
	nominated, err := parseTons(c.arg(4))
	if err != nil {
		return nil, err
	}
	var p Stockpile
	if err := c.must(pileKey(pileID), "stockpile "+pileID, &p); err != nil {
		return nil, err
	}
	if err := c.mustBe(roleLoadmaster, p.Owner); err != nil {
		return nil, err
	}
	if consignee != erieview {
		return nil, fmt.Errorf("there is no Commercial Terms collection for a sale by %s to %s; the buyer in Schedule A is %s", p.Owner, consignee, erieview)
	}
	most := (nominated*(100+tolerancePct) + 99) / 100 // to the tenth, upward
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	n := &Nomination{CargoNo: cargoNo, PileID: pileID, Vessel: vessel, Shipper: p.Owner, Consignee: consignee,
		NominatedLT: nominated, TolerancePct: tolerancePct, MostLT: most, Accepted: s}
	others := p.committed()
	left := p.BalanceLT - others - most
	if p.FloorLT != nil {
		if left < *p.FloorLT {
			return nil, fmt.Errorf("balance %s LT (%s) less %s LT for cargoes accepted and not closed less %s LT for this one leaves %s LT, below the floor of %s LT",
				p.BalanceLT, p.AsOf, others, most, left, *p.FloorLT)
		}

… (the rest is in the original file)
```

## oretitle/oretitle\_test.go

[Open the file](output/oretitle/oretitle_test.go) · GO file, 20 KB

```
package main

import (
	"encoding/json"
	"fmt"
	"strings"
	"testing"
	"time"
)

// All names, prices and tonnages below are invented for the tests.

func person(mspID, role string) Signer {
	return Signer{MSP: mspID, Name: role, Serial: "01", Role: role}
}

var (
	loadVTC    = person(vermilion, roleLoadmaster)
	loadNPP    = person(nipigon, roleLoadmaster)
	scaleVTC   = person(vermilion, roleScale)
	scaleNPP   = person(nipigon, roleScale)
	scaleORD   = person(oldRiver, roleScale)
	master     = person(huronLine, roleMaster)
	deskVTC    = person(vermilion, roleTitleDesk)
	deskESC    = person(erieview, roleTitleDesk)
	deskNPP    = person(nipigon, roleTitleDesk)
	officer    = person(lakesBank, roleCollateral)
	chemist    = person(superiorAssay, roleChemist)
	sellerVTC  = person(vermilion, roleCommercial)
	sellerNPP  = person(nipigon, roleCommercial)
	buyer      = person(erieview, roleCommercial)
	twoNodes   = []string{erieview, superiorAssay}
	bankNodes  = []string{superiorAssay, lakesBank}
	npCoNodes  = []string{erieview, nipigon}
	vtcCoNodes = []string{erieview, lakesBank}
)

const (
	lm1 = "LM-2026-0001"
	lm2 = "LM-2026-0002"
	np1 = "NP-2026-0001"
)

func et(l *ledger, d time.Duration) string { return l.clock.Add(d).Format(time.RFC3339) }

func season26(t *testing.T) *ledger {
	l := newLedger(t)
	l.ok(twoNodes, loadVTC, "openStockpile", "PILE_LMD-1", "440000", et(l, 0), "survey")
	l.ok(twoNodes, loadNPP, "openStockpile", "PILE_TBY-1", "200000", et(l, 0), "survey")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-S1", dirLoad, "", "1")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-RD", dirRail, "PILE_LMD-1", "1")
	l.ok(twoNodes, scaleNPP, "openScale", "TBY-S1", dirLoad, "", "1")
	l.ok(twoNodes, scaleORD, "openScale", "ORD-S1", dirDischarge, "", "1")
	return l
}

func (l *ledger) post(who Signer, scale string, no int, ref, lt string) string {
	return string(l.ok(twoNodes, who, "postTicket", scale, fmt.Sprint(no), ref, lt, et(l, 0)))
}

func run(scale string, first, last int) string {
	return fmt.Sprintf(`[{"scaleId":%q,"firstTicketNo":%d,"lastTicketNo":%d}]`, scale, first, last)
}

// bill takes a cargo as far as an issued bill of 100.4 LT in four tickets.
func (l *ledger) issued(cargoNo string) {
	load, scale, who, pile := loadVTC, "LMD-S1", scaleVTC, "PILE_LMD-1"
	if cargoNo == np1 {
		load, scale, who, pile = loadNPP, "TBY-S1", scaleNPP, "PILE_TBY-1"
	}
	l.ok(twoNodes, load, "acceptNomination", cargoNo, pile, "M/V Test", erieview, "100")
	l.ok(twoNodes, load, "openLoading", cargoNo)
	for i := 1; i <= 4; i++ {
		l.post(who, scale, i, cargoNo, "25.1")
	}
	l.ok(twoNodes, load, "closeLoading", cargoNo, run(scale, 1, 4))
	l.ok(twoNodes, master, "issueBill", cargoNo)
}

func (l *ledger) holder(cargoNo string) string {
	var b Bill
	l.load(billKey(cargoNo), &b)
	return b.Holder
}

// Case 1: tickets neither lost nor doubled.
func TestTickets(t *testing.T) {
	l := season26(t)
	l.ok(twoNodes, loadVTC, "acceptNomination", lm1, "PILE_LMD-1", "M/V Test", erieview, "100")
	l.ok(twoNodes, loadVTC, "openLoading", lm1)

	// Two belts' worth of tickets checked against the same state both commit.
	a := l.check(scaleVTC, "postTicket", "LMD-S1", "1", lm1, "25.0", et(l, 0))
	b := l.check(scaleVTC, "postTicket", "LMD-S1", "2", lm1, "25.2", et(l, 0))
	r := l.check(scaleVTC, "postTicket", "LMD-RD", "1", "RR-1", "85.0", et(l, 0))
	for _, e := range []*entry{a, b, r} {
		l.want(l.commit(e, twoNodes...), valid, "ticket")
	}
	// Sent again after silence: one copy in flight, then one after it landed.
	c1 := l.check(scaleVTC, "postTicket", "LMD-S1", "3", lm1, "25.1", et(l, 0))
	c2 := l.check(scaleVTC, "postTicket", "LMD-S1", "3", lm1, "25.1", et(l, 0))
	l.want(l.commit(c1, twoNodes...), valid, "first copy")
	l.want(l.commit(c2, twoNodes...), mvccConflict, "second copy")
	if got := l.post(scaleVTC, "LMD-S1", 3, lm1, "25.1"); !strings.Contains(got, "already recorded") {
		t.Fatal(got)
	}
	l.check(scaleVTC, "postTicket", "LMD-S1", "3", lm1, "26.1", et(l, 0)).refused("use correctTicket")

	// Ticket 4 is missing; loading cannot close, and 5 is not the end.
	l.post(scaleVTC, "LMD-S1", 5, lm1, "25.3")
	l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 5)).refused("1 ticket(s) not accounted for: LMD-S1 4")
	l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 3)).refused("outside the run")
	l.check(master, "issueBill", lm1).refused("loading must be closed first")
	if got := string(l.check(loadVTC, "missingTickets", "LMD-S1", "1", "6").out); got != "[4,6]" {
		t.Fatal(got)
	}
	l.post(scaleVTC, "LMD-S1", 4, lm1, "25.4")
	// A ticket arriving between check and commit voids the close.
	closing := l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 5))
	l.post(scaleVTC, "LMD-S1", 6, lm1, "25.0")
	l.want(l.commit(closing, twoNodes...), phantom, "close overtaken by a ticket")
	l.ok(twoNodes, loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 6))

	var lc LoadingClose
	l.load(closeKey(lm1, 1), &lc)
	l.want(lc.TotalLT.String(), "151.0", "total")
	var p Stockpile
	l.load("PILE_LMD-1", &p)
	l.want(p.BalanceLT.String(), "439849.0", "balance after close")
	l.ok(twoNodes, person(lakesBank, "any"), "stateStockpile", "PILE_LMD-1", "LMD-RD", "1")
	l.load("PILE_LMD-1", &p)
	l.want(p.BalanceLT.String(), "439934.0", "balance after rail")

	// A seventh ticket turns up late: no bill until the close is corrected.
	l.post(scaleVTC, "LMD-S1", 7, lm1, "24.0")
	l.check(master, "issueBill", lm1).refused("outside the run")
	l.ok(twoNodes, loadVTC, "correctLoadingClose", lm1, run("LMD-S1", 1, 7), "last ticket posted late")
	l.ok(twoNodes, scaleVTC, "correctTicket", "LMD-S1", "7", lm1, "23.0", "J. Tester", "test")
	l.check(master, "issueBill", lm1).refused("the tickets now come to 174.0 LT")
	l.ok(twoNodes, scaleVTC, "correctTicket", "LMD-S1", "7", lm1, "24.0", "J. Tester", "test")
	l.ok(twoNodes, master, "issueBill", lm1)
	var b1 Bill
	l.load(billKey(lm1), &b1)
	l.want(b1.WeightLT.String(), "175.0", "bill")

	// A ticket keyed wrongly: the first record stays, the bill goes to version 2.
	l.ok(twoNodes, scaleVTC, "correctTicket", "LMD-S1", "2", lm1, "25.0", "J. Tester", "keyed 25.2; tape says 25.0")
	l.ok(twoNodes, loadVTC, "correctLoadingClose", lm1, run("LMD-S1", 1, 7), "ticket 2 corrected")
	l.ok(bankNodes, master, "correctBill", lm1, "close corrected")
	var f CargoFile
	if err := json.Unmarshal(l.check(master, "readCargo", lm1).out, &f); err != nil {
		t.Fatal(err)
	}
	if len(f.BillVersions) != 2 || f.BillVersions[0].WeightLT != 1750 || f.Bill.WeightLT != 1748 || len(f.CorrectedTickets) != 5 || len(f.LoadingCloses) != 3 {
		t.Fatalf("history is incomplete: %+v", f)
	}
}

func TestTwoBoatsOnOneScale(t *testing.T) {
	l := season26(t)
	for _, c := range []string{lm1, lm2} {
		l.ok(twoNodes, loadVTC, "acceptNomination", c, "PILE_LMD-1", "M/V Test", erieview, "100")
		l.ok(twoNodes, loadVTC, "openLoading", c)
	}
	for i, c := range []string{lm1, lm2, lm1, lm2} {
		l.post(scaleVTC, "LMD-S1", i+1, c, "25.0")
	}
	l.ok(twoNodes, loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 3))
	l.check(loadVTC, "closeLoading", lm2, run("LMD-S1", 3, 4)).refused("outside the run")
	l.ok(twoNodes, loadVTC, "closeLoading", lm2, run("LMD-S1", 2, 4))
	// A loose end: 5 is never posted, and the next cargo begins at 6.
	l.ok(twoNodes, loadVTC, "acceptNomination", "LM-2026-0003", "PILE_LMD-1", "M/V Test", erieview, "100")
	l.ok(twoNodes, loadVTC, "openLoading", "LM-2026-0003")
	l.post(scaleVTC, "LMD-S1", 6, "LM-2026-0003", "25.0")
	l.check(loadVTC, "closeLoading", "LM-2026-0003", run("LMD-S1", 6, 6)).refused("LMD-S1 5")
}

func TestFloor(t *testing.T) {
	l := season26(t)
	accept := func(no, lt string) *entry {
		return l.check(loadVTC, "acceptNomination", no, "PILE_LMD-1", "M/V Test", erieview, lt)
	}
	// 440,000 less two at 60,900 leaves 318,200; checked together, one commits.
	l.want(l.commit(accept(lm1, "58000"), twoNodes...), valid, "first")
	a, b := accept(lm2, "58000"), accept("LM-2026-0003", "58000")

… (the rest is in the original file)
```

## oretitle/policies.go

[Open the file](output/oretitle/policies.go) · GO file, 4 KB

```
package main

// Endorsement policies. The text each rule prints is, character for character,
// the text in network/configtx.yaml and network/collections_config.json;
// policies_test.go compares them.
//
//	P1  Two Members           channel default for this chaincode
//	P2  Lakes Bank + another  key-level, on an Encumbered bill and its Release
//	P3  Vermilion terms       collection collTermsVermilionErieview
//	P4  Nipigon terms         collection collTermsNipigonErieview
//
// P5 (three of four Members, for any change of the Rules) is enforced by the
// channel, not by chaincode, and appears only in configtx.yaml.

import (
	"fmt"
	"strings"

	"github.com/golang/protobuf/proto"
	"github.com/hyperledger/fabric-protos-go/common"
	"github.com/hyperledger/fabric-protos-go/msp"
)

// rule is either one Member's peer (mspID set) or n of a list of rules.
type rule struct {
	mspID string
	n     int
	of    []rule
}

func peerOf(mspID string) rule { return rule{mspID: mspID} }

func peersOf(mspIDs ...string) []rule {
	out := make([]rule, 0, len(mspIDs))
	for _, id := range mspIDs {
		out = append(out, peerOf(id))
	}
	return out
}

func outOf(n int, of ...rule) rule { return rule{n: n, of: of} }
func anyOf(of ...rule) rule        { return outOf(1, of...) }
func allOf(of ...rule) rule        { return outOf(len(of), of...) }

var (
	policyTwoMembers = outOf(2,
		anyOf(peersOf(erieviewGroup...)...),
		peerOf(superiorAssay), peerOf(lakesBank), peerOf(nipigon))

	policyBankAndOther = allOf(
		peerOf(lakesBank),
		anyOf(peersOf(erieview, vermilion, oldRiver, huronLine, superiorAssay, nipigon)...))

	policyVermilionTerms = allOf(peerOf(lakesBank), anyOf(peersOf(erieview, vermilion)...))

	policyNipigonTerms = allOf(peerOf(erieview), peerOf(nipigon))
)

// String writes the rule in Fabric's policy language.
func (r rule) String() string {
	if r.mspID != "" {
		return "'" + r.mspID + ".peer'"
	}
	parts := make([]string, 0, len(r.of))
	for _, sub := range r.of {
		parts = append(parts, sub.String())
	}
	list := strings.Join(parts, ", ")
	switch r.n {
	case 1:
		return "OR(" + list + ")"
	case len(r.of):
		return "AND(" + list + ")"
	}
	return fmt.Sprintf("OutOf(%d, %s)", r.n, list)
}

// envelope builds the marshalled SignaturePolicyEnvelope that
// SetStateValidationParameter takes. The statebased helper in the shim can
// only express "all of these organizations", which cannot say P1 or P2.
func (r rule) envelope() ([]byte, error) {
	env := &common.SignaturePolicyEnvelope{Version: 0}
	index := map[string]int32{}
	var build func(rule) (*common.SignaturePolicy, error)
	build = func(x rule) (*common.SignaturePolicy, error) {
		if x.mspID != "" {
			i, seen := index[x.mspID]
			if !seen {
				role, err := proto.Marshal(&msp.MSPRole{MspIdentifier: x.mspID, Role: msp.MSPRole_PEER})
				if err != nil {
					return nil, err
				}
				i = int32(len(env.Identities))
				index[x.mspID] = i
				env.Identities = append(env.Identities, &msp.MSPPrincipal{
					PrincipalClassification: msp.MSPPrincipal_ROLE,
					Principal:               role,
				})
			}
			return &common.SignaturePolicy{Type: &common.SignaturePolicy_SignedBy{SignedBy: i}}, nil
		}
		subs := make([]*common.SignaturePolicy, 0, len(x.of))
		for _, s := range x.of {
			b, err := build(s)
			if err != nil {
				return nil, err
			}
			subs = append(subs, b)
		}
		return &common.SignaturePolicy{Type: &common.SignaturePolicy_NOutOf_{
			NOutOf: &common.SignaturePolicy_NOutOf{N: int32(x.n), Rules: subs}}}, nil
	}
	top, err := build(r)
	if err != nil {
		return nil, fmt.Errorf("cannot build endorsement policy: %w", err)
	}
	env.Rule = top
	return proto.Marshal(env)
}
```

## oretitle/policies\_test.go

[Open the file](output/oretitle/policies_test.go) · GO file, 3 KB

```
package main

import (
	"os"
	"strings"
	"testing"
)

// memberOf counts a Member and its Affiliates as one (Article 2.3).
func memberOf(mspID string) string {
	for _, id := range erieviewGroup {
		if id == mspID {
			return "Erieview group"
		}
	}
	return mspID
}

var allMSPs = []string{erieview, vermilion, oldRiver, huronLine, superiorAssay, lakesBank, nipigon}

// Every combination of the seven organizations is tried against every policy.
func TestPoliciesCountMembersNotOrganizations(t *testing.T) {
	l := newLedger(t)
	for mask := 0; mask < 1<<len(allMSPs); mask++ {
		var nodes []string
		has, group := map[string]bool{}, map[string]bool{}
		for i, id := range allMSPs {
			if mask&(1<<i) != 0 {
				nodes = append(nodes, id)
				has[id] = true
				group[memberOf(id)] = true
			}
		}
		for _, x := range []struct {
			name string
			r    rule
			want bool
		}{
			{"P1", policyTwoMembers, len(group) >= 2},
			{"P2", policyBankAndOther, has[lakesBank] && len(group) >= 2},
			{"P3", policyVermilionTerms, has[lakesBank] && (has[erieview] || has[vermilion])},
			{"P4", policyNipigonTerms, has[erieview] && has[nipigon]},
		} {
			if got := l.meetsRule(x.r, nodes); got != x.want {
				t.Errorf("%s with %v: got %v, want %v", x.name, nodes, got, x.want)
			}
		}
	}
}

// Articles 4.2 and 4.4: with any one Member gone, P1 can still be met, and
// P2 can be met unless the one gone is Lakes Bank.
func TestOneMemberOut(t *testing.T) {
	l := newLedger(t)
	for _, out := range []string{"Erieview group", superiorAssay, lakesBank, nipigon} {
		var left []string
		for _, id := range allMSPs {
			if memberOf(id) != out {
				left = append(left, id)
			}
		}
		if !l.meetsRule(policyTwoMembers, left) {
			t.Errorf("P1 cannot be met without %s", out)
		}
		if got := l.meetsRule(policyBankAndOther, left); got != (out != lakesBank) {
			t.Errorf("P2 without %s: got %v", out, got)
		}
	}
}

func TestPolicyTextMatchesConfiguration(t *testing.T) {
	configtx, err := os.ReadFile("../network/configtx.yaml")
	if err != nil {
		t.Skip("../network is not beside this folder")
	}
	collections, err := os.ReadFile("../network/collections_config.json")
	if err != nil {
		t.Fatal(err)
	}
	if n := strings.Count(string(configtx), `Rule: "`+policyTwoMembers.String()+`"`); n != 1 {
		t.Errorf("P1 appears %d times in configtx.yaml, want once:\n%s", n, policyTwoMembers)
	}
	for name, r := range map[string]rule{"P3": policyVermilionTerms, "P4": policyNipigonTerms} {
		if n := strings.Count(string(collections), `"signaturePolicy": "`+r.String()+`"`); n != 1 {
			t.Errorf("%s appears %d times in collections_config.json, want once:\n%s", name, n, r)
		}
	}
	t.Logf("P2 (key-level, chaincode only):\n%s", policyBankAndOther)
}
```

## oretitle/queries.go

[Open the file](output/oretitle/queries.go) · GO file, 11 KB

```
package main

// Reading functions. Evaluate them on one Node; do not submit them. Above all
// do not submit readCommercialTerms: the response of a submitted transaction
// is written to the ledger for every Member to read.

import (
	"encoding/json"
	"fmt"
	"sort"
	"time"
)

// CargoFile is everything open to all Members about a cargo: the first record,
// each correction, and the one in effect (Article 3.2).
type CargoFile struct {
	Cargo             Cargo             `json:"cargo"`
	Nomination        Nomination        `json:"nomination"`
	LoadingCloses     []LoadingClose    `json:"loadingCloses"`
	CorrectedTickets  []Ticket          `json:"correctedTickets"`
	Bill              *Bill             `json:"billInEffect,omitempty"`
	BillVersions      []Bill            `json:"billVersions"`
	Release           *Release          `json:"releaseInEffect,omitempty"`
	ReleasesGiven     []Release         `json:"releasesGiven"`
	ReleasesEnded     []Release         `json:"releasesEnded"`
	TitleOffer        *TitleOffer       `json:"latestTitleOffer,omitempty"`
	Transfers         []TitleTransfer   `json:"transfers"`
	AssayInEffect     string            `json:"assayInEffect,omitempty"`
	Assays            []Assay           `json:"assays"`
	SettlementSummary *SettlementStatus `json:"settlementStatus,omitempty"`
}

func readCargo(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	no := k.CargoNo
	f := &CargoFile{Cargo: *k, LoadingCloses: []LoadingClose{}, CorrectedTickets: []Ticket{}, BillVersions: []Bill{},
		ReleasesGiven: []Release{}, ReleasesEnded: []Release{}, Transfers: []TitleTransfer{}, Assays: []Assay{}}
	if err := c.must(nominationKey(no), "nomination", &f.Nomination); err != nil {
		return nil, err
	}
	steps := []func() error{
		func() error {
			return c.scanPrefix("LCL_"+no+"_", func(_ string, b []byte) error {
				var v LoadingClose
				err := unmarshal(b, &v)
				f.LoadingCloses = append(f.LoadingCloses, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("ITK_"+no+"_", func(_ string, b []byte) error {
				var e indexEntry
				if err := unmarshal(b, &e); err != nil || e.Version == 1 {
					return err
				}
				for v := 1; v <= e.Version; v++ {
					var t Ticket
					if err := c.must(ticketKey(e.ScaleID, e.TicketNo, v), "ticket", &t); err != nil {
						return err
					}
					f.CorrectedTickets = append(f.CorrectedTickets, t)
				}
				return nil
			})
		},
		func() error {
			return c.scanPrefix("BLV_"+no+"_", func(_ string, b []byte) error {
				var v Bill
				err := unmarshal(b, &v)
				f.BillVersions = append(f.BillVersions, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("RLV_"+no+"_", func(_ string, b []byte) error {
				var v Release
				err := unmarshal(b, &v)
				f.ReleasesGiven = append(f.ReleasesGiven, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("RLE_"+no+"_", func(_ string, b []byte) error {
				var v Release
				err := unmarshal(b, &v)
				f.ReleasesEnded = append(f.ReleasesEnded, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("TRF_"+no+"_", func(_ string, b []byte) error {
				var v TitleTransfer
				err := unmarshal(b, &v)
				f.Transfers = append(f.Transfers, v)
				return err
			})
		},
		func() error {
			var b Bill
			found, err := c.read(billKey(no), &b)
			if found {
				f.Bill = &b
			}
			return err
		},
		func() error {
			var r Release
			found, err := c.read(releaseKey(no), &r)
			if found {
				f.Release = &r
			}
			return err
		},
		func() error {
			var o TitleOffer
			found, err := c.read(offerPointerKey(no), &o)
			if found {
				f.TitleOffer = &o
			}
			return err
		},
		func() error {
			var p assayPointer
			if _, err := c.read(assayPointerKey(no), &p); err != nil {
				return err
			}
			f.AssayInEffect = p.CertificateNo
			for _, cert := range p.All {
				var a Assay
				if err := c.must(assayKey(cert), "certificate "+cert, &a); err != nil {
					return err
				}
				f.Assays = append(f.Assays, a)
			}
			return nil
		},
		func() error {
			var st SettlementStatus
			found, err := c.read(statusKey(no), &st)
			if found {
				f.SettlementSummary = &st
			}
			return err
		},
	}
	for _, step := range steps {
		if err := step(); err != nil {
			return nil, err
		}
	}
	return json.Marshal(f)
}

// readStockpile gives the last statement and, worked out now, the rail tickets
// and load tickets that have come since. Only the statement is a record.
func readStockpile(c *call) ([]byte, error) {
	var p Stockpile
	if err := c.must(pileKey(c.arg(0)), "stockpile "+c.arg(0), &p); err != nil {
		return nil, err
	}
	var rail, loading Tons
	err := c.scanPrefix("ITK_"+p.PileID+"_", func(_ string, b []byte) error {
		var e indexEntry
		err := unmarshal(b, &e)
		if e.Counts && e.TicketNo > p.RailThrough[e.ScaleID] {
			rail += e.GrossLT
		}
		return err
	})
	if err != nil {
		return nil, err
	}
	for cargoNo := range p.Committed {
		t, _, err := c.sum(cargoNo)
		if err != nil {
			return nil, err
		}
		loading += t
	}
	return json.Marshal(map[string]interface{}{
		"statement":                  p,
		"railSinceStatementLT":       rail,
		"loadedOnOpenCargoesLT":      loading,
		"estimateNowLT":              p.BalanceLT + rail - loading,
		"leastAfterAcceptedCargoLT":  p.BalanceLT - p.committed(),
		"estimateIsNotARecordedFact": true,
	})
}

// readTicket gives every version of a ticket, first to latest.
func readTicket(c *call) ([]byte, error) {
	no, err := parseTicketNo(c.arg(1))
	if err != nil {
		return nil, err
	}
	var all []Ticket
	for v := 1; ; v++ {
		var t Ticket
		found, err := c.read(ticketKey(c.arg(0), no, v), &t)
		if err != nil {
			return nil, err
		}
		if !found {
			break
		}
		all = append(all, t)
	}
	if len(all) == 0 {
		return nil, fmt.Errorf("there is no ticket %d on %s", no, c.arg(0))
	}
	return json.Marshal(all)
}

func (c *call) sum(account string) (total Tons, count int, err error) {
	err = c.scanPrefix("ITK_"+account+"_", func(_ string, b []byte) error {
		var e indexEntry
		err := unmarshal(b, &e)
		if e.Counts {
			total += e.GrossLT
			count++
		}
		return err
	})
	return
}

// loadingProgress is the running total the loadmaster watches. It is summed
// when asked for and is exact for the tickets recorded so far.
func loadingProgress(c *call) ([]byte, error) { return c.total(c.arg(0), c.arg(0)) }

func dischargeTotal(c *call) ([]byte, error) {
	return c.total(c.arg(0), dischargeAccount(c.arg(0)))
}

func (c *call) total(cargoNo, account string) ([]byte, error) {
	if _, err := c.cargo(cargoNo); err != nil {
		return nil, err
	}
	t, n, err := c.sum(account)
	if err != nil {
		return nil, err
	}
	return json.Marshal(map[string]interface{}{"cargoNo": cargoNo, "ticketsRecorded": n, "totalLT": t})
}

// missingTickets lists the gaps in a scale's run, for posting from the tape.
func missingTickets(c *call) ([]byte, error) {
	from, err := parseTicketNo(c.arg(1))
	if err != nil {
		return nil, err
	}
	to, err := parseTicketNo(c.arg(2))
	if err != nil || to < from || to-from > 20000 {
		return nil, orElse(err, "give a range of at most 20,000 tickets")
	}
	gaps, next := []int64{}, from
	err = c.scan(ticketKey(c.arg(0), from, 1), ticketKey(c.arg(0), to+1, 1), func(_ string, b []byte) error {
		var t Ticket
		if err := unmarshal(b, &t); err != nil {
			return err
		}
		for ; next < t.TicketNo; next++ {
			gaps = append(gaps, next)
		}
		next = t.TicketNo + 1
		return nil
	})
	if err != nil {
		return nil, err
	}
	for ; next <= to; next++ {
		gaps = append(gaps, next)
	}
	return json.Marshal(gaps)
}

func readSettlementStatus(c *call) ([]byte, error) {
	if _, err := c.cargo(c.arg(0)); err != nil {
		return nil, err
	}
	st := &SettlementStatus{CargoNo: c.arg(0), Recorded: []RecordedEntry{}}
	if _, err := c.read(statusKey(c.arg(0)), st); err != nil {
		return nil, err
	}
	return json.Marshal(st)
}

// erasureCalendar lists cargoes finally settled and not yet erased, with the

… (the rest is in the original file)
```

## oretitle/README.md

[Open the file](output/oretitle/README.md) · text, 3 KB

# oretitle, LakeTitle 2026

Chaincode for channel `orecustody26`, Hyperledger Fabric 2.5. The reasons are in
`LakeTitle_2026_design.docx`.

## What has been run

Compiled, vetted and tested with Go 1.24 against stand-ins for the three Fabric
modules, typed from memory of their published interfaces. **Not compiled against
the real modules, and not run on a peer.** The tests use a small ledger in
`ledger_test.go` that imitates Fabric's commit checks; it is not Fabric. Reading
the caller's certificate (`identify` in `call.go`) has not been run at all.

First: `go mod tidy && go mod vendor && go vet ./... && go test ./...`. The
versions in `go.mod` are from memory too. Commit `go.sum` and `vendor/`.

To repeat the August 14 replay:
`LAKETITLE_EXTRACT=<path to ticket_tx_extract_20250814.csv> go test -run Replay -v`

## Which nodes to send each function to

| Policy | Functions | Send to |
|---|---|---|
| P1 | all not listed below | any two Members (Article 2.3: Erieview, Vermilion, Old River and Huron Line are one) |
| P2 | `giveRelease`, `withdrawRelease`, `recordLapse`; `acceptTitle` and `correctBill` while the bill is encumbered | Lakes Bank and one other |
| P3 | `proposeTerms`, `agreeTerms`, `proposeSettlement`, `agreeSettlement`, `eraseCommercialTerms`, seller Vermilion | Lakes Bank and Erieview (or Vermilion) |
| P4 | the same, seller Nipigon | Erieview and Nipigon |

For P3 and P4 name the endorsing organizations in the client. Never send a
transient field to any other organization.

## Figures that must not be seen

Prices and amounts go in the transient field:

    terms       {"priceUSDPerDryLTUnit":"0.0000","salt":"<64 hex digits>"}
    settlement  {"amountUSD":"0.00","salt":"<64 hex digits>"}

The salt is 32 random bytes, new each time. `readCommercialTerms` must be
**evaluated, never submitted**: a submitted transaction's response is written to
the ledger for every Member.

## Records

A record is written once. A correction is a further record. A pointer names the
one in effect.

| Record (2026 sheet) | Written once | In effect |
|---|---|---|
| Nomination | `NOM_<cargo>` | `CGO_<cargo>` |
| Stockpile | `PLS_<pile>_<n>` | `PILE_<id>` |
| Ticket | `TKT_<scale>_<no>`; correction `TKC_<scale>_<no>_<v>` | `ITK_<cargo or pile>_<scale>_<no>` |
| Loading close | `LCL_<cargo>_<v>` | version in `CGO_` |
| Bill of lading | `BLV_<cargo>_<v>` | `BL_<cargo>` |
| Release | given `RLV_<cargo>_<n>`; ended `RLE_<cargo>_<n>` | `REL_<cargo>` |
| Title transfer | `TRF_<cargo>_<n>`; offers `OFF_<cargo>_<n>_<state>` | Holder in `BL_`; `OFP_<cargo>` |
| Assay | `ASY_<certificate>` | `ASP_<cargo>` |
| Commercial Terms (private) | proposed `TRP_`, agreed `TRM_` | version in `STL_` |
| Settlement and adjustment | private: proposed `SEP_`, agreed `SET_` | `STL_<cargo>`, no amounts |

`SCL_<scale>` is an added record: each scale's owner, direction and first ticket.

## oretitle/release.go

[Open the file](output/oretitle/release.go) · GO file, 6 KB

```
package main

import (
	"fmt"
	"time"
)

// Release is the Bank's consent for one cargo. REL_<cargo> is the one in
// effect; each is kept as given at RLV_<cargo>_<no>, and the entry that ended
// it at RLE_<cargo>_<no>.
type Release struct {
	CargoNo   string `json:"cargoNo"`
	ReleaseNo int    `json:"releaseNo"`
	MostLT    Tons   `json:"mostLT"`
	Lapse     string `json:"lapse"`
	State     string `json:"state"`
	Given     *Stamp `json:"given,omitempty"`
	Ended     *Stamp `json:"ended,omitempty"`
	Reason    string `json:"endedReason,omitempty"`
}

const (
	releaseNone      = "NONE"
	releaseInForce   = "IN FORCE"
	releaseWithdrawn = "WITHDRAWN"
	releaseLapsed    = "LAPSED"
	releaseUsed      = "USED"
)

func releaseKey(cargoNo string) string { return "REL_" + cargoNo }

func (c *call) release(cargoNo string) (*Release, time.Time, error) {
	if !cargoPattern.MatchString(cargoNo) {
		return nil, time.Time{}, fmt.Errorf("%q is not a %s cargo number", cargoNo, season)
	}
	var r Release
	if err := c.must(releaseKey(cargoNo), "Release record for "+cargoNo+"; it is not for the account of a Credit Party", &r); err != nil {
		return nil, time.Time{}, err
	}
	if r.Lapse == "" {
		return &r, time.Time{}, nil
	}
	lapse, err := time.Parse(time.RFC3339, r.Lapse)
	return &r, lapse, err
}

// end closes the Release in effect and keeps the fact as a further record.
func (c *call) end(r *Release, state, reason string, s Stamp) error {
	r.State, r.Ended, r.Reason = state, &s, reason
	if err := c.writeOnce(fmt.Sprintf("RLE_%s_%03d", r.CargoNo, r.ReleaseNo), r); err != nil {
		return err
	}
	return c.writePointer(releaseKey(r.CargoNo), r)
}

// giveRelease may be used from the moment the cargo has a number. The weight
// on the bill is tested when title moves, not here.
func giveRelease(c *call) ([]byte, error) {
	if err := c.mustBe(roleCollateral, lakesBank); err != nil {
		return nil, err
	}
	most, err := parseTons(c.arg(1))
	if err != nil {
		return nil, err
	}
	lapse, err := time.Parse(time.RFC3339, c.arg(2))
	if err != nil {
		return nil, fmt.Errorf("lapse must be a time with its offset, such as 2026-04-06T23:59:00-04:00")
	}
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	if k.Status == statusWithdrawn {
		return nil, fmt.Errorf("%s is withdrawn", k.CargoNo)
	}
	r, oldLapse, err := c.release(k.CargoNo)
	if err != nil {
		return nil, err
	}
	stated, node, err := c.checkedTime()
	if err != nil {
		return nil, err
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	if !lapse.After(later(stated, node).Add(closingBand)) {
		return nil, fmt.Errorf("the lapse must be more than %s ahead", closingBand)
	}
	switch r.State {
	case releaseUsed:
		return nil, fmt.Errorf("Release %d for %s has been used; a Release is used once", r.ReleaseNo, k.CargoNo)
	case releaseInForce:
		if !atOrAfter(stated, node, oldLapse) {
			return nil, fmt.Errorf("Release %d for %s is in force; withdraw it before giving another", r.ReleaseNo, k.CargoNo)
		}
		was := *r
		if err := c.end(&was, releaseLapsed, "lapsed at its stated time", s); err != nil {
			return nil, err
		}
	}
	next := &Release{CargoNo: k.CargoNo, ReleaseNo: r.ReleaseNo + 1, MostLT: most, Lapse: lapse.Format(time.RFC3339), State: releaseInForce, Given: &s}
	if err := c.writeOnce(fmt.Sprintf("RLV_%s_%03d", k.CargoNo, next.ReleaseNo), next); err != nil {
		return nil, err
	}
	return nil, c.writePointer(releaseKey(k.CargoNo), next)
}

// withdrawRelease changes the record every transfer has to read. A transfer
// already checked against the earlier version cannot then be committed.
func withdrawRelease(c *call) ([]byte, error) {
	if err := c.mustBe(roleCollateral, lakesBank); err != nil {
		return nil, err
	}
	if err := need(c.arg(1), "a reason"); err != nil {
		return nil, err
	}
	r, _, err := c.release(c.arg(0))
	if err != nil {
		return nil, err
	}
	if r.State != releaseInForce {
		return nil, fmt.Errorf("the Release for %s is %s", r.CargoNo, r.State)
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	return nil, c.end(r, releaseWithdrawn, c.arg(1), s)
}

// recordLapse writes down that a Release's stated time has come. It gives and
// takes away no authority, so any Member may submit it and a timer should. It
// is open from the start of the closing band, when transfers have stopped.
func recordLapse(c *call) ([]byte, error) {
	r, lapse, err := c.release(c.arg(0))
	if err != nil {
		return nil, err
	}
	if r.State != releaseInForce {
		return nil, fmt.Errorf("the Release for %s is %s", r.CargoNo, r.State)
	}
	stated, node, err := c.checkedTime()
	if err != nil {
		return nil, err
	}
	if !atOrAfter(stated, node, lapse.Add(-closingBand)) {
		return nil, fmt.Errorf("the Release for %s runs until %s", r.CargoNo, r.Lapse)
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	return nil, c.end(r, releaseLapsed, "closed at, or within 15 minutes before, its stated lapse", s)
}

func later(a, b time.Time) time.Time {
	if a.After(b) {
		return a
	}
	return b
}

// atOrAfter is true only if both clocks have reached t.
func atOrAfter(stated, node, t time.Time) bool { return !stated.Before(t) && !node.Before(t) }

// covers is Article 4.3 (a) and (b) in one place.
func (r *Release) covers(b *Bill, lapse, stated, node time.Time) error {
	if r.State != releaseInForce {
		return fmt.Errorf("%s is encumbered to %s and its Release is %s", b.CargoNo, lakesBank, r.State)
	}
	if !later(stated, node).Before(lapse.Add(-closingBand)) {
		return fmt.Errorf("Release %d for %s lapses at %s; title does not pass after %s", r.ReleaseNo, b.CargoNo, r.Lapse, lapse.Add(-closingBand).Format(time.RFC3339))
	}
	if b.WeightLT > r.MostLT {
		return fmt.Errorf("the bill is for %s LT; Release %d covers at most %s LT", b.WeightLT, r.ReleaseNo, r.MostLT)
	}
	return nil
}
```

## oretitle/replay\_test.go

[Open the file](output/oretitle/replay_test.go) · GO file, 4 KB

```
package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"sort"
	"strconv"
	"strings"
	"testing"
	"time"
)

// TestReplayAugust14 sends every ticket transaction of August 14, 2025 through
// the 2026 postTicket, checked at its client time and committed in its block
// order. Run it with the path of the extract:
//
//	LAKETITLE_EXTRACT=/path/ticket_tx_extract_20250814.csv go test -run Replay -v
func TestReplayAugust14(t *testing.T) {
	path := os.Getenv("LAKETITLE_EXTRACT")
	if path == "" {
		t.Skip("LAKETITLE_EXTRACT is not set")
	}
	f, err := os.Open(path)
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	rows = rows[1:]

	l := newLedger(t)
	l.ok(twoNodes, loadVTC, "openStockpile", "PILE_LMD-1", "600000", et(l, 0), "test")
	l.ok(twoNodes, loadNPP, "openStockpile", "PILE_TBY-1", "200000", et(l, 0), "test")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-S1", dirLoad, "", "48211")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-S2", dirLoad, "", "51907")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-RD", dirRail, "PILE_LMD-1", "20418")
	l.ok(twoNodes, scaleNPP, "openScale", "TBY-S1", dirLoad, "", "1")
	l.ok(twoNodes, scaleORD, "openScale", "ORD-S1", dirDischarge, "", "33090")
	cargo := map[string]string{"LM-2025-0147": lm1, "LM-2025-0148": lm2, "NP-2025-0052": np1, "": "rail"}
	for _, c := range []string{lm1, lm2} {
		l.ok(twoNodes, loadVTC, "acceptNomination", c, "PILE_LMD-1", "M/V Test", erieview, "58000")
		l.ok(twoNodes, loadVTC, "openLoading", c)
	}
	l.ok(twoNodes, loadNPP, "acceptNomination", np1, "PILE_TBY-1", "M/V Test", erieview, "100")
	l.ok(twoNodes, loadNPP, "openLoading", np1)
	l.post(scaleNPP, "TBY-S1", 1, np1, "100")
	l.ok(twoNodes, loadNPP, "closeLoading", np1, run("TBY-S1", 1, 1))

	type step struct {
		at     time.Time
		commit bool
		row    int
	}
	var steps []step
	for i, r := range rows {
		client, err1 := time.Parse(time.RFC3339, r[3])
		block, err2 := time.Parse(time.RFC3339, r[4])
		if err1 != nil || err2 != nil {
			t.Fatal(err1, err2)
		}
		steps = append(steps, step{client, false, i}, step{block, true, i})
	}
	sort.SliceStable(steps, func(i, j int) bool {
		if steps[i].at.Equal(steps[j].at) && steps[i].commit && steps[j].commit {
			return steps[i].row < steps[j].row
		}
		return steps[i].at.Before(steps[j].at)
	})
	pending, codes, sent := map[int]*entry{}, map[string]int{}, map[string]bool{}
	for _, s := range steps {
		r := rows[s.row]
		if !s.commit {
			who := scaleVTC
			if r[10] == oldRiver {
				who = scaleORD
			}
			pending[s.row] = l.checkWith(who, nil, s.at, "postTicket", r[7], r[8], cargo[r[6]], r[9], s.at.Format(time.RFC3339))
			sent[r[7]+" "+r[8]] = true
			continue
		}
		e := pending[s.row]
		code := l.commit(e, twoNodes...)
		codes[code]++
		// A conflict can only be a second copy of a ticket already recorded.
		if no, _ := strconv.ParseInt(r[8], 10, 64); l.state[ticketKey(r[7], no, 1)].value == nil {
			t.Fatalf("ticket %s on %s was sent and is not recorded", r[8], r[7])
		}
	}
	t.Logf("%d transactions, %d different tickets: %v", len(rows), len(sent), codes)
	for _, c := range [][2]string{{lm1, "loadingProgress"}, {lm2, "loadingProgress"}, {np1, "dischargeTotal"}} {
		t.Logf("%s %s: %s", c[0], c[1], l.check(master, c[1], c[0]).out)
	}

	refusal := l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 48211, 50541))
	refusal.refused("2 ticket(s) not accounted for: LMD-S1 48823, LMD-S1 49955")
	t.Log(refusal.err)
	// The two that never reached the ledger come to 50.2 LT on the tape. The
	// split between them here is invented; their sum is not.
	l.post(scaleVTC, "LMD-S1", 48823, lm1, "25.1")
	l.post(scaleVTC, "LMD-S1", 49955, lm1, "25.1")
	out := string(l.ok(twoNodes, loadVTC, "closeLoading", lm1, run("LMD-S1", 48211, 50541)))
	t.Log(out)
	if !strings.Contains(out, `"ticketCount":2331,"totalLT":"58274.8"`) {
		t.Fatal("the close does not agree with the paper tape")
	}
	l.ok(twoNodes, loadVTC, "acceptNomination", "LM-2026-0003", "PILE_LMD-1", "M/V Test", erieview, "100")
	fmt.Fprintln(os.Stderr, string(l.state["PILE_LMD-1"].value))
}
```

## oretitle/season.go

[Open the file](output/oretitle/season.go) · GO file, 3 KB

```
package main

// Season constants. Everything in this file is one of the "Rules" of
// Article 1.9: it is compiled into the package each Member approves, and it
// changes only by a new chaincode definition (Article 5.1).

import (
	"regexp"
	"time"
)

const season = "2026"

const (
	erieview      = "ErieviewMSP"
	vermilion     = "VermilionMSP"
	oldRiver      = "OldRiverMSP"
	huronLine     = "HuronLineMSP"
	superiorAssay = "SuperiorAssayMSP"
	lakesBank     = "LakesBankMSP"
	nipigon       = "NipigonMSP"
)

// erieviewGroup is one Member under Article 2.3: Erieview controls the other
// three. A change of control (Article 2.2) means a change here, in
// configtx.yaml and in collections_config.json, approved under Article 5.1.
var erieviewGroup = []string{erieview, vermilion, oldRiver, huronLine}

// Schedule A.
var members = map[string]bool{
	erieview: true, vermilion: true, oldRiver: true, huronLine: true,
	superiorAssay: true, lakesBank: true, nipigon: true,
}

// creditParties are the shippers whose cargoes are Encumbered (Article 1.6).
var creditParties = map[string]bool{vermilion: true}

// Schedule B, certificate attribute lt.role.
const (
	roleAttribute  = "lt.role"
	roleLoadmaster = "loadmaster"
	roleMaster     = "master"
	roleTitleDesk  = "titledesk"
	roleCollateral = "collateral"
	roleChemist    = "chemist"
	roleCommercial = "commercial"
	roleScale      = "scale"
)

// Collections, by seller. The buyer is Erieview in both.
const (
	collVermilion = "collTermsVermilionErieview"
	collNipigon   = "collTermsNipigonErieview"
)

var collectionBySeller = map[string]string{
	vermilion: collVermilion,
	nipigon:   collNipigon,
}

// pileFloors holds the pledged floor of Article 8.1, in tenths of a long ton.
// A stockpile that is not listed has no floor.
var pileFloors = map[string]Tons{"PILE_LMD-1": 3100000}

// tolerancePct is the loading tolerance either way on a nomination.
const tolerancePct = 5

const (
	// maxClockSkew is the most by which the time stated in a transaction may
	// differ from the clock of a Node that checks it.
	maxClockSkew = 5 * time.Minute

	// closingBand is the last stretch before a Release lapses. In it no title
	// passes, and the lapse may be recorded. Once the lapse is recorded, a
	// transfer that was checked earlier and held back can no longer be
	// committed, because it read the earlier version of the Release.
	closingBand = 15 * time.Minute

	// minRetention is the 120 days of Article 7.3 for which Commercial Terms
	// must stay readable; maxRetention is the 180 days by which they must go.
	minRetention = 120 * 24 * time.Hour
	maxRetention = 180 * 24 * time.Hour
)

var (
	cargoPattern = regexp.MustCompile(`^[A-Z]{2}-` + season + `-[0-9]{4}$`)
	pilePattern  = regexp.MustCompile(`^PILE_[A-Z0-9-]{3,20}$`)
	scalePattern = regexp.MustCompile(`^[A-Z0-9-]{3,20}$`)
	certPattern  = regexp.MustCompile(`^SA-[0-9]{2}-[0-9]{4}[A-Z]?$`)
	saltPattern  = regexp.MustCompile(`^[0-9a-fA-F]{64,128}$`)
)
```

## oretitle/settlement.go

[Open the file](output/oretitle/settlement.go) · GO file, 15 KB

```
package main

// Commercial Terms, settlement and adjustment (Articles 7 and 9).
//
// A price or an amount travels only in the transient field and rests only in
// the collection of its buyer and seller. It is never an argument, a response
// to a submitted entry, an event, an error message or channel state. Each
// private document carries a random salt: every Node holds the document's
// hash, and without the salt a four-decimal price could be found by trying
// every price.

import (
	"encoding/json"
	"fmt"
	"strconv"
	"time"
)

// SettlementStatus is open to all Members. It holds no price, no amount and
// no payment date.
type SettlementStatus struct {
	CargoNo         string           `json:"cargoNo"`
	TermsProposed   int              `json:"termsProposed"`
	TermsAgreed     int              `json:"termsAgreedVersion"`
	EntriesProposed int              `json:"entriesProposed"`
	Recorded        []RecordedEntry  `json:"recorded"`
	Settled         bool             `json:"settled"`
	FinalAt         string           `json:"finalSettlementDate,omitempty"`
	DisputeOpen     bool             `json:"disputeNoticeOpen"`
	DisputeBy       string           `json:"disputeNoticeBy,omitempty"`
	Disputes        []DisputeHistory `json:"disputes,omitempty"`
	Erased          *Stamp           `json:"termsErased,omitempty"`
}

// RecordedEntry says that a provisional amount, a final amount or an
// adjustment is recorded, and on which certificate and bill version it rests.
type RecordedEntry struct {
	EntryNo       int    `json:"entryNo"`
	Kind          string `json:"kind"`
	CertificateNo string `json:"assayCertificateUsed,omitempty"`
	BillVersion   int    `json:"billVersion"`
	ProposedBy    Stamp  `json:"agreedByFirstSide"`
	AgreedBy      Stamp  `json:"agreedBySecondSide"`
}

type DisputeHistory struct {
	NoticeRef  string `json:"noticeRef"`
	Opened     Stamp  `json:"opened"`
	ClosingRef string `json:"closingRef,omitempty"`
	Closed     *Stamp `json:"closed,omitempty"`
}

// privateTerms and privateEntry rest in the collection only.
type privateTerms struct {
	CargoNo    string `json:"cargoNo"`
	Version    int    `json:"version"`
	PriceUSD   Price  `json:"priceUSDPerDryLTUnit"`
	ProposedBy Stamp  `json:"agreedByFirstSide"`
	AgreedBy   *Stamp `json:"agreedBySecondSide,omitempty"`
	Salt       string `json:"salt"`
}

type privateEntry struct {
	CargoNo       string  `json:"cargoNo"`
	EntryNo       int     `json:"entryNo"`
	Kind          string  `json:"kind"`
	AmountUSD     Dollars `json:"amountUSD"`
	PayableUSD    Dollars `json:"payableAfterThisEntryUSD"`
	CertificateNo string  `json:"assayCertificateUsed,omitempty"`
	BillVersion   int     `json:"billVersion"`
	TermsVersion  int     `json:"termsVersion"`
	ProposedBy    Stamp   `json:"agreedByFirstSide"`
	AgreedBy      *Stamp  `json:"agreedBySecondSide,omitempty"`
	Salt          string  `json:"salt"`
}

const (
	kindProvisional = "provisional"
	kindFinal       = "final"
	kindAdjustment  = "adjustment"
)

func statusKey(cargoNo string) string { return "STL_" + cargoNo }

func privateKey(kind, cargoNo string, no int) string {
	return fmt.Sprintf("%s_%s_%03d", kind, cargoNo, no)
}

const (
	termsProposal = "TRP"
	termsRecord   = "TRM"
	entryProposal = "SEP"
	entryRecord   = "SET"
)

// parties finds the two sides and their collection, and checks that the
// caller is the commercial desk of one of them.
func (c *call) parties(cargoNo string) (k *Cargo, coll, other string, err error) {
	k, err = c.cargo(cargoNo)
	if err != nil {
		return
	}
	switch c.who.MSP {
	case k.Shipper:
		other = k.Consignee
	case k.Consignee:
		other = k.Shipper
	default:
		err = fmt.Errorf("%s is neither buyer nor seller of %s", c.who.MSP, cargoNo)
		return
	}
	if err = c.mustBe(roleCommercial, c.who.MSP); err != nil {
		return
	}
	coll = collectionBySeller[k.Shipper]
	return
}

func (c *call) status(cargoNo string) (*SettlementStatus, error) {
	st := &SettlementStatus{CargoNo: cargoNo, Recorded: []RecordedEntry{}}
	_, err := c.read(statusKey(cargoNo), st)
	if err == nil && st.Erased != nil {
		err = fmt.Errorf("the Commercial Terms of %s were erased on %s", cargoNo, st.Erased.At)
	}
	return st, err
}

func (c *call) readPrivate(coll, key string, v interface{}) error {
	b, err := c.stub.GetPrivateData(coll, key)
	if err != nil {
		return fmt.Errorf("this Node cannot read %s in %s", key, coll)
	}
	if b == nil {
		return fmt.Errorf("%s is not in %s", key, coll)
	}
	return json.Unmarshal(b, v)
}

func (c *call) writePrivate(coll, key string, v interface{}) error {
	b, err := json.Marshal(v)
	if err != nil {
		return err
	}
	return c.stub.PutPrivateData(coll, key, b)
}

func checkSalt(salt string) error {
	if !saltPattern.MatchString(salt) {
		return fmt.Errorf("salt must be at least 32 random bytes, in hexadecimal, new for every entry")
	}
	return nil
}

type termsInput struct {
	Price string `json:"priceUSDPerDryLTUnit"`
	Salt  string `json:"salt"`
}

func (c *call) termsInput() (Price, string, error) {
	var in termsInput
	if err := c.secret("terms", &in); err != nil {
		return 0, "", err
	}
	p, err := parseFixed(in.Price, 4)
	if err != nil || p <= 0 {
		return 0, "", fmt.Errorf("the price must be more than zero, with at most four decimal places")
	}
	return Price(p), in.Salt, checkSalt(in.Salt)
}

// proposeTerms states the price for one side. A later proposal, once agreed,
// replaces the price in effect; the earlier one stays until erasure.
func proposeTerms(c *call) ([]byte, error) {
	k, coll, _, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if st.Settled {
		return nil, fmt.Errorf("%s is finally settled", k.CargoNo)
	}
	price, salt, err := c.termsInput()
	if err != nil {
		return nil, err
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	st.TermsProposed++
	if err := c.writePrivate(coll, privateKey(termsProposal, k.CargoNo, st.TermsProposed),
		&privateTerms{CargoNo: k.CargoNo, Version: st.TermsProposed, PriceUSD: price, ProposedBy: s, Salt: salt}); err != nil {
		return nil, err
	}
	return []byte(strconv.Itoa(st.TermsProposed)), c.writePointer(statusKey(k.CargoNo), st)
}

// agreeTerms needs the other side to state the same price itself.
func agreeTerms(c *call) ([]byte, error) {
	k, coll, other, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if strconv.Itoa(st.TermsProposed) != c.arg(1) || st.TermsProposed == st.TermsAgreed || st.Settled {
		return nil, fmt.Errorf("terms version %s is not open; the latest is %d", c.arg(1), st.TermsProposed)
	}
	var t privateTerms
	if err := c.readPrivate(coll, privateKey(termsProposal, k.CargoNo, st.TermsProposed), &t); err != nil {
		return nil, err
	}
	if t.ProposedBy.By.MSP != other {
		return nil, fmt.Errorf("the other side must agree the terms")
	}
	price, salt, err := c.termsInput()
	if err != nil {
		return nil, err
	}
	if price != t.PriceUSD {
		return nil, fmt.Errorf("the price given is not the price proposed")
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	t.AgreedBy, t.Salt = &s, salt
	if err := c.writePrivate(coll, privateKey(termsRecord, k.CargoNo, t.Version), &t); err != nil {
		return nil, err
	}
	st.TermsAgreed = t.Version
	return nil, c.writePointer(statusKey(k.CargoNo), st)
}

type entryInput struct {
	Amount string `json:"amountUSD"`
	Salt   string `json:"salt"`
}

func (c *call) entryInput() (Dollars, string, error) {
	var in entryInput
	if err := c.secret("settlement", &in); err != nil {
		return 0, "", err
	}
	a, err := parseFixed(in.Amount, 2)
	if err != nil {
		return 0, "", fmt.Errorf("the amount must be in dollars with at most two decimal places")
	}
	return Dollars(a), in.Salt, checkSalt(in.Salt)
}

// compute works out an entry from the records in effect now. A provisional
// amount is whatever the two sides agree, so amount is taken as given.

… (the rest is in the original file)
```

## oretitle/ticket.go

[Open the file](output/oretitle/ticket.go) · GO file, 9 KB

```
package main

import (
	"encoding/json"
	"fmt"
	"strconv"
	"time"
)

const (
	dirLoad      = "load"
	dirDischarge = "discharge"
	dirRail      = "rail"
)

// Scale is written once per scale, before its first ticket of the season.
type Scale struct {
	ScaleID       string `json:"scaleId"`
	Owner         string `json:"owner"`
	Direction     string `json:"direction"`
	PileID        string `json:"stockpileId,omitempty"` // rail only
	FirstTicketNo int64  `json:"firstTicketNo"`
	Opened        Stamp  `json:"opened"`
}

// Ticket is one line of the paper tape. Version 1 is as first posted. A
// correction is a further record with the next version.
type Ticket struct {
	ScaleID      string `json:"scaleId"`
	TicketNo     int64  `json:"ticketNo"`
	Version      int    `json:"version"`
	CargoNo      string `json:"cargoNo,omitempty"`
	RailReceipt  string `json:"railReceipt,omitempty"`
	Direction    string `json:"direction"`
	GrossLT      Tons   `json:"grossLT"`
	TerminalTime string `json:"terminalTime,omitempty"`
	AfterClose   bool   `json:"postedAfterLoadingClosed,omitempty"`
	OrderedBy    string `json:"correctionOrderedBy,omitempty"`
	Reason       string `json:"correctionReason,omitempty"`
	Posted       Stamp  `json:"posted"`
}

// indexEntry lists a ticket under the cargo or stockpile it counts towards,
// with the weight now in effect. It is worked out from the tickets and is not
// itself a record.
type indexEntry struct {
	ScaleID  string `json:"scaleId"`
	TicketNo int64  `json:"ticketNo"`
	Version  int    `json:"version"`
	GrossLT  Tons   `json:"grossLT"`
	Counts   bool   `json:"counts"`
}

func scaleKey(id string) string { return "SCL_" + id }

func ticketKey(scaleID string, no int64, version int) string {
	if version == 1 {
		return fmt.Sprintf("TKT_%s_%09d", scaleID, no)
	}
	return fmt.Sprintf("TKC_%s_%09d_%03d", scaleID, no, version)
}

func indexKey(account, scaleID string, no int64) string {
	return fmt.Sprintf("ITK_%s_%s_%09d", account, scaleID, no)
}

// account is what a ticket counts towards.
func (t *Ticket) account(s *Scale) string {
	switch t.Direction {
	case dirRail:
		return s.PileID
	case dirDischarge:
		return dischargeAccount(t.CargoNo)
	}
	return t.CargoNo
}

func dischargeAccount(cargoNo string) string { return cargoNo + ".OUT" }

func parseTicketNo(s string) (int64, error) {
	n, err := strconv.ParseInt(s, 10, 64)
	if err != nil || n < 1 || n > 999999998 {
		return 0, fmt.Errorf("%q is not a ticket number", s)
	}
	return n, nil
}

func unmarshal(b []byte, v interface{}) error { return json.Unmarshal(b, v) }

// orElse returns err if there is one, and otherwise the formatted refusal.
func orElse(err error, format string, a ...interface{}) error {
	if err != nil {
		return err
	}
	return fmt.Errorf(format, a...)
}

func openScale(c *call) ([]byte, error) {
	id, direction, pileID := c.arg(0), c.arg(1), c.arg(2)
	if !scalePattern.MatchString(id) {
		return nil, fmt.Errorf("%q is not a scale ID", id)
	}
	if err := c.mustBe(roleScale, c.who.MSP); err != nil {
		return nil, err
	}
	first, err := parseTicketNo(c.arg(3))
	if err != nil {
		return nil, err
	}
	_, producer := collectionBySeller[c.who.MSP]
	switch direction {
	case dirLoad, dirRail:
		if !producer {
			return nil, fmt.Errorf("%s is not a producer", c.who.MSP)
		}
	case dirDischarge:
		if c.who.MSP != oldRiver {
			return nil, fmt.Errorf("discharge scales belong to %s", oldRiver)
		}
	default:
		return nil, fmt.Errorf("direction must be %s, %s or %s", dirLoad, dirDischarge, dirRail)
	}
	if direction == dirRail {
		var p Stockpile
		if err := c.must(pileKey(pileID), "stockpile "+pileID, &p); err != nil {
			return nil, err
		}
		if p.Owner != c.who.MSP {
			return nil, fmt.Errorf("%s belongs to %s", pileID, p.Owner)
		}
	} else if pileID != "" {
		return nil, fmt.Errorf("name a stockpile for a rail scale only")
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	return nil, c.writeOnce(scaleKey(id), &Scale{id, c.who.MSP, direction, pileID, first, s})
}

// postTicket writes a key made of the scale and the ticket number, and reads
// only that key, its scale and its cargo's status. No ticket waits on another.
// Sending the same ticket again is answered as a success and changes nothing.
// Sending the same number with anything different is refused.
func postTicket(c *call) ([]byte, error) {
	scaleID, ref := c.arg(0), c.arg(2)
	no, err := parseTicketNo(c.arg(1))
	if err != nil {
		return nil, err
	}
	gross, err := parseTons(c.arg(3))
	if err != nil {
		return nil, err
	}
	if _, err := time.Parse(time.RFC3339, c.arg(4)); err != nil {
		return nil, fmt.Errorf("terminalTime must be a time such as 2026-07-04T13:05:00-04:00")
	}
	var s Scale
	if err := c.must(scaleKey(scaleID), "open scale "+scaleID, &s); err != nil {
		return nil, err
	}
	if err := c.mustBe(roleScale, s.Owner); err != nil {
		return nil, err
	}
	if no < s.FirstTicketNo {
		return nil, fmt.Errorf("scale %s opened the season at ticket %d", scaleID, s.FirstTicketNo)
	}
	var old Ticket
	found, err := c.read(ticketKey(scaleID, no, 1), &old)
	if err != nil {
		return nil, err
	}
	if found {
		if old.GrossLT == gross && old.CargoNo+old.RailReceipt == ref {
			return []byte(`{"result":"already recorded"}`), nil
		}
		return nil, fmt.Errorf("ticket %d on %s is recorded as %s LT for %s; use correctTicket", no, scaleID, old.GrossLT, old.CargoNo+old.RailReceipt)
	}
	p, err := c.postedStamp()
	if err != nil {
		return nil, err
	}
	t := &Ticket{ScaleID: scaleID, TicketNo: no, Version: 1, Direction: s.Direction, GrossLT: gross, TerminalTime: c.arg(4), Posted: p}
	if err := c.assign(t, &s, ref); err != nil {
		return nil, err
	}
	if err := c.writeOnce(ticketKey(scaleID, no, 1), t); err != nil {
		return nil, err
	}
	err = c.writePointer(indexKey(t.account(&s), scaleID, no), &indexEntry{scaleID, no, 1, gross, true})
	return []byte(`{"result":"recorded"}`), err
}

// assign sets the cargo or rail receipt and checks that the cargo can take it.
// A load ticket that arrives after loading closed is kept and marked: refusing
// it would lose a weight that is aboard. The bill will not issue until the
// loadmaster corrects the close.
func (c *call) assign(t *Ticket, s *Scale, ref string) error {
	if t.Direction == dirRail {
		t.RailReceipt = ref
		return need(ref, "the rail receipt")
	}
	t.CargoNo = ref
	k, err := c.cargo(ref)
	if err != nil {
		return err
	}
	if t.Direction == dirDischarge {
		if k.Status != statusClosed {
			return fmt.Errorf("%s is %s and cannot be discharging", ref, k.Status)
		}
		return nil
	}
	if k.Shipper != s.Owner {
		return fmt.Errorf("%s is shipped by %s; scale %s is %s's", ref, k.Shipper, s.ScaleID, s.Owner)
	}
	if k.Status != statusLoading && k.Status != statusClosed {
		return fmt.Errorf("%s is %s; loading is not open", ref, k.Status)
	}
	t.AfterClose = k.Status == statusClosed
	return nil
}

// correctTicket adds a further record when a ticket was keyed differently from
// the tape. Number and scale cannot change. The first record stays.
func correctTicket(c *call) ([]byte, error) {
	scaleID, ref := c.arg(0), c.arg(2)
	no, err := parseTicketNo(c.arg(1))
	if err != nil {
		return nil, err
	}
	gross, err := parseTons(c.arg(3))
	if err != nil {
		return nil, err
	}
	if err := need(c.arg(4), "the name of the person who ordered the correction"); err != nil {
		return nil, err
	}
	if err := need(c.arg(5), "a reason"); err != nil {
		return nil, err
	}
	var s Scale
	if err := c.must(scaleKey(scaleID), "open scale "+scaleID, &s); err != nil {
		return nil, err
	}
	if err := c.mustBe(roleScale, s.Owner); err != nil {
		return nil, err
	}
	old, err := c.ticketInEffect(scaleID, no)
	if err != nil {
		return nil, err
	}
	p, err := c.postedStamp()
	if err != nil {
		return nil, err
	}
	t := &Ticket{ScaleID: scaleID, TicketNo: no, Version: old.Version + 1, Direction: old.Direction, GrossLT: gross,
		TerminalTime: old.TerminalTime, OrderedBy: c.arg(4), Reason: c.arg(5), Posted: p}

… (the rest is in the original file)
```

## oretitle/title.go

[Open the file](output/oretitle/title.go) · GO file, 5 KB

```
package main

import (
	"encoding/json"
	"fmt"
)

// TitleOffer is the Holder's authority to pass title (Article 4.1, first half).
type TitleOffer struct {
	CargoNo  string `json:"cargoNo"`
	OfferNo  int    `json:"offerNo"`
	From     string `json:"from"`
	To       string `json:"to"`
	State    string `json:"state"`
	PassedBy Stamp  `json:"passedBy"`
	Ended    *Stamp `json:"ended,omitempty"`
}

// TitleTransfer is written once, with both authorities in it.
type TitleTransfer struct {
	CargoNo     string `json:"cargoNo"`
	TransferNo  int    `json:"transferNo"`
	From        string `json:"from"`
	To          string `json:"to"`
	BillVersion int    `json:"billVersion"`
	WeightLT    Tons   `json:"weightLT"`
	ReleaseNo   int    `json:"releaseUsed,omitempty"`
	OfferNo     int    `json:"offerNo"`
	PassedBy    Stamp  `json:"passedBy"`
	AcceptedBy  Stamp  `json:"acceptedBy"`
}

const (
	offerOpen      = "OPEN"
	offerWithdrawn = "WITHDRAWN"
	offerAccepted  = "ACCEPTED"
)

func offerPointerKey(cargoNo string) string { return "OFP_" + cargoNo }

// saveOffer keeps every state of every offer, and points to the latest.
func (c *call) saveOffer(o *TitleOffer) error {
	if err := c.writeOnce(fmt.Sprintf("OFF_%s_%03d_%s", o.CargoNo, o.OfferNo, o.State), o); err != nil {
		return err
	}
	return c.writePointer(offerPointerKey(o.CargoNo), o)
}

// offerTitle moves nothing. It can be given before the Release is.
func offerTitle(c *call) ([]byte, error) {
	b, err := c.bill(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleTitleDesk, b.Holder); err != nil {
		return nil, err
	}
	to := c.arg(1)
	if !members[to] || to == b.Holder {
		return nil, fmt.Errorf("the transferee must be another party in Schedule A, not %q", to)
	}
	var o TitleOffer
	if _, err := c.read(offerPointerKey(b.CargoNo), &o); err != nil {
		return nil, err
	}
	if o.State == offerOpen {
		return nil, fmt.Errorf("offer %d to %s is open; withdraw it first", o.OfferNo, o.To)
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	next := &TitleOffer{CargoNo: b.CargoNo, OfferNo: o.OfferNo + 1, From: b.Holder, To: to, State: offerOpen, PassedBy: s}
	if err := c.saveOffer(next); err != nil {
		return nil, err
	}
	return json.Marshal(next)
}

// openOffer reads the offer the caller names, so that nobody accepts or
// withdraws one other than the one they were looking at.
func (c *call) openOffer(cargoNo, offerNo string) (*TitleOffer, error) {
	var o TitleOffer
	if err := c.must(offerPointerKey(cargoNo), "offer of title for "+cargoNo, &o); err != nil {
		return nil, err
	}
	if o.State != offerOpen || fmt.Sprint(o.OfferNo) != offerNo {
		return nil, fmt.Errorf("offer %s is not open; the latest is offer %d, %s", offerNo, o.OfferNo, o.State)
	}
	return &o, nil
}

func withdrawTitleOffer(c *call) ([]byte, error) {
	o, err := c.openOffer(c.arg(0), c.arg(1))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleTitleDesk, o.From); err != nil {
		return nil, err
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	o.State, o.Ended = offerWithdrawn, &s
	return nil, c.saveOffer(o)
}

// acceptTitle is the only function that changes a Holder. Bill, Release and
// offer are each read by name, so a change to any of them between checking and
// commit voids the transfer. The bill and the Release carry P2 while the cargo
// is encumbered: without a Node of Lakes Bank the entry is refused.
//
// It carries no amount. See the design paper, decision 12.
func acceptTitle(c *call) ([]byte, error) {
	b, err := c.bill(c.arg(0))
	if err != nil {
		return nil, err
	}
	o, err := c.openOffer(b.CargoNo, c.arg(1))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleTitleDesk, o.To); err != nil {
		return nil, err
	}
	if o.From != b.Holder {
		return nil, fmt.Errorf("%s no longer holds the bill", o.From)
	}
	stated, node, err := c.checkedTime()
	if err != nil {
		return nil, err
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	t := &TitleTransfer{CargoNo: b.CargoNo, TransferNo: b.TransferNo + 1, From: b.Holder, To: o.To,
		BillVersion: b.Version, WeightLT: b.WeightLT, OfferNo: o.OfferNo, PassedBy: o.PassedBy, AcceptedBy: s}
	if b.Encumbered {
		r, lapse, err := c.release(b.CargoNo)
		if err != nil {
			return nil, err
		}
		if err := r.covers(b, lapse, stated, node); err != nil {
			return nil, err
		}
		t.ReleaseNo = r.ReleaseNo
		if err := c.end(r, releaseUsed, fmt.Sprintf("used by transfer %d", t.TransferNo), s); err != nil {
			return nil, err
		}
		// The Release has been used, so the lien is discharged (Article 1.6)
		// and later transfers need two Members.
		b.Encumbered = false
		if err := c.protect(billKey(b.CargoNo), policyTwoMembers); err != nil {
			return nil, err
		}
	}
	b.Holder, b.TransferNo = o.To, t.TransferNo
	if err := c.writePointer(billKey(b.CargoNo), b); err != nil {
		return nil, err
	}
	if err := c.writeOnce(fmt.Sprintf("TRF_%s_%03d", b.CargoNo, t.TransferNo), t); err != nil {
		return nil, err
	}
	o.State, o.Ended = offerAccepted, &s
	if err := c.saveOffer(o); err != nil {
		return nil, err
	}
	out, err := json.Marshal(t)
	if err != nil {
		return nil, err
	}
	// Payables starts its clock from this event.
	return out, c.stub.SetEvent("TitlePassed", out)
}
```
