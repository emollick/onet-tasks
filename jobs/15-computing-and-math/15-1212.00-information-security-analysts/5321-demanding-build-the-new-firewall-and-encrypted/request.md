**Handover: new gateway and file transfer server**
Jamal Ross, Friday, December 4, 2026

I start my new job Monday, so this one is yours. Everything I have is in the folder.

We are replacing the old ASA and its file transfer server, mft01, with a new gateway (ccs-gw2) and a new server (mft02) on a new internet circuit. Every client, the bank and the Irving plant move across, one at a time. Walter has built both machines. What's missing is the firewall rules, the encryption settings and the move plan.

Please finish these:

1. **nftables.conf**: the complete rules file for ccs-gw2, filtering and NAT. Write it for the finished state, with everyone moved and the ASA gone.
2. **SSH server config for mft02**: the SFTP side clients log in to. One file or several, whatever it takes.
3. **proftpd.conf**: Walter's draft, finished.
4. **swanctl.conf**: the bank and Irving tunnels. Put placeholders where the pre-shared keys go.
5. **cutover.xlsx**, with two sheets:
   - *Old rules*: every permit and deny line in the three ASA interface access lists (OUTSIDE_IN, DMZ_IN, FLOOR_IN), by list name and line number, saying whether it is kept, changed or dropped, and why.
   - *Connections*: every client, bank, plant, vendor and destination. For each one: the address and port they use with us (or the address we come from), the source addresses we allow, what they have to change on their side, and the night they move.
6. **memo.docx**: two pages at most, to Olivia Ortiz, Director of IT. Tell her what she has to decide, sign or order and by when, which connections can't move as they are and what we do about them, and anything else she needs to know.

Walter loads your files exactly as you send them, starting Tuesday night, and he'll be working from jump01. He isn't a firewall person, so comment the files well enough that he can tell what each rule is for.

Isabella sends all the client notices Monday afternoon, straight from your Connections sheet. Olivia reads the memo Monday morning.

The move nights and notice rules are on the Change calendar tab of Isabella's register. Our own transmission standard is in there too, and so is the health plan's contract exhibit. The ASA logs run from its last restart through Wednesday.

If something can't be settled from the folder, make the call, say what you assumed, and tell Walter or Isabella what to check.

Thanks,
Jamal
