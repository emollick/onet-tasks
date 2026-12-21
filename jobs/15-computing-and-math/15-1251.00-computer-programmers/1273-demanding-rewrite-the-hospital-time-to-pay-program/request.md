**MEMO**

**To:** Programmer, Payroll Applications
**From:** Tamika Ward, Manager, Payroll Applications
**Date:** October 12, 2026
**Re:** TMPAY40 rewrite

TMPAY40 comes off the mainframe this month. I need its replacement in Python. First live period starts Sunday, October 25.

Review the old program against the Rev C chart and PR-114, then write the new one. It has to pay people correctly, so don't just translate the COBOL. Clyde Cook wrote it and has retired. Nobody here can answer questions about it this week, so make the call where you have to and tell me what you decided.

Test on PP2523, October 26 to November 8, 2025. You have the punch extract, the employee extract and the register TMPAY40 printed for that period.

Hand over:

1. **tmpay.py.** One script, Python 3.11, standard library only. It takes the two input files, the period ID and the start date, and writes the pay file and the exception file laid out in the interface spec. Someone else will maintain it.
2. **PP2523_PAY.csv and PP2523_EXC.csv** from your run.
3. **PP2523_recon.xlsx.** Old register to new pay file, by employee number and by cause, closed to the penny. Randy Taylor in Internal Audit will work from this one.
4. **review.docx.** Four pages at most, to me and Adaeze OBrien, Director of Payroll. Adaeze does not read code. Cover:
   - where the program, the chart and the policy part ways, which one you followed and why
   - whose pay moves, by how much and for what reason
   - which chart boxes need redrawing, by number, and what each should say
   - anything that still has to be decided or fixed, by whom and by when

Files:

- TMPAY40.cbl, TMPNCH.cpy, TMEMPM.cpy: old program and its two copybooks
- TMPAY_Chart_RevC.pdf: the chart, five sheets
- PR-114_Time_and_Premium_Pay.docx: the pay policy
- TMPAY_Interface_Spec.xlsx: file layouts and flat codes
- CSI_setup_thread.eml: how the CSI code was set up last year
- PP2523.PUNCH.dat, PP2523.EMPM.dat: inputs
- PP2523.REGISTER.txt: old output

Tamika
