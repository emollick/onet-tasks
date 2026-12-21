# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Veldran\_CB\_serial\_interface.pdf

[Open the file](inputs/Veldran_CB_serial_interface.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Veldran Weighing   CB Series Serial Interface   VW-2093-02 Rev C   03/2025
Page 1
CB Series Bench Balances
Serial interface reference: CB-3200, CB-6200, CB-12K
1. Models
Model
Capacity
Readability
Over-range above
CB-3200
3200 g
0.01 g
3209 g gross
CB-6200
6200 g
0.01 g
6209 g gross
CB-12K
12000 g
0.1 g
12090 g gross
Capacity is gross: the container counts toward it whether or not it has been tared.
2. Connection
RS-232 on a 9-pin female connector. Pin 2 balance transmit, pin 3 balance receive, pin 5 signal ground. A
straight-through cable suits a PC port or USB adapter. No handshaking.
Setting
Factory
Menu choices (F4 COM)
Baud rate
9600
2400, 4800, 9600, 19200
Data / parity / stop
8 / none / 1
8N1, 7E1, 7O1
Output mode
CONT
CONT (continuous), STAB (one message when stable), PRNT
(one message on the PRINT key)
In CONT mode the balance sends about 10 messages a second and needs no command from the computer. A
computer that opens the port while the balance is running will normally come in part way through a message.
3. Message format
Every message is 15 bytes. There is no line feed.
Byte
Name
Contents
1
STX
02 hex
2
Status
One ASCII character, 30 to 3F hex. See section 4.
3
Decimals
ASCII 0 to 5. Number of digits to the right of the decimal point in the weight field.
4
Unit
ASCII g = grams, k = kilograms, l = pounds (avoirdupois)
5 to 11
Weight
7 characters, right justified, no sign and no decimal point. Leading zeros are sent as
spaces (20 hex). Filled with hyphens (2D hex) when over range.
12
ETX
03 hex
13, 14
BCC
Block check, two ASCII hex digits, upper case, high digit first. See section 5.
15
CR
0D hex

--- page 2 of 2 ---
Veldran Weighing   CB Series Serial Interface   VW-2093-02 Rev C   03/2025
Page 2
4. Status character
Take the low four bits of the character. The high four bits are always 3 hex.
Bit
Value
When set
When clear
0
1
Weight in motion
Weight stable
1
2
Net weight (a tare is in use)
Gross weight
2
4
Weight is negative
Weight is zero or positive
3
8
Over range, weight field not valid
In range
Example: status 6 (36 hex) is a stable, net, negative weight.
5. Block check
The BCC is the exclusive-OR of bytes 2 to 12, that is everything after STX up to and including ETX. The result is
sent as two ASCII hex digits. A message whose BCC does not agree, or which is cut short by another STX,
should be thrown away. The next one follows within 100 ms.
6. Units
The unit and the number of decimals follow the display. The UNITS key on the front panel steps through g, kg
and lb, and takes effect on the next message. The key can be locked out in the menu (F2 KEYS). On the
CB-6200 the display shows 2 decimals in g and 5 decimals in kg and lb. 1 lb = 453.59237 g.
7. Examples
Display
Message, with control characters in brackets
BCC
1234.56 g, stable, net
[STX]22g 123456[ETX]43[CR]
43
-84.20 g, stable, net
[STX]62g   8420[ETX]4E[CR]
4E
4.71012 kg, in motion, net
[STX]35k 471012[ETX]4F[CR]
4F
0.00 g, stable, gross
[STX]02g    000[ETX]56[CR]
56
0.05 g, stable, net
[STX]22g    005[ETX]51[CR]
51
Over range, in motion, net
[STX];2g-------[ETX]40[CR]
40
First example in hex:
02 32 32 67 20 31 32 33 34 35 36 03 34 33 0D
BCC: 32 xor 32 xor 67 xor 20 xor 31 xor 32 xor 33 xor 34 xor 35 xor 36 xor 03 = 43 hex, sent as the characters 4
and 3 (34 33 hex).
8. Commands
The balance accepts these single-character commands, each followed by CR, in any output mode.
Command
Action
T
Tare. Ignored while the weight is in motion.
Z
Zero. Ignored if more than 2% of capacity is on the pan.
P
Send one message now, stable or not.
```

## batchweigh.py

[Open the file](inputs/batchweigh.py) · Python code, 11 KB

```
"""
BatchWeigh - drug room weigh-up
Henry Fork Software, Hickory NC

    python batchweigh.py ticket LOT             print the weigh-up ticket
    python batchweigh.py weigh LOT              weigh up the lot at its station
    python batchweigh.py weigh LOT --replay F   same, but read a saved balance capture
                                                instead of the port. Nothing is written
                                                to the database on a replay.
    python batchweigh.py manual LOT LINE LOAD GRAMS OPERATOR
    python batchweigh.py void POUR_ID           reading should never have been taken
    python batchweigh.py dump POUR_ID           weighed right, then dumped (counts as used)

Add --db PATH if weighlog.db is not in the same folder.

Station PCs are Windows 10 with Python 3.8 and pyserial 3.5. Nothing else is installed
on them, so standard library only.

HISTORY
3.4.1  2026-06-02  AM  #219 Ticket printed machine number in the shade field.
3.4.0  2026-05-11  AM  #207 Lots carry their station number. #211 Machine fill rounded to
                       the nearest 10 L to match the paddle machine controllers.
3.3.0  2026-03-30  AM  #198 Usage report takes price changes in mid-month into account.
3.2.0  2026-02-27  AM  #176 Void and dump. Before this a bad pour was deleted by hand, so
                       pours.status is NULL on everything older than 3.2.
3.1.2  2026-01-12  JZ  #171 Wait for the bucket to come off before the next load.
"""

import argparse
import datetime
import os
import sqlite3
import sys

import scales

VERSION = "3.4.1"

LB_TO_KG = 0.45359237

BALANCE_NAME = "Ostrander PL-4100"
CAPACITY_G = 4100.0
BUCKET_ALLOWANCE_G = 300.0        # tare of the biggest bucket they use
MAX_LOAD_G = CAPACITY_G - BUCKET_ALLOWANCE_G

# class: (fraction of load, smallest tolerance in g)
TOLERANCE = {"DYE": (0.0025, 0.05), "CHEM": (0.01, 0.50)}

READINGS_NEEDED = 3               # stable readings in a row before we take the weight
READING_SPREAD_G = 0.02


class WeighError(Exception):
    pass


# ---------------------------------------------------------------- database

def connect(path):
    if not os.path.exists(path):
        raise WeighError("database not found: %s" % path)
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    return db


def get_lot(db, lot_no):
    lot = db.execute(
        "SELECT l.*, r.shade FROM lots l JOIN recipes r ON r.recipe_no = l.recipe_no "
        "WHERE l.lot_no = ?", (lot_no,)).fetchone()
    if lot is None:
        raise WeighError("no such lot: %s" % lot_no)
    return lot


def get_station(db, station_no):
    return db.execute("SELECT * FROM stations WHERE station_no = ?",
                      (station_no,)).fetchone()


def get_lines(db, lot):
    return db.execute(
        "SELECT rl.line_no, rl.product_code, rl.basis, rl.amount, p.name, p.class "
        "FROM recipe_lines rl JOIN products p ON p.product_code = rl.product_code "
        "WHERE rl.recipe_no = ? ORDER BY rl.line_no", (lot["recipe_no"],)).fetchall()


def loads_done(db, lot_no, line_no):
    """Load numbers already weighed. Voided and dumped loads have to be done again."""
    rows = db.execute(
        "SELECT load_no FROM pours WHERE lot_no = ? AND line_no = ? "
        "AND (status IS NULL OR status NOT IN ('VOID', 'DUMP'))", (lot_no, line_no))
    return set(r["load_no"] for r in rows)


def record_pour(db, lot, line, load_no, grams, status, operator):
    db.execute(
        "INSERT INTO pours (lot_no, line_no, load_no, product_code, grams, weighed_at, "
        "station_no, operator, status) VALUES (?,?,?,?,?,?,?,?,?)",
        (lot["lot_no"], line["line_no"], load_no, line["product_code"], grams,
         datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), lot["station_no"],
         operator, status))
    db.commit()


