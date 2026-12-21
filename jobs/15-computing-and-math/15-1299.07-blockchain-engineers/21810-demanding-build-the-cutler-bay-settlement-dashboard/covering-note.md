Ethan,

I've built the dashboard, the script for Samir and the one-page cover note. Please read the note before anything goes to Linh, because the numbers don't support the snapshot.

**Farms are not getting paid faster.** The big number at the top is 72%, not 3.1 days. That is the share of invoices opened 23 February to 1 March that were paid within 7 days. It was 83% in the first four weeks, and the contract target is 80%. The 3.1 averaged only the 11 of that week's 67 invoices that had already been paid.

**Settle these before you send it:**
1. **Linh's bank has a wrong figure from us.** The $8,264,060 in your 1 March snapshot should have been $7,671,591. She used it in her line renewal package, so please call her first. The new total, $8,600,165, is already above the old one, so she may not notice the error.
2. **Six farm payments never arrived, $62,225 in all.** Frank's callers look right. They show in red on the main screen.
3. **Five releases on 24 February were cancelled by the chain and never re-sent.** The snapshot counted them as paid, but the money is still in escrow. The invoice numbers for these and the six above are in the note for Hiroshi.
4. **Linh can't forward the full dashboard to the growers' association.** Farm credits, prices and payment timing are confidential under her contract. I added a totals-only copy she could send, but it also says "Not yet", so decide with her whether you want it there.
5. **Frank's red / yellow / green leaves out the HIA-3 overflow cooler, which Cutler Bay leases.** Invoices stored there drew credits four times as often as elsewhere. Including it turns Florícola Tres Volcanes from green to red; a button shows it both ways. I set the colour cut-offs, so Frank should agree them.

**For the 16th:** have Samir run that morning's dump first, or the dashboard will be a week old. He also needs fresh balances in `deployments.json` and a new invoice register from Frank. The script stops if escrow doesn't match the on-chain balance; this week it matches to the cent.

I checked the layout in Chrome at 1080p and laptop sizes, but not on Harold's TV. I found nothing about stickers in the folder.

Files are in output/:
- cutler_bay_dashboard.html
- cutler_bay_association_copy.html
- build_dashboard.py
- cover_note.docx
