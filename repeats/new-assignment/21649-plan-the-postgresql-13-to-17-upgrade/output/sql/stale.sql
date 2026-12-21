-- stale.sql                   how many active alarm rules have data old enough to text a rider right now
-- Reads only. Run before anything is stopped, and again before kc-alarms is started.
\pset footer off
SELECT count(*) FILTER (WHERE x.ts IS NULL OR x.ts < now() - make_interval(mins => r.stale_minutes)) AS stale_rules,
       count(*) AS active_rules,
       to_char(max(x.ts), 'HH24:MI') AS newest_reading
  FROM public.alarm_rule r
  LEFT JOIN LATERAL (SELECT ts FROM public.reading WHERE channel_id = r.channel_id ORDER BY ts DESC LIMIT 1) x ON true
 WHERE r.active;
