package main

import (
	"encoding/json"
	"fmt"
	"strings"
	"testing"
	"time"
)

// All names, prices and tonnages below are invented for the tests.

func person(mspID, role string) Signer {
	return Signer{MSP: mspID, Name: role, Serial: "01", Role: role}
}

var (
	loadVTC    = person(vermilion, roleLoadmaster)
	loadNPP    = person(nipigon, roleLoadmaster)
	scaleVTC   = person(vermilion, roleScale)
	scaleNPP   = person(nipigon, roleScale)
	scaleORD   = person(oldRiver, roleScale)
	master     = person(huronLine, roleMaster)
	deskVTC    = person(vermilion, roleTitleDesk)
	deskESC    = person(erieview, roleTitleDesk)
	deskNPP    = person(nipigon, roleTitleDesk)
	officer    = person(lakesBank, roleCollateral)
	chemist    = person(superiorAssay, roleChemist)
	sellerVTC  = person(vermilion, roleCommercial)
	sellerNPP  = person(nipigon, roleCommercial)
	buyer      = person(erieview, roleCommercial)
	twoNodes   = []string{erieview, superiorAssay}
	bankNodes  = []string{superiorAssay, lakesBank}
	npCoNodes  = []string{erieview, nipigon}
	vtcCoNodes = []string{erieview, lakesBank}
)

const (
	lm1 = "LM-2026-0001"
	lm2 = "LM-2026-0002"
	np1 = "NP-2026-0001"
)

func et(l *ledger, d time.Duration) string { return l.clock.Add(d).Format(time.RFC3339) }

func season26(t *testing.T) *ledger {
	l := newLedger(t)
	l.ok(twoNodes, loadVTC, "openStockpile", "PILE_LMD-1", "440000", et(l, 0), "survey")
	l.ok(twoNodes, loadNPP, "openStockpile", "PILE_TBY-1", "200000", et(l, 0), "survey")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-S1", dirLoad, "", "1")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-RD", dirRail, "PILE_LMD-1", "1")
	l.ok(twoNodes, scaleNPP, "openScale", "TBY-S1", dirLoad, "", "1")
	l.ok(twoNodes, scaleORD, "openScale", "ORD-S1", dirDischarge, "", "1")
	return l
}

func (l *ledger) post(who Signer, scale string, no int, ref, lt string) string {
	return string(l.ok(twoNodes, who, "postTicket", scale, fmt.Sprint(no), ref, lt, et(l, 0)))
}

func run(scale string, first, last int) string {
	return fmt.Sprintf(`[{"scaleId":%q,"firstTicketNo":%d,"lastTicketNo":%d}]`, scale, first, last)
}

// bill takes a cargo as far as an issued bill of 100.4 LT in four tickets.
func (l *ledger) issued(cargoNo string) {
	load, scale, who, pile := loadVTC, "LMD-S1", scaleVTC, "PILE_LMD-1"
	if cargoNo == np1 {
		load, scale, who, pile = loadNPP, "TBY-S1", scaleNPP, "PILE_TBY-1"
	}
	l.ok(twoNodes, load, "acceptNomination", cargoNo, pile, "M/V Test", erieview, "100")
	l.ok(twoNodes, load, "openLoading", cargoNo)
	for i := 1; i <= 4; i++ {
		l.post(who, scale, i, cargoNo, "25.1")
	}
	l.ok(twoNodes, load, "closeLoading", cargoNo, run(scale, 1, 4))
	l.ok(twoNodes, master, "issueBill", cargoNo)
}

func (l *ledger) holder(cargoNo string) string {
	var b Bill
	l.load(billKey(cargoNo), &b)
	return b.Holder
}

