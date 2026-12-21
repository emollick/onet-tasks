-- =====================================================================
-- Packages that read or write LAB_RESULT.   QLABP, extracted 06-MAY-2026
-- Part A  Corvane (schema QLAB)  - read only to us
-- Part B  TCM (schema TCM_APP)   - in production
-- Part C  TCM draft, not deployed (G. Ruiz, 29-APR-2026)
-- =====================================================================

-- ------------------------------ PART A -------------------------------
CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_LOADER_PKG AS
  -- One call per instrument batch. g_files is the list of raw files the
  -- instrument PC has dropped for this batch; large runs arrive as they
  -- finish, so this waits for the end-of-batch marker.
  PROCEDURE post_batch (p_batch_id IN NUMBER, p_instrument IN VARCHAR2) IS
    l_rows  t_result_tab;
    l_hdrs  t_sample_tab;
  BEGIN
    LOOP
      EXIT WHEN end_of_batch(p_batch_id);
      read_next_file(p_batch_id, p_instrument, l_rows, l_hdrs);
      FOR i IN 1 .. l_rows.COUNT LOOP
        l_rows(i).RESULT_ID   := LAB_RESULT_SEQ.NEXTVAL;
        l_rows(i).ENTERED_DT  := SYSDATE;
        l_rows(i).MODIFIED_DT := SYSDATE;
      END LOOP;
      FORALL i IN 1 .. l_rows.COUNT
        INSERT INTO LAB_RESULT VALUES l_rows(i);
    END LOOP;
    -- headers last: the sample sheet is the final file in the batch
    FORALL i IN 1 .. l_hdrs.COUNT
      MERGE INTO SAMPLE s
      USING (SELECT l_hdrs(i).SAMPLE_ID sid FROM dual) d ON (s.SAMPLE_ID = d.sid)
      WHEN NOT MATCHED THEN INSERT
        (SAMPLE_ID, SAMPLE_NO, LOT_NO, PROGRAM_CODE, CAMPAIGN_CODE, LINE_CODE,
         PRODUCT_CODE, COLLECTED_DT, REGISTERED_DT, STATUS, MODIFIED_DT)
      VALUES
        (l_hdrs(i).SAMPLE_ID, l_hdrs(i).SAMPLE_NO, l_hdrs(i).LOT_NO,
         l_hdrs(i).PROGRAM_CODE, l_hdrs(i).CAMPAIGN_CODE, l_hdrs(i).LINE_CODE,
         l_hdrs(i).PRODUCT_CODE, l_hdrs(i).COLLECTED_DT, SYSDATE, 'O', SYSDATE);
    COMMIT;
  END post_batch;

  -- Online analysers: one five-minute file per line, sample already open
  PROCEDURE post_online (p_file IN VARCHAR2) IS
    l_rows  t_result_tab;
  BEGIN
    read_online_file(p_file, l_rows);       -- sets ids, SYSDATE stamps
    FORALL i IN 1 .. l_rows.COUNT
      INSERT INTO LAB_RESULT VALUES l_rows(i);
    COMMIT;
  END post_online;
END QLAB_LOADER_PKG;
/

CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_RESULT_API AS
  PROCEDURE edit_result (p_result_id IN NUMBER, p_value IN VARCHAR2,
                         p_status IN VARCHAR2, p_user IN VARCHAR2) IS
  BEGIN
    UPDATE LAB_RESULT
       SET VALUE_TEXT  = p_value,
           STATUS      = p_status,
           MODIFIED_DT = SYSDATE
     WHERE RESULT_ID   = p_result_id;
    COMMIT;
  END edit_result;

  PROCEDURE cancel_result (p_result_id IN NUMBER, p_user IN VARCHAR2,
                           p_reason IN VARCHAR2) IS
  BEGIN
    INSERT INTO CANCEL_LOG VALUES (p_result_id, p_user, SYSDATE, p_reason);
    DELETE FROM LAB_RESULT WHERE RESULT_ID = p_result_id;
    COMMIT;
  END cancel_result;
END QLAB_RESULT_API;
/

CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_RECALC_PKG AS
  -- Re-applies a calibration curve to results already posted
  PROCEDURE recalc (p_instrument IN VARCHAR2, p_analyte IN VARCHAR2,
                    p_from IN DATE, p_to IN DATE, p_curve IN NUMBER) IS
  BEGIN
    UPDATE LAB_RESULT r
       SET r.VALUE_TEXT = apply_curve(p_curve, r.VALUE_TEXT)
     WHERE r.INSTRUMENT_CODE = p_instrument
       AND r.ANALYTE_CODE    = p_analyte
       AND r.ENTERED_DT     >= p_from
       AND r.ENTERED_DT      < p_to;
    COMMIT;
  END recalc;
