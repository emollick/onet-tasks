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
	if e.err == "" {
		e.l.t.Fatalf("%s %v was accepted; expected a refusal with %q", e.fn, e.args, text)
	}
	if !strings.Contains(e.err, text) {
		e.l.t.Fatalf("%s refused with %q; expected %q", e.fn, e.err, text)
	}
}

func (l *ledger) want(got, expected, what string) {
	l.t.Helper()
	if got != expected {
		l.t.Fatalf("%s: got %s, want %s", what, got, expected)
	}
}

func (l *ledger) load(key string, v interface{}) {
	l.t.Helper()
	if err := json.Unmarshal(l.state[key].value, v); err != nil {
		l.t.Fatalf("%s: %v", key, err)
	}
}