# ---------------------------------------------------------------- recipe arithmetic

def lot_kg(lot):
    return lot["weight_lb"] * LB_TO_KG


def liquor_litres(lot):
    """Machine fill, to the nearest 10 L."""
    return int(round(lot_kg(lot) * lot["liquor_ratio"] / 10.0)) * 10


def target_grams(lot, line):
    if line["basis"] == "OWF":        # percent on weight of fabric
        return round(lot_kg(lot) * 1000.0 * line["amount"] / 100.0, 2)
    if line["basis"] == "GPL":        # grams per litre of liquor
        return round(liquor_litres(lot) * line["amount"], 2)
    raise WeighError("recipe line %s: unknown basis %r" % (line["line_no"], line["basis"]))


def split_loads(target):
    """Break a target weight into loads that will go on the balance."""
    loads = []
    left = target
    while left >= 0:
        loads.append(round(min(left, MAX_LOAD_G), 2))
        left = round(left - MAX_LOAD_G, 2)
    return loads


def tolerance_grams(product_class, load):
    fraction, smallest = TOLERANCE[product_class]
    return max(round(load * fraction, 2), smallest)


# ---------------------------------------------------------------- ticket

def print_ticket(db, lot_no, out=sys.stdout):
    lot = get_lot(db, lot_no)
    station = get_station(db, lot["station_no"])
    w = out.write
    w("=" * 64 + "\n")
    w("WEIGH-UP TICKET      LOT %-12s      BatchWeigh %s\n" % (lot_no, VERSION))
    w("=" * 64 + "\n")
    w("Shade    %-28s Recipe   %s\n" % (lot["shade"], lot["recipe_no"]))
    w("Machine  %-28s Station  %s\n" % (lot["machine"], station["name"]))
    w("Weight   %-28s Balance  %s\n" % (
        "%.1f lb / %.2f kg" % (lot["weight_lb"], lot_kg(lot)), BALANCE_NAME))
    w("Fill     %-28s Ratio    %g:1\n" % ("%d L" % liquor_litres(lot), lot["liquor_ratio"]))
    w("-" * 64 + "\n")
    w("LN  PRODUCT                             LOAD      GRAMS     +/-\n")
    w("-" * 64 + "\n")
    for line in get_lines(db, lot):
        loads = split_loads(target_grams(lot, line))
        for i, load in enumerate(loads, 1):
            label = "%-7s %-24s" % (line["product_code"], line["name"][:24])
            w("%2s  %-33s %2d/%-2d %10.2f %7.2f\n" % (
                line["line_no"] if i == 1 else "", label if i == 1 else "",
                i, len(loads), load, tolerance_grams(line["class"], load)))
    w("-" * 64 + "\n")


# ---------------------------------------------------------------- weighing

def open_port(station):
    import serial                      # pyserial, only on the station PCs
    return serial.Serial(station["port"], 2400, bytesize=7, parity="E", stopbits=1,
                         timeout=1)


def wait_for_clear(readings, last_load):
    """Bucket has to come off before we start looking for the next load."""
    for r in readings:
        if r is not None and r.grams < last_load * 0.10:
            return
    raise WeighError("balance stopped sending")


def capture_weight(readings, target, tol):
    """Return the weight once it has sat still, net and in tolerance."""
    run = []
    for r in readings:
        if r is None or not r.stable or not r.net or abs(r.grams - target) > tol:
            run = []
            continue
        if run and abs(r.grams - run[0]) > READING_SPREAD_G:
            run = []
        run.append(r.grams)
        if len(run) == READINGS_NEEDED:
            return run[-1]
    raise WeighError("balance stopped sending")


