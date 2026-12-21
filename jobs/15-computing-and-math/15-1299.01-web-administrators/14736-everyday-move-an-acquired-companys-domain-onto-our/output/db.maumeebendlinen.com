;
; maumeebendlinen.com          Maumee Bend Towel & Linen Co., project ACQ-2026-02
; Acquired domain, hosted per IS-214.  Primary: ns1.springwellslinen.com
; S-nn = line on the Services tab of the integration worksheet, revision 4
;
$ORIGIN maumeebendlinen.com.
$TTL 3600
@               IN SOA  ns1.springwellslinen.com. hostmaster.springwellslinen.com. (
                        2026051601      ; serial
                        7200            ; refresh
                        1800            ; retry
                        1209600         ; expire
                        900 )           ; negative cache
; --- name servers
@       86400   IN NS   ns1.springwellslinen.com.
@       86400   IN NS   ns2.springwellslinen.com.
; --- web                                       first-week TTL 300, raise 23 May 2026
@       300     IN A    203.0.113.40
www     300     IN CNAME maumeebendlinen.com.
careers 300     IN CNAME maumeebendlinen.com.   ; S-03, answered by web02
; --- mail                                      first-week TTL 300 on MX, raise 23 May 2026
@       300     IN MX   10 mx1.springwellslinen.com.
@       300     IN MX   20 mx2.springwellslinen.com.
; RouteTally (S-05) sends as billing@ until 30 Jun 2026.  After that date:
; SPF becomes "v=spf1 -all" and DMARC becomes p=reject.
@               IN TXT  "v=spf1 include:_spf.routetally.net -all"       ; S-05, until 30 Jun 2026
_dmarc          IN TXT  "v=DMARC1; p=quarantine; rua=mailto:dmarc@springwellslinen.com"
; --- certificate authority
@               IN CAA  0 issue "digicert.com"
@               IN CAA  0 issue "letsencrypt.org"       ; S-04, LinenTrack renews orders, until 30 Sep 2026
; --- outside services kept
orders          IN CNAME maumeebend.portal.linentrack.net.      ; S-04 LinenTrack, until 30 Sep 2026
rt1._domainkey  IN CNAME rt1.dkim.u4120.routetally.net.         ; S-05 RouteTally, until 30 Jun 2026
rt2._domainkey  IN CNAME rt2.dkim.u4120.routetally.net.         ; S-05 RouteTally, until 30 Jun 2026
em412           IN CNAME u4120.bounce.routetally.net.           ; S-05 RouteTally, until 30 Jun 2026
plantvpn        IN A    192.0.2.77                              ; S-06 plant VPN, until 31 Dec 2026
dosing          IN A    192.0.2.78                              ; S-07 dosing controller, until 31 Dec 2026
; S-08 Google Search Console, until 31 May 2027
@               IN TXT  "google-site-verification=q7Xw2LrT9bKfE0uNmZc5HsVdJ4yPaG1oRi8tQeUx3Mk"
