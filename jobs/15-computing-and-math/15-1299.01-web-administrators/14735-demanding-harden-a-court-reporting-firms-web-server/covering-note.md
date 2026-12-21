Maxine,

The change package and the memo are ready. With this change, edge01 meets C.2 to C.6 on January 4 except on two points, and the memo carries a deviation request for each:
- **Recorders:** the eleven deposition recorders can't use TLS 1.2. The request ends April 30.
- **Sign-ins:** five offices go over ten sign-ins a minute, Brazos's own among them. Hollis ends January 29 and the other four addresses' requests end by June 30.

**Not yet safe to sign:** the memo lists two things nothing in the folder settles. They are the Amazon address that serves audio and transcripts, and the suite booking page, which has no HTTPS. Sharon and Guadalupe are down to check them by December 22.

**This week**
- **Wednesday:** Amy calls Hollis, Tillery Oakes and Pruitt Sandoval. All three use connections the new rules refuse. Pruitt's 61 accounts would lose the portal from their office.
- **Thursday:** Sharon has to do three things, including a DNS change that can't wait for Saturday. She needs root on ns1, and I assumed ns1 runs BIND. Tell me if anyone has edited DNS since Friday afternoon.
- **Friday, 4 PM:** you'll see whether those three are ready. If one isn't, you can hold step 7 alone until January 2. I would.

**Read before you forward it**
- The memo tells Brazos that redis, the realtime relay and other internal services listen on our public address today with no firewall on the machine. Redis has no password.
- It also says SessionLens has been sending replays of case pages to its maker since October. Lars or counsel may want to see both points first.
- It names other clients and their addresses. Request 2 has to, but sections 4 and 5 could come out of Brazos's copy.
- I named Guadalupe and Sharon as the people responsible for closing the deviations. Please confirm they agree, along with the closing routes for the offices.

**Not in the memo**
- On December 8, one user at 96.108.1.68 had a script on the invoices page from js.paycreek-cdn.net. That isn't a PayCreek address we know, and it could be a card-stealing script. Have Sharon identify the user and ask PayCreek about it.
- On December 9, 140 addresses made 844 failed sign-ins in about half an hour. None succeeded. Each stayed under ten a minute, so the new limit would not have stopped them.

**What I could and couldn't test:** the page policy worked in Chrome on your captured pages, with stand-ins for the portal's own scripts. I also tested the firewall's inbound rules, the cipher settings and the undo steps. I had no nginx or ModSecurity here, so Thursday's rehearsal on edge01 is their first real test. If it fails, Saturday waits.

Files are in /work/output:
- edge-change.zip
- Exhibit_C_memo.docx
