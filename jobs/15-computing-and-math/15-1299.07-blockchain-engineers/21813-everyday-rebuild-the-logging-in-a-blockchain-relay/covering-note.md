Hi Maria,

The logging is redone to ITS-STD-014, and both files are ready:
- **`custody-relay.zip`**: version 2.4.0, with the README updated and `sample_run.jsonl` from one full run.
- **`custody-relay_event_register.xlsx`**: 21 events in the section 10 layout, plus a second sheet that explains each field.

**Checks**
- **Same behaviour:** I ran 2.3.1 and 2.4.0 side by side on the sample file and on about 55 deliberately odd messages. The final statuses, transaction hashes and dead letter entries came out the same.
- **Complete:** the sample run has 40 messages in and 40 outcomes. None of the Restricted or personal values, nor the token, appear in it.
- **Register matches code:** I checked about 840 log records against it for names, levels and field types.
- **Not tested:** everything ran against the stand-in node, not real Besu or Web3signer.

**Before the release**
- The relay has two new files, `relaylog.py` and `tracking.py`. Please make sure the image build copies them.
- `state.db` gets one small extra table, so a pending handoff keeps its ID over a restart. Going back to 2.3.1 still works.

**For Rosemary to confirm**
- **Page:** the chain stalls, or the node or signer stays unreachable for 2 minutes. I added one she didn't list: no heartbeat for 5 minutes, meaning the relay is dead.
- **Same-day ticket:** a handoff lost because of us or the network, or one that took over 60 seconds. I added relay crashes.
- **60 second figure:** it can read up to about a minute too long for a handoff that was pending, because the relay only looks again every minute.

**For the ticket (nothing changed)**
1. **Still missing from Wednesday:** in Scott's log, which ends at 10:25, these releases never got on the ledger: CCHX 30166 (HO-260909-0007), CCHX 28344 (HO-260909-0008) and CCHX 28377 (HO-260909-0047). Please check that they were replayed.
2. **Recorded but shown as refused:** if the signer times out but did send the transaction, the relay sends it again. The second one is refused, so the relay marks the handoff `reverted` although it is on the ledger. I reproduced this in both versions; the log now says "already on the ledger".
3. **No retry on the dry run:** one network error there sends a good message straight to the dead letter file. That is what happened to CCHX 28377.
4. **Paused contract:** every handoff would be refused, and nobody would be alerted.
5. **Old logs:** the phone numbers and locations already in Splunk are still there. Daniel may want to purge them.
