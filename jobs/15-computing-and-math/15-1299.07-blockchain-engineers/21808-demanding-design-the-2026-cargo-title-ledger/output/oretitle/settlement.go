package main

// Commercial Terms, settlement and adjustment (Articles 7 and 9).
//
// A price or an amount travels only in the transient field and rests only in
// the collection of its buyer and seller. It is never an argument, a response
// to a submitted entry, an event, an error message or channel state. Each
// private document carries a random salt: every Node holds the document's
// hash, and without the salt a four-decimal price could be found by trying
// every price.

import (
	"encoding/json"
	"fmt"
	"strconv"
	"time"
)

// SettlementStatus is open to all Members. It holds no price, no amount and
// no payment date.
type SettlementStatus struct {
	CargoNo         string           `json:"cargoNo"`
	TermsProposed   int              `json:"termsProposed"`
	TermsAgreed     int              `json:"termsAgreedVersion"`
	EntriesProposed int              `json:"entriesProposed"`
	Recorded        []RecordedEntry  `json:"recorded"`
	Settled         bool             `json:"settled"`
	FinalAt         string           `json:"finalSettlementDate,omitempty"`
	DisputeOpen     bool             `json:"disputeNoticeOpen"`
	DisputeBy       string           `json:"disputeNoticeBy,omitempty"`
	Disputes        []DisputeHistory `json:"disputes,omitempty"`
	Erased          *Stamp           `json:"termsErased,omitempty"`
}

// RecordedEntry says that a provisional amount, a final amount or an
// adjustment is recorded, and on which certificate and bill version it rests.
type RecordedEntry struct {
	EntryNo       int    `json:"entryNo"`
	Kind          string `json:"kind"`
	CertificateNo string `json:"assayCertificateUsed,omitempty"`
	BillVersion   int    `json:"billVersion"`
	ProposedBy    Stamp  `json:"agreedByFirstSide"`
	AgreedBy      Stamp  `json:"agreedBySecondSide"`
}

type DisputeHistory struct {
	NoticeRef  string `json:"noticeRef"`
	Opened     Stamp  `json:"opened"`
	ClosingRef string `json:"closingRef,omitempty"`
	Closed     *Stamp `json:"closed,omitempty"`
}

// privateTerms and privateEntry rest in the collection only.
type privateTerms struct {
	CargoNo    string `json:"cargoNo"`
	Version    int    `json:"version"`
	PriceUSD   Price  `json:"priceUSDPerDryLTUnit"`
	ProposedBy Stamp  `json:"agreedByFirstSide"`
	AgreedBy   *Stamp `json:"agreedBySecondSide,omitempty"`
	Salt       string `json:"salt"`
}

type privateEntry struct {
	CargoNo       string  `json:"cargoNo"`
	EntryNo       int     `json:"entryNo"`
	Kind          string  `json:"kind"`
	AmountUSD     Dollars `json:"amountUSD"`
	PayableUSD    Dollars `json:"payableAfterThisEntryUSD"`
	CertificateNo string  `json:"assayCertificateUsed,omitempty"`
	BillVersion   int     `json:"billVersion"`
	TermsVersion  int     `json:"termsVersion"`
	ProposedBy    Stamp   `json:"agreedByFirstSide"`
	AgreedBy      *Stamp  `json:"agreedBySecondSide,omitempty"`
	Salt          string  `json:"salt"`
}

const (
	kindProvisional = "provisional"
	kindFinal       = "final"
	kindAdjustment  = "adjustment"
)

func statusKey(cargoNo string) string { return "STL_" + cargoNo }

func privateKey(kind, cargoNo string, no int) string {
	return fmt.Sprintf("%s_%s_%03d", kind, cargoNo, no)
}

const (
	termsProposal = "TRP"
	termsRecord   = "TRM"
	entryProposal = "SEP"
	entryRecord   = "SET"
)

// parties finds the two sides and their collection, and checks that the
// caller is the commercial desk of one of them.
func (c *call) parties(cargoNo string) (k *Cargo, coll, other string, err error) {
	k, err = c.cargo(cargoNo)
	if err != nil {
		return
	}
	switch c.who.MSP {
	case k.Shipper:
		other = k.Consignee
	case k.Consignee:
		other = k.Shipper
	default:
		err = fmt.Errorf("%s is neither buyer nor seller of %s", c.who.MSP, cargoNo)
		return
	}
	if err = c.mustBe(roleCommercial, c.who.MSP); err != nil {
		return
	}
	coll = collectionBySeller[k.Shipper]
	return
}

