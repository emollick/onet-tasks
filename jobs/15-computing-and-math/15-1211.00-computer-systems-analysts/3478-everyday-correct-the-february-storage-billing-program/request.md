**From:** Svetlana Phillips, Director of Logistics Finance, Halden Marsh Home Products
**To:** Josiah Perez, Billing Systems, Palo Verde Distribution Services <josiah.perez@pvds-logistics.com>
**Cc:** Patrick Alvarado <patrick.alvarado@pvds-logistics.com>
**Date:** Thursday, March 5, 2026
**Subject:** Invoice HMH-202602-00, correction of STGBILL

Josiah,

We will not pay invoice HMH-202602-00 ($171,248.85) as issued. It does not follow Exhibit B, its detail file does not foot to its total, and it reached our portal at 6:02 on March 2 against a 6:00 cutoff.

Patrick has sent me the STGBILL 4.2 source, the March 2 run listing, the WMS transmittal and the files the job read. All are attached, with Exhibit B and 13 items I checked by hand. My items are a sample. I expect every fault in the program to be found and corrected, including any that ran in our favor. The extract and the rate table are right. Leave them as they are.

By noon Monday, March 9, send:

1. **stgbill.py**, corrected, as release 4.3 with the change log brought up to date. It must run from the same command line and write the same two files in the same layout. Step 030 must come back under your 60-second limit.
2. **HMH_202602_R1_INVDTL.csv** and **HMH_202602_R1_PRTOUT.txt**, from a run of 4.3 as revision 1. The listing must be in balance, and its opening and closing pallets must agree with the WMS stock status in every class.
3. **A correction list**, Word, two pages at most. For each fault: where it is in the program, what in the listing or the files shows it, what you changed, and its dollar effect on February. Work the dollar effects one after another so that they add to the difference between the two invoice totals. State the step 030 figures before and after.

My controller and our auditors will read the list, so write it for people who know the agreement but not the program.

This covers February only. Patrick and I will deal with earlier months separately.

Svetlana Phillips
