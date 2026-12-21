package main

import "fmt"

// Assay is written once per certificate at ASY_<certificate>. ASP_<cargo>
// names the one in effect. A corrected certificate names the one it replaces,
// and both stay readable (Articles 3.2 and 3.4).
type Assay struct {
	CertificateNo string  `json:"certificateNo"`
	CargoNo       string  `json:"cargoNo"`
	MoisturePct   Percent `json:"moisturePct"`
	IronPctDry    Percent `json:"ironPctDry"`
	Replaces      string  `json:"replaces,omitempty"`
	Reason        string  `json:"reason,omitempty"`
	Chemist       Stamp   `json:"chemist"`
}

type assayPointer struct {
	CargoNo       string   `json:"cargoNo"`
	CertificateNo string   `json:"certificateInEffect"`
	All           []string `json:"certificatesInOrder"`
}

func assayKey(cert string) string           { return "ASY_" + cert }
func assayPointerKey(cargoNo string) string { return "ASP_" + cargoNo }

func recordAssay(c *call) ([]byte, error) {
	var p assayPointer
	found, err := c.read(assayPointerKey(c.arg(0)), &p)
	if err != nil {
		return nil, err
	}
	if found {
		return nil, fmt.Errorf("certificate %s is in effect for %s; use correctAssay", p.CertificateNo, c.arg(0))
	}
	return nil, c.writeAssay(&p, c.arg(1), "", c.arg(2), c.arg(3), "")
}

func correctAssay(c *call) ([]byte, error) {
	if err := need(c.arg(5), "a reason"); err != nil {
		return nil, err
	}
	var p assayPointer
	if err := c.must(assayPointerKey(c.arg(0)), "assay for "+c.arg(0), &p); err != nil {
		return nil, err
	}
	if p.CertificateNo != c.arg(2) {
		return nil, fmt.Errorf("the certificate in effect for %s is %s, not %s", c.arg(0), p.CertificateNo, c.arg(2))
	}
	return nil, c.writeAssay(&p, c.arg(1), c.arg(2), c.arg(3), c.arg(4), c.arg(5))
}

func (c *call) writeAssay(p *assayPointer, cert, replaces, moisture, iron, reason string) error {
	if err := c.mustBe(roleChemist, superiorAssay); err != nil {
		return err
	}
	k, err := c.cargo(c.arg(0))
	if err != nil {
		return err
	}
	if k.Status != statusLoading && k.Status != statusClosed {
		return fmt.Errorf("%s is %s and has no sample", k.CargoNo, k.Status)
	}
	if !certPattern.MatchString(cert) {
		return fmt.Errorf("%q is not a certificate number", cert)
	}
	m, err := parseFixed(moisture, 2)
	if err != nil {
		return err
	}
	fe, err := parseFixed(iron, 2)
	if err != nil {
		return err
	}
	if m < 0 || m >= 10000 || fe <= 0 || fe >= 10000 {
		return fmt.Errorf("moisture and iron must each lie between 0 and 100 percent")
	}
	s, err := c.stamp()
	if err != nil {
		return err
	}
	if err := c.writeOnce(assayKey(cert), &Assay{cert, k.CargoNo, Percent(m), Percent(fe), replaces, reason, s}); err != nil {
		return err
	}
	p.CargoNo, p.CertificateNo, p.All = k.CargoNo, cert, append(p.All, cert)
	return c.writePointer(assayPointerKey(k.CargoNo), p)
}

func (c *call) assayInEffect(cargoNo string) (*Assay, error) {
	var p assayPointer
	if err := c.must(assayPointerKey(cargoNo), "assay for "+cargoNo, &p); err != nil {
		return nil, err
	}
	var a Assay
	return &a, c.must(assayKey(p.CertificateNo), "certificate "+p.CertificateNo, &a)
}