// Case 1: tickets neither lost nor doubled.
func TestTickets(t *testing.T) {
	l := season26(t)
	l.ok(twoNodes, loadVTC, "acceptNomination", lm1, "PILE_LMD-1", "M/V Test", erieview, "100")
	l.ok(twoNodes, loadVTC, "openLoading", lm1)

	// Two belts' worth of tickets checked against the same state both commit.
	a := l.check(scaleVTC, "postTicket", "LMD-S1", "1", lm1, "25.0", et(l, 0))
	b := l.check(scaleVTC, "postTicket", "LMD-S1", "2", lm1, "25.2", et(l, 0))
	r := l.check(scaleVTC, "postTicket", "LMD-RD", "1", "RR-1", "85.0", et(l, 0))
	for _, e := range []*entry{a, b, r} {
		l.want(l.commit(e, twoNodes...), valid, "ticket")
	}
	// Sent again after silence: one copy in flight, then one after it landed.
	c1 := l.check(scaleVTC, "postTicket", "LMD-S1", "3", lm1, "25.1", et(l, 0))
	c2 := l.check(scaleVTC, "postTicket", "LMD-S1", "3", lm1, "25.1", et(l, 0))
	l.want(l.commit(c1, twoNodes...), valid, "first copy")
	l.want(l.commit(c2, twoNodes...), mvccConflict, "second copy")
	if got := l.post(scaleVTC, "LMD-S1", 3, lm1, "25.1"); !strings.Contains(got, "already recorded") {
		t.Fatal(got)
	}
	l.check(scaleVTC, "postTicket", "LMD-S1", "3", lm1, "26.1", et(l, 0)).refused("use correctTicket")

	// Ticket 4 is missing; loading cannot close, and 5 is not the end.
	l.post(scaleVTC, "LMD-S1", 5, lm1, "25.3")
	l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 5)).refused("1 ticket(s) not accounted for: LMD-S1 4")
	l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 3)).refused("outside the run")
	l.check(master, "issueBill", lm1).refused("loading must be closed first")
	if got := string(l.check(loadVTC, "missingTickets", "LMD-S1", "1", "6").out); got != "[4,6]" {
		t.Fatal(got)
	}
	l.post(scaleVTC, "LMD-S1", 4, lm1, "25.4")
	// A ticket arriving between check and commit voids the close.
	closing := l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 5))
	l.post(scaleVTC, "LMD-S1", 6, lm1, "25.0")
	l.want(l.commit(closing, twoNodes...), phantom, "close overtaken by a ticket")
	l.ok(twoNodes, loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 6))

	var lc LoadingClose
	l.load(closeKey(lm1, 1), &lc)
	l.want(lc.TotalLT.String(), "151.0", "total")
	var p Stockpile
	l.load("PILE_LMD-1", &p)
	l.want(p.BalanceLT.String(), "439849.0", "balance after close")
	l.ok(twoNodes, person(lakesBank, "any"), "stateStockpile", "PILE_LMD-1", "LMD-RD", "1")
	l.load("PILE_LMD-1", &p)
	l.want(p.BalanceLT.String(), "439934.0", "balance after rail")

	// A seventh ticket turns up late: no bill until the close is corrected.
	l.post(scaleVTC, "LMD-S1", 7, lm1, "24.0")
	l.check(master, "issueBill", lm1).refused("outside the run")
	l.ok(twoNodes, loadVTC, "correctLoadingClose", lm1, run("LMD-S1", 1, 7), "last ticket posted late")
	l.ok(twoNodes, scaleVTC, "correctTicket", "LMD-S1", "7", lm1, "23.0", "J. Tester", "test")
	l.check(master, "issueBill", lm1).refused("the tickets now come to 174.0 LT")
	l.ok(twoNodes, scaleVTC, "correctTicket", "LMD-S1", "7", lm1, "24.0", "J. Tester", "test")
	l.ok(twoNodes, master, "issueBill", lm1)
	var b1 Bill
	l.load(billKey(lm1), &b1)
	l.want(b1.WeightLT.String(), "175.0", "bill")

	// A ticket keyed wrongly: the first record stays, the bill goes to version 2.
	l.ok(twoNodes, scaleVTC, "correctTicket", "LMD-S1", "2", lm1, "25.0", "J. Tester", "keyed 25.2; tape says 25.0")
	l.ok(twoNodes, loadVTC, "correctLoadingClose", lm1, run("LMD-S1", 1, 7), "ticket 2 corrected")
	l.ok(bankNodes, master, "correctBill", lm1, "close corrected")
	var f CargoFile
	if err := json.Unmarshal(l.check(master, "readCargo", lm1).out, &f); err != nil {
		t.Fatal(err)
	}
	if len(f.BillVersions) != 2 || f.BillVersions[0].WeightLT != 1750 || f.Bill.WeightLT != 1748 || len(f.CorrectedTickets) != 5 || len(f.LoadingCloses) != 3 {
		t.Fatalf("history is incomplete: %+v", f)
	}
}

