package main

// Season constants. Everything in this file is one of the "Rules" of
// Article 1.9: it is compiled into the package each Member approves, and it
// changes only by a new chaincode definition (Article 5.1).

import (
	"regexp"
	"time"
)

const season = "2026"

const (
	erieview      = "ErieviewMSP"
	vermilion     = "VermilionMSP"
	oldRiver      = "OldRiverMSP"
	huronLine     = "HuronLineMSP"
	superiorAssay = "SuperiorAssayMSP"
	lakesBank     = "LakesBankMSP"
	nipigon       = "NipigonMSP"
)

// erieviewGroup is one Member under Article 2.3: Erieview controls the other
// three. A change of control (Article 2.2) means a change here, in
// configtx.yaml and in collections_config.json, approved under Article 5.1.
var erieviewGroup = []string{erieview, vermilion, oldRiver, huronLine}

// Schedule A.
var members = map[string]bool{
	erieview: true, vermilion: true, oldRiver: true, huronLine: true,
	superiorAssay: true, lakesBank: true, nipigon: true,
}

// creditParties are the shippers whose cargoes are Encumbered (Article 1.6).
var creditParties = map[string]bool{vermilion: true}

// Schedule B, certificate attribute lt.role.
const (
	roleAttribute  = "lt.role"
	roleLoadmaster = "loadmaster"
	roleMaster     = "master"
	roleTitleDesk  = "titledesk"
	roleCollateral = "collateral"
	roleChemist    = "chemist"
	roleCommercial = "commercial"
	roleScale      = "scale"
)

// Collections, by seller. The buyer is Erieview in both.
const (
	collVermilion = "collTermsVermilionErieview"
	collNipigon   = "collTermsNipigonErieview"
)

var collectionBySeller = map[string]string{
	vermilion: collVermilion,
	nipigon:   collNipigon,
}

// pileFloors holds the pledged floor of Article 8.1, in tenths of a long ton.
// A stockpile that is not listed has no floor.
var pileFloors = map[string]Tons{"PILE_LMD-1": 3100000}

// tolerancePct is the loading tolerance either way on a nomination.
const tolerancePct = 5

const (
	// maxClockSkew is the most by which the time stated in a transaction may
	// differ from the clock of a Node that checks it.
	maxClockSkew = 5 * time.Minute

	// closingBand is the last stretch before a Release lapses. In it no title
	// passes, and the lapse may be recorded. Once the lapse is recorded, a
	// transfer that was checked earlier and held back can no longer be
	// committed, because it read the earlier version of the Release.
	closingBand = 15 * time.Minute

	// minRetention is the 120 days of Article 7.3 for which Commercial Terms
	// must stay readable; maxRetention is the 180 days by which they must go.
	minRetention = 120 * 24 * time.Hour
	maxRetention = 180 * 24 * time.Hour
)

var (
	cargoPattern = regexp.MustCompile(`^[A-Z]{2}-` + season + `-[0-9]{4}$`)
	pilePattern  = regexp.MustCompile(`^PILE_[A-Z0-9-]{3,20}$`)
	scalePattern = regexp.MustCompile(`^[A-Z0-9-]{3,20}$`)
	certPattern  = regexp.MustCompile(`^SA-[0-9]{2}-[0-9]{4}[A-Z]?$`)
	saltPattern  = regexp.MustCompile(`^[0-9a-fA-F]{64,128}$`)
)
