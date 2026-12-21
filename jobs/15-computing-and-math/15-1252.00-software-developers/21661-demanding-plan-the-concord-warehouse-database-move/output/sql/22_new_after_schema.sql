-- 22_new_after_schema.sql
-- RUN ON: NEW, in flowdeck, after lists 1 and 2 have been restored (see 21_new_database.sql).
\ir 00_settings.sql
CREATE EXTENSION IF NOT EXISTS dblink WITH SCHEMA public;

-- Kwame's slotting function. The old one is Python 2 (plpythonu), which version 16 and Red Hat 9 do not have.
-- Two changes: has_key() is gone from Python 3, and Python 3 rounds exact halves to the even digit where Python 2 rounded them up.
-- The rounding is done explicitly so scores stay the same. 23_new_check.sql compares it with the old server.
CREATE EXTENSION IF NOT EXISTS plpython3u;
CREATE OR REPLACE FUNCTION cust.uw_slot_score(velocity numeric, cube numeric, level text) RETURNS numeric
    LANGUAGE plpython3u
    AS $$
# UGS slotting score - K. Sandoval 2018-03; Python 3 version for the move to PostgreSQL 16
from decimal import Decimal, ROUND_HALF_UP
w = {'A': 1.0, 'B': 0.82, 'C': 0.55}
if velocity is None or cube is None:
    return None
base = float(velocity) / max(float(cube), 0.01)
if level not in w:
    plpy.notice("no weight for level " + str(level))
score = base * w.get(level, 0.4)
return float(Decimal(score).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
$$;
ALTER FUNCTION cust.uw_slot_score(numeric, numeric, text) OWNER TO flowdeck_owner;

-- No MD5 index here. FlowDeck 7.9 must be set to intf.dedupe.hash = sha256 (done on the old server on 9 January).
\ir 01_tools_both.sql
GRANT USAGE ON SCHEMA mig TO fd_move;
GRANT SELECT ON ALL TABLES IN SCHEMA mig TO fd_move;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA mig TO fd_move;
REVOKE EXECUTE ON FUNCTION mig.close_doors(), mig.open_doors() FROM PUBLIC, fd_move;
SELECT format('GRANT SELECT ON ALL TABLES IN SCHEMA %I TO fd_move', nspname), format('GRANT SELECT ON ALL SEQUENCES IN SCHEMA %I TO fd_move', nspname)
  FROM pg_namespace WHERE nspname <> 'information_schema' AND nspname !~ '^pg_' \gexec

-- While copying, no client may write here. Client tests on the new server are finished before this point.
SELECT mig.close_doors() AS sessions_closed;
\echo 'Schema in place, client logins shut. Run 23_new_check.sql.'
