Joe,

The Q3 workbook and the FreightLeaf import file are finished. Total well-to-wheel (WTW) emissions are 217,573 kg, up 19,528 kg (+9.9%) on Q2, on 13.9% more ton-miles. The two files tie to each other, and the import passes the checks in FreightLeaf's spec. I haven't been able to test it on the platform itself.

**For Lisa on Cardwell:** They went from 37,905 to 55,909 kg (+47.5%).
- **Cause:** intermodal to Arlington was suspended, and 11 loads shipped 8/10 to 9/2 went by truck. That was worth **+15,647 kg**, 87% of their increase.
- **Without it:** they would have been up 6.2%. Rail loads resumed 9/10.
- **Backup:** the Arlington tab shows every load as shipped against the same load by rail.

**For Frances on B20:** It cut own-fleet WTW by **10,660 kg**, or 10.6%.
- **Coverage:** B20 was 73% of own-fleet gallons. The rest was regular diesel bought on the road.
- **Biogenic CO2:** 11,045 kg, reported separately as LE-014 requires.
- **Cost:** there's no yard diesel price in the folder, so I couldn't work out the premium. Each 10¢/gal of premium comes to about $55 per metric ton avoided.

Truckload (+38.5%), intermodal (-18.4%) and our internal moves (+27.1%) also passed the 10% mark. All three are explained in section G.

**When Lisa publishes,** the screen should show 1,262 rows, 1,262,220.650 tkm and 217,572.788 kg WTW.

**How I handled the data**
- I left out 25 cancelled lines.
- 13 delivered lines had no weight, so I used quantity × tare.
- The 790-gallon fill on unit 14 was reversed in the log and nets to zero.
- Hatcher & Sons isn't in SmartWay, so its 30 lines use the LE-014 default. Default factors are now 5.7% of the total, up from 2.7%.
- I added Q2 and change columns to section B, because LE-014 applies the 10% test to modes too.

**Before Monday**
1. Please fill in the issue date and name on the Inputs tab. I left them blank.
2. Why was intermodal suspended? The TMS only says "IM svc suspended", and Cardwell will ask.
3. Why did overflow-yard transfers go from 52 to 76 lines? The data doesn't say, and Frances may ask.

For January, the roll-forward steps are on the Read_Me tab. The Arlington split will need reworking for Q4, because it assumes the prior quarter was all rail.

Files are in output/:
- HCR_2026Q3_Transport_Emissions.xlsx
- HCRL_2026Q3_R1.csv