func TestTwoBoatsOnOneScale(t *testing.T) {
	l := season26(t)
	for _, c := range []string{lm1, lm2} {
		l.ok(twoNodes, loadVTC, "acceptNomination", c, "PILE_LMD-1", "M/V Test", erieview, "100")
		l.ok(twoNodes, loadVTC, "openLoading", c)
	}
	for i, c := range []string{lm1, lm2, lm1, lm2} {
		l.post(scaleVTC, "LMD-S1", i+1, c, "25.0")
	}
	l.ok(twoNodes, loadVTC, "closeLoading", lm1, run("LMD-S1", 1, 3))
	l.check(loadVTC, "closeLoading", lm2, run("LMD-S1", 3, 4)).refused("outside the run")
	l.ok(twoNodes, loadVTC, "closeLoading", lm2, run("LMD-S1", 2, 4))
	// A loose end: 5 is never posted, and the next cargo begins at 6.
	l.ok(twoNodes, loadVTC, "acceptNomination", "LM-2026-0003", "PILE_LMD-1", "M/V Test", erieview, "100")
	l.ok(twoNodes, loadVTC, "openLoading", "LM-2026-0003")
	l.post(scaleVTC, "LMD-S1", 6, "LM-2026-0003", "25.0")
	l.check(loadVTC, "closeLoading", "LM-2026-0003", run("LMD-S1", 6, 6)).refused("LMD-S1 5")
}

func TestFloor(t *testing.T) {
	l := season26(t)
	accept := func(no, lt string) *entry {
		return l.check(loadVTC, "acceptNomination", no, "PILE_LMD-1", "M/V Test", erieview, lt)
	}
	// 440,000 less two at 60,900 leaves 318,200; checked together, one commits.
	l.want(l.commit(accept(lm1, "58000"), twoNodes...), valid, "first")
	a, b := accept(lm2, "58000"), accept("LM-2026-0003", "58000")
	l.want(l.commit(a, twoNodes...), valid, "second")
	l.want(l.commit(b, twoNodes...), mvccConflict, "third, checked before the second was recorded")
	accept("LM-2026-0003", "58000").refused("below the floor of 310000.0 LT")
	accept("LM-2026-0003", "7809.6").refused("below the floor")
	l.want(l.commit(accept("LM-2026-0003", "7809.5"), twoNodes...), valid, "exactly to the floor")
	l.ok(twoNodes, loadVTC, "withdrawNomination", lm2, "boat diverted")
	l.want(l.commit(accept("LM-2026-0004", "58000"), twoNodes...), valid, "after a withdrawal")
	l.check(loadNPP, "acceptNomination", "NP-2026-0009", "PILE_LMD-1", "M/V Test", erieview, "10").refused("needs lt.role=loadmaster enrolled by VermilionMSP")
}

// Case 2: an encumbered bill cannot move without a Release, in any order.
func TestNoReleaseNoTitle(t *testing.T) {
	l := season26(t)
	l.issued(lm1)
	l.ok(twoNodes, deskVTC, "offerTitle", lm1, erieview)
	l.check(deskESC, "acceptTitle", lm1, "1").refused("its Release is NONE")

	l.ok(bankNodes, officer, "giveRelease", lm1, "110", et(l, 240*time.Hour))
	// The transfer and a withdrawal fall in one block, withdrawal first.
	move := l.check(deskESC, "acceptTitle", lm1, "1")
	stop := l.check(officer, "withdrawRelease", lm1, "credit hold")
	l.want(l.commit(stop, bankNodes...), valid, "withdrawal")
	l.want(l.commit(move, bankNodes...), mvccConflict, "transfer behind the withdrawal")
	l.want(l.holder(lm1), vermilion, "holder")

	// A weight above the Release.
	l.ok(bankNodes, officer, "giveRelease", lm1, "100.3", et(l, 240*time.Hour))
	l.check(deskESC, "acceptTitle", lm1, "1").refused("covers at most 100.3 LT")
	l.ok(bankNodes, officer, "withdrawRelease", lm1, "weight")
	l.ok(bankNodes, officer, "giveRelease", lm1, "100.4", et(l, 240*time.Hour))
	l.ok(bankNodes, deskESC, "acceptTitle", lm1, "1")
	l.want(l.holder(lm1), erieview, "holder")
	l.check(officer, "giveRelease", lm1, "100.4", et(l, 240*time.Hour)).refused("used once")
	l.check(officer, "withdrawRelease", lm1, "late").refused("is USED")

	var f CargoFile
	if err := json.Unmarshal(l.check(officer, "readCargo", lm1).out, &f); err != nil {
		t.Fatal(err)
	}
	if len(f.ReleasesGiven) != 3 || len(f.ReleasesEnded) != 3 || f.Transfers[0].ReleaseNo != 3 || f.Bill.Encumbered {
		t.Fatalf("%+v", f)
	}
}

