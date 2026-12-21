# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Gs1Parser.kt

[Open the file](inputs/Gs1Parser.kt) · KT file, 4 KB

```
package com.dequindresystems.caseline.scan

import java.math.BigDecimal
import java.time.LocalDate

/*
 * CaseLine Scan 8.4.0  (handheld)
 * Both parsers ship in 8.4. ScanHandler picks one from the customer setting gs1_parser.
 * 8.3.x has Gs1ParserV1 only.
 */

private const val GS = '\u001D'

data class ParsedLabel(
    val gtin: String? = null,
    val netWeight: BigDecimal? = null,
    val lot: String? = null,
    val exp: String? = null,
    val serial: String? = null
) {
    companion object { val EMPTY = ParsedLabel() }
}

/** 8.3 parser, unchanged since 2019. */
object Gs1ParserV1 {
    private val LB_PER_KG = BigDecimal("2.20462")
    private val FIXED = mapOf("00" to 18, "01" to 14, "02" to 14, "11" to 6, "13" to 6, "15" to 6, "17" to 6, "20" to 2)
    private val VARIABLE = mapOf("10" to 20, "21" to 20, "37" to 8)

    fun parse(raw: String): ParsedLabel {
        val s = raw.removePrefix("]C1")
        var out = ParsedLabel()
        var p = 0
        while (p < s.length) {
            if (s[p] == GS) { p++; continue }
            val rest = s.substring(p)

            if ((rest.startsWith("310") || rest.startsWith("320")) && rest.length >= 10) {
                val w = BigDecimal(rest.substring(4, 10)).movePointLeft(2)
                out = out.copy(netWeight = if (rest.startsWith("310")) w * LB_PER_KG else w)
                p += 10
                continue
            }

            val ai = rest.take(2)
            val fixed = FIXED[ai]
            val variable = VARIABLE[ai]
            val value = when {
                fixed != null && rest.length >= 2 + fixed -> rest.substring(2, 2 + fixed)
                variable != null -> rest.drop(2).takeWhile { it != GS }.take(variable)
                else -> return out
            }
            out = when (ai) {
                "01" -> out.copy(gtin = value)
                "10" -> out.copy(lot = value)
                "15", "17" -> out.copy(exp = value)
                "21" -> out.copy(serial = value)
                else -> out
            }
            p += 2 + value.length
        }
        return out
    }
}

/** Table-driven parser, CL-4471. */
object Gs1ParserV2 {
    private data class Ai(val prefix: String, val aiLen: Int, val len: Int, val variable: Boolean = false, val kind: String = "")

    private val TABLE = listOf(
        Ai("00", 2, 18), Ai("01", 2, 14, kind = "gtin"), Ai("02", 2, 14),
        Ai("10", 2, 20, true, "lot"), Ai("21", 2, 20, true, "serial"), Ai("37", 2, 8, true),
        Ai("11", 2, 6, kind = "date"), Ai("13", 2, 6, kind = "date"),
        Ai("15", 2, 6, kind = "exp"), Ai("17", 2, 6, kind = "exp"), Ai("20", 2, 2),
        Ai("310", 4, 6, kind = "weight"), Ai("320", 4, 6, kind = "weight")
    )

    fun parse(raw: String): ParsedLabel {
        val s = raw.removePrefix("]C1")
        var out = ParsedLabel()
        var p = 0
        while (p < s.length) {
            if (s[p] == GS) { p++; continue }
            val rest = s.substring(p)
            val def = TABLE.firstOrNull { rest.startsWith(it.prefix) } ?: return out
            val body = rest.drop(def.aiLen)
            val value = if (def.variable) body.takeWhile { it != GS }.take(def.len) else body.take(def.len)
            if (!def.variable && value.length < def.len) return out

            out = when (def.kind) {
                "gtin"   -> out.copy(gtin = value)
                "lot"    -> out.copy(lot = value)
                "serial" -> out.copy(serial = value)
                "weight" -> out.copy(netWeight = BigDecimal(value).movePointLeft(rest[3].digitToInt()))
                "exp"    -> out.copy(exp = toDate(value).toString())
                "date"   -> { toDate(value); out }
                else     -> out
            }
            p += def.aiLen + value.length
        }
        return out
    }

    private fun toDate(yymmdd: String): LocalDate =
        LocalDate.of(2000 + yymmdd.substring(0, 2).toInt(), yymmdd.substring(2, 4).toInt(), yymmdd.substring(4, 6).toInt())
}
```

## ScanHandler\_8.3.6\_to\_8.4.0.diff

[Open the file](inputs/ScanHandler_8.3.6_to_8.4.0.diff) · DIFF file, 2 KB

```
diff --git a/scan/src/main/kotlin/com/dequindresystems/caseline/scan/ScanHandler.kt b/scan/src/main/kotlin/com/dequindresystems/caseline/scan/ScanHandler.kt
index 41c9e07..b7d20aa 100644
--- a/scan/src/main/kotlin/com/dequindresystems/caseline/scan/ScanHandler.kt
+++ b/scan/src/main/kotlin/com/dequindresystems/caseline/scan/ScanHandler.kt
@@ -1,37 +1,53 @@
 package com.dequindresystems.caseline.scan
 
 import java.math.BigDecimal
 import java.math.RoundingMode
 
 class ScanHandler(
     private val cfg: CustomerConfig,
     private val items: ItemCache,
     private val queue: PickQueue,
     private val screen: PickScreen
 ) {
+    private val LB_PER_KG = BigDecimal("2.20462")
+
     fun onScan(raw: String, line: PickLine) {
         val gtin = raw.removePrefix("]C1").substring(2, 16)
         val item = items.byGtin(gtin) ?: return screen.unknownItem(gtin)
 
-        val label = Gs1ParserV1.parse(raw)
-        var lbs = label.netWeight
+        val label = try {
+            if (cfg.gs1Parser == "v1") Gs1ParserV1.parse(raw) else Gs1ParserV2.parse(raw)
+        } catch (e: Exception) {
+            Log.w(TAG, "label parse failed", e)
+            ParsedLabel.EMPTY
+        }
+
+        var lbs = label.netWeight
+        if (lbs != null && item.labelUom == "KG") {
+            lbs = lbs * LB_PER_KG
+        }
         var source = WeightSource.BARCODE
 
         if (lbs == null) {
-            lbs = screen.promptWeight(item)          // "No weight on label - key weight"
-            source = WeightSource.KEYED
+            if (cfg.confirmMissingWeight) {
+                lbs = screen.promptWeight(item)      // "No weight on label - key weight"
+                source = WeightSource.KEYED
+            } else {
+                lbs = item.nominalWeight
+                source = WeightSource.NOMINAL
+            }
         }
 
         queue.add(
             Pick(
                 line = line,
                 raw = raw,
                 weightLb = lbs.setScale(2, RoundingMode.HALF_UP),
                 source = source,
                 lot = label.lot,
                 exp = label.exp
             )
         )
         screen.pickAccepted(item, lbs)
     }
 }
```

## customers\_and\_handhelds.xlsx

[Open the file](inputs/customers_and_handhelds.xlsx) · Excel workbook, 9 KB

**Sheet: Customers**

| customer\_id | customer | location | time\_zone | back\_office\_version | handheld\_ring | handheld\_8.4\_date | gs1\_parser | confirm\_missing\_weight |
|---|---|---|---|---|---|---|---|---|
| C1007 | Farnsworth Provision Co. | Detroit, MI | Eastern | 8.4.0 | 1 | 2026-07-20 | v2 | false |
| C1012 | Saginaw Valley Meats | Saginaw, MI | Eastern | 8.4.0 | 1 | 2026-07-20 | v2 | false |
| C1019 | Livernois Provision Supply | Detroit, MI | Eastern | 8.4.0 | 1 | 2026-07-20 | v2 | false |
| C1023 | St. Aubin Seafood | Detroit, MI | Eastern | 8.4.0 | 2 | 2026-07-27 | v2 | false |
| C1028 | Kowalczyk &amp; Daughters Meats | Hamtramck, MI | Eastern | 8.4.0 | 2 | 2026-07-27 | v2 | false |
| C1031 | Huron Valley Foodservice | Ypsilanti, MI | Eastern | 8.4.0 | 2 | 2026-07-27 | v2 | false |
| C1036 | Grand Traverse Game &amp; Meats | Traverse City, MI | Eastern | 8.4.0 | 2 | 2026-07-27 | v2 | false |
| C1040 | Bluewater Cheese &amp; Specialty | Port Huron, MI | Eastern | 8.4.0 | 3 | 2026-08-03 | v2 | false |
| C1044 | Lakeshore Poultry | Muskegon, MI | Eastern | 8.4.0 | 3 | 2026-08-03 | v2 | false |
| C1047 | Calumet Wholesale Meats | Hammond, IN | Central | 8.4.0 | 3 | 2026-08-03 | v2 | false |
| C1052 | Mack Avenue Packing | Detroit, MI | Eastern | 8.4.0 | 4 | 2026-08-24 (planned) | v2 | false |
| C1055 | Maumee Bay Provisions | Toledo, OH | Eastern | 8.4.0 | 4 | 2026-08-24 (planned) | v2 | false |
| C1058 | Tri-City Foods | Bay City, MI | Eastern | 8.4.0 | 4 | 2026-08-24 (planned) | v2 | false |
| C1061 | Straits Fish &amp; Provision | St. Ignace, MI | Eastern | 8.4.0 | 4 | 2026-08-24 (planned) | v2 | false |

**Sheet: Handhelds**

