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
