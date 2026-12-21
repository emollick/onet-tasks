KDIX RADAR EXTRACT - PPJSA SERVICE AREA - 22-23 SEP 2026
Prepared by T. Day, Data Systems, 6 Oct 2026

File        KDIX_N0B_1km_20260922-23.csv
Radar       KDIX (Fort Dix / Mount Holly NJ), 39.947 N 74.411 W, WSR-88D S-band
Product     N0B, super-resolution base reflectivity, lowest tilt (0.5 deg), dBZ
Period      2000Z 22 Sep to 1500Z 23 Sep 2026
Rows        one per volume scan received; scan_start_utc is UTC, vcp is the
            volume coverage pattern in use
Columns     R01C01 to R12C14, the 1 km cells in the Grid sheet of the gauge
            inventory workbook. Row 01 is the south edge, column 01 the west.
Values      mean of the gates in the cell (averaged as Z, then converted to
            dBZ, rounded to 0.5). Blank = below 5 dBZ.

Our LDM request line carries N0B only. We do not receive the NWS rainfall
products (DPR, DAA) or the dual-polarization fields for KDIX, so this is
reflectivity and not rainfall. Nothing has been converted, filtered or
adjusted.