| device\_id | customer\_id | model | scanner\_profile | issued | app\_version | app\_updated\_at\_utc | last\_scan\_utc | note |
|---|---|---|---|---|---|---|---|---|
| HH-2046 | C1007 | Zebra TC52 | CL-GS1-07 | 2025-10-21 | 8.4.0 | 2026-07-20T01:38:00Z | 2026-08-14T08:50:15Z |   |
| HH-2051 | C1007 | Honeywell CT60 | CL-GS1-07 | 2025-11-13 | 8.4.0 | 2026-07-20T01:29:00Z | 2026-08-14T09:21:58Z |   |
| HH-2055 | C1007 | Zebra TC52 | CL-GS1-07 | 2025-05-04 | 8.4.0 | 2026-07-20T01:44:00Z | 2026-08-14T09:31:53Z |   |
| HH-2061 | C1007 | Honeywell CT60 | CL-GS1-07 | 2025-06-09 | 8.4.0 | 2026-07-20T01:58:00Z | 2026-08-14T09:38:31Z |   |
| HH-2062 | C1012 | Zebra TC52 | CL-GS1-07 | 2025-09-13 | 8.4.0 | 2026-07-20T01:16:00Z | 2026-08-14T09:20:28Z |   |
| HH-2063 | C1012 | Honeywell CT60 | CL-GS1-07 | 2025-02-06 | 8.4.0 | 2026-07-20T01:15:00Z | 2026-08-14T08:47:56Z |   |
| HH-2065 | C1012 | Zebra TC52 | CL-GS1-07 | 2025-08-26 | 8.4.0 | 2026-07-21T19:03:00Z | 2026-08-14T09:31:42Z |   |
| HH-2070 | C1019 | Zebra TC52 | CL-GS1-07 | 2025-06-23 | 8.4.0 | 2026-07-20T01:49:00Z | 2026-08-13T09:09:26Z |   |
| HH-2072 | C1019 | Zebra TC52 | CL-GS1-07 | 2025-03-11 | 8.4.0 | 2026-07-20T01:09:00Z | 2026-08-14T09:15:16Z |   |
| HH-2078 | C1019 | Zebra TC52 | CL-GS1-07 | 2025-06-17 | 8.4.0 | 2026-07-20T01:28:00Z | 2026-08-14T09:08:44Z |   |
| HH-2085 | C1023 | Honeywell CT60 | CL-GS1-07 | 2025-11-15 | 8.4.0 | 2026-07-27T01:03:00Z | 2026-08-14T09:03:08Z |   |
| HH-2089 | C1023 | Honeywell CT60 | DEFAULT | 2026-07-15 | 8.4.0 | 2026-07-27T01:10:00Z | 2026-08-13T09:34:49Z | RMA replacement, cracked screen |
| HH-2093 | C1023 | Zebra TC52 | CL-GS1-07 | 2025-05-25 | 8.4.0 | 2026-07-27T01:23:00Z | 2026-08-14T09:34:52Z |   |
| HH-2097 | C1023 | Zebra TC52 | DEFAULT | 2026-07-15 | 8.4.0 | 2026-07-27T01:20:00Z | 2026-08-14T09:43:07Z | RMA replacement, battery |
| HH-2100 | C1028 | Zebra TC52 | CL-GS1-07 | 2025-10-22 | 8.4.0 | 2026-07-27T01:01:00Z | 2026-08-14T09:28:31Z |   |
| HH-2103 | C1028 | Zebra TC52 | CL-GS1-07 | 2025-05-26 | 8.4.0 | 2026-07-27T01:58:00Z | 2026-08-12T08:40:05Z |   |
| HH-2107 | C1028 | Zebra TC52 | CL-GS1-07 | 2025-02-12 | 8.4.0 | 2026-07-27T01:39:00Z | 2026-08-14T09:45:30Z |   |
| HH-2114 | C1028 | Zebra TC52 | CL-GS1-07 | 2025-09-23 | 8.3.6 |   | 2026-08-14T09:52:40Z |   |
| HH-2119 | C1031 | Zebra TC52 | CL-GS1-07 | 2025-07-01 | 8.4.0 | 2026-07-27T01:01:00Z | 2026-08-14T09:09:06Z |   |
| HH-2123 | C1031 | Zebra TC52 | CL-GS1-07 | 2025-06-27 | 8.4.0 | 2026-07-27T01:40:00Z | 2026-08-14T10:09:39Z |   |
| HH-2127 | C1031 | Honeywell CT60 | CL-GS1-07 | 2025-09-09 | 8.4.0 | 2026-07-28T19:05:00Z | 2026-08-14T09:42:15Z |   |
| HH-2128 | C1031 | Zebra TC52 | CL-GS1-07 | 2025-05-07 | 8.4.0 | 2026-07-27T01:33:00Z | 2026-08-14T09:53:17Z |   |
| HH-2132 | C1036 | Zebra TC52 | CL-GS1-07 | 2025-07-20 | 8.4.0 | 2026-07-27T01:13:00Z | 2026-08-14T08:56:08Z |   |
| HH-2138 | C1036 | Zebra TC52 | CL-GS1-07 | 2025-08-04 | 8.4.0 | 2026-07-27T01:11:00Z | 2026-08-14T09:07:43Z |   |
| HH-2144 | C1040 | Zebra TC52 | CL-GS1-07 | 2025-04-13 | 8.4.0 | 2026-08-03T01:03:00Z | 2026-08-13T09:18:21Z |   |
| HH-2150 | C1040 | Zebra TC52 | CL-GS1-07 | 2025-05-27 | 8.4.0 | 2026-08-03T01:31:00Z | 2026-08-14T09:13:06Z |   |
| HH-2154 | C1040 | Zebra TC52 | CL-GS1-07 | 2025-08-24 | 8.4.0 | 2026-08-03T01:27:00Z | 2026-08-13T08:47:37Z |   |
| HH-2159 | C1044 | Zebra TC52 | CL-GS1-07 | 2025-04-28 | 8.4.0 | 2026-08-03T01:29:00Z | 2026-08-14T09:37:14Z |   |
| HH-2162 | C1044 | Zebra TC52 | CL-GS1-07 | 2025-10-05 | 8.4.0 | 2026-08-03T01:40:00Z | 2026-08-14T09:47:08Z |   |
| HH-2166 | C1044 | Zebra TC52 | CL-GS1-07 | 2025-08-26 | 8.4.0 | 2026-08-03T01:59:00Z | 2026-08-14T09:32:09Z |   |
| HH-2172 | C1044 | Honeywell CT60 | DEFAULT | 2026-06-30 | 8.4.0 | 2026-08-03T01:14:00Z | 2026-08-14T08:54:05Z | added for second shift |
| HH-2175 | C1047 | Zebra TC52 | CL-GS1-07 | 2025-11-14 | 8.4.0 | 2026-08-03T02:27:00Z | 2026-08-14T10:02:47Z |   |
| HH-2179 | C1047 | Honeywell CT60 | CL-GS1-07 | 2025-02-22 | 8.4.0 | 2026-08-03T02:29:00Z | 2026-08-14T10:38:59Z |   |
| HH-2180 | C1047 | Zebra TC52 | CL-GS1-07 | 2025-11-01 | 8.4.0 | 2026-08-04T20:12:00Z | 2026-08-14T10:27:24Z |   |
| HH-2184 | C1047 | Zebra TC52 | CL-GS1-07 | 2025-11-22 | 8.4.0 | 2026-08-03T02:19:00Z | 2026-08-13T10:00:48Z |   |
| HH-2190 | C1047 | Zebra TC52 | CL-GS1-07 | 2025-06-15 | 8.4.0 | 2026-08-03T02:11:00Z | 2026-08-14T10:13:28Z |   |
| HH-2191 | C1052 | Zebra TC52 | CL-GS1-07 | 2025-07-17 | 8.3.6 |   | 2026-08-14T09:33:26Z |   |
| HH-2198 | C1052 | Zebra TC52 | CL-GS1-07 | 2025-08-10 | 8.3.6 |   | 2026-08-13T08:58:43Z |   |
| HH-2205 | C1052 | Zebra TC52 | CL-GS1-07 | 2025-09-01 | 8.3.6 |   | 2026-08-14T09:21:36Z |   |
| HH-2207 | C1055 | Zebra TC52 | CL-GS1-07 | 2025-05-25 | 8.3.6 |   | 2026-08-14T09:22:10Z |   |
| HH-2209 | C1055 | Zebra TC52 | CL-GS1-07 | 2025-10-14 | 8.3.6 |   | 2026-08-14T09:31:32Z |   |
| HH-2211 | C1055 | Honeywell CT60 | CL-GS1-07 | 2025-04-28 | 8.3.6 |   | 2026-08-13T09:35:39Z |   |
| HH-2215 | C1055 | Zebra TC52 | CL-GS1-07 | 2025-02-07 | 8.3.6 |   | 2026-08-13T09:02:14Z |   |
| HH-2218 | C1058 | Zebra TC52 | CL-GS1-07 | 2025-02-18 | 8.3.6 |   | 2026-08-14T09:12:14Z |   |
| HH-2222 | C1058 | Honeywell CT60 | CL-GS1-07 | 2025-10-06 | 8.3.6 |   | 2026-08-14T08:52:24Z |   |
| HH-2227 | C1058 | Honeywell CT60 | CL-GS1-07 | 2025-03-04 | 8.3.6 |   | 2026-08-14T09:07:23Z |   |
| HH-2229 | C1061 | Zebra TC52 | CL-GS1-07 | 2025-06-27 | 8.3.6 |   | 2026-08-14T09:13:58Z |   |
| HH-2233 | C1061 | Zebra TC52 | CL-GS1-07 | 2025-03-18 | 8.3.6 |   | 2026-08-14T09:27:40Z |   |

## extract\_notes.txt

[Open the file](inputs/extract_notes.txt) · text, 2 KB

```
EXTRACT NOTES - catch weight pull
Igor Howell, run Mon 17 Aug 2026, 6:40 pm

Covers all 14 customers on CaseLine, catch-weight items only, picks and invoices
Mon 13 July to Fri 14 August 2026. 13 July is as far back as the live store goes.
Older picks are in the archive, I need a day's notice to restore.

scan_log_...csv         one row per message from a handheld
  event_id              made on the handheld at the trigger pull. A handheld that does not
                        get an ack sends the same event again. Back office bills it once.
  scanned_at_utc        handheld clock, UTC
  received_at_utc       when it reached us, UTC
  invoice_no, line_no   the line the case was billed on
  raw_barcode           exactly what the scanner handed the app. ASCII 29 is written {GS}
                        because the raw character breaks the csv.
  weight_lb             what went to the invoice, pounds
  weight_source         BARCODE read from the label, KEYED typed by the picker,
                        NOMINAL taken from nominal_weight_lb on the item
  lot, exp              what the app stored, as text
  status                PICKED, or VOID if the picker backed the case out (not billed)

invoice_lines_...csv    as first billed. ext_amount = billed_weight_lb x price_per_lb.
                        Prices differ by bill-to, so use the line, not the item list price.

invoice_adjustments.csv credits and rebills our customers keyed themselves against those
                        lines, to end of day 14 Aug. Deltas, so negative is a credit.
                        Reasons: WT weight, DMG damaged, SHT short, PRC price.

item_master.xlsx        items, the GTIN cross reference and the item change log, as of
                        17 Aug. Any number of GTINs can point at one item code.

customers_and_handhelds.xlsx
                        Back office went to 8.4.0 for everybody on Sun 19 July. Handhelds
                        go by ring. A handheld picks up its new build the next time it is
                        docked after the ring opens. scanner_profile is whatever was typed
                        in when the unit was issued.

Open a csv in Excel with raw_barcode, gtin and item_code as text or it will eat them.
```

## huron\_valley\_scale\_check.xlsx

[Open the file](inputs/huron_valley_scale_check.xlsx) · Excel workbook, 8 KB

**Sheet: Thurs 8-6**

