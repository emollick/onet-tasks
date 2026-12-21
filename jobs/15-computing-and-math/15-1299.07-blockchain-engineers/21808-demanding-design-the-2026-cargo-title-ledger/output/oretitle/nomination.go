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
		n.FloorTest = &FloorTest{p.BalanceLT, p.AsOf, others, most, left, *p.FloorLT, p.StatementNo}
	} else if left < 0 {
		return nil, fmt.Errorf("balance %s LT cannot cover %s LT already accepted and %s LT more", p.BalanceLT, others, most)
	}
	if err := c.writeOnce(nominationKey(cargoNo), n); err != nil {
		return nil, err
	}
	if err := c.writePointer(cargoKey(cargoNo), &Cargo{CargoNo: cargoNo, Status: statusAccepted,
		Shipper: n.Shipper, Consignee: consignee, PileID: pileID}); err != nil {
		return nil, err
	}
	if creditParties[n.Shipper] {
		// The Release record exists from here on, empty and under P2, so no
		// later entry can create one without a Node of Lakes Bank.
		if err := c.writePointer(releaseKey(cargoNo), &Release{CargoNo: cargoNo, State: releaseNone}); err != nil {
			return nil, err
		}
		if err := c.protect(releaseKey(cargoNo), policyBankAndOther); err != nil {
			return nil, err
		}
	}
	p.Committed[cargoNo] = most
	return nil, c.savePile(&p, fmt.Sprintf("%s; %s accepted", p.AsOf, cargoNo))
}

func withdrawNomination(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleLoadmaster, k.Shipper); err != nil {
		return nil, err
	}
	if err := need(c.arg(1), "a reason"); err != nil {
		return nil, err
	}
	if k.Status != statusAccepted {
		return nil, fmt.Errorf("%s is %s; only a nomination that has not begun loading can be withdrawn", k.CargoNo, k.Status)
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	k.Status, k.Withdrawn, k.Reason = statusWithdrawn, &s, c.arg(1)
	if err := c.writePointer(cargoKey(k.CargoNo), k); err != nil {
		return nil, err
	}
	var p Stockpile
	if err := c.must(pileKey(k.PileID), "stockpile "+k.PileID, &p); err != nil {
		return nil, err
	}
	delete(p.Committed, k.CargoNo)
	return nil, c.savePile(&p, fmt.Sprintf("%s; %s withdrawn", p.AsOf, k.CargoNo))
}

func openLoading(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := c.mustBe(roleLoadmaster, k.Shipper); err != nil {
		return nil, err
	}
	if k.Status != statusAccepted {
		return nil, fmt.Errorf("%s is %s", k.CargoNo, k.Status)
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	k.Status, k.LoadOpened = statusLoading, &s
	return nil, c.writePointer(cargoKey(k.CargoNo), k)
}