// Case 4: four organizations of one Member are one Member, and nobody but a
// collateral officer gives a Release.
func TestOneMemberAlone(t *testing.T) {
	l := season26(t)
	l.issued(lm1)
	for _, who := range []Signer{deskESC, person(erieview, "operator"), person(erieview, roleCollateral), person(lakesBank, "admin")} {
		l.check(who, "giveRelease", lm1, "110", et(l, 240*time.Hour)).refused("needs lt.role=collateral enrolled by LakesBankMSP")
	}
	l.ok(twoNodes, deskVTC, "offerTitle", lm1, erieview)
	give := l.check(officer, "giveRelease", lm1, "110", et(l, 240*time.Hour))
	l.want(l.commit(give, erieviewGroup...), policyFailure, "Release checked by the group only")
	l.want(l.commit(give, erieview, superiorAssay, nipigon), policyFailure, "Release checked by everyone but the Bank")
	l.want(l.commit(give, bankNodes...), valid, "Release")
	move := l.check(deskESC, "acceptTitle", lm1, "1")
	l.want(l.commit(move, erieviewGroup...), policyFailure, "title checked by the group only")
	l.want(l.commit(move, erieview, superiorAssay, nipigon), policyFailure, "title checked by everyone but the Bank")
	// The whole Erieview group may be down (Article 4.4).
	l.want(l.commit(move, lakesBank, superiorAssay), valid, "title")
	// The lien is gone; the next transfer needs two Members, not the Bank.
	l.ok(twoNodes, deskESC, "offerTitle", lm1, nipigon)
	l.ok([]string{nipigon, superiorAssay}, deskNPP, "acceptTitle", lm1, "2")
}

// Case 5: the stated time is tested, the lapse is tested, and a checked
// transfer cannot be held back until after the lapse.
func TestLapse(t *testing.T) {
	l := season26(t)
	l.issued(lm1)
	l.ok(bankNodes, officer, "giveRelease", lm1, "110", et(l, 48*time.Hour))
	l.ok(twoNodes, deskVTC, "offerTitle", lm1, erieview)
	start := l.clock

	l.clock = start.Add(82 * time.Hour) // the lapse was 34 hours ago
	slow := l.clock.Add(-(33*time.Hour + 34*time.Minute) - time.Hour)
	l.checkWith(deskESC, nil, slow, "acceptTitle", lm1, "1").refused("correct the terminal clock")
	l.check(deskESC, "acceptTitle", lm1, "1").refused("title does not pass after")

	l.clock = start.Add(48*time.Hour - closingBand - time.Minute)
	l.check(erieviewTimer, "recordLapse", lm1).refused("runs until")
	held := l.check(deskESC, "acceptTitle", lm1, "1") // good now, and kept back
	l.clock = start.Add(48*time.Hour - closingBand)
	l.check(deskESC, "acceptTitle", lm1, "1").refused("title does not pass after")
	l.ok(bankNodes, erieviewTimer, "recordLapse", lm1)
	l.want(l.commit(held, bankNodes...), mvccConflict, "transfer held back past the lapse")
	l.want(l.holder(lm1), vermilion, "holder")

	l.ok(bankNodes, officer, "giveRelease", lm1, "110", et(l, 48*time.Hour))
	l.ok(bankNodes, deskESC, "acceptTitle", lm1, "1")
}

var erieviewTimer = person(erieview, "timer")