| HURON VALLEY FOODSERVICE  -  dock scale check, Thurs 8/6 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 18 cases set on the floor scale at the dock before they went on the truck. Scale certified 3/26, reads to 0.1 |   |   |   |   |   |   |   |
| Invoice | Line | Item | Description | Our scale lb | Your invoice lb | Diff | Note |
| 71226 | 1 | 120033 | PORK BACK RIB 2.0 | 37.8 | 36.2 | 1.6 |   |
| 71226 | 1 | 120033 | PORK BACK RIB 2.0 | 36.3 | 34.63 | 1.67 |   |
| 71226 | 2 | 110045 | BEEF CHUCK ROLL 116A | 61 | 58.7 | 2.3 |   |
| 71226 | 2 | 110045 | BEEF CHUCK ROLL 116A | 62.9 | 60.5 | 2.4 |   |
| 71228 | 2 | 110045 | BEEF CHUCK ROLL 116A | 58.8 | 56.49 | 2.31 |   |
| 71228 | 2 | 110045 | BEEF CHUCK ROLL 116A | 77.1 | 74.73 | 2.37 |   |
| 71228 | 3 | 140020 | CHICKEN BRST BNLS | 40.1 | 39.01 | 1.09 |   |
| 71231 | 1 | 110077 | BEEF BRISKET 120 | 60.4 | 58.11 | 2.29 |   |
| 71231 | 1 | 110077 | BEEF BRISKET 120 | 71.8 | 69.39 | 2.41 |   |
| 71232 | 3 | 110062 | BEEF STRIPLOIN 180 CH | 52.5 | 50.17 | 2.33 |   |
| 71232 | 3 | 110062 | BEEF STRIPLOIN 180 CH | 60.4 | 58.07 | 2.33 |   |
| 71233 | 1 | 140020 | CHICKEN BRST BNLS | 42 | 40.91 | 1.09 |   |
| 71236 | 1 | 120014 | PORK BUTT B/I CDN | 66.3 | 29.34 | 36.96 | wrote down wrong? |
| 71236 | 2 | 110077 | BEEF BRISKET 120 | 51.5 | 49.29 | 2.21 |   |
| 71236 | 2 | 110077 | BEEF BRISKET 120 | 83.1 | 80.83 | 2.27 |   |
| 71236 | 3 | 130008 | VEAL LEG TBS CDN | 49.8 | 21.79 | 28.01 | wrote down wrong? |
| 71236 | 4 | 120010 | PORK LOIN BNLS | 58.8 | 57.28 | 1.52 |   |
| 71236 | 4 | 120010 | PORK LOIN BNLS | 57.3 | 55.77 | 1.53 |   |
|   |   |   | All 18 are heavier than what you billed. Please fix and tell us what to credit. |   |   |   |   |

## invoice\_adjustments.csv

[Open the file](inputs/invoice_adjustments.csv) · CSV table, 9 KB

| adj\_no | customer\_id | adj\_date | invoice\_no | line\_no | reason | weight\_delta\_lb | amount\_delta | memo |
|---|---|---|---|---|---|---|---|---|
| ADJ-30417 | C1007 | 2026-07-16 | 37200 | 1 | SHT | -28.01 | -57.42 | missed at drop |
| ADJ-30421 | C1012 | 2026-07-16 | 25120 | 3 | SHT | -72.64 | -355.21 | short 1 cs |
| ADJ-30423 | C1028 | 2026-07-16 | 31912 | 3 | PRC | 0.00 | -27.10 | old price |
| ADJ-30427 | C1031 | 2026-07-16 | 70996 | 2 | SHT | -35.54 | -168.82 | missed at drop |
| ADJ-30429 | C1040 | 2026-07-17 | 56620 | 4 | SHT | -46.65 | -142.28 | not on truck |
| ADJ-30433 | C1052 | 2026-07-17 | 31882 | 2 | PRC | 0.00 | -8.60 | contract price |
| ADJ-30435 | C1007 | 2026-07-20 | 37206 | 3 | SHT | -67.06 | -142.17 | not on truck |
| ADJ-30439 | C1019 | 2026-07-20 | 57557 | 3 | SHT | -47.17 | -483.02 | short 1 cs |
| ADJ-30441 | C1019 | 2026-07-20 | 57558 | 3 | SHT | -38.97 | -35.85 | missed at drop |
| ADJ-30445 | C1031 | 2026-07-20 | 71041 | 3 | PRC | 0.00 | -21.82 | old price |
| ADJ-30447 | C1040 | 2026-07-20 | 56630 | 1 | PRC | 0.00 | -4.93 | old price |
| ADJ-30451 | C1044 | 2026-07-20 | 39508 | 2 | SHT | -40.88 | -39.65 | missed at drop |
| ADJ-30453 | C1047 | 2026-07-20 | 69627 | 1 | SHT | -40.18 | -149.47 | short 1 cs |
| ADJ-30457 | C1052 | 2026-07-20 | 31904 | 3 | SHT | -64.96 | -371.57 | missed at drop |
| ADJ-30459 | C1007 | 2026-07-21 | 37235 | 3 | PRC | 0.00 | -28.87 | contract price |
| ADJ-30463 | C1023 | 2026-07-21 | 51557 | 4 | SHT | -28.10 | -251.78 | short 1 cs |
| ADJ-30465 | C1031 | 2026-07-22 | 71075 | 2 | PRC | 0.00 | -7.32 | contract price |
| ADJ-30469 | C1031 | 2026-07-22 | 71046 | 1 | SHT | -63.18 | -132.68 | missed at drop |
| ADJ-30471 | C1012 | 2026-07-23 | 25167 | 1 | SHT | -85.90 | -356.49 | short 1 cs |
| ADJ-30475 | C1023 | 2026-07-23 | 51579 | 1 | PRC | 0.00 | -12.16 | old price |
| ADJ-30477 | C1023 | 2026-07-23 | 51565 | 2 | DMG | -43.02 | -73.13 | torn vac bag |
| ADJ-30481 | C1023 | 2026-07-23 | 51563 | 1 | DMG | -30.84 | -318.89 | temp reject |
| ADJ-30483 | C1031 | 2026-07-23 | 71086 | 2 | DMG | -40.49 | -125.52 | crushed case |
| ADJ-30487 | C1040 | 2026-07-23 | 56645 | 1 | SHT | -48.84 | -140.17 | short 1 cs |
| ADJ-30489 | C1047 | 2026-07-23 | 69653 | 1 | SHT | -63.40 | -140.75 | not on truck |
| ADJ-30493 | C1019 | 2026-07-24 | 57580 | 1 | PRC | 0.00 | -21.12 | contract price |
| ADJ-30495 | C1040 | 2026-07-24 | 56666 | 1 | SHT | -42.52 | -135.64 | not on truck |
| ADJ-30499 | C1052 | 2026-07-24 | 31910 | 1 | PRC | 0.00 | -6.68 | price per quote |
| ADJ-30501 | C1052 | 2026-07-24 | 31930 | 1 | DMG | -69.06 | -159.53 | leaker |
| ADJ-30505 | C1055 | 2026-07-24 | 81362 | 1 | DMG | -41.29 | -139.15 | leaker |
| ADJ-30507 | C1012 | 2026-07-27 | 25181 | 3 | DMG | -42.09 | -68.19 | temp reject |
| ADJ-30511 | C1028 | 2026-07-27 | 32000 | 2 | SHT | -28.18 | -50.16 | short 1 cs |
| ADJ-30513 | C1031 | 2026-07-27 | 71085 | 3 | DMG | -39.68 | -123.01 | temp reject |
| ADJ-30517 | C1055 | 2026-07-27 | 81371 | 1 | PRC | 0.00 | -17.01 | old price |
| ADJ-30519 | C1044 | 2026-07-28 | 39560 | 1 | PRC | 0.00 | -5.92 | price per quote |
| ADJ-30523 | C1019 | 2026-07-30 | 57613 | 1 | SHT | -39.83 | -131.84 | short 1 cs |
| ADJ-30525 | C1047 | 2026-07-31 | 69725 | 1 | DMG | -57.75 | -184.22 | leaker |
| ADJ-30529 | C1047 | 2026-07-31 | 69724 | 1 | DMG | -62.65 | -337.06 | leaker |
| ADJ-30531 | C1055 | 2026-07-31 | 81408 | 1 | PRC | 0.00 | -20.12 | price per quote |
| ADJ-30535 | C1019 | 2026-08-03 | 57631 | 1 | PRC | 0.00 | -2.09 | old price |
| ADJ-30537 | C1036 | 2026-08-03 | 33974 | 1 | DMG | -47.63 | -503.93 | temp reject |
| ADJ-30541 | C1044 | 2026-08-03 | 39613 | 4 | SHT | -40.20 | -127.43 | not on truck |
| ADJ-30543 | C1047 | 2026-08-04 | 69761 | 1 | DMG | -57.16 | -168.62 | temp reject |
| ADJ-30547 | C1031 | 2026-08-05 | 71207 | 1 | PRC | 0.00 | -15.63 | old price |
| ADJ-30549 | C1040 | 2026-08-05 | 56755 | 3 | SHT | -42.33 | -104.98 | not on truck |
| ADJ-30553 | C1007 | 2026-08-06 | 37377 | 1 | WT | 150.52 | 194.17 | kg box, rebilled |
| ADJ-30555 | C1007 | 2026-08-06 | 37377 | 2 | WT | 58.24 | 168.32 | kg box, rebilled |
| ADJ-30559 | C1007 | 2026-08-06 | 37379 | 2 | WT | 37.49 | 82.11 | kg box, rebilled |
| ADJ-30561 | C1007 | 2026-08-06 | 37379 | 3 | WT | 17.43 | 60.14 | kg box, rebilled |
| ADJ-30565 | C1007 | 2026-08-06 | 37380 | 1 | WT | 107.21 | 246.59 | kg box, rebilled |
| ADJ-30567 | C1007 | 2026-08-06 | 37382 | 2 | WT | 125.97 | 522.77 | kg box, rebilled |
| ADJ-30571 | C1007 | 2026-08-06 | 37385 | 2 | WT | 60.15 | 77.59 | kg box, rebilled |
| ADJ-30573 | C1007 | 2026-08-06 | 37398 | 3 | SHT | -64.15 | -339.35 | short 1 cs |
| ADJ-30577 | C1019 | 2026-08-06 | 57662 | 2 | DMG | -70.58 | -166.57 | crushed case |
| ADJ-30579 | C1044 | 2026-08-06 | 39630 | 1 | DMG | -40.47 | -36.42 | torn vac bag |
| ADJ-30583 | C1055 | 2026-08-06 | 81470 | 1 | PRC | 0.00 | -28.79 | old price |
| ADJ-30585 | C1028 | 2026-08-07 | 32092 | 3 | SHT | -34.61 | -178.24 | missed at drop |
| ADJ-30589 | C1031 | 2026-08-07 | 71215 | 3 | WT | -11.5 | -110.40 | floor scale diff |
| ADJ-30591 | C1031 | 2026-08-07 | 71224 | 1 | WT | -2.3 | -13.98 | floor scale diff |

… (79 more rows in the original file)

## invoice\_lines\_2026-07-13\_to\_2026-08-14.csv

[Open the file](inputs/invoice_lines_2026-07-13_to_2026-08-14.csv) · CSV table, 333 KB

