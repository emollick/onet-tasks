# What the closed months would have looked like at other member fees.
# For the board packet.  G. Willis, Treasurer
import settle

print("%-8s %6s %14s %14s %14s" % ("month", "fee", "pool fee", "hosts", "members"))
for month in ("2026-01", "2026-02"):
    for pct in (1.0, 1.5, 2.0):
        settle.FEE_MEMBER = pct / 100
        r = settle.settle_month(month)
        hosts = sum(x["host"] for x in r["lines"])
        members = sum(x["net"] for x in r["lines"])
        print("%-8s %5.1f%% %14.8f %14.8f %14.8f" % (
            month, pct, r["pool"]["BTC"]["fee"] / 1e8, hosts / 1e8, members / 1e8))
