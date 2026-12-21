**To:** Carol Tesfaye
**Cc:** Steven Patel, Latoya Jones
**Subject:** DCU-40 release 3.4.0, MISRA compliance submission

Carol,

**3.4.0-rc3 does not comply, and "compliant with deviations" is not correct.** It violates three Mandatory guidelines, which no one can deviate. Four defects also stop a safety function from meeting your Annex A:
- **Door force:** leaf force of 204.8 N and above reads as a low value, so a closing door may not reverse.
- **Edge strips:** some readings from a damaged strip give no defined result.
- **Event log memory:** if it fails, the unit crashes.
- **Lock fault:** it is raised after 3.15 s, against your limit of 1.0 s.

**May 1 holds.** The attached patch corrects all four defects and every Mandatory violation. The build made from it can be delivered on May 1 with a submission you can sign. That takes all 11 free rig days before then, so one lost day moves delivery to May 4. The patched source must be checked in tonight.

**What I need from you:**
1. **Cars in service, this week.** The deviation register indicates that the 22 cars on 3.3.2 already have the force and edge strip defects. I don't have that source, so Steven needs to confirm it on April 15. Your safety people then decide whether those cars keep running as they are.
2. **Reviewers' comments by Thursday, April 16** on `door_ctrl.c` and `edge_sense.c`. `nvlog.c` goes on the rig Wednesday morning, so a later change to it costs two rig days.
3. **Sign or refuse the six draft deviations by Friday, April 17.** They cover nine places that cannot affect a safety function, to be corrected in 3.4.1. Refusing any of them moves the date, and the report says to when.
4. **Download the event log from each of the 22 cars before loading it.** 3.4.0 may reject, misread or overwrite old records.

**What is not done yet:** I read the patched code, compiled it with two PC compilers and ran it in a 16-bit simulation. It has not been built with XC16, run through the analyzer or tested on the rig. The "proposed build" column in the workbook is my assessment until tonight's analyzer run confirms it.

**The main risk to May 1** is how long the event log takes to write once it is full, which no one has measured. You will know by the evening of April 16. I have also assumed the extra rig tests fit the planned days, and Latoya needs to confirm that on April 15.

The QA signature line on the report and the signature lines on the deviations are blank.

Software Quality Assurance, Passyunk Motion Controls

Files are in output/:
- DCU-40_3.4.0_compliance_report.docx
- DCU-40_3.4.0_compliance_workbook.xlsx
- DCU-40_3.4.0-rc3_corrections.patch
- DCU-40_3.4.0_draft_deviations.docx