| customer\_id | invoice\_no | line\_no | invoice\_date | bill\_to | item\_code | description | cases | billed\_weight\_lb | price\_per\_lb | ext\_amount |
|---|---|---|---|---|---|---|---|---|---|---|
| C1007 | 37174 | 1 | 2026-07-13 | Bagley Grill | P1022 | Pork sparerib 3.5 dn | 1 | 35.67 | 3.62 | 129.13 |
| C1007 | 37174 | 2 | 2026-07-13 | Bagley Grill | P1010 | Pork loin bnls strap-on | 4 | 217.38 | 3.03 | 658.66 |
| C1007 | 37177 | 1 | 2026-07-13 | Westgate Fresh Market | B2025 | Beef knuckle pld 167A | 3 | 177.85 | 4.70 | 835.90 |
| C1007 | 37177 | 2 | 2026-07-13 | Westgate Fresh Market | P1010 | Pork loin bnls strap-on | 3 | 169.00 | 2.80 | 473.20 |
| C1007 | 37178 | 1 | 2026-07-13 | Old Mill Pub | P1010 | Pork loin bnls strap-on | 6 | 337.74 | 2.89 | 976.07 |
| C1007 | 37178 | 2 | 2026-07-13 | Old Mill Pub | B2010 | Beef chuck roll 116A CH | 3 | 203.74 | 5.45 | 1110.38 |
| C1007 | 37178 | 3 | 2026-07-13 | Old Mill Pub | P1060 | Pork loin back ribs 2.0 dn | 3 | 105.71 | 5.10 | 539.12 |
| C1007 | 37178 | 4 | 2026-07-13 | Old Mill Pub | P1041 | Pork shoulder picnic | 1 | 59.17 | 1.69 | 100.00 |
| C1007 | 37181 | 1 | 2026-07-13 | Bayside Market | B2025 | Beef knuckle pld 167A | 3 | 169.79 | 5.09 | 864.23 |
| C1007 | 37181 | 2 | 2026-07-13 | Bayside Market | P1015 | Pork butt b/i 1/4 trim | 4 | 260.65 | 2.30 | 599.50 |
| C1007 | 37184 | 1 | 2026-07-13 | Railroad St Deli | P1015 | Pork butt b/i 1/4 trim | 1 | 63.47 | 2.19 | 139.00 |
| C1007 | 37184 | 2 | 2026-07-13 | Railroad St Deli | P1022 | Pork sparerib 3.5 dn | 2 | 68.73 | 3.45 | 237.12 |
| C1007 | 37186 | 1 | 2026-07-13 | Old Mill Pub | B2010 | Beef chuck roll 116A CH | 2 | 127.45 | 5.45 | 694.60 |
| C1007 | 37186 | 2 | 2026-07-13 | Old Mill Pub | P1034 | Pork tenderloin cov | 3 | 120.83 | 3.69 | 445.86 |
| C1007 | 37186 | 3 | 2026-07-13 | Old Mill Pub | P1030 | Pork belly skinless 13/15 | 3 | 180.25 | 3.95 | 711.99 |
| C1012 | 25112 | 1 | 2026-07-13 | Main St Catering | 20210 | BNLS LOIN | 3 | 177.08 | 3.04 | 538.32 |
| C1012 | 25112 | 2 | 2026-07-13 | Main St Catering | 10110 | CHUCK ROLL CH | 2 | 133.65 | 5.51 | 736.41 |
| C1012 | 25114 | 1 | 2026-07-13 | Lafayette Smokehouse | 40405 | FRYER WOG 3.5 | 1 | 45.73 | 1.62 | 74.08 |
| C1012 | 25114 | 2 | 2026-07-13 | Lafayette Smokehouse | 10110 | CHUCK ROLL CH | 6 | 354.67 | 5.35 | 1897.48 |
| C1012 | 25116 | 1 | 2026-07-13 | Orchard Grill | 30325 | SMKD HAM BI | 2 | 84.80 | 3.45 | 292.56 |
| C1012 | 25116 | 2 | 2026-07-13 | Orchard Grill | 20230 | BUTTS BI | 1 | 71.44 | 2.32 | 165.74 |
| C1012 | 25117 | 1 | 2026-07-13 | Harbor School District | 20230 | BUTTS BI | 4 | 264.95 | 2.36 | 625.28 |
| C1012 | 25118 | 1 | 2026-07-13 | Orchard Grill | 10125 | INSIDE RND 168 | 3 | 198.08 | 4.89 | 968.61 |
| C1012 | 25120 | 1 | 2026-07-13 | Main St Catering | 40405 | FRYER WOG 3.5 | 2 | 87.80 | 1.67 | 146.63 |
| C1012 | 25120 | 2 | 2026-07-13 | Main St Catering | 10110 | CHUCK ROLL CH | 5 | 320.77 | 5.51 | 1767.44 |
| C1012 | 25120 | 3 | 2026-07-13 | Main St Catering | 10125 | INSIDE RND 168 | 1 | 72.64 | 4.89 | 355.21 |
| C1019 | 57519 | 1 | 2026-07-13 | Bayside Senior Living | LB115 | Beef chuck clod | 3 | 20.04 | 4.20 | 84.17 |
| C1019 | 57519 | 2 | 2026-07-13 | Bayside Senior Living | LB100 | Beef ribeye 112A CH | 4 | 213.51 | 11.85 | 2530.09 |
| C1019 | 57521 | 1 | 2026-07-13 | Pine Knob Tavern | LP200 | Pork butt | 1 | 69.81 | 2.29 | 159.86 |
| C1019 | 57521 | 2 | 2026-07-13 | Pine Knob Tavern | LC300 | Chicken leg qtr | 4 | 159.47 | 0.92 | 146.71 |
| C1019 | 57523 | 1 | 2026-07-13 | Lafayette Tavern | LC300 | Chicken leg qtr | 6 | 241.77 | 0.89 | 215.18 |
| C1019 | 57523 | 2 | 2026-07-13 | Lafayette Tavern | LB100 | Beef ribeye 112A CH | 2 | 101.61 | 11.49 | 1167.50 |
| C1019 | 57523 | 3 | 2026-07-13 | Lafayette Tavern | LC310 | Chicken breast bnls | 1 | 41.17 | 3.06 | 125.98 |
| C1019 | 57526 | 1 | 2026-07-13 | Michigan Ave Coney Island | LB130 | Beef striploin 180 | 1 | 53.01 | 9.46 | 501.47 |
| C1019 | 57526 | 2 | 2026-07-13 | Michigan Ave Coney Island | LP210 | Pork back rib | 1 | 35.26 | 5.04 | 177.71 |
| C1019 | 57528 | 1 | 2026-07-13 | Michigan Ave Coney Island | LP210 | Pork back rib | 1 | 40.26 | 5.04 | 202.91 |
| C1019 | 57528 | 2 | 2026-07-13 | Michigan Ave Coney Island | LB100 | Beef ribeye 112A CH | 2 | 114.40 | 11.49 | 1314.46 |
| C1019 | 57528 | 3 | 2026-07-13 | Michigan Ave Coney Island | LC300 | Chicken leg qtr | 1 | 40.47 | 0.89 | 36.02 |
| C1023 | 51485 | 1 | 2026-07-13 | Old Mill Tavern | SAL-ATL-FIL | Atlantic salmon fillet D-trim | 3 | 93.49 | 10.15 | 948.92 |
| C1023 | 51485 | 2 | 2026-07-13 | Old Mill Tavern | LKT-WHL | Lake trout whole fresh | 4 | 171.40 | 6.08 | 1042.11 |
| C1023 | 51485 | 3 | 2026-07-13 | Old Mill Tavern | WHF-WHL | Whitefish whole fresh | 3 | 144.70 | 5.41 | 782.83 |
| C1023 | 51488 | 1 | 2026-07-13 | Lafayette Smokehouse | WHF-WHL | Whitefish whole fresh | 2 | 96.80 | 4.93 | 477.22 |
| C1023 | 51488 | 2 | 2026-07-13 | Lafayette Smokehouse | SAL-ATL-FIL | Atlantic salmon fillet D-trim | 6 | 185.43 | 9.26 | 1717.08 |
| C1023 | 51488 | 3 | 2026-07-13 | Lafayette Smokehouse | SMLT-DRS | Smelt dressed | 4 | 96.09 | 3.85 | 369.95 |
| C1023 | 51490 | 1 | 2026-07-13 | Bagley Catering | WHF-WHL | Whitefish whole fresh | 2 | 84.00 | 5.09 | 427.56 |
| C1023 | 51490 | 2 | 2026-07-13 | Bagley Catering | SAL-ATL-FIL | Atlantic salmon fillet D-trim | 6 | 190.80 | 9.55 | 1822.14 |
| C1023 | 51493 | 1 | 2026-07-13 | Old Mill Tavern | SAL-ATL-FIL | Atlantic salmon fillet D-trim | 4 | 126.20 | 10.15 | 1280.93 |
| C1023 | 51493 | 2 | 2026-07-13 | Old Mill Tavern | PER-FIL | Lake perch fillet | 1 | 21.83 | 16.43 | 358.67 |
| C1023 | 51493 | 3 | 2026-07-13 | Old Mill Tavern | LKT-WHL | Lake trout whole fresh | 1 | 44.00 | 6.08 | 267.52 |
| C1023 | 51494 | 1 | 2026-07-13 | Courthouse Deli | SMLT-DRS | Smelt dressed | 5 | 122.14 | 4.22 | 515.43 |
| C1023 | 51494 | 2 | 2026-07-13 | Courthouse Deli | CHX-WOG | Chicken WOG 3.5 | 6 | 245.89 | 1.70 | 418.01 |
| C1023 | 51494 | 3 | 2026-07-13 | Courthouse Deli | WHF-WHL | Whitefish whole fresh | 4 | 189.30 | 5.41 | 1024.11 |
| C1023 | 51494 | 4 | 2026-07-13 | Courthouse Deli | SAL-ATL-FIL | Atlantic salmon fillet D-trim | 4 | 122.04 | 10.15 | 1238.71 |
| C1028 | 31885 | 1 | 2026-07-13 | Jefferson Super Foods | K-601 | Back ribs | 2 | 65.30 | 5.56 | 363.07 |
| C1028 | 31886 | 1 | 2026-07-13 | Union Deli | K-401 | Pork trim 72% (kielbasa) | 2 | 109.68 | 1.36 | 149.16 |
| C1028 | 31887 | 1 | 2026-07-13 | Union Deli | K-510 | Beef brisket | 4 | 279.35 | 6.03 | 1684.48 |
| C1028 | 31887 | 2 | 2026-07-13 | Union Deli | K-502 | Beef clod 114 | 1 | 6.51 | 4.22 | 27.47 |
| C1028 | 31890 | 1 | 2026-07-13 | Lafayette Pub | K-502 | Beef clod 114 | 1 | 6.94 | 4.10 | 28.45 |
| C1028 | 31890 | 2 | 2026-07-13 | Lafayette Pub | K-404 | Pork butt CT | 5 | 323.42 | 2.15 | 695.35 |

… (3,844 more rows in the original file)

## item\_master.xlsx

