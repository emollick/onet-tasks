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
