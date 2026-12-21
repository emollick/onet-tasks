Astrid,

The guide, the workbook and the memo to Terrence are ready. I checked the workbook line by line against the register, and the totals in all three files agree with it. The memo is two pages and needs your signature.

**Where the job lands**
- The register has 262 active devices: 198 on Ethernet and 64 on MS/TP.
- 166 are on BACnet/SC by 20 November 2026, and 171 by 17 April 2027.
- 27 stay on the old network: the LTW smoke control (10), the VC-20s (9) and the other makers' gateways at CUP (8).
- The primary hub is CUP-MX-01, on 18 August. The failover hub is the server, on 20 August. Both are in before ADM.
- Amy's building cutover dates are unchanged. Firmware work in ADM starts on 12 August and in CUP on 19 September, both inside their restart rules.

**Our answer to Anita**
We say no to CA 02 and yes to a separate issuing CA. Corvane devices would accept any of the roughly 6,400 certificates CA 02 has issued. It also expires on 30 June 2027, when CTW and CMB cannot be restarted, and its template does not cover hubs.

**The date that matters most**
Terrence needs to sign the CA request by **Monday 20 July**. If he signs after 28 July, ADM misses its week.

**Before you sign the memo**
1. **Unclaimed PC in the L7 closet (ENG-WS-OLD).** It connects to an outside remote-desktop relay every day. The memo says nobody claims it. Remote support was added to CS-112 in 2015, so please check that it is not ours.
2. **Shared service password.** Keoni says Stavig uses the same one as our other jobs, and a controller holding it is missing. The other jobs need changing too.

**For you and Amy**
- **Price:** it has every Corvane controller going to 5.2.4, but 18 cannot: 9 smoke control devices and 9 VC-20s.
- **Spare LC-24s:** there are none, and the lead time is 16 weeks. I suggest ordering four now. They would arrive about 9 November, after the CMB weekend but before CTW.
- **Phone numbers:** the job folder has none, including the night number Abigail asked for. The contact page has blanks for Amy to fill by 7 August.

**What I assumed**
Appendix C lists every assumption, with the date each one matters and what to do if it is wrong. The main ones are:
- the gateway addresses, which Exhibit F does not give
- that an address change takes effect at the same restart as the certificate; the crews test this on the spares first
- which crew takes which building

Files are in output/:
- Stavig_26-0418_Secure_Implementation_Guide.docx
- Stavig_26-0418_Implementation_Workbook.xlsx
- Stavig_26-0418_Memo_to_T_Warren.docx
