**CHG0049377 | Keyline Document Services: new site-to-site VPN, Roanoke edge**

| | |
|---|---|
| Opened by | Keoni Lane, Network Security (keoni.lane@tinkercreekmf.com) |
| Assigned to | Network Security, firewall engineering |
| Opened | Fri 2026-12-11 08:50 |
| Window | Thu 2026-12-17, 22:00 to 23:59 ET |
| Related | RITM0091847 |

Morning! This one's the Keyline tunnel. They're the outfit in Johnson City taking over night bill entry for Helen Snyder's group in January, and everything's approved, so it just needs building.

Two things please:

1. **The change script** for rke-edge-fw01, as a .txt: `CHG0049377_rke-edge-fw01_KEYLINE.txt`. Tunnel, NAT, routes, firewall rules, the lot. Kwame Hunter's on call that night and he'll be pasting it in a section at a time, so it has to run in order as written, with the checks and the backout in there. Section 6 of the standard has the layout.
2. **Keyline's parameter sheet**, our half filled in, same .xlsx. It goes straight back to Victoria Fontenot over there and she builds her Palo Alto from it, so the two ends need to mirror.

What's attached:

- `rke-edge-fw01_running-config_2026-12-09.txt`, Wednesday's backup. Nothing's changed on the box since and nothing else is going in before your window.
- `NET-STD-014_Partner_VPN_Standard.docx`
- `partner_nat_register.xlsx`. Pick the block per the standard. I'll mark it taken when I see which one you used, so no need to send that back.
- `RITM0091847_connectivity_request.pdf`, the approved flows
- `Keyline_VPN_parameter_sheet.xlsx`, with Victoria's half done

For our contact on the sheet put Kwame, 540-555-0126. He and Victoria will do the key over the phone that night.

I'd like both by end of day Monday so Tamika Lawson has them for Tuesday's change board. Then we're in before the holiday freeze starts on the 19th and can all go eat cookies.

Thanks!
Keoni
