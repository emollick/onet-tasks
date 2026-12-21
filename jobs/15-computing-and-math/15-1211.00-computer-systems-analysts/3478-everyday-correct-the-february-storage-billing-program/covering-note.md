Svetlana,

The corrected invoice, HMH-202602-01, is **$155,854.53**. That is $15,394.32 less than the $171,248.85 we issued, and it replaces HMH-202602-00 in full.

I found and corrected ten faults. These seven change the February total:

| Fault | Effect on February |
|---|---|
| Invoice total added unrounded amounts | −$3.22 |
| Exact half cents rounded down | +$6.75 |
| Negative adjustments and shipment corrections read as zero | −$4,212.92 |
| Opening pallets counted at the close of February 1, not January 31 | −$968.15 |
| February 16 rates applied to the whole month | −$3,734.36 |
| Receipts on the 15th charged a half month | +$422.83 |
| Order charge made once per lot, not once per order | −$6,905.25 |

The half-cent and 15th-of-the-month faults had run in your favor, as had part of the opening-pallet fault.

The other three have no dollar effect on February:
- **Slow pallet step:** this is what made the file late.
- **Order charges:** an order corrected in a later month would have been charged twice.
- **Part pallets:** a part pallet on a full-pallet line would have been dropped.

**Checks**
- The listing is in balance, and opening and closing pallets agree with the WMS stock status in every class.
- All 13 of your sample items now come to your figures.
- A separate calculation from Exhibit B matched every line of the new detail file.

**Step 030:** it took 271.3 seconds on March 2. On a test computer, release 4.2 took 78.2 seconds and release 4.3 took under 0.1. Release 4.3 has not yet run on our production computer, but the work it does fell from 2,887.6 million instructions to 1.0 million, and that count does not depend on the computer.

**For Patrick**
- **Decision needed:** the program still ends normally when its listing is out of balance or shows input exceptions, so the scheduler sends the file anyway. I left this alone because stopping the file also means changing the production schedule. Do you want it held in future?
- **Please check:** the change log entry for 4.3 is dated March 9 under JPEREZ. Change it if the release is logged differently.

Josiah

Files are in output/:
- stgbill.py
- HMH_202602_R1_INVDTL.csv
- HMH_202602_R1_PRTOUT.txt
- HMH_202602_R1_Correction_List.docx
