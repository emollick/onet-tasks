package main

// Reading functions. Evaluate them on one Node; do not submit them. Above all
// do not submit readCommercialTerms: the response of a submitted transaction
// is written to the ledger for every Member to read.

import (
	"encoding/json"
	"fmt"
	"sort"
	"time"
)

// CargoFile is everything open to all Members about a cargo: the first record,
// each correction, and the one in effect (Article 3.2).
type CargoFile struct {
	Cargo             Cargo             `json:"cargo"`
	Nomination        Nomination        `json:"nomination"`
	LoadingCloses     []LoadingClose    `json:"loadingCloses"`
	CorrectedTickets  []Ticket          `json:"correctedTickets"`
	Bill              *Bill             `json:"billInEffect,omitempty"`
	BillVersions      []Bill            `json:"billVersions"`
	Release           *Release          `json:"releaseInEffect,omitempty"`
	ReleasesGiven     []Release         `json:"releasesGiven"`
	ReleasesEnded     []Release         `json:"releasesEnded"`
	TitleOffer        *TitleOffer       `json:"latestTitleOffer,omitempty"`
	Transfers         []TitleTransfer   `json:"transfers"`
	AssayInEffect     string            `json:"assayInEffect,omitempty"`
	Assays            []Assay           `json:"assays"`
	SettlementSummary *SettlementStatus `json:"settlementStatus,omitempty"`
}

