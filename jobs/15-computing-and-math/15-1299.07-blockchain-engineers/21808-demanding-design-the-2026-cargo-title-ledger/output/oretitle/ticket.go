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
	if err := c.assign(t, &s, ref); err != nil {
		return nil, err
	}
	if err := c.writeOnce(ticketKey(scaleID, no, t.Version), t); err != nil {
		return nil, err
	}
	was, now := old.account(&s), t.account(&s)
	if was != now {
		if err := c.writePointer(indexKey(was, scaleID, no), &indexEntry{scaleID, no, t.Version, 0, false}); err != nil {
			return nil, err
		}
	}
	if err := c.writePointer(indexKey(now, scaleID, no), &indexEntry{scaleID, no, t.Version, gross, true}); err != nil {
		return nil, err
	}
	if s.Direction != dirRail {
		return nil, nil
	}
	// A rail ticket already counted in the balance changes the balance.
	var pile Stockpile
	if err := c.must(pileKey(s.PileID), "stockpile "+s.PileID, &pile); err != nil {
		return nil, err
	}
	if through, ok := pile.RailThrough[scaleID]; !ok || no > through {
		return nil, nil
	}
	pile.BalanceLT += gross - old.GrossLT
	return nil, c.savePile(&pile, fmt.Sprintf("rail ticket %d on %s corrected", no, scaleID))
}

// ticketInEffect returns the latest version of a ticket.
func (c *call) ticketInEffect(scaleID string, no int64) (*Ticket, error) {
	var t Ticket
	if err := c.must(ticketKey(scaleID, no, 1), fmt.Sprintf("ticket %d on %s", no, scaleID), &t); err != nil {
		return nil, err
	}
	for {
		var next Ticket
		found, err := c.read(ticketKey(scaleID, no, t.Version+1), &next)
		if err != nil {
			return nil, err
		}
		if !found {
			return &t, nil
		}
		t = next
	}
}
