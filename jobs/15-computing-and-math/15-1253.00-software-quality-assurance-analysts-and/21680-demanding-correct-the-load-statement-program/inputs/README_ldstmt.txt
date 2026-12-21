LDSTMT - TOTALIZED LOAD DATA STATEMENT
Maintenance notes                        Metering Systems, Prairie Gate Power Company
Owner: Ama Castro                        Last edited 2026-02-03 (C. Munoz)

1. WHAT IT DOES
One statement per account per month for customers on Schedule LPS-T. The batch
runs on the first working day of the month. Stephen Bishop's group in Billing
Operations loads the LS-2 file and the bill goes out from that.

    python3 ldstmt.py --month 2026-01 --rev 0 --data <account folder> --out <out>

Each account has its own folder holding ldstmt_config.json, peak_history.csv and
the interval files. ldstmt.py is the same file for every account.

2. BATCH HOST
MTRBAT02, Windows Server 2019, Python 3.9.13. No internet access and nothing is
installed besides Python itself. The scheduler ends any statement job that has
run for 60 seconds. The January run for 4410-0827-1 took 41 seconds.

3. INPUT FILES
Recorder file    REC, DATE, TIME, CH1_KWH, CH2_KVARH, ST
                 Pulses per 15 minutes. TIME is the end of the interval, 2400 is
                 midnight at the end of DATE. Recorders are on Central Standard all
                 year and are never put forward. CH2 counts lagging kvarh only (the
                 recorder is detented). ST is blank unless the recorder flagged it.
Gateway file     rx_time, gateway, meter_sn, seq, meter_time, regs
                 One line for each reading the gateway received from an AXM-8, in
                 the order received. rx_time is the gateway clock. seq and
                 meter_time come from the meter. regs is the register block 40001
                 to 40033 in hex. Files run from one hour before the month to two
                 hours after it, or from the day the meter was set.
peak_history     month, max_demand_kw, rev
                 ldstmt adds the line for the month each time it runs.
Config           ke_wh is watt-hours (or varh) per pulse, secondary. ct and vt are
                 the nameplate ratios at the metering point. fuel is added monthly
                 by Billing Operations, as are the file names.

4. LS-2 OUTPUT
Comma separated, CR LF, no header line. Billing loads it by position and rejects
the file if a record has more or fewer fields than shown or an unknown letter.

  H  layout, account, month, rev, customer
  P  point, name, kWh, lagging kvarh, highest 15-minute kW at the point,
     count of intervals marked estimated               (one line per point)
  T  kWh, lagging kvarh, on-peak kWh, off-peak kWh
  D  Maximum Demand kW, end of that interval (prevailing), average power factor,
     80 pct of highest prior Maximum Demand, Billing Demand kW
  C  code, quantity, rate, amount                      (one line per charge)
  E  total

5. ACCOUNTS ON THE PROGRAM
  Account       Customer                         Points  Interval source   Jan 2026
  1187-0032-4   Tulsa Port Grain Terminal           2    recorder          rev 0 sent
  2291-0064-3   Osage Loop Water Authority          3    recorder, AXM-8   rev 0 sent
  3307-1142-6   Arrowhead Cold Storage              2    recorder          rev 0 sent
  4410-0827-1   Sand Springs Forge & Ring           4    recorder, AXM-8   rev 0 sent
  4416-0210-9   Redfork Tube & Conduit              2    recorder          rev 0 sent
  5120-0077-2   Broken Arrow Glass Container        5    AXM-8             rev 0 sent
  5588-0301-5   Cherokee Yards Rail Services        2    recorder          rev 0 sent
All seven move to AXM-8 by the end of June.

6. RELEASES
A release is ldstmt.py plus any config or data file that changed with it, and a
change record for Ama Castro. Copy to \\MTRBAT02\ldstmt after her approval.
4.2.0 went in on 2026-01-30 ahead of the January run. 4.1.2 is kept as
ldstmt_412.py for recorder-only accounts if it is ever needed.
