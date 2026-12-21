**Ticket BI-4817: UAT, Terminal Service Scorecard, build 1.0 RC2**

Opened: Tue 03/10/2026
Requested by: Beverly Cole, BI Manager
Assigned to: Kayla Esposito, BI Analyst
Priority: High
Due: Fri 03/13/2026, 12:00 noon

Kayla,

Bradley's build of the Terminal Service Scorecard is in UAT. Test it against BRD-0263 v1.2 and tell me whether it can be promoted. Donna Bryant and I decide at the release review on Monday 03/16. If it passes, it replaces the hand-built workbook starting with the March scorecard.

Test the February 2026 output attached. Mason pulled the shipment and claims extracts from the same warehouse load the report reads, so timing will not explain a difference.

Follow BI-STD-07. In particular:

1. Every numbered requirement in the BRD gets at least one test case.
2. Every figure is recalculated from the extracts and compared on all 16 rows. No sampling.
3. One defect per root cause. List every affected row with expected and actual values, and be specific enough about the cause that Bradley can fix it without calling you.
4. The Summary tab carries a recommendation and the retest scope.

Do not correct the report, and do not change the requirements. If the build and the BRD disagree, the BRD is right. Access and e-mail delivery are Hiroshi's, under IT-22960; leave them out.

Hand over one file: the completed BI-F-12 form with your evidence tabs added, saved as `BI-4817_UAT_Test_Results.xlsx`. Leave my sign-off line and Donna's blank. Bradley will work straight from the Defect Log, and Donna will read only the Summary, so write each for its reader.

Beverly Cole
bcole@reedyforkfreight.com

Attachments:
- BRD-0263_Terminal_Service_Scorecard_v1.2.docx
- BI-STD-07_Report_Testing_Standard.pdf
- UAT_Test_Results_form_BI-F-12.xlsx
- Terminal_Service_Scorecard_2026-02_UAT.xlsx
- Terminal_Service_Scorecard_2026-01_published.pdf
- tms_shipments_20260304.csv
- cargo_claims_20260304.csv
- scorecard_reference_data.xlsx
