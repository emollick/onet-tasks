// Command go_check verifies the Flex Hours 1.0 vectors with the Go standard
// library only, as the chaincode will have to. It shares no code with the
// Python reference. It also times one full batch of 200 proofs.
//
//	go run main.go ../vectors/flexhours_v1.0_vectors.json ../vectors/pilot_18_proofs.json
package main

import (
	"crypto/elliptic"
	"crypto/sha512"
	"encoding/binary"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"math/big"
	"os"
	"strconv"
	"time"
)

const (
	nBits    = 25
	proofLen = 33 + 24*33 + 32 + 26*96
)

var (
	curve = elliptic.P256()
	q     = curve.Params().N
	p     = curve.Params().P
	hPt   pt
)

// pt is an affine point; (0,0) is infinity, as crypto/elliptic has it.
type pt struct{ x, y *big.Int }

func inf(a pt) bool { return a.x.Sign() == 0 && a.y.Sign() == 0 }
func add(a, b pt) pt {
	x, y := curve.Add(a.x, a.y, b.x, b.y)
	return pt{x, y}
}
func neg(a pt) pt {
	if inf(a) {
		return a
	}
	return pt{a.x, new(big.Int).Sub(p, a.y)}
}
func sub(a, b pt) pt { return add(a, neg(b)) }
func mul(k *big.Int, a pt) pt {
	x, y := curve.ScalarMult(a.x, a.y, new(big.Int).Mod(k, q).Bytes())
	return pt{x, y}
}
func base(k *big.Int) pt {
	x, y := curve.ScalarBaseMult(new(big.Int).Mod(k, q).Bytes())
	return pt{x, y}
}
func enc(a pt) []byte {
	if inf(a) {
		return make([]byte, 33)
	}
	return elliptic.MarshalCompressed(curve, a.x, a.y)
}
func dec(b []byte) (pt, error) {
	if len(b) != 33 {
		return pt{}, errors.New("E02")
	}
	x, y := elliptic.UnmarshalCompressed(curve, b)
	if x == nil {
		return pt{}, errors.New("E02")
	}
	return pt{x, y}, nil
}
func lp(b []byte) []byte { return append(binary.BigEndian.AppendUint16(nil, uint16(len(b))), b...) }
func hs(tag string, f ...[]byte) *big.Int {
	m := append(lp([]byte("FLEXHOURS-1.0")), lp([]byte(tag))...)
	for _, x := range f {
		m = append(m, lp(x)...)
	}
	d := sha512.Sum512(m)
	return new(big.Int).Mod(new(big.Int).SetBytes(d[:]), q)
}

func verifyCredit(ctx []string, cb, ca pt, proof []byte) (pt, error) {
	if len(proof) != proofLen {
		return pt{}, errors.New("E02")
	}
	c := make([]pt, nBits) // c[0] is X, then bit commitments 1..24
	for i := range c {
		var err error
		if c[i], err = dec(proof[33*i : 33*i+33]); err != nil {
			return pt{}, err
		}
	}
	s := []*big.Int{}
	for o := 33 * nBits; o < proofLen; o += 32 {
		k := new(big.Int).SetBytes(proof[o : o+32])
		if k.Cmp(q) >= 0 {
			return pt{}, errors.New("E02")
		}
		s = append(s, k)
	}
	x, e := c[0], s[0]
	d := sub(cb, ca)
	t := sub(add(x, x), d)
	acc := pt{new(big.Int), new(big.Int)}
	for i := nBits - 1; i >= 1; i-- {
		acc = add(acc, c[i])
		acc = add(acc, acc)
	}
	bits := append([]pt{sub(t, acc)}, c[1:]...)
	f := [][]byte{enc(hPt)}
	for _, v := range ctx {
		f = append(f, []byte(v))
	}
	f = append(f, enc(cb), enc(ca), enc(x))
	for _, v := range c[1:] {
		f = append(f, enc(v))
	}
	g := pt{curve.Params().Gx, curve.Params().Gy}
	for i := 0; i <= nBits; i++ {
		y0, y1 := x, sub(x, d)
		if i < nBits {
			y0, y1 = bits[i], sub(bits[i], g)
		}
		e0, s0, s1 := s[1+3*i], s[2+3*i], s[3+3*i]
		e1 := new(big.Int).Sub(e, e0)
		f = append(f, enc(sub(mul(s0, hPt), mul(e0, y0))), enc(sub(mul(s1, hPt), mul(e1, y1))))
	}
	if hs("CREDIT", f...).Cmp(e) != 0 {
		return pt{}, errors.New("E07")
	}
	return x, nil
}

