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
