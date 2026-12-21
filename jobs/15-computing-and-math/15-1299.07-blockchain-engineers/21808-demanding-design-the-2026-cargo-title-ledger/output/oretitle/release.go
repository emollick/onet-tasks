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
