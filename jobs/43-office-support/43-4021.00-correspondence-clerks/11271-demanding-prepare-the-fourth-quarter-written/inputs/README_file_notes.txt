Q4 correspondence files - notes
Marcus Aguilar, Servicing Systems, 1/9/2026

All of these were pulled Friday evening 1/9. Nothing logged, mailed or
received after that is in here.

CorrTrack_items_run_20260109.xlsx
  Every written correspondence item logged 4/21/2025 to 1/9/2026.
  Column meanings are on the second tab.
  A few mail items came over with the image ref blank.

lockbox_8814_manifest_20250421-20260109.csv
  From Cascade Lockbox & Imaging. One line per envelope taken in at PO Box 8814.
  ENV_ID       same number as the LB image ref in CorrTrack
  RCVD_DT/TM   when they took it in
  LOAN_KEYED   loan number they read off the letter
  TYPE         CORR = correspondence, imaged and sent to us
               PMT-FWD = payment, walked over to the payment box
               RTN-MAIL = our own mail coming back
  IMG_BATCH    image file it went in
  XMIT_DT      day the file was sent to us. Blank = not sent yet.

RRPM_letter_job_file_20250421-20260109.csv
  From Rogue River Print & Mail. One line per letter job for this unit.
  ITEM_REF     CorrTrack item. Some come through without the dash.
  TMPL         AK-01 acknowledgment, EX-02 extension, RS-03 response,
               NR-01 notice that a response is not required, GR-04 general reply
  GEN_DT       day we released it to them
  MAIL_DT      day it went to the post office
  STATUS       MAILED, or VOID = pulled and never mailed. If the letter was
               fixed and sent again it has its own line.
  HOLD_CD      ADDR = held for an address problem, then released

loan_extract_20260109.csv
  STATUS       ACT active, PIF paid in full, SVC-REL servicing transferred
               away, FCL-SOLD sold at foreclosure
  STATUS_DT    date of that status
  BOARD_DT     day we took on the loan. 10/01/2025 is Harborline.

trustee_sale_calendar_20260109.xlsx
  From Default Services.
