Barbara, the protocol spec, the working Python code and the test vectors file are ready for Sanjay to start on the 21st. The design uses the cards, stores and contract as they are, with a few additions on Sanjay's side.

The code runs Teresa's six steps. After each one it checks all ten cards against all seven documents, and the right people get in and nobody else does. That includes someone holding a full copy of every store. Another 35 attempts that should be refused are refused. This all ran against stand-ins for the cards, ledger and stores, not the real ones.

**For Teresa and Danielle**
1. **Papers already on the old ledger can't fully meet rules 3.2 and 3.8.** Those entries show the shareholder number, document type, file name and a fingerprint of the PDF, permanently. Anyone holding a copy can confirm a match even after we destroy ours. New papers should stop getting old-style entries now.
2. **"Destroyed" is final 30 days after the keys are deleted,** once our own nightly backups expire. It also can't undo a copy or key that someone saved while they were cleared.
3. **Is it all right that a replaced paper is gone for good?** I read rule 3.3 that way, so in step 4 the first custodian form can't be recovered. If you need to keep old versions, file each one under its own document number.
4. **Could James and Teresa each have a card on the other's documents?** Right now only one of them is on each document. If that card is lost, every one of their documents needs the recovery card from the safe deposit box.

**For Sanjay**
1. **Desk software must also read the ledger from a partner's node,** not only through our API. Otherwise IT could hide a newer version from a reader. This needs a partner's agreement, so please ask early. Until it's in place, rule 3.3 depends on trusting IT.
2. **The other additions are in section 2.1 of the spec.** The main ones are hourly ledger writes in shuffled order and a card register signed with your card, Barbara.
3. **A destroyed document's ledger entry sometimes stays open for a while.** Closing it exactly on its keep-until date would reveal what type of document it was. Section 5.8 explains when to close it.

Section 7 of the spec lists everything the protocol can't protect against, for the January reviewers.

Everything is in `output/`:
- Sealing_Protocol_Spec.docx
- test_vectors.json
- reference_code/ (start with README.md)