func TestTitleNeedsBothDesks(t *testing.T) {
	l := season26(t)
	l.issued(np1)
	l.check(deskESC, "offerTitle", np1, erieview).refused("enrolled by NipigonMSP")
	l.check(sellerNPP, "offerTitle", np1, erieview).refused("needs lt.role=titledesk")
	l.ok(twoNodes, deskNPP, "offerTitle", np1, erieview)
	l.check(deskNPP, "acceptTitle", np1, "1").refused("enrolled by ErieviewMSP")
	l.ok(twoNodes, deskNPP, "withdrawTitleOffer", np1, "1")
	l.check(deskESC, "acceptTitle", np1, "1").refused("is not open")
	l.ok(twoNodes, deskNPP, "offerTitle", np1, erieview)
	l.check(deskESC, "acceptTitle", np1, "1").refused("is not open")
	// Not encumbered: any two Members will do, with Lakes Bank down.
	l.ok([]string{nipigon, superiorAssay}, deskESC, "acceptTitle", np1, "2")
	l.check(deskNPP, "offerTitle", np1, erieview).refused("enrolled by ErieviewMSP")
	l.check(scaleORD, "postTicket", "ORD-S1", "1", np1, "25.0", et(l, 0))
	l.post(scaleORD, "ORD-S1", 1, np1, "25.0")
	if got := string(l.check(master, "dischargeTotal", np1).out); !strings.Contains(got, `"totalLT":"25.0"`) {
		t.Fatal(got)
	}
}

func secretTerms(price string, n byte) map[string]string {
	return map[string]string{"terms": fmt.Sprintf(`{"priceUSDPerDryLTUnit":%q,"salt":%q}`, price, salt(n))}
}

func secretAmount(a string, n byte) map[string]string {
	return map[string]string{"settlement": fmt.Sprintf(`{"amountUSD":%q,"salt":%q}`, a, salt(n))}
}

func salt(n byte) string { return strings.Repeat(fmt.Sprintf("%02x", n), 32) }

// Case 3: the certificate is corrected after settlement.
func TestSettlementAndAdjustment(t *testing.T) {
	l := season26(t)
	l.issued(np1)
	coll := npCoNodes
	const price = "1.2345"
	l.checkWith(person(vermilion, roleCommercial), secretTerms(price, 1), l.clock, "proposeTerms", np1).refused("neither buyer nor seller")
	l.checkWith(person(lakesBank, roleCommercial), secretTerms(price, 1), l.clock, "proposeTerms", np1).refused("neither buyer nor seller")
	l.okWith(coll, sellerNPP, secretTerms(price, 1), "proposeTerms", np1)
	l.checkWith(sellerNPP, secretTerms(price, 2), l.clock, "agreeTerms", np1, "1").refused("the other side")
	l.checkWith(buyer, secretTerms("1.2346", 2), l.clock, "agreeTerms", np1, "1").refused("not the price proposed")
	l.okWith(coll, buyer, secretTerms(price, 2), "agreeTerms", np1, "1")

	l.okWith(coll, sellerNPP, secretAmount("7000.00", 3), "proposeSettlement", np1, kindProvisional)
	l.okWith(coll, buyer, secretAmount("7000.00", 4), "agreeSettlement", np1, "1")
	l.checkWith(sellerNPP, secretAmount("1.00", 5), l.clock, "proposeSettlement", np1, kindFinal).refused("no assay")

	l.ok(twoNodes, chemist, "recordAssay", np1, "SA-26-0001", "1.00", "65.00")
	l.check(chemist, "recordAssay", np1, "SA-26-0002", "2.00", "65.00").refused("use correctAssay")
	// 100.4 x 0.99 x 65.00 x 1.2345 = 7,975.85...
	first := amountPayable(1004, 100, 6500, 12345)
	l.checkWith(buyer, secretAmount("7975.84", 5), l.clock, "proposeSettlement", np1, kindFinal).refused("does not follow from Article 9")
	e := l.checkWith(buyer, secretAmount(first.String(), 5), l.clock, "proposeSettlement", np1, kindFinal)
	l.want(l.commit(e, erieview, superiorAssay), policyFailure, "settlement without the seller's Node")
	l.want(l.commit(e, coll...), valid, "final proposed")
	l.okWith(coll, sellerNPP, secretAmount(first.String(), 6), "agreeSettlement", np1, "2")
	l.checkWith(buyer, secretAmount("1.00", 7), l.clock, "proposeSettlement", np1, kindAdjustment).refused("nothing has been corrected")

	l.clock = l.clock.Add(7 * 24 * time.Hour)
	l.check(chemist, "correctAssay", np1, "SA-26-0001R", "SA-26-0009", "2.00", "65.00", "x").refused("is SA-26-0001, not SA-26-0009")
	l.ok(twoNodes, chemist, "correctAssay", np1, "SA-26-0001R", "SA-26-0001", "2.00", "65.00", "misread from the bench sheet")
	diff := amountPayable(1004, 200, 6500, 12345) - first
	l.okWith(coll, buyer, secretAmount(diff.String(), 7), "proposeSettlement", np1, kindAdjustment)
	l.okWith(coll, sellerNPP, secretAmount(diff.String(), 8), "agreeSettlement", np1, "3")

	var terms struct {
		Terms   []privateTerms `json:"terms"`
		Entries []privateEntry `json:"entries"`
	}
	if err := json.Unmarshal(l.check(buyer, "readCommercialTerms", np1).out, &terms); err != nil {
		t.Fatal(err)
	}
	if len(terms.Entries) != 3 || terms.Entries[1].AmountUSD != first || terms.Entries[2].AmountUSD != diff || diff >= 0 {
		t.Fatalf("%+v", terms.Entries)
	}
	l.check(person(lakesBank, roleCollateral), "readCommercialTerms", np1).refused("neither buyer nor seller")
	l.check(sellerVTC, "readCommercialTerms", np1).refused("neither buyer nor seller")

	// Nothing open to all Members holds the price or an amount.
	for _, s := range l.open {
		for _, figure := range []string{price, first.String(), strings.TrimPrefix(diff.String(), "-"), "7000.00"} {
			if strings.Contains(s, figure) {
				t.Fatalf("%s shows in %s", figure, s)
			}
		}
	}

	// Article 7.3.
	final := l.clock.Add(-7 * 24 * time.Hour)
	l.clock = final.Add(119 * 24 * time.Hour)
	l.check(buyer, "eraseCommercialTerms", np1).refused("must stay readable")
	l.ok(coll, sellerNPP, "openDispute", np1, "letter of July 14")
	l.clock = final.Add(150 * 24 * time.Hour)
	l.check(buyer, "eraseCommercialTerms", np1).refused("suspends erasure")
	l.check(buyer, "closeDispute", np1, "x").refused("no open dispute notice")
	l.ok(coll, sellerNPP, "closeDispute", np1, "settlement letter")
	if got := string(l.check(chemist, "erasureCalendar").out); !strings.Contains(got, np1) {
		t.Fatal(got)
	}
	l.ok(coll, buyer, "eraseCommercialTerms", np1)
	if len(l.private) != 0 {
		t.Fatalf("left behind: %v", l.private)
	}
	l.check(buyer, "readCommercialTerms", np1).refused("were erased")
}

