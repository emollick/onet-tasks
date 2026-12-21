**Loup Valley Measurement Co. | Engineering work order**

**WO-26-0738:** GM-6 pressure switch die, first design
**Opened:** Tuesday, July 14, 2026
**From:** Evelyn Bailey, Metering Products (evelyn.bailey@loupvalleymeasurement.com)
**Assigned to:** Ravi Robinson, MEMS design
**Needed by:** Friday, July 17, end of day

Hi Ravi,

Thanks for picking this up. I've been looking forward to it ever since the field trial.

We'd like the GM-6 gas meter module to stop powering its pressure transducer every 15 minutes. In its place we want a small die with two contacts that the gas pressure closes by itself, LOW and HIGH, so the radio can sleep until something really happens. The requirements are in PRS-0417 Rev B, which Jason signed off last week.

Please design the die. I need two files from you:

1. **Design workbook (.xlsx).** Show how you chose the wafer and gap from Cedar Mesa's stock list, how you sized both diaphragms and the pull-up resistor, the setpoint spread, and a check against each requirement R1 to R9. Please leave the formulas live, because Joseph and I will want to try other setpoints later.
2. **Device definition sheet (PDF, one or two pages).** A dimensioned plan and section, with a table of every dimension Tuan needs to start the mask layout. Section 7 of the Cedar Mesa guide lists what they ask for. Tuan draws the masks himself, so this doesn't need to be a mask file.

Everything is attached:

- PRS-0417 Rev B, requirements
- CM-SG1 design guide Rev 4.1, from Cedar Mesa
- LVM-T-2291, Kathryn's contact coupon data
- GM6-ICD-03 Rev C, Joseph's header and sense line sheet

Tuan has the following Monday set aside for this, so he'll work straight from your sheet.

Thank you so much, Ravi. I really appreciate it.

Evelyn