func readCargo(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	no := k.CargoNo
	f := &CargoFile{Cargo: *k, LoadingCloses: []LoadingClose{}, CorrectedTickets: []Ticket{}, BillVersions: []Bill{},
		ReleasesGiven: []Release{}, ReleasesEnded: []Release{}, Transfers: []TitleTransfer{}, Assays: []Assay{}}
	if err := c.must(nominationKey(no), "nomination", &f.Nomination); err != nil {
		return nil, err
	}
	steps := []func() error{
		func() error {
			return c.scanPrefix("LCL_"+no+"_", func(_ string, b []byte) error {
				var v LoadingClose
				err := unmarshal(b, &v)
				f.LoadingCloses = append(f.LoadingCloses, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("ITK_"+no+"_", func(_ string, b []byte) error {
				var e indexEntry
				if err := unmarshal(b, &e); err != nil || e.Version == 1 {
					return err
				}
				for v := 1; v <= e.Version; v++ {
					var t Ticket
					if err := c.must(ticketKey(e.ScaleID, e.TicketNo, v), "ticket", &t); err != nil {
						return err
					}
					f.CorrectedTickets = append(f.CorrectedTickets, t)
				}
				return nil
			})
		},
		func() error {
			return c.scanPrefix("BLV_"+no+"_", func(_ string, b []byte) error {
				var v Bill
				err := unmarshal(b, &v)
				f.BillVersions = append(f.BillVersions, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("RLV_"+no+"_", func(_ string, b []byte) error {
				var v Release
				err := unmarshal(b, &v)
				f.ReleasesGiven = append(f.ReleasesGiven, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("RLE_"+no+"_", func(_ string, b []byte) error {
				var v Release
				err := unmarshal(b, &v)
				f.ReleasesEnded = append(f.ReleasesEnded, v)
				return err
			})
		},
		func() error {
			return c.scanPrefix("TRF_"+no+"_", func(_ string, b []byte) error {
				var v TitleTransfer
				err := unmarshal(b, &v)
				f.Transfers = append(f.Transfers, v)
				return err
			})
		},
		func() error {
			var b Bill
			found, err := c.read(billKey(no), &b)
			if found {
				f.Bill = &b
			}
			return err
		},
		func() error {
			var r Release
			found, err := c.read(releaseKey(no), &r)
			if found {
				f.Release = &r
			}
			return err
		},
		func() error {
			var o TitleOffer
			found, err := c.read(offerPointerKey(no), &o)
			if found {
				f.TitleOffer = &o
			}
			return err
		},
		func() error {
			var p assayPointer
			if _, err := c.read(assayPointerKey(no), &p); err != nil {
				return err
			}
			f.AssayInEffect = p.CertificateNo
			for _, cert := range p.All {
				var a Assay
				if err := c.must(assayKey(cert), "certificate "+cert, &a); err != nil {
					return err
				}
				f.Assays = append(f.Assays, a)
			}
			return nil
		},
		func() error {
			var st SettlementStatus
			found, err := c.read(statusKey(no), &st)
			if found {
				f.SettlementSummary = &st
			}
			return err
		},
	}
	for _, step := range steps {
		if err := step(); err != nil {
			return nil, err
		}
	}
	return json.Marshal(f)
}

// readStockpile gives the last statement and, worked out now, the rail tickets
// and load tickets that have come since. Only the statement is a record.
func readStockpile(c *call) ([]byte, error) {
	var p Stockpile
	if err := c.must(pileKey(c.arg(0)), "stockpile "+c.arg(0), &p); err != nil {
		return nil, err
	}
	var rail, loading Tons
	err := c.scanPrefix("ITK_"+p.PileID+"_", func(_ string, b []byte) error {
		var e indexEntry
		err := unmarshal(b, &e)
		if e.Counts && e.TicketNo > p.RailThrough[e.ScaleID] {
			rail += e.GrossLT
		}
		return err
	})
	if err != nil {
		return nil, err
	}
	for cargoNo := range p.Committed {
		t, _, err := c.sum(cargoNo)
		if err != nil {
			return nil, err
		}
		loading += t
	}
	return json.Marshal(map[string]interface{}{
		"statement":                  p,
		"railSinceStatementLT":       rail,
		"loadedOnOpenCargoesLT":      loading,
		"estimateNowLT":              p.BalanceLT + rail - loading,
		"leastAfterAcceptedCargoLT":  p.BalanceLT - p.committed(),
		"estimateIsNotARecordedFact": true,
	})
}

// readTicket gives every version of a ticket, first to latest.
func readTicket(c *call) ([]byte, error) {
	no, err := parseTicketNo(c.arg(1))
	if err != nil {
		return nil, err
	}
	var all []Ticket
	for v := 1; ; v++ {
		var t Ticket
		found, err := c.read(ticketKey(c.arg(0), no, v), &t)
		if err != nil {
			return nil, err
		}
		if !found {
			break
		}
		all = append(all, t)
	}
	if len(all) == 0 {
		return nil, fmt.Errorf("there is no ticket %d on %s", no, c.arg(0))
	}
	return json.Marshal(all)
}

func (c *call) sum(account string) (total Tons, count int, err error) {
	err = c.scanPrefix("ITK_"+account+"_", func(_ string, b []byte) error {
		var e indexEntry
		err := unmarshal(b, &e)
		if e.Counts {
			total += e.GrossLT
			count++
		}
		return err
	})
	return
}

// loadingProgress is the running total the loadmaster watches. It is summed
// when asked for and is exact for the tickets recorded so far.
func loadingProgress(c *call) ([]byte, error) { return c.total(c.arg(0), c.arg(0)) }

func dischargeTotal(c *call) ([]byte, error) {
	return c.total(c.arg(0), dischargeAccount(c.arg(0)))
}

func (c *call) total(cargoNo, account string) ([]byte, error) {
	if _, err := c.cargo(cargoNo); err != nil {
		return nil, err
	}
	t, n, err := c.sum(account)
	if err != nil {
		return nil, err
	}
	return json.Marshal(map[string]interface{}{"cargoNo": cargoNo, "ticketsRecorded": n, "totalLT": t})
}

// missingTickets lists the gaps in a scale's run, for posting from the tape.
func missingTickets(c *call) ([]byte, error) {
	from, err := parseTicketNo(c.arg(1))
	if err != nil {
		return nil, err
	}
	to, err := parseTicketNo(c.arg(2))
	if err != nil || to < from || to-from > 20000 {
		return nil, orElse(err, "give a range of at most 20,000 tickets")
	}
	gaps, next := []int64{}, from
	err = c.scan(ticketKey(c.arg(0), from, 1), ticketKey(c.arg(0), to+1, 1), func(_ string, b []byte) error {
		var t Ticket
		if err := unmarshal(b, &t); err != nil {
			return err
		}
		for ; next < t.TicketNo; next++ {
			gaps = append(gaps, next)
		}
		next = t.TicketNo + 1
		return nil
	})
	if err != nil {
		return nil, err
	}
	for ; next <= to; next++ {
		gaps = append(gaps, next)
	}
	return json.Marshal(gaps)
}

func readSettlementStatus(c *call) ([]byte, error) {
	if _, err := c.cargo(c.arg(0)); err != nil {
		return nil, err
	}
	st := &SettlementStatus{CargoNo: c.arg(0), Recorded: []RecordedEntry{}}
	if _, err := c.read(statusKey(c.arg(0)), st); err != nil {
		return nil, err
	}
	return json.Marshal(st)
}

// erasureCalendar lists cargoes finally settled and not yet erased, with the
// first and last day for erasure. Any Member can watch Article 7.3 with it.
func erasureCalendar(c *call) ([]byte, error) {
	type due struct {
		CargoNo     string `json:"cargoNo"`
		FinalAt     string `json:"finalSettlementDate"`
		NotBefore   string `json:"notBefore"`
		NotAfter    string `json:"notAfter"`
		DisputeOpen bool   `json:"disputeNoticeOpen"`
	}
	list := []due{}
	err := c.scanPrefix("STL_", func(_ string, b []byte) error {
		var st SettlementStatus
		if err := unmarshal(b, &st); err != nil || !st.Settled || st.Erased != nil {
			return err
		}
		f, err := time.Parse(time.RFC3339, st.FinalAt)
		list = append(list, due{st.CargoNo, st.FinalAt, f.Add(minRetention).Format(time.RFC3339), f.Add(maxRetention).Format(time.RFC3339), st.DisputeOpen})
		return err
	})
	if err != nil {
		return nil, err
	}
	sort.SliceStable(list, func(i, j int) bool { return list[i].NotAfter < list[j].NotAfter })
	return json.Marshal(list)
}

// readCommercialTerms answers the commercial desks of the two sides and, where
// the seller is a Credit Party, a collateral officer of Lakes Bank.
func readCommercialTerms(c *call) ([]byte, error) {
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return nil, err
	}
	bank := creditParties[k.Shipper] && c.mustBe(roleCollateral, lakesBank) == nil
	if !bank {
		if _, _, _, err := c.parties(k.CargoNo); err != nil {
			return nil, err
		}
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	coll := collectionBySeller[k.Shipper]
	out := struct {
		Terms    []privateTerms `json:"terms"`
		Proposed *privateTerms  `json:"termsProposedNotAgreed,omitempty"`
		Entries  []privateEntry `json:"entries"`
		Open     *privateEntry  `json:"entryProposedNotAgreed,omitempty"`
	}{Terms: []privateTerms{}, Entries: []privateEntry{}}
	for v := 1; v <= st.TermsAgreed; v++ {
		var t privateTerms
		b, err := c.stub.GetPrivateData(coll, privateKey(termsRecord, k.CargoNo, v))
		if err != nil {
			return nil, fmt.Errorf("this Node does not hold %s", coll)
		}
		if b == nil {
			continue // proposed, never agreed
		}
		if err := unmarshal(b, &t); err != nil {
			return nil, err
		}
		out.Terms = append(out.Terms, t)
	}
	if st.TermsProposed > st.TermsAgreed {
		var t privateTerms
		if err := c.readPrivate(coll, privateKey(termsProposal, k.CargoNo, st.TermsProposed), &t); err != nil {
			return nil, err
		}
		out.Proposed = &t
	}
	last := 0
	for _, r := range st.Recorded {
		var e privateEntry
		if err := c.readPrivate(coll, privateKey(entryRecord, k.CargoNo, r.EntryNo), &e); err != nil {
			return nil, err
		}
		out.Entries = append(out.Entries, e)
		last = r.EntryNo
	}
	if st.EntriesProposed > last {
		var e privateEntry
		if err := c.readPrivate(coll, privateKey(entryProposal, k.CargoNo, st.EntriesProposed), &e); err != nil {
			return nil, err
		}
		out.Open = &e
	}
	return json.Marshal(out)
}
