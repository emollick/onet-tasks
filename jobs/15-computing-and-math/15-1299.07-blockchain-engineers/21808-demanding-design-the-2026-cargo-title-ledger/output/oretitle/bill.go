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
