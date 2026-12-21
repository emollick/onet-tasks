;
; lapeertowel.com              Lapeer Towel Supply, project ACQ-2025-03
; Acquired domain, hosted per IS-214.  Primary: ns1.springwellslinen.com
;
$ORIGIN lapeertowel.com.
$TTL 3600
@               IN SOA  ns1.springwellslinen.com. hostmaster.springwellslinen.com. (
                        2025112401      ; serial
                        7200            ; refresh
                        1800            ; retry
                        1209600         ; expire
                        900 )           ; negative cache
; --- name servers
@       86400   IN NS   ns1.springwellslinen.com.
@       86400   IN NS   ns2.springwellslinen.com.
; --- web                                       first-week TTL 300 raised 24 Nov 2025
@               IN A    203.0.113.40
www             IN CNAME lapeertowel.com.
; --- mail
@               IN MX   10 mx1.springwellslinen.com.
@               IN MX   20 mx2.springwellslinen.com.
@               IN TXT  "v=spf1 -all"
_dmarc          IN TXT  "v=DMARC1; p=reject; rua=mailto:dmarc@springwellslinen.com"
; --- certificate authority
@               IN CAA  0 issue "digicert.com"
; --- outside services kept: none