func (c *call) status(cargoNo string) (*SettlementStatus, error) {
	st := &SettlementStatus{CargoNo: cargoNo, Recorded: []RecordedEntry{}}
	_, err := c.read(statusKey(cargoNo), st)
	if err == nil && st.Erased != nil {
		err = fmt.Errorf("the Commercial Terms of %s were erased on %s", cargoNo, st.Erased.At)
	}
	return st, err
}

func (c *call) readPrivate(coll, key string, v interface{}) error {
	b, err := c.stub.GetPrivateData(coll, key)
	if err != nil {
		return fmt.Errorf("this Node cannot read %s in %s", key, coll)
	}
	if b == nil {
		return fmt.Errorf("%s is not in %s", key, coll)
	}
	return json.Unmarshal(b, v)
}

func (c *call) writePrivate(coll, key string, v interface{}) error {
	b, err := json.Marshal(v)
	if err != nil {
		return err
	}
	return c.stub.PutPrivateData(coll, key, b)
}

func checkSalt(salt string) error {
	if !saltPattern.MatchString(salt) {
		return fmt.Errorf("salt must be at least 32 random bytes, in hexadecimal, new for every entry")
	}
	return nil
}

type termsInput struct {
	Price string `json:"priceUSDPerDryLTUnit"`
	Salt  string `json:"salt"`
}

func (c *call) termsInput() (Price, string, error) {
	var in termsInput
	if err := c.secret("terms", &in); err != nil {
		return 0, "", err
	}
	p, err := parseFixed(in.Price, 4)
	if err != nil || p <= 0 {
		return 0, "", fmt.Errorf("the price must be more than zero, with at most four decimal places")
	}
	return Price(p), in.Salt, checkSalt(in.Salt)
}

