-- 12_old_check_passwords.sql
-- RUN ON: OLD, any time (reads only, allowed in the freeze).
-- The old server stores passwords as MD5. The new one cannot use those, so each password has to be set again there, as SCRAM,
-- from the real password. This checks that the passwords collected from the system owners are the ones in use,
-- so that no client needs a new password on the night. Passwords come from passwords.sql (see 20_new_server.sql).
\ir 00_settings.sql
\i :pwfile
SELECT a.rolname, CASE WHEN a.rolpassword = 'md5' || md5(p.pw || a.rolname) THEN 'ok' ELSE 'WRONG PASSWORD IN FILE' END AS verdict
  FROM (VALUES ('flowdeck_owner', :'pw_flowdeck_owner'), ('flowdeck_app', :'pw_flowdeck_app'), ('rf_gateway', :'pw_rf_gateway'),
               ('plc_bridge', :'pw_plc_bridge'), ('labelwright', :'pw_labelwright'), ('voxpick', :'pw_voxpick'), ('host_erp', :'pw_host_erp'),
               ('ugs_bi', :'pw_ugs_bi'), ('yardapp', :'pw_yardapp'), ('claims_portal', :'pw_claims_portal'), ('slotting', :'pw_slotting'),
               ('monitor', :'pw_monitor')) p(rolname, pw)
  JOIN pg_authid a USING (rolname) ORDER BY 2 DESC, 1;
