# Roost platform: release notes

## r54 - 2026-09-08 (Noah)
- Support desk screen: sort by farm, show phone list. No change to calling.
- Load test harness added under `tools/loadgen`.

## r53 - 2026-07-28 (Kavita)
- Grower portal: password reset, house nicknames.
- OS patches on roost-app-1.

## r52 - 2026-06-09 (Noah)
- New voice message `alarm_v4.wav`, 26 s. Replaces `alarm_v3.wav`, 38 s. Live from 08:00.
- Message still plays twice.

## r51 - 2026-05-12 (Kavita)
- Gateway certificate renewal.
- Portal: export to CSV for growers.

## r49 - 2026-04-14 (Noah)
- WATER alarms now use the same call list as the other kinds.

## r47 - 2026-03-24 (Noah)
- Voice moved off the old PRI to the SIP trunk (group WIREGRASS-RAL-01). Cut over at 06:00.
- `max_calls` 24 -> 48.
- Desk phones use the same trunk group for outbound.

## r44 - 2026-01-13 (Kavita)
- Gateway: controllers get a faster reply, fewer resends.

## r41 - 2025-11-18 (Noah)
- `max_calls` 16 -> 24. Live from 09:00.

## r39 - 2025-09-30 (Noah)
- Purge job writes a row count to the log. Retention unchanged.