// proposeTerms states the price for one side. A later proposal, once agreed,
// replaces the price in effect; the earlier one stays until erasure.
func proposeTerms(c *call) ([]byte, error) {
	k, coll, _, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if st.Settled {
		return nil, fmt.Errorf("%s is finally settled", k.CargoNo)
	}
	price, salt, err := c.termsInput()
	if err != nil {
		return nil, err
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	st.TermsProposed++
	if err := c.writePrivate(coll, privateKey(termsProposal, k.CargoNo, st.TermsProposed),
		&privateTerms{CargoNo: k.CargoNo, Version: st.TermsProposed, PriceUSD: price, ProposedBy: s, Salt: salt}); err != nil {
		return nil, err
	}
	return []byte(strconv.Itoa(st.TermsProposed)), c.writePointer(statusKey(k.CargoNo), st)
}

// agreeTerms needs the other side to state the same price itself.
func agreeTerms(c *call) ([]byte, error) {
	k, coll, other, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if strconv.Itoa(st.TermsProposed) != c.arg(1) || st.TermsProposed == st.TermsAgreed || st.Settled {
		return nil, fmt.Errorf("terms version %s is not open; the latest is %d", c.arg(1), st.TermsProposed)
	}
	var t privateTerms
	if err := c.readPrivate(coll, privateKey(termsProposal, k.CargoNo, st.TermsProposed), &t); err != nil {
		return nil, err
	}
	if t.ProposedBy.By.MSP != other {
		return nil, fmt.Errorf("the other side must agree the terms")
	}
	price, salt, err := c.termsInput()
	if err != nil {
		return nil, err
	}
	if price != t.PriceUSD {
		return nil, fmt.Errorf("the price given is not the price proposed")
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	t.AgreedBy, t.Salt = &s, salt
	if err := c.writePrivate(coll, privateKey(termsRecord, k.CargoNo, t.Version), &t); err != nil {
		return nil, err
	}
	st.TermsAgreed = t.Version
	return nil, c.writePointer(statusKey(k.CargoNo), st)
}

type entryInput struct {
	Amount string `json:"amountUSD"`
	Salt   string `json:"salt"`
}

func (c *call) entryInput() (Dollars, string, error) {
	var in entryInput
	if err := c.secret("settlement", &in); err != nil {
		return 0, "", err
	}
	a, err := parseFixed(in.Amount, 2)
	if err != nil {
		return 0, "", fmt.Errorf("the amount must be in dollars with at most two decimal places")
	}
	return Dollars(a), in.Salt, checkSalt(in.Salt)
}

// compute works out an entry from the records in effect now. A provisional
// amount is whatever the two sides agree, so amount is taken as given.
func (c *call) compute(k *Cargo, coll, kind string, amount Dollars, st *SettlementStatus) (*privateEntry, error) {
	b, err := c.bill(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if st.TermsAgreed == 0 {
		return nil, fmt.Errorf("the terms of %s are not agreed", k.CargoNo)
	}
	e := &privateEntry{CargoNo: k.CargoNo, Kind: kind, BillVersion: b.Version, TermsVersion: st.TermsAgreed}
	if kind == kindProvisional {
		if st.Settled || len(st.Recorded) > 0 {
			return nil, fmt.Errorf("a provisional amount comes first and once")
		}
		if amount <= 0 {
			return nil, fmt.Errorf("a provisional amount must be more than zero")
		}
		e.AmountUSD, e.PayableUSD = amount, amount
		return e, nil
	}
	a, err := c.assayInEffect(k.CargoNo)
	if err != nil {
		return nil, err
	}
	var t privateTerms
	if err := c.readPrivate(coll, privateKey(termsRecord, k.CargoNo, st.TermsAgreed), &t); err != nil {
		return nil, err
	}
	e.CertificateNo = a.CertificateNo
	e.PayableUSD = amountPayable(b.WeightLT, a.MoisturePct, a.IronPctDry, t.PriceUSD)
	switch kind {
	case kindFinal:
		if st.Settled {
			return nil, fmt.Errorf("%s is finally settled; record an adjustment", k.CargoNo)
		}
		e.AmountUSD = e.PayableUSD
	case kindAdjustment:
		if !st.Settled {
			return nil, fmt.Errorf("%s is not yet finally settled", k.CargoNo)
		}
		last := st.Recorded[len(st.Recorded)-1]
		if last.CertificateNo == a.CertificateNo && last.BillVersion == b.Version {
			return nil, fmt.Errorf("nothing has been corrected since entry %d", last.EntryNo)
		}
		var prev privateEntry
		if err := c.readPrivate(coll, privateKey(entryRecord, k.CargoNo, last.EntryNo), &prev); err != nil {
			return nil, err
		}
		// Article 9.2: what is recorded stands; only the difference is added.
		e.AmountUSD = e.PayableUSD - prev.PayableUSD
	default:
		return nil, fmt.Errorf("kind must be %s, %s or %s", kindProvisional, kindFinal, kindAdjustment)
	}
	return e, nil
}

// proposeSettlement states the amount for one side. For a final amount or an
// adjustment the caller's figure must equal the one this function works out.
func proposeSettlement(c *call) ([]byte, error) {
	k, coll, _, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	amount, salt, err := c.entryInput()
	if err != nil {
		return nil, err
	}
	e, err := c.compute(k, coll, c.arg(1), amount, st)
	if err != nil {
		return nil, err
	}
	if e.AmountUSD != amount {
		return nil, fmt.Errorf("the amount given does not follow from Article 9; check weight, certificate and price")
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	st.EntriesProposed++
	e.EntryNo, e.ProposedBy, e.Salt = st.EntriesProposed, s, salt
	if err := c.writePrivate(coll, privateKey(entryProposal, k.CargoNo, e.EntryNo), e); err != nil {
		return nil, err
	}
	return []byte(strconv.Itoa(e.EntryNo)), c.writePointer(statusKey(k.CargoNo), st)
}

// agreeSettlement records the entry. It works the figure out again: if a
// certificate or a bill was corrected in between, the proposal falls.
func agreeSettlement(c *call) ([]byte, error) {
	k, coll, other, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	n := st.EntriesProposed
	if strconv.Itoa(n) != c.arg(1) || (len(st.Recorded) > 0 && st.Recorded[len(st.Recorded)-1].EntryNo == n) {
		return nil, fmt.Errorf("entry %s is not open; the latest proposed is %d", c.arg(1), n)
	}
	var p privateEntry
	if err := c.readPrivate(coll, privateKey(entryProposal, k.CargoNo, n), &p); err != nil {
		return nil, err
	}
	if p.ProposedBy.By.MSP != other {
		return nil, fmt.Errorf("the other side must agree the amount")
	}
	amount, salt, err := c.entryInput()
	if err != nil {
		return nil, err
	}
	if amount != p.AmountUSD {
		return nil, fmt.Errorf("the amount given is not the amount proposed")
	}
	e, err := c.compute(k, coll, p.Kind, amount, st)
	if err != nil {
		return nil, err
	}
	if e.AmountUSD != p.AmountUSD || e.CertificateNo != p.CertificateNo || e.BillVersion != p.BillVersion || e.TermsVersion != p.TermsVersion {
		return nil, fmt.Errorf("the bill, certificate or terms changed after the proposal; propose again")
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	p.AgreedBy, p.Salt = &s, salt
	if err := c.writePrivate(coll, privateKey(entryRecord, k.CargoNo, n), &p); err != nil {
		return nil, err
	}
	st.Recorded = append(st.Recorded, RecordedEntry{n, p.Kind, p.CertificateNo, p.BillVersion, p.ProposedBy, s})
	if p.Kind == kindFinal {
		st.Settled, st.FinalAt = true, s.At
	}
	return nil, c.writePointer(statusKey(k.CargoNo), st)
}

// openDispute suspends erasure (Article 7.3) until the side that gave notice
// closes it.
func openDispute(c *call) ([]byte, error) {
	k, _, _, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := need(c.arg(1), "the reference of the written notice"); err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if st.DisputeOpen {
		return nil, fmt.Errorf("a dispute notice by %s is open on %s", st.DisputeBy, k.CargoNo)
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	st.DisputeOpen, st.DisputeBy = true, c.who.MSP
	st.Disputes = append(st.Disputes, DisputeHistory{NoticeRef: c.arg(1), Opened: s})
	return nil, c.writePointer(statusKey(k.CargoNo), st)
}

func closeDispute(c *call) ([]byte, error) {
	k, _, _, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	if err := need(c.arg(1), "the reference of the document that closes the dispute"); err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if !st.DisputeOpen || st.DisputeBy != c.who.MSP {
		return nil, fmt.Errorf("%s has no open dispute notice on %s", c.who.MSP, k.CargoNo)
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	d := &st.Disputes[len(st.Disputes)-1]
	d.ClosingRef, d.Closed = c.arg(1), &s
	st.DisputeOpen, st.DisputeBy = false, ""
	return nil, c.writePointer(statusKey(k.CargoNo), st)
}

// eraseCommercialTerms purges every private document of a cargo from every
// Node of the collection. It counts days, not blocks: blockToLive is 0 in
// collections_config.json because the number of blocks in a day runs from
// about fifty to more than twelve thousand. Nothing erases itself; someone
// must submit this between day 120 and day 180. See erasureCalendar.
func eraseCommercialTerms(c *call) ([]byte, error) {
	k, coll, _, err := c.parties(c.arg(0))
	if err != nil {
		return nil, err
	}
	st, err := c.status(k.CargoNo)
	if err != nil {
		return nil, err
	}
	if !st.Settled {
		return nil, fmt.Errorf("%s is not finally settled", k.CargoNo)
	}
	if st.DisputeOpen {
		return nil, fmt.Errorf("a dispute notice by %s suspends erasure", st.DisputeBy)
	}
	final, err := time.Parse(time.RFC3339, st.FinalAt)
	if err != nil {
		return nil, err
	}
	stated, node, err := c.checkedTime()
	if err != nil {
		return nil, err
	}
	if !atOrAfter(stated, node, final.Add(minRetention)) {
		return nil, fmt.Errorf("the terms of %s must stay readable until %s", k.CargoNo, final.Add(minRetention).Format(time.RFC3339))
	}
	s, err := c.stamp()
	if err != nil {
		return nil, err
	}
	var keys []string
	for v := 1; v <= st.TermsProposed; v++ {
		keys = append(keys, privateKey(termsProposal, k.CargoNo, v), privateKey(termsRecord, k.CargoNo, v))
	}
	for n := 1; n <= st.EntriesProposed; n++ {
		keys = append(keys, privateKey(entryProposal, k.CargoNo, n), privateKey(entryRecord, k.CargoNo, n))
	}
	for _, key := range keys {
		if err := c.stub.PurgePrivateData(coll, key); err != nil {
			return nil, fmt.Errorf("cannot purge %s: %w", key, err)
		}
	}
	st.Erased = &s
	return nil, c.writePointer(statusKey(k.CargoNo), st)
}
