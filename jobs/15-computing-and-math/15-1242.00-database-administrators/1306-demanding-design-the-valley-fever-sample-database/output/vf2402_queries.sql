-- ============================================================================
-- VF-24-02 sample database: the eight questions
-- Written against schema vf2402 (vf2402_schema.sql). Read only.
--
-- Run:  psql -X -v ON_ERROR_STOP=1 -d <database> -f vf2402_queries.sql
--
-- To ask again for another date, freezer or pool, change the settings here.
-- In a tool other than psql, replace :'as_of' and the others by hand.
-- A date means close of business that day in Phoenix.
-- ============================================================================
\set ON_ERROR_STOP on
\set as_of          '2026-03-31'
\set freezer        'F-03'
\set event_evening  '2026-01-13'
\set receiving_lab  'Rincon Genomics'
\set pool           'PL-07'
\set first_visit    'ENR'
\set later_visit    'M06'

SET search_path = vf2402, public;


\echo
\echo '1. How many different dogs are in the study? Which subject numbers belong to the same dog?'
SELECT count(DISTINCT s.dog_id) AS different_dogs,
       count(*)                 AS subject_numbers,
       (SELECT string_agg(same_dog, ';  ' ORDER BY same_dog)
        FROM (SELECT string_agg(s2.subject_id, ' = ' ORDER BY s2.enrolled_on) || ' (' || d.dog_name || ')' AS same_dog
              FROM subject s2 JOIN dog d USING (dog_id)
              WHERE s2.enrolled_on <= :'as_of'
              GROUP BY d.dog_id, d.dog_name HAVING count(*) > 1) x) AS same_dog
FROM subject s
WHERE s.enrolled_on <= :'as_of';


\echo
\echo '2. Which draws took more than 8 hours to get from the dog to the freezer?'
SELECT count(*) OVER ()                     AS late_draws,
       t.draw_id, t.subject_id,
       t.drawn_at_clinic_clock, t.frozen_at_phoenix_clock,
       round(t.hours_to_freezer, 2)         AS hours_to_freezer
FROM draw_timing t
WHERE t.is_late
  AND t.frozen_at_phoenix_clock::date <= :'as_of'
ORDER BY t.draw_id;


\echo
\echo '3. On the evening the freezer failed, how many vials have to be counted as thawed under SOP-014?'
SELECT e.freezer_id,
       e.event_started_at AT TIME ZONE 'America/Phoenix' AS warm_from_phoenix_clock,
       count(*) FILTER (WHERE e.warm_minutes > 30)       AS vials_counted_as_thawed,
       count(*) FILTER (WHERE e.warm_minutes <= 30)      AS vials_moved_out_in_time
FROM vial_warm_exposure e
WHERE e.freezer_id = :'freezer'
  AND (e.event_started_at AT TIME ZONE 'America/Phoenix')::date = :'event_evening'
GROUP BY e.freezer_id, e.event_started_at
ORDER BY e.event_started_at;


\echo
\echo '4. Of the vials on hand, how many stand at no thaws, one, two, three, and four or more?'
SELECT b.thaws, count(t.vial_id) AS vials_on_hand
FROM (VALUES (0, '0'), (1, '1'), (2, '2'), (3, '3'), (4, '4 or more')) AS b (bucket, thaws)
LEFT JOIN (SELECT c.vial_id, least(c.thaw_count, 4) AS bucket
           FROM vial_thaw_count_at(:'as_of') c
           JOIN vial_status_at(:'as_of') s USING (vial_id)
           WHERE s.status_id = 'H') t USING (bucket)
GROUP BY b.bucket, b.thaws
ORDER BY b.bucket;


\echo
\echo '5. Of the vials on hand, how many could go to the laboratory for genetic testing under the consent as it stands?'
SELECT coalesce(st.sample_type_name, 'Total') AS sample_type,
       count(*)                               AS vials_on_hand,
       count(*) FILTER (WHERE c.is_covered AND NOT c.is_stopped
                          AND c.allows_genetic_testing
                          AND (c.allows_other_laboratories OR NOT l.is_other_laboratory)) AS vials_that_could_go
FROM vial_status_at(:'as_of') s
JOIN vial v USING (vial_id)
JOIN sample_type st USING (sample_type_id)
JOIN vial_consent_at(:'as_of') c USING (vial_id)
JOIN laboratory l ON l.laboratory_name = :'receiving_lab'
WHERE s.status_id = 'H'
GROUP BY ROLLUP (st.sample_type_name)
ORDER BY st.sample_type_name NULLS LAST;