[Open the file](inputs/item_master.xlsx) · Excel workbook, 15 KB

**Sheet: Items**

| customer\_id | item\_code | description | price\_uom | nominal\_weight\_lb | list\_price\_per\_lb | label\_uom |
|---|---|---|---|---|---|---|
| C1007 | P1010 | Pork loin bnls strap-on | LB | 56 | 2.89 | KG |
| C1007 | P1015 | Pork butt b/i 1/4 trim | LB | 66 | 2.19 | KG |
| C1007 | P1022 | Pork sparerib 3.5 dn | LB | 34 | 3.45 | KG |
| C1007 | P1030 | Pork belly skinless 13/15 | LB | 58 | 3.95 | KG |
| C1007 | P1034 | Pork tenderloin cov | LB | 40 | 3.69 | KG |
| C1007 | P1041 | Pork shoulder picnic | LB | 62 | 1.69 | KG |
| C1007 | P1048 | Pork trim 72/28 | LB | 55 | 1.29 | KG |
| C1007 | P1052 | Pork hock ctr cut | LB | 30 | 1.95 | KG |
| C1007 | P1060 | Pork loin back ribs 2.0 dn | LB | 36 | 5.1 | KG |
| C1007 | B2010 | Beef chuck roll 116A CH | LB | 64 | 5.45 |   |
| C1007 | B2025 | Beef knuckle pld 167A | LB | 58 | 4.85 |   |
| C1007 | B2040 | Beef brisket 120 CH | LB | 68 | 5.95 |   |
| C1012 | 10110 | CHUCK ROLL CH | LB | 64 | 5.35 |   |
| C1012 | 10125 | INSIDE RND 168 | LB | 66 | 4.75 |   |
| C1012 | 10140 | SHLDR CLOD 114 | LB | 70 | 4.15 |   |
| C1012 | 20210 | BNLS LOIN | LB | 58 | 2.95 |   |
| C1012 | 20230 | BUTTS BI | LB | 68 | 2.25 |   |
| C1012 | 30310 | RING BOLOGNA 10/2.5 | LB | 26 | 4.6 |   |
| C1012 | 30325 | SMKD HAM BI | LB | 48 | 3.35 |   |
| C1012 | 40405 | FRYER WOG 3.5 | LB | 44 | 1.62 |   |
| C1019 | LB100 | Beef ribeye 112A CH | LB | 56 | 11.85 |   |
| C1019 | LB115 | Beef chuck clod | LB | 70 | 4.2 |   |
| C1019 | LB130 | Beef striploin 180 | LB | 52 | 9.75 |   |
| C1019 | LP200 | Pork butt | LB | 68 | 2.29 |   |
| C1019 | LP210 | Pork back rib | LB | 36 | 5.2 |   |
| C1019 | LC300 | Chicken leg qtr | LB | 40 | 0.92 |   |
| C1019 | LC310 | Chicken breast bnls | LB | 41 | 3.15 |   |
| C1023 | SAL-ATL-FIL | Atlantic salmon fillet D-trim | LB | 35 | 9.85 |   |
| C1023 | WAL-FIL-6/8 | Walleye fillet 6/8 skin-on | LB | 24 | 13.4 |   |
| C1023 | PER-FIL | Lake perch fillet | LB | 22 | 15.95 |   |
| C1023 | COD-LOIN | Cod loin 8oz+ frozen | LB | 30 | 8.7 |   |
| C1023 | SMLT-DRS | Smelt dressed | LB | 25 | 4.1 |   |
| C1023 | WHF-WHL | Whitefish whole fresh | LB | 50 | 5.25 |   |
| C1023 | LKT-WHL | Lake trout whole fresh | LB | 45 | 5.9 |   |
| C1023 | CHX-WOG | Chicken WOG 3.5 | LB | 44 | 1.65 |   |
| C1028 | K-401 | Pork trim 72% (kielbasa) | LB | 55 | 1.32 |   |
| C1028 | K-404 | Pork butt CT | LB | 66 | 2.15 |   |
| C1028 | K-410 | Pork belly | LB | 58 | 3.9 |   |
| C1028 | K-415 | Pork hocks | LB | 30 | 1.89 |   |
| C1028 | K-502 | Beef clod 114 | LB | 70 | 4.1 |   |
| C1028 | K-505 | Beef plate navel | LB | 62 | 3.6 |   |
| C1028 | K-510 | Beef brisket | LB | 68 | 5.85 |   |
| C1028 | K-601 | Back ribs | LB | 36 | 5.15 |   |
| C1031 | 110045 | BEEF CHUCK ROLL 116A | LB | 64 | 5.4 |   |
| C1031 | 110062 | BEEF STRIPLOIN 180 CH | LB | 52 | 9.6 |   |
| C1031 | 110077 | BEEF BRISKET 120 | LB | 68 | 5.9 |   |
| C1031 | 120010 | PORK LOIN BNLS | LB | 58 | 2.92 |   |
| C1031 | 120014 | PORK BUTT B/I CDN | LB | 66 | 2.1 |   |
| C1031 | 120033 | PORK BACK RIB 2.0 | LB | 36 | 5.05 |   |
| C1031 | 130008 | VEAL LEG TBS CDN | LB | 48 | 8.95 |   |
| C1031 | 140020 | CHICKEN BRST BNLS | LB | 41 | 3.1 |   |
| C1036 | GT-01 | Beef ribeye CH | LB | 56 | 11.95 |   |
| C1036 | GT-04 | Beef striploin | LB | 52 | 9.8 |   |
| C1036 | GT-11 | Pork loin bnls | LB | 58 | 2.99 |   |
| C1036 | GT-20 | Smoked ham b/i | LB | 44 | 3.45 |   |
| C1036 | GT-31 | Chicken breast | LB | 41 | 3.2 |   |
| C1040 | CH-110 | Mozzarella LMWM loaf 8/6 | LB | 48 | 2.62 |   |
| C1040 | CH-118 | Provolone smkd 4/12 | LB | 50 | 3.05 |   |
| C1040 | CH-125 | Muenster 6/5 | LB | 30 | 3.1 |   |

… (47 more rows in the original file)

**Sheet: GTIN xref**

| customer\_id | item\_code | gtin | packer |
|---|---|---|---|
| C1007 | P1010 | 90843710010135 | Erie Shore Pork, Leamington ON |
| C1007 | P1010 | 90827916010175 | Cass Prairie Pork, Atlantic IA |
| C1007 | P1015 | 90843710010517 | Erie Shore Pork, Leamington ON |
| C1007 | P1015 | 90827916010397 | Cass Prairie Pork, Atlantic IA |
| C1007 | P1022 | 90653765010116 | Pinery Meats, Exeter ON |
| C1007 | P1022 | 90827916010441 | Cass Prairie Pork, Atlantic IA |
| C1007 | P1030 | 90843710010685 | Erie Shore Pork, Leamington ON |
| C1007 | P1034 | 90653765010345 | Pinery Meats, Exeter ON |
| C1007 | P1041 | 90843710010340 | Erie Shore Pork, Leamington ON |
| C1007 | P1048 | 90653765010512 | Pinery Meats, Exeter ON |
| C1007 | P1052 | 90843710010654 | Erie Shore Pork, Leamington ON |
| C1007 | P1060 | 90827916010342 | Cass Prairie Pork, Atlantic IA |
| C1007 | B2010 | 90703910010222 | Platte Fork Beef, Lexington NE |
| C1007 | B2025 | 90703910010130 | Platte Fork Beef, Lexington NE |
| C1007 | B2040 | 90703910011021 | Platte Fork Beef, Lexington NE |
| C1012 | 10110 | 90703910010222 | Platte Fork Beef, Lexington NE |
| C1012 | 10125 | 90703910010338 | Platte Fork Beef, Lexington NE |
| C1012 | 10140 | 90764152010135 | Redwillow Beef, Garden City KS |
| C1012 | 20210 | 90827916010175 | Cass Prairie Pork, Atlantic IA |
| C1012 | 20230 | 90827916010397 | Cass Prairie Pork, Atlantic IA |
| C1012 | 30310 | 90748352010263 | Ogemaw Country Meats, West Branch MI |
| C1012 | 30325 | 90748352010133 | Ogemaw Country Meats, West Branch MI |
| C1012 | 40405 | 90304832010118 | Thornapple Poultry, Hastings MI |
| C1019 | LB100 | 90703910010444 | Platte Fork Beef, Lexington NE |
| C1019 | LB115 | 90764152010135 | Redwillow Beef, Garden City KS |
| C1019 | LB130 | 90703910010659 | Platte Fork Beef, Lexington NE |
| C1019 | LP200 | 90827916010397 | Cass Prairie Pork, Atlantic IA |
| C1019 | LP210 | 90827916010342 | Cass Prairie Pork, Atlantic IA |
| C1019 | LC300 | 90304832010347 | Thornapple Poultry, Hastings MI |
| C1019 | LC310 | 90304832010514 | Thornapple Poultry, Hastings MI |
| C1023 | SAL-ATL-FIL | 90387308010133 | Sandusky Bay Fisheries, Sandusky OH |
| C1023 | WAL-FIL-6/8 | 90387308010447 | Sandusky Bay Fisheries, Sandusky OH |
| C1023 | PER-FIL | 90387308010331 | Sandusky Bay Fisheries, Sandusky OH |
| C1023 | COD-LOIN | 90387308010553 | Sandusky Bay Fisheries, Sandusky OH |
| C1023 | SMLT-DRS | 90387308010225 | Sandusky Bay Fisheries, Sandusky OH |
| C1023 | WHF-WHL | 90805799010345 | North Channel Fish Co-op, Cedarville MI |
| C1023 | LKT-WHL | 90805799010178 | North Channel Fish Co-op, Cedarville MI |
| C1023 | CHX-WOG | 90304832010118 | Thornapple Poultry, Hastings MI |
| C1028 | K-401 | 90653765010512 | Pinery Meats, Exeter ON |
| C1028 | K-404 | 90843710010517 | Erie Shore Pork, Leamington ON |
| C1028 | K-410 | 90843710010685 | Erie Shore Pork, Leamington ON |
| C1028 | K-415 | 90843710010654 | Erie Shore Pork, Leamington ON |
| C1028 | K-502 | 90764152010135 | Redwillow Beef, Garden City KS |
| C1028 | K-505 | 90764152010340 | Redwillow Beef, Garden City KS |
| C1028 | K-510 | 90703910011021 | Platte Fork Beef, Lexington NE |
| C1028 | K-601 | 90827916010342 | Cass Prairie Pork, Atlantic IA |
| C1031 | 110045 | 90703910010222 | Platte Fork Beef, Lexington NE |
| C1031 | 110062 | 90703910010659 | Platte Fork Beef, Lexington NE |
| C1031 | 110077 | 90703910011021 | Platte Fork Beef, Lexington NE |
| C1031 | 120010 | 90827916010175 | Cass Prairie Pork, Atlantic IA |
| C1031 | 120014 | 90843710010517 | Erie Shore Pork, Leamington ON |
| C1031 | 120033 | 90827916010342 | Cass Prairie Pork, Atlantic IA |
| C1031 | 130008 | 90683136010179 | Georgian Veal, Barrie ON |
| C1031 | 140020 | 90304832010514 | Thornapple Poultry, Hastings MI |
| C1036 | GT-01 | 90703910010444 | Platte Fork Beef, Lexington NE |
| C1036 | GT-04 | 90703910010659 | Platte Fork Beef, Lexington NE |
| C1036 | GT-11 | 90827916010175 | Cass Prairie Pork, Atlantic IA |
| C1036 | GT-20 | 90748352010133 | Ogemaw Country Meats, West Branch MI |
| C1036 | GT-31 | 90304832010514 | Thornapple Poultry, Hastings MI |

