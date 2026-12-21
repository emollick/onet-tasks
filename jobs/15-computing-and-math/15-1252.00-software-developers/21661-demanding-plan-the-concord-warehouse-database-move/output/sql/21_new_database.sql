-- 21_new_database.sql
-- RUN ON: NEW, connected to "postgres". Also used to start again from nothing after a rehearsal or an abandoned night:
--   first on NEW  psql -X -d flowdeck -f 71_new_forget_copy.sql ,  then  dropdb flowdeck ,  then this.
--   psql -X -d postgres -f 21_new_database.sql
\ir 00_settings.sql
-- The new cluster's own default is C.UTF-8, which would sort names and codes in a different order. FlowDeck has always run en_US.UTF-8.
CREATE DATABASE flowdeck OWNER postgres TEMPLATE template0 ENCODING 'UTF8' LC_COLLATE 'en_US.UTF-8' LC_CTYPE 'en_US.UTF-8';

-- Next, at the shell on NEW (Piotr). Take the schema from the OLD server AFTER FlowDeck 7.9 is on it; the 16 November file no longer fits.
-- Three things are left out on purpose and dealt with in 22_new_after_schema.sql:
--   the old Python language, the slotting function written in it, and the MD5 index (the new server refuses MD5).
--
--   export PGPASSFILE=/var/lib/pgsql/.pgpass
--   OLD='host=10.40.12.21 dbname=flowdeck user=fd_move sslmode=require'
--   /usr/pgsql-16/bin/pg_dump -Fc --schema-only -N mig --no-publications --no-subscriptions -d "$OLD" -f flowdeck.schema
--   pg_restore -l flowdeck.schema | grep -vE 'plpythonu|uw_slot_score|ux_inbound_message_payload_md5' > all.lst
--   grep -E ' (TABLE|SEQUENCE|IDENTITY|DEFAULT|VIEW|FUNCTION|SCHEMA|EXTENSION|COMMENT|ACL|TYPE|MATERIALIZED) |SEQUENCE OWNED BY|TABLE ATTACH' all.lst | grep -vE 'VIEW DATA' > 1_tables.lst
--   grep -E '[0-9] CONSTRAINT |INDEX ATTACH [^ ]+ [^ ]+_pkey|INDEX [^ ]+ ux_wave_release_queue_wave_id_seq_no' all.lst > 2_keys.lst
--   grep -E ' TRIGGER |FK CONSTRAINT ' all.lst > 3_last.lst
--   pg_restore --exit-on-error -d flowdeck -L 1_tables.lst flowdeck.schema
--   pg_restore --exit-on-error -d flowdeck -L 2_keys.lst  flowdeck.schema
--   psql -X -d flowdeck -f 22_new_after_schema.sql
-- After the last load and its indexes (32_new_indexes.sql):
--   pg_restore --exit-on-error -d flowdeck -L 3_last.lst  flowdeck.schema