\echo
\echo '6. Which vials have we shipped that the consent did not allow on the day they shipped?'
WITH shipped_sample AS (
    -- one row for each draw in each shipped vial, with the consent in force on the ship date
    SELECT sh.shipment_id, sh.shipped_on, v.shipment_line_number, v.label, d.subject_id,
           p.is_genetic_testing, l.is_other_laboratory, c.*
    FROM (SELECT DISTINCT shipped_on FROM shipment WHERE shipped_on <= :'as_of') ship_day
    CROSS JOIN LATERAL vial_draw_consent_at(ship_day.shipped_on) c
    JOIN shipment sh ON sh.shipped_on = ship_day.shipped_on
    JOIN vial v ON v.shipment_id = sh.shipment_id AND v.vial_id = c.vial_id
    JOIN draw d ON d.draw_id = c.draw_id
    JOIN laboratory l USING (laboratory_id)
    JOIN shipment_purpose p USING (shipment_purpose_id)
), problem AS (
    SELECT s.*, r.reason_order, r.reason
    FROM shipped_sample s
    CROSS JOIN LATERAL (VALUES
        (1, CASE WHEN s.is_stopped THEN 'owner withdrew, notice received ' || s.withdrawal_received_on END),
        (2, CASE WHEN s.signed_consent_id IS NULL THEN 'no consent form covers the sample' END),
        (3, CASE WHEN s.is_genetic_testing AND NOT s.allows_genetic_testing THEN 'form ' || s.consent_form_version_id || ' does not allow genetic testing' END),
        (4, CASE WHEN s.is_other_laboratory AND NOT s.allows_other_laboratories THEN 'form ' || s.consent_form_version_id || ' does not allow other laboratories' END)
    ) AS r (reason_order, reason)
    WHERE r.reason IS NOT NULL
), by_reason AS (
    SELECT shipment_id, shipped_on, shipment_line_number, vial_id, label, reason_order, reason,
           string_agg(DISTINCT subject_id, ', ' ORDER BY subject_id) AS subject_ids,
           min(CASE WHEN reason_order = 1 THEN CASE WHEN withdrawal_entered_on < shipped_on THEN 'Yes, entered ' || withdrawal_entered_on
                                                    WHEN withdrawal_entered_on = shipped_on THEN 'Entered the same day'
                                                    ELSE 'No, entered ' || withdrawal_entered_on END END) AS in_tracker
    FROM problem
    GROUP BY shipment_id, shipped_on, shipment_line_number, vial_id, label, reason_order, reason
)
SELECT shipment_id, shipped_on, label,
       string_agg(subject_ids || ': ' || reason, '; ' ORDER BY reason_order, reason) AS reason,
       coalesce(max(in_tracker), 'Not a withdrawal')                                 AS withdrawal_in_tracker_on_ship_date
FROM by_reason
GROUP BY shipment_id, shipped_on, shipment_line_number, vial_id, label
ORDER BY shipment_id, shipment_line_number;


\echo
\echo '7. Which dogs are in the pool, and how many microliters of it came from each dog?'
SELECT d.dog_name, string_agg(DISTINCT t.subject_id, ', ') AS subject_id,
       round(sum(vs.share * m.mixed_volume_ul), 1)         AS microliters,
       round(100 * sum(vs.share), 1)                       AS percent_of_pool
FROM vial tube
JOIN (SELECT pool_id, sum(volume_ul) AS mixed_volume_ul FROM pool_ingredient GROUP BY pool_id) m USING (pool_id)
JOIN vial_share vs ON vs.vial_id = tube.vial_id
JOIN draw t ON t.draw_id = vs.draw_id
JOIN subject s USING (subject_id)
JOIN dog d USING (dog_id)
WHERE tube.pool_id = :'pool'
GROUP BY d.dog_id, d.dog_name
ORDER BY microliters DESC, subject_id;


\echo
\echo '8. For how many subject numbers was the later IgG titer a quarter of the first one or less?'
SELECT count(*) FILTER (WHERE later.titer_reading * 4 <= first.titer_reading) AS fell_to_a_quarter_or_less,
       count(*) FILTER (WHERE later.titer_reading IS NOT NULL AND first.titer_reading IS NOT NULL) AS subject_numbers_compared,
       count(*) FILTER (WHERE later.titer_reading IS NULL OR first.titer_reading IS NULL) AS not_compared_no_titer_read
FROM draw d1
JOIN draw d2 USING (subject_id)
JOIN serology_result_at(:'as_of') first ON first.draw_id = d1.draw_id AND first.serology_test_id = 'IgG'
JOIN serology_result_at(:'as_of') later ON later.draw_id = d2.draw_id AND later.serology_test_id = 'IgG'
WHERE d1.visit_id = :'first_visit'
  AND d2.visit_id = :'later_visit';
