package main

import (
	"encoding/csv"
	"fmt"
	"os"
	"sort"
	"strconv"
	"strings"
	"testing"
	"time"
)

// TestReplayAugust14 sends every ticket transaction of August 14, 2025 through
// the 2026 postTicket, checked at its client time and committed in its block
// order. Run it with the path of the extract:
//
//	LAKETITLE_EXTRACT=/path/ticket_tx_extract_20250814.csv go test -run Replay -v
func TestReplayAugust14(t *testing.T) {
	path := os.Getenv("LAKETITLE_EXTRACT")
	if path == "" {
		t.Skip("LAKETITLE_EXTRACT is not set")
	}
	f, err := os.Open(path)
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	rows, err := csv.NewReader(f).ReadAll()
	if err != nil {
		t.Fatal(err)
	}
	rows = rows[1:]

	l := newLedger(t)
	l.ok(twoNodes, loadVTC, "openStockpile", "PILE_LMD-1", "600000", et(l, 0), "test")
	l.ok(twoNodes, loadNPP, "openStockpile", "PILE_TBY-1", "200000", et(l, 0), "test")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-S1", dirLoad, "", "48211")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-S2", dirLoad, "", "51907")
	l.ok(twoNodes, scaleVTC, "openScale", "LMD-RD", dirRail, "PILE_LMD-1", "20418")
	l.ok(twoNodes, scaleNPP, "openScale", "TBY-S1", dirLoad, "", "1")
	l.ok(twoNodes, scaleORD, "openScale", "ORD-S1", dirDischarge, "", "33090")
	cargo := map[string]string{"LM-2025-0147": lm1, "LM-2025-0148": lm2, "NP-2025-0052": np1, "": "rail"}
	for _, c := range []string{lm1, lm2} {
		l.ok(twoNodes, loadVTC, "acceptNomination", c, "PILE_LMD-1", "M/V Test", erieview, "58000")
		l.ok(twoNodes, loadVTC, "openLoading", c)
	}
	l.ok(twoNodes, loadNPP, "acceptNomination", np1, "PILE_TBY-1", "M/V Test", erieview, "100")
	l.ok(twoNodes, loadNPP, "openLoading", np1)
	l.post(scaleNPP, "TBY-S1", 1, np1, "100")
	l.ok(twoNodes, loadNPP, "closeLoading", np1, run("TBY-S1", 1, 1))

	type step struct {
		at     time.Time
		commit bool
		row    int
	}
	var steps []step
	for i, r := range rows {
		client, err1 := time.Parse(time.RFC3339, r[3])
		block, err2 := time.Parse(time.RFC3339, r[4])
		if err1 != nil || err2 != nil {
			t.Fatal(err1, err2)
		}
		steps = append(steps, step{client, false, i}, step{block, true, i})
	}
	sort.SliceStable(steps, func(i, j int) bool {
		if steps[i].at.Equal(steps[j].at) && steps[i].commit && steps[j].commit {
			return steps[i].row < steps[j].row
		}
		return steps[i].at.Before(steps[j].at)
	})
	pending, codes, sent := map[int]*entry{}, map[string]int{}, map[string]bool{}
	for _, s := range steps {
		r := rows[s.row]
		if !s.commit {
			who := scaleVTC
			if r[10] == oldRiver {
				who = scaleORD
			}
			pending[s.row] = l.checkWith(who, nil, s.at, "postTicket", r[7], r[8], cargo[r[6]], r[9], s.at.Format(time.RFC3339))
			sent[r[7]+" "+r[8]] = true
			continue
		}
		e := pending[s.row]
		code := l.commit(e, twoNodes...)
		codes[code]++
		// A conflict can only be a second copy of a ticket already recorded.
		if no, _ := strconv.ParseInt(r[8], 10, 64); l.state[ticketKey(r[7], no, 1)].value == nil {
			t.Fatalf("ticket %s on %s was sent and is not recorded", r[8], r[7])
		}
	}
	t.Logf("%d transactions, %d different tickets: %v", len(rows), len(sent), codes)
	for _, c := range [][2]string{{lm1, "loadingProgress"}, {lm2, "loadingProgress"}, {np1, "dischargeTotal"}} {
		t.Logf("%s %s: %s", c[0], c[1], l.check(master, c[1], c[0]).out)
	}

	refusal := l.check(loadVTC, "closeLoading", lm1, run("LMD-S1", 48211, 50541))
	refusal.refused("2 ticket(s) not accounted for: LMD-S1 48823, LMD-S1 49955")
	t.Log(refusal.err)
	// The two that never reached the ledger come to 50.2 LT on the tape. The
	// split between them here is invented; their sum is not.
	l.post(scaleVTC, "LMD-S1", 48823, lm1, "25.1")
	l.post(scaleVTC, "LMD-S1", 49955, lm1, "25.1")
	out := string(l.ok(twoNodes, loadVTC, "closeLoading", lm1, run("LMD-S1", 48211, 50541)))
	t.Log(out)
	if !strings.Contains(out, `"ticketCount":2331,"totalLT":"58274.8"`) {
		t.Fatal("the close does not agree with the paper tape")
	}
	l.ok(twoNodes, loadVTC, "acceptNomination", "LM-2026-0003", "PILE_LMD-1", "M/V Test", erieview, "100")
	fmt.Fprintln(os.Stderr, string(l.state["PILE_LMD-1"].value))
}
