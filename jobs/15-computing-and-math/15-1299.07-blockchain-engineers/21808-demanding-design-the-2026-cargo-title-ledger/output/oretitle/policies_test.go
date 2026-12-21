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