… (54 more rows in the original file)

**Sheet: Item changes**

| customer\_id | item\_code | field | old | new | changed\_at\_utc | changed\_by |
|---|---|---|---|---|---|---|
| C1019 | LB100 | list\_price\_per\_lb | 11.45 | 11.85 | 2026-07-14 13:02:10 | office |
| C1040 | CH-131 | list\_price\_per\_lb | 6.7 | 6.85 | 2026-07-16 18:40:51 | office |
| C1023 | COD-LOIN | list\_price\_per\_lb | 8.45 | 8.7 | 2026-07-21 14:11:33 | office |
| C1052 | BR-121 | list\_price\_per\_lb | 8.95 | 9.1 | 2026-07-22 12:20:08 | office |
| C1031 | 130008 | (item added) |   | VEAL LEG TBS CDN | 2026-07-28 19:14:26 | purchasing |
| C1058 | 71015 | list\_price\_per\_lb | 4.98 | 5.12 | 2026-07-30 15:27:45 | office |
| C1036 | GT-20 | list\_price\_per\_lb | 3.39 | 3.45 | 2026-08-04 13:55:02 | office |
| C1007 | P1010 | label\_uom | (blank) | KG | 2026-08-05 21:40:20 | pwhite |
| C1007 | P1015 | label\_uom | (blank) | KG | 2026-08-05 21:40:31 | pwhite |
| C1007 | P1022 | label\_uom | (blank) | KG | 2026-08-05 21:40:42 | pwhite |
| C1007 | P1030 | label\_uom | (blank) | KG | 2026-08-05 21:40:53 | pwhite |
| C1007 | P1034 | label\_uom | (blank) | KG | 2026-08-05 21:41:04 | pwhite |
| C1007 | P1041 | label\_uom | (blank) | KG | 2026-08-05 21:41:15 | pwhite |
| C1007 | P1048 | label\_uom | (blank) | KG | 2026-08-05 21:41:26 | pwhite |
| C1007 | P1052 | label\_uom | (blank) | KG | 2026-08-05 21:41:37 | pwhite |
| C1007 | P1060 | label\_uom | (blank) | KG | 2026-08-05 21:41:48 | pwhite |
| C1047 | CW1120 | label\_uom | (blank) | KG | 2026-08-11 21:16:20 | receiving1 |
| C1047 | CW1126 | label\_uom | (blank) | KG | 2026-08-11 21:16:31 | receiving1 |
| C1047 | CW1133 | label\_uom | (blank) | KG | 2026-08-11 21:16:42 | receiving1 |

## release\_notes\_8.4.md

[Open the file](inputs/release_notes_8.4.md) · text, 2 KB

# CaseLine 8.4.0 release notes

Dequindre Systems, Inc. Internal and customer-facing. Owner: Keoni Herrera. Published 14 July 2026.

Back office: Sunday 19 July, all customers.
Handhelds (CaseLine Scan): ring 1 Monday 20 July, ring 2 Monday 27 July, ring 3 Monday 3 August, ring 4 Monday 24 August.

## Handhelds

- **New label parser (CL-4471).** Table-driven, replaces the 2019 parser. Adding a label field is now a one-line change. Dates on the label are stored as real dates.
- **Label UOM on the item (CL-4502).** New field `label_uom` on the item master. Set it to `KG` for kilo items. Leave it blank for pound items. Existing items come across blank. 8.3 handhelds do not read this field.
- **Faster picking (CL-4390).** The "No weight on label - key weight" screen is now optional. With `confirm_missing_weight` off, the app takes the item's nominal weight and moves on. Off by default. Pickers at two pilot sites saved about four seconds a stop.
- **Offline queue v3 (CL-4418).** Picks made in the freezer no longer wait on the network.
- **Battery.** Scanner sleeps after 90 seconds on TC52.

## Back office

- Item change log now shows who and when.
- Invoice adjustments take a memo, 40 characters.
- Nominal weight can be edited in bulk.

## Customer settings (Admin > Customer > Scan)

| Setting | Values | Default in 8.4 | Notes |
|---|---|---|---|
| `gs1_parser` | `v1`, `v2` | `v2` | `v1` is the 8.3 parser. Whole customer, not per item or per handheld. Handhelds on 8.4 pick the change up at next sync. Removed in 8.6. |
| `confirm_missing_weight` | `true`, `false` | `false` | Handhelds on 8.4 only. |

## Going back to 8.3.6

- Handheld by handheld, by uninstall and reinstall. Allow 20 minutes a unit, on site or with the customer's IT on the phone.
- Queue v3 cannot be read by 8.3. Sync and empty the queue first. Picks still on the handheld are lost.
- The back office stays on 8.4. It works with 8.3.6 handhelds.

## Dates to know

- **31 August 2026:** sync API v2 is switched off when the old hosting contract ends. 8.3.x handhelds sync through API v2 and will stop syncing after that date. 8.4 uses API v3.
- 8.6, planned for Q1 2027, removes the v1 parser.

## Known issues at release

- CL-4533 TC52 vibrates twice on a voided case. Cosmetic.
- CL-4540 Memo field on adjustments cuts off at 40 characters without a warning.

## scan\_log\_2026-07-13\_to\_2026-08-14.csv

[Open the file](inputs/scan_log_2026-07-13_to_2026-08-14.csv) · CSV table, 1.7 MB

