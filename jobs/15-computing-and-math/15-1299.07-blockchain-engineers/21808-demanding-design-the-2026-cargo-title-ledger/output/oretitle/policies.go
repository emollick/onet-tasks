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
