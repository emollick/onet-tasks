ledger_trace_20260814_1802-1814.csv
Driver trace, production ledger, Friday 14 August 2026
Exported 18 August 2026 for IR-2026-031

The trace is written by the database driver on each application host. One row
per statement. Rows are sorted by ts.

line       row number in this export
ts         when the host sent the statement, by that host's own clock
host       application host, lsp-app-01 or lsp-app-02
pid        database connection. Connections are pooled, so one pid carries many
           transactions, one after another. A transaction runs from BEGIN to
           COMMIT or ROLLBACK on one pid.
service    payout   approves and posts merchant payouts
           adjust   chargeback reversals keyed by staff
           feepost  monthly fees
           refund   cardholder refunds
           report   payout report
           recon    end-of-window check of balances and ledger entries
statement  the SQL with its values filled in
result     what came back. Columns are joined with "=", rows with ";". A result
           of more than five rows is shown as a row count and the total of its
           amount column.
ms         time from sending the statement to getting the answer
sqlstate   00000 is success

Notes
- The payout service makes a call to the risk vendor between its first and
  second SELECT. The call is not in the trace.
- The payout service approves a request when the merchant's combined balance
  less the request is at or above min_combined, and the paying account covers
  it. The check is in the service, not in SQL. A declined request is recorded
  with status DECLINED and moves no money.
- Payouts are kept in the payouts table only. They do not make a row in
  ledger_entries, so recon's two figures differ by the day's payouts.
- Where a service sends BEGIN with no isolation level, it gets the database
  default.
- OPS-5521, closed 17 August: clock on lsp-app-02 was 2.4 seconds ahead of
  lsp-app-01 and the database server. It had drifted since the 9 August
  maintenance. Set right the same evening. This export has not been adjusted.
