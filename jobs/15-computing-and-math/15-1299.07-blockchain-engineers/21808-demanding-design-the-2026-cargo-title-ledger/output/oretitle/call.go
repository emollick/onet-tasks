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