type credit struct {
	Name, C_B, C_A, Proof, Expect, Code, X string
	Context                                []string
}

func unhex(s string) []byte {
	b, err := hex.DecodeString(s)
	if err != nil {
		panic(err)
	}
	return b
}
func must(b []byte) pt {
	v, err := dec(b)
	if err != nil {
		panic(err)
	}
	return v
}
func load(path string, v any) {
	b, err := os.ReadFile(path)
	if err == nil {
		err = json.Unmarshal(b, v)
	}
	if err != nil {
		panic(err)
	}
}
func need(ok bool, what string) {
	if !ok {
		fmt.Println("FAIL", what)
		os.Exit(1)
	}
}

func main() {
	var v struct {
		Parameters    struct{ H string }
		Credit_proofs []credit
		Reject        []credit `json:"credit_proofs_to_reject"`
		Settlement    struct {
			Packets []struct{ Packet string }
		}
	}
	load(os.Args[1], &v)
	hPt = must(unhex(v.Parameters.H))
	for _, c := range append(v.Credit_proofs, v.Reject...) {
		x, err := verifyCredit(c.Context, must(unhex(c.C_B)), must(unhex(c.C_A)), unhex(c.Proof))
		if c.Expect == "accept" {
			need(err == nil && hex.EncodeToString(enc(x)) == c.X, c.Name)
		} else {
			need(err != nil && err.Error() == c.Code, c.Name)
		}
	}
	fmt.Println(len(v.Credit_proofs), "credit proofs accepted,", len(v.Reject), "rejected as they should be")
	n := 0
	for _, k := range v.Settlement.Packets {
		if k.Packet == "" {
			continue
		}
		var d struct{ Channel, Season, Agg, Settlement_id, Items_digest, C_M, M, E, S string }
		need(json.Unmarshal([]byte(k.Packet), &d) == nil, "packet")
		m, _ := new(big.Int).SetString(d.M, 10)
		e, s, cm := new(big.Int).SetBytes(unhex(d.E)), new(big.Int).SetBytes(unhex(d.S)), must(unhex(d.C_M))
		kk := sub(mul(s, hPt), mul(e, sub(cm, base(m))))
		need(hs("SETTLE", enc(hPt), []byte(d.Channel), []byte(d.Season), []byte(d.Agg), []byte(d.Settlement_id),
			unhex(d.Items_digest), enc(cm), []byte(d.M), enc(kk)).Cmp(e) == 0, d.Settlement_id)
		n++
	}
	fmt.Println(n, "settlement packets accepted")
	if len(os.Args) < 3 {
		return
	}
	var pl struct {
		Settlements []struct {
			Event_id, Agg, Season, Channel, C_M string
			Rows                                []struct {
				Slot, C_B, C_A, Proof          string
				Base_rev, Read_rev, Credit_rev int
			}
		}
	}
	load(os.Args[2], &pl)
	count, t0 := 0, time.Now()
	for _, s := range pl.Settlements {
		sum := pt{new(big.Int), new(big.Int)}
		for _, r := range s.Rows {
			x, err := verifyCredit([]string{s.Channel, s.Season, s.Agg, s.Event_id, r.Slot, strconv.Itoa(r.Base_rev),
				strconv.Itoa(r.Read_rev), strconv.Itoa(r.Credit_rev)}, must(unhex(r.C_B)), must(unhex(r.C_A)), unhex(r.Proof))
			need(err == nil, s.Event_id+" "+r.Slot)
			sum = add(sum, x)
			count++
		}
		need(hex.EncodeToString(enc(mul(big.NewInt(350), sum))) == s.C_M, s.Event_id+" "+s.Agg+" sum")
	}
	each := time.Since(t0) / time.Duration(count)
	fmt.Printf("%d settlements, %d proofs accepted, %v each, %v for a batch of 200\n", len(pl.Settlements), count, each.Round(time.Microsecond), (200 * each).Round(time.Millisecond))
	t0 = time.Now()
	for i := 0; i < 1000; i++ {
		mul(new(big.Int).Sub(q, big.NewInt(int64(i+2))), hPt)
	}
	fmt.Println("one scalar multiplication on this machine:", (time.Since(t0) / 1000).Round(time.Microsecond))
}