| event\_id | customer\_id | device\_id | app\_version | scanned\_at\_utc | received\_at\_utc | invoice\_no | line\_no | item\_code | raw\_barcode | weight\_lb | weight\_source | lot | exp | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2218-701137 | C1058 | HH-2218 | 8.3.6 | 2026-07-13T08:31:35Z | 2026-07-13T08:32:15Z | 30325 | 1 | 70020 | \]C1019070391001022232020063101126070510PF1862A | 63.10 | BARCODE | PF1862A |   | PICKED |
| 2218-701140 | C1058 | HH-2218 | 8.3.6 | 2026-07-13T08:33:04Z | 2026-07-13T08:33:09Z | 30325 | 1 | 70020 | \]C1019070391001022232020064231126070610PF1872A | 64.23 | BARCODE | PF1872A |   | PICKED |
| 2218-701141 | C1058 | HH-2218 | 8.3.6 | 2026-07-13T08:33:40Z | 2026-07-13T08:34:20Z | 30325 | 1 | 70020 | \]C1019070391001022232020065241126070610PF1872A | 65.24 | BARCODE | PF1872A |   | PICKED |
| 2215-701039 | C1055 | HH-2215 | 8.3.6 | 2026-07-13T08:34:40Z | 2026-07-13T08:34:42Z | 81287 | 1 | M1001 | \]C10190827916010175320200577911260707214410490 | 57.79 | BARCODE |   |   | PICKED |
| 2215-701043 | C1055 | HH-2215 | 8.3.6 | 2026-07-13T08:35:23Z | 2026-07-13T08:35:28Z | 81287 | 1 | M1001 | \]C10190827916010175320200615111260708214410496 | 61.51 | BARCODE |   |   | VOID |
| 2062-700111 | C1012 | HH-2062 | 8.3.6 | 2026-07-13T08:36:59Z | 2026-07-13T08:37:04Z | 25112 | 1 | 20210 | \]C10190827916010175320200585611260705214410299 | 58.56 | BARCODE |   |   | PICKED |
| 2150-700632 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:37:01Z | 2026-07-13T08:37:04Z | 56584 | 1 | CH-131 | \]C101903437200101373202004331152610001015226 | 43.31 | BARCODE | 15226 | 261000 | PICKED |
| 2215-701048 | C1055 | HH-2215 | 8.3.6 | 2026-07-13T08:37:23Z | 2026-07-13T08:37:24Z | 81287 | 2 | M1003 | \]C10190827916010441320200358511260708214410506 | 35.85 | BARCODE |   |   | PICKED |
| 2062-700113 | C1012 | HH-2062 | 8.3.6 | 2026-07-13T08:37:47Z | 2026-07-13T08:37:50Z | 25112 | 1 | 20210 | \]C10190827916010175320200588811260704214410304 | 58.88 | BARCODE |   |   | PICKED |
| 2205-700976 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:37:53Z | 2026-07-13T08:37:55Z | 31859 | 1 | BR-167 | \]C1019070391001013032020053361126070810PF1893A | 53.36 | BARCODE | PF1893A |   | PICKED |
| 2150-700636 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:38:10Z | 2026-07-13T08:38:12Z | 56584 | 2 | CH-204 | \]C1019047779201013632020042201526111010KC1344 | 42.20 | BARCODE | KC1344 | 261110 | PICKED |
| 2215-701051 | C1055 | HH-2215 | 8.3.6 | 2026-07-13T08:38:39Z | 2026-07-13T08:38:40Z | 81287 | 2 | M1003 | \]C1019065376501011610P19027{GS}310200159711260709 | 35.21 | BARCODE | P19027 |   | PICKED |
| 2227-701143 | C1058 | HH-2227 | 8.3.6 | 2026-07-13T08:38:50Z | 2026-07-13T08:38:51Z | 30327 | 1 | 71004 | \]C1019084371001051731020028451726080910186-2E | 62.72 | BARCODE | 186-2E | 260809 | PICKED |
| 2215-701054 | C1055 | HH-2215 | 8.3.6 | 2026-07-13T08:38:53Z | 2026-07-13T08:38:55Z | 81287 | 3 | M1007 | \]C1019084371001068531020026391726081310190-9E | 58.18 | BARCODE | 190-9E | 260813 | PICKED |
| 2150-700639 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:38:58Z | 2026-07-13T08:39:01Z | 56584 | 2 | CH-204 | \]C1019047779201013632020041841526102110KC1143 | 41.84 | BARCODE | KC1143 | 261021 | PICKED |
| 2062-700114 | C1012 | HH-2062 | 8.3.6 | 2026-07-13T08:38:43Z | 2026-07-13T08:39:23Z | 25112 | 1 | 20210 | \]C10190827916010175320200596411260709214410308 | 59.64 | BARCODE |   |   | PICKED |
| 2227-701144 | C1058 | HH-2227 | 8.3.6 | 2026-07-13T08:39:31Z | 2026-07-13T08:39:32Z | 30327 | 1 | 71004 | \]C1019084371001051731020028011726081310190-7E | 61.75 | BARCODE | 190-7E | 260813 | PICKED |
| 2062-700115 | C1012 | HH-2062 | 8.3.6 | 2026-07-13T08:39:32Z | 2026-07-13T08:39:37Z | 25112 | 2 | 10110 | \]C1019070391001022232020054721126071010PF1914A | 54.72 | BARCODE | PF1914A |   | PICKED |
| 2150-700640 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:39:39Z | 2026-07-13T08:39:44Z | 56584 | 3 | CH-110 | \]C101903437200102673202004988152610001014426 | 49.88 | BARCODE | 14426 | 261000 | PICKED |
| 2062-700118 | C1012 | HH-2062 | 8.3.6 | 2026-07-13T08:39:54Z | 2026-07-13T08:40:02Z | 25112 | 2 | 10110 | \]C1019070391001022232020078931126070910PF1904A | 78.93 | BARCODE | PF1904A |   | PICKED |
| 2205-700977 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:40:16Z | 2026-07-13T08:40:18Z | 31860 | 1 | BR-116 | \]C1019070391001022232020059401126071010PF1911A | 59.40 | BARCODE | PF1911A |   | PICKED |
| 2150-700642 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:40:16Z | 2026-07-13T08:40:19Z | 56584 | 3 | CH-110 | \]C101903437200102673202004786152610001013836 | 47.86 | BARCODE | 13836 | 261000 | PICKED |
| 2215-701046 | C1055 | HH-2215 | 8.3.6 | 2026-07-13T08:36:02Z | 2026-07-13T08:40:22Z | 81287 | 1 | M1001 | \]C10190827916010175320200588011260706214410498 | 58.80 | BARCODE |   |   | PICKED |
| 2215-701058 | C1055 | HH-2215 | 8.3.6 | 2026-07-13T08:40:24Z | 2026-07-13T08:40:26Z | 81287 | 4 | M2002 | \]C1019070391001013032020056231126071010PF1914A | 56.23 | BARCODE | PF1914A |   | PICKED |
| 2227-701148 | C1058 | HH-2227 | 8.3.6 | 2026-07-13T08:39:47Z | 2026-07-13T08:40:27Z | 30327 | 2 | 70012 | \]C1019076415201013510R6191B{GS}3201000666 | 6.66 | BARCODE | R6191B |   | PICKED |
| 2205-700980 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:40:46Z | 2026-07-13T08:40:49Z | 31860 | 1 | BR-116 | \]C1019070391001022232020074201126071010PF1913A | 74.20 | BARCODE | PF1913A |   | PICKED |
| 2227-701150 | C1058 | HH-2227 | 8.3.6 | 2026-07-13T08:40:45Z | 2026-07-13T08:40:53Z | 30327 | 2 | 70012 | \]C1019076415201013510R6189A{GS}3201000784 | 7.84 | BARCODE | R6189A |   | PICKED |
| 2150-700645 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:41:49Z | 2026-07-13T08:41:51Z | 56584 | 3 | CH-110 | \]C101903437200102673202005041152610001014016 | 50.41 | BARCODE | 14016 | 261000 | PICKED |
| 2205-700981 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:42:09Z | 2026-07-13T08:42:12Z | 31860 | 1 | BR-116 | \]C1019070391001022232020063141126070410PF1854A | 63.14 | BARCODE | PF1854A |   | PICKED |
| 2162-700717 | C1044 | HH-2162 | 8.3.6 | 2026-07-13T08:42:15Z | 2026-07-13T08:42:18Z | 39462 | 1 | 4205 | \]C1019075996001013232010003841126070510W186D | 3.84 | BARCODE | W186D |   | PICKED |
| 2205-700984 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:42:53Z | 2026-07-13T08:43:01Z | 31860 | 2 | BR-112 | \]C1019076585901013832020064821126070610187BM2 | 64.82 | BARCODE | 187BM2 |   | PICKED |
| 2162-700720 | C1044 | HH-2162 | 8.3.6 | 2026-07-13T08:43:02Z | 2026-07-13T08:43:05Z | 39462 | 1 | 4205 | \]C1019075996001013232010004231126070710W188C | 4.23 | BARCODE | W188C |   | PICKED |
| 2150-700646 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:42:31Z | 2026-07-13T08:43:11Z | 56584 | 3 | CH-110 | \]C101903437200102673202005196152610001014616 | 51.96 | BARCODE | 14616 | 261000 | PICKED |
| 2063-700122 | C1012 | HH-2063 | 8.3.6 | 2026-07-13T08:43:12Z | 2026-07-13T08:43:14Z | 25114 | 1 | 40405 | \]C1019030483201011832020045731726073010T1909 | 45.73 | BARCODE | T1909 | 260730 | PICKED |
| 2205-700987 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:43:40Z | 2026-07-13T08:43:41Z | 31860 | 2 | BR-112 | \]C1019076585901013832020070941126070410185BM2 | 70.94 | BARCODE | 185BM2 |   | PICKED |
| 2162-700724 | C1044 | HH-2162 | 8.3.6 | 2026-07-13T08:44:02Z | 2026-07-13T08:44:03Z | 39462 | 2 | 4022 | \]C1019030483201034732020041361726072810T1884 | 41.36 | BARCODE | T1884 | 260728 | PICKED |
| 2218-701153 | C1058 | HH-2218 | 8.3.6 | 2026-07-13T08:44:07Z | 2026-07-13T08:44:08Z | 30329 | 1 | 71009 | \]C1019084371001065431020013821726081110188-8E | 30.47 | BARCODE | 188-8E | 260811 | PICKED |
| 2070-700193 | C1019 | HH-2070 | 8.3.6 | 2026-07-13T08:44:16Z | 2026-07-13T08:44:18Z | 57519 | 1 | LB115 | \]C1019076415201013510R6186B{GS}3201000689 | 6.89 | BARCODE | R6186B |   | PICKED |
| 2162-700728 | C1044 | HH-2162 | 8.3.6 | 2026-07-13T08:44:20Z | 2026-07-13T08:44:21Z | 39462 | 3 | 4010 | \]C1019030483201051432020036741726072710T1872 | 36.74 | BARCODE | T1872 | 260727 | PICKED |
| 2150-700650 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:44:23Z | 2026-07-13T08:44:25Z | 56584 | 3 | CH-110 | \]C101903437200102673202005043152611001016526 | 50.43 | BARCODE | 16526 | 261100 | PICKED |
| 2150-700651 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:44:53Z | 2026-07-13T08:45:01Z | 56584 | 4 | CH-207 | \]C1019047779201022832020042631526112710KC1515 | 42.63 | BARCODE | KC1515 | 261127 | PICKED |
| 2211-701060 | C1055 | HH-2211 | 8.3.6 | 2026-07-13T08:44:53Z | 2026-07-13T08:45:01Z | 81288 | 1 | M1001 | \]C10190827916010175320200578411260709214410515 | 57.84 | BARCODE |   |   | PICKED |
| 2205-700990 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:45:00Z | 2026-07-13T08:45:02Z | 31860 | 3 | HM-201 | \]C1019074835201013310OC1872{GS}3202004235 | 42.35 | BARCODE | OC1872 |   | PICKED |
| 2063-700129 | C1012 | HH-2063 | 8.3.6 | 2026-07-13T08:45:11Z | 2026-07-13T08:45:14Z | 25114 | 2 | 10110 | \]C1019070391001022232020056861126071010PF1912A | 56.86 | BARCODE | PF1912A |   | PICKED |
| 2162-700732 | C1044 | HH-2162 | 8.3.6 | 2026-07-13T08:44:45Z | 2026-07-13T08:45:25Z | 39462 | 3 | 4010 | \]C1019030483201051432020040201726072710T1874 | 40.20 | BARCODE | T1874 | 260727 | PICKED |
| 2211-701061 | C1055 | HH-2211 | 8.3.6 | 2026-07-13T08:45:20Z | 2026-07-13T08:45:25Z | 81288 | 1 | M1001 | \]C1019084371001013531020024621726081110188-2E | 54.28 | BARCODE | 188-2E | 260811 | PICKED |
| 2070-700196 | C1019 | HH-2070 | 8.3.6 | 2026-07-13T08:45:40Z | 2026-07-13T08:45:41Z | 57519 | 1 | LB115 | \]C1019076415201013510R6185B{GS}3201000638 | 6.38 | BARCODE | R6185B |   | PICKED |
| 2211-701062 | C1055 | HH-2211 | 8.3.6 | 2026-07-13T08:45:45Z | 2026-07-13T08:45:48Z | 81288 | 1 | M1001 | \]C10190827916010175320200601411260709214410524 | 60.14 | BARCODE |   |   | PICKED |
| 2162-700735 | C1044 | HH-2162 | 8.3.6 | 2026-07-13T08:45:57Z | 2026-07-13T08:46:00Z | 39462 | 3 | 4010 | \]C1019030483201051432020041331726072910T1893 | 41.33 | BARCODE | T1893 | 260729 | PICKED |
| 2150-700655 | C1040 | HH-2150 | 8.3.6 | 2026-07-13T08:46:05Z | 2026-07-13T08:46:10Z | 56584 | 4 | CH-207 | \]C1019047779201022832020041221526101610KC1096 | 41.22 | BARCODE | KC1096 | 261016 | PICKED |
| 2205-700993 | C1052 | HH-2205 | 8.3.6 | 2026-07-13T08:46:13Z | 2026-07-13T08:46:16Z | 31860 | 3 | HM-201 | \]C1019074835201013310OC1852{GS}3202004390 | 43.90 | BARCODE | OC1852 |   | PICKED |
| 2100-700396 | C1028 | HH-2100 | 8.3.6 | 2026-07-13T08:46:20Z | 2026-07-13T08:46:23Z | 31885 | 1 | K-601 | \]C10190827916010342320200346811260705214410359 | 34.68 | BARCODE |   |   | PICKED |
| 2063-700130 | C1012 | HH-2063 | 8.3.6 | 2026-07-13T08:46:28Z | 2026-07-13T08:46:33Z | 25114 | 2 | 10110 | \]C1019070391001022232020060961126070610PF1871A | 60.96 | BARCODE | PF1871A |   | PICKED |
| 2218-701160 | C1058 | HH-2218 | 8.3.6 | 2026-07-13T08:46:36Z | 2026-07-13T08:46:37Z | 30329 | 1 | 71009 | \]C1019084371001065431020014111726081310190-2E | 31.11 | BARCODE | 190-2E | 260813 | PICKED |
| 2100-700398 | C1028 | HH-2100 | 8.3.6 | 2026-07-13T08:46:45Z | 2026-07-13T08:46:46Z | 31885 | 1 | K-601 | \]C10190827916010342320200306211260707214410367 | 30.62 | BARCODE |   |   | PICKED |
| 2070-700197 | C1019 | HH-2070 | 8.3.6 | 2026-07-13T08:47:13Z | 2026-07-13T08:47:15Z | 57519 | 1 | LB115 | \]C1019076415201013510R6186A{GS}3201000677 | 6.77 | BARCODE | R6186A |   | PICKED |
| 2089-700265 | C1023 | HH-2089 | 8.3.6 | 2026-07-13T08:47:54Z | 2026-07-13T08:47:56Z | 51485 | 1 | SAL-ATL-FIL | \]C1019038730801013310218903{GS}3202003033 | 30.33 | BARCODE | 218903 |   | PICKED |
| 2162-700741 | C1044 | HH-2162 | 8.3.6 | 2026-07-13T08:47:54Z | 2026-07-13T08:47:56Z | 39462 | 3 | 4010 | \]C1019030483201051432020038361726072610T1869 | 38.36 | BARCODE | T1869 | 260726 | PICKED |
| 2218-701162 | C1058 | HH-2218 | 8.3.6 | 2026-07-13T08:47:19Z | 2026-07-13T08:47:59Z | 30329 | 1 | 71009 | \]C1019084371001065431020011581726080910186-4E | 25.53 | BARCODE | 186-4E | 260809 | PICKED |

