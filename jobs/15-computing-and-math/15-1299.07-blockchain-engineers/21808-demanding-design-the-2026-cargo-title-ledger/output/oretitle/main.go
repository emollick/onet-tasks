// Command oretitle is the LakeTitle 2026 chaincode for Hyperledger Fabric 2.5.
package main

import (
	"fmt"
	"os"
	"sort"
	"strings"

	"github.com/hyperledger/fabric-chaincode-go/shim"
	"github.com/hyperledger/fabric-protos-go/peer"
)

// OreTitle implements shim.Chaincode.
type OreTitle struct{}

type function struct {
	params string // names of the arguments, space separated
	run    func(*call) ([]byte, error)
}

var functions map[string]function

func init() {
	functions = map[string]function{
		// Stockpile and scales
		"openStockpile":  {"pileId balanceLT asOf basis", openStockpile},
		"openScale":      {"scaleId direction pileId firstTicketNo", openScale},
		"stateStockpile": {"pileId scaleId throughTicketNo", stateStockpile},
		// Nomination and loading
		"acceptNomination":    {"cargoNo pileId vessel consignee nominatedLT", acceptNomination},
		"withdrawNomination":  {"cargoNo reason", withdrawNomination},
		"openLoading":         {"cargoNo", openLoading},
		"closeLoading":        {"cargoNo runs", closeLoading},
		"correctLoadingClose": {"cargoNo runs reason", correctLoadingClose},
		// Tickets
		"postTicket":    {"scaleId ticketNo reference grossLT terminalTime", postTicket},
		"correctTicket": {"scaleId ticketNo reference grossLT orderedBy reason", correctTicket},
		// Bill of lading
		"issueBill":   {"cargoNo", issueBill},
		"correctBill": {"cargoNo reason", correctBill},
		// Release
		"giveRelease":     {"cargoNo mostLT lapse", giveRelease},
		"withdrawRelease": {"cargoNo reason", withdrawRelease},
		"recordLapse":     {"cargoNo", recordLapse},
		// Title
		"offerTitle":         {"cargoNo to", offerTitle},
		"withdrawTitleOffer": {"cargoNo offerNo", withdrawTitleOffer},
		"acceptTitle":        {"cargoNo offerNo", acceptTitle},
		// Assay
		"recordAssay":  {"cargoNo certificateNo moisturePct ironPct", recordAssay},
		"correctAssay": {"cargoNo certificateNo replaces moisturePct ironPct reason", correctAssay},
		// Commercial Terms, settlement, erasure. Figures go in the transient field.
		"proposeTerms":         {"cargoNo", proposeTerms},
		"agreeTerms":           {"cargoNo version", agreeTerms},
		"proposeSettlement":    {"cargoNo kind", proposeSettlement},
		"agreeSettlement":      {"cargoNo entryNo", agreeSettlement},
		"openDispute":          {"cargoNo noticeRef", openDispute},
		"closeDispute":         {"cargoNo closingRef", closeDispute},
		"eraseCommercialTerms": {"cargoNo", eraseCommercialTerms},
		// Reading. Evaluate these; do not submit them.
		"readCargo":            {"cargoNo", readCargo},
		"readStockpile":        {"pileId", readStockpile},
		"readTicket":           {"scaleId ticketNo", readTicket},
		"loadingProgress":      {"cargoNo", loadingProgress},
		"dischargeTotal":       {"cargoNo", dischargeTotal},
		"missingTickets":       {"scaleId fromTicketNo toTicketNo", missingTickets},
		"readSettlementStatus": {"cargoNo", readSettlementStatus},
		"erasureCalendar":      {"", erasureCalendar},
		"readCommercialTerms":  {"cargoNo", readCommercialTerms},
	}
}

// Init records nothing. The season starts with openStockpile and openScale.
func (OreTitle) Init(shim.ChaincodeStubInterface) peer.Response { return shim.Success(nil) }

// Invoke finds the function, checks the number of arguments and runs it.
func (OreTitle) Invoke(stub shim.ChaincodeStubInterface) peer.Response {
	name, args := stub.GetFunctionAndParameters()
	f, ok := functions[name]
	if !ok {
		names := make([]string, 0, len(functions))
		for n := range functions {
			names = append(names, n)
		}
		sort.Strings(names)
		return shim.Error(fmt.Sprintf("no function %q; there are: %s", name, strings.Join(names, ", ")))
	}
	if want := strings.Fields(f.params); len(args) != len(want) {
		return shim.Error(fmt.Sprintf("%s takes %d arguments (%s); got %d", name, len(want), f.params, len(args)))
	}
	who, err := identify(stub)
	if err != nil {
		return shim.Error(err.Error())
	}
	c := &call{stub: stub, who: who, args: args}
	if err := c.mustEnrol(); err != nil {
		return shim.Error(name + ": " + err.Error())
	}
	out, err := f.run(c)
	if err != nil {
		return shim.Error(name + ": " + err.Error())
	}
	return shim.Success(out)
}

func main() {
	if err := shim.Start(OreTitle{}); err != nil {
		fmt.Fprintf(os.Stderr, "oretitle did not start: %v\n", err)
		os.Exit(1)
	}
}