func TestVermilionTermsNeedTheBank(t *testing.T) {
	l := season26(t)
	l.issued(lm1)
	e := l.checkWith(sellerVTC, secretTerms("1.0000", 1), l.clock, "proposeTerms", lm1)
	l.want(l.commit(e, erieview, vermilion), policyFailure, "buyer and seller are one Member")
	l.want(l.commit(e, vtcCoNodes...), valid, "with Lakes Bank")
	l.okWith(vtcCoNodes, buyer, secretTerms("1.0000", 2), "agreeTerms", lm1, "1")
	if l.check(officer, "readCommercialTerms", lm1).err != "" {
		t.Fatal("Lakes Bank must be able to read Vermilion terms")
	}
}

func TestInputs(t *testing.T) {
	l := season26(t)
	l.check(loadVTC, "noSuch").refused("no function")
	l.check(loadVTC, "openLoading").refused("takes 1 arguments (cargoNo)")
	l.check(person("OtherMSP", roleLoadmaster), "openLoading", lm1).refused("not a Member")
	l.check(loadVTC, "acceptNomination", "LM-2025-0001", "PILE_LMD-1", "V", erieview, "1").refused("not a 2026 cargo number")
	for _, bad := range []string{"", ".5", "1.", "1.25", "1e3", "+1", " 1", "0", "-1"} {
		if _, err := parseTons(bad); err == nil {
			t.Errorf("%q was taken as a weight", bad)
		}
	}
	for in, want := range map[string]string{"-0.05": "-0.05", "12": "12.00", "1234567.8": "1234567.80"} {
		n, err := parseFixed(in, 2)
		if err != nil || Dollars(n).String() != want {
			t.Errorf("%s: %s, %v", in, Dollars(n), err)
		}
	}
	// One rounding, half up: 0.1 LT, dry, 50.00%, at 0.0010 is half a cent.
	if got := amountPayable(1, 0, 5000, 10); got != 1 {
		t.Errorf("half a cent rounds to %s", got)
	}
}