END QLAB_RECALC_PKG;
/

CREATE OR REPLACE PACKAGE BODY QLAB.QLAB_AUDIT_PKG AS
  PROCEDURE log_print (p_user IN VARCHAR2, p_doc_type IN VARCHAR2,
                       p_doc_ref IN VARCHAR2) IS
  BEGIN
    INSERT INTO PRINT_LOG VALUES (p_user, p_doc_type, p_doc_ref, SYSDATE);
    COMMIT;
  END log_print;
END QLAB_AUDIT_PKG;
/

-- ------------------------------ PART B -------------------------------
CREATE OR REPLACE PACKAGE BODY TCM_APP.TCM_COA_PKG AS
  -- p_ids is a comma list, up to 1000 sample ids, built by the service
  PROCEDURE open_certificate (p_user IN VARCHAR2, p_cert_no IN VARCHAR2,
                              p_ids  IN CLOB,     p_cur OUT SYS_REFCURSOR) IS
  BEGIN
    QLAB.QLAB_AUDIT_PKG.log_print(p_user, 'COA', p_cert_no);
    OPEN p_cur FOR
      'SELECT s.SAMPLE_NO, s.LOT_NO, r.ANALYTE_CODE, r.REP_NO, r.VALUE_TEXT, r.UOM_CODE '||
      '  FROM QLAB.LAB_RESULT r JOIN QLAB.SAMPLE s ON s.SAMPLE_ID = r.SAMPLE_ID '||
      ' WHERE r.STATUS = ''A'' AND r.SAMPLE_ID IN ('||p_ids||')';
  END open_certificate;
END TCM_COA_PKG;
/

CREATE OR REPLACE PACKAGE BODY TCM_APP.TCM_WH_FEED_PKG AS
  -- Scheduler job TCM_WH_FEED, hourly at 15 past. QWH pulls the staging
  -- table over its database link as soon as this commits, then merges on
  -- RESULT_ID. There is no delete step.
  PROCEDURE run_extract IS
    v_last DATE;
    v_now  DATE := SYSDATE;
  BEGIN
    SELECT LAST_RUN INTO v_last FROM WH_FEED_CONTROL FOR UPDATE;
    DELETE FROM WH_FEED_STAGE;
    INSERT INTO WH_FEED_STAGE
      SELECT * FROM QLAB.LAB_RESULT
       WHERE MODIFIED_DT >  v_last
         AND MODIFIED_DT <= v_now;
    UPDATE WH_FEED_CONTROL SET LAST_RUN = v_now;
    COMMIT;
  END run_extract;
END TCM_WH_FEED_PKG;
/

-- ------------------------------ PART C -------------------------------
-- DRAFT 29-APR-2026 GR. Replaces the literal IN list. The Java side that
-- goes with it is in coa_service_draft.txt.
CREATE GLOBAL TEMPORARY TABLE TCM_APP.COA_REQUEST
 ( SAMPLE_ID  NUMBER(12) NOT NULL,
   SORT_NO    NUMBER(5)
 ) ON COMMIT DELETE ROWS;

CREATE OR REPLACE PACKAGE BODY TCM_APP.TCM_COA_PKG AS
  PROCEDURE open_certificate (p_user IN VARCHAR2, p_cert_no IN VARCHAR2,
                              p_cur OUT SYS_REFCURSOR) IS
  BEGIN
    QLAB.QLAB_AUDIT_PKG.log_print(p_user, 'COA', p_cert_no);
    OPEN p_cur FOR
      SELECT q.SORT_NO, s.SAMPLE_NO, s.LOT_NO, r.ANALYTE_CODE, r.REP_NO,
             r.VALUE_TEXT, r.UOM_CODE
        FROM COA_REQUEST q
        JOIN QLAB.SAMPLE s     ON s.SAMPLE_ID = q.SAMPLE_ID
        JOIN QLAB.LAB_RESULT r ON r.SAMPLE_ID = q.SAMPLE_ID
       WHERE r.STATUS = 'A'
       ORDER BY q.SORT_NO, r.ANALYTE_CODE, r.REP_NO;
  END open_certificate;
END TCM_COA_PKG;
/
