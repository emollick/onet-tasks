package main

// Fixed-point quantities. No floating point is used anywhere in this package:
// two Nodes must reach the same bytes, and Article 9.1 rounds once.

import (
	"encoding/json"
	"fmt"
	"math/big"
	"strings"
)

type (
	Tons    int64 // tenths of a long ton
	Percent int64 // hundredths of one percent
	Price   int64 // ten-thousandths of a dollar, per dry long ton unit
	Dollars int64 // cents
)

// parseFixed reads a plain decimal with at most places digits after the point.
func parseFixed(s string, places int) (int64, error) {
	bad := fmt.Errorf("%q is not a number with at most %d decimal places", s, places)
	t, neg := s, false
	if strings.HasPrefix(t, "-") {
		t, neg = t[1:], true
	}
	whole, frac := t, ""
	if i := strings.IndexByte(t, '.'); i >= 0 {
		whole, frac = t[:i], t[i+1:]
		if frac == "" {
			return 0, bad
		}
	}
	if whole == "" || len(frac) > places || len(whole) > 12 {
		return 0, bad
	}
	var v int64
	for _, r := range whole + frac + strings.Repeat("0", places-len(frac)) {
		if r < '0' || r > '9' {
			return 0, bad
		}
		v = v*10 + int64(r-'0')
	}
	if neg {
		v = -v
	}
	return v, nil
}

func formatFixed(v int64, places int) string {
	sign := ""
	if v < 0 {
		sign, v = "-", -v
	}
	d := fmt.Sprintf("%0*d", places+1, v)
	return sign + d[:len(d)-places] + "." + d[len(d)-places:]
}

func unquoteFixed(b []byte, places int) (int64, error) {
	var s string
	if err := json.Unmarshal(b, &s); err != nil {
		return 0, err
	}
	return parseFixed(s, places)
}

func (v Tons) String() string    { return formatFixed(int64(v), 1) }
func (v Percent) String() string { return formatFixed(int64(v), 2) }
func (v Price) String() string   { return formatFixed(int64(v), 4) }
func (v Dollars) String() string { return formatFixed(int64(v), 2) }

func (v Tons) MarshalJSON() ([]byte, error)    { return json.Marshal(v.String()) }
func (v Percent) MarshalJSON() ([]byte, error) { return json.Marshal(v.String()) }
func (v Price) MarshalJSON() ([]byte, error)   { return json.Marshal(v.String()) }
func (v Dollars) MarshalJSON() ([]byte, error) { return json.Marshal(v.String()) }

func (v *Tons) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 1)
	*v = Tons(n)
	return err
}

func (v *Percent) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 2)
	*v = Percent(n)
	return err
}

func (v *Price) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 4)
	*v = Price(n)
	return err
}

func (v *Dollars) UnmarshalJSON(b []byte) error {
	n, err := unquoteFixed(b, 2)
	*v = Dollars(n)
	return err
}

func parseTons(s string) (Tons, error) {
	n, err := parseFixed(s, 1)
	if err == nil && n <= 0 {
		err = fmt.Errorf("weight must be more than zero, got %s", s)
	}
	return Tons(n), err
}

// amountPayable is Article 9.1: wet long tons, times one less the moisture
// fraction, times percent iron in the dry pellets, times dollars per dry long
// ton unit, rounded half up to the cent once, at the end.
func amountPayable(wet Tons, moisture, iron Percent, price Price) Dollars {
	x := big.NewInt(int64(wet))                 // x 10
	x.Mul(x, big.NewInt(10000-int64(moisture))) // x 10^4
	x.Mul(x, big.NewInt(int64(iron)))           // x 10^2
	x.Mul(x, big.NewInt(int64(price)))          // x 10^4
	// x is dollars times 10^11, so cents times 10^9.
	x.Add(x, big.NewInt(500000000))
	x.Quo(x, big.NewInt(1000000000))
	return Dollars(x.Int64())
}