def weigh_lot(db, lot_no, replay=None, operator="", out=sys.stdout):
    """Run the weigh-up. Returns [(line_no, load_no, product_code, grams), ...]"""
    lot = get_lot(db, lot_no)
    station = get_station(db, lot["station_no"])
    driver = scales.get_driver(station["balance"])
    stream = open(replay, "rb") if replay else open_port(station)
    readings = driver.readings(stream)
    taken = []
    last_load = None
    try:
        for line in get_lines(db, lot):
            loads = split_loads(target_grams(lot, line))
            done = loads_done(db, lot_no, line["line_no"])
            for load_no, load in enumerate(loads, 1):
                if load_no in done:
                    continue
                if last_load is not None:
                    wait_for_clear(readings, last_load)
                tol = tolerance_grams(line["class"], load)
                out.write("%2d  %-7s load %d/%d  target %9.2f  " % (
                    line["line_no"], line["product_code"], load_no, len(loads), load))
                out.flush()
                grams = capture_weight(readings, load, tol)
                out.write("took %9.2f\n" % grams)
                if not replay:
                    record_pour(db, lot, line, load_no, grams, "OK", operator)
                taken.append((line["line_no"], load_no, line["product_code"], grams))
                last_load = load
    finally:
        stream.close()
    return taken


def manual_entry(db, lot_no, line_no, load_no, grams, operator):
    lot = get_lot(db, lot_no)
    for line in get_lines(db, lot):
        if line["line_no"] == line_no:
            record_pour(db, lot, line, load_no, grams, "MAN", operator)
            return
    raise WeighError("lot %s has no line %s" % (lot_no, line_no))


def mark_pour(db, pour_id, status):
    cur = db.execute("UPDATE pours SET status = ? WHERE pour_id = ?", (status, pour_id))
    if cur.rowcount != 1:
        raise WeighError("no such pour: %s" % pour_id)
    db.commit()


# ---------------------------------------------------------------- command line

