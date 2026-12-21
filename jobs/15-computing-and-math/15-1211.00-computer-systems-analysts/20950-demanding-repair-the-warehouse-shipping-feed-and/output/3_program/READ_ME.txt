edi_notify 3.5.0: what was wrong, what changed, how it was tested
For Ethan Lynch. May 25, 2026.

FILES
  edi_notify.py                   the repaired program
  edi_notify.ini                  its settings. Copy for reading: server names and our other
                                  customers' lines are taken out
  cutover_350.py                  run once before the restart
  cutover_lines_CHK.csv           read by cutover_350.py: the 2,085 lines that are on your
                                  books once the correction file is loaded
  changes_3.4.2_to_3.5.0.diff     every changed line


CAUSE AND FIX

1. Missing shipments and receipts
   Cause   The poll asked for rows with modified_ts between the last poll and this one.
           modified_ts is set when a line is keyed. Other programs can't see the row until
           the whole load commits. READ_COMMITTED_SNAPSHOT went on on April 11, and from
           then on the poll no longer waited for an open load. A line keyed before a poll
           and committed after it fell behind the window and was never read. 3.3.0 hid most
           of this with a 15 minute overlap, so it lost only long loads. 3.4.2 set the
           overlap to 0, so a load open for 20 seconds could be lost.
   Example Order 88904. Load opened 13:06, committed 13:58:30 on May 13. Ten polls ran
           while it was open and saw nothing.
   Fix     SELECT_SQL has no time window. It compares inv_txn with a new table, edi_told,
           which holds what you were told about each line. A line stays on the list until it
           has been sent. It does not matter when or in what order loads commit.

2. Repeats after a timeout
   Cause   transmit() took a new ISA13 for every try. Your side posts whatever comes in on a
           new control number. After three tries it recorded the document as sent even if
           none had arrived (89090, 89138).
   Fix     queue() stores the interchange before it is sent. flush() sends the stored copy.
           Every retry is the same bytes on the same ISA13, and it stays pending until it is
           answered. Later interchanges wait behind it, so they arrive in order.
   Needs   Your check in section 3 of the guide: an ISA13 you have already taken is not
           posted again. Please confirm it is switched on.

3. Reweighs
   Cause   3.3.0 ignored a changed row. 3.4.2 sent the whole line again as a second 945.
   Fix     sendable() sends a 947 WC for the difference, as in section 7 of the guide.
           Any other change to a line already sent is logged and held for a person.

4. Refused sets
   Cause   Our re-glazed lots end in a star, which is the element separator. "AR6053-01*"
           pushed every later element in the segment one place along, and you refused the
           set. 14 sets were refused. A part-accepted group (AK9*P) was recorded here as
           accepted, so 8 of the 14 did not even show as refused.
   Fix     The lot sent is the customer's own number from lot_master (AR6053-01R). seg() will
           not build a segment with a separator inside a value. read_acks() reads each AK5,
           and a refused set is logged as an error with the document number and your reason.


HOW IT WAS TESTED
On the copy of the tables taken Saturday 06:10, with a stand-in for your side that drops a
repeated ISA13, refuses bad sets and posts the rest.

  Old program replayed over all 14,846 polls, April 1 to May 22, each load made visible only
  when it committed, with the timeouts as logged:
      1,985 postings, the same as your ledger line for line. (Your ledger has 3 more EDI
      postings, from the 947 sent by hand on May 7.)
  3.5.0 replayed over the same polls, with the same timeouts:
      every line once, at the right weight. Nothing missing, repeated or refused. 89138 was
      still pending at the end, because your port had closed.
  Also tried: a crash between storing and sending, three timeouts in a row, a first copy that
  did arrive, a refused set corrected and released, a late 997, a bad lot number.

NOT TESTED
  It has not yet run against SQL Server or the live AS2 gateway. The tests used the sqlite
  copy. The restart steps begin with a check-only run on the live tables that changes nothing.