… (10,778 more rows in the original file)

## support\_tickets\_PRB-118.pdf

[Open the file](inputs/support_tickets_PRB-118.pdf) · PDF, 529 KB

```
--- page 1 of 7 ---
Dequindre Systems support desk   PRB-118 linked tickets   printed 18 Aug 2026
Page 1
#61874 Pork weights less than half
Customer Farnsworth Provision Co. (C1007)
Opened Tue 4 Aug 2026, 10:12 am
Contact Kathleen Reid, office manager
Status Solved 6 Aug
Assignee Pedro White
Product CaseLine / Catch weight
Version 8.4.0
Linked problem PRB-118 "8.4 weight bug"
Kathleen Reid   4 Aug, 10:12 am   [Customer]
Good morning. Since some time in July our pork is going out on invoices at less than half what is in the box. Not all of
it, some boxes are right. Invoice 37379 line 2 yesterday, one case of butts, you billed 31.12 pounds. I went and
looked at the box before it left and there is no way that is a 31 pound box, the guys can tell you. Invoice 37377 line 1,
five cases of trim at 124.95 total. Photo of the butts label attached. We are losing money on every one of these.
Attachment: IMG_2207.jpg (box from invoice 37379)
Pedro White   5 Aug, 5:38 pm   [Agent reply]
Hi Kathleen, thanks for staying on the line. As we just did together, 8.4 has a new Label UOM field on each item. I
have set it to KG on all nine of your pork items. Handhelds will pick it up overnight. Please check the first few invoices
tomorrow.
Kathleen Reid   6 Aug, 8:50 am   [Customer]
Looked at the bellies and the picnics and they are right this morning. Thank you, you can close this. We will rebill a
few from Monday.
Pedro White   6 Aug, 9:05 am   [Internal note]
Saved the steps as macro KG-UOM so the rest of the desk can use it. Pork light = set label UOM to KG on the pork
items. Solved.

--- page 2 of 7 ---
Dequindre Systems support desk   PRB-118 linked tickets   printed 18 Aug 2026
Page 2
#61931 Every case of salmon bills at 35.00
Customer St. Aubin Seafood (C1023)
Opened Wed 5 Aug 2026, 2:47 pm
Contact Receiving desk
Status Open
Assignee Pedro White
Product CaseLine / Catch weight
Version 8.4.0
Linked problem PRB-118 "8.4 weight bug"
St. Aubin receiving desk   5 Aug, 2:47 pm   [Customer]
Every case of salmon is billing at exactly 35 lb. Invoice 51637, 5 cases, 175.00 on the nose. Fish does not come like
that. Then the next order is fine, then it is 35 again. Walleye the same with 24. Two chefs have called us. It was OK
before your update, the gun used to stop and ask sometimes and now it just goes.
Pedro White   6 Aug, 11:20 am   [Agent reply]
Thank you for the detail. I scanned your item on our test handheld and got the right weight, so I have not been able to
make it happen here yet. I am passing this to engineering as part of a known 8.4 weight problem.
St. Aubin receiving desk   12 Aug, 7:31 am   [Customer]
Still doing it. We have credited eleven lines ourselves off the box labels. How do we find the rest? We do not keep
the boxes. The whitefish and the trout are coming out round as well, every one 50 or 45.
Pedro White   12 Aug, 9:02 am   [Internal note]
Still cannot reproduce. Linked to PRB-118.

--- page 3 of 7 ---
Dequindre Systems support desk   PRB-118 linked tickets   printed 18 Aug 2026
Page 3
#61958 All weights wrong on every case
Customer Huron Valley Foodservice (C1031)
Opened Fri 7 Aug 2026, 9:26 am
Contact Accounts payable
Status Open
Assignee Pedro White
Product CaseLine / Catch weight
Version 8.4.0
Linked problem PRB-118 "8.4 weight bug"
Huron Valley accounts payable   7 Aug, 9:26 am   [Customer]
We did not trust the weights after the update so yesterday the dock put 18 cases on the floor scale before they went
on the truck and wrote each one down. Every one is heavier than your invoice. Sheet attached. Two of them are so
far out we think somebody wrote the number down wrong, ignore those. Is your new version dropping pounds? We
have started giving customers the difference back so nobody can say we shorted them.
Please confirm what we should be crediting per case.
Attachment: huron_valley_scale_check.xlsx
Pedro White   7 Aug, 4:15 pm   [Agent reply]
Thank you, the sheet is very helpful. You are not the only one seeing weights off since 8.4. Engineering is looking at
it. I will come back with a number per case.
Huron Valley accounts payable   14 Aug, 3:40 pm   [Customer]
Any news? We have done nineteen of these credits now.

--- page 4 of 7 ---
Dequindre Systems support desk   PRB-118 linked tickets   printed 18 Aug 2026
Page 4
#61990 Ribeyes billed at 6 lb a case
Customer Mack Avenue Packing (C1052)
Opened Mon 10 Aug 2026, 8:05 am
Contact Andrew Wheeler, operations
Status Open, customer escalated
Assignee Maxine Payne
Product CaseLine / Catch weight
Version 8.4.0
Linked problem PRB-118 "8.4 weight bug"
Andrew Wheeler   10 Aug, 8:05 am   [Customer]
My bookkeeper closed July and the ribeye margin is in the toilet. I pulled the invoices. Six pounds a case. Five
pounds a case. These are sixty pound boxes of choice ribeye and we have been giving them away since your
update. Short ribs too. Nothing else is off. The one in the photo went out this morning on invoice 32049 at 6.54.
I want to know how far back it goes and I want it stopped today.
Attachment: 20260810_074912.jpg
Maxine Payne   10 Aug, 8:40 am   [Agent reply]
Andrew, I have this one personally. We know 8.4 has a weight problem and the fix is being worked on now. We are
looking at putting you back on the old version.
Andrew Wheeler   11 Aug, 4:52 pm   [Customer]
We rebilled fourteen lines by hand today. Took all afternoon and two of my customers are refusing to pay. This
morning was wrong again.
Maxine Payne   11 Aug, 5:10 pm   [Internal note]
He is threatening to hold the September invoice. Scott is aware.

--- page 5 of 7 ---
Dequindre Systems support desk   PRB-118 linked tickets   printed 18 Aug 2026
Page 5
#62007 Cheese all the same weight
Customer Bluewater Cheese & Specialty (C1040)
Opened Tue 11 Aug 2026, 10:33 am
Contact Warehouse office
Status Open
Assignee Pedro White
Product CaseLine / Catch weight
Version 8.4.0
Linked problem PRB-118 "8.4 weight bug"
Bluewater warehouse office   11 Aug, 10:33 am   [Customer]
Since last week the provolone bills 50.00 and the mozzarella bills 48.00, every case. Invoice 56798 line 2, four
provolone, 200.00. Photo of one of the four attached. Muenster and asiago too. The cheddar and the colby are fine. It
is only a pound or two each way but the restaurants notice round numbers.
Attachment: provolone.jpg
Pedro White   11 Aug, 1:15 pm   [Agent reply]
Thank you. This looks like the same thing another customer has on their scanners. Could you try the same box on
each of your handhelds and wipe the scanner windows?
Bluewater warehouse office   12 Aug, 8:20 am   [Customer]
Tried all three. All three say 50.00 on the provolone and all three get the cheddar right.
Pedro White   12 Aug, 9:10 am   [Internal note]
Same symptom as 61931 (St. Aubin), treating as one. Plan is to have both reload the scanner profile once somebody
can walk them through it.

--- page 6 of 7 ---
Dequindre Systems support desk   PRB-118 linked tickets   printed 18 Aug 2026
Page 6
#62015 Pork coming up light
Customer Calumet Wholesale Meats (C1047)
Opened Tue 11 Aug 2026, 1:22 pm (Central)
Contact Receiving
Status Solved 13 Aug
Assignee Pedro White
Product CaseLine / Catch weight
Version 8.4.0
Linked problem PRB-118 "8.4 weight bug"
Calumet receiving   11 Aug, 1:22 pm   [Customer]
Butts and loins and tenders are light on the invoices since we got the new version. Invoice 69823 line 1, four butts,
179.94 total, that is 45 a case and they run 60 and up.
Pedro White   11 Aug, 2:05 pm   [Agent reply]
Macro KG-UOM: In the back office open Items, set Label UOM to KG on each of your pork items and save.
Handhelds will pick it up at the next sync. Please reply if this does not solve it.
Calumet receiving   11 Aug, 4:25 pm   [Customer]
Done on all three pork items.
Calumet receiving   13 Aug, 8:02 am   [Customer]
Pork is not light any more. You can close it.

--- page 7 of 7 ---
Dequindre Systems support desk   PRB-118 linked tickets   printed 18 Aug 2026
Page 7
#62044 NOW THE PORK IS DOUBLE
Customer Farnsworth Provision Co. (C1007)
Opened Thu 13 Aug 2026, 9:48 am
Contact Kathleen Reid, office manager
Status Open, customer escalated
Assignee Pedro White
Product CaseLine / Catch weight
Version 8.4.0
Linked problem PRB-118 "8.4 weight bug"
Kathleen Reid   13 Aug, 9:48 am   [Customer]
Now it has gone the other way. Invoice 37445 line 1 on Tuesday, four cases of butts, 450.47 pounds. That is 112
pounds a case. I had Old Mill Pub on the phone for twenty minutes. We have credited thirteen lines so far this
morning and I have no idea how many more there are. I thought this was fixed.
What are you doing over there?
Pedro White   13 Aug, 10:30 am   [Agent reply]
Kathleen, I am very sorry. I checked and the setting from last week is still in place on all nine items, so this is
something new. I have raised it with engineering this morning.
Maxine Payne   14 Aug, 4:55 pm   [Internal note]
Linking all seven tickets to PRB-118. They all started after 8.4, they are all weights. Desk line until we hear otherwise:
known issue in 8.4, fix coming, use KG-UOM if pork is light.
```