def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(prog="batchweigh", description="BatchWeigh " + VERSION)
    ap.add_argument("--db", default=os.path.join(here, "weighlog.db"))
    sub = ap.add_subparsers(dest="cmd")
    sub.required = True
    p = sub.add_parser("ticket")
    p.add_argument("lot")
    p = sub.add_parser("weigh")
    p.add_argument("lot")
    p.add_argument("--replay")
    p.add_argument("--operator", default="")
    p = sub.add_parser("manual")
    p.add_argument("lot")
    p.add_argument("line", type=int)
    p.add_argument("load", type=int)
    p.add_argument("grams", type=float)
    p.add_argument("operator")
    for name in ("void", "dump"):
        p = sub.add_parser(name)
        p.add_argument("pour_id", type=int)
    args = ap.parse_args(argv)

    try:
        db = connect(args.db)
        if args.cmd == "ticket":
            print_ticket(db, args.lot)
        elif args.cmd == "weigh":
            weigh_lot(db, args.lot, args.replay, args.operator)
        elif args.cmd == "manual":
            manual_entry(db, args.lot, args.line, args.load, args.grams, args.operator)
        else:
            mark_pour(db, args.pour_id, args.cmd.upper())
    except (WeighError, scales.ScaleError) as e:
        sys.stderr.write("\nBatchWeigh: %s\n" % e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## cb6200\_brookford\_0714.cap

[Open the file](inputs/cb6200_brookford_0714.cap) · CAP file, 19 KB

```
  0005402g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005612g  160705712g  299085D12g  417315712g  512945C12g  587965212g  641765512g  673395F12g  684205F02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E22g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005432g   87264E32g  173225032g  257575732g  341575132g  424945A32g  507135532g  588535632g  668425B32g  747925A32g  825925132g  903365A32g  979705532g 1055574632g 1130134432g 1203774532g 1276674632g 1347874B32g 1418644B32g 1488544132g 1557784C32g 1625164232g 1692104832g 1758214D32g 1823474E32g 1887244532g 1950314A32g 2012964B32g 2074094D32g 2134394B32g 2193294732g 2251884132g 2309224D32g 2365934D32g 2421924B32g 2476594E32g 2530134332g 2582464A32g 2634374232g 2685444C32g 2734854A32g 2783814232g 2832014F32g 2878724532g 2924894932g 2969914932g 3014434432g 3057404032g 3099324732g 3140574132g 3181434932g 3220424032g 3259324932g 3296474832g 3333284F32g 3368744832g 3403654232g 3436954B32g 3469934732g 3501944F32g 3532494F32g 3562994732g 3591954732g 3619954432g 3646984332g 3673114432g 3697984F32g 3722414432g 3745334032g 3767374432g 3789434732g 3809844B32g 3828784B32g 3847394732g 3864844032g 3881854A32g 3897084832g 3912324D32g 3925464A32g 3938584932g 3950754832g 3961444832g 3971134B32g 3980064132g 3988664F32g 3995294832g 4001634532g 4007114632g 4011154532g 4014264032g 4017244132g 4018604E32g 4018904122g 4018904022g 4018904022g 4018904022g 4018904022g 4018904022g 4018904022g 4018904032g 4095884D32g 4167104032g 4232724732g 4292534E32g 4346484C32g 4394604932g 4437234032g 4474204432g 4505734532g 4531704132g 4551204232g 4565304432g 4573754232g 4576884522g 4576884422g 4576884422g 4576884422g 4576884422g 4576884432g 4599474732g 4619884F32g 4637704432g 4654734232g 4668814032g 4681444E32g 4692104D32g 4701074032g 4707764032g 4712434232g 4715314032g 4716384A22g 4796384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B22g 4716384B32g 2772244332g 1260054532g  179945772g  468105A72g  684205962g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205802g    0005602g    0005602g    0005602g    0005602g    0005612g  160595C12g  299355312g  417235412g  513445012g  587885D12g  641225412g  673335512g  684205F02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E22g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005432g   72204232g  143005332g  213425332g  283175A32g  351275732g  417985632g  484575F32g  549915532g  613925A32g  677875C32g  740275332g  801685232g  861395032g  921405B32g  979825832g 1036894032g 1093704932g 1149134A32g 1203284F32g 1257244232g 1309344932g 1361414532g 1411924B32g 1461234632g 1510014132g 1557544232g 1604144332g 1649644D32g 1694474C32g 1737934D32g 1781074D32g 1822814532g 1863834232g 1903534832g 1942454A32g 1979584E32g 2016444032g 2052384B32g 2087514C32g 2121174332g 2154544632g 2185884B32g 2217044732g 2246974932g 2276054132g 2304344732g 2331054332g 2356754532g 2381854032g 2406114532g 2429294332g 2451644532g 2472734232g 2492184132g 2511444232g 2529934332g 2546854D32g 2563254032g 2578244B32g 2592924232g 2606344032g 2618234932g 2629554A32g 2640004532g 2649364932g 2657624732g 2664894232g 2671324632g 2676514432g 2680804132g 2684494032g 2686704832g 2688524632g 2688954D22g 2688954C22g 2688954C22g 2688954C22g 2688954C22g 2688954C22g 2688954C22g 2688954C;2g-------40;2g-------40;2g-------40;2g-------40;2g-------40;2g-------40;2g-------40;2g-------40;2g-------4032g 2727474632g 2710634432g 2698654332g 2691104832g 2688954D22g 2688954C22g 2688954C22g 2688954C22g 2688954C22g 2688954C32g 2737694B32g 2782094332g 2823254932g 2860934332g 2895494E32g 2925534F32g 2952824332g 2976064932g 2995964D32g 3011504332g 3024254732g 3033744532g 3038754F32g 3040554222g 3040554322g 3040554322g 3040554322g 3040554322g 3040554332g 3054284D32g 3067164032g 3079134A32g 3089244132g 3098224732g 3106294A32g 3113434232g 3118864032g 3122944A32g 3125824A32g 3127524532g 3128454C22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D22g 3128454D32g 1755994332g  687965372g   73954972g  531345172g  684205962g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205802g    0005602g    0005602g    0005602g    0005602g    0005612g  160225012g  299215612g  416865A12g  513165712g  587895C12g  641235512g  673185C12g  684205F02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E22g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005432g   74864832g  148285232g  220675432g  292115C32g  362425432g  432345732g  500905932g  568015F32g  634785B32g  700295932g  764325132g  827455932g  890505132g  951625C32g 1011644632g 1071414732g 1129764F32g 1187084232g 1243414432g 1298614032g 1352494D32g 1406434132g 1458494032g 1509894932g 1559834632g 1609164C32g 1657194832g 1704584A32g 1750224632g 1795554F32g 1840044C32g 1882824C32g 1925064C32g 1966014C32g 2006424732g 2044964832g 2083144932g 2119994E32g 2156014432g 2191274B32g 2225694D32g 2258044C32g 2290364932g 2321404332g 2351304332g 2379684432g 2407574632g 2435024732g 2460484932g 2485784132g 2509524C32g 2532604532g 2553954832g 2575084832g 2594344832g 2613204132g 2631054632g 2647784D32g 2663644632g 2678144B32g 2691714F32g 2704674532g 2716364232g 2727274032g 2736714332g 2745244732g 2752664732g 2759664C32g 2765374732g 2769274A32g 2773004432g 2775914A32g 2777034332g 2777744322g 2777744222g 2777744222g 2777744222g 2777744222g 2777744222g 2777744222g 2777744222g 2777744232g 2818174032g 2855844332g 2891194F32g 2922404A32g 2951334A32g 2976524832g 2999474D32g 3018844332g 3035424632g 3049474832g 3059564932g 3066964932g 3072154732g 3073324322g 3073324222g 3073324222g 3073324222g 3073324222g 3073324232g 3085134932g 3095774A32g 3105854F32g 3114404632g 3122014632g 3128374932g 3134714632g 3138654F32g 3142874E32g 3145094F32g 3146404132g 3147224422g 3147224522g 31422g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224522g 3147224532g 1768264932g  695445F72g   71514372g  530735372g  684205962g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205802g    0005602g    0005602g    0005602g    0005602g    0005612g   50224212g   93304E12g  129435A12g  159415F12g  182875312g  199765712g  209595012g  212705102g  212705002g  212705002g  212705002g  212705002g  212705002g  212705002g  212705002g  212705002g  212705022g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005432g   49734C32g   98894532g  146515232g  194245F32g  240525432g  285595632g  330345232g  374025732g  417085F32g  458545D32g  500015132g  540125732g  579235F32g  617265132g  655015232g  691735F32g  727455632g  762135432g  795875132g  829565532g  861495732g  892775632g  923465F32g  952595732g  981375132g 1008974232g 1035794C32g 1061834832g 1087534D32g 1111754732g 1135174532g 1157334732g 1178814332g 1200024432g 1219294532g 1238414832g 1256394F32g 1273584F32g 1290154B32g 1305464032g 1319994F32g 1333634232g 1346254232g 1358894B32g 1369864632g 1379324832g 1388584A32g 1397744A32g 1404834F32g 1411094932g 1417044232g 1422374432g 1425914F32g 1429064D32g 1431274732g 1432654232g 1433084822g 1433084922g 1433084922g 1433084922g 1433084922g 1433084922g 1433084922g 1433084922g 1433084922g 1433084922g 1433084922g 1433084935k 1447914035k 1461364935k 1473784035k 1485264235k 1496124735k 1505354935k 1513424E35k 1520694735k 1526134C35k 1531664835k 1535344B35k 1538104035k 1539364535k 1540144B25k 1540144A25k 1540144A25k 1540144A25k 1540144A25k 1540144A35k 1544254D35k 1548194E35k 1552254A35k 1555054F35k 1557974635k 1560464E35k 1562544F35k 1563944235k 1564984935k 1566214935k 1566484635k 1566914225k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914325k 1566914335k 0926614435k 0428344735k 0071754A75k 0141214D75k 0212704C65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D65k 0212704D02g    0005602g    0005602g    0005602g    0005602g    0005612g  160265412g  298945912g  417225512g  512805912g  587765C12g  641455512g  673315712g  684205F02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E02g  684205E22g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005432g   84024B32g  167415032g  248775B32g  330115532g  410335032g  488515532g  566935A32g  643775432g  719765B32g  794515B32g  868525432g  940895932g 1012924C32g 1083254832g 1153014232g 1222354032g 1289754532g 1356754632g 1421974D32g 1487064932g 1550994432g 1613584D32g 1674974F32g 1735074232g 1795004F32g 1853744932g 1911144832g 1967884C32g 2023064032g 2077884732g 2131314632g 2183704A32g 2234874D32g 2285454932g 2334844F32g 2382904732g 2430314232g 2477034032g 2522004232g 2566894332g 2609444832g 2651774532g 2693124832g 2733174632g 2772464732g 2810764F32g 2848474032g 2884164432g 2919434132g 2953194032g 2986514432g 3019024C32g 3050084B32g 3079784732g 3109054B32g 3137124032g 3163744132g 3189664632g 3215084832g 3238494232g 3261834832g 3283324E32g 3304774132g 3324624732g 3342964C32g 3360594F32g 3378114A32g 3393574D32g 3408544B32g 3421904832g 3434854832g 3446194832g 3456934B32g 3467044732g 3475244632g 3482914032g 3489904A32g 3495124D32g 3500264732g 3503854D32g 3506124632g 3507824E32g 3508074C22g 3508074D22g 3508074D22g 3508074D22g 3508074D22g 3508074D22g 3508074D22g 3508074D32g 3548744C32g 3585914632g 3619754A32g 3651824E32g 3679664E32g 3705224432g 3727894532g 3747394832g 3763404032g 3777154532g 3787764F32g 3794914432g 3799134332g 3800864022g 3800864122g 3800864122g 3800864122g 3800864122g 3800864132g 3812624932g 3823514B32g 3833004E32g 3841784432g 3849134132g 3856064B32g 3861314B32g 3866214D32g 3869114132g 3872084332g 3873874532g 3874064B22g 3874064A22g 387464A22g 387406422g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A22g 3874064A32g 2233104432g  956455E32g   45194C72g  501865B72g  684205962g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205862g  684205802g    0005602g    0005602g    0005602g    0005602g    0005612g   22674612g   42004112g   58824012g   72294912g   83044812g   90154A12g   95094212g   96354E02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F22g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005432g   10294F32g   19864332g   29174832g   38504B32g   47654532g   56284C32g   64824D32g   72834B32g   81154832g   89074332g   96464832g  103395D32g  110515132g  117595E32g  124445232g  130545632g  136465332g  142385932g  148195032g  153915A32g  158905032g  164035532g  168465832g  172855C32g  176885532g  180955032g  185045D32g  188335432g  191125F32g  194285332g  197555A32g  199785B32g  202235432g  203955832g  206145432g  207175632g  208715932g  210215532g  210515232g  211025532g  211555732g  211745422g  211745522g  211745522g  211745522g  211745522g  211745522g  211745522g  211745522g  211745522g  211745532g  215845F32g  220015432g  223535032g  226965C32g  230595832g  233115732g  235535732g  237535532g  239065B32g  240585E32g  242305232g  243005032g  243085832g  243465222g  243465322g  243465322g  243465322g  243465322g  243465332g  244995732g  245875932g  247305732g  247775432g  248735F32g  249265E32g  249815332g  250465032g  250615532g  250885232g  251565032g  251395922g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395822g  251395832g  126045432g   28814672g   40344272g   82414E72g   96354862g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354902g    0005602g    0005602g    0005602g    0005602g    0005612g   22714112g   41944F12g   59044F12g   72544312g   82514912g   90374A12g   95104A12g   96354E02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F02g   96354F22g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005422g    0005432g    4165632g    7875D32g   11054032g   14974E32g   18254B32g   22114532g   25134032g   28324E32g   30974832g   34244432g   37564232g   40244732g   42974D32g   45224432g   48234832g   50394A32g   52514632g   54884432g   56994632g   59214A32g   60844F32g   63054532g   64504232g   66274032g   67704332g   69214932g   71124032g   72144532g   73574332g   74504332g   75064132g   76024632g   76904D32g   77604332g   78504F32g   78834132g   79284132g   79434C32g   79814232g   80274832g   80134F22g   80134E22g   80134E22g   80134E22g   80134E22g   80134E22g   80134E22g   80134E22g   80134E32g   81694332g   83294532g   84544832g   85624C32g   86774B32g   87484632g   88314732g   89784B32g   89904D32g   90274932g   90824632g   91434A32g   91114D32g   91554D22g   91554C22g   91554C22g   91554C22g   91554C22g   91554C32g   91884D32g   92244832g   92634B32g   92844232g   93624B32g   93314D32g   93864132g   94374C32g   94014932g   94404C32g   93994F32g   94414D22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C22g   94414C32g   25584F72g   27324572g   66154572g   89104172g   96354862g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354962g   96354902g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    0005602g    00056
```

## check\_batchweigh.py

[Open the file](inputs/check_batchweigh.py) · Python code, 2 KB

```
"""Quick checks to run before a build goes out:  python check_batchweigh.py"""

import io
import os
import unittest

import batchweigh
import scales

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "weighlog.db")


class PL4100Driver(unittest.TestCase):
    def read(self, data):
        return list(scales.get_driver("PL4100").readings(io.BytesIO(data)))

    def test_stable_net(self):
        self.assertEqual(self.read(b"ST,NT,+ 1234.56  g\r\n"), [(1234.56, True, True)])

    def test_moving_gross_negative(self):
        self.assertEqual(self.read(b"US,GS,-  212.40  g\r\n"), [(-212.40, False, False)])

    def test_overload_and_garbage(self):
        self.assertEqual(self.read(b"OL,NT,+ 9999.99  g\r\nST,N\xff,+ 12\r\n"), [None, None])


class Arithmetic(unittest.TestCase):
    LOT = {"weight_lb": 400.0, "liquor_ratio": 15}

    def test_fill(self):
        self.assertEqual(batchweigh.liquor_litres(self.LOT), 2720)

    def test_targets(self):
        owf = {"line_no": 1, "basis": "OWF", "amount": 0.25}
        gpl = {"line_no": 2, "basis": "GPL", "amount": 0.5}
        self.assertEqual(batchweigh.target_grams(self.LOT, owf), 453.59)
        self.assertEqual(batchweigh.target_grams(self.LOT, gpl), 1360.0)

    def test_tolerance(self):
        self.assertEqual(batchweigh.tolerance_grams("DYE", 10.0), 0.05)
        self.assertEqual(batchweigh.tolerance_grams("CHEM", 2000.0), 20.0)


class Weighing(unittest.TestCase):
    def test_waits_for_three_steady_readings(self):
        msgs = (b"US,NT,+  498.10  g\r\n" + b"ST,NT,+  499.90  g\r\n" * 2 +
                b"US,NT,+  500.20  g\r\n" + b"ST,NT,+  500.31  g\r\n" * 3)
        readings = scales.get_driver("PL4100").readings(io.BytesIO(msgs))
        self.assertEqual(batchweigh.capture_weight(readings, 500.0, 1.25), 500.31)


class Ticket(unittest.TestCase):
    def test_station_2_lot_prints(self):
        db = batchweigh.connect(DB)
        out = io.StringIO()
        batchweigh.print_ticket(db, "26-02041", out)
        self.assertIn("Ostrander PL-4100", out.getvalue())
        self.assertIn("LOT 26-02041", out.getvalue())


if __name__ == "__main__":
    unittest.main()
```

## issues\_export\_2026-07-15.csv

[Open the file](inputs/issues_export_2026-07-15.csv) · CSV table, 6 KB

| Id | Type | Priority | Status | Milestone | Customer | Reported by | Opened | Updated | Summary | Description | Comments |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 219 | Bug | Normal | Closed | 3.4.1 | Brookford Dye &amp; Finishing | Tuan Fields (Brookford) | 2026-05-27 | 2026-06-02 | Ticket prints machine number in the shade field | Shade shows P-04 instead of the shade name. Started with the last update. | 2026-06-02 Aaron Murray: Fixed, released in 3.4.1. |
| 221 | Bug | Normal | Open | 3.4.2 | Brookford Dye &amp; Finishing | Tuan Fields (Brookford) | 2026-06-24 | 2026-07-08 | Last load on a split comes out at nothing, or next to nothing | When an item is too big for the balance the ticket fills the first load right up and puts whatever is left on the last one. Today on lot 26-02270 the sequestrant was 3800 even, so it printed 1/2 3800.00 and 2/2 0.00 and the station made us put up an empty bucket to get past it. Lot 26-02213 wanted … | 2026-06-25 Aaron Murray: It's split\_loads. Always did this, but since fills went to the nearest 10 L in 3.4.0 the totals land on round numbers a lot more.<br>2026-07-08 Jacqueline Zhou: Talked to Tuan. What the operators do by hand is split it even, so do that. Fewest loads that fit, all the same … |
| 222 | Feature | Low | Open | 3.5 | Brookford Dye &amp; Finishing | Laura Gordon (Brookford) | 2026-06-29 | 2026-06-29 | Usage report by machine | Would like to be able to break usage out by dye machine for costing. | 2026-06-29 Jacqueline Zhou: 3.5, with the other report work. |
| 224 | Bug | High | Open | 3.4.2 | Brookford Dye &amp; Finishing | Laura Gordon (Brookford) | 2026-07-02 | 2026-07-09 | Monthly usage report is higher than what left the drums | June report says we used 123.452 kg of SK-009 Polysperse Black. I weighed the drums in and out and it was a bit under 111 kg. Same story on sequestrant and leveler, always the report that is high. I order off this report so please sort it out. | 2026-07-06 Aaron Murray: Voided pours are being counted. Look at lot 26-01960, SK-009, load 1: voided at 3799.19 and weighed again at 3797.45, report adds both. Void came in with 3.2 and the report never got changed for it.<br>2026-07-07 Laura Gordon (by email): Yes, when they void one it was a bad … |
| 226 | Performance | Normal | Open | 3.4.2 | Brookford Dye &amp; Finishing | Laura Gordon (Brookford) | 2026-07-02 | 2026-07-10 | Usage report takes forever | Takes about 12 minutes to run June from my desk. It was a lot quicker back in the winter. | 2026-07-06 Aaron Murray: The office PC opens the database over the share. The report asks the database for every product on every lot separately and reads the whole pours table each time, so it gets worse every month. Takes 15 seconds or so on my machine with the file local. Ought to be one pass … |
| 227 | Feature | Low | Open | 3.5 | Brookford Dye &amp; Finishing | Tuan Fields (Brookford) | 2026-07-06 | 2026-07-06 | Beep when the load is in tolerance | Operators can't see the screen from the far drums. |   |
| 229 | Hardware | High | Open | 3.4.2 | Brookford Dye &amp; Finishing | Luis Stevens | 2026-07-09 | 2026-07-14 | Support Veldran CB-6200 at station 1 | Brookford bought a Veldran CB-6200 for Drug room 1. The Ostrander there is worn out. Drug room 2 keeps its PL-4100 until at least the fall, so 3.4.2 has to run both, each station by what is in stations.balance. New one goes in for good Friday 7/17 at 6 am before first shift. Maker's interface sheet … | 2026-07-10 Jacqueline Zhou: The PL-4100 name, capacity and port settings are all baked into batchweigh.py. Those need to come from whichever balance the station has. The whole reason they bought a 6200 is fewer split loads, so the splits have to use its capacity. Keep the 300 g bucket allowance on … |
| 230 | Question | Low | Closed |   | Henry River Yarn Dyers | Agnieszka Burke (Henry River) | 2026-07-13 | 2026-07-13 | Can we change the operator initials on a pour | Wrong initials on a few pours from Saturday. | 2026-07-13 Julie Hussain: Walked her through it by phone. |

## scales.py

[Open the file](inputs/scales.py) · Python code, 2 KB

```
"""
Balance drivers for BatchWeigh.

A driver has readings(stream), which yields one Reading per message from the balance, or
None for a message that can't be used (overload, garbage on the line). stream is an open
serial port or a capture file opened in binary; either way an empty read means the balance
has stopped sending and the driver should return.

Reading.grams is always grams, whatever the balance is set to display.
"""

import collections
import re

Reading = collections.namedtuple("Reading", "grams stable net")


class ScaleError(Exception):
    pass


class PL4100(object):
    """Ostrander PL-4100, continuous output, 2400 7E1.

        ST,NT,+ 1234.56  g<CR><LF>

    ST stable / US in motion / OL overload, NT net / GS gross. Grams only.
    """

    LINE = re.compile(r"^(ST|US|OL),(NT|GS),([+-])\s*(\d+\.\d+)\s+g$")

    def readings(self, stream):
        while True:
            raw = stream.readline()
            if not raw:
                return
            yield self.parse(raw)

    def parse(self, raw):
        m = self.LINE.match(raw.decode("ascii", "replace").strip())
        if not m or m.group(1) == "OL":
            return None
        grams = float(m.group(4))
        if m.group(3) == "-":
            grams = -grams
        return Reading(grams, m.group(1) == "ST", m.group(2) == "NT")


# stations.balance -> driver
DRIVERS = {
    "PL4100": PL4100,
}


def get_driver(code):
    try:
        return DRIVERS[code]()
    except KeyError:
        raise ScaleError("no driver for balance %r" % code)
```

## usage\_report.py

[Open the file](inputs/usage_report.py) · Python code, 3 KB

```
"""
BatchWeigh monthly usage report: what was weighed out of each drum, and what it cost.

    python usage_report.py 2026-06                  to the screen
    python usage_report.py 2026-06 -o usage.csv     to a file

One row per product used in the month, in product code order, then a TOTAL row.
Cost is worked out pour by pour at the price in force on the day of the pour.
"""

import argparse
import csv
import os
import sys

import batchweigh

KG_TO_LB = 1.0 / batchweigh.LB_TO_KG

COLUMNS = ["product_code", "product_name", "class", "lots", "pours", "kg_used", "lb_used",
           "cost"]


def price_on(db, product_code, day):
    row = db.execute(
        "SELECT per_kg FROM prices WHERE product_code = ? AND effective <= ? "
        "ORDER BY effective DESC LIMIT 1", (product_code, day)).fetchone()
    return row["per_kg"]


def usage_rows(db, month):
    rows = []
    total_pours = 0
    total_grams = 0.0
    total_cost = 0.0
    all_lots = set()
    products = db.execute("SELECT * FROM products ORDER BY product_code").fetchall()
    for product in products:
        code = product["product_code"]
        n_pours = 0
        grams = 0.0
        cost = 0.0
        used_by = set()
        lots = db.execute("SELECT DISTINCT lot_no FROM pours "
                          "WHERE substr(weighed_at, 1, 7) = ?", (month,)).fetchall()
        for lot in lots:
            pours = db.execute("SELECT * FROM pours WHERE lot_no = ? AND product_code = ?",
                               (lot["lot_no"], code)).fetchall()
            for pour in pours:
                if pour["weighed_at"][:7] != month:
                    continue
                n_pours += 1
                grams += pour["grams"]
                cost += pour["grams"] / 1000.0 * price_on(db, code, pour["weighed_at"][:10])
                used_by.add(lot["lot_no"])
        if n_pours == 0:
            continue
        rows.append([code, product["name"], product["class"], len(used_by), n_pours,
                     "%.3f" % (grams / 1000.0), "%.2f" % (grams / 1000.0 * KG_TO_LB),
                     "%.2f" % cost])
        total_pours += n_pours
        total_grams += grams
        total_cost += cost
        all_lots |= used_by
    rows.append(["TOTAL", "", "", len(all_lots), total_pours, "%.3f" % (total_grams / 1000.0),
                 "%.2f" % (total_grams / 1000.0 * KG_TO_LB), "%.2f" % total_cost])
    return rows


def main(argv=None):
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(prog="usage_report")
    ap.add_argument("month", help="YYYY-MM")
    ap.add_argument("-o", "--output")
    ap.add_argument("--db", default=os.path.join(here, "weighlog.db"))
    args = ap.parse_args(argv)

    db = batchweigh.connect(args.db)
    rows = usage_rows(db, args.month)
    out = open(args.output, "w", newline="") if args.output else sys.stdout
    writer = csv.writer(out)
    writer.writerow(COLUMNS)
    writer.writerows(rows)
    if args.output:
        out.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## weighlog.db

[Open the file](inputs/weighlog.db) · SQLite database, 1.4 MB

**Table: stations** (2 rows)

| station\_no | name | balance | port |
|---|---|---|---|
| 1 | Drug room 1 | CB6200 | COM3 |
| 2 | Drug room 2 | PL4100 | COM3 |

**Table: products** (46 rows)

| product\_code | name | class |
|---|---|---|
| AB-113 | Nylacid Navy BL 180% | DYE |
| AB-129 | Nylacid Royal 3R | DYE |
| AB-260 | Nylacid Turquoise G | DYE |
| AK-107 | Nylacid Black MSR | DYE |
| AK-172 | Nylacid Jet Black L-N | DYE |
| AN-298 | Nylacid Brown 2GL | DYE |
| AO-067 | Nylacid Orange RL | DYE |
| AR-114 | Nylacid Red F-RS | DYE |
| AR-266 | Nylacid Red 2B 200% | DYE |
| AR-337 | Nylacid Scarlet FN | DYE |
| AV-048 | Nylacid Violet 5B | DYE |
| AY-049 | Nylacid Yellow 4G | DYE |
| AY-219 | Nylacid Gold 2R | DYE |
| AG-025 | Nylacid Green 2G | DYE |
| DB-071 | Cottadir Blue RL | DYE |

… (31 more rows in the original file)

**Table: prices** (70 rows)

| product\_code | effective | per\_kg |
|---|---|---|
| AB-113 | 2025-10-01 | 21.4 |
| AB-129 | 2025-10-01 | 26.15 |
| AB-260 | 2025-10-01 | 33.8 |
| AK-107 | 2025-10-01 | 17.9 |
| AK-172 | 2025-10-01 | 16.35 |
| AN-298 | 2025-10-01 | 24.6 |
| AO-067 | 2025-10-01 | 22.75 |
| AR-114 | 2025-10-01 | 19.85 |
| AR-266 | 2025-10-01 | 28.4 |
| AR-337 | 2025-10-01 | 27.1 |
| AV-048 | 2025-10-01 | 38.25 |
| AY-049 | 2025-10-01 | 20.95 |
| AY-219 | 2025-10-01 | 23.3 |
| AG-025 | 2025-10-01 | 25.7 |
| DB-071 | 2025-10-01 | 14.8 |

… (55 more rows in the original file)

**Table: recipes** (38 rows)

| recipe\_no | shade | fiber |
|---|---|---|
| R4402-A | 4402 WHITE | NYLON |
| R4405-A | 4405 NUDE | NYLON |
| R4406-A | 4406 HONEY BEIGE | NYLON |
| R4409-B | 4409 SUNTAN | NYLON |
| R4411-A | 4411 TAUPE | NYLON |
| R4413-C | 4413 COFFEE | NYLON |
| R4415-B | 4415 CHARCOAL | NYLON |
| R4417-B | 4417 NAVY | NYLON |
| R4418-C | 4418 MIDNIGHT | NYLON |
| R4420-C | 4420 BLACK | NYLON |
| R4421-A | 4421 JET BLACK | NYLON |
| R4424-A | 4424 BURGUNDY | NYLON |
| R4427-C | 4427 HUNTER | NYLON |
| R4430-A | 4430 ROYAL | NYLON |
| R4433-A | 4433 PLUM | NYLON |

… (23 more rows in the original file)

**Table: recipe\_lines** (266 rows)

| recipe\_no | line\_no | product\_code | basis | amount |
|---|---|---|---|---|
| R4402-A | 1 | CH-010 | GPL | 1 |
| R4402-A | 2 | CH-022 | GPL | 0.75 |
| R4402-A | 3 | CH-031 | GPL | 0.5 |
| R4402-A | 4 | CH-034 | GPL | 1 |
| R4402-A | 5 | OB-220 | OWF | 0.4 |
| R4402-A | 6 | CH-060 | GPL | 1.5 |
| R4405-A | 1 | CH-010 | GPL | 1 |
| R4405-A | 2 | CH-022 | GPL | 0.75 |
| R4405-A | 3 | CH-031 | GPL | 1 |
| R4405-A | 4 | CH-034 | GPL | 1 |
| R4405-A | 5 | AB-113 | OWF | 0.248 |
| R4405-A | 6 | AR-266 | OWF | 0.484 |
| R4405-A | 7 | AY-219 | OWF | 0.485 |
| R4405-A | 8 | CH-060 | GPL | 1.5 |
| R4406-A | 1 | CH-010 | GPL | 0.5 |

… (251 more rows in the original file)

**Table: lots** (2,520 rows)

| lot\_no | recipe\_no | machine | station\_no | weight\_lb | liquor\_ratio | opened | status |
|---|---|---|---|---|---|---|---|
| 26-00001 | R4424-A | P-08 | 1 | 474 | 20 | 2026-01-05 06:07 | CLOSED |
| 26-00002 | R4413-C | P-02 | 1 | 430 | 15 | 2026-01-05 07:40 | CLOSED |
| 26-00003 | R6101-A | P-08 | 2 | 189 | 20 | 2026-01-05 06:01 | CLOSED |
| 26-00004 | R4430-A | P-04 | 2 | 405 | 18 | 2026-01-05 06:38 | CLOSED |
| 26-00005 | R4415-B | P-03 | 2 | 213.4 | 15 | 2026-01-05 07:51 | CLOSED |
| 26-00006 | R6130-A | P-05 | 2 | 364 | 18 | 2026-01-05 08:39 | CLOSED |
| 26-00007 | R4409-B | P-01 | 1 | 446 | 15 | 2026-01-05 08:41 | CLOSED |
| 26-00008 | R4402-A | P-02 | 1 | 317.6 | 15 | 2026-01-05 09:46 | CLOSED |
| 26-00009 | R6109-A | J-1 | 2 | 483 | 12 | 2026-01-05 09:58 | CLOSED |
| 26-00010 | R4420-C | P-05 | 1 | 409 | 18 | 2026-01-05 10:58 | CLOSED |
| 26-00011 | R6112-C | P-01 | 1 | 326 | 15 | 2026-01-05 12:21 | CLOSED |
| 26-00012 | R4420-C | P-05 | 2 | 394.2 | 18 | 2026-01-05 11:03 | CLOSED |
| 26-00013 | R6130-A | J-1 | 1 | 382 | 12 | 2026-01-05 13:05 | CLOSED |
| 26-00014 | R4438-C | P-08 | 1 | 411 | 20 | 2026-01-05 14:30 | CLOSED |
| 26-00015 | R4417-B | P-08 | 2 | 393 | 20 | 2026-01-05 11:49 | CLOSED |

… (2,505 more rows in the original file)

**Table: pours** (19,797 rows)

| pour\_id | lot\_no | line\_no | load\_no | product\_code | grams | weighed\_at | station\_no | operator | status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 26-00001 | 1 | 1 | CH-010 | 2158.31 | 2026-01-05 06:07:00 | 1 | TF |   |
| 2 | 26-00001 | 2 | 1 | CH-022 | 3819.35 | 2026-01-05 06:09:46 | 1 | TF |   |
| 3 | 26-00001 | 2 | 2 | CH-022 | 2653.31 | 2026-01-05 06:10:45 | 1 | TF |   |
| 4 | 26-00001 | 3 | 1 | CH-031 | 2149.51 | 2026-01-05 06:12:11 | 1 | TF |   |
| 5 | 26-00001 | 4 | 1 | CH-034 | 3810.07 | 2026-01-05 06:12:58 | 1 | TF |   |
| 6 | 26-00001 | 4 | 2 | CH-034 | 497.89 | 2026-01-05 06:15:30 | 1 | TF |   |
| 7 | 26-00001 | 5 | 1 | AR-266 | 3657.41 | 2026-01-05 06:16:35 | 1 | TF |   |
| 8 | 26-00001 | 6 | 1 | AB-113 | 602.32 | 2026-01-05 06:17:20 | 1 | TF |   |
| 9 | 26-00001 | 7 | 1 | AY-219 | 471.83 | 2026-01-05 06:18:41 | 1 | TF |   |
| 10 | 26-00001 | 8 | 1 | CH-052 | 3796 | 2026-01-05 06:21:22 | 1 | TF |   |
| 11 | 26-00001 | 8 | 2 | CH-052 | 498.22 | 2026-01-05 06:24:12 | 1 | TF |   |
| 12 | 26-00002 | 1 | 1 | CH-010 | 2900.62 | 2026-01-05 07:40:39 | 1 | TF |   |
| 13 | 26-00002 | 2 | 1 | CH-041 | 290.8 | 2026-01-05 07:42:39 | 1 | TF |   |
| 14 | 26-00002 | 3 | 1 | CH-022 | 2192.4 | 2026-01-05 07:45:25 | 1 | TF |   |
| 15 | 26-00002 | 4 | 1 | CH-031 | 1456.05 | 2026-01-05 07:46:41 | 1 | TF |   |

… (19,782 more rows in the original file)
