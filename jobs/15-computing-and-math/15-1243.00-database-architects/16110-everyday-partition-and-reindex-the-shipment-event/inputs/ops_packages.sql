-- FRTPRD  schema OPS  extracted 2026-08-15 06:14  hnguyen
-- PKG_EVENT_MAINT and PKG_TERMINAL_BOARD, spec and body

CREATE OR REPLACE PACKAGE OPS.PKG_EVENT_MAINT AS
  -- 2021-05-03 jstallworth  event router calls
  -- 2022-11-14 jstallworth  purge added
  TYPE t_event_id_tab IS TABLE OF NUMBER(14) INDEX BY PLS_INTEGER;

  -- event router polls every 5 seconds, one router process
  PROCEDURE get_next_batch (p_rc OUT SYS_REFCURSOR);
  PROCEDURE mark_processed (p_ids IN t_event_id_tab, p_flg IN VARCHAR2 DEFAULT 'Y');
  PROCEDURE purge_events;
END PKG_EVENT_MAINT;
/

CREATE OR REPLACE PACKAGE BODY OPS.PKG_EVENT_MAINT AS

  PROCEDURE get_next_batch (p_rc OUT SYS_REFCURSOR) IS
  BEGIN
    OPEN p_rc FOR
      SELECT event_id, event_type_cd, event_dtm, pro_nbr, terminal_cd, trailer_nbr,
             cust_ref_nbr, source_sys_cd, attr_txt1, attr_txt2, attr_txt3, attr_txt4
        FROM shipment_event
       WHERE process_flg = 'N'
       ORDER BY event_id
       FETCH FIRST 500 ROWS ONLY;
  END get_next_batch;

  PROCEDURE mark_processed (p_ids IN t_event_id_tab, p_flg IN VARCHAR2 DEFAULT 'Y') IS
  BEGIN
    FORALL i IN 1 .. p_ids.COUNT
      UPDATE shipment_event
         SET process_flg = p_flg,
             process_dtm = SYSDATE
       WHERE event_id = p_ids(i);
    COMMIT;
  END mark_processed;

  -- Keeps the current month and the 24 full months before it.
  PROCEDURE purge_events IS
    l_cutoff DATE := ADD_MONTHS(TRUNC(SYSDATE,'MM'), -24);
  BEGIN
    LOOP
      DELETE FROM shipment_event
       WHERE event_dtm < l_cutoff
         AND ROWNUM <= 50000;
      EXIT WHEN SQL%ROWCOUNT = 0;
      COMMIT;
    END LOOP;
    COMMIT;
  END purge_events;

END PKG_EVENT_MAINT;
/

CREATE OR REPLACE PACKAGE OPS.PKG_TERMINAL_BOARD AS
  -- 2021-09-20 jstallworth  dock board
  -- 2023-02-06 jstallworth  appointments added
  --
  -- The dock board client takes one connection from its pool, calls BUILD_BOARD,
  -- then OPEN_BOARD, fetches to the end and gives the connection back.
  PROCEDURE build_board (p_terminal_cd IN VARCHAR2, p_board_date IN DATE);  -- date only, no time
  PROCEDURE open_board  (p_rc OUT SYS_REFCURSOR);
END PKG_TERMINAL_BOARD;
/

CREATE OR REPLACE PACKAGE BODY OPS.PKG_TERMINAL_BOARD AS

  g_sid NUMBER := TO_NUMBER(SYS_CONTEXT('USERENV','SESSIONID'));

  PROCEDURE build_board (p_terminal_cd IN VARCHAR2, p_board_date IN DATE) IS
  BEGIN
    DELETE FROM wrk_term_board WHERE session_id = g_sid;

    -- every shipment with activity at the terminal that day, latest event wins
    INSERT INTO wrk_term_board
          (session_id, pro_nbr, last_event_type_cd, last_event_dtm, trailer_nbr, exception_flg)
    SELECT g_sid,
           REPLACE(UPPER(pro_nbr),'-',''),
           MAX(event_type_cd) KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(event_dtm),
           MAX(trailer_nbr)   KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(CASE WHEN event_type_cd IN ('OSD','DMG','REFU') THEN 'Y' ELSE 'N' END)
      FROM shipment_event
     WHERE terminal_cd = p_terminal_cd
       AND TRUNC(event_dtm) = p_board_date
       AND pro_nbr IS NOT NULL
     GROUP BY REPLACE(UPPER(pro_nbr),'-','');

    -- active delivery appointments for that day, whether or not the freight has moved today
    MERGE INTO wrk_term_board w
    USING (SELECT REPLACE(UPPER(pro_nbr),'-','') AS pro_nbr,
                  MIN(attr_txt1)                 AS appt_txt
             FROM shipment_event
            WHERE event_type_cd = 'APPT'
              AND terminal_cd = p_terminal_cd
              AND SUBSTR(attr_txt1,1,8) = TO_CHAR(p_board_date,'YYYYMMDD')
              AND attr_txt2 = 'A'
            GROUP BY REPLACE(UPPER(pro_nbr),'-','')) a
       ON (w.session_id = g_sid AND w.pro_nbr = a.pro_nbr)
     WHEN MATCHED THEN UPDATE SET w.appt_txt = a.appt_txt
     WHEN NOT MATCHED THEN INSERT (session_id, pro_nbr, appt_txt, exception_flg)
                           VALUES (g_sid, a.pro_nbr, a.appt_txt, 'N');
    COMMIT;
  END build_board;

  PROCEDURE open_board (p_rc OUT SYS_REFCURSOR) IS
  BEGIN
    OPEN p_rc FOR
      SELECT pro_nbr, last_event_type_cd, last_event_dtm, trailer_nbr, appt_txt, exception_flg
        FROM wrk_term_board
       WHERE session_id = g_sid
       ORDER BY appt_txt NULLS LAST, pro_nbr;
  END open_board;

END PKG_TERMINAL_BOARD;
/
